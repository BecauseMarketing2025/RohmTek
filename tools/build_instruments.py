"""Build one page per rental instrument (docs/<slug>.html), keeping rohmtek.com's URL slugs.
Content: tools/instruments_data.py (from rohmtek.com) plus the homepage's PRODUCTS / EQX data.
    python3 -I tools/build_instruments.py
"""
import os, re, sys
import sys as _sys; _sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__))); import seo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import SITE, SRC, build, section_bar, slice_quote
from instruments_data import INSTR

# ---------- homepage product data ----------
prods = {}
for m in re.finditer(r"\{id:'(\w+)',mfr:'(.*?)',name:'(.*?)',cat:'(\w+)',catL:'(.*?)',img:'([^']*)'(?:,pos:'[^']*')?,d:'(.*?)'", SRC):
    pid, mfr, name, cat, catL, img, d = m.groups()
    prods[pid] = dict(id=pid, mfr=mfr, name=name, cat=cat, catL=catL, img=img, d=d)
shots = dict(re.findall(r"(\w+):'(img/shot-[\w-]+\.webp)'", SRC[SRC.index('const SHOTS='):SRC.index('const SHOTS=') + 600]))
eqx = SRC[SRC.index('const EQX={'):]
eqx = eqx[:eqx.index('\n};')]
best = {k: re.findall(r"'(.*?)'", v) for k, v in re.findall(r"\n\s*(\w+):\{n:\d+,ship:'\w+',specs:.*?best:\[(.*?)\]", eqx)}
ORDER = [p for p in ['tracer', 'titan', 'vanta', 'alpha', 'ctx', 'niton', 'tinyperm', 'equotip', 'mm400'] if p in prods]
assert len(ORDER) == 9 and set(INSTR) == set(ORDER), (ORDER, list(INSTR))
XRF = {'tracer', 'titan', 'ctx', 'vanta', 'niton'}
esc = lambda s: s.replace('&', '&amp;')
TITLE = {'tracer': ': Handheld XRF', 'titan': ': Handheld XRF', 'vanta': ': Handheld XRF', 'ctx': ': Portable Benchtop XRF', 'tinyperm': ': Permeameter', 'equotip': ': Hardness Tester'}
# search descriptions, cut from the page copy so they end on a full sentence
META = {
    'titan': 'Rent the Bruker S1 Titan, a rugged 3.3 lb handheld XRF analyzer for scrap sorting, positive material identification (PMI), manufacturing QA and mining.',
    'tracer': 'Rent the Bruker Tracer 5g, a research-grade handheld XRF with advanced filtering, a high-resolution SDD and customizable method development.',
    'alpha': 'Rent the Bruker Alpha II, a portable FT-IR system for materials verification, polymer analysis and chemical identification in small or mobile workspaces.',
    'vanta': 'Rent the Olympus Vanta M, a rugged handheld XRF for mining, scrap, manufacturing QA and environmental fieldwork in heat, cold, moisture and dust.',
    'tinyperm': 'Rent the NER TinyPerm3 to measure permeability and fracture aperture in the field or on core samples, with wireless data logging. No lab setup required.',
    'niton': 'Rent the Thermo Niton XL3t GOLDD+, a rugged handheld XRF for alloy identification, gold karat verification and elemental screening in the field.',
    'equotip': 'Rent the Proceq Equotip Piccolo 2, a handheld hardness tester for weld inspection, material verification and mechanical QA in the field.',
}


