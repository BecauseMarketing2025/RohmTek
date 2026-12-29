"""Build docs/industries.html (Industries Served) from the homepage's INDUSTRIES data.
    python3 -I tools/build_industries.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import SRC, build, hero, section_bar, slice_quote

F = 'industries.html'
SLUGS = ['oil-gas', 'mining', 'geothermal', 'carbon', 'metals', 'agriculture', 'art', 'battery', 'semiconductor']
SHORT = ['Oil & Gas', 'Mining', 'Geothermal', 'CCS', 'Metals', 'Agriculture', 'Art', 'Battery', 'Semiconductor']
METHOD_LINK = {'XRD': 'xrd', 'XRF': 'elemental', 'TOC': 'toc', 'FT-IR': 'ftir', 'Sample Prep': 'prep', 'Microscopy': 'micro', 'Density': 'physical'}
KEEP = ['overview', 'fit', 'quote'] + SLUGS

# read the homepage's industry data so both pages stay in step
raw = SRC[SRC.index('const INDUSTRIES=[') + len('const INDUSTRIES=['):]
raw = raw[:raw.index('];')]
IND = []
for m in re.finditer(r"\{n:'(.*?)',mi:'(.*?)',img:'(.*?)',t:'(.*?)',p:'(.*?)',eq:\[(.*?)\],m:\[(.*?)\]\}", raw):
    n, mi, img, t, p, eq, me = m.groups()
    IND.append(dict(n=n, img=img, t=t, p=p, eq=re.findall(r"'(.*?)'", eq), m=re.findall(r"'(.*?)'", me)))
assert len(IND) == 9, len(IND)
esc = lambda s: s.replace('&', '&amp;').replace('&amp;amp;', '&amp;')

tiles = ''.join(
    f'<a class="it rv d{i % 4}" href="#{SLUGS[i]}"><img src="{d["img"]}" alt="" loading="lazy"><span class="it-n">0{i+1}</span><b>{esc(d["n"])}</b><span class="it-go" aria-hidden="true">→</span></a>'
    for i, d in enumerate(IND))

sections = ''
for i, d in enumerate(IND):
    eq = ''.join(f'<a href="equipment.html">{e}</a>' for e in d['eq'])
    me = ''.join(f'<a href="lab.html#{METHOD_LINK[x]}">{x}</a>' if x in METHOD_LINK else f'<span>{x}</span>' for x in d['m'])
    sections += f'''<section class="sec {'ab-white' if i % 2 == 0 else 'light'}" id="{SLUGS[i]}">
  <div class="wrap split{' flip' if i % 2 else ''}">
    <div class="split-ph rv"><img src="{d["img"]}" alt="{esc(d["n"])}" loading="lazy"><span class="tag">0{i+1} · {esc(d["n"])}</span></div>
    <div class="split-tx rv d1"><span class="eyebrow">{esc(d["n"])}</span><h2 class="h2">{d["t"]}</h2><p>{d["p"]}</p>
      <span class="chip-k">Common equipment</span><div class="chips">{eq}</div>
      <span class="chip-k">Lab methods</span><div class="chips">{me}</div>
      <a class="btn ind-cta" href="#quote">Start a {esc(SHORT[i]) if i != 3 else 'CCS'} inquiry <span class="arr">→</span></a>
    </div>
  </div>
</section>
'''

MAIN = (hero('Industries', 'Industries served',
             'Built for <span>the work you do.</span>',
             'From energy systems to cultural preservation, we support the people pushing science forward, with analytical tools, lab services and interpretation tailored to each field.',
             '<a class="btn" href="#overview">Find your industry <span class="arr">→</span></a><a class="btn ghost" href="#quote">Talk to a specialist</a>',
             'img/ind-mining-web.jpg',
             stats=[('09', 'Industries served, from energy to art'), ('TOP 10', 'Reynolds Cup 2024 lab ranking in clays'),
                    ('5', 'Lab disciplines, elemental to petrophysical'), ('HOU', 'In-house lab in Houston, Texas')], pos='60% 50%')
        + section_bar([('overview', 'All industries')] + [(s, SHORT[i]) for i, s in enumerate(SLUGS)] + [('fit', 'Not sure?')])
        + f'''<section class="sec ab-white" id="overview" data-note>
  <div class="note"><b>Industries</b>Copy and equipment pairings come from the homepage industry data (from rohmtek.com/industries-served). Equipment chips open the catalog; method chips open Lab Services.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Who we collaborate with</span><h2 class="h2 rv d1">Nine industries, one team.</h2></div><p class="lede rv d2">Our work helps drive smarter decisions, accelerate discovery and ensure technical credibility at every step.</p></div>
    <div class="its">{tiles}</div>
  </div>
</section>
''' + sections + '''<section class="sec ab-white" id="fit" data-note>
  <div class="wrap">
    <div class="band rv"><div><h2>Not sure where you fit?</h2><p>We often collaborate with multi-disciplinary teams and hybrid applications. Connect with us to find the right tools or services for your needs.</p></div>
      <div class="acts"><a class="btn" href="#quote">Connect with a specialist <span class="arr">→</span></a><a class="btn ghost" href="equipment.html">I\u2019m ready to rent</a></div></div>
  </div>
</section>
''' + slice_quote(F, KEEP))

CSS = r'''
/* ================= Industries page ================= */
.ab-white{background:var(--white)}
.its{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.it{position:relative;display:flex;align-items:flex-end;gap:12px;aspect-ratio:16/8;border-radius:var(--r-lg);overflow:hidden;text-decoration:none;color:var(--white);padding:18px 20px;isolation:isolate;background:var(--ink)}
.it img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform .8s var(--ease)}
.it::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(0,0,0,.85),rgba(0,0,0,.15) 65%)}
.it:hover img{transform:scale(1.05)}
.it-n{font:500 11px/1 var(--f-mono);letter-spacing:.1em;color:var(--green);padding-bottom:3px}
.it b{font:700 20px/1.15 var(--f-display);flex:1}
.it-go{width:34px;height:34px;border-radius:50%;border:1px solid rgba(255,255,255,.4);display:grid;place-items:center;transition:background .3s,border-color .3s,color .3s}
.it:hover .it-go{background:var(--green);border-color:var(--green);color:#04140a}
.it:focus-visible{outline:2px solid var(--green);outline-offset:3px}
.ind-cta{justify-self:start;margin-top:6px}
@media (max-width:1000px){.its{grid-template-columns:1fr 1fr}}
@media (max-width:620px){.its{grid-template-columns:1fr}}
'''

build(F, 'Industries: Oil & Gas, Mining, Geothermal & More | RohmTek', 'Analytical instruments, lab services and data interpretation for oil and gas, mining, geothermal, carbon capture, metals, agriculture, art and more.',
      KEEP, MAIN, CSS)
