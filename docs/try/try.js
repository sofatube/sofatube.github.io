/*
 * "Try it in your browser" (tools/site-demo): the page around the demo. It
 * loads the demo copy of the real phone page in a sandboxed frame, draws the
 * pretend TV from what that page's stand-in TV says (tv-model.js, by
 * postMessage), and gives the TV's own buttons (a share's question) back to
 * it. Tips, the words a screen reader hears and "Start over" are here.
 * No network: this script asks nothing of any server (the page's CSP says
 * connect-src 'self' only for the site's Share button).
 * A module (deferred, its names its own).
 */
const root = document.getElementById('try');
const W = JSON.parse(document.getElementById('try-words').textContent);
const frame = document.getElementById('try-frame');
const screen = document.getElementById('try-screen');
const said = document.getElementById('try-said');
const note = document.getElementById('try-note');
const AR = document.documentElement.lang === 'ar';
const still =
  window.matchMedia &&
  window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let last = null; // the last view
let lastAt = 0;
let shown = {}; // what each part of the screen shows now (redrawn on change)
const parts = {};

const fill = (t, o) =>
  String(t).replace(/\{(\w+)\}/g, (_, k) =>
    o[k] === undefined ? '' : String(o[k])
  );
function h(tag, attrs, kids) {
  const e = document.createElement(tag);
  for (const k of Object.keys(attrs || {})) {
    if (k === 'text') e.textContent = attrs[k];
    else if (k === 'on')
      for (const ev of Object.keys(attrs.on))
        e.addEventListener(ev, attrs.on[ev]);
    else if (attrs[k] !== null && attrs[k] !== undefined)
      e.setAttribute(k, attrs[k]);
  }
  for (const c of kids || []) if (c) e.appendChild(c);
  return e;
}
function tell(m) {
  m.sofaDemo = 1;
  if (frame.contentWindow) frame.contentWindow.postMessage(m, '*');
}
function mmss(t) {
  t = Math.max(0, Math.floor(t));
  const s = t % 60;
  return Math.floor(t / 60) + ':' + (s < 10 ? '0' : '') + s;
}
const button = (id, text, cls, m) =>
  h('button', {
    type: 'button',
    class: cls,
    id,
    text,
    on: { click: () => tell(m) }
  });

