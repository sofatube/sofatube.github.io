/*
 * 0.9.7: the TV's page inside the remote follows the remote's own light or
 * dark when the person chose one with its button (theme.js, kept on this
 * phone), else the phone's setting (docs/decisions.md, n-sweep1). The frame
 * is sandboxed with an opaque origin (tv-frame.js): neither this window's
 * CSS nor its color-scheme reach it, only the phone's setting does
 * (Chromium 113 and 151, 2026-11-29). So:
 *   - every TV, also an older one: the page's copy of its localStorage
 *     (tv-frame.js storeGet) carries the choice as 'ytx-theme', which the
 *     phone page has read at its start since 0.6;
 *   - a change while the page is open: said to the frame by postMessage
 *     ({kind: 'ytx-theme', v}); the phone page (0.9.7, 11-basics.js) takes
 *     it from its parent window only.
 */
(function () {
  'use strict';
  const root = document.documentElement;

  /** The person's choice on this remote: 'light', 'dark' or '' (none). */
  function choice() {
    const t = root.getAttribute('data-theme');
    return t === 'light' || t === 'dark' ? t : '';
  }

  /** The TV page's storage copy, with the choice when there is one. */
  function store(s) {
    const t = choice();
    if (!t) return s;
    const out = Object.assign({}, s);
    out['ytx-theme'] = t;
    return out;
  }

  /** The choice to the TV's page now shown (a srcdoc frame of tv-frame.js). */
  function tell() {
    const t = choice();
    if (!t) return;
    document.querySelectorAll('iframe[srcdoc]').forEach(function (f) {
      if (f.contentWindow)
        f.contentWindow.postMessage({ kind: 'ytx-theme', v: t }, '*');
    });
  }

  new MutationObserver(tell).observe(root, {
    attributes: true,
    attributeFilter: ['data-theme']
  });
  self.sofaTvTheme = { choice, store, tell };
})();
