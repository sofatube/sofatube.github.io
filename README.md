<h1 align="center">
  <img src="docs/icon.png" width="96" alt=""><br>
  Sofa Tube · صوفا تيوب
</h1>

<p align="center">
  A better YouTube app for your TV: no ads, real playback speed, PIN locks, kid mode and prayer times. Your phone is the remote for the whole TV, and your phone's or computer's screen can show on the TV.<br>
  Android TV · Google TV · Fire TV · Samsung (2018 or newer) · LG webOS. English and Arabic. Free, no account.<br>
  <b>Website: <a href="https://sofatube.github.io/">sofatube.github.io</a></b> · <a href="https://sofatube.github.io/setup/">Install from your phone or computer</a> · <a href="https://sofatube.github.io/remote/">Phone remote</a> · <a href="https://sofatube.github.io/news/">Version history</a>
</p>

> [!NOTE]
> **0.9.7 is a test version.** It has run on TV emulators and a few real TVs, not yet on every brand and model. See [What has been tested](#what-has-been-tested).

**[English](#english) · [العربية](#العربية)**

---

## English

### What is Sofa Tube?

- **Watch YouTube your way:** Sofa Tube opens YouTube's own TV page and adds ad blocking and [SponsorBlock](https://sponsor.ajay.app/), playback speed 0.25×–3× with normal pitch, feed filters, My channels without an account, prayer times, night dim and screen off. English and Arabic.
- **Your phone is the remote:** open [sofatube.github.io/remote](https://sofatube.github.io/remote/) (a web app, no app store), tap **Find my TV** and press OK on the TV. Five tabs: Watch · Remote · Show · Family · Settings. Parents can turn on control of the **whole TV**: other apps, inputs, volume, typing and a pointer.
- **Show your screen on the TV:** an Android phone's screen (the Sofa Tube app for Android phones), a window or a screen from **Sofa Tube for Windows** (or the TV as an extra screen), or a tab in Chrome or Edge, plus photos and videos from the phone. The TV asks first and every share is encrypted. On Android TV and Samsung; off on LG until it is checked on a real LG TV.
- **Family:** a PIN, app and video locks, kid mode (allowed hours, family-safe videos, break reminders), a daily TV time across every app, bedtime, and control from away on a parent's phone.

Screenshots and videos: [sofatube.github.io](https://sofatube.github.io/).

Remote: 🟩 **Green** opens the settings. No colour buttons? Use **★ Sofa Tube** in YouTube's sidebar or the ★ button in the player bar.

### Install: the easy way

**[The Sofa Tube app](https://sofatube.github.io/setup/)** on an Android phone (`SofaTube-<ver>-AndroidPhone.apk`) or a Windows computer (`SofaTube-<ver>-Windows.exe`) installs Sofa Tube on the TV over the same Wi-Fi, with nothing typed on the TV (Add a TV → It doesn't have Sofa Tube yet; on a Mac, the install tool `SofaTubeSetup-<ver>-Mac.zip`): it finds the TV and drives it with the TV maker's own remote protocol (Android TV / Google TV, LG, and Samsung up to the 2023 models; on Samsung TVs from 2024 on it prepares the TV and points to Apps2Samsung). Android TV box with a USB port (Chromecast with Google TV, Nvidia Shield TV)? [Install over USB](https://sofatube.github.io/usb/) from Chrome or Edge.

### Or install it yourself: pick your TV

Short links (type them in the TV's **Downloader** app or on your phone):

| Link                              | File                                                  |
| --------------------------------- | ----------------------------------------------------- |
| `sofatube.github.io/tv`       | Sofa Tube Installer for Android TV / Google TV / Fire TV (`.apk`, small; it downloads the ~95 MB app and installs it) |
| `sofatube.github.io/lg`       | LG main app (`.ipk`)                                  |
| `sofatube.github.io/lg-phone` | LG _Sofa Tube Phone_ app (`.ipk`): install this one, it installs Sofa Tube |
| `sofatube.github.io/samsung`  | Samsung app (`.wgt`, install with Apps2Samsung)      |

#### Android TV · Google TV · Fire TV (no computer)

1. On the TV, install **Downloader** (by AFTVnews) from Google Play or the Amazon Appstore.
2. Allow Downloader to install unknown apps:
   - **Android TV / Google TV:** Settings → Apps → Security & restrictions → Unknown sources → Downloader **on**. (Missing? Settings → System → About → press _Android TV OS build_ 7 times, then try again.)
   - **Fire TV:** Settings → My Fire TV → Developer options → Install unknown apps → Downloader **on**. (No Developer options? Settings → My Fire TV → About → press the device name 7 times.)
3. Open Downloader, type **`sofatube.github.io/tv`**, press **Go**.
4. When the download ends: **Install**, then **Open**. This is **Sofa Tube Installer**: it downloads the full Sofa Tube, checks it and installs it. The first time, the TV says the installer may not install apps: choose **Settings**, turn on **Sofa Tube Installer**, press **Back**.

Fallback: copy the `.apk` from the [release](https://github.com/sofatube/sofatube.github.io/releases/latest) to a USB stick and open it with a file manager on the TV.

#### LG TV (webOS) — with an Android phone

1. Uninstall the official **YouTube** app from the TV first (Sofa Tube uses the same app ID, `youtube.leanback.v4`).
2. Create a free LG developer account at [webostv.developer.lge.com](https://webostv.developer.lge.com/).
3. On the TV, install **Developer Mode** from the LG Content Store, open it and sign in. Turn **Dev Mode Status** on (the TV restarts), open it again and turn **Key Server** on. Note the **IP address** and the **passphrase**.
4. On an Android phone on the same Wi-Fi, install **webOS Dev Manager** (Android `.apk` on its [GitHub releases page](https://github.com/webosbrew/dev-manager-desktop/releases/latest)), and add the TV with that IP and passphrase.
5. On the phone, download **`sofatube.github.io/lg-phone`** and install it from webOS Dev Manager. On the TV, open **Sofa Tube Phone** and press **OK** at "Install Sofa Tube": it downloads, checks, installs and opens Sofa Tube (the TV needs internet). To install Sofa Tube yourself instead: `sofatube.github.io/lg`.
6. On the TV, open **Sofa Tube**.

Developer Mode sessions **expire**: open the Developer Mode app now and then and extend the session, or the developer apps stop working.
Fallback: the same steps with [webOS Dev Manager](https://github.com/webosbrew/dev-manager-desktop/releases/latest) on a Windows, Mac or Linux computer.

#### Samsung TV (Tizen 4.0, 2018 or newer) — Android phone, no computer

Sofa Tube is its own app on the TV. You install it once with **Apps2Samsung** (free, MIT) on an Android phone on the same Wi-Fi. No Android phone (iPhone)? Use Apps2Samsung on a Windows or Mac computer: the same steps.

1. **TV:** **Apps**, type **1 2 3 4 5**, **Developer mode** On, **Host PC IP** = the phone's IP address (phone: Settings → Wi-Fi → your network), OK, restart the TV (hold Power).
2. **Phone:** install [Apps2Samsung](https://github.com/Apps2Samsung/Apps2Samsung/releases/latest) (the `-android.apk`; computer: `-win-x64.msi` or the Mac `.dmg`).
3. **Phone:** open **`sofatube.github.io/samsung`**: the Sofa Tube `.wgt` downloads.
4. **Apps2Samsung:** App → **📁 Custom WGT / TPK…** → the Sofa Tube file → **Select TV** → **Download & Install**. Sign in to Samsung if it asks (Tizen 7+, most TVs from 2023 on; once).
5. **TV:** **Apps → 1 2 3 4 5** again, **Host PC IP** = `127.0.0.1` (Arabic menus: `1.0.0.127`), restart the TV.
6. **TV:** open **Sofa Tube** from Apps. If it says "One last step on the TV", follow it.

Already use TizenBrew? Add the NPM module **`sofatube`** instead (Green → NPM). Voice search on Samsung: the search on the phone page's **Watch** tab (🎤). Full steps and troubleshooting: [sofatube.github.io/install](https://sofatube.github.io/install/#samsung).

### What has been tested

| TV | Status for 0.9.7 |
| --- | --- |
| Android TV / Google TV | The final 0.9.7 build fully rechecked on one real Android TV (TCL, Android 11) on 2026-12-07, including screen sharing from Chrome, Sofa Tube for Windows and the Sofa Tube app; also the Google TV emulator. **Other brands untested.** |
| Samsung app (`.wgt`) | During 0.9.7 development, real TVs in Samsung's Remote Test Lab: a 2022 QB80 (Tizen 6.5) and a 2023 QC80 (Tizen 7), including screen sharing and whole-screen live view, and a 2024 Q80D (Tizen 8) with the app signed with a Samsung certificate for that TV. **The final 0.9.7 build is not yet on a real Samsung TV.** Earlier versions: 2025 QN80F, 2020 QT80 and a 2025 Q7F at home. |
| Samsung (TizenBrew, npm `sofatube`) | Samsung emulator only. **Never tried on a real Samsung TV.** |
| LG webOS | LG emulator (webOS 4), including installing Sofa Tube from the Sofa Tube Phone app; earlier versions on a real LG TV. **0.9.7 not yet on a real LG TV**, so screen sharing stays off on LG. |
| Fire TV | **Untested.** |
| Sofa Tube for Windows | One Windows computer, sharing to the real TCL TV and the Google TV emulator (runs of 2 to 3 hours). The computer's sound in a share is not yet checked on a real TV. |
| Sharing from an iPhone, a Mac or Linux | **Not tried yet.** |
| Install with webOS Dev Manager on a phone | **Not tried by us yet.** |

Please report what works and what does not: [open an issue](https://github.com/sofatube/sofatube.github.io/issues) or write to **sofatube.app@proton.me**.

---

<div dir="rtl" lang="ar">

## العربية

### ما صوفا تيوب؟

- **شاهد YouTube كما تريد:** يفتح صوفا تيوب صفحة YouTube الخاصة بالتلفاز ويضيف إليها حجب الإعلانات و<a href="https://sponsor.ajay.app/">SponsorBlock</a>، وسرعة تشغيل من ‎0.25×‎ إلى ‎3×‎ بطبقة صوت طبيعية، وتصفية المحتوى، و«قنواتي» دون حساب، وأوقات الصلاة، والتعتيم الليلي وإطفاء الشاشة. بالعربية والإنجليزية.
- **هاتفك جهاز التحكم:** افتح <a href="https://sofatube.github.io/remote/"><bdi>sofatube.github.io/remote</bdi></a> (تطبيق ويب، دون متجر تطبيقات)، واضغط **«ابحث عن التلفاز»**، ثم OK على التلفاز. خمسة تبويبات: المشاهدة · جهاز التحكم · العرض · العائلة · الإعدادات. ويمكن لأحد الوالدين تفعيل التحكم في **التلفاز كله**: التطبيقات الأخرى ومصادر الإدخال والصوت والكتابة والمؤشر.
- **اعرض شاشتك على التلفاز:** شاشة هاتف <bdi>Android</bdi> (تطبيق صوفا تيوب لهواتف <bdi>Android</bdi>)، أو نافذة أو شاشة من **صوفا تيوب لنظام <bdi>Windows</bdi>** (أو التلفاز شاشةً إضافية)، أو علامة تبويب في Chrome أو Edge، والصور والفيديوهات من الهاتف. يسألك التلفاز أولًا، وكل مشاركة مشفّرة. على <bdi>Android TV</bdi> و<bdi>Samsung</bdi>؛ ومتوقفة على LG إلى أن تُجرَّب على تلفاز LG حقيقي.
- **العائلة:** الرمز السري، وقفل التطبيق والفيديو، ووضع الأطفال (الساعات المسموح بها، والفيديوهات الآمنة للعائلة، والتذكير بالاستراحة)، ووقت التلفاز اليومي في كل التطبيقات، ووقت النوم، والتحكم من خارج المنزل من هاتف أحد الوالدين.

لقطات الشاشة والفيديوهات: <a href="https://sofatube.github.io/ar/"><bdi>sofatube.github.io/ar</bdi></a>.

جهاز التحكم: الزر 🟩 **الأخضر** يفتح الإعدادات. لا توجد أزرار ملونة؟ استخدم **★ صوفا تيوب** في القائمة الجانبية لـYouTube أو زر ★ في شريط المشغل.

### التثبيت: أسهل طريقة

**<a href="https://sofatube.github.io/ar/setup/">تطبيق صوفا تيوب</a>** على هاتف <bdi>Android</bdi> أو كمبيوتر <bdi>Windows</bdi> يثبّت صوفا تيوب على التلفاز عبر شبكة الواي فاي نفسها، دون كتابة شيء على التلفاز («إضافة تلفاز» ← «صوفا تيوب غير مثبّت عليه بعد»؛ وعلى <bdi>Mac</bdi> أداة التثبيت): يجد التلفاز ويتحكم فيه بطريقة التحكم الخاصة بالشركة المصنّعة (<bdi>Android TV</bdi> و<bdi>Google TV</bdi> وLG و<bdi>Samsung</bdi> حتى طرازات 2023؛ وفي أجهزة <bdi>Samsung</bdi> من 2024 فما بعد يجهّز التلفاز ويرشدك إلى <bdi>Apps2Samsung</bdi>). جهاز <bdi>Android TV</bdi> فيه منفذ USB (<bdi>Chromecast with Google TV</bdi> أو <bdi>Nvidia Shield TV</bdi>)؟ <a href="https://sofatube.github.io/ar/usb/">التثبيت عبر USB</a> من Chrome أو Edge.

### أو ثبّته بنفسك: اختر تلفازك

روابط قصيرة (اكتبها في تطبيق **Downloader** على التلفاز أو في هاتفك):

| الرابط | الملف |
| --- | --- |
| <code dir="ltr">sofatube.github.io/tv</code> | مثبّت صوفا تيوب لـAndroid TV وGoogle TV وFire TV (ملف apk صغير، ينزّل التطبيق بحجم نحو 95 ميغابايت ويثبّته) |
| <code dir="ltr">sofatube.github.io/lg</code> | تطبيق LG الرئيسي (ملف ipk) |
| <code dir="ltr">sofatube.github.io/lg-phone</code> | تطبيق <bdi>Sofa Tube Phone</bdi> لـLG (ملف ipk): ثبّته وحده، وهو يثبّت صوفا تيوب |
| <code dir="ltr">sofatube.github.io/samsung</code> | تطبيق <bdi>Samsung</bdi> (ملف wgt، يُثبَّت بـ<bdi>Apps2Samsung</bdi>) |

#### <bdi>Android TV</bdi> · <bdi>Google TV</bdi> · <bdi>Fire TV</bdi> (دون كمبيوتر)

1. على التلفاز، ثبّت تطبيق **Downloader** (من AFTVnews) من Google Play أو من متجر Amazon.
2. اسمح لـDownloader بتثبيت التطبيقات غير المعروفة:
   - **Android TV وGoogle TV:** <bdi>Settings → Apps → Security & restrictions → Unknown sources</bdi> ← فعّل Downloader. (غير موجود؟ <bdi>Settings → System → About</bdi> واضغط على <bdi>Android TV OS build</bdi> سبع مرات، ثم أعد المحاولة.)
   - **Fire TV:** <bdi>Settings → My Fire TV → Developer options → Install unknown apps</bdi> ← فعّل Downloader. (لا تظهر <bdi>Developer options</bdi>؟ <bdi>Settings → My Fire TV → About</bdi> واضغط على اسم الجهاز سبع مرات.)
3. افتح Downloader واكتب <code dir="ltr">sofatube.github.io/tv</code> واضغط **Go**.
4. بعد اكتمال التنزيل: **Install** (تثبيت) ثم **Open** (فتح). هذا هو **مثبّت صوفا تيوب**: ينزّل صوفا تيوب الكامل ويفحصه ويثبّته. وفي المرة الأولى يقول التلفاز إن المثبّت لا يُسمح له بتثبيت التطبيقات: اختر **«الإعدادات»**، وفعّل **«مثبّت صوفا تيوب»**، واضغط **رجوع**.

البديل: انسخ ملف apk من <a href="https://github.com/sofatube/sofatube.github.io/releases/latest">صفحة الإصدار</a> إلى ذاكرة USB وافتحه بمدير ملفات على التلفاز.

#### تلفاز LG ‏(webOS) — بهاتف <bdi>Android</bdi>

1. احذف تطبيق **YouTube** الرسمي من التلفاز أولًا (يستخدم صوفا تيوب مُعرّف التطبيق نفسه <code dir="ltr">youtube.leanback.v4</code>).
2. أنشئ حساب مطوّر مجانيًا من LG في <a href="https://webostv.developer.lge.com/">webostv.developer.lge.com</a>.
3. على التلفاز، ثبّت تطبيق **Developer Mode** من متجر LG Content Store، وافتحه وسجّل الدخول. فعّل **Dev Mode Status** (يُعاد تشغيل التلفاز)، ثم افتحه مجددًا وفعّل **Key Server**. دوّن **عنوان IP** و**عبارة المرور** (Passphrase).
4. على هاتف <bdi>Android</bdi> متصل بالواي فاي نفسه، ثبّت **webOS Dev Manager** (ملف apk لأجهزة <bdi>Android</bdi> في <a href="https://github.com/webosbrew/dev-manager-desktop/releases/latest">صفحة إصداراته على GitHub</a>)، وأضف التلفاز بعنوان IP وعبارة المرور.
5. على الهاتف، نزّل <code dir="ltr">sofatube.github.io/lg-phone</code> وثبّته من webOS Dev Manager. وعلى التلفاز، افتح **<bdi>Sofa Tube Phone</bdi>** واضغط **OK** عند «ثبّت صوفا تيوب»: ينزّل صوفا تيوب ويتحقق منه ويثبّته ويفتحه (يحتاج التلفاز إلى الإنترنت). وإن أردت تثبيت صوفا تيوب بنفسك: <code dir="ltr">sofatube.github.io/lg</code>.
6. على التلفاز، افتح **Sofa Tube**.

لجلسة وضع المطوّر مدة **تنتهي**: افتح تطبيق Developer Mode من حين لآخر ومدّد الجلسة، وإلا توقفت تطبيقات المطوّر عن العمل.
البديل: الخطوات نفسها مع <a href="https://github.com/webosbrew/dev-manager-desktop/releases/latest">webOS Dev Manager</a> على كمبيوتر (<bdi>Windows</bdi> أو <bdi>Mac</bdi> أو لينكس).

#### تلفاز <bdi>Samsung</bdi> ‏(Tizen 4.0، من 2018 فما بعد) — بهاتف <bdi>Android</bdi>، دون كمبيوتر

صوفا تيوب تطبيق مستقل على التلفاز. تثبّته مرة واحدة بتطبيق **<bdi>Apps2Samsung</bdi>** (مجاني) على هاتف <bdi>Android</bdi> متصل بالواي فاي نفسه. ليس لديك هاتف <bdi>Android</bdi> (آيفون)؟ استخدم <bdi>Apps2Samsung</bdi> على كمبيوتر <bdi>Windows</bdi> أو <bdi>Mac</bdi>: الخطوات نفسها.

1. **التلفاز:** «التطبيقات» (<bdi>Apps</bdi>)، واكتب <bdi>1 2 3 4 5</bdi>، واجعل **<bdi>Developer mode</bdi>** على <bdi>On</bdi>، و**<bdi>Host PC IP</bdi>** = عنوان IP للهاتف (في الهاتف: الإعدادات ← الواي فاي ← شبكتك)، ثم <bdi>OK</bdi>، وأعد تشغيل التلفاز (اضغط مطولًا على زر الطاقة).
2. **الهاتف:** ثبّت <a href="https://github.com/Apps2Samsung/Apps2Samsung/releases/latest"><bdi>Apps2Samsung</bdi></a> (ملف <code dir="ltr">-android.apk</code>؛ وللكمبيوتر: <code dir="ltr">-win-x64.msi</code> أو ملف <code dir="ltr">.dmg</code> لـ<bdi>Mac</bdi>).
3. **الهاتف:** افتح <code dir="ltr">sofatube.github.io/samsung</code>: يُنزَّل ملف صوفا تيوب (<code dir="ltr">.wgt</code>).
4. **<bdi>Apps2Samsung</bdi>:** <bdi>App</bdi> ← <bdi>📁 Custom WGT / TPK…</bdi> ← ملف صوفا تيوب ← <bdi>Select TV</bdi> ← <bdi>Download &amp; Install</bdi>. سجّل الدخول إلى <bdi>Samsung</bdi> إن طُلب منك (Tizen 7 فما فوق، وأغلبها من 2023؛ مرة واحدة).
5. **التلفاز:** <bdi>Apps → 1 2 3 4 5</bdi> مرة أخرى، و**<bdi>Host PC IP</bdi>** = <code dir="ltr">127.0.0.1</code> (القوائم العربية: <code dir="ltr">1.0.0.127</code>)، ثم أعد تشغيل التلفاز.
6. **التلفاز:** افتح **صوفا تيوب** من «التطبيقات». إن ظهرت «خطوة أخيرة على التلفاز» فاتبعها.

تستخدم TizenBrew؟ أضف وحدة <bdi>NPM</bdi> باسم <code dir="ltr">sofatube</code> بدلًا من ذلك (الأخضر ← <bdi>NPM</bdi>). البحث الصوتي في <bdi>Samsung</bdi>: البحث في تبويب **المشاهدة** في صفحة الهاتف (🎤). الخطوات كاملة وحل المشكلات: <a href="https://sofatube.github.io/ar/install/#samsung"><bdi>sofatube.github.io/ar/install</bdi></a>.

### ما الذي جُرِّب

| التلفاز | الحالة في <bdi>0.9.7</bdi> |
| --- | --- |
| Android TV وGoogle TV | أُعيد فحص نسخة <bdi>0.9.7</bdi> النهائية كاملةً على تلفاز <bdi>Android</bdi> حقيقي واحد (TCL، بنظام <bdi>Android 11</bdi>) في 2026-12-07، ومنها مشاركة الشاشة من Chrome ومن صوفا تيوب لنظام <bdi>Windows</bdi> ومن تطبيق صوفا تيوب؛ وأيضًا محاكي Google TV. **لم يُجرَّب على الشركات الأخرى.** |
| تطبيق <bdi>Samsung</bdi> (ملف <code dir="ltr">.wgt</code>) | أثناء تطوير <bdi>0.9.7</bdi>، أجهزة تلفاز حقيقية في مختبر <bdi>Samsung</bdi> للاختبار عن بُعد: <bdi>QB80</bdi> من 2022 (<bdi>Tizen 6.5</bdi>) و<bdi>QC80</bdi> من 2023 (<bdi>Tizen 7</bdi>)، ومنها مشاركة الشاشة والعرض المباشر للشاشة كلها، و<bdi>Q80D</bdi> من 2024 (<bdi>Tizen 8</bdi>) مع تطبيق موقَّع بشهادة <bdi>Samsung</bdi> لذلك التلفاز. **لم تُجرَّب نسخة <bdi>0.9.7</bdi> النهائية بعد على تلفاز <bdi>Samsung</bdi> حقيقي.** والإصدارات السابقة: <bdi>QN80F</bdi> من 2025، و<bdi>QT80</bdi> من 2020، و<bdi>Q7F</bdi> من 2025 في المنزل. |
| <bdi>Samsung</bdi> (TizenBrew، وحدة <code dir="ltr">sofatube</code>) | محاكي <bdi>Samsung</bdi> فقط. **لم يُجرَّب على تلفاز <bdi>Samsung</bdi> حقيقي.** |
| LG ‏(webOS) | محاكي LG ‏(webOS 4)، ومنه تثبيت صوفا تيوب من تطبيق <bdi>Sofa Tube Phone</bdi>؛ والإصدارات السابقة على تلفاز LG حقيقي. **لم يُجرَّب <bdi>0.9.7</bdi> بعد على تلفاز LG حقيقي**، ولهذا تبقى مشاركة الشاشة متوقفة على LG. |
| Fire TV | **لم يُجرَّب.** |
| صوفا تيوب لنظام <bdi>Windows</bdi> | كمبيوتر <bdi>Windows</bdi> واحد، يشارك على تلفاز TCL الحقيقي وعلى محاكي <bdi>Google TV</bdi> (مرات مدتها من ساعتين إلى 3 ساعات). ولم يُجرَّب صوت الكمبيوتر في المشاركة بعد على تلفاز حقيقي. |
| المشاركة من آيفون أو <bdi>Mac</bdi> أو لينكس | **لم تُجرَّب بعد.** |
| التثبيت بـwebOS Dev Manager من الهاتف | **لم نجرّبه بعد.** |

أخبرنا بما نجح وما لم ينجح: <a href="https://github.com/sofatube/sofatube.github.io/issues">افتح بلاغًا (Issue)</a> أو راسلنا على <bdi>sofatube.app@proton.me</bdi>.

</div>

---

## Source, credits and licence

Each release carries a `SofaTube-<version>-source.zip`: the readable userscript build with source maps, and the patches that turn TizenTube Cobalt into the Android app. The full source is available on request from the Sofa Tube team ([open an issue](https://github.com/sofatube/sofatube.github.io/issues) or sofatube.app@proton.me).

Sofa Tube is built on [webosbrew/youtube-webos](https://github.com/webosbrew/youtube-webos) (ad blocking, SponsorBlock, the base injection and build setup). The Samsung version runs in [TizenBrew](https://github.com/reisxd/TizenBrew) by Reis Can (GPL-3.0); several features follow the approach of [TizenTube](https://github.com/reisxd/TizenTube) (GPL-3.0). The Android TV app is built on [TizenTube Cobalt](https://github.com/reisxd/TizenTubeCobalt) (GPL-3.0), which is based on Google's Cobalt (Apache-2.0).

Licensed under **GPL-3.0-only**; see [LICENSE](LICENSE). Any copy you share must keep this licence and make its source available.

Not affiliated with YouTube, Google, LG or Samsung. YouTube is a trademark of Google LLC; Sofa Tube (صوفا تيوب) is not a Google product.

## Publishing a release (maintainers)

Releases are published by GitHub Actions ([`.github/workflows/release.yml`](.github/workflows/release.yml)), so they show `github-actions[bot]` as the author. Create a branch `release-staging` from `main` with `release/release.env` (`TAG`, `TITLE`, `PRERELEASE`), `release/notes.md`, `release/sums.txt` (`sha256sum` output) and the files in `release/assets/`, then push it. The workflow checks the sums, tags `main` and creates the release (or updates the files of an existing one). Delete `release-staging` when it is done. Keep the file names the same so the short links keep working. A release carries exactly **one** `.wgt` (`SofaTube-<ver>-Samsung.wgt`) and no `.tpk`: TizenBrew Installer's "Install from GitHub" installs the first one it finds (the workflow refuses more than one).