/* ---------------- the pretend TV ---------------- */
// the parts, in their stacking order; each drawn only when its data changes
for (const k of ['base', 'badge', 'osd', 'toast', 'over']) {
  parts[k] = h('div', { class: 'tv-' + k });
  screen.appendChild(parts[k]);
}
function part(name, key, draw) {
  if (shown[name] === key) return;
  shown[name] = key;
  const box = parts[name];
  while (box.firstChild) box.removeChild(box.firstChild);
  draw(box);
}
function tile(t, on) {
  return h('div', { class: 'tv-tile' + (on ? ' on' : '') }, [
    h('div', { class: 'tv-thumb art-' + t.art }, [
      h('span', { class: 'tv-len', dir: 'ltr', text: mmss(t.dur) })
    ]),
    h('div', { class: 'tv-ttl', dir: 'auto', text: t.title }),
    h('div', { class: 'tv-ch', dir: 'auto', text: t.author })
  ]);
}
function drawHome(box, v) {
  const grid = h('div', { class: 'tv-grid' });
  let i = 0;
  if (v.searchTile)
    grid.appendChild(
      h('div', { class: 'tv-tile tv-find' + (v.focus === i++ ? ' on' : '') }, [
        h('div', { class: 'tv-thumb' }, [
          h('span', { class: 'tv-glass', 'aria-hidden': 'true' })
        ]),
        h('div', { class: 'tv-ttl', text: W.search })
      ])
    );
  for (const t of v.tiles) grid.appendChild(tile(t, v.focus === i++));
  box.appendChild(grid);
}
function drawSearch(box, v) {
  box.appendChild(
    h('div', { class: 'tv-box' }, [
      h('span', { class: 'tv-glass', 'aria-hidden': 'true' }),
      h('span', { class: 'tv-typed', dir: 'auto', text: v.typed }),
      v.searched
        ? null
        : h('span', { class: 'tv-caret', 'aria-hidden': 'true' })
    ])
  );
  if (!v.searched) return;
  const grid = h('div', { class: 'tv-grid' });
  v.tiles.forEach((t, i) => {
    grid.appendChild(tile(t, v.focus === i));
  });
  box.appendChild(grid);
}
function drawWatch(box, v) {
  const n = v.now;
  box.appendChild(h('div', { class: 'tv-pic art-' + v.tiles[n.i].art }));
  const ctl = h('div', { class: 'tv-ctl', dir: 'ltr' });
  ['prev', n.paused ? 'play' : 'pause', 'next', 'star'].forEach((c, i) => {
    ctl.appendChild(
      h('span', { class: 'tv-c tv-c-' + c + (v.focus === i ? ' on' : '') })
    );
  });
  box.appendChild(
    h('div', { class: 'tv-info' + (v.focus >= 0 || n.paused ? ' up' : '') }, [
      h('div', { class: 'tv-ttl', dir: 'auto', text: n.title }),
      h('div', { class: 'tv-ch', dir: 'auto', text: n.author }),
      h('div', { class: 'tv-bar', dir: 'ltr' }, [
        h('span', { class: 'tv-fill' })
      ]),
      v.focus >= 0 ? ctl : null
    ])
  );
  if (n.paused && v.focus < 0)
    box.appendChild(h('div', { class: 'tv-big', 'aria-hidden': 'true' }));
}
function drawShare(v) {
  return h('div', { class: 'tv-share' }, [
    h('div', { class: 'tv-mirror' }, [
      h('span', { class: 'tv-mirror-t', text: W.picture })
    ]),
    h('div', { class: 'tv-banner', dir: 'auto', text: v.sharing.banner }),
    button('tv-stop', W.stop, 'tv-btn', { do: 'shareStop' })
  ]);
}
function drawAsk(v) {
  return h(
    'div',
    { class: 'tv-dialog', role: 'group', 'aria-labelledby': 'tv-ask-t' },
    [
      h('div', {
        class: 'tv-dlg-t',
        id: 'tv-ask-t',
        dir: 'auto',
        text: v.ask.title
      }),
      h('div', { class: 'tv-dlg-m', dir: 'auto', text: v.ask.msg }),
      h('div', { class: 'tv-dlg-b' }, [
        button('tv-yes', v.ask.yes, 'tv-btn on', { do: 'shareYes' }),
        button('tv-no', v.ask.no, 'tv-btn', { do: 'shareNo' })
      ])
    ]
  );
}
function drawLock(v) {
  const chips = v.lock.choices.map((c, i) =>
    h('span', { class: 'tv-chip' + (i ? '' : ' on'), dir: 'auto', text: c })
  );
  return h('div', { class: 'tv-lock' }, [
    h('span', { class: 'tv-padlock', 'aria-hidden': 'true' }),
    h('div', { class: 'tv-dlg-t', dir: 'auto', text: v.lock.title }),
    h('div', { class: 'tv-dlg-m', dir: 'auto', text: v.lock.msg }),
    chips.length
      ? h('div', { class: 'tv-dlg-b', 'aria-hidden': 'true' }, chips)
      : null,
    h('div', { class: 'tv-pin', 'aria-hidden': 'true' }, [
      h('i'),
      h('i'),
      h('i'),
      h('i')
    ])
  ]);
}
function drawOver(box, v) {
  if (v.screenOff) box.appendChild(h('div', { class: 'tv-off' }));
  else if (v.sharing) box.appendChild(drawShare(v));
  else if (v.ask) box.appendChild(drawAsk(v));
  else if (v.lock) box.appendChild(drawLock(v));
}
/** Something shown for a moment (the volume, a message), then gone. */
function brief(box, el, ms) {
  box.appendChild(el);
  setTimeout(() => el.parentNode && el.parentNode.removeChild(el), ms);
}
function drawParts(v) {
  const baseKey = JSON.stringify([
    v.screen,
    v.focus,
    v.searchTile,
    v.tiles,
    v.typed,
    v.searched,
    v.screen === 'watch' ? [v.now.i, v.now.paused, v.now.title] : 0
  ]);
  part('base', baseKey, (box) => {
    if (v.screen === 'watch') return drawWatch(box, v);
    box.appendChild(
      h('div', { class: 'tv-top' }, [
        h('span', { class: 'tv-brand', text: AR ? 'صوفا تيوب' : 'Sofa Tube' }),
        h('span', { class: 'tv-clock', dir: 'ltr', text: v.clock })
      ])
    );
    (v.screen === 'search' ? drawSearch : drawHome)(box, v);
  });
  part('badge', v.badge + v.low, (box) => {
    if (v.badge)
      box.appendChild(
        h('div', {
          class: 'tv-time' + (v.low ? ' low' : ''),
          dir: AR ? 'rtl' : 'ltr',
          text: v.badge
        })
      );
  });
  part('osd', v.osd, (box) => {
    if (!v.osd || !last) return;
    const lv = h('i');
    // (CSSOM, not a style attribute: the page's CSP has no inline styles)
    lv.style.width = (v.mute ? 0 : v.vol) + '%';
    brief(
      box,
      h('div', { class: 'tv-vol', dir: 'ltr' }, [
        h('span', { class: 'tv-vol-n', text: v.mute ? '×' : String(v.vol) }),
        h('span', { class: 'tv-vol-bar' }, [lv])
      ]),
      1600
    );
  });
  part('toast', v.noteN, (box) => {
    if (v.note && last)
      brief(
        box,
        h('div', { class: 'tv-toastbox', dir: 'auto', text: v.note }),
        3200
      );
  });
  part('over', JSON.stringify([v.screenOff, v.sharing, v.ask, v.lock]), (box) =>
    drawOver(box, v)
  );
}
function draw(v) {
  const had = document.activeElement && document.activeElement.id;
  screen.setAttribute('data-screen', v.screen);
  drawParts(v);
  // a keyboard user keeps their place on the TV's own buttons
  if (had && /^tv-/.test(had) && document.getElementById(had))
    document.getElementById(had).focus();
  else if (v.ask && last && !last.ask) {
    const y = document.getElementById('tv-yes');
    if (y && root.contains(document.activeElement)) y.focus();
  }
  bar(v);
  speak(v);
  tips(v);
  last = v;
  lastAt = Date.now();
}
function bar(v) {
  const f = screen.querySelector('.tv-fill');
  if (!f || !v || v.screen !== 'watch') return;
  const t =
    v.now.t +
    (v.now.paused || v.lock || v.ask ? 0 : (Date.now() - lastAt) / 1000);
  f.style.width = Math.min(100, (100 * t) / v.now.dur) + '%';
}
setInterval(() => last && last.screen === 'watch' && bar(last), 1000);

