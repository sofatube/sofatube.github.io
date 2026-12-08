# "Set up your TV" (2026-12-08): the first thing on the Install page. Two questions (which TV,
# what you have in your hand), then the one route that fits, task-first (NN/g notes in
# NOTES-newcomer.md). Called from build.py's install().
# What a web page can do, researched 2026-12-08: a browser cannot reach a TV over Wi-Fi (Chrome's
# Direct Sockets exists only in Isolated Web Apps; every "wireless ADB in the browser" site runs a
# helper program on the computer), so the only installs with no app at all are Android TV's own
# Downloader route and, for a box with a USB port, WebUSB in Chrome or Edge (the /usb page). Chrome
# on Android over OTG is possible but most TV boxes have host-only USB, so it is not offered.
# Samsung 2024+: the app's own setup did not work on a real home TV (2026-12-08) and is being
# fixed; Apps2Samsung is the route until a fixed version is proven there.
# Without JavaScript the questions stay hidden and the per-brand cards below are the way in.
# Arabic per the code repo's docs/ARABIC.md.

STYLE = '''<style>
#start { margin: 0 0 28px; }
#start[hidden] { display: none; }
#start fieldset { border: 1px solid var(--line); border-radius: 12px; margin: 0 0 14px; padding: 10px 14px 12px; }
#start legend { font-weight: 700; padding: 0 6px; }
#start .opts { display: flex; flex-wrap: wrap; gap: 8px; }
#start .opts label { display: inline-flex; align-items: center; gap: 8px; padding: 8px 12px; border: 1px solid var(--line);
  border-radius: 999px; cursor: pointer; background: var(--surface); }
#start .opts input { accent-color: var(--orange); width: 18px; height: 18px; margin: 0; }
#start .opts label:has(input:checked) { border-color: var(--orange); box-shadow: 0 0 0 1px var(--orange) inset; }
#start .opts label:has(input:focus-visible) { outline: 3px solid var(--link); outline-offset: 2px; }
#start-out { border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; background: var(--surface); }
#start-out h3 { margin-top: 0; }
#start-out .code { font-size: 1.35rem; font-weight: 700; letter-spacing: .02em; }
#start-out .alt { margin-top: 10px; }
</style>'''

TVS = [('atv', 'Android TV · Google TV · Fire TV', '<bdi>Android TV</bdi> · <bdi>Google TV</bdi> · <bdi>Fire TV</bdi>'),
       ('ss-old', 'Samsung, 2018 to 2023', '<bdi>Samsung</bdi>، من 2018 إلى 2023'),
       ('ss-new', 'Samsung, 2024 or newer', '<bdi>Samsung</bdi>، من 2024 أو أحدث'),
       ('lg', 'LG', 'LG'),
       ('unsure', 'Not sure', 'لا أعرف')]
HAVE = [('android', 'An Android phone', 'هاتف <bdi>Android</bdi>'),
        ('iphone', 'An iPhone', 'آيفون'),
        ('win', 'A Windows computer', 'كمبيوتر <bdi>Windows</bdi>'),
        ('mac', 'A Mac', 'كمبيوتر <bdi>Mac</bdi>'),
        ('pc', 'Another computer (Chromebook, Linux)', 'كمبيوتر آخر (Chromebook، لينكس)')]


