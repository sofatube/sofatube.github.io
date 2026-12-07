# The share picture docs/assets/share-{en,ar}.png (1200x630, link preview and share sheet), 2026-12-07.
# Not served. Real screens only, put next to these files before running:
#   tv1-<l>.jpg   docs/assets/shots/<l>/star_menu.jpg (TV, Action menu over a playing video)
#   tv2-<l>.jpg   docs/assets/shots/<l>/prayer_lock.jpg (TV, prayer time and PIN)
#   card-<l>.png  code repo: node tools/phone/share-send-ui.mjs <l> -> share-<l>-3-on.png (Share screen card, sharing)
#   phone-<l>.png code repo: node tools/phone/regroup-ui.mjs <l> 390 -> regroup-<l>-390-remote.png, top 780x1280 px
#                 (the 0.9.7 phone page, Remote tab with the five tabs; headless Chromium, stand-in TV)
#   icon.svg (docs/icon.svg), baloo.woff2 (docs/assets/fonts/BalooBhaijaan2-ExtraBold-subset.woff2)
# Then: python make.py; PW=<playwright-core dir> CHROME=<chrome.exe> node render.mjs (headless) -> out-<l>.png;
# save with PIL optimize=True (about 255 KB each, under WhatsApp's ~300 KB).
import json
T = open('tpl.html', encoding='utf-8').read()
D = {
 'en': dict(DIR='ltr', NAME='Sofa Tube', TAG='A better <b>YouTube</b> app for your TV',
   ITEMS=['No ads, real playback speed', 'Kid mode and PIN locks', 'Prayer times', 'Your phone is the remote', "Your phone's or computer's screen on the TV"],
   FOOT='Free and open source<br>Android TV · Google TV · Fire TV · Samsung · LG',
   UNDER='The phone remote: Watch · Remote · Show · Family · Settings',
   L=['On the TV', 'Prayer time and PIN', 'Screen sharing', 'Phone remote']),
 'ar': dict(DIR='rtl', NAME='صوفا تيوب', TAG='تطبيق <b><bdi>YouTube</bdi></b> أفضل لتلفازك',
   ITEMS=['دون إعلانات، وبسرعة تشغيل حقيقية', 'وضع الأطفال والقفل بالرمز السري', 'أوقات الصلاة', 'هاتفك جهاز التحكم', 'شاشة هاتفك أو الكمبيوتر على التلفاز'],
   FOOT='مجاني ومفتوح المصدر<br><bdi>Android TV</bdi> · <bdi>Google TV</bdi> · <bdi>Fire TV</bdi> · <bdi>Samsung</bdi> · <bdi>LG</bdi>',
   UNDER='جهاز التحكم من الهاتف: المشاهدة · جهاز التحكم · العرض · العائلة · الإعدادات',
   L=['على التلفاز', 'وقت الصلاة والرمز السري', 'مشاركة الشاشة', 'جهاز التحكم من الهاتف']),
}
side = {'ltr': 'left', 'rtl': 'right'}
for l, d in D.items():
    s = side[d['DIR']]
    pos = [f'top:52px;{s}:432px', f'top:467px;{s}:930px', f'top:286px;{s}:432px', f'top:52px;{s}:930px']
    # crop the card above its connection numbers (the AR card is taller)
    card = ''
    h = T.replace('<html>', f'<html lang="{l}" dir="{d["DIR"]}">')
    for k in ('NAME', 'TAG', 'FOOT', 'UNDER'):
        h = h.replace('{' + k + '}', d[k])
    h = h.replace('{ITEMS}', ''.join(f'<li>{x}</li>' for x in d['ITEMS'])).replace('{L}', l).replace('{CARDCSS}', card)
    for i in range(4):
        h = h.replace('{P%d}' % (i + 1), pos[i]).replace('{L%d}' % (i + 1), d['L'][i])
    open(f'share-{l}.html', 'w', encoding='utf-8').write(h)