def page(pid):
    p, c = prods[pid], INSTR[pid]
    fname = c['slug'] + '.html'
    shot, use = shots.get(pid, ''), p['img']
    views = [('shot', 'Product', shot)] if shot else []
    if use:
        views.append(('use', 'In use', use))
    if pid == 'tracer':
        views.append(('3d', '3D', ''))
    first = views[0]
    tabs = ''.join(f'<button type="button" data-v="{v}" aria-pressed="{str(i == 0).lower()}">{l}</button>' for i, (v, l, _) in enumerate(views)) if len(views) > 1 else ''
    lazy = ' loading="lazy"'
    imgs = ''.join(f'<img class="pd-img {v}{" on" if i == 0 else ""}" src="{src}" alt="{p["mfr"]} {p["name"]}{" in use" if v == "use" else ""}"{"" if i == 0 else lazy}>' for i, (v, _, src) in enumerate(views) if src)
    chips = ''.join(f'<span>{esc(b)}</span>' for b in best.get(pid, []))
    key = c['specs'][:4]
    keyhtml = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in key)
    incl = [('Calibrated and certified', 'Arrives calibrated, with a current calibration certificate, ready to use.'),
            ('24/7 troubleshooting', 'Reach a real person who knows the instrument, any time you need help.'),
            ('Custom calibrations', 'Calibrations developed with your reference materials and preferences.'),
            ('Radiation safety training' if pid in XRF else 'Training & QA/QC support',
             'Training and certification for X-ray tools, plus help with state compliance.' if pid in XRF else 'Guides, onboarding and multiple levels of QA/QC support.')]
    incl_html = ''.join(f'<div class="inc"><b>{t}</b><p>{d}</p></div>' for t, d in incl)
    specs_html = ''.join(f'<div class="sp"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['specs'])
    apps_html = ''.join(f'<article class="app rv d{i % 3}"><span class="app-n">0{i+1}</span><h3>{t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(c['apps']))
    faq_html = ''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq'])
    rel = [x for x in ORDER if x != pid and prods[x]['cat'] == p['cat']] + [x for x in ORDER if x != pid and prods[x]['cat'] != p['cat']]
    rel_html = ''.join(f'<a class="rel rv d{i}" data-id="{x}" href="{INSTR[x]["slug"]}.html"><div class="rel-ph"><img src="{shots.get(x) or prods[x]["img"]}" alt="" loading="lazy"></div><small>{prods[x]["mfr"]} · {esc(prods[x]["catL"])}</small><b>{prods[x]["name"]}</b><span class="rel-go">View instrument →</span></a>' for i, x in enumerate(rel[:3]))
    why = c['why'] or p['d']
    xrf_note = ' Radiation safety training is required to operate X-ray tools, and we can provide it.' if pid in XRF else ''
    placeholder = '<div class="note"><b>MM 400 · placeholder copy</b>The MM 400 has no page on rohmtek.com yet; specs, applications and FAQ answers marked in brackets need approval.</div>' if pid == 'mm400' else ''

    main = f'''<section class="pdh" data-note>
  <div class="note"><b>Instrument page · {p["name"]}</b>Copy and specs from the current rohmtek.com page, whose address redirects here at launch. Request-only: no prices or cart.</div>
  <div class="wrap pdh-in">
    <div class="pdh-tx">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="equipment.html">Equipment rentals</a><span aria-hidden="true">/</span><span aria-current="page">{p["name"]}</span></nav>
      <h1><small class="eyebrow">{p["mfr"]} · {esc(p["catL"])}</small> {p["name"]}</h1>
      <div id="pdTags"></div>
      <p class="pd-tag">{c["tag"]}</p>
      <p class="pd-desc" id="pdDesc">{c["desc"]}</p>
      <dl class="pd-key">{keyhtml}</dl>
      {f'<div class="pd-best"><em>Best for</em>{chips}</div>' if chips else ''}
      <div class="pd-ctas"><button class="btn add" type="button" data-id="{pid}" aria-pressed="false">+ Request availability</button><a class="btn line" href="#quote">Ask a specialist</a></div>
      <p class="pd-small">Request-only rental: a specialist confirms the model, accessories and dates before anything ships.</p>
    </div>
    <div class="pd-media{' studio' if first[0] == 'shot' else ''}" id="pdMedia" data-id="{pid}">
      {imgs}<div class="pd-3d" id="pd3d" hidden><span class="s3-load">Loading 3D model…</span></div>
      {f'<div class="pd-views" role="group" aria-label="View">{tabs}</div>' if tabs else ''}
    </div>
  </div>
</section>
''' + section_bar([('overview', 'Overview'), ('specs', 'Specs'), ('apps', 'Applications'), ('ifaq', 'FAQ'), ('related', 'Related')], ('quote', 'Request availability')) + f'''
<section class="sec pd-white" id="overview" data-note>
  {placeholder}
  <div class="wrap ov">
    <div><span class="eyebrow rv">Why rent from RohmTek</span><h2 class="h2 rv d1">Field-ready, with experts behind it.</h2></div>
    <div class="ov-r rv d2"><p class="lede">{why}</p><p>Our equipment is selected for reliability and precision, with optimized settings and calibrations for more accurate analyses.{xrf_note}</p></div>
  </div>
  <div class="wrap incs">{incl_html}</div>
</section>
<section class="sec light" id="specs" data-note>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Core features &amp; specs</span><h2 class="h2 rv d1">{p["name"]} specifications.</h2></div><a class="txt-link rv" href="equipment.html">Compare instruments →</a></div>
    <dl class="specs-t rv">{specs_html}</dl>
  </div>
</section>
<section class="sec pd-white" id="apps" data-note>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Top applications</span><h2 class="h2 rv d1">Where the {p["name"]} shines.</h2></div></div>
    <div class="apps{" two" if len(c["apps"]) == 2 else ""}">{apps_html}</div>
  </div>
</section>
<section class="sec light" id="ifaq" data-note>
  <div class="wrap faq-wrap">
    <div><span class="eyebrow rv">FAQ</span><h2 class="h2 rv d1">Renting the {p["name"]}.</h2><p class="lede rv d2">Questions about your project? Call <a href="tel:+17134856939">713-485-6939</a>.</p></div>
    <div class="qa">{faq_html}</div>
  </div>
</section>
<section class="sec pd-white" id="related">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Related instruments</span><h2 class="h2 rv d1">You might also need.</h2></div><a class="txt-link rv" href="equipment.html">All equipment →</a></div>
    <div class="rels">{rel_html}</div>
  </div>
</section>
''' + slice_quote(fname, ['overview', 'specs', 'apps', 'ifaq', 'related'])
    _path = '/' + fname   # the old /equipment-rentals/<slug>/ address redirects here (tools/redirects.py)
    _img = re.search(r'img/shot-[^"]+', main)
    _prod = seo.ld({'@type': 'Product', 'name': f'{p["mfr"]} {p["name"]}', 'brand': {'@type': 'Brand', 'name': p['mfr']},
                    'category': p['catL'], 'description': seo.trim_desc(c['desc'], 300), 'url': seo.url(_path),
                    'image': seo.url('/' + _img.group(0)) if _img else seo.url(seo.OG_IMAGE)})
    build(fname, f'{p["mfr"]} {p["name"]} Rental{TITLE.get(pid, "")} | RohmTek', META.get(pid, esc(c['desc'])), ['overview', 'specs', 'apps', 'ifaq', 'related'], main, CSS, JS, path=_path, extra_ld=[_prod])


JS = r'''
/* ---------- Instrument page ---------- */
$$('.pdh .add[data-id]').forEach(b=>{const id=b.dataset.id;const on=quote.has(id);b.classList.toggle('added',on);b.setAttribute('aria-pressed',on);b.textContent=on?'✓ Added to quote':'+ Request availability';
  b.addEventListener('click',()=>{toggleQuote(id);const t=document.querySelector('input[name="type"][value="rental"]');if(t&&quote.has(id)){t.checked=true;t.dispatchEvent(new Event('change',{bubbles:true}))}})});
/* changes saved on admin.html: tags, photos, longer description, or an instrument taken off the list */
{const m=document.getElementById('pdMedia'),id=m&&m.dataset.id;if(id){
  const paint=()=>{const p=PRODUCTS.find(x=>x.id===id),b=$('.pdh .add'),off=!p;
    $('#pdTags').innerHTML=p?tagsH(p).replace('class="ptags"','class="ptags flow"'):'';
    b.hidden=off;let n=$('#pdOff');if(off&&!n){n=document.createElement('p');n.id='pdOff';n.className='pd-off';n.textContent='This instrument is not on the current rental list. Ask a specialist about options.';$('.pd-ctas').before(n)}if(n)n.hidden=!off;
    $$('.rel[data-id]').forEach(a=>a.hidden=!hasP(a.dataset.id));
    if(!p)return;const b0=BUILTIN.p.find(x=>x.id===id);
    const pic=(cls,k)=>{const i=$('.pd-img.'+cls,m);if(i&&p[k]&&p[k]!==b0[k]){i.removeAttribute('srcset');i.src=p[k]}};pic('shot','shot');pic('use','img');
    if(p.long)$('#pdDesc').innerHTML=p.long};
  paint();onCatalog.push(paint)}}
{const m=document.getElementById('pdMedia');if(m){const id=m.dataset.id,d3=document.getElementById('pd3d');let mounted=false;
  $$('.pd-views button',m).forEach(b=>b.addEventListener('click',()=>{const v=b.dataset.v;
    $$('.pd-views button',m).forEach(x=>x.setAttribute('aria-pressed',x===b));
    $$('.pd-img',m).forEach(i=>i.classList.toggle('on',i.classList.contains(v)));
    m.classList.toggle('studio',v==='shot'||v==='3d');d3.hidden=v!=='3d';
    if(v==='3d'&&!mounted&&typeof mount3d==='function'){mounted=true;mount3d(d3,id)}}))}}
'''

CSS = r'''
/* ================= Instrument page ================= */
.pd-white{background:var(--white)}
/* light hero: the header sits on solid black instead of floating over the page */
.hdr{background:rgba(6,7,7,.96)!important;border-bottom-color:var(--line-d)!important}
.pd-3d[hidden]{display:none!important}
.pd-ctas .add{background:var(--green);color:#04140a;border-color:var(--green)}
.pd-ctas .add:hover{background:#2fd131}
.pd-ctas .add.added{background:var(--ink);color:var(--white);border-color:var(--ink)}
.pdh{background:var(--paper);padding:clamp(28px,5vh,56px) 0 clamp(36px,6vh,64px);border-bottom:1px solid var(--grey)}
.pdh .crumbs{color:var(--mute)}.pdh .crumbs a{color:var(--mute)}.pdh .crumbs a:hover{color:var(--ink)}.pdh .crumbs [aria-current]{color:var(--ink)}
.pdh-in{display:grid;grid-template-columns:1fr 1.05fr;gap:clamp(28px,5vw,72px);align-items:center}
.pdh-tx{display:grid;gap:14px;align-content:start}
.pdh h1{font:700 clamp(38px,4.6vw,66px)/1 var(--f-display);letter-spacing:-.025em}
.pd-off{padding:12px 14px;border-left:3px solid var(--green);background:var(--white);font-weight:600}
.rel[hidden],.pdh .add[hidden]{display:none!important}
.pd-tag{font:600 clamp(17px,1.5vw,20px)/1.35 var(--f-display);color:var(--ink)}
.pd-desc{color:var(--mute);max-width:56ch}
.pd-key{display:grid;grid-template-columns:1fr 1fr;margin:6px 0 0;border-top:1px solid var(--grey)}
.pd-key div{padding:11px 14px 11px 0;border-bottom:1px solid var(--grey)}
.pd-key div:nth-child(even){padding-left:14px;border-left:1px solid var(--grey)}
.pd-key dt{font:500 10.5px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin-bottom:6px}
.pd-key dd{margin:0;font:600 14px/1.35 var(--f-body)}
.pd-best{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.pd-best em{font:500 10.5px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mute);font-style:normal;margin-right:4px}
.pd-best span{font:500 12.5px/1 var(--f-body);padding:7px 10px;border-radius:99px;background:rgba(35,191,37,.1);color:var(--green-ink)}
.pd-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:6px}
.pd-ctas .add.added{background:var(--ink);color:var(--white)}
.pd-small{font-size:13px;color:var(--mute)}
.pd-media{position:relative;aspect-ratio:4/3.3;border-radius:var(--r-lg);overflow:hidden;background:var(--ink)}
.pd-media.studio{background:radial-gradient(circle at 50% 44%,#fff 0,#f3f3f1 42%,#d6d6d3 100%)}
.pd-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .4s}
.pd-img.shot{object-fit:contain;padding:9% 10% 14%;mix-blend-mode:multiply}
.pd-img.on{opacity:1}
.pd-3d{position:absolute;inset:0;display:grid;place-items:center;cursor:grab}
.pd-3d canvas{position:absolute;inset:0;width:100%!important;height:100%!important}
.pd-views{position:absolute;right:14px;bottom:14px;z-index:3;display:flex;padding:3px;border-radius:99px;background:rgba(11,13,12,.72);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.pd-views button{all:unset;cursor:pointer;font:600 12.5px/1 var(--f-body);color:#cfd3d1;padding:8px 13px;border-radius:99px}
.pd-views button[aria-pressed="true"]{background:var(--white);color:var(--ink)}
.pd-views button:focus-visible{outline:2px solid var(--green);outline-offset:1px}
.ov{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(28px,5vw,72px);align-items:end}
.ov-r{display:grid;gap:14px}.ov-r p:not(.lede){color:var(--mute);max-width:60ch}
.incs{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:clamp(32px,5vh,52px)}
.inc{border:1px solid var(--grey);border-radius:var(--r-lg);padding:20px;background:var(--paper);position:relative}
.inc::before{content:"";position:absolute;left:20px;top:0;width:28px;height:3px;background:var(--green);border-radius:0 0 3px 3px}
.inc b{font:700 17px/1.2 var(--f-display)}
.inc p{font-size:14px;color:var(--mute);margin-top:8px}
.specs-t{display:grid;grid-template-columns:1fr 1fr;margin:0;background:var(--white);border:1px solid var(--grey);border-radius:var(--r-lg);overflow:hidden}
.sp{display:grid;grid-template-columns:minmax(140px,.45fr) 1fr;gap:16px;padding:16px 22px;border-bottom:1px solid var(--grey)}
.sp:nth-child(odd){border-right:1px solid var(--grey)}
.sp dt{font:500 11px/1.4 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);padding-top:2px}
.sp dd{margin:0;font:600 14.5px/1.45 var(--f-body)}
.apps{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.apps.two{grid-template-columns:1fr 1fr}
.app{border:1px solid var(--grey);border-radius:var(--r-lg);padding:22px;background:var(--paper);display:grid;gap:8px;align-content:start;transition:border-color .3s,transform .3s var(--ease),box-shadow .3s}
.app:hover{border-color:var(--ink);transform:translateY(-2px);box-shadow:0 14px 30px rgba(0,0,0,.07)}
.app-n{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green-ink)}
.app h3{font:700 18px/1.25 var(--f-display)}
.app p{font-size:14.5px;color:var(--mute)}
.faq-wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(28px,5vw,72px);align-items:start}
.faq-wrap .lede a{color:var(--green-ink)}
.rels{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.rel{display:grid;gap:6px;text-decoration:none;color:var(--ink);border:1px solid var(--grey);border-radius:var(--r-lg);padding:12px 12px 18px;background:var(--white);transition:border-color .3s,transform .3s var(--ease),box-shadow .3s}
.rel:hover{border-color:var(--ink);transform:translateY(-2px);box-shadow:0 14px 30px rgba(0,0,0,.07)}
.rel-ph{aspect-ratio:16/10;border-radius:8px;background:radial-gradient(circle at 50% 44%,#fff 0,#f3f3f1 50%,#e2e2df 100%);display:grid;place-items:center;overflow:hidden;margin-bottom:8px}
.rel-ph img{width:80%;height:80%;object-fit:contain;mix-blend-mode:multiply}
.rel small{font:500 11px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--mute);padding:0 6px}
.rel b{font:700 19px/1.2 var(--f-display);padding:0 6px}
.rel-go{font:600 13px/1 var(--f-body);color:var(--green-ink);padding:4px 6px 0}
@media (max-width:1000px){.pdh-in,.ov,.faq-wrap{grid-template-columns:1fr}.pd-media{order:-1;aspect-ratio:4/3}.incs{grid-template-columns:1fr 1fr}.apps{grid-template-columns:1fr 1fr}}
@media (max-width:720px){.specs-t{grid-template-columns:1fr}.sp:nth-child(odd){border-right:0}.rels{grid-template-columns:1fr}}
@media (max-width:560px){.incs,.apps,.apps.two{grid-template-columns:1fr}.sp{grid-template-columns:1fr;gap:6px}.pd-key{grid-template-columns:1fr}.pd-key div:nth-child(even){padding-left:0;border-left:0}}
'''

for pid in ORDER:
    page(pid)


# ---------- one page for instruments added on admin.html: instrument.html?id=... ----------
def generic():
    fname = 'instrument.html'
    incl = [('Calibrated and certified', 'Arrives calibrated, with a current calibration certificate, ready to use.'),
            ('24/7 troubleshooting', 'Reach a real person who knows the instrument, any time you need help.'),
            ('Custom calibrations', 'Calibrations developed with your reference materials and preferences.'),
            ('Training & QA/QC support', 'Guides, onboarding and multiple levels of QA/QC support.')]
    incl_html = ''.join(f'<div class="inc"><b>{esc(t)}</b><p>{d}</p></div>' for t, d in incl)
    main = f"""<section class="pdh" data-note>
  <div class="note"><b>Instrument page · added on the admin page</b>One template for every instrument added on admin.html. Request-only: no prices or cart.</div>
  <div class="wrap pdh-in" id="giIn">
    <div class="pdh-tx">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="equipment.html">Equipment rentals</a><span aria-hidden="true">/</span><span aria-current="page" id="giCrumb">Instrument</span></nav>
      <h1><small class="eyebrow" id="giEb">Equipment rentals</small> <span id="giName">Loading instrument…</span></h1>
      <div id="giTags"></div>
      <p class="pd-tag" id="giD"></p>
      <p class="pd-desc" id="giLong"></p>
      <dl class="pd-key" id="giSpecs"></dl>
      <div class="pd-best" id="giBest"></div>
      <div class="pd-ctas"><button class="btn" type="button" id="giAdd" aria-pressed="false" hidden>+ Request availability</button><a class="btn line" href="#quote">Ask a specialist</a></div>
      <p class="pd-small">Request-only rental: a specialist confirms the model, accessories and dates before anything ships.</p>
    </div>
    <div class="pd-media studio" id="giMedia"></div>
  </div>
</section>
<section class="sec pd-white" id="overview">
  <div class="wrap"><span class="eyebrow">Why rent from RohmTek</span><h2 class="h2">Field-ready, with experts behind it.</h2></div>
  <div class="wrap incs">{incl_html}</div>
</section>
<section class="sec light" id="related">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">Related instruments</span><h2 class="h2">You might also need.</h2></div><a class="txt-link" href="equipment.html">All equipment →</a></div>
    <div class="rels" id="giRel"></div>
  </div>
</section>
""" + slice_quote(fname, ['overview', 'related'])
    build(fname, 'Instrument Rental | RohmTek', 'Request this instrument from RohmTek. A specialist confirms the model, accessories and dates.', ['overview', 'related'], main, CSS, GEN_JS)
    # its content depends on ?id=, so it has no address of its own for search engines
    f = os.path.join(SITE, fname)
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'<link rel="canonical"[^>]*>\n?', '', t)
    if '<meta name="robots"' not in t:
        t = t.replace('<!--seo-->\n', '<!--seo-->\n<meta name="robots" content="noindex">\n', 1)
    open(f, 'w', encoding='utf-8').write(t)


GEN_JS = r"""
/* ---------- Instrument page for products added on admin.html ---------- */
{const id=new URLSearchParams(location.search).get('id')||'';let view='';
  const paint=()=>{const p=PRODUCTS.find(x=>x.id===id);
    if(p&&PAGES[id]){location.replace(PAGES[id]);return}
    if(!p){if(!catReady)return;$('#giName').textContent='Instrument not found';$('#giD').textContent='This instrument is not on the current rental list.';$('#giLong').textContent='Browse the equipment page, or ask a specialist about options.';$('#giAdd').hidden=true;['#giTags','#giSpecs','#giBest'].forEach(k=>$(k).innerHTML='');$('#giMedia').hidden=true;rel(null);return}
    const x=EQX[id];$('#giMedia').hidden=false;
    $('#giEb').innerHTML=[p.mfr,p.catL].filter(Boolean).join(' · ');$('#giName').innerHTML=$('#giCrumb').innerHTML=p.name;document.title=`${$('#giEb').textContent.split(' · ')[0]} ${$('#giName').textContent} Rental | RohmTek`;
    $('#giTags').innerHTML=tagsH(p).replace('class="ptags"','class="ptags flow"');$('#giD').innerHTML=p.d;$('#giLong').innerHTML=p.long||'';
    $('#giSpecs').innerHTML=x.specs.map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');$('#giSpecs').hidden=!x.specs.length;
    $('#giBest').innerHTML=x.best.length?`<em>Best for</em>${x.best.map(b=>`<span>${b}</span>`).join('')}`:'';
    const V=[['shot','Product',p.shot],['use','In use',p.img]].filter(v=>v[2]);if(!V.some(v=>v[0]===view))view=V.length?V[0][0]:'';
    const m=$('#giMedia');m.classList.toggle('studio',view!=='use');
    m.innerHTML=V.length?V.map(v=>`<img class="pd-img ${v[0]}${v[0]===view?' on':''}" src="${v[2]}" alt="${p.mfr} ${p.name}${v[0]==='use'?' in use':''}">`).join('')+(V.length>1?`<div class="pd-views" role="group" aria-label="View">${V.map(v=>`<button type="button" data-v="${v[0]}" aria-pressed="${v[0]===view}">${v[1]}</button>`).join('')}</div>`:''):'<span class="gi-none">Photo coming soon</span>';
    $$('.pd-views button',m).forEach(b=>b.addEventListener('click',()=>{view=b.dataset.v;paint();$(`[data-v="${view}"]`,m).focus()}));
    btn();$('#giAdd').hidden=false;rel(p)};
  const btn=()=>{const b=$('#giAdd'),on=quote.has(id);b.classList.toggle('added',on);b.setAttribute('aria-pressed',on);b.textContent=on?'✓ Added to quote':'+ Request availability'};
  const rel=p=>{const o=PRODUCTS.filter(x=>x.id!==id),l=p?[...o.filter(x=>x.cat===p.cat),...o.filter(x=>x.cat!==p.cat)]:o;
    $('#giRel').innerHTML=l.slice(0,3).map(x=>`<a class="rel" href="${PDP[x.id]}"><div class="rel-ph">${pimg(x)}</div><small>${x.mfr} · ${x.catL}</small><b>${x.name}</b><span class="rel-go">View instrument →</span></a>`).join('')};
  $('#giAdd').addEventListener('click',()=>{toggleQuote(id);btn();const t=document.querySelector('input[name="type"][value="rental"]');if(t&&quote.has(id)){t.checked=true;t.dispatchEvent(new Event('change',{bubbles:true}))}});
  onCatalog.push(paint);addEventListener('productsready',paint);paint()}
"""
CSS += r"""
#giAdd{background:var(--green);color:#04140a;border-color:var(--green)}#giAdd.added{background:var(--ink);color:var(--white);border-color:var(--ink)}
#giIn [hidden],#giMedia[hidden]{display:none!important}
.gi-none{position:absolute;inset:0;display:grid;place-items:center;font:500 12px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
"""
generic()
