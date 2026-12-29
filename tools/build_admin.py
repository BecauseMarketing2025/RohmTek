"""Build docs/admin.html from tools/admin_template.html, with the website's built-in product list as the starting point.
    python3 -I tools/build_admin.py
"""
import ast, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'docs')
S = seo.home_source(SITE)


def block(a, b):
    i = S.index(a)
    return S[i:S.index(b, i)]


shots = dict(re.findall(r"(\w+):'(img/[^']+)'", block('const SHOTS={', '};')))
pages = dict(re.findall(r"(\w+):'([\w-]+\.html)'", block('const PDP={', '};')))
extra = {m[0]: (ast.literal_eval(m[1]), ast.literal_eval(m[2])) for m in
         re.findall(r"\n\s*(\w+):\{n:\d+,ship:'\w+',specs:(\[\[.*?\]\]),best:(\[.*?\])\}", block('const EQX={', '\n};'))}
out = []
for m in re.finditer(r"\{id:'(\w+)',mfr:'(.*?)',name:'(.*?)',cat:'(\w+)',catL:'(.*?)',img:'([^']*)'(?:,pos:'([^']*)')?,d:'(.*?)'\}", block('const PRODUCTS=[', '\n];')):
    i, mfr, name, cat, catL, img, pos, d = m.groups()
    out.append(dict(id=i, hidden=False, mfr=mfr, name=name, cat=cat, catL=catL, d=d, long='', specs=extra[i][0], best=extra[i][1], tags=[], shot=shots.get(i, ''), img=img, pos=pos or ''))
assert len(out) == len(extra) == len(pages) and out, (len(out), len(extra), len(pages))
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
t = open(os.path.join(HERE, 'admin_template.html'), encoding='utf-8').read()
for k, v in (('/*BUILT_IN*/[]', js(out)), ('/*PAGES*/{}', js(pages))):
    assert t.count(k) == 1, k
    t = t.replace(k, v)
open(os.path.join(SITE, 'admin.html'), 'w', encoding='utf-8').write(t)
print('wrote admin.html', len(out), 'products')