def _routes(lang, L, inst, setup):
    vids = '/ar/videos/' if lang == 'ar' else '/videos/'
    """id -> (title, body html): the answers the script picks from."""
    atv_tv = L(lang,
               f'<h3>On the TV itself, with the remote (about 5 minutes)</h3><p>Install <b>Downloader</b> from the TV’s app store, open it and type:</p>'
               f'<p class="code"><code>sofatube.github.io/tv</code></p><p>It installs <b>Sofa Tube Installer</b>, which gets the full Sofa Tube. '
               f'<a href="{inst}#android">The steps, with a video</a>.</p>',
               f'<h3>على التلفاز نفسه، بجهاز التحكم (نحو 5 دقائق)</h3><p>ثبّت <bdi>Downloader</bdi> من متجر التطبيقات في التلفاز، وافتحه واكتب:</p>'
               f'<p class="code"><code dir="ltr">sofatube.github.io/tv</code></p><p>يثبّت <bdi>Sofa Tube Installer</bdi>، وهو ينزّل صوفا تيوب الكامل. '
               f'<a href="{inst}#android">الخطوات مع فيديو</a>.</p>')
    usb = L(lang,
            '<p class="alt"><b>A box with a USB port</b> (Chromecast with Google TV, Nvidia Shield)? From Chrome or Edge on this computer: <a href="/usb/">install over a USB cable</a>, no app needed.</p>',
            '<p class="alt"><b>جهاز فيه منفذ USB</b> (Chromecast with Google TV أو Nvidia Shield)؟ من Chrome أو Edge على هذا الكمبيوتر: <a href="/ar/usb/">ثبّته عبر كابل USB</a>، دون أي تطبيق.</p>')
    app_atv = L(lang,
                f'<p class="alt">Or with <a href="{setup}">the Sofa Tube app</a> on this device: it finds the TV on your Wi-Fi and installs Sofa Tube.</p>',
                f'<p class="alt">أو بـ<a href="{setup}">تطبيق صوفا تيوب</a> على هذا الجهاز: يجد التلفاز على الواي فاي ويثبّت صوفا تيوب.</p>')
    app = L(lang,
            f'<h3>With the Sofa Tube app (about 10 minutes)</h3><p>Get <a href="{setup}">the Sofa Tube app</a> on this device, on the same Wi-Fi as the TV, and choose <b>Add a TV</b>: it finds the TV and does the steps; you answer a few questions on the TV with the remote. The same app is then your remote.</p>',
            f'<h3>بتطبيق صوفا تيوب (نحو 10 دقائق)</h3><p>نزّل <a href="{setup}">تطبيق صوفا تيوب</a> على هذا الجهاز، على شبكة الواي فاي نفسها التي عليها التلفاز، واختر <b>«إضافة تلفاز»</b>: يجد التلفاز وينفّذ الخطوات، وتجيب عن بضعة أسئلة على التلفاز بجهاز التحكم. ثم يصبح التطبيق نفسه جهاز التحكم.</p>')
    ss_new = L(lang,
               f'<h3>With Apps2Samsung, on an Android phone</h3><p>Samsung TVs from 2024 on accept only an app signed for that TV. On a real TV at home the Sofa Tube app’s setup for them does not work yet; it is being fixed. Until then, <a href="{inst}#samsung">Apps2Samsung</a> on an Android phone signs and installs Sofa Tube (about 15 minutes, one free Samsung sign-in on the phone).</p>',
               f'<h3>بـ<bdi>Apps2Samsung</bdi> على هاتف <bdi>Android</bdi></h3><p>أجهزة <bdi>Samsung</bdi> من 2024 وما بعدها لا تقبل إلا تطبيقًا موقَّعًا لذلك التلفاز. وعلى تلفاز حقيقي في المنزل لم ينجح إعداد تطبيق صوفا تيوب لها بعد، ونحن نُصلحه. وإلى ذلك الحين يوقّع <a href="{inst}#samsung"><bdi>Apps2Samsung</bdi></a> على هاتف <bdi>Android</bdi> صوفا تيوب ويثبّته (نحو 15 دقيقة، وتسجيل دخول واحد بحساب <bdi>Samsung</bdi> مجاني على الهاتف).</p>')
    ss_new_nophone = L(lang,
                       f'<h3>This needs an Android phone for now</h3><p>Samsung TVs from 2024 on accept only an app signed for that TV. Apps2Samsung, which does that today, runs on an Android phone; the Sofa Tube app’s own setup for these TVs is being fixed. Borrow an Android phone once, or see <a href="{inst}#samsung">the other Samsung routes</a>.</p>',
                       f'<h3>يلزم هاتف <bdi>Android</bdi> حاليًا</h3><p>أجهزة <bdi>Samsung</bdi> من 2024 وما بعدها لا تقبل إلا تطبيقًا موقَّعًا لذلك التلفاز. و<bdi>Apps2Samsung</bdi>، الذي يفعل ذلك اليوم، يعمل على هاتف <bdi>Android</bdi>؛ ونحن نُصلح إعداد تطبيق صوفا تيوب لهذه الأجهزة. استعر هاتف <bdi>Android</bdi> مرة واحدة، أو اطّلع على <a href="{inst}#samsung">طرق <bdi>Samsung</bdi> الأخرى</a>.</p>')
    no_app = L(lang,
               f'<h3>The Sofa Tube app is not on this device</h3><p>The app that installs on the TV runs on an Android phone, a Windows computer or a Mac. Use one of them once, on the same Wi-Fi as the TV; after that, the phone remote works on any phone in the browser. Or install it yourself: <a href="{{brand}}">the written steps</a>.</p>',
               f'<h3>تطبيق صوفا تيوب غير متاح على هذا الجهاز</h3><p>التطبيق الذي يثبّت على التلفاز يعمل على هاتف <bdi>Android</bdi> أو كمبيوتر <bdi>Windows</bdi> أو <bdi>Mac</bdi>. استخدم أحدها مرة واحدة على شبكة الواي فاي نفسها؛ وبعدها يعمل جهاز التحكم من أي هاتف في المتصفح. أو ثبّته بنفسك: <a href="{{brand}}">الخطوات المكتوبة</a>.</p>')
    unsure = L(lang,
               f'<h3>Find out which TV you have</h3><p>The brand is on the front of the TV and on its remote; Android TV and Google TV show “Google” or “Android TV” in their settings. <a href="{vids}#v27">Which video fits me?</a></p>',
               f'<h3>اعرف نوع تلفازك</h3><p>اسم الشركة على واجهة التلفاز وعلى جهاز التحكم؛ وتعرض أجهزة <bdi>Android TV</bdi> و<bdi>Google TV</bdi> كلمة «Google» أو «Android TV» في إعداداتها. <a href="{vids}#v27">أي فيديو يناسبني؟</a></p>')
    return {'atv-tv': atv_tv, 'usb': usb, 'app-atv': app_atv, 'app': app, 'ss-new': ss_new,
            'ss-new-nophone': ss_new_nophone, 'no-app': no_app, 'unsure': unsure}


