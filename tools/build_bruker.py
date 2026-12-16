"""Build docs/bruker.html (Bruker products, RohmTek as distributor).
Distributor wording confirmed by the RohmTek team.
    python3 -I tools/build_bruker.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import build, hero, section_bar, slice_quote
from instruments_data import INSTR

F = 'bruker.html'
KEEP = ['lineup', 'explore', 'ways', 'compare', 'quote']
CLAIM = 'RohmTek is the exclusive U.S. distributor for Bruker handheld products.'  # confirmed by the RohmTek team

LINE = [  # id, maker+name, category, studio shot, PDP, measures, form factor
    ('tracer', 'Tracer 5g', 'Handheld XRF', 'img/shot-tracer.webp', 'bruker-tracer-5g.html', 'Elements, Na to U', 'Handheld or benchtop stand'),
    ('titan', 'S1 Titan', 'Handheld XRF', 'img/shot-titan.webp', 'bruker-s1-titan.html', 'Elements, Na to U', 'Handheld, 3.3 lbs'),
    ('ctx', 'CTX', 'Benchtop XRF', 'img/shot-ctx.webp', 'bruker-ctx.html', 'Elements, Na to U', 'Portable benchtop, closed beam'),
    ('alpha', 'Alpha II FT-IR', 'FT-IR', 'img/shot-alpha.webp', 'bruker-alpha-ii.html', 'Molecules and minerals', 'Compact benchtop'),
]

ARR = '<span class="arr">→</span>'
cards = ''
for i, (pid, name, cat, shot, pdp, meas, form) in enumerate(LINE):
    d = INSTR[pid]
    apps = ''.join(f'<span>{t}</span>' for t, _ in d['apps'][:3])
    specs = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in d['specs'][:2])
    cards += f'''<article class="bk rv d{i % 2}">
  <a class="bk-ph" href="{pdp}" aria-label="Bruker {name} details"><img src="{shot}" alt="Bruker {name}" loading="lazy"><span class="bk-cat">{cat}</span></a>
  <div class="bk-tx">
    <img class="bk-logo" src="img/bruker-logo.svg" alt="Bruker"><h3><a href="{pdp}">{name}</a></h3>
    <p>{d['tag']}</p>
    <dl class="bk-specs"><div><dt>Measures</dt><dd>{meas}</dd></div><div><dt>Format</dt><dd>{form}</dd></div>{specs}</dl>
    <div class="bk-apps">{apps}</div>
    <div class="bk-ctas"><button class="btn sm" type="button" data-bk="{pid}" data-type="rental">Request rental {ARR}</button><button class="btn line sm" type="button" data-bk="{pid}" data-type="purchase">Ask about buying</button><a class="bk-more" href="{pdp}">Full specs</a></div>
  </div>
</article>
'''

rows = [('Type', [l[2] for l in LINE]), ('Measures', [l[5] for l in LINE]), ('Format', [l[6] for l in LINE]),
        ('Best for', [', '.join(t for t, _ in INSTR[l[0]]['apps'][:2]) for l in LINE]),
        ('Detector', [INSTR[l[0]]['specs'][0][1] if l[0] == 'alpha' else 'Graphene window with SDD' for l in LINE])]
thead = '<tr><th scope="col"><span class="sr">Spec</span></th>' + ''.join(f'<th scope="col"><a href="{l[4]}">{l[1]}</a></th>' for l in LINE) + '</tr>'
tbody = ''.join('<tr><th scope="row">' + k + '</th>' + ''.join(f'<td>{v}</td>' for v in vals) + '</tr>' for k, vals in rows)

MAIN = (hero('Bruker', 'Exclusive U.S. distributor',
             'Bruker instruments, <span>through RohmTek.</span>',
             CLAIM + ' Rent, buy or get support for Bruker XRF and FT-IR analyzers from one team in Houston, backed by specialists with hands-on experience.',
             f'<a class="btn" href="#lineup">See the Bruker lineup {ARR}</a><a class="btn ghost" href="#quote" data-qtype="purchase">Ask about buying</a>',
             'img/titan-demo-5.jpg',
             stats=[('04', 'Bruker instruments in our rental fleet'), ('Na–U', 'XRF element range, sodium to uranium'),
                    ('XRF + FT-IR', 'Elemental and molecular analysis'), ('HOU', 'Specialist support from Houston')], pos='60% 45%')
        + section_bar([('lineup', 'Bruker lineup'), ('explore', 'Explore in 3D'), ('ways', 'Rent, buy, support'), ('compare', 'Compare')], ('quote', 'Talk to a Bruker specialist'))
        + f'''<section class="sec ab-white" id="lineup" data-note>
  <div class="note"><b>Bruker · distributor page</b>The distributor line (“{CLAIM}”) is confirmed by the RohmTek team. Bruker logo supplied by RohmTek (color on light backgrounds, white reverse on dark). Product copy and specs come from the rohmtek.com instrument pages.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">The Bruker lineup</span><h2 class="h2 rv d1">Four Bruker analyzers, ready to work.</h2></div><p class="lede rv d2">Handheld and benchtop XRF for elemental analysis, and a compact FT-IR for molecular and mineral ID.</p></div>
    <div class="bks">{cards}</div>
  </div>
</section>
<section class="sec dark" id="explore" data-note>
  <div class="note"><b>Explore in 3D</b>The standalone Tracer 5g viewer (tracer-viewer.html) embedded in embed mode: drag to rotate, + and − to zoom (scroll-to-zoom is off so the page keeps scrolling), auto-rotate, reset, and a full-screen link to the complete viewer. Loads when scrolled near.</div>
  <div class="wrap b3">
    <div class="b3-tx">
      <span class="eyebrow rv">Explore in 3D</span>
      <h2 class="h2 rv d1">Take the Tracer 5g <span class="hl-g">for a spin.</span></h2>
      <p class="lede rv d2">Turn it, zoom in and look at it from every side. The Tracer 5g is built for research-grade XRF, with a choice of air or helium beam paths for the light elements.</p>
      <dl class="b3-specs rv d2"><div><dt>Detection</dt><dd>Graphene window with SDD</dd></div><div><dt>Excitation</dt><dd>Rhodium (Rh), 6–50 kV / 4 W</dd></div><div><dt>Spot size</dt><dd>3 mm or 8 mm collimator</dd></div><div><dt>Measures</dt><dd>Elements, Na to U</dd></div></dl>
      <div class="b3-ctas rv d3"><button class="btn" type="button" data-bk="tracer" data-type="rental">Request rental <span class="arr">→</span></button><a class="btn ghost" href="tracer-viewer.html" target="_blank" rel="noopener">Open full screen ↗</a><a class="b3-more" href="bruker-tracer-5g.html">Full specs</a></div>
    </div>
    <div class="b3-stage rv d1"><iframe data-src="tracer-viewer.html?embed" title="Interactive 3D model of the Bruker Tracer 5g" loading="lazy" allow="fullscreen"></iframe><span class="b3-tag">Interactive 3D</span></div>
  </div>
</section>
<section class="sec dark gridded" id="ways" data-note>
  <div class="note"><b>Rent, buy, support</b>Purchase routes to the request form with “Purchase” selected. Confirm what purchase support RohmTek offers (setup, training, warranty service).</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">One partner for Bruker</span><h2 class="h2 rv d1">Rent it, buy it, or get help with it.</h2></div></div>
    <div class="bw">
      <div class="bw-c rv"><b>01</b><h3>Rent</h3><p>Request any Bruker instrument from our fleet. A specialist confirms the setup and calibration before it ships.</p><a class="bw-go" href="#quote" data-qtype="rental">Request a rental →</a></div>
      <div class="bw-c rv d1"><b>02</b><h3>Buy</h3><p>Buying a new Bruker handheld? Buy it through the exclusive U.S. distributor, with a specialist to help you choose the right setup.</p><a class="bw-go" href="#quote" data-qtype="purchase">Ask about buying →</a></div>
      <div class="bw-c rv d2"><b>03</b><h3>Support</h3><p>Custom calibrations built from your reference materials, method help, and 24/7 troubleshooting for rental equipment.</p><a class="bw-go" href="#quote" data-qtype="support">Get support →</a></div>
    </div>
  </div>
</section>
<section class="sec ab-white" id="compare" data-note>
  <div class="note"><b>Compare</b>Element range from RohmTek’s spec sheets (sodium to uranium for the XRF analyzers). The table scrolls sideways on phones.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Compare</span><h2 class="h2 rv d1">Which Bruker fits your work?</h2></div><p class="lede rv d2">Not sure? <a class="bk-link" href="equipment.html#finder">Try the instrument finder</a> or ask a specialist.</p></div>
    <div class="bc-wrap rv"><table class="bc"><thead>{thead}</thead><tbody>{tbody}</tbody></table></div>
  </div>
</section>
''' + slice_quote(F, KEEP))

assert MAIN.count('<h1><small class="eyebrow">Exclusive U.S. distributor</small>') == 1
MAIN = MAIN.replace('<h1><small class="eyebrow">Exclusive U.S. distributor</small>',
    '<div class="bk-lock"><img src="img/bruker-logo-white.svg" alt="Bruker"><span>Exclusive U.S. distributor<br>Bruker handhelds</span></div>\n    <h1>', 1)

CSS = r'''
/* ================= Bruker page ================= */
.ab-white{background:var(--white)}
.bk-lock{display:flex;align-items:center;gap:18px;margin-bottom:4px}
.bk-lock img{height:clamp(64px,7vw,92px);width:auto;display:block}
.bk-lock span{font:500 11px/1.5 var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--green);border-left:1px solid rgba(255,255,255,.25);padding-left:18px}
.bk-tx{position:relative}
.bk-logo{position:absolute;top:16px;right:16px;height:31px;width:auto;display:block;pointer-events:none}
.bk-tx h3{padding-right:72px}
.bks{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.bk{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);border:1px solid var(--grey);border-radius:var(--r-lg);overflow:hidden;background:var(--paper);transition:border-color .3s,box-shadow .3s,transform .3s var(--ease)}
.bk:hover{border-color:var(--ink);box-shadow:0 18px 40px rgba(0,0,0,.08);transform:translateY(-2px)}
.bk-ph{position:relative;background:#fff;display:grid;place-items:center;padding:24px;min-height:300px;border-right:1px solid var(--grey)}
.bk-ph img{width:100%;height:100%;max-height:280px;object-fit:contain;transition:transform .5s var(--ease)}
.bk:hover .bk-ph img{transform:scale(1.04)}
.bk-cat{position:absolute;left:12px;top:12px;font:500 10.5px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;background:var(--ink);color:var(--white);padding:6px 8px;border-radius:3px}
.bk-tx{padding:22px;display:flex;flex-direction:column;gap:10px;min-width:0}
.bk-tx small{font:500 11px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--green-ink)}
.bk-tx h3{font:700 24px/1.1 var(--f-display);letter-spacing:-.01em}
.bk-tx h3 a{color:inherit;text-decoration:none}
.bk-tx h3 a:hover{text-decoration:underline;text-decoration-color:var(--green);text-underline-offset:4px}
.bk-tx p{font-size:14px;color:var(--mute)}
.bk-specs{margin:0;display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;border-top:1px solid var(--grey);padding-top:10px}
.bk-specs dt{font:500 10px/1.2 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.bk-specs dd{margin:3px 0 0;font-size:13px;line-height:1.35}
.bk-apps{display:flex;flex-wrap:wrap;gap:5px}
.bk-apps span{font-size:11.5px;border:1px solid var(--grey-2);border-radius:99px;padding:5px 9px;color:var(--ink)}
.bk-ctas{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:auto;padding-top:6px}
.bk-more{font:600 13px/1 var(--f-body);color:var(--ink);border-bottom:1px solid var(--grey-2);padding-bottom:2px;text-decoration:none;margin-left:4px}
.bk-more:hover{border-color:var(--green)}
.bk-link{color:inherit;text-decoration:underline;text-decoration-color:var(--green);text-underline-offset:3px}
.bw{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.bw-c{border:1px solid var(--line-d);border-radius:var(--r-lg);padding:26px;display:flex;flex-direction:column;gap:10px;background:rgba(255,255,255,.03);transition:border-color .3s,background .3s}
.bw-c:hover{border-color:var(--green);background:rgba(35,191,37,.06)}
.bw-c b{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green)}
.bw-c h3{font:700 26px/1.1 var(--f-display)}
.bw-c p{color:var(--mute-d);font-size:14.5px}
.bw-go{margin-top:auto;padding-top:8px;color:var(--white);font:600 14px/1 var(--f-body);text-decoration:none}
.bw-go:hover{color:var(--green)}
.bc-wrap{overflow-x:auto;border:1px solid var(--grey);border-radius:var(--r-lg)}
.bc{width:100%;min-width:760px;border-collapse:collapse;font-size:14px}
.bc th,.bc td{padding:14px 16px;text-align:left;vertical-align:top;border-bottom:1px solid var(--grey)}
.bc tbody tr:last-child th,.bc tbody tr:last-child td{border-bottom:0}
.bc thead th{font:700 16px/1.2 var(--f-display);background:var(--paper)}
.bc thead th a{color:inherit;text-decoration:none}
.bc thead th a:hover{color:var(--green-ink)}
.bc tbody th{font:500 11px/1.4 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);width:130px}
.bc .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.b3{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(28px,4vw,64px);align-items:center}
.b3-tx{display:grid;gap:16px;align-content:center}
.b3-specs{margin:6px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:12px 20px;border-top:1px solid var(--line-d);padding-top:16px}
.b3-specs dt{font:500 10.5px/1.2 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute-d)}
.b3-specs dd{margin:4px 0 0;font-size:14px;color:var(--white)}
.b3-ctas{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:6px}
.b3-more{color:var(--white);font:600 14px/1 var(--f-body);border-bottom:1px solid rgba(255,255,255,.35);padding-bottom:3px;text-decoration:none;margin-left:6px}
.b3-more:hover{border-color:var(--green)}
.b3-stage{position:relative;aspect-ratio:4/3;border-radius:var(--r-lg);overflow:hidden;border:1px solid var(--line-d);background:radial-gradient(ellipse at 50% 46%,#262a28 0,#141716 50%,#0b0d0c 100%);box-shadow:0 30px 80px rgba(0,0,0,.45)}
.b3-stage iframe{position:absolute;inset:0;width:100%;height:100%;border:0;display:block}
.b3-tag{position:absolute;left:14px;top:14px;font:500 10.5px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;background:var(--green);color:#04140a;padding:7px 9px;border-radius:3px;pointer-events:none}
@media (max-width:1000px){.b3{grid-template-columns:1fr}.b3-stage{aspect-ratio:1/1;max-height:70svh;width:100%}}
@media (max-width:1100px){.bks{grid-template-columns:1fr}}
@media (max-width:860px){.bw{grid-template-columns:1fr}}
@media (max-width:620px){.bk{grid-template-columns:1fr}.bk-ph{border-right:0;border-bottom:1px solid var(--grey);min-height:220px}.bk-ph img{max-height:200px}}
'''

JS = r'''
/* ---------- Bruker page: rental / purchase buttons fill the request form ---------- */
(()=>{
  const setType=v=>{const t=document.querySelector(`input[name="type"][value="${v}"]`);if(t){t.checked=true;t.dispatchEvent(new Event('change',{bubbles:true}))}};
  document.querySelectorAll('[data-bk]').forEach(b=>b.addEventListener('click',()=>{
    if(!quote.has(b.dataset.bk))toggleQuote(b.dataset.bk);setType(b.dataset.type);
    document.getElementById('quote').scrollIntoView({behavior:reduce?'auto':'smooth'})}));
  document.querySelectorAll('[data-qtype]').forEach(a=>a.addEventListener('click',()=>setType(a.dataset.qtype)));
  /* load the 3D viewer only when its section is near the screen */
  const fr=document.querySelector('.b3-stage iframe');
  if(fr){const go=()=>{if(!fr.src)fr.src=fr.dataset.src};
    if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){go();io.disconnect()}},{rootMargin:'400px 0px'});io.observe(fr)}else go()}
})();
'''

build(F, 'Bruker Instruments | RohmTek', 'Bruker handheld XRF, benchtop XRF and FT-IR analyzers from RohmTek: rent, buy or get support from one team in Houston.',
      KEEP, MAIN, CSS, JS)
