// The "Share Sofa Tube" button in headless Chromium, every path with a stand-in navigator.share /
// canShare / clipboard: share with the picture, picture refused -> text, no file sharing -> text,
// cancelled, no Web Share -> copy, copy refused -> textarea copy, nothing copies -> message.
// Also: keyboard, no layout shift, no request leaves the site, one button (no WhatsApp link), OG tags.
// usage: PW=<playwright-core dir> CHROME=<chrome.exe> [SHOTS=<dir>] node site/share_test.mjs
import { createRequire } from 'node:module';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const DOCS = path.resolve(import.meta.dirname, '..', 'docs');
const pw = createRequire(import.meta.url)(process.env.PW);
const SHOTS = process.env.SHOTS;
let passed = 0, failed = 0;
const check = (name, ok, extra) => {
  ok ? passed++ : failed++;
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}${!ok && extra !== undefined ? '  -> ' + JSON.stringify(extra) : ''}`);
};

const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.json': 'application/json' };
const server = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(DOCS, p);
  if (!f.startsWith(DOCS) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});
// Chromium refuses its "unsafe" ports (ERR_UNSAFE_PORT); a random free port can be one of them (4045 was).
const UNSAFE = new Set([1719, 1720, 1723, 2049, 3659, 4045, 4190, 5060, 5061, 6000, 6566, 6665, 6666, 6667, 6668, 6669, 6679, 6697, 10080]);
for (;;) {
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  if (!UNSAFE.has(server.address().port)) break;
  await new Promise((ok) => server.close(ok));
}
const BASE = `http://127.0.0.1:${server.address().port}`;

// stand-ins, set before the page's scripts; every call is logged in window.__log
const STUB = (mode) => `
  window.__log = [];
  const M = ${JSON.stringify(mode)};
  const def = (o, k, v) => Object.defineProperty(o, k, { value: v, configurable: true, writable: true });
  if (M.share === 'none') { def(Navigator.prototype, 'share', undefined); def(Navigator.prototype, 'canShare', undefined); }
  else {
    def(Navigator.prototype, 'canShare', (d) => { window.__log.push(['canShare', !!(d && d.files)]); return !(d && d.files) || M.files === true; });
    def(Navigator.prototype, 'share', (d) => {
      const files = d.files ? d.files.map((f) => [f.name, f.type, f.size]) : null;
      window.__log.push(['share', { title: d.title, text: d.text, url: d.url, files }]);
      if (M.share === 'abort') return Promise.reject(new DOMException('closed', 'AbortError'));
      if (files && M.fileFails) return Promise.reject(new DOMException('no', 'NotAllowedError'));
      return Promise.resolve();
    });
  }
  const clip = { writeText: (t) => { window.__log.push(['clipboard', t]); return M.clip === 'fail' ? Promise.reject(new Error('denied')) : Promise.resolve(); } };
  def(Navigator.prototype, 'clipboard', clip);
  const ex = Document.prototype.execCommand;
  def(Document.prototype, 'execCommand', function (c) { window.__log.push(['execCommand', c, document.activeElement && document.activeElement.value]); return M.exec !== 'fail'; });
`;

const browser = await pw.chromium.launch({ headless: true, executablePath: process.env.CHROME });

async function run(lang, mode, where = '.share-hero') {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  await ctx.addInitScript(STUB(mode));
  const p = await ctx.newPage();
  const outside = [];
  // requests this laptop's antivirus / ad blocker add to every page (not the site's) are left out
  const LOCAL_AV = /^https?:\/\/(gc\.kis\.v2\.scr\.kaspersky-labs\.com|local\.adguard\.org)\//;
  p.on('request', (r) => { if (!r.url().startsWith(BASE) && !LOCAL_AV.test(r.url())) outside.push(r.url()); });
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  await p.goto(`${BASE}${lang === 'ar' ? '/ar/' : '/'}`);
  const box = p.locator(where);
  const before = await box.boundingBox();
  await box.locator('[data-share-btn]').click();
  await p.waitForFunction((w) => document.querySelector(w).dataset.last, where, { timeout: 5000 });
  const res = await p.evaluate((w) => ({ last: document.querySelector(w).dataset.last, msg: document.querySelector(w + ' [data-share-msg]').textContent, log: window.__log }), where);
  const after = await box.boundingBox();
  res.shift = Math.abs(after.height - before.height);
  res.outside = outside;
  res.errors = errors;
  res.page = p;
  res.ctx = ctx;
  return res;
}

