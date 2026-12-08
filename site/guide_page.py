# The printable tester guide, docs/testers/guide.html (EN + AR on each sheet), made from the same
# checklist (CHECK) and test status (STATUS) as the Testers page, so the two never drift apart
# (until 2026-12-08 the guide was a hand-made 0.9.3 copy with the old Downloader steps).
# Called from build.py. The PDF next to it is printed from this page with Edge headless:
#   python site/guide_page.py --pdf
# Style: site/guide.css (the tester kit's print style). Arabic wording follows docs/ARABIC.md of the
# code repo; Latin product names stay Latin in <bdi>.
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PER_SHEET = 10  # checklist rows per printed page


def _logo(docs):
    svg = (docs / 'icon.svg').read_text(encoding='utf-8')
    return re.sub(r'<svg[^>]*>', '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">', svg, count=1)


def _band(logo, en_kicker, en_title, ar_kicker, ar_title, big=False):
    tag = 'h1' if big else 'h2'
    ks = ' style="font-size:13pt"' if big else ''
    return (f'<div class="band">{logo}'
            f'<div class="t"><div class="brand"{ks}>{en_kicker}</div><{tag}>{en_title}</{tag}></div>'
            f'<div class="t t-ar" dir="rtl"><div class="brand"{ks}>{ar_kicker}</div><{tag}>{ar_title}</{tag}></div></div>')


def _cover(logo, ver):
    return f'''<section class="sheet cover">
{_band(logo, f'Tester kit · {ver}', 'Sofa Tube', f'حقيبة المجرّب · <bdi dir="ltr">{ver}</bdi>', 'صوفا تيوب', big=True)}
<div class="duo">
<div class="col en">
<h2>Thank you for testing!</h2>
<p><b>Sofa Tube</b> is the family TV app: YouTube on the TV without ads, with PIN locks, kid mode and prayer times, your phone as the remote, and the screens of your phones and computers on the TV. It opens YouTube's own TV page and adds these features on top.</p>
<div class="box warn"><b>This is a test version.</b> Some parts have only been tried on TV <i>emulators</i> (software copies of a TV), never on a real TV. That is exactly why we need you. Nothing here can harm your TV; at worst a feature does not work.</div>
<h3>In this guide</h3>
<ul><li>How to install it on your TV (one page).</li><li>The checklist: {{rows}} short tests. Skip what you cannot try.</li><li>The report page to send back.</li><li>What we have tested so far, on the last page.</li></ul>
</div>
<div class="col ar" dir="rtl" lang="ar">
<h2>شكرًا لمساعدتك في التجربة!</h2>
<p><b>صوفا تيوب</b> تطبيق التلفاز للعائلة: YouTube على التلفاز دون إعلانات، مع القفل بالرمز السري ووضع الأطفال وأوقات الصلاة، وهاتفك جهاز تحكم، وشاشات هواتفك وأجهزة الكمبيوتر على التلفاز. يفتح صفحة YouTube الخاصة بالتلفاز ويضيف إليها هذه الميزات.</p>
<div class="box warn"><b>هذه نسخة تجريبية.</b> بعض أجزائها جُرِّبت على <i>محاكيات</i> فقط (نسخ برمجية من التلفاز)، ولم تُجرَّب على تلفاز حقيقي بعد، ولهذا نحتاج إليك. لا شيء هنا يضر بالتلفاز؛ أسوأ ما قد يحدث أن ميزة ما لا تعمل.</div>
<h3>في هذا الدليل</h3>
<ul><li>طريقة التثبيت على تلفازك (صفحة واحدة).</li><li>قائمة الفحص: <bdi>{{rows}}</bdi> اختبارًا قصيرًا. تجاوز ما لا تستطيع تجربته.</li><li>صفحة التقرير لترسلها إلينا.</li><li>ما جرّبناه حتى الآن، في الصفحة الأخيرة.</li></ul>
</div>
</div>
<div class="duo">
<div class="col en box">
<h3>Remote buttons</h3>
<div class="keys"><span><span class="key k-g"></span><b>Green</b> settings</span><span><span class="key k-r"></span><b>Red</b> speed (while watching)</span><span><span class="key k-y"></span><b>Yellow</b> Action menu</span><span><span class="key k-b"></span><b>Blue</b> audio only</span></div>
<p style="margin-top:4pt"><b>1–9</b> jump to 10%–90%, <b>0</b> back to start · <b>CH+ / CH−</b> next / previous chapter · <b>hold</b> a colour button: what every button does.</p>
<p><b>No colour buttons?</b> Use <b>★ Sofa Tube</b> in YouTube's sidebar, the <b>★</b> button in the player bar, or <b>Sofa Tube</b> at the top of YouTube's Settings page.</p>
</div>
<div class="col ar box" dir="rtl" lang="ar">
<h3>أزرار جهاز التحكم</h3>
<div class="keys"><span><span class="key k-g"></span><b>الأخضر</b> الإعدادات</span><span><span class="key k-r"></span><b>الأحمر</b> السرعة (أثناء المشاهدة)</span><span><span class="key k-y"></span><b>الأصفر</b> قائمة الإجراءات</span><span><span class="key k-b"></span><b>الأزرق</b> وضع الصوت فقط</span></div>
<p style="margin-top:4pt">أزرار الأرقام من <b>1</b> إلى <b>9</b>: الانتقال إلى نقطة من 10% إلى 90%، و<b>0</b>: العودة إلى البداية · زرّا القنوات (<bdi dir="ltr">CH</bdi>): الفصل التالي أو السابق · <b>اضغط مطولًا</b> على زر ملوّن لترى عمل كل زر.</p>
<p><b>لا توجد أزرار ملونة؟</b> استخدم <b>★ صوفا تيوب</b> في القائمة الجانبية لـYouTube، أو زر <b>★</b> في شريط المشغل، أو <b>صوفا تيوب</b> أعلى صفحة إعدادات YouTube.</p>
</div>
</div>
</section>'''


