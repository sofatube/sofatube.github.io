/*
 * "Update the TV" for a Samsung 2024+ TV, inside the Sofa Tube app (gap 8,
 * 0.9.7): such a TV installs only what is signed with the person's own
 * Samsung keys, which the app that set it up keeps (TvSignAsk.java). The
 * TV's Updates card (platform/webos/phone/src/app/25-updates.js) asks here
 * with the TV's signer (the sha256 of its installed author certificate);
 * the app signs the stable release from the signed version list (never a
 * file or address from the page) and answers with the signed file, which
 * the card uploads to the TV (/api/media) and the TV installs only when it
 * is byte for byte the release it checked itself.
 *
 * Plugged into tv-voice.js like tv-direct.js (the app's port, its answers).
 */
(function () {
  'use strict';

  /* --------- inside the frame (stringified; tv-voice.js puts it in) --------- */
  /* eslint-disable no-var */
  function shim(cfg, caps) {
    if (!caps || !caps.sign) return;
    var N = cfg.n;
    var up = window.parent;
    var waits = {};
    var next = 1;
    window.addEventListener('message', function (e) {
      var m = e.data;
      if (e.source !== up || !m || m.n !== N || m.kind !== 'tvsigned') return;
      var w = waits[m.id];
      delete waits[m.id];
      if (w) w({ ok: m.ok === true, b64: m.b64 || '', why: m.why || '' });
    });
    /** {ok, b64, why}: the stable release signed for the TV whose author is `signer`. */
    window.__ytxSign = function (signer) {
      return new Promise(function (ok) {
        var id = next++;
        waits[id] = ok;
        up.postMessage(
          { kind: 'tvsign', n: N, id: id, signer: String(signer || '') },
          cfg.origin
        );
        // the download and the signing: a few minutes at most
        setTimeout(
          function () {
            if (!waits[id]) return;
            delete waits[id];
            ok({ ok: false, b64: '', why: 'timeout' });
          },
          5 * 60 * 1000
        );
      });
    };
  }
  /* eslint-enable no-var */
  self.sofaTvSignShim = shim;
})();

(function () {
  'use strict';
  const shim = self.sofaTvSignShim;

  /** The app's side of it; api from tv-voice.js. */
  function make(api) {
    function answer(f, n, id, o) {
      if (f.contentWindow)
        f.contentWindow.postMessage(
          Object.assign({ kind: 'tvsigned', n, id }, o),
          '*'
        );
    }
    /** A message from the frame: true when it was one of these. */
    function msg(me, f, d, live) {
      if (d.kind !== 'tvsign') return false;
      const port = api.port();
      if (!port || !api.signs() || !/^[0-9a-f]{64}$/.test(String(d.signer))) {
        answer(f, me.n, d.id, { ok: false, why: 'no-app' });
        return true;
      }
      const id = api.id();
      api.ev[id] = (a) => {
        delete api.ev[id];
        if (!live()) return;
        if (a.ev === 'signed' && typeof a.b64 === 'string')
          answer(f, me.n, d.id, { ok: true, b64: a.b64 });
        else answer(f, me.n, d.id, { ok: false, why: String(a.why || '') });
      };
      port.postMessage(JSON.stringify({ do: 'tvsign', id, signer: d.signer }));
      return true;
    }
    return { shim, msg };
  }

  self.sofaTvSign = make;
})();
