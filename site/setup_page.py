# The /setup page: the first install from a phone or computer. Since 0.9.7 there is no separate Setup app on
# Android or Windows (owner 2026-12-07): the one Sofa Tube app sets up the TV (Add a TV -> It doesn't have Sofa Tube
# yet) and is the remote and sharing app too; on a Mac that is Sofa Tube for Mac (Sofa Tube.app, a test file in
# 0.9.7; its first-open text is FIRST_OPEN of tools/setup/app/mac.mjs in the code repo). What the person sees the first time
# (the files are not signed yet) and what the app asks on each TV.
# Called from build.py (page(lang, 'setup/', ...)). Arabic wording follows docs/ARABIC.md of the
# code repo and the Setup app's own texts. Layout: the detected device's card comes first and is
# marked; every other way stays visible (works without JavaScript too).


# Real screens (0.9.7): Setup in the Sofa Tube Windows app (its page rendered in headless Chromium from the
# app's own states, example addresses 192.168.1.20-22) and the released Android phone app on an emulator
# driving LG's webOS TV Emulator (address 10.0.2.2). Files in docs/assets/shots/{en,ar}/setup_*.jpg; how
# they were made: site/NOTES-newcomer.md.
PICS = {
    'pc': [('setup_pc_tvs', 720, 796, '1. Pick your TV, or type its address', '1. اختر تلفازك أو اكتب عنوانه'),
           ('setup_pc_yes', 720, 1287, '2. The app says what to do on the TV, here: type the code it shows', '2. يقول التطبيق ما تفعله على التلفاز، هنا: اكتب الرمز الذي يعرضه'),
           ('setup_pc_done', 720, 1267, '3. Done: scan the code for the phone remote', '3. انتهى: امسح الرمز لجهاز التحكم من الهاتف')],
    'phone': [('setup_phone_address', 390, 701, "Type the TV's address if it is not in the list", 'اكتب عنوان التلفاز إن لم يكن في القائمة'),
              ('setup_phone_yes', 390, 816, 'Press YES on the TV when it asks', 'اضغط YES على التلفاز حين يسأل'),
              ('setup_phone_done', 390, 671, 'Sofa Tube runs: open the phone remote', 'صوفا تيوب يعمل: افتح جهاز التحكم من الهاتف')],
}


def _fig(lang, L, f, w, h, ce, ca, cls=''):
    cap = L(lang, ce, ca)
    return (f'<figure{cls}><img src="/assets/shots/{lang}/{f}.jpg" alt="{cap}" width="{w}" height="{h}" loading="lazy" '
            f'decoding="async"><figcaption>{cap}</figcaption></figure>')


def what_you_see(lang, L):
    pc = ''.join(_fig(lang, L, *x) for x in PICS['pc'])
    ph = ''.join(_fig(lang, L, *x) for x in PICS['phone'])
    if lang == 'ar':
        return f'''<h2 id="what-you-see">ما الذي تراه</h2>
<h3>على الكمبيوتر</h3>
<div class="shots free">{pc}</div>
<h3>على هاتف <bdi>Android</bdi></h3>
<div class="phones">{ph}</div>
<p class="meta">شاشات حقيقية من خطوات الإعداد في <bdi>0.9.6</bdi> (قبل أن يصير جزءًا من تطبيق صوفا تيوب) مع محاكي تلفاز LG، ولذلك يظهر عنوان المحاكي (<bdi>127.0.0.1</bdi> و<bdi>10.0.2.2</bdi>)؛ وعلى تلفازك يظهر عنوانه هو.</p>'''
    return f'''<h2 id="what-you-see">What you see</h2>
<h3>On the computer</h3>
<div class="shots free">{pc}</div>
<h3>On an Android phone</h3>
<div class="phones">{ph}</div>
<p class="meta">Real screens of the setup steps in 0.9.6 (before they became part of the Sofa Tube app) with LG's webOS TV Emulator, so they show the emulator's address (127.0.0.1, 10.0.2.2); with your TV you see its own address.</p>'''