for (const lang of ['en', 'ar']) {
  const url = lang === 'ar' ? 'https://sofatube.github.io/ar/' : 'https://sofatube.github.io/';
  // 1. share sheet with the picture
  let r = await run(lang, { files: true });
  const sh = r.log.find((x) => x[0] === 'share');
  check(`${lang} file: shared with the picture`, r.last === 'file' && sh && sh[1].files && sh[1].files[0][0] === `sofa-tube-${lang}.png` && sh[1].files[0][1] === 'image/png' && sh[1].files[0][2] > 50000, r.log); // the real picture (about 100 KB), not a stub
  check(`${lang} file: text carries the link`, sh && sh[1].text.endsWith('\n' + url), sh);
  check(`${lang} file: no message, no layout shift, no outside request, no error`, r.msg.trim() === '' && r.shift === 0 && r.outside.length === 0 && r.errors.length === 0, [r.msg, r.shift, r.outside, r.errors]);
  await r.ctx.close();
  // 2. the picture is refused -> text and link
  r = await run(lang, { files: true, fileFails: true });
  const shares = r.log.filter((x) => x[0] === 'share');
  check(`${lang} file refused: shares text + link instead`, r.last === 'text' && shares.length === 2 && !shares[1][1].files && shares[1][1].url === url, r.log);
  await r.ctx.close();
  // 3. no file sharing -> text and link, the picture not used
  r = await run(lang, { files: false });
  const s3 = r.log.filter((x) => x[0] === 'share');
  check(`${lang} no file sharing: text + link`, r.last === 'text' && s3.length === 1 && !s3[0][1].files && s3[0][1].url === url && s3[0][1].title, r.log);
  await r.ctx.close();
  // 4. the person closes the sheet -> nothing else happens
  r = await run(lang, { files: true, share: 'abort' });
  check(`${lang} cancelled: no copy, no message`, r.last === 'cancelled' && !r.log.some((x) => x[0] === 'clipboard') && r.msg.trim() === '', r.log);
  await r.ctx.close();
  // 5. no Web Share (most desktops) -> copy text + link, message
  r = await run(lang, { share: 'none' }, '.share-foot');
  const c = r.log.find((x) => x[0] === 'clipboard');
  check(`${lang} no Web Share: copied text + link`, r.last === 'copied' && c && c[1].endsWith('\n' + url) && c[1].length > 100, r.log);
  check(`${lang} no Web Share: says copied, no layout shift`, r.msg.trim().length > 5 && !/WhatsApp/.test(r.msg) && r.shift === 0, [r.msg, r.shift]);
  if (SHOTS) await r.page.locator('.share-foot').screenshot({ path: path.join(SHOTS, `copied-${lang}.png`) });
  await r.ctx.close();
  // 6. clipboard refused -> textarea copy
  r = await run(lang, { share: 'none', clip: 'fail' });
  const e6 = r.log.find((x) => x[0] === 'execCommand');
  check(`${lang} clipboard refused: textarea copy`, r.last === 'copied' && e6 && e6[1] === 'copy' && e6[2].endsWith(url), r.log);
  await r.ctx.close();
  // 7. nothing copies -> a message with the address
  r = await run(lang, { share: 'none', clip: 'fail', exec: 'fail' });
  check(`${lang} nothing copies: message`, r.last === 'nocopy' &&/sofatube\.github\.io/.test(r.msg), [r.last, r.msg]);
  await r.ctx.close();
  // 8. keyboard: Tab to the button, Enter
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    await ctx.addInitScript(STUB({ share: 'none' }));
    const p = await ctx.newPage();
    await p.goto(`${BASE}${lang === 'ar' ? '/ar/' : '/'}`);
    let on = false;
    for (let i = 0; i < 40 && !on; i++) {
      await p.keyboard.press('Tab');
      on = await p.evaluate(() => document.activeElement && document.activeElement.hasAttribute('data-share-btn'));
    }
    const ring = await p.evaluate(() => getComputedStyle(document.activeElement).outlineStyle);
    await p.keyboard.press('Enter');
    await p.waitForFunction(() => document.querySelector('.share-hero').dataset.last, null, { timeout: 5000 }).catch(() => {});
    const last = await p.evaluate(() => document.querySelector('.share-hero').dataset.last);
    check(`${lang} keyboard: reached by Tab, focus ring, Enter works`, on && ring !== 'none' && last === 'copied', [on, ring, last]);
    // one Share button per block: no separate WhatsApp link (owner 2026-12-07)
    const extra = await p.evaluate(() => document.querySelectorAll('[data-share] a, a[href*="wa.me"]').length);
    check(`${lang} one Share button, no WhatsApp link`, extra === 0, extra);
    check(`${lang} button is a real <button type=button>`, await p.evaluate(() => [...document.querySelectorAll('[data-share-btn]')].every((b) => b.tagName === 'BUTTON' && b.type === 'button')));
    await ctx.close();
  }
}

