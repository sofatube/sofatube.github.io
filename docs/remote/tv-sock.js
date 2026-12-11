/*
 * A Samsung TV's remote socket for the TV's page inside the Sofa Tube app
 * (0.9.8, docs/research/samsung-wholetv-2025.md).
 *
 * Samsung TVs from 2024 never let an app on the TV itself use their remote
 * channel, so Sofa Tube's service on the TV asks a parent's phone page to
 * open wss://TV:8002 for it (20-whole-tv.js ssRelay). In a browser the page
 * does it itself once the person accepted the TV's own certificate. Inside
 * the app it can't: the WebView has no "Proceed" and its sockets never ask.
 * So `shim` (stringified, in the frame before the page) gives the page
 * window.__ytxTvSock(port, path), a small WebSocket that this window opens
 * through the app (WebActivity "tvsock-*", TvSock.java).
 *
 * The page is not trusted (any device that answered as the TV can put a page
 * there), so here: only the frame's own TV (its home address, tv-frame.js
 * tvLink), only port 8002 and the remote channel's path, two sockets at most,
 * none for a frame that is gone; the app then accepts only a certificate from
 * Samsung's own roots. That is no more than a browser page could open. The
 * TV still asks "Allow" on its screen.
 *
 * Only inside the app, which says "tvsock" in its hello. Plugged into
 * tv-voice.js like tv-convert.js.
 */
'use strict';
// a block, not a function: its consts and functions stay in here (strict)
{
  /* --------- inside the frame (stringified; tv-voice.js puts it in) --------- */
  /* eslint-disable no-var */
  function shim(cfg, caps) {
    if (!caps.tvsock) return;
    var N = cfg.n;
    var up = self.parent;
    var socks = {};
    var seq = 1;
    self.addEventListener('message', function (e) {
      var m = e.data;
      if (e.source !== up || !m || m.n !== N || m.kind !== 'tvsock') return;
      var s = socks[m.id];
      if (!s) return;
      if (m.ev === 'open') {
        s.readyState = 1;
        if (s.onopen) s.onopen({});
      } else if (m.ev === 'msg') {
        if (s.onmessage) s.onmessage({ data: String(m.data) });
      } else {
        delete socks[m.id];
        var was = s.readyState === 1;
        s.readyState = 3;
        if (!was && s.onerror) s.onerror({});
        if (s.onclose) s.onclose({ code: was ? 1000 : 1006 });
      }
    });
    self.__ytxTvSock = function (port, path) {
      var id = seq++;
      var s = {
        readyState: 0,
        send: function (text) {
          if (s.readyState !== 1) throw new Error('not open');
          up.postMessage(
            { kind: 'tvsock-send', n: N, id: id, text: String(text) },
            cfg.origin
          );
        },
        close: function () {
          if (!socks[id]) return;
          delete socks[id];
          s.readyState = 3;
          up.postMessage({ kind: 'tvsock-close', n: N, id: id }, cfg.origin);
        }
      };
      socks[id] = s;
      up.postMessage(
        { kind: 'tvsock-open', n: N, id: id, port: port, path: path },
        cfg.origin
      );
      return s;
    };
  }
  /* eslint-enable no-var */

  const PATH =
    /^\/api\/v2\/channels\/samsung\.remote\.control\?name=[A-Za-z0-9%+/=]{1,120}(?:&token=[A-Za-z0-9]{1,64})?$/;
  const MAX = 2;

  /** The frame's TV's home address (tv-frame.js keeps only those), or ''. */
  function tvHost(me) {
    try {
      return me.tv ? new URL(me.tv).hostname : '';
    } catch {
      return '';
    }
  }

  /** The app's side of it; api from tv-voice.js. */
  function make(api) {
    // frame id -> {app: the app's id, me, f}; one frame at a time
    let socks = new Map();
    let owner = null;
    let ownerLive = () => false;
    function toFrame(s, id, ev, data) {
      if (s.f.contentWindow)
        s.f.contentWindow.postMessage(
          { kind: 'tvsock', n: s.me.n, id, ev, data },
          '*'
        );
    }
    function closeAll() {
      const port = api.port();
      socks.forEach((s) => {
        delete api.ev[s.app];
        if (port)
          port.postMessage(JSON.stringify({ do: 'tvsock-close', id: s.app }));
      });
      socks = new Map();
    }
    function open(me, f, d) {
      const port = api.port();
      const host = tvHost(me);
      const id = Number(d.id);
      const ok =
        port &&
        host &&
        Number.isInteger(id) &&
        id > 0 &&
        !socks.has(id) &&
        socks.size < MAX &&
        Number(d.port) === 8002 &&
        typeof d.path === 'string' &&
        PATH.test(d.path);
      const s = { app: ok ? api.id() : 0, me, f };
      if (!ok) return toFrame(s, id, 'error', 'not allowed');
      socks.set(id, s);
      api.ev[s.app] = (a) => {
        if (socks.get(id) !== s) return;
        const ev =
          a.ev === 'open' || a.ev === 'msg'
            ? a.ev
            : a.ev === 'close'
              ? 'close'
              : 'error';
        if (ev === 'close' || ev === 'error') {
          socks.delete(id);
          delete api.ev[s.app];
        }
        toFrame(s, id, ev, ev === 'msg' ? String(a.data) : undefined);
      };
      port.postMessage(
        JSON.stringify({
          do: 'tvsock-open',
          id: s.app,
          host,
          port: 8002,
          path: d.path
        })
      );
    }
    function msg(me, f, d, live) {
      if (!/^tvsock-(?:open|send|close)$/.test(d.kind)) return false;
      if (!api.on() || !live()) return true;
      if (owner !== me) {
        closeAll(); // another page: the old one's sockets end
        owner = me;
        ownerLive = live;
      }
      if (d.kind === 'tvsock-open') open(me, f, d);
      else {
        const s = socks.get(Number(d.id));
        const port = api.port();
        if (!s || !port) return true;
        if (d.kind === 'tvsock-send') {
          if (typeof d.text === 'string' && d.text.length <= 65536)
            port.postMessage(
              JSON.stringify({ do: 'tvsock-send', id: s.app, text: d.text })
            );
        } else {
          socks.delete(Number(d.id));
          delete api.ev[s.app];
          port.postMessage(JSON.stringify({ do: 'tvsock-close', id: s.app }));
        }
      }
      return true;
    }
    // the frame gone (closed, another TV): its sockets end
    (api.every || setInterval)(() => {
      if (owner && !ownerLive()) {
        closeAll();
        owner = null;
      }
    }, 2000);
    return { shim, msg };
  }

  self.sofaTvSock = make;
}