def atv_pic(lang, L):
    # Google TV emulator: the TV's own remote service asks for pairing (Setup typed 127.0.0.1, run on the TV)
    return ('<div class="shots free one">' + _fig(lang, L, 'setup_atv_code', 720, 425,
            'On the TV: the pairing code; type it on the phone or computer, not on the TV', 'على التلفاز: رمز الربط؛ اكتبه على الهاتف أو الكمبيوتر، لا على التلفاز') + '</div>')


def lg_pic(lang, L):
    return ('<div class="shots free one">' + _fig(lang, L, 'setup_lg_yes', 980, 316,
            'On the TV: LG asks once, press YES', 'على التلفاز: يسأل تلفاز LG مرة واحدة، فاضغط YES') + '</div>')


def setup_page(lang, ver, L, url):
    rel = f'https://github.com/sofatube/sofatube.github.io/releases/download/v{ver}/'
    # since 0.9.7 Setup for Windows is Sofa Tube for Windows (docs/release.md of the code repo)
    win = rel + f'SofaTube-{ver}-Windows.exe'
    # and on a Mac it is Sofa Tube for Mac (Sofa Tube.app, tools/setup/app/build.mjs)
    mac = rel + f'SofaTube-{ver}-Mac.zip'
    # the Android phone app holds Setup (platform/share-android/build.sh builds platform/setup-android into it)
    apk = rel + f'SofaTube-{ver}-AndroidPhone.apk'
    inst = url(lang, 'install/')
    usb = url(lang, 'usb/')
    script = '''<script>
(function () {
  var ua = navigator.userAgent || '';
  var plat = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || '';
  var kind = /android/i.test(ua) ? 'android-phone'
    : /iphone|ipad|ipod/i.test(ua) || (/mac/i.test(plat) && navigator.maxTouchPoints > 1) ? 'iphone'
    : /win/i.test(plat) ? 'windows'
    : /mac/i.test(plat) ? 'mac' : '';
  if (!kind) return;
  var card = document.getElementById(kind === 'windows' || kind === 'mac' ? 'computer' : kind);
  var box = document.getElementById('setup-ways');
  if (card && box) { box.insertBefore(card, box.firstChild); card.classList.add('mine'); }
  var tag = document.getElementById('tag-' + kind);
  if (tag) tag.style.display = "";
  if (kind === 'mac') {
    var w = document.getElementById('btn-win'), m = document.getElementById('btn-mac');
    if (w && m) { w.className = 'btn ghost'; m.className = 'btn'; m.parentNode.insertBefore(m, w); }
  }
})();
</script>
<style>
#setup-ways .card.mine { border: 2px solid var(--orange); }
#setup-ways { display: flex; flex-direction: column; gap: 14px; margin: 14px 0 22px; }
</style>'''
    if lang == 'ar':
        return f'''<h1>ثبّت صوفا تيوب على تلفازك من هاتفك أو الكمبيوتر</h1>
<p class="lead">نزّل تطبيق صوفا تيوب على هاتف <bdi>Android</bdi> أو كمبيوتر <bdi>Windows</bdi>، وافتحه، واختر <b>«إضافة تلفاز»</b> ثم <b>«صوفا تيوب غير مثبّت عليه بعد»</b>: يثبّت التطبيق صوفا تيوب على التلفاز. ويجد التطبيق التلفاز على شبكة الواي فاي نفسها وينفّذ الخطوات عنك. لن تكتب شيئًا على التلفاز: الرموز والروابط وتسجيلات الدخول تُكتب على الهاتف أو الكمبيوتر، ويرسلها التطبيق إلى التلفاز بطريقة التحكم الخاصة بالشركة المصنّعة للتلفاز. والتطبيق نفسه هو بعد ذلك جهاز التحكم وأداة مشاركة الشاشة.</p>
<p class="meta">الإصدار <bdi>{ver}</bdi> · يعمل مع <bdi>Android TV</bdi> و<bdi>Google TV</bdi> وLG و<bdi>Samsung</bdi>. التلفاز والكمبيوتر (أو الهاتف) على شبكة الواي فاي نفسها.</p>

<div id="setup-ways">
<div class="card" id="android-phone"><h3>هاتف <bdi>Android</bdi> <span class="tag" id="tag-android-phone" style="display:none">جهازك</span></h3>
<p>تطبيق صوفا تيوب للهاتف (<bdi>Android 7</bdi> وأحدث): لا حاجة إلى كمبيوتر. افتحه، واختر <b>«إضافة تلفاز»</b> ثم <b>«صوفا تيوب غير مثبّت عليه بعد»</b>.</p>
<div class="row"><a class="btn" href="{apk}">تنزيل صوفا تيوب للهاتف (ملف apk، نحو <bdi>0.4 MB</bdi>)</a></div>
<p class="meta">في المرة الأولى يطلب <bdi>Android</bdi> السماح للمتصفح بتثبيت التطبيقات: اضغط <b>«الإعدادات»</b>، وفعّل <b>«السماح من هذا المصدر»</b>، ثم ارجع واضغط <b>«تثبيت»</b>.</p></div>

<div class="card" id="computer"><h3>كمبيوتر <bdi>Windows</bdi> أو <bdi>Mac</bdi> <span class="tag" id="tag-windows" style="display:none">جهازك</span><span class="tag" id="tag-mac" style="display:none">جهازك</span></h3>
<p><b><bdi>Windows</bdi>:</b> صوفا تيوب لنظام <bdi>Windows</bdi>، ملف واحد دون تثبيت. افتحه، واختر <b>«إضافة تلفاز…»</b> ثم <b>«صوفا تيوب غير مثبّت عليه بعد»</b>. يحتاج إلى <bdi>.NET 8 Desktop Runtime</bdi> المجاني من Microsoft؛ ويعرض Windows تنزيله عند أول تشغيل إن لم يكن موجودًا. <b><bdi>Mac</bdi>:</b> صوفا تيوب لكمبيوتر <bdi>Mac</bdi> (نسخة تجريبية لم تُجرَّب بعد على جهاز <bdi>Mac</bdi> حقيقي، ونبحث عمّن يجرّبها)، <bdi>macOS 11</bdi> أو أحدث: يثبّت صوفا تيوب على التلفاز، ثم يكون التطبيق نفسه: أجهزة التلفاز لديك، وجهاز التحكم لكل تلفاز، ومشاركة الشاشة في <bdi>Chrome</bdi> أو <bdi>Edge</bdi>.</p>
<div class="row"><a class="btn" id="btn-win" href="{win}"><bdi>Windows 10</bdi> و11 (ملف exe، نحو <bdi>1 MB</bdi>)</a> <a class="btn ghost" id="btn-mac" href="{mac}"><bdi>Mac</bdi> (zip)</a></div>
<p class="meta">قد يقول <bdi>Windows</bdi> إنه حمى الكمبيوتر الخاص بك: انقر <b>«مزيد من المعلومات»</b> (More info) ثم <b>«التشغيل على أي حال»</b> (Run anyway). أبقِ النافذة مفتوحة حتى يعمل صوفا تيوب على التلفاز. لفتح نسخة <bdi>Mac</bdi> أول مرة: <a href="#first-open">انظر أدناه</a>.</p></div>

<div class="card" id="iphone"><h3>آيفون أو آيباد فقط؟ <span class="tag" id="tag-iphone" style="display:none">جهازك</span></h3>
<p>لا يسمح متجر آبل بتطبيق يثبّت تطبيقات على التلفاز. استخدم جهاز كمبيوتر (<bdi>Windows</bdi> أو <bdi>Mac</bdi>) على شبكة الواي فاي نفسها مرة واحدة، أو هاتف <bdi>Android</bdi>. بعد التثبيت يعمل جهاز التحكم من الآيفون في المتصفح (<a href="/remote/"><bdi>sofatube.github.io/remote</bdi></a>)، ويرسل الصور والفيديوهات إلى التلفاز؛ أما مشاركة شاشة الآيفون فلا تعمل من Safari.</p>
<p class="meta">أرسل رابط هذه الصفحة إلى الكمبيوتر: <bdi>sofatube.github.io/ar/setup/</bdi></p></div>
<div class="card" id="usb"><h3>جهاز <bdi>Android TV</bdi> فيه منفذ USB: التثبيت والإعداد من هذا الكمبيوتر</h3>
<p>جهاز مثل <bdi>Chromecast with Google TV</bdi> أو <bdi>Nvidia Shield TV</bdi>، وكابل USB، و<bdi>Chrome</bdi> أو <bdi>Edge</bdi>: يثبّت المتصفح صوفا تيوب عبر الكابل ويضبط كل إعداداته على التلفاز، وتضغط «<bdi>Allow</bdi>» مرة واحدة على التلفاز. لا يعمل مع أجهزة التلفاز التي فيها <bdi>Android TV</bdi> مدمجًا (مثل TCL وسوني)، فمنافذ USB فيها لا تتصل بالكمبيوتر. لم يُجرَّب بعد على جهاز حقيقي عبر كابل.</p>
<div class="row"><a class="btn ghost" href="{usb}">التثبيت والإعداد عبر USB</a></div></div>
</div>

<h2 id="first-open">أول مرة تفتح فيها الملف</h2>
<p>الملفات غير موقّعة بعد (التوقيع يُظهر اسم شخص، وصوفا تيوب ينشر باسمه فقط). لذلك يحذّر النظام مرة واحدة:</p>
<ul>
<li><b><bdi>Windows</bdi>:</b> قد يقول المتصفح إن الملف «لا يُنزَّل عادةً»: اختر <b>«الاحتفاظ»</b> (Keep). ثم تقول نافذة <bdi>Microsoft Defender SmartScreen</bdi> «حمى Windows جهاز الكمبيوتر»: انقر <b>«مزيد من المعلومات»</b> (More info) ثم <b>«التشغيل على أي حال»</b> (Run anyway). إذا سأل جدار الحماية، فاسمح بالشبكات <b>الخاصة</b>.</li>
<li><b><bdi>Mac</bdi>:</b> انقر نقرًا مزدوجًا على ملف zip إن لم يُفكّ ضغطه بعد، وانقل <bdi>Sofa Tube</bdi> إلى مجلد التطبيقات (Applications) إن أردت. انقر بزر الفأرة الأيمن (أو مع الضغط على Control) على <bdi>Sofa Tube</bdi> واختر <b>«فتح»</b> (Open)، ثم «فتح» مرة أخرى. في <bdi>macOS 15</bdi> وما بعده: إذا قال إن <bdi>Apple</bdi> لم تستطع التحقق منه، فانقر <b>«تم»</b> (Done)، وافتح <b>إعدادات النظام ← الخصوصية والأمن</b>، وانزل إلى «الأمن»، وانقر <b>«الفتح على أي حال»</b> (Open Anyway) بجانب <bdi>Sofa Tube</bdi>، ثم «فتح»، وأكّد بكلمة مرور جهاز <bdi>Mac</bdi>. إذا لم يكن <bdi>Node.js</bdi> على جهاز <bdi>Mac</bdi>، يطلب صوفا تيوب مرة واحدة، في نافذة، تنزيله من <bdi>nodejs.org</bdi> (نحو <bdi>50 MB</bdi>). وإذا سأل <bdi>macOS</bdi> هل يُسمح لصوفا تيوب بالعثور على الأجهزة في شبكتك المحلية، فانقر <b>«السماح»</b> (Allow). ثم تُفتح صفحته في المتصفح، وبعد ذلك افتح صوفا تيوب مثل أي تطبيق.</li>
<li><b><bdi>Android</bdi>:</b> السماح بتثبيت التطبيقات للمتصفح مرة واحدة (أعلاه).</li>
</ul>

{what_you_see(lang, L)}

<h2>ما يطلبه التثبيت على كل تلفاز</h2>
<section class="tv-section" id="setup-android">
<h3><bdi>Android TV</bdi> · <bdi>Google TV</bdi></h3>
<ol class="steps">
<li>اختر التلفاز في التطبيق. يعرض التلفاز رمزًا من 6 خانات: اكتبه في التطبيق (لا على التلفاز).</li>
<li>يفتح التطبيق تطبيق <b>Downloader</b> ويكتب الرابط وينزّل صوفا تيوب. إن لم يكن Downloader مثبّتًا، ثبّته من متجر التلفاز (زر البحث الصوتي يجده دون كتابة).</li>
<li>على شاشة التثبيت في <bdi>Android</bdi>: انتقل إلى <b>«تثبيت»</b> (INSTALL) بزر سهم واضغط OK. هذه الضغطة لجهاز تحكم التلفاز وحده. في المرة الأولى قد يطلب التلفاز السماح لـDownloader بتثبيت التطبيقات.</li>
<li>يفتح التطبيق صوفا تيوب على التلفاز ويعرض رمز QR لجهاز التحكم من الهاتف.</li>
</ol>
{atv_pic(lang, L)}</section>
<section class="tv-section" id="setup-lg">
<h3>تلفاز LG ‏(webOS)</h3>
<ol class="steps">
<li>اضغط <b>YES</b> على التلفاز حين يسأل عن السماح لصوفا تيوب (مرة واحدة).</li>
<li>يفتح التطبيق تطبيق <b>Developer Mode</b> (أو صفحته في متجر LG ليُثبَّت). سجّل الدخول بحساب مطوّر LG المجاني (يُنشأ في المتصفح على <a href="https://webostv.developer.lge.com/">webostv.developer.lge.com</a>): اختر المربع على التلفاز بزر OK، واكتب في التطبيق.</li>
<li>فعّل <b>Dev Mode Status</b> (يُعاد تشغيل التلفاز)، ثم <b>Key Server</b>.</li>
<li>اكتب في التطبيق عبارة المرور (Passphrase) الظاهرة على التلفاز: يثبّت التطبيق صوفا تيوب (بجزأيه) بنفسه ثم يفتحه.</li>
</ol>
<p class="meta">لم يُجرَّب بعد على تلفاز <bdi>LG</bdi> حقيقي (على المحاكي فقط). على <bdi>LG</bdi> لصوفا تيوب أيقونة واحدة تشغّل جزءًا مساعدًا صغيرًا ثم جزء YouTube. وبعد إعادة تشغيل التلفاز تنتظر ميزات الاستخدام من خارج المنزل والعائلة حتى يُفتح صوفا تيوب من أيقونته من جديد.</p>
{lg_pic(lang, L)}
<p class="meta">لجلسة وضع المطوّر مدة تنتهي: <a href="{inst}#lg-update">كيف تبقى صالحة</a>.</p></section>
<section class="tv-section" id="setup-samsung">
<h3>تلفاز <bdi>Samsung</bdi> ‏(Tizen)</h3>
<ol class="steps">
<li>اختر <b>«سماح»</b> (Allow) على التلفاز حين يسأل عن صوفا تيوب (مرة واحدة).</li>
<li>يفتح التطبيق قائمة التطبيقات، ولا يضغط 1 2 3 4 5 إلا بعد أن يعرف أنها مفتوحة؛ وإلا يعرض لك الخطوات لتنفّذها بجهاز التحكم. في نافذة <b>وضع المطوّر</b> فعّله، واختر مربع <bdi>Host PC IP</bdi> بزر OK فيكتب التطبيق عنوان الهاتف أو الكمبيوتر، ثم OK، ثم أعد تشغيل التلفاز: افصله عن الكهرباء 60 ثانية (لا يكفي وضع الاستعداد).</li>
<li>يثبّت التطبيق صوفا تيوب، ثم يكرر الخطوة السابقة بالعنوان <bdi>127.0.0.1</bdi> (يحتاج إليه صوفا تيوب ليعمل)، ثم يفتحه.</li>
<li>أجهزة <bdi>Samsung</bdi> من 2024 وما بعدها (<bdi>Tizen 8</bdi> وأحدث) لا تقبل إلا تطبيقًا موقَّعًا لذلك التلفاز. يحصل التطبيق على شهادته من <bdi>Samsung</bdi>: اضغط <b>«تسجيل الدخول بحساب <bdi>Samsung</bdi>»</b> وسجّل الدخول مرة واحدة بحساب <bdi>Samsung</bdi> مجاني على صفحة <bdi>Samsung</bdi> نفسها (لا يرى صوفا تيوب كلمة المرور)، ثم أكّد أن الحساب حسابك. يوقّع التطبيق صوفا تيوب لهذا التلفاز ويثبّته. تبقى الشهادة على هاتفك أو الكمبيوتر، فلا تحتاج التحديثات إلى تسجيل الدخول مدة سنة: على هاتف <bdi>Android</bdi> يوقّعها التطبيق ويثبّتها («التحديثات» ← «التوقيع والتثبيت من هذا الهاتف»)؛ واحفظ «نسخة <bdi>Samsung</bdi> الاحتياطية» من «خيارات أخرى». وإن تعذّر شيء، يقول التطبيق السبب بكلمات بسيطة، مع «البدء من جديد» و«نسخ التفاصيل»؛ وطريقة <a href="{inst}#samsung"><bdi>Apps2Samsung</bdi></a> في «خيارات أخرى».</li>
</ol>
<p class="meta">جُرِّبت طريقة الشهادة على تلفاز <bdi>Samsung</bdi> حقيقي من 2024 (<bdi>Tizen 8</bdi>) في مختبر <bdi>Samsung</bdi> للاختبار عن بُعد: التثبيت، وجهاز التحكم من الهاتف، ومشاركة بدقة <bdi>1080p</bdi>، والعرض المباشر للشاشة كلها، وفحص التلفاز. وجُرِّبت طريقة التثبيت حتى 2023 من الكمبيوتر على أجهزة المختبر. ولم يُؤكَّد الإعداد لأجهزة 2024 وما بعدها من تطبيق الهاتف بعد على تلفاز حقيقي في المنزل.</p></section>

<h2>الخصوصية</h2>
<ul>
<li>يعمل التثبيت على جهازك وحده. ويُحفظ الربط بالتلفاز على هذا الجهاز.</li>
<li>ما تكتبه للتلفاز (مثل حساب مطوّر LG) يُرسل إلى التلفاز مباشرة ولا يُحفظ.</li>
<li>ملفات صوفا تيوب تُنزَّل من صفحة الإصدار، ويتحقّق التطبيق من توقيع قائمة الإصدار ومن بصمة كل ملف قبل أن يصل إلى التلفاز.</li>
</ul>
<p>تفضّل التثبيت بنفسك؟ <a href="{inst}">خطوات التثبيت مع الفيديوهات</a>.</p>
{script}'''
    return f'''<h1>Install Sofa Tube on your TV from your phone or computer</h1>
<p class="lead">Get the Sofa Tube app on an Android phone or a Windows computer, open it, choose <b>Add a TV</b>, then <b>It doesn't have Sofa Tube yet</b>: the app installs Sofa Tube on the TV. It finds the TV on the same Wi-Fi and does the steps for you. You never type on the TV: codes, links and logins are typed on the phone or computer, and the app sends them to the TV with the TV maker's own remote protocol. Afterwards the same app is your remote and shares your screen.</p>
<p class="meta">Version {ver} · for Android TV, Google TV, LG and Samsung. The TV and the computer (or phone) on the same Wi-Fi.</p>

<div id="setup-ways">
<div class="card" id="android-phone"><h3>Android phone <span class="tag" id="tag-android-phone" style="display:none">Your device</span></h3>
<p>The Sofa Tube app for the phone (Android 7 or newer): no computer needed. Open it, choose <b>Add a TV</b>, then <b>It doesn't have Sofa Tube yet</b>.</p>
<div class="row"><a class="btn" href="{apk}">Download Sofa Tube for the phone (.apk, about 0.4 MB)</a></div>
<p class="meta">The first time, Android asks to allow your browser to install apps: tap <b>Settings</b>, turn on <b>Allow from this source</b>, go back and tap <b>Install</b>.</p></div>

<div class="card" id="computer"><h3>Windows or Mac computer <span class="tag" id="tag-windows" style="display:none">Your device</span><span class="tag" id="tag-mac" style="display:none">Your device</span></h3>
<p><b>Windows:</b> Sofa Tube for Windows, one file, nothing to install. Open it, choose <b>Add a TV…</b>, then <b>It doesn't have Sofa Tube yet</b>. It needs Microsoft's free .NET 8 Desktop Runtime; Windows offers to get it at the first start if it is missing. <b>Mac:</b> Sofa Tube for Mac (test version, not yet tried on a real Mac; testers wanted), macOS 11 or newer: it sets up Sofa Tube on the TV, then is the app: your TVs, each TV's remote, and Share screen in Chrome or Edge.</p>
<div class="row"><a class="btn" id="btn-win" href="{win}">Windows 10 and 11 (.exe, about 1 MB)</a> <a class="btn ghost" id="btn-mac" href="{mac}">Mac (.zip)</a></div>
<p class="meta">Windows may say it protected your PC: click <b>More info</b>, then <b>Run anyway</b>. Keep the window open until Sofa Tube runs on the TV. Opening the Mac version the first time: <a href="#first-open">see below</a>.</p></div>

<div class="card" id="iphone"><h3>Only an iPhone or iPad? <span class="tag" id="tag-iphone" style="display:none">Your device</span></h3>
<p>Apple's App Store allows no app that installs apps on a TV. Use a Windows or Mac computer on the same Wi-Fi once, or an Android phone. After the install, the phone remote works on the iPhone in the browser (<a href="/remote/">sofatube.github.io/remote</a>) and sends photos and videos to the TV; sharing the iPhone's screen does not work from Safari.</p>
<p class="meta">Send this page's link to the computer: sofatube.github.io/setup/</p></div>
<div class="card" id="usb"><h3>Android TV box with a USB port: install and set up from this computer</h3>
<p>A box such as Chromecast with Google TV or Nvidia Shield TV, a USB cable and Chrome or Edge: the browser installs Sofa Tube over the cable and sets every setting it needs on the TV; you press "Allow" once on the TV. It does not work with TV sets that have Android TV built in (such as TCL and Sony): their USB ports cannot talk to a computer. Not yet tried on a real box over a cable.</p>
<div class="row"><a class="btn ghost" href="{usb}">Install and set up over USB</a></div></div>
</div>

<h2 id="first-open">The first time you open it</h2>
<p>The files are not signed yet (a signature would show a person's name; Sofa Tube publishes only as Sofa Tube). So the system warns once:</p>
<ul>
<li><b>Windows:</b> the browser may say the file "isn't commonly downloaded": choose <b>Keep</b>. Then Microsoft Defender SmartScreen says "Windows protected your PC": click <b>More info</b>, then <b>Run anyway</b>. If Windows Firewall asks, allow <b>private networks</b>.</li>
<li><b>Mac:</b> double-click the zip if it is not unzipped yet, and move <b>Sofa Tube</b> to Applications if you like. Right-click (or Control-click) <b>Sofa Tube</b> and choose <b>Open</b>, then <b>Open</b> again. On macOS 15 and later, if it says Apple could not check it: click <b>Done</b>, open <b>System Settings → Privacy &amp; Security</b>, scroll down to Security, click <b>Open Anyway</b> next to Sofa Tube, then <b>Open</b>, and confirm with your Mac password. If the Mac has no Node.js, Sofa Tube asks once, in a dialog, to get it from nodejs.org (about 50 MB). If macOS asks whether Sofa Tube may find devices on your local network, click <b>Allow</b>. Its page then opens in your browser; later, open Sofa Tube like any app.</li>
<li><b>Android:</b> allow the browser to install apps once (above).</li>
</ul>

{what_you_see(lang, L)}

<h2>What the install asks on each TV</h2>
<section class="tv-section" id="setup-android">
<h3>Android TV · Google TV</h3>
<ol class="steps">
<li>Pick the TV in the app. The TV shows a 6-character code: type it in the app (not on the TV).</li>
<li>The app opens the <b>Downloader</b> app, types the link and downloads Sofa Tube. If Downloader is not installed, install it from the TV's app store (the voice search button finds it without typing).</li>
<li>On Android's install screen: move to <b>INSTALL</b> with an arrow button and press OK. Only the TV's own remote can do this press. The first time, the TV may ask to allow Downloader to install apps.</li>
<li>The app opens Sofa Tube on the TV and shows the QR code for the phone remote.</li>
</ol>
{atv_pic(lang, L)}</section>
<section class="tv-section" id="setup-lg">
<h3>LG TV (webOS)</h3>
<ol class="steps">
<li>Press <b>YES</b> on the TV when it asks to allow Sofa Tube (once).</li>
<li>The app opens the <b>Developer Mode</b> app (or its LG Content Store page, to install it). Sign in with your free LG developer account (made in a browser at <a href="https://webostv.developer.lge.com/">webostv.developer.lge.com</a>): select the field on the TV with OK and type in the app.</li>
<li>Turn on <b>Dev Mode Status</b> (the TV restarts), then <b>Key Server</b>.</li>
<li>Type the Passphrase the TV shows in the app: it installs Sofa Tube (both of its parts) itself and opens it.</li>
</ol>
<p class="meta">Not yet tried on a real LG TV (only the LG emulator). On LG, Sofa Tube is one icon that starts a small helper part, then the YouTube part. After the TV restarts, the away and family features wait until Sofa Tube is opened from its icon again.</p>
{lg_pic(lang, L)}
<p class="meta">The Developer Mode session runs out: <a href="{inst}#lg-update">how to keep it</a>.</p></section>
<section class="tv-section" id="setup-samsung">
<h3>Samsung TV (Tizen)</h3>
<ol class="steps">
<li>Choose <b>Allow</b> on the TV when it asks about Sofa Tube (once).</li>
<li>The app opens Apps and presses 1 2 3 4 5 only once it knows Apps is open; otherwise it shows you the steps to do with the remote. In the <b>Developer mode</b> window switch it on, select the <b>Host PC IP</b> field with OK (the app types the phone's or computer's address), press OK and restart the TV: unplug it for 60 seconds (standby is not enough).</li>
<li>The app installs Sofa Tube, repeats the step above with <b>127.0.0.1</b> (Sofa Tube needs it to start) and opens it.</li>
<li>Samsung TVs from 2024 on (Tizen 8 and newer) take only an app signed for that TV. The app gets that certificate from Samsung: tap <b>Sign in with Samsung</b> and sign in once with a free Samsung account on Samsung's own page (Sofa Tube never sees the password), then confirm it is your account. The app signs Sofa Tube for this TV and installs it. The certificate stays on your phone or computer, so updates need no sign-in for a year: on an Android phone the app signs and installs them (<b>Updates</b> → <b>Sign and install from this phone</b>); save a <b>Samsung backup</b> from More options. If a step fails, the app says why in plain words, with <b>Start again</b> and <b>Copy details</b>; the <a href="{inst}#samsung">Apps2Samsung route</a> is under More options.</li>
</ol>
<p class="meta">The certificate route was proven on a real 2024 Samsung TV (Tizen 8) in Samsung's Remote Test Lab: install, the phone remote, a 1080p share, whole-screen live view and the TV health check. The route up to 2023 was tried from a computer on the lab's TVs. The phone app's setup for 2024 and newer TVs is not yet confirmed on a real TV at home.</p></section>

<h2>Privacy</h2>
<ul>
<li>The install runs on your own device. The pairing with the TV stays on that device.</li>
<li>What you type for the TV (such as the LG developer account) goes straight to the TV and is not saved.</li>
<li>The Sofa Tube files come from the release page; the app checks the release list's signature and each file's checksum before anything reaches the TV.</li>
</ul>
<p>Rather install by hand? <a href="{inst}">Install steps with videos</a>.</p>
{script}'''