/* ---------------- what a screen reader hears ---------------- */
function sayTv(v) {
  if (v.screenOff) return W.screenOff;
  if (v.sharing) return W.sharing + '. ' + v.sharing.banner;
  if (v.ask) return v.ask.title + '. ' + v.ask.msg;
  if (v.lock) return fill(W.locked, { t: v.lock.title }) + '. ' + v.lock.msg;
  if (v.screen === 'watch')
    return (
      fill(v.now.paused ? W.paused : W.playing, { t: v.now.title }) +
      (v.badge ? '. ' + v.badge : '')
    );
  if (v.screen === 'search')
    return fill(W.searchScreen, { t: v.searched || v.typed });
  const names = (v.searchTile ? [W.search] : []).concat(
    v.tiles.map((t) => t.title)
  );
  return (
    W.home + (AR ? '، ' : ', ') + fill(W.focusOn, { t: names[v.focus] || '' })
  );
}
let sayTimer = 0;
let sayNow = '';
function speak(v) {
  let s = fill(W.onTv, { t: sayTv(v) });
  if (last && last.noteN !== v.noteN && v.note) s = v.note + '. ' + s;
  if (last && last.osd !== v.osd && v.osd)
    s = (v.mute ? W.muted : fill(W.volume, { n: v.vol })) + '. ' + s;
  if (s === sayNow) return;
  sayNow = s;
  clearTimeout(sayTimer);
  // (quick presses: only the last state is read)
  sayTimer = setTimeout(() => {
    said.textContent = s;
  }, 350);
}
function aside(t) {
  note.textContent = t;
}