def _install(logo):
    f = lambda s: f'<span class="file" dir="ltr">{s}</span>'
    return f'''<section class="sheet inst">
{_band(logo, 'Install', 'Every TV', 'التثبيت', 'كل أجهزة التلفاز')}
<div class="duo">
<div class="col en">
<h3>Easiest: the Sofa Tube app</h3>
<p>On an <b>Android phone</b> or a <b>Windows computer</b> on the same Wi-Fi as the TV: get the Sofa Tube app from {f('sofatube.github.io/setup')}. It finds the TV and installs Sofa Tube on <b>Android TV</b>, <b>LG</b> and <b>Samsung</b> (2024 models too), with nothing typed on the TV. Follow what it asks; on the TV, answer its questions with the remote.</p>
<div class="box note"><b>The same app is then your remote</b> and shares your phone's screen on the TV, so keep it.</div>
<h3>Or install it yourself</h3>
<table class="files"><tr><th>Your TV</th><th>How</th></tr>
<tr><td><b>Android TV</b> · Google TV · Fire TV</td><td>The Downloader app on the TV: {f('sofatube.github.io/tv')} (Sofa Tube Installer, small; it downloads the full app)</td></tr>
<tr><td><b>LG</b> (webOS)</td><td>Developer Mode, then {f('sofatube.github.io/lg')} and {f('sofatube.github.io/lg-phone')}</td></tr>
<tr><td><b>Samsung</b> (Tizen)</td><td>Apps2Samsung from an Android phone, or the TizenBrew module {f('sofatube')}</td></tr></table>
<p>All steps, with pictures: {f('sofatube.github.io/install')}</p>
</div>
<div class="col ar" dir="rtl" lang="ar">
<h3>الأسهل: تطبيق صوفا تيوب</h3>
<p>على <b>هاتف <bdi>Android</bdi></b> أو <b>كمبيوتر <bdi>Windows</bdi></b> على شبكة الواي فاي نفسها التي عليها التلفاز: نزّل تطبيق صوفا تيوب من {f('sofatube.github.io/setup')}. يجد التلفاز ويثبّت صوفا تيوب على <b><bdi>Android TV</bdi></b> و<b>LG</b> و<b><bdi>Samsung</bdi></b> (ومنها أجهزة 2024)، دون كتابة شيء على التلفاز. اتبع ما يطلبه، وأجب عن أسئلته على التلفاز بجهاز التحكم.</p>
<div class="box note"><b>والتطبيق نفسه يصبح بعدها جهاز التحكم</b> ويشارك شاشة هاتفك على التلفاز، فأبقِه.</div>
<h3>أو ثبّته بنفسك</h3>
<table class="files"><tr><th>تلفازك</th><th>الطريقة</th></tr>
<tr><td><b><bdi>Android TV</bdi></b> و<bdi>Google TV</bdi> و<bdi>Fire TV</bdi></td><td>تطبيق <bdi>Downloader</bdi> على التلفاز: {f('sofatube.github.io/tv')} (<bdi>Sofa Tube Installer</bdi>، صغير؛ ينزّل التطبيق الكامل)</td></tr>
<tr><td><b>LG</b> ‏(<bdi>webOS</bdi>)</td><td>وضع المطوّر، ثم {f('sofatube.github.io/lg')} و{f('sofatube.github.io/lg-phone')}</td></tr>
<tr><td><b><bdi>Samsung</bdi></b> ‏(<bdi>Tizen</bdi>)</td><td><bdi>Apps2Samsung</bdi> من هاتف <bdi>Android</bdi>، أو وحدة <bdi>TizenBrew</bdi> {f('sofatube')}</td></tr></table>
<p>كل الخطوات مع الصور: {f('sofatube.github.io/ar/install')}</p>
</div>
</div>
</section>'''


