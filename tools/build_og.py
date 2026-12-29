"""Render the 1200x630 social share cards (docs/img/og/<page>.jpg) with headless Chrome. macOS only (uses sips).
    python3 -I tools/build_og.py
"""
import os, subprocess, tempfile, html
HERE = os.path.dirname(os.path.abspath(__file__)); DOCS = os.path.abspath(os.path.join(HERE, '..', 'docs'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
# page: (label, headline, photo, focus, studio?)
CARDS = {
    'home': ('Houston, TX', 'Instrument rentals, lab services & data', 'kit-4.jpg', '60% 40%', 0),
    'equipment': ('Equipment rentals', 'Field-ready analytical instruments', 'xrf-titan-kit-3.jpg', '50% 50%', 0),
    'lab': ('Laboratory services', 'XRD, XRF, TOC, FT\u2011IR & more', 'xrd-d8-loaded-sample-01.jpg', '60% 50%', 0),
    'industries': ('Industries', 'Built for the work you do', 'ind-oil-gas-web.jpg', '50% 50%', 0),
    'pulse': ('Pulse data delivery', 'Your project data, delivered', 'pulse-fleet-map.jpg', '50% 50%', 0),
    'resources': ('Resources', 'Guides from people who run the instruments', 'xrf-pressed-pellet-01.jpg', '50% 50%', 0),
    'about': ('About RohmTek', 'Scientists behind the data', 'ey-smiling.jpg', '60% 30%', 0),
    'bruker': ('Certified Bruker Distributor', 'Bruker XRF & FT\u2011IR: rent or buy', 'xrf-tracer-5.jpg', '50% 50%', 0),
    'guide-choosing-xrf-analyzer': ('Buying guide', 'How to choose the right XRF analyzer', 'xrf-tracer-3.jpg', '60% 50%', 0),
    'guide-rent-vs-buy-analytical-equipment': ('Rent vs. buy', 'Renting versus purchasing analytical equipment', 'kit-6.jpg', '50% 50%', 0),
    'guide-sample-preparation': ('Lab basics', 'Why sample preparation decides your data', 'sieve-and-split-2.jpg', '50% 50%', 0),
    'bruker-tracer-5g': ('Handheld XRF rental', 'Bruker Tracer 5g', 'shot-tracer.webp', '', 1),
    'bruker-s1-titan': ('Handheld XRF rental', 'Bruker S1 Titan', 'shot-titan.webp', '', 1),
    'bruker-ctx': ('Benchtop XRF rental', 'Bruker CTX', 'shot-ctx.webp', '', 1),
    'bruker-alpha-ii': ('FT-IR rental', 'Bruker Alpha II', 'shot-alpha.webp', '', 1),
    'olympus-vanta-m': ('Handheld XRF rental', 'Olympus Vanta M', 'shot-vanta.webp', '', 1),
    'thermo-niton-xl3t-goldd': ('Handheld XRF rental', 'Thermo Niton XL3t GOLDD+', 'shot-niton.webp', '', 1),
    'ner-tinyperm3': ('Permeability rental', 'NER TinyPerm3', 'shot-tinyperm.webp', '', 1),
    'equotip-piccolo-2': ('Hardness rental', 'Proceq Equotip Piccolo 2', 'shot-equotip.webp', '', 1),
    'retsch-mm400': ('Sample prep rental', 'Retsch MM 400 Mixer Mill', 'shot-mm400.webp', '', 1),
}
T = '''<!doctype html><meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#0b0d0c;font-family:Roboto,"Helvetica Neue",Arial,sans-serif;color:#fff;position:relative}}
.p{{position:absolute;{box}}}.p img{{width:100%;height:100%;object-fit:{fit};object-position:{pos}}}
.g{{position:absolute;inset:0;background:{grad}}}
.t{{position:absolute;left:64px;top:56px;bottom:56px;width:{tw}px;display:flex;flex-direction:column;justify-content:space-between}}.l{{height:74px;width:311px}}
small{{display:block;font:500 25px/1.2 "Roboto Mono",Menlo,monospace;letter-spacing:.09em;text-transform:uppercase;color:#23bf25;margin-bottom:20px}}h1{{font-size:{fs}px;line-height:1.04;letter-spacing:-.02em;margin:0;text-wrap:balance}}
.u{{position:absolute;left:0;bottom:0;height:10px;width:100%;background:#23bf25}}</style>
<div class=p><img src="file://{img}"></div><div class=g></div><div class=t><img class=l src="file://{logo}"><div><small>{lab}</small><h1>{h}</h1></div></div><div class=u></div>'''
os.makedirs(os.path.join(DOCS, 'img', 'og'), exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    for k, (lab, h, img, pos, studio) in CARDS.items():
        doc = T.format(img=os.path.join(DOCS, 'img', img), logo=os.path.join(DOCS, 'img', 'logo-white.png'), lab=html.escape(lab), h=html.escape(h),
                       pos=pos or '50% 50%', fit='contain' if studio else 'cover', tw=560 if studio else 720, fs=70 if studio else 74,
                       box='right:0;top:0;width:520px;height:630px;padding:56px;background:#fff' if studio else 'inset:0',
                       grad='none' if studio else 'linear-gradient(90deg,rgba(0,0,0,.92) 0,rgba(0,0,0,.72) 48%,rgba(0,0,0,.12) 100%)')
        f = os.path.join(tmp, k + '.html'); png = os.path.join(tmp, k + '.png'); open(f, 'w', encoding='utf-8').write(doc)
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--no-first-run', f'--user-data-dir={tmp}/prof', '--window-size=1200,630', f'--screenshot={png}', 'file://' + f], capture_output=True, timeout=60)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '78', png, '--out', os.path.join(DOCS, 'img', 'og', k + '.jpg')], capture_output=True)
        print(k, os.path.getsize(os.path.join(DOCS, 'img', 'og', k + '.jpg')) // 1024, 'KB')