// OG / Twitter tags on every page made by build.py
const pages = [];
const walk = (d) => { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const x = path.join(d, f.name); if (f.isDirectory()) walk(x); else if (f.name === 'index.html') pages.push(x); } };
walk(DOCS);
const need = ['og:title', 'og:description', 'og:image', 'og:image:width', 'og:image:height', 'og:url', 'og:type', 'og:locale', 'og:locale:alternate', 'twitter:card'];
let made = 0;
for (const f of pages) {
  const h = fs.readFileSync(f, 'utf8');
  if (!h.includes('/assets/site.css') || !h.includes('class="site-foot"')) continue; // not a build.py page (remote app, short links)
  made++;
  const ar = /<html lang="ar"/.test(h);
  const get = (k) => (h.match(new RegExp(`<meta (?:property|name)="${k}" content="([^"]*)"`)) || [])[1];
  const miss = need.filter((k) => !get(k));
  const ok = !miss.length && get('og:image') === `https://sofatube.github.io/assets/share-${ar ? 'ar' : 'en'}.png` && get('og:image:width') === '1200' && get('og:image:height') === '630' && get('twitter:card') === 'summary_large_image' && get('og:locale') === (ar ? 'ar_AR' : 'en_US') && get('og:url').startsWith('https://sofatube.github.io/') && h.includes('data-share') && h.includes('/assets/share.js');
  if (!ok) check(`OG ${path.relative(DOCS, f)}`, false, miss);
  else passed++;
}
check(`OG tags and share row on all ${made} built pages`, made === 24); // 12 pages in English and Arabic (family, features and sharing added 2026-12-07; try, the demo, 2026-12-07)

// The phone remote is its own header button, in sight without scrolling the page links, on a phone,
// a tablet and a computer, on every built page (owner 2026-12-07: last in the sideways-scrolling row,
// nobody saw it).
{
  let bad = [];
  for (const [w, h] of [[375, 700], [900, 600], [1280, 700]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    const pg = await ctx.newPage();
    for (const f of pages) {
      const t = fs.readFileSync(f, 'utf8');
      if (!t.includes('/assets/site.css') || !t.includes('class="site-foot"')) continue;
      const rel = '/' + path.relative(DOCS, f).split(path.sep).join('/').replace(/index\.html$/, '');
      await pg.goto(BASE + rel, { waitUntil: 'domcontentloaded' });
      const ok = await pg.evaluate(() => {
        const a = document.querySelector('.site-head a.head-remote[href="/remote/"]');
        if (!a || a.closest('nav')) return false;
        const r = a.getBoundingClientRect();
        const head = document.querySelector('.site-head').getBoundingClientRect();
        return r.width >= 40 && r.height >= 40 && r.left >= 0 && r.right <= innerWidth && r.bottom <= head.bottom && !!a.getAttribute('aria-label');
      });
      if (!ok) bad.push(`${w}px ${rel}`);
    }
    await ctx.close();
  }
  check(`Phone remote: own header button, in sight at 375, 900 and 1280 px${bad.length ? ' (' + bad.slice(0, 4).join(', ') + ')' : ''}`, bad.length === 0);
}

// Every picture on every built page loads and is not black: each <img> is scrolled into view (lazy ones
// load then), closed <details> are opened, and the picture is sampled on a small canvas.
{
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const pg = await ctx.newPage();
  let imgs = 0;
  let broken = 0;
  for (const f of pages) {
    const h = fs.readFileSync(f, 'utf8');
    if (!h.includes('/assets/site.css') || !h.includes('class="site-foot"')) continue;
    const rel = '/' + path.relative(DOCS, f).split(path.sep).join('/').replace(/index\.html$/, '');
    await pg.goto(BASE + rel, { waitUntil: 'load' });
    const res = await pg.evaluate(async () => {
      for (const d of document.querySelectorAll('details')) d.open = true;
      const out = [];
      for (const img of document.querySelectorAll('img')) {
        img.scrollIntoView({ block: 'center' });
        if (!img.complete) await new Promise((r) => { img.addEventListener('load', r, { once: true }); img.addEventListener('error', r, { once: true }); setTimeout(r, 5000); });
        await img.decode().catch(() => {});
        const box = img.getBoundingClientRect();
        let bright = -1;
        if (img.naturalWidth > 0) {
          const c = document.createElement('canvas');
          c.width = c.height = 24;
          const g = c.getContext('2d');
          g.drawImage(img, 0, 0, 24, 24);
          const d = g.getImageData(0, 0, 24, 24).data;
          bright = 0;
          for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 0) bright = Math.max(bright, d[i] + d[i + 1] + d[i + 2]);
        }
        const why = img.naturalWidth === 0 ? 'not loaded' : box.width < 2 || box.height < 2 ? 'not shown' : bright < 120 ? 'black' : '';
        out.push([img.getAttribute('src'), why]);
      }
      return out;
    });
    imgs += res.length;
    const bad = res.filter((x) => x[1]);
    broken += bad.length;
    if (bad.length) check(`pictures on ${rel}`, false, bad);
  }
  check(`all ${imgs} pictures on the built pages load, show and are not black`, imgs >= 150 && broken === 0, broken);
  await ctx.close();
}

await browser.close();
server.close();
console.log(`\nshare_test: ${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
