<h1 align="center">
  <img src="docs/icon.png" width="96" alt=""><br>
  Sofa Tube · صوفا تيوب
</h1>

<p align="center"><b>Everything your family wants from the TV, in one free app.</b><br>
YouTube without ads, your phone as the remote, screen sharing, rules for the kids and help from away. For Android TV, Samsung and LG TVs.</p>

<p align="center">
  <a href="https://sofatube.github.io/"><img src="docs/assets/social-preview.png" width="760" alt="Sofa Tube: the family TV, the phone remote and real screens of control from away, game night and screen sharing"></a>
</p>

<p align="center">
  <b><a href="https://sofatube.github.io/">sofatube.github.io</a></b> · <a href="https://sofatube.github.io/setup/">Get the Sofa Tube app</a> · <a href="https://sofatube.github.io/install/">Install steps</a> · <a href="https://sofatube.github.io/remote/">Phone remote</a> · <a href="https://sofatube.github.io/ar/">العربية</a>
</p>

> [!NOTE]
> **0.9.9 is a test version.** It has run on TV emulators and a few real TVs, not yet on every brand and model. See [What has been tested](#what-has-been-tested) and [Known limits](#known-limits).

**[English](#english) · [العربية](#العربية)**

---

## English

### One TV, everyone in the house

- **The one who sets it up:** one app on an Android phone or a computer installs Sofa Tube on Android TV, LG and Samsung, including Samsung TVs from 2024 on (the app gets the TV's own Samsung certificate after one sign-in). Nothing is typed on the TV, and updates take one tap on the phone.
- **Parents:** rules for the whole TV, not just YouTube: daily TV time across every app, bedtime, allowed apps, a maximum volume, earn time, learning breaks, topic limits and "Explain this". A PIN protects them. (Rules for other apps need "Control the whole TV from the phone", turned on in Sofa Tube's settings.)
- **Parents away from home:** see what's on now, send more time, a lock or a message; the kids' requests arrive on your phone. Off until a parent turns it on at the TV with the PIN, and the TV shows a sign while a parent's phone is connected.
- **Grandparents:** Simple mode with larger text, and remote help from someone they trust (the TV asks first and shows a banner the whole time).
- **Everyone:** YouTube without ads, with [SponsorBlock](https://sponsor.ajay.app/), real speed from 0.25× to 3× and My channels without an account; the phone as the remote for the whole TV (apps, inputs, typing, a pointer); voice control in English and Arabic.
- **Guests and friends:** game night (join from the TV's QR code, no app), and screen sharing where the TV asks first.
- **Muslim homes:** prayer times with the video able to pause at the adhan, Ramadan mode, Quran mode, and the whole app in Arabic.
- **The computer:** share a window or a screen up to 4K where the TV can take it, or use the TV as an extra screen (Sofa Tube for Windows).

Sofa Tube opens YouTube's own TV page and adds its features on top. Screen sharing works on Android TV, Samsung, and LG TVs from 2018 on (also a phone's screen from the Android app); on LG it has not yet been tried on a real LG TV.

### Supported TVs

| TV                                  | How Sofa Tube runs                                         | Install                                                                                               |
| ----------------------------------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Android TV, Google TV               | Its own app (`.apk`, ARM; 32- and 64-bit devices)          | The Sofa Tube app, or Downloader + `sofatube.github.io/tv`, or [USB](https://sofatube.github.io/usb/) |
| Fire TV                             | Same app (untested)                                        | Downloader + `sofatube.github.io/tv`                                                                  |
| Samsung (Tizen 4.0+, 2018 or newer) | Its own app (`.wgt`); 2024+ need an app signed for that TV | The Sofa Tube app (2024+ too), or Apps2Samsung, or the TizenBrew module `sofatube`                    |
| LG (webOS)                          | Developer Mode app (`.ipk`), one Sofa Tube icon            | The Sofa Tube app, or webOS Dev Manager + `sofatube.github.io/lg-phone`                               |

### Install: the easy way

**[The Sofa Tube app](https://sofatube.github.io/setup/)** on an Android phone (`SofaTube-<ver>-AndroidPhone.apk`) or a computer (Windows: `SofaTube-<ver>-Windows.exe`; Mac: see the setup page) installs Sofa Tube on the TV over the same Wi-Fi, with nothing typed on the TV: **Add a TV** → **It doesn't have Sofa Tube yet**. It finds the TV and drives it with the TV maker's own remote protocol. On Samsung TVs from 2024 on, it gets the TV's certificate from Samsung after you sign in once with a free Samsung account on Samsung's own page; if a step fails, it shows the Apps2Samsung route. Android TV box with a USB port (Chromecast with Google TV, Nvidia Shield TV)? [Install over USB](https://sofatube.github.io/usb/) from Chrome or Edge.

### Or install it yourself: pick your TV

Short links (type them in the TV's **Downloader** app or on your phone):

| Link                          | File                                                                                                                  |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `sofatube.github.io/tv`       | Sofa Tube Installer for Android TV / Google TV / Fire TV (`.apk`, small; it downloads the ~95 MB app and installs it) |
| `sofatube.github.io/lg`       | LG: the YouTube part only (`.ipk`)                                                                                    |
| `sofatube.github.io/lg-phone` | Sofa Tube for LG (`.ipk`): install this one, it installs the rest                                                     |
| `sofatube.github.io/samsung`  | Samsung app (`.wgt`, install with Apps2Samsung; from 2024 on the Sofa Tube app is easier)                             |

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
5. On the phone, download **`sofatube.github.io/lg-phone`** and install it from webOS Dev Manager. On the TV, open **Sofa Tube** from the Home screen and press **OK** at "Install Sofa Tube": it downloads, checks, installs and opens it (the TV needs internet). To install the YouTube part yourself instead: `sofatube.github.io/lg`.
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

| TV                                        | Status for 0.9.9                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Android TV / Google TV                    | The final 0.9.7 build fully rechecked on one real Android TV (TCL, Android 11) on 2026-12-07, including screen sharing from Chrome, Sofa Tube for Windows and the Sofa Tube app; also the Google TV emulator. 0.9.8 on the same TV on 2026-12-10: installed over 0.9.7 with the settings kept, playback, the phone remote, and sharing from the Sofa Tube app. **Other brands untested.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Samsung app (`.wgt`)                      | The final 0.9.8 build on real TVs in Samsung's Remote Test Lab on 2026-12-12: a 2021 QA80 (Tizen 6.0) updated in the app from 0.9.7 to 0.9.8 and passed the start, the ★ menu, settings, the phone page, SponsorBlock and screen sharing (11 of 12 checks; 1080p at about 60 frames a second). A 2026 QN80H (Tizen 10) installed and ran it (Arabic, the ★ menu and the phone page passed), but **screen sharing did not start on it** in 0.9.8; 0.9.9 fixes that (checked on the same TV in the lab: 1080p at about 53 frames a second). During 0.9.7 development, in the same lab: a 2022 QB80 (Tizen 6.5) and a 2023 QC80 (Tizen 7), including screen sharing and whole-screen live view, and a 2024 Q80D (Tizen 8) with the app signed with a Samsung certificate for that TV; later, sharing from the Sofa Tube app and Sofa Tube for Windows on a 2022 TV. **Not yet tried:** 0.9.7 and 0.9.8 on a 2025 Samsung TV, and the setup, Whole TV and updates for 2024 and newer TVs on a real TV at home. Earlier versions: 2025 QN80F, 2020 QT80 and a 2025 Q7F at home. |
| Samsung (TizenBrew, npm `sofatube`)       | Samsung emulator only. **Never tried on a real Samsung TV.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| LG webOS                                  | LG emulator (webOS 4), including installing Sofa Tube as one app with one icon; earlier versions on a real LG TV. Screen sharing on the LG emulator end to end, and against the browser engine of every webOS version (3 to 26). **0.9.7 and later not yet on a real LG TV**, so sharing on LG has not been tried on a real TV yet.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Fire TV                                   | **Untested.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Sofa Tube for Windows                     | One Windows computer, sharing to the real TCL TV and the Google TV emulator (runs of 2 to 3 hours). The computer's sound in a share is not yet checked on a real TV. Sharing to a Samsung TV checked in Samsung's test lab (a 2022 TV), not yet on a home network. LG TVs from 2018 on receive it too (not yet tried on a real LG TV).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Sharing from an iPhone, a Mac or Linux    | **Not tried yet.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Install with webOS Dev Manager on a phone | **Not tried by us yet.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

Please report what works and what does not: [open an issue](https://github.com/sofatube/sofatube.github.io/issues) or write to **sofatube.app@proton.me**.

### Verify your download

Download Sofa Tube only from [sofatube.github.io](https://sofatube.github.io/) (its short links lead to the GitHub release) or the [GitHub release page](https://github.com/sofatube/sofatube.github.io/releases/latest). The release page shows each file's SHA-256 checksum. Compare it with your file:

- Windows: `certutil -hashfile <file> SHA256`
- Mac or Linux: `shasum -a 256 <file>`

The Sofa Tube app checks the signed release list and each file's checksum before anything reaches the TV, and Sofa Tube Installer on Android TV checks the app it downloads.

### Known limits

- LG: screen sharing (TVs from 2018 on) is not yet tried on a real LG TV; the TV first checks that it can show a share. After a TV restart, open _Sofa Tube_ once from its icon for the phone, Control from away and the family plan's bedtime and allowed apps. Developer Mode sessions expire.
- The Android phone app, a computer's browser and Sofa Tube for Windows share to Android TV, Samsung and LG (2018 on); sharing to Samsung from the phone app and Windows is checked in Samsung's test lab (a 2022 TV), not yet on a home network. Sharing to a 2026 Samsung TV (Tizen 10) was checked in the lab.
- An iPhone or iPad can't share its screen from a browser; its photos and videos still go to the TV.
- Samsung's whole-TV features have limits (allowed apps for the common apps only, no rules for HDMI inputs).
- Sofa Tube for Windows is not signed, so Windows SmartScreen warns once (More info → Run anyway); Android asks once to allow installing apps from your browser.
- More: [Known limits in the FAQ](https://sofatube.github.io/faq/#limits).

---

<div dir="rtl" lang="ar">

## العربية

### تلفاز واحد، لكل من في البيت

- **من يُعِدّ التلفاز:** تطبيق واحد على هاتف <bdi>Android</bdi> أو كمبيوتر يثبّت صوفا تيوب على <bdi>Android TV</bdi> و<bdi>LG</bdi> و<bdi>Samsung</bdi>، ومنها أجهزة <bdi>Samsung</bdi> من 2024 وما بعدها (يحصل التطبيق على شهادة <bdi>Samsung</bdi> الخاصة بالتلفاز بعد تسجيل الدخول مرة واحدة). لا تكتب شيئًا على التلفاز، والتحديث بلمسة واحدة من الهاتف.
- **البيت المسلم:** أوقات الصلاة، ويمكن أن يتوقف الفيديو عند الأذان، ووضع رمضان، ووضع القرآن الكريم، والتطبيق كله بالعربية.
- **الوالدان:** قواعد للتلفاز كله، لا لـYouTube وحده: وقت التلفاز اليومي في كل التطبيقات، ووقت النوم، والتطبيقات المسموح بها، وأقصى مستوى للصوت، وكسب الوقت، واستراحات التعلّم، وحدود المواضيع، و«سبب المنع أو التخطي أو الإخفاء». ويحميها الرمز السري. (قواعد التطبيقات الأخرى تحتاج إلى «التحكم في التلفاز كله من الهاتف»، ويُفعَّل من إعدادات صوفا تيوب.)
- **الوالدان خارج المنزل:** ترى ما يُعرض الآن، وترسل وقتًا إضافيًا أو القفل أو رسالة، وتصل طلبات الأطفال إلى هاتفك. غير مفعّل حتى يفعّله أحد الوالدين على التلفاز بالرمز السري، ويُظهر التلفاز علامة ما دام هاتف ولي الأمر متصلًا.
- **الأجداد:** الوضع المبسّط بنص أكبر، والمساعدة عن بُعد من شخص يثقون به (يسأل التلفاز أولًا، ويُظهر شريطًا طوال المساعدة).
- **الجميع:** YouTube دون إعلانات، مع <a href="https://sponsor.ajay.app/">SponsorBlock</a>، وسرعة حقيقية من <bdi>0.25×</bdi> إلى <bdi>3×</bdi>، و«قنواتي» دون حساب؛ والهاتف جهاز تحكم في التلفاز كله (التطبيقات ومصادر الإدخال والكتابة والمؤشر)؛ والتحكم بالصوت بالعربية والإنجليزية.
- **الضيوف والأصدقاء:** ليلة الألعاب (الانضمام من رمز QR على التلفاز، دون تطبيق)، ومشاركة الشاشة بعد أن يسأل التلفاز.
- **الكمبيوتر:** شارك نافذة أو شاشة حتى دقة <bdi>4K</bdi> حيث يستطيع التلفاز، أو اجعل التلفاز شاشة إضافية (صوفا تيوب لنظام <bdi>Windows</bdi>).

يفتح صوفا تيوب صفحة YouTube الخاصة بالتلفاز ويضيف إليها ميزاته. ومشاركة الشاشة تعمل على <bdi>Android TV</bdi> و<bdi>Samsung</bdi> وأجهزة <bdi>LG</bdi> من 2018 وأحدث (وشاشة الهاتف من تطبيق <bdi>Android</bdi> أيضًا)؛ ولم تُجرَّب بعد على تلفاز <bdi>LG</bdi> حقيقي.

### التثبيت: أسهل طريقة

**<a href="https://sofatube.github.io/ar/setup/">تطبيق صوفا تيوب</a>** على هاتف <bdi>Android</bdi> أو كمبيوتر يثبّت صوفا تيوب على التلفاز عبر شبكة الواي فاي نفسها، دون كتابة شيء على التلفاز: «إضافة تلفاز» ← «صوفا تيوب غير مثبّت عليه بعد». يجد التطبيق التلفاز ويتحكم فيه بطريقة التحكم الخاصة بالشركة المصنّعة. وفي أجهزة <bdi>Samsung</bdi> من 2024 وما بعدها يحصل على شهادة التلفاز من <bdi>Samsung</bdi> بعد أن تسجّل الدخول مرة واحدة بحساب <bdi>Samsung</bdi> مجاني على صفحة <bdi>Samsung</bdi> نفسها؛ وإن تعذّر شيء، يعرض طريقة <bdi>Apps2Samsung</bdi>. جهاز <bdi>Android TV</bdi> فيه منفذ USB (<bdi>Chromecast with Google TV</bdi> أو <bdi>Nvidia Shield TV</bdi>)؟ <a href="https://sofatube.github.io/ar/usb/">التثبيت عبر USB</a> من Chrome أو Edge.

### أو ثبّته بنفسك: اختر تلفازك

روابط قصيرة (اكتبها في تطبيق **Downloader** على التلفاز أو في هاتفك):

| الرابط                                             | الملف                                                                                                          |
| -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| <code dir="ltr">sofatube.github.io/tv</code>       | مثبّت صوفا تيوب لـAndroid TV وGoogle TV وFire TV (ملف apk صغير، ينزّل التطبيق بحجم نحو 95 ميغابايت ويثبّته)    |
| <code dir="ltr">sofatube.github.io/lg</code>       | LG: جزء YouTube وحده (ملف ipk)                                                                                 |
| <code dir="ltr">sofatube.github.io/lg-phone</code> | صوفا تيوب لـLG (ملف ipk): ثبّته وحده، وهو يثبّت الباقي                                                         |
| <code dir="ltr">sofatube.github.io/samsung</code>  | تطبيق <bdi>Samsung</bdi> (ملف wgt، يُثبَّت بـ<bdi>Apps2Samsung</bdi>؛ ومن 2024 وما بعدها تطبيق صوفا تيوب أسهل) |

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
5. على الهاتف، نزّل <code dir="ltr">sofatube.github.io/lg-phone</code> وثبّته من webOS Dev Manager. وعلى التلفاز، افتح **صوفا تيوب** من الشاشة الرئيسية واضغط **OK** عند «ثبّت صوفا تيوب»: ينزّل صوفا تيوب ويتحقق منه ويثبّته ويفتحه (يحتاج التلفاز إلى الإنترنت). وإن أردت تثبيت جزء YouTube بنفسك: <code dir="ltr">sofatube.github.io/lg</code>.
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

| التلفاز                                                              | الحالة في <bdi>0.9.9</bdi>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Android TV وGoogle TV                                                | أُعيد فحص نسخة <bdi>0.9.7</bdi> النهائية كاملةً على تلفاز <bdi>Android</bdi> حقيقي واحد (TCL، بنظام <bdi>Android 11</bdi>) في 2026-12-07، ومنها مشاركة الشاشة من Chrome ومن صوفا تيوب لنظام <bdi>Windows</bdi> ومن تطبيق صوفا تيوب؛ وأيضًا محاكي Google TV. و<bdi>0.9.8</bdi> على التلفاز نفسه في 2026-12-10: ثُبّت فوق <bdi>0.9.7</bdi> مع بقاء الإعدادات، والتشغيل، وجهاز التحكم من الهاتف، والمشاركة من تطبيق صوفا تيوب. **لم يُجرَّب على الشركات الأخرى.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| تطبيق <bdi>Samsung</bdi> (ملف <code dir="ltr">.wgt</code>)           | جُرِّبت نسخة <bdi>0.9.8</bdi> النهائية على أجهزة تلفاز حقيقية في مختبر <bdi>Samsung</bdi> للاختبار عن بُعد في 2026-12-12: حُدِّث <bdi>QA80</bdi> من 2021 (<bdi>Tizen 6.0</bdi>) من داخل التطبيق من <bdi>0.9.7</bdi> إلى <bdi>0.9.8</bdi>، ونجح في شاشة البداية وقائمة ★ والإعدادات وصفحة الهاتف وSponsorBlock ومشاركة الشاشة (11 فحصًا من 12؛ بدقة <bdi>1080p</bdi> ونحو 60 إطارًا في الثانية). وثُبّتت على <bdi>QN80H</bdi> من 2026 (<bdi>Tizen 10</bdi>) وعملت (نجحت العربية وقائمة ★ وصفحة الهاتف)، لكن **مشاركة الشاشة لم تبدأ عليه** في <bdi>0.9.8</bdi>؛ وأصلح <bdi>0.9.9</bdi> ذلك (جُرِّب على التلفاز نفسه في المختبر: دقة <bdi>1080p</bdi> ونحو 53 إطارًا في الثانية). وأثناء تطوير <bdi>0.9.7</bdi>، في المختبر نفسه: <bdi>QB80</bdi> من 2022 (<bdi>Tizen 6.5</bdi>) و<bdi>QC80</bdi> من 2023 (<bdi>Tizen 7</bdi>)، ومنها مشاركة الشاشة والعرض المباشر للشاشة كلها، و<bdi>Q80D</bdi> من 2024 (<bdi>Tizen 8</bdi>) مع تطبيق موقَّع بشهادة <bdi>Samsung</bdi> لذلك التلفاز؛ وبعدها المشاركة من تطبيق صوفا تيوب ومن صوفا تيوب لنظام <bdi>Windows</bdi> على تلفاز من 2022. **لم يُجرَّب بعد:** <bdi>0.9.7</bdi> و<bdi>0.9.8</bdi> على تلفاز <bdi>Samsung</bdi> من 2025، والإعداد و«التلفاز كله» والتحديثات لأجهزة 2024 وما بعدها على تلفاز حقيقي في المنزل. والإصدارات السابقة: <bdi>QN80F</bdi> من 2025، و<bdi>QT80</bdi> من 2020، و<bdi>Q7F</bdi> من 2025 في المنزل. |
| <bdi>Samsung</bdi> (TizenBrew، وحدة <code dir="ltr">sofatube</code>) | محاكي <bdi>Samsung</bdi> فقط. **لم يُجرَّب على تلفاز <bdi>Samsung</bdi> حقيقي.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| LG ‏(webOS)                                                          | محاكي LG ‏(webOS 4)، ومنه تثبيت صوفا تيوب تطبيقًا واحدًا بأيقونة واحدة؛ والإصدارات السابقة على تلفاز LG حقيقي. ومشاركة الشاشة على محاكي LG من أولها إلى آخرها، ومع محرك المتصفح الذي يستخدمه كل إصدار من <bdi>webOS</bdi> (من 3 إلى 26). **لم يُجرَّب <bdi>0.9.7</bdi> وما بعده على تلفاز LG حقيقي**، فلم تُجرَّب المشاركة على LG بعد على تلفاز حقيقي.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Fire TV                                                              | **لم يُجرَّب.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| صوفا تيوب لنظام <bdi>Windows</bdi>                                   | كمبيوتر <bdi>Windows</bdi> واحد، يشارك على تلفاز TCL الحقيقي وعلى محاكي <bdi>Google TV</bdi> (مرات مدتها من ساعتين إلى 3 ساعات). ولم يُجرَّب صوت الكمبيوتر في المشاركة بعد على تلفاز حقيقي. وجُرِّبت المشاركة على تلفاز <bdi>Samsung</bdi> في مختبر <bdi>Samsung</bdi> للاختبار (تلفاز من 2022)، ولم تُجرَّب بعد على شبكة منزلية. وتستقبلها أيضًا أجهزة <bdi>LG</bdi> من 2018 وأحدث (لم تُجرَّب بعد على تلفاز <bdi>LG</bdi> حقيقي).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| المشاركة من آيفون أو <bdi>Mac</bdi> أو لينكس                         | **لم تُجرَّب بعد.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| التثبيت بـwebOS Dev Manager من الهاتف                                | **لم نجرّبه بعد.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

أخبرنا بما نجح وما لم ينجح: <a href="https://github.com/sofatube/sofatube.github.io/issues">افتح بلاغًا (Issue)</a> أو راسلنا على <bdi>sofatube.app@proton.me</bdi>.

### تحقّق من الملف الذي نزّلته

نزّل صوفا تيوب من <a href="https://sofatube.github.io/ar/"><bdi>sofatube.github.io</bdi></a> فقط (روابطه القصيرة تؤدي إلى صفحة الإصدار على GitHub) أو من <a href="https://github.com/sofatube/sofatube.github.io/releases/latest">صفحة الإصدار على GitHub</a>. تُظهر صفحة الإصدار بصمة <bdi>SHA-256</bdi> لكل ملف؛ قارنها بملفك: في <bdi>Windows</bdi> <code dir="ltr">certutil -hashfile &lt;file&gt; SHA256</code>، وفي <bdi>Mac</bdi> أو لينكس <code dir="ltr">shasum -a 256 &lt;file&gt;</code>. ويتحقّق تطبيق صوفا تيوب من قائمة الإصدار الموقَّعة ومن بصمة كل ملف قبل أن يصل شيء إلى التلفاز.

### الحدود المعروفة

- <bdi>LG</bdi>: لم تُجرَّب مشاركة الشاشة (أجهزة 2018 وأحدث) بعد على تلفاز <bdi>LG</bdi> حقيقي؛ ويتحقق التلفاز أولًا من أنه يستطيع عرضها. وبعد إعادة تشغيل التلفاز افتح صوفا تيوب مرة واحدة من أيقونته. ولجلسة وضع المطوّر مدة تنتهي.
- تطبيق <bdi>Android</bdi> على الهاتف ومتصفح الكمبيوتر وصوفا تيوب لنظام <bdi>Windows</bdi> تشارك مع <bdi>Android TV</bdi> و<bdi>Samsung</bdi> و<bdi>LG</bdi> (من 2018)؛ وقد جُرِّبت المشاركة إلى <bdi>Samsung</bdi> من تطبيق الهاتف ومن <bdi>Windows</bdi> في مختبر <bdi>Samsung</bdi> للاختبار (تلفاز من 2022)، ولم تُجرَّب بعد على شبكة منزلية. وجُرِّبت المشاركة على تلفاز <bdi>Samsung</bdi> من 2026 (<bdi>Tizen 10</bdi>) في المختبر.
- لا يستطيع آيفون أو آيباد مشاركة شاشته من المتصفح؛ لكن صوره وفيديوهاته تصل إلى التلفاز.
- لميزات التلفاز كله على <bdi>Samsung</bdi> حدود (التطبيقات المسموح بها للتطبيقات الشائعة فقط، ولا قواعد لمصادر HDMI).
- صوفا تيوب لنظام <bdi>Windows</bdi> غير موقَّع، فيحذّر <bdi>Windows SmartScreen</bdi> مرة واحدة («مزيد من المعلومات» ثم «التشغيل على أي حال»)؛ ويطلب <bdi>Android</bdi> مرة واحدة السماح للمتصفح بتثبيت التطبيقات.
- المزيد: <a href="https://sofatube.github.io/ar/faq/#limits">الحدود المعروفة في الأسئلة الشائعة</a>.

</div>

---

## Source, credits, disclaimer and licence

Each release carries a `SofaTube-<version>-source.zip`: the readable userscript build with source maps, and the patches that turn TizenTube Cobalt into the Android app. The full source is available on request from the Sofa Tube team ([open an issue](https://github.com/sofatube/sofatube.github.io/issues) or sofatube.app@proton.me).

Sofa Tube is built on [webosbrew/youtube-webos](https://github.com/webosbrew/youtube-webos) (ad blocking, SponsorBlock, the base injection and build setup). The Samsung version runs in [TizenBrew](https://github.com/reisxd/TizenBrew) by Reis Can (GPL-3.0); several features follow the approach of [TizenTube](https://github.com/reisxd/TizenTube) (GPL-3.0). The Android TV app is built on [TizenTube Cobalt](https://github.com/reisxd/TizenTubeCobalt) (GPL-3.0), which is based on Google's Cobalt (Apache-2.0).

Licensed under **GPL-3.0-only**; see [LICENSE](LICENSE). Any copy you share must keep this licence and make its source available.

Not affiliated with YouTube, Google, LG or Samsung. YouTube is a trademark of Google LLC; Sofa Tube (صوفا تيوب) is not a Google product.

## Publishing a release (maintainers)

Releases are published by GitHub Actions ([`.github/workflows/release.yml`](.github/workflows/release.yml)), so they show `github-actions[bot]` as the author. Create a branch `release-staging` from `main` with `release/release.env` (`TAG`, `TITLE`, `PRERELEASE`), `release/notes.md`, `release/sums.txt` (`sha256sum` output) and the files in `release/assets/`, then push it. The workflow checks the sums, tags `main` and creates the release (or updates the files of an existing one). Delete `release-staging` when it is done. Keep the file names the same so the short links keep working. A release carries exactly **one** `.wgt` (`SofaTube-<ver>-Samsung.wgt`) and no `.tpk`: TizenBrew Installer's "Install from GitHub" installs the first one it finds (the workflow refuses more than one).

The TizenBrew module goes to npm in the same workflow: put the `npm pack` file under `release/npm/` with its `sha256sum` line in `release/npm/sums.txt`. npm trusts this repo's `release.yml` (trusted publishing), so no npm token is stored anywhere. A version npm already has is skipped. A push with only `release/release.env` and `release/npm/` publishes to npm alone.