def _row(row):
    n, real, te, he, ta, ha, xe, xa = row
    te_tags = (' <span class="tag real">real TV</span>' if real else '') + (f' <span class="tag tv">{xe}</span>' if xe else '')
    ta_tags = (' <span class="tag real">تلفاز حقيقي</span>' if real else '') + (f' <span class="tag tv">{xa}</span>' if xa else '')
    cls = ' class="hi"' if real else ''
    return (f'<tr{cls}><td class="n">{n}</td><td class="bx"><span class="sq"></span> OK<br><span class="sq"></span> ✗</td>'
            f'<td class="en"><b>{te}</b>{te_tags}<span class="how">{he}</span></td>'
            f'<td class="ar" dir="rtl"><b>{ta}</b>{ta_tags}<span class="how">{ha}</span></td></tr>')


def _checklist(logo, check):
    # split into printed pages of PER_SHEET rows; a section heading is never left at a page's bottom
    pages, cur, count = [], [], 0
    for row in check:
        if len(row) == 2:
            if count >= PER_SHEET - 1:
                pages.append(cur); cur, count = [], 0
            cur.append(f'<tr class="section-row"><td colspan="2"></td><td>{row[0]}</td><td dir="rtl" style="text-align:right">{row[1]}</td></tr>')
            continue
        if count >= PER_SHEET:
            pages.append(cur); cur, count = [], 0
        cur.append(_row(row)); count += 1
    pages.append(cur)
    legend = ('<div class="duo legend"><div class="col">Tick <b>OK</b> or <b>✗</b> for each line; skip what you cannot try. Rows marked <span class="tag real">real TV</span> are the most important. Write the number of every ✗ on the report page.</div>'
              '<div class="col ar" dir="rtl">ضع علامة في <b>OK</b> أو <b>✗</b> لكل سطر، وتجاوز ما لا تستطيع تجربته. الأسطر المعلَّمة بـ<span class="tag real">تلفاز حقيقي</span> هي الأهم. اكتب رقم كل ✗ في صفحة التقرير.</div></div>')
    out = []
    for i, rows in enumerate(pages):
        more_en = ' (continued)' if i else ''
        more_ar = ' (تتمة)' if i else ''
        out.append(f'<section class="sheet">\n{_band(logo, "Every TV", "Test checklist" + more_en, "كل أجهزة التلفاز", "قائمة الفحص" + more_ar)}\n'
                   f'{legend if i == 0 else ""}<table class="check">{"".join(rows)}</table>\n</section>')
    return '\n'.join(out)


