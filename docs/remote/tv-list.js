/*
 * One TV list inside the Sofa Tube app on Android (0.9.7 UX regroup, part E;
 * ux-audit-097/PROPOSAL.md §4.1, §4.4).
 *
 * The app's own list is the one list: this page's saved TVs ('sofatube-tvs',
 * index.html) and the TVs the app's Share screen knows (its Vault), merged
 * by address. Three parts:
 *
 *   1. With the app (its hello says "tvs"), `native` asks the app on the
 *      hello's port for its TVs ({do: 'tvs'}: address and name only, never a
 *      key), tells it this page's list ({do: 'tvs-put'}) and a new name
 *      ({do: 'tv-name'}). In a browser nothing comes and nothing is sent.
 *   2. `shim` (stringified, in the TV's page's frame, tv-frame.js through
 *      tv-voice.js) gives that page window.__ytxAppTvs: its My TVs and the
 *      Remote's TV switcher read and change this list instead of the page's
 *      own copy. Only inside the app: in a browser the page keeps its own
 *      list ('ytx-tvs'), as before.
 *   3. `msg` takes the page's asks here. The page is not trusted (any
 *      device that answered as the TV can put a page there), so:
 *      - the list it gets (no tap needed: it is only read) holds the home
 *        TVs of this list: name, home address, colour, which one is open.
 *        Never a key or a token, and no TV paired for Control from away
 *        (neither its id nor its name: those open from this app's start);
 *      - open, rename, colour, remove, add and setup count only right after
 *        a tap in the page (tv-more.js pageTap: this window is active, as a
 *        tap in the frame makes it, and saw no tap of its own in the last
 *        5 s; a tap on this app's own Open stays active while the new page
 *        loads, and a page can focus itself, so neither proves a tap in
 *        it). A refused ask is answered with an error, so the page can say
 *        so; an open whose #hop= is too long is refused, not sent without
 *        it. A rename stays in this list (the Share screen's name changes
 *        only from this app's own list); a remove is asked again here, in
 *        the app's own words (index.html), and only takes a TV off this
 *        list (never the Share screen's pairing); setup at most once every
 *        5 s, and the person still presses Start in Setup;
 *      - opening another TV starts that TV's own connection: its join, its
 *        PIN and its rules (OK-joined phones: the PIN again after 30
 *        minutes for Locks, Kids and the whole TV). Nothing of this TV's
 *        session goes along; a share or a video goes as the #hop= its page
 *        already checks (and asks about) when a link brings it.
 *
 * index.html sets `host` (list, open, name, colour, remove, add) once the
 * app said "tvs"; tv-voice.js puts `shim` into the frame and asks `msg`.
 */
