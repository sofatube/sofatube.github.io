# The /usb page: installs Sofa Tube on an Android TV box over a USB cable, from Chrome or Edge on a
# computer (WebUSB + Tango / ya-webadb, MIT, bundled in docs/usb/), then sets the box up over the same
# connection (finish-setup.js: grants and app ops first, Sofa Tube opened, then the accessibility service,
# the order the TCL's T-Guard needs). Only boxes whose USB port accepts a computer (ADB); not TV sets with
# Android TV built in (host-only USB ports). Called from
# build.py (page(lang, 'usb/', ...)). The scripts in docs/usb/ come from the code repo:
# node tools/site-usb/build.mjs --out <this clone>/docs/usb (do not edit them here).
# The page's changing messages (EN + AR) are in docs/usb/usb-install.js and finish-setup.js; the static text is here.
# Arabic wording follows docs/ARABIC.md of the code repo; Latin labels of the TV stay Latin in <bdi>.

STYLE = '''<style>
#usb-app .usb-step { margin: 0 0 18px; }
#usb-app .row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin: 10px 0; }
#usb-app button.btn { font: inherit; cursor: pointer; border: 0; }
#usb-app button.btn:disabled { opacity: .45; cursor: not-allowed; }
#usb-app input[type=file] { max-width: 100%; }
#usb-app progress { width: 100%; height: 14px; }
.usb-msg { white-space: pre-line; margin: 8px 0; padding: 10px 12px; border-radius: 10px; border: 1px solid var(--line); background: var(--surface); overflow-wrap: anywhere; }
.usb-msg.good { border-color: #4CAF50; }
.usb-msg.warn { border-color: var(--warn-line); background: var(--warn-bg); }
.usb-msg.bad { border-color: var(--orange-red); background: var(--warn-bg); }
.usb-boxes { display: flex; flex-direction: column; gap: 12px; margin: 12px 0 20px; }
</style>'''


# Real TV screens (0.9.6) from the Google TV emulator (Android 14): About, Developer options and the
# "Allow USB debugging?" question (asked for a new key by the page's own install code, Cancel pressed).
# docs/assets/shots/{en,ar}/usb_tv_*.jpg; the TV menus stay in English, as on most boxes.
def _fig(lang, L, f, w, h, ce, ca):
    cap = L(lang, ce, ca)
    return (f'<figure><img src="/assets/shots/{lang}/{f}.jpg" alt="{cap}" width="{w}" height="{h}" loading="lazy" '
            f'decoding="async"><figcaption>{cap}</figcaption></figure>')


def pics_debug(lang, L):
    return ('<div class="shots free">'
            + _fig(lang, L, 'usb_tv_build', 640, 627, 'About: press OK on Android TV OS build seven times',
                   'حول: اضغط OK على <bdi>Android TV OS build</bdi> سبع مرات')
            + _fig(lang, L, 'usb_tv_debugging', 640, 627, 'Developer options: USB debugging on',
                   'خيارات المطوّرين: تصحيح أخطاء USB مفعّل')
            + '</div>')


def pics_allow(lang, L):
    return ('<div class="shots free one">'
            + _fig(lang, L, 'usb_tv_allow', 720, 360, 'On the TV: move to Allow, then OK',
                   'على التلفاز: انتقل إلى <bdi>Allow</bdi> ثم اضغط OK')
            + '</div>')