def _report(logo, mail, issues):
    field = lambda en, ar: f'<tr><td class="l">{en} <span class="ar" dir="rtl">{ar}</span></td><td class="f"></td></tr>'
    issues_short = issues.replace('https://', '')
    return f'''<section class="sheet">
{_band(logo, 'Report', 'What to send back', 'التقرير', 'ماذا ترسل إلينا')}
<div class="duo">
<div class="col en"><p>Send this page (a photo is fine) and, for anything that failed, <b>a photo or short video of the TV screen</b>. Videos help most for sound and speed problems.</p><p>Where to find the model and version: usually in the TV's <b>Settings → … → About</b> (the name differs by brand).</p></div>
<div class="col ar" dir="rtl" lang="ar"><p>أرسل هذه الصفحة (تكفي صورة لها)، ولكل ما لم ينجح <b>صورة أو فيديو قصيرًا لشاشة التلفاز</b>. الفيديو أنفع لمشكلات الصوت والسرعة.</p><p>تجد الطراز والإصدار عادةً في <b>الإعدادات ← … ← حول</b> في التلفاز (يختلف الاسم حسب الشركة).</p></div>
</div>
<table class="form">
{field('TV brand and model', 'شركة التلفاز وطرازه')}
{field('Year of the TV', 'سنة صنع التلفاز')}
{field('System version (webOS / Tizen / Android / Fire OS)', 'إصدار النظام')}
{field('Remote (colour buttons? Magic Remote?)', 'جهاز التحكم (أزرار ملونة؟ <bdi>Magic Remote</bdi>؟)')}
{field('Phone or computer you used', 'الهاتف أو الكمبيوتر الذي استخدمته')}
{field('Install went OK? How?', 'هل نجح التثبيت؟ وبأي طريقة؟')}
{field('Numbers with ✗', 'أرقام الأسطر التي عليها ✗')}
</table>
<h3>What went wrong, in your words · <span dir="rtl">ما الذي لم ينجح، بكلماتك</span></h3>
<div class="duo legend"><div class="col">For each problem: the line number, what you did, what you expected, what happened.</div><div class="col ar" dir="rtl">لكل مشكلة: رقم السطر، وما فعلته، وما توقعته، وما حدث.</div></div>
<div class="lines"><div></div><div></div><div></div><div></div><div></div><div></div></div>
<h3>What did you like? What should change? · <span dir="rtl">ما الذي أعجبك؟ وما الذي يجب تغييره؟</span></h3>
<div class="lines"><div></div><div></div><div></div></div>
<div class="sendto">
<span style="flex:1 1 100%">Send results to: <b>{mail}</b><br><span style="font-size:9.5pt">or open an issue: {issues_short}</span></span>
<span dir="rtl" style="flex:1 1 100%;text-align:right;font-size:14pt;line-height:1.4">أرسل النتائج إلى: <b><bdi dir="ltr">{mail}</bdi></b><br><span style="font-size:10pt">أو افتح بلاغًا: <bdi dir="ltr">{issues_short}</bdi></span></span>
</div>
</section>'''


def _status(logo, ver, status):
    rows = ''.join(f'<tr><td><b>{a}</b><span class="how">{b}</span></td><td class="ar" dir="rtl"><b>{c}</b><span class="how">{d}</span></td></tr>'
                   for a, b, c, d in status)
    return f'''<section class="sheet">
{_band(logo, ver, 'What has been tested', f'<bdi dir="ltr">{ver}</bdi>', 'ما الذي جُرِّب')}
<table class="status">{rows}</table>
<p class="foot">Sofa Tube (صوفا تيوب) is a free GPL-3.0 project built on webosbrew/youtube-webos, TizenBrew and TizenTube Cobalt. Not affiliated with YouTube, Google, LG or Samsung. YouTube is a trademark of Google LLC.</p>
</section>'''


def guide_html(docs, ver, mail, issues, check, status):
    logo = _logo(docs)
    rows = sum(1 for r in check if len(r) != 2)
    css = (HERE / 'guide.css').read_text(encoding='utf-8')
    body = '\n'.join([_cover(logo, ver).replace('{rows}', str(rows)), _install(logo), _checklist(logo, check),
                      _report(logo, mail, issues), _status(logo, ver, status)])
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>Sofa Tube Tester Guide · {ver}</title>\n<style>\n{css}\n'
            f'.status {{ width: 100%; border-collapse: collapse; }} .status td {{ vertical-align: top; width: 50%; font-weight: 400; padding: 4pt 5pt; border-bottom: 1px solid var(--line); }} .status .how {{ display: block; }}\n</style>\n</head>\n<body>\n<div class="wrap">\n{body}\n</div>\n</body>\n</html>\n')


def write_guide(docs, ver, mail, issues, check, status):
    (docs / 'testers').mkdir(exist_ok=True)
    (docs / 'testers' / 'guide.html').write_text(guide_html(docs, ver, mail, issues, check, status), encoding='utf-8', newline='\n')


def print_pdf(docs):
    edge = pathlib.Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    src = (docs / 'testers' / 'guide.html').resolve().as_uri()
    out = docs / 'testers' / 'SofaTube-Tester-Guide.pdf'
    before = out.stat().st_mtime if out.exists() else 0
    subprocess.run([str(edge), '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={out}', src], check=True, timeout=120)
    import time
    for _ in range(120):  # Edge hands the job to another process and returns before the file is written
        if out.exists() and out.stat().st_mtime > before:
            time.sleep(1)  # let it finish writing
            break
        time.sleep(0.5)
    else:
        sys.exit('the PDF was not written')
    print('wrote', out)


if __name__ == '__main__' and '--pdf' in sys.argv:
    print_pdf(HERE.parent / 'docs')