'use strict';
{
  /* --------- inside the frame (stringified; runs before the page) --------- */
  /* eslint-disable no-var */
  function shim(cfg, caps) {
    if (!caps.tvs) return;
    var N = cfg.n;
    var up = window.parent;
    var asks = {};
    var seq = 1;
    function ask(kind, k, x, cb) {
      var id = seq++;
      if (typeof cb === 'function') asks[id] = cb;
      up.postMessage({ kind: kind, id: id, k: k, x: x, n: N }, cfg.origin);
    }
    window.addEventListener('message', function (e) {
      var d = e.data;
      if (e.source !== up || !d || d.kind !== 'tvs-re' || d.n !== N) return;
      var cb = asks[d.id];
      delete asks[d.id];
      if (cb) cb(d.list, d.error || '');
    });
    Object.defineProperty(window, '__ytxAppTvs', {
      value: Object.freeze({
        canSetup: !!caps.setup,
        list: function (cb) {
          ask('tvs', '', '', cb);
        },
        open: function (k, hop, cb) {
          ask('tv-open', String(k), String(hop || ''), cb);
        },
        name: function (k, n, cb) {
          ask('tv-name', String(k), String(n || ''), cb);
        },
        colour: function (k, cb) {
          ask('tv-colour', String(k), '', cb);
        },
        remove: function (k, cb) {
          ask('tv-remove', String(k), '', cb);
        },
        add: function (cb) {
          ask('tv-add', '', '', cb);
        },
        setup: function (cb) {
          ask('tv-setup', '', '', cb);
        }
      })
    });
  }
  /* eslint-enable no-var */

  /* ---------------- the app's own list (its hello's port) ---------------- */
  let port = null;
  let says = false; // the app keeps a TV list ("tvs")
  let setups = false; // ...and sets up TVs ("setup")
  let nextId = 2e9; // (app-bridge.js and tv-voice.js use their own ids)
  const waits = {};
  window.addEventListener('message', function (e) {
    if (e.source !== null || !e.ports || e.ports.length !== 1) return;
    let d;
    try {
      d = JSON.parse(e.data);
    } catch {
      return;
    }
    if (!d || d.kind !== 'sofatube-app' || !Array.isArray(d.can)) return;
    port = e.ports[0];
    says = d.can.indexOf('tvs') >= 0;
    setups = d.can.indexOf('setup') >= 0;
    port.addEventListener('message', function (m) {
      let a;
      try {
        a = JSON.parse(m.data);
      } catch {
        return;
      }
      if (a && typeof a.re === 'number' && waits[a.re]) waits[a.re](a);
    });
    port.start();
    const api = self.sofaTvList;
    if (says && api.onApp) api.onApp();
  });
  function post(o) {
    if (port && says) port.postMessage(JSON.stringify(o));
  }
  /** The app's TVs: [{a: 'ip:port', n}] (none in a browser, or no answer in 4 s). */
  function nativeList() {
    if (!port || !says) return Promise.resolve([]);
    const id = nextId++;
    const to = port;
    return new Promise(function (ok) {
      const timer = setTimeout(function () {
        delete waits[id];
        ok([]);
      }, 4000);
      waits[id] = function (a) {
        clearTimeout(timer);
        delete waits[id];
        ok(Array.isArray(a.tvs) ? a.tvs.slice(0, 6) : []);
      };
      to.postMessage(JSON.stringify({ do: 'tvs', id }));
    });
  }

  /* ---------------- the page's asks ---------------- */
  const KINDS = /^tv(?:s|-open|-name|-colour|-remove|-add|-setup)$/;
  const KEY = /^h:[\w.:-]{1,80}$/;
  const HOP = /^[\w-]+$/; // base64url (shB64)
  const HOP_MAX = 60000;
  let setupAt = 0;
  /** A tap in the page itself, just now (tv-more.js pageTap; none without it). */
  function tapped() {
    return !!(self.sofaPageTap && self.sofaPageTap());
  }
  /** What the page may see of the list. */
  function clean(l) {
    return (Array.isArray(l) ? l : [])
      .filter(function (x) {
        return x && KEY.test(String(x.k));
      })
      .slice(0, 6)
      .map(function (x) {
        const o = {
          k: String(x.k),
          n: String(x.n || '').slice(0, 40),
          a: String(x.a || '').slice(0, 80),
          c: Number(x.c) || 0
        };
        if (x.self) o.self = true;
        return o;
      });
  }
  function cleanName(n) {
    return (
      String(n || '')
        // eslint-disable-next-line no-control-regex -- (control characters out)
        .replace(/[\u0000-\u001f<>]/g, '')
        .trim()
        .slice(0, 40)
    );
  }
  /** A message from the frame: true when it was one of these. */
  function msg(me, f, d, live) {
    if (!KINDS.test(String(d.kind))) return false;
    const h = api.host;
    const id = Number(d.id);
    if (!h || !on() || !live() || !(id > 0)) return true;
    const k = typeof d.k === 'string' && KEY.test(d.k) ? d.k : '';
    const x = typeof d.x === 'string' ? d.x : '';
    const answer = function (list, error) {
      if (!live() || !f.contentWindow) return;
      const m = { kind: 'tvs-re', n: me.n, id, list: list || null };
      if (error) m.error = error;
      f.contentWindow.postMessage(m, '*');
    };
    if (d.kind === 'tvs') {
      Promise.resolve(h.list()).then(function (l) {
        answer(clean(l));
      });
      return true;
    }
    // everything else changes something: only right after a tap
    // (refused: said to the page, which says so to the person)
    if (!tapped()) return (answer(null, 'tap'), true);
    const done = function (p) {
      Promise.resolve(p).then(function () {
        answer(null);
      });
    };
    const needsKey = d.kind !== 'tv-add' && d.kind !== 'tv-setup';
    if (needsKey && !k) return (answer(null, 'bad'), true);
    if (d.kind === 'tv-open') {
      if (x.length > HOP_MAX) return (answer(null, 'big'), true);
      if (x && !HOP.test(x)) return (answer(null, 'bad'), true);
      done(h.open(k, x));
    } else if (d.kind === 'tv-name') {
      if (!cleanName(x)) return (answer(null, 'bad'), true);
      done(h.name(k, cleanName(x)));
    } else if (d.kind === 'tv-colour') done(h.colour(k));
    else if (d.kind === 'tv-remove') done(h.remove(k));
    else if (d.kind === 'tv-add') done(h.add());
    else if (!setups || Date.now() - setupAt < 5000) answer(null, 'wait');
    else {
      setupAt = Date.now();
      post({ do: 'setup' });
      answer(null);
    }
    return true;
  }
  /** Inside the app, once index.html has set the hooks. */
  function on() {
    return !!(port && says && api.host);
  }

  const api = {
    shim,
    msg,
    // what the frame's page gets (tv-voice.js can())
    caps: () => ({ tvs: on(), setup: on() && setups }),
    native: {
      ready: () => !!(port && says),
      list: nativeList,
      /** This page's list, for the app's Share screen: [{a, n}]. */
      put: function (list) {
        post({
          do: 'tvs-put',
          tvs: (list || []).slice(0, 6).map(function (x) {
            return { a: String(x.a), n: cleanName(x.n) };
          })
        });
      },
      name: function (a, n) {
        post({ do: 'tv-name', a: String(a), n: cleanName(n) });
      }
    },
    host: null, // index.html: {list, open, name, colour, remove, add}
    onApp: null // index.html: the app said "tvs"
  };
  self.sofaTvList = api;
}
