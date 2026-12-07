/* Sofa Tube website: the "Share Sofa Tube" button (home page hero and every footer).
 * Phone: the system share sheet (Web Share API), with the collage picture when the
 * browser can share files, else text and link. Elsewhere: copies text and link, and
 * the WhatsApp link next to the button always works (also without JavaScript).
 * Same-origin only: no third-party script, no tracker; the picture is fetched from
 * this site, and only once the button is about to be used. */
(function () {
  'use strict';
  var boxes = document.querySelectorAll('[data-share]');
  if (!boxes.length) return;
  var filePromise = null;

  function getFile(src, name) {
    if (!filePromise) {
      filePromise = fetch(src, { credentials: 'same-origin' })
        .then(function (r) {
          if (!r.ok) throw new Error('picture ' + r.status);
          return r.blob();
        })
        .then(function (b) {
          return new File([b], name, { type: b.type || 'image/png' });
        })
        .catch(function () {
          filePromise = null;
          return null;
        });
    }
    return filePromise;
  }

  function filesPossible() {
    return !!(navigator.share && navigator.canShare && window.File);
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {
      return navigator.clipboard.writeText(text).then(
        function () { return true; },
        function () { return copyOld(text); }
      );
    }
    return Promise.resolve(copyOld(text));
  }

  function copyOld(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '0';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  Array.prototype.forEach.call(boxes, function (box) {
    var btn = box.querySelector('[data-share-btn]');
    var msg = box.querySelector('[data-share-msg]');
    var d = box.dataset;
    var full = d.text + '\n' + d.url;
    var timer = null;

    function say(t) {
      msg.textContent = t;
      clearTimeout(timer);
      timer = setTimeout(function () { msg.textContent = ''; }, 8000);
    }

    function copyFallback() {
      return copyText(full).then(function (ok) {
        say(ok ? d.copied : d.nocopy);
        return ok ? 'copied' : 'nocopy';
      });
    }

    // fetch the picture as soon as the button is about to be used (not on page load)
    function warm() {
      if (filesPossible()) getFile(d.img, d.imgName);
    }
    btn.addEventListener('pointerdown', warm);
    btn.addEventListener('focus', warm);
    btn.addEventListener('mouseenter', warm);

    btn.addEventListener('click', function () {
      var base = { title: d.title, text: d.text, url: d.url };
      var run;
      if (!navigator.share) {
        run = copyFallback();
      } else {
        var withFile = filesPossible()
          ? getFile(d.img, d.imgName).then(function (f) {
            if (!f) return null;
            var data = { title: d.title, text: full, files: [f] };
            try { return navigator.canShare(data) ? data : null; } catch (e) { return null; }
          })
          : Promise.resolve(null);
        run = withFile.then(function (data) {
          if (!data) return navigator.share(base).then(function () { return 'text'; });
          // with the picture; if that fails (other than the person closing the sheet), text and link
          return navigator.share(data).then(
            function () { return 'file'; },
            function (e) {
              if (e && e.name === 'AbortError') throw e;
              return navigator.share(base).then(function () { return 'text'; });
            }
          );
        }).then(null, function (e) {
          if (e && e.name === 'AbortError') return 'cancelled';
          return copyFallback();
        });
      }
      box.dataset.last = '';
      run.then(function (how) { box.dataset.last = how; });
    });
  });
})();
