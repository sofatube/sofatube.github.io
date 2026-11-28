/*
 * A photo or video this TV can't play, made playable on the phone inside the
 * Sofa Tube app (0.9.7, docs/steps/convert-097.md): the TV's page in the
 * frame says what its TV plays (snap.media, src/media-caps.ts: HEVC, AV1,
 * VP9, HDR, its largest picture) through `window.__ytxTvCaps`; this passes
 * it to the app (WebActivity "tv-caps", Convert.java), which then makes what
 * the person picks in Android's picker playable before the page gets it (an
 * HEVC video H.264, a HEIC photo JPEG). The app's "convert" events come back
 * to the frame, so the page shows "Converting for this TV…" with its bar
 * (23c-convert.js).
 *
 * A folder of such videos: the app makes the first before the page gets the
 * list and the others after, one at a time ("later", then "ready" or
 * "failed" for each). A ready one is fetched here from the app (its token,
 * Made.java: GET /__sofa-made/<token> on this site, answered by the app
 * itself) and handed to the frame as a Blob, so the page sends it as any
 * file it has.
 *
 * Only inside the app, which says "convert" in its hello. Nothing is sent
 * anywhere: the answers and the files stay on the phone. Plugged into
 * tv-voice.js like tv-direct.js.
 */
'use strict';
// a block, not a function: its consts and functions stay in here (strict)
{
  /* --------- inside the frame (stringified; tv-voice.js puts it in) --------- */
  /* eslint-disable no-var */
  function shim(cfg, caps) {
    if (!caps.convert) return;
    var N = cfg.n;
    var up = window.parent;
    var hear = [];
    window.addEventListener('message', function (e) {
      var m = e.data;
      if (e.source !== up || !m || m.n !== N || m.kind !== 'convert') return;
      for (var i = 0; i < hear.length; i++) hear[i](m.e);
    });
    var yn = function (v) {
      return typeof v === 'boolean' ? v : null;
    };
    // the app's Stop, from the page's line (23c-convert.js)
    window.__ytxConvertStop = function () {
      up.postMessage({ kind: 'convert-stop', n: N }, cfg.origin);
    };
    window.__ytxTvCaps = function (media, cb) {
      if (cb) hear = [cb];
      var m = media || {};
      up.postMessage(
        {
          kind: 'tvcaps',
          n: N,
          hevc: yn(m.hevc),
          av1: yn(m.av1),
          vp9: yn(m.vp9),
          hdr: yn(m.hdr),
          maxW: Number(m.maxW) || 0,
          maxH: Number(m.maxH) || 0
        },
        cfg.origin
      );
    };
  }
  /* eslint-enable no-var */

  const yn = (v) => (typeof v === 'boolean' ? v : null);
  /** What the frame said its TV plays, as the app takes it. */
  function capsOf(d) {
    const w = Math.floor(Number(d.maxW) || 0);
    const h = Math.floor(Number(d.maxH) || 0);
    // a real TV's (1280 x 720 at least, as ConvertPlan.tvSize): a smaller
    // answer is "not known", never a reason to make a video tiny
    const size = w >= 1280 && w <= 16384 && h >= 720 && h <= 16384;
    return {
      hevc: yn(d.hevc),
      av1: yn(d.av1),
      vp9: yn(d.vp9),
      hdr: yn(d.hdr),
      maxW: size ? w : 0,
      maxH: size ? h : 0
    };
  }
  /** A key of a picked file (its name|size), or '' when it is not one. */
  const keyOf = (k) =>
    typeof k === 'string' && k.length <= 400 && /\|\d+$/.test(k) ? k : '';

  /** The app's side of it; api from tv-voice.js. */
  function make(api) {
    let asked = 0; // the app's request id for the frame's events
    let told = null; // the frame that told its TV's answers: {live}
    // that frame gone (closed, another TV): the app forgets them (all not
    // known), so a file picked after is never made for the TV before
    const NONE = { hevc: null, av1: null, vp9: null, hdr: null };
    (api.every || setInterval)(() => {
      const port = api.port();
      if (!told || told.live()) return;
      told = null;
      if (asked) delete api.ev[asked];
      asked = 0;
      if (port)
        port.postMessage(
          JSON.stringify({ do: 'tv-caps', id: -1, ...NONE, maxW: 0, maxH: 0 })
        );
    }, 2000);
    // (tests: how a made file is fetched from the app)
    const fetchMade =
      api.fetchMade ||
      ((token) =>
        fetch('/__sofa-made/' + token, {
          cache: 'no-store',
          credentials: 'omit'
        }).then((r) => (r.ok ? r.blob() : null)));

    // '*': the frame is sandboxed without allow-same-origin (tv-frame.js),
    // its origin is opaque ("null"), so no origin can be named; it is this
    // very frame's window (f.contentWindow) and its one-time number (me.n),
    // which its shim checks with the sender (its parent)
    function toFrame(f, me, e) {
      if (f.contentWindow)
        f.contentWindow.postMessage({ kind: 'convert', n: me.n, e }, '*');
    }

    /** A video made later: fetched from the app, handed to the frame. */
    async function ready(f, me, live, a) {
      const key = keyOf(a.key);
      if (!key) return;
      const size = Number(a.size) || 0;
      let blob = null;
      if (/^[0-9a-f]{32}$/.test(String(a.token)) && size > 0)
        blob = await fetchMade(String(a.token)).catch(() => null);
      if (!live()) return;
      if (!blob || blob.size !== size)
        return toFrame(f, me, { ev: 'failed', key });
      const name = String(a.name || 'video.mp4').slice(0, 200);
      toFrame(f, me, { ev: 'ready', key, name, file: blob });
    }

    function msg(me, f, d, live) {
      if (d.kind === 'convert-stop') {
        const port = api.port();
        if (port && api.converts() && live())
          port.postMessage(JSON.stringify({ do: 'convert-stop' }));
        return true;
      }
      if (d.kind !== 'tvcaps') return false;
      const port = api.port();
      if (!port || !api.converts() || !live()) return true;
      told = { live };
      if (asked) delete api.ev[asked];
      const id = api.id();
      asked = id;
      api.ev[id] = (a) => {
        if (a.ev === 'later') {
          const keys = (Array.isArray(a.keys) ? a.keys : [])
            .map(keyOf)
            .filter(Boolean)
            .slice(0, 500);
          return toFrame(f, me, { ev: 'later', keys });
        }
        if (a.ev === 'ready') return ready(f, me, live, a);
        if (a.ev === 'failed') {
          const key = keyOf(a.key);
          return key && toFrame(f, me, { ev: 'failed', key });
        }
        toFrame(f, me, {
          ev: a.ev === 'converted' ? 'converted' : 'convert',
          i: Number(a.i) || 0,
          of: Number(a.n) || 0,
          kind: a.kind === 'image' ? 'image' : 'video',
          p: Math.max(0, Math.min(1, Number(a.p) || 0)),
          made: Number(a.made) || 0,
          failed: Number(a.failed) || 0
        });
      };
      port.postMessage(JSON.stringify({ do: 'tv-caps', id, ...capsOf(d) }));
      return true;
    }
    return { shim, msg };
  }

  self.sofaTvConvert = make;
}