/* ---------------- tips ---------------- */
const tipBox = document.getElementById('try-tips');
const tipText = document.getElementById('tip-text');
const tipN = document.getElementById('tip-n');
const tipDone = document.getElementById('tip-done');
const hideBtn = document.getElementById('tip-hide');
let tipI = 0;
let did = {};
// each tip is done when the TV shows its effect
const DONE = [
  (v, p) => p && (v.focus !== p.focus || v.screen !== p.screen) && !v.ask,
  (v) => v.kid && !!v.badge,
  (v, p) => p && v.kid && p.kid && /\d/.test(v.note) && v.noteN !== p.noteN,
  (v) => !!v.lock && v.kid,
  (v) => !!v.ask || !!v.sharing,
  (v) => v.screen === 'search' && !!v.typed,
  (v, p, heard) => heard,
  () => false
];
function drawTip() {
  tipText.textContent = W.tips[tipI];
  tipN.textContent = fill(W.tipOf, { i: tipI + 1, n: W.tips.length });
  tipDone.hidden = !did[tipI];
}
function tips(v, heard) {
  DONE.forEach((f, i) => {
    if (!did[i] && f(v, last, heard)) did[i] = true;
  });
  drawTip();
}
function moveTip(d) {
  tipI = (tipI + W.tips.length + d) % W.tips.length;
  drawTip();
}
document.getElementById('tip-next').addEventListener('click', () => moveTip(1));
document
  .getElementById('tip-prev')
  .addEventListener('click', () => moveTip(-1));
hideBtn.addEventListener('click', () => {
  const off = !tipBox.hidden;
  tipBox.hidden = off;
  hideBtn.textContent = off ? W.show : W.hide;
  hideBtn.setAttribute('aria-expanded', off ? 'false' : 'true');
});
drawTip();

/* ---------------- the phone ---------------- */
window.addEventListener('message', (e) => {
  const d = e.data;
  if (e.source !== frame.contentWindow || !d || d.sofaDemo !== 1) return;
  if (d.view && typeof d.view === 'object') draw(d.view);
  else if (typeof d.heard === 'string') {
    aside(fill(W.heard, { t: d.heard.slice(0, 80) }));
    if (last) tips(last, true);
  } else if (d.share) aside(W.shareNote);
  else if (typeof d.out === 'string')
    aside(fill(W.out, { u: d.out.replace(/^https?:\/\//, '').slice(0, 80) }));
});
const wait = document.getElementById('try-wait');
const spin = wait.querySelector('.try-spin');
function load() {
  frame.addEventListener('load', () => {
    wait.hidden = true;
    frame.removeAttribute('aria-hidden');
  });
  frame.src = frame.getAttribute('data-src');
}
function start() {
  const c = navigator.connection;
  if (!(c && c.saveData)) return load();
  // a data-saving phone loads it only when asked
  const b = document.getElementById('try-load');
  b.hidden = false;
  spin.hidden = true;
  b.addEventListener('click', () => {
    b.hidden = true;
    spin.hidden = false;
    load();
  });
}
document.getElementById('try-reset').addEventListener('click', () => {
  did = {};
  tipI = 0;
  shown = {};
  last = null;
  aside('');
  drawTip();
  // a new pretend TV and phone: the frame's page again, from the start
  frame.src = 'about:blank';
  setTimeout(() => {
    frame.src = frame.getAttribute('data-src');
  }, 50);
});
if (still) root.classList.add('still');
// the page's own content first; the phone (the heavy part) after it
if (document.readyState === 'complete') setTimeout(start, 0);
else window.addEventListener('load', start);
