# The share pictures (not served; run by hand when the positioning or the screens change):
#   docs/assets/share-{en,ar}.png  1200x630, link preview and share sheet (keep under ~300 KB for chat apps)
#   docs/assets/social-preview.png 1280x640, GitHub social preview and README picture (under 1 MB)
# Real screens only, all taken from docs/assets/shots/<l>/ (copied here by this script):
#   tv-<l>.jpg      EN n97_ready.jpg (Sofa Tube's first-time setup on the TV: ready-made settings),
#                   AR prayer_lock.jpg (prayer time and PIN): the same pictures as the home page hero
#   remote-<l>.jpg  n97_remote.jpg (the 0.9.7 phone page, Remote tab)
# One TV and one phone, little overlap: the picture is often shown about 500 px wide (chat apps),
# where the headline and the bullets must stay the clear focus.
# No YouTube logo and no red play button anywhere in the picture.
# Run from this folder: python make.py; PW=<playwright-core dir> CHROME=<chrome.exe> node render.mjs
# (headless) -> out-*.png; python make.py save (PIL optimize) -> docs/assets/, removes the working copies.
import shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
DOCS = HERE.parent.parent / 'docs'
T = (HERE / 'tpl.html').read_text(encoding='utf-8')
D = {
 'en': dict(DIR='ltr', NAME='Sofa Tube', TV='n97_ready',
   HEAD='Everything your family wants from the TV, in <b>one free app</b>',
   ITEMS=['YouTube without ads', 'Your phone is the remote', 'Rules for the kids, prayer times',
          'Game night and screen sharing', 'Help from away, with consent'],
   FOOT='Free · open source · no account<br>Android TV · Google TV · Fire TV · Samsung · LG',
   L=['On the TV', 'Phone remote']),
 'ar': dict(DIR='rtl', NAME='صوفا تيوب', TV='prayer_lock',
   HEAD='كل ما تريده عائلتك من التلفاز، في <b>تطبيق واحد مجاني</b>',
   ITEMS=['أوقات الصلاة ورمضان والقرآن', 'قواعد للأطفال يحميها الرمز السري', '<bdi>YouTube</bdi> دون إعلانات',
          'هاتفك جهاز التحكم', 'مساعدة من خارج المنزل، بإذن'],
   FOOT='مجاني ومفتوح المصدر، ودون حساب<br><bdi>Android TV</bdi> · <bdi>Google TV</bdi> · <bdi>Fire TV</bdi> · <bdi>Samsung</bdi> · <bdi>LG</bdi>',
   L=['على التلفاز', 'جهاز التحكم من الهاتف']),
}
# (name, lang, width, height, text width, headline size)
OUT = [('share-en', 'en', 1200, 630, 470, 40), ('share-ar', 'ar', 1200, 630, 480, 33),
       ('social-preview', 'en', 1280, 640, 520, 42)]

def html(lang, W, H, TW, HS):
    d = D[lang]
    TVE = 130                             # the TV on the far side of the text, the phone at the edge
    TVW = W - TW - 46 - 44 - TVE
    TVT = 104
    PW = 182
    P1T = H - 40 - round(PW * 700 / 390)  # the phone overlaps only the TV's lower corner
    v = dict(W=W, H=H, TW=TW, HS=HS, TVW=TVW, TVT=TVT, TVE=TVE, PW=PW, P1T=P1T, L=lang,
             NAME=d['NAME'], HEAD=d['HEAD'], FOOT=d['FOOT'],
             ITEMS=''.join(f'<li><span>{x}</span></li>' for x in d['ITEMS']),
             LP1=f'top:{TVT - 16}px;inset-inline-start:{W - TVE - TVW + 14}px',
             LP2=f'top:{P1T - 16}px;inset-inline-end:{30 + 14}px')
    for i in range(2):
        v[f'L{i + 1}'] = d['L'][i]
    h = T.replace('<html>', f'<html lang="{lang}" dir="{d["DIR"]}">')
    for k, x in v.items():
        h = h.replace('{' + k + '}', str(x))
    return h

if sys.argv[1:] == ['save']:
    from PIL import Image
    for name, *_ in OUT:
        im = Image.open(HERE / f'out-{name}.png').convert('RGB')
        im = im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG) if name.startswith('share') else im
        dst = DOCS / 'assets' / f'{name}.png'
        im.save(dst, optimize=True)
        print(dst.name, im.size, dst.stat().st_size // 1024, 'KB')
    # the working copies are not kept (the template, make.py and render.mjs are)
    for f in HERE.iterdir():
        if f.name.startswith(('out-', 'tv-', 'remote-')) or f.name in ('icon.svg', 'baloo.woff2')                 or f.name in [n + '.html' for n, *_ in OUT]:
            f.unlink()
else:
    shutil.copy(DOCS / 'icon.svg', HERE / 'icon.svg')
    shutil.copy(DOCS / 'assets/fonts/BalooBhaijaan2-ExtraBold-subset.woff2', HERE / 'baloo.woff2')
    for l, d in D.items():
        shutil.copy(DOCS / f'assets/shots/{l}/{d["TV"]}.jpg', HERE / f'tv-{l}.jpg')
        shutil.copy(DOCS / f'assets/shots/{l}/n97_remote.jpg', HERE / f'remote-{l}.jpg')
    for name, lang, W, H, TW, HS in OUT:
        (HERE / f'{name}.html').write_text(html(lang, W, H, TW, HS), encoding='utf-8')