def usb_page(lang, ver, L, url):
    setup = url(lang, 'setup/')
    inst = url(lang, 'install/')
    script = '<script type="module" src="/usb/usb-install.js"></script>'
    if lang == 'ar':
        return f'''{STYLE}
<h1>التثبيت والإعداد من هذا الكمبيوتر عبر USB</h1>
<p class="lead">لأجهزة <bdi>Android TV</bdi> التي يتصل منفذ USB فيها بالكمبيوتر، مثل <bdi>Chromecast with Google TV</bdi> و<bdi>Nvidia Shield TV</bdi>: يثبّت <bdi>Chrome</bdi> أو <bdi>Edge</bdi> صوفا تيوب عبر كابل، ثم يضبط على التلفاز كل ما يحتاج إليه صوفا تيوب. تضغط «<bdi>Allow</bdi>» مرة واحدة على التلفاز، ولا تفتح أي قائمة، ولا حاجة إلى Downloader.</p>
<div class="note" role="note"><p><b>لأجهزة البث المنفصلة فقط، لا لأجهزة التلفاز.</b> أجهزة التلفاز التي فيها <bdi>Android TV</bdi> مدمجًا (مثل <bdi>TCL</bdi> وسوني وفيليبس وهايسنس) لا تتصل منافذ USB فيها بالكمبيوتر، فلا تعمل معها هذه الصفحة. لها: <a href="{setup}">تطبيق صوفا تيوب على الهاتف أو الكمبيوتر</a> أو <a href="{inst}#android">طريقة Downloader</a>.</p>
<p><b>لم تُجرَّب بعد على جهاز حقيقي عبر كابل.</b> جُرِّبت على جهاز USB محاكى وعلى محاكي <bdi>Google TV</bdi>، وجُرِّب الإعداد نفسه على تلفاز <bdi>Android</bdi> حقيقي (<bdi>TCL</bdi>) عبر الشبكة بدل الكابل. إن لم تنجح، فاستخدم إحدى الطريقتين أعلاه، وأخبرنا بما حدث.</p></div>
<p id="usb-browser" class="usb-msg" hidden></p>
<noscript><p class="usb-msg bad">تحتاج هذه الصفحة إلى JavaScript.</p></noscript>

<h2>الأجهزة والكابل</h2>
<div class="usb-boxes">
<div class="card"><h3><bdi>Chromecast with Google TV</bdi> ‏(<bdi>4K</bdi> و<bdi>HD</bdi>)</h3>
<p>منفذ <bdi>USB-C</bdi> الوحيد فيه (منفذ الكهرباء) إلى الكمبيوتر، بكابل ينقل البيانات (<bdi>USB-A</bdi> إلى <bdi>USB-C</bdi>، أو <bdi>USB-C</bdi> إلى <bdi>USB-C</bdi>). يأخذ الجهاز الكهرباء من الكمبيوتر في أثناء ذلك: إن أعاد التشغيل أو لم يعمل، فاستخدم منفذًا آخر في الكمبيوتر أو موزّع USB بكهرباء.</p></div>
<div class="card"><h3><bdi>Nvidia Shield TV Pro</bdi> ‏(2019) و<bdi>Shield TV</bdi> ‏(2017)</h3>
<p>كابل <bdi>USB-A</bdi> إلى <bdi>USB-A</bdi> بين الكمبيوتر وأحد منفذي USB في الجهاز (إن لم يظهر، فجرّب المنفذ الآخر). يبقى الجهاز موصولًا بكهربائه. جهاز <bdi>Shield TV</bdi> الأسطواني (2019) لا منفذ USB فيه.</p></div>
<div class="card"><h3>أجهزة <bdi>Android TV</bdi> أخرى</h3>
<p>جهاز فيه منفذ <bdi>USB OTG</bdi> أو منفذ مكتوب عليه أنه للكمبيوتر قد يعمل: جرّبه، وإن لم يظهر في قائمة المتصفح فهو لا يقبل الكمبيوتر. منافذ USB في أجهزة التلفاز وفي أغلب أجهزة <bdi>Fire TV</bdi> لا تتصل بالكمبيوتر بهذه الطريقة.</p></div>
</div>

<h2>الخطوات</h2>
<div id="usb-app">
<ol class="steps">
<li class="usb-step"><b>فعّل تصحيح أخطاء USB على الجهاز</b> (مرة واحدة).
<ul>
<li><bdi>Google TV</bdi> و<bdi>Chromecast</bdi>: الإعدادات ← النظام ← حول (<bdi>Settings → System → About</bdi>). انتقل إلى <b><bdi>Android TV OS build</bdi></b> واضغط OK سبع مرات حتى تظهر «<bdi>You are now a developer</bdi>». ثم الإعدادات ← النظام ← <b>خيارات المطوّرين</b> (<bdi>Developer options</bdi>) ← <b>تصحيح أخطاء USB</b> (<bdi>USB debugging</bdi>): مفعّل.</li>
<li><bdi>Shield</bdi>: الإعدادات ← <bdi>Device Preferences</bdi> ← <bdi>About</bdi> ← <b><bdi>Build</bdi></b> سبع مرات، ثم <bdi>Device Preferences</bdi> ← <bdi>Developer options</bdi> ← <bdi>USB debugging</bdi>: مفعّل.</li>
</ul>
{pics_debug(lang, L)}</li>
<li class="usb-step"><b>صِل الكابل</b> كما في الأعلى. أغلق البرامج الأخرى التي تستخدم أجهزة <bdi>Android</bdi> على هذا الكمبيوتر (<bdi>adb</bdi> و<bdi>Android Studio</bdi> و<bdi>scrcpy</bdi>).</li>
<li class="usb-step"><b>احصل على ملف صوفا تيوب.</b>
<p id="usb-list-msg" class="usb-msg" hidden></p>
<div class="row"><button class="btn" id="usb-get" type="button" disabled>تجهيز الملف</button></div>
<div id="usb-pick-box" hidden>
<div class="row"><a class="btn ghost" id="usb-download" href="#" download>تنزيل صوفا تيوب (<bdi>apk</bdi>)</a></div>
<div class="row"><label for="usb-file">ثم اختر الملف الذي نزّلته:</label> <input type="file" id="usb-file" accept=".apk,application/vnd.android.package-archive"></div>
</div>
<p id="usb-file-msg" class="usb-msg" hidden></p></li>
<li class="usb-step"><b>صِل الجهاز وثبّت.</b> تفتح قائمة في المتصفح: اختر الجهاز ثم «اتصال» (<bdi>Connect</bdi>).
<div class="row"><button class="btn" id="usb-go" type="button" disabled>الاتصال بالجهاز والتثبيت والإعداد</button></div>
<progress id="usb-bar" max="1" value="0" hidden></progress>
<p id="usb-msg" class="usb-msg" role="status" aria-live="polite" hidden></p></li>
<li class="usb-step"><b>على التلفاز:</b> يسأل «<bdi>Allow USB debugging?</bdi>» (السماح بتصحيح أخطاء USB). انتقل إلى <b><bdi>Allow</bdi></b> (سماح) بجهاز التحكم واضغط OK. يُطرح هذا السؤال في كل زيارة، لأن الصفحة لا تحفظ مفتاحًا على هذا الكمبيوتر، فلا حاجة إلى تفعيل «<bdi>Always allow from this computer</bdi>».
{pics_allow(lang, L)}</li>
<li class="usb-step">ترسل الصفحة صوفا تيوب وتثبّته، ثم تُعِدّه (انظر أدناه) وتفتحه على التلفاز، وتعرض سطرًا لكل إعداد. إن كان صوفا تيوب بالنسخة نفسها على الجهاز، فلا يُرسل من جديد بل يُعَدّ فقط. بعد «تم» يمكنك نزع الكابل، وإيقاف تصحيح أخطاء USB من خيارات المطوّرين.</li>
</ol>
</div>

<h2>ما الذي تضبطه الصفحة على الجهاز</h2>
<p>هي الإعدادات نفسها التي تفعّلها بنفسك من قوائم التلفاز بعد التثبيت بطرق أخرى:</p>
<ul>
<li><b>جهاز التحكم في التلفاز كله</b> (خدمة إمكانية الوصول في صوفا تيوب): ليتحكم الهاتف في التلفاز خارج YouTube أيضًا. تبقى خدمات إمكانية الوصول الأخرى (مثل <bdi>TalkBack</bdi>) كما هي.</li>
<li><b>يعيد تشغيل جهاز التحكم في التلفاز كله بنفسه</b> إن أوقفه النظام.</li>
<li><b>يثبّت تحديثاته بنفسه</b> («تثبيت التطبيقات غير المعروفة» لصوفا تيوب).</li>
<li><b>يعرض الملاحظات فوق التطبيقات الأخرى</b> (العرض فوق التطبيقات الأخرى).</li>
</ul>
<p>إن لم ينجح أحدها، تقول الصفحة ذلك، ويمكنك تفعيله لاحقًا من إعدادات صوفا تيوب. ويمكن إيقاف كل منها من إعدادات التلفاز.</p>

<h2>الأمان والخصوصية</h2>
<ul>
<li>كل شيء يحدث في هذا المتصفح: لا خادم بين الكمبيوتر والجهاز.</li>
<li>قبل التثبيت يُتحقَّق من توقيع قائمة الإصدار (<bdi>version.json</bdi>) بمفتاح صوفا تيوب، ومن حجم الملف وبصمته (<bdi>sha256</bdi>).</li>
<li>لا تغيّر الصفحة على الجهاز إلا صوفا تيوب والإعدادات الأربعة أعلاه.</li>
<li>لا تحفظ الصفحة مفتاحًا على هذا الكمبيوتر، لذلك يسأل التلفاز في كل زيارة. وإن كنت قد اخترت «<bdi>Always allow from this computer</bdi>»، فلإلغائه: خيارات المطوّرين ← <bdi>Revoke USB debugging authorizations</bdi>.</li>
<li>تستخدم الصفحة مكتبة <a href="https://github.com/yume-chan/ya-webadb"><bdi>Tango (ya-webadb)</bdi></a> برخصة <a href="/usb/tango-adb-LICENSE.txt"><bdi>MIT</bdi></a>، منسوخة على هذا الموقع.</li>
</ul>
<p class="meta">تعمل في <bdi>Google Chrome</bdi> و<bdi>Microsoft Edge</bdi> على <bdi>Windows</bdi> و<bdi>Mac</bdi> ولينكس وكروم بوك. لا تعمل في فايرفوكس وسفاري ولا على آيفون (لا يدعم أيٌّ منها WebUSB).</p>
{script}'''
    return f'''{STYLE}
<h1>Install and set up from this computer over USB</h1>
<p class="lead">For Android TV boxes whose USB port can talk to a computer, such as Chromecast with Google TV and Nvidia Shield TV: Chrome or Edge installs Sofa Tube over a cable, then sets everything Sofa Tube needs on the TV. You press "Allow" once on the TV; no menus to open, no Downloader.</p>
<div class="note" role="note"><p><b>For separate boxes only, not TV sets.</b> TV sets with Android TV built in (such as TCL, Sony, Philips and Hisense) have USB ports that cannot talk to a computer, so this page does not work with them. For those: <a href="{setup}">the Sofa Tube app on your phone or computer</a> or <a href="{inst}#android">the Downloader way</a>.</p>
<p><b>Not yet tried on a real box over a cable.</b> Tested with a simulated USB box and the Google TV emulator, and the same setup on a real Android TV (TCL) over the network instead of a cable. If it does not work, use one of the two ways above, and tell us what happened.</p></div>
<p id="usb-browser" class="usb-msg" hidden></p>
<noscript><p class="usb-msg bad">This page needs JavaScript.</p></noscript>

<h2>Boxes and cable</h2>
<div class="usb-boxes">
<div class="card"><h3>Chromecast with Google TV (4K and HD)</h3>
<p>Its only USB-C port (the power port) to the computer, with a cable that carries data (USB-A to USB-C, or USB-C to USB-C). The box runs on the computer's power meanwhile: if it restarts or does not start, use another USB port of the computer or a powered USB hub.</p></div>
<div class="card"><h3>Nvidia Shield TV Pro (2019) and Shield TV (2017)</h3>
<p>A USB-A to USB-A cable from the computer to one of the box's USB ports (if the box is not seen, try the other port). The box stays on its own power. The tube-shaped Shield TV (2019) has no USB port.</p></div>
<div class="card"><h3>Other Android TV boxes</h3>
<p>A box with a USB OTG port, or a port marked for a computer, may work: try it, and if it does not appear in the browser's list, its port does not accept a computer. The USB ports of TV sets and of most Fire TV devices cannot talk to a computer this way.</p></div>
</div>

<h2>Steps</h2>
<div id="usb-app">
<ol class="steps">
<li class="usb-step"><b>Turn on USB debugging on the box</b> (once).
<ul>
<li>Google TV and Chromecast: <b>Settings → System → About</b>. Move to <b>Android TV OS build</b> and press OK seven times, until "You are now a developer". Then <b>Settings → System → Developer options → USB debugging</b>: on.</li>
<li>Shield: <b>Settings → Device Preferences → About → Build</b> seven times, then <b>Device Preferences → Developer options → USB debugging</b>: on.</li>
</ul>
{pics_debug(lang, L)}</li>
<li class="usb-step"><b>Connect the cable</b> as above. Close other programs on this computer that use Android devices (adb, Android Studio, scrcpy).</li>
<li class="usb-step"><b>Get the Sofa Tube file.</b>
<p id="usb-list-msg" class="usb-msg" hidden></p>
<div class="row"><button class="btn" id="usb-get" type="button" disabled>Get the file</button></div>
<div id="usb-pick-box" hidden>
<div class="row"><a class="btn ghost" id="usb-download" href="#" download>Download Sofa Tube (.apk)</a></div>
<div class="row"><label for="usb-file">Then choose the downloaded file:</label> <input type="file" id="usb-file" accept=".apk,application/vnd.android.package-archive"></div>
</div>
<p id="usb-file-msg" class="usb-msg" hidden></p></li>
<li class="usb-step"><b>Connect the box and install.</b> The browser opens a list: choose the box, then <b>Connect</b>.
<div class="row"><button class="btn" id="usb-go" type="button" disabled>Connect, install and set up</button></div>
<progress id="usb-bar" max="1" value="0" hidden></progress>
<p id="usb-msg" class="usb-msg" role="status" aria-live="polite" hidden></p></li>
<li class="usb-step"><b>On the TV:</b> it asks "Allow USB debugging?". Move to <b>Allow</b> with the remote and press OK. It asks again on each visit, because the page keeps no key on this computer, so there is no need to tick "Always allow from this computer".
{pics_allow(lang, L)}</li>
<li class="usb-step">The page sends and installs Sofa Tube, sets it up (below) and opens it on the TV, with one line per setting. If the same Sofa Tube version is already on the box, nothing is sent again; it is only set up. After "Done" you can unplug the cable and turn USB debugging off again in Developer options.</li>
</ol>
</div>

<h2>What the page sets on the box</h2>
<p>The same settings you would turn on yourself in the TV's menus after installing another way:</p>
<ul>
<li><b>Whole-TV remote</b> (Sofa Tube's accessibility service): the phone controls the TV outside YouTube too. Other accessibility services (such as TalkBack) stay as they are.</li>
<li><b>Turns the whole-TV remote back on by itself</b> if the system stops it.</li>
<li><b>Installs its own updates</b> ("Install unknown apps" for Sofa Tube).</li>
<li><b>Shows notes over other apps</b> ("Display over other apps").</li>
</ul>
<p>If one does not work, the page says so, and you can turn it on later in Sofa Tube's settings. Each can be turned off again in the TV's settings.</p>

<h2>Safety and privacy</h2>
<ul>
<li>Everything happens in this browser: no server between the computer and the box.</li>
<li>Before installing, the page checks the release list's (version.json) signature with Sofa Tube's key, and the file's size and checksum (sha256).</li>
<li>The page changes nothing on the box but Sofa Tube and the four settings above.</li>
<li>The page keeps no key on this computer, so the TV asks on each visit. If you did tick "Always allow from this computer", to remove it: Developer options → Revoke USB debugging authorizations.</li>
<li>The page uses <a href="https://github.com/yume-chan/ya-webadb">Tango (ya-webadb)</a>, <a href="/usb/tango-adb-LICENSE.txt">MIT licence</a>, copied onto this site.</li>
</ul>
<p class="meta">Works in Google Chrome and Microsoft Edge on Windows, Mac, Linux and Chromebook. Not in Firefox or Safari, and not on an iPhone (none of them has WebUSB).</p>
{script}'''