SCRIPT = r'''<script>
(function () {
  var box = document.getElementById('start'), out = document.getElementById('start-out');
  if (!box || !out) return;
  box.hidden = false;
  function val(n) { var e = box.querySelector('input[name="' + n + '"]:checked'); return e ? e.value : ''; }
  function part(id) { var t = document.getElementById('start-' + id); return t ? t.innerHTML : ''; }
  function pick() {
    var tv = val('tv'), have = val('have'), html = '';
    if (!tv || !have) { out.hidden = true; return; }
    var computer = have === 'win' || have === 'mac' || have === 'pc';
    var appHere = have === 'android' || have === 'win' || have === 'mac';
    var brand = {'atv': '#android', 'ss-old': '#samsung', 'ss-new': '#samsung', 'lg': '#lg'}[tv] || '';
    if (tv === 'unsure') html = part('unsure');
    else if (tv === 'atv') html = part('atv-tv') + (computer ? part('usb') : '') + (appHere ? part('app-atv') : '');
    else if (tv === 'ss-new') html = have === 'android' ? part('ss-new') : part('ss-new-nophone');
    else html = appHere ? part('app') : part('no-app').replace('{brand}', brand);
    out.innerHTML = html;
    out.hidden = false;
  }
  box.addEventListener('change', pick);
  pick();
})();
</script>'''


def start_chooser(lang, L, url):
    inst = url(lang, 'install/')
    setup = url(lang, 'setup/')
    def opts(name, items):
        return ''.join(f'<label><input type="radio" name="{name}" value="{v}"> <span>{L(lang, en, ar)}</span></label>' for v, en, ar in items)
    tpl = ''.join(f'<template id="start-{k}">{v}</template>' for k, v in _routes(lang, L, inst, setup).items())
    return f'''{STYLE}
<section id="start" hidden aria-labelledby="start-h">
<h2 id="start-h">{L(lang, 'Set up your TV', 'جهّز تلفازك')}</h2>
<p>{L(lang, 'Two questions, then the one way that fits.', 'سؤالان، ثم الطريقة التي تناسبك.')}</p>
<fieldset><legend>{L(lang, 'Which TV?', 'أي تلفاز؟')}</legend><div class="opts">{opts('tv', TVS)}</div></fieldset>
<fieldset><legend>{L(lang, 'What do you have with you?', 'ما الذي معك؟')}</legend><div class="opts">{opts('have', HAVE)}</div></fieldset>
<div id="start-out" aria-live="polite" hidden></div>
{tpl}
</section>
{SCRIPT}'''
