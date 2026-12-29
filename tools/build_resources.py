"""Build docs/resources.html: a filterable library of guides, explainers, tools, spec sheets,
case studies and videos. Items point at real content already on the site; the three long-form guides are
drafts and show "Coming soon".
    python3 -I tools/build_resources.py
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import build, hero, slice_quote
from instruments_data import INSTR

TYPES = [('guide', 'Guides'), ('explainer', 'Explainers'), ('tool', 'Tools'), ('spec', 'Spec sheets'), ('case', 'Case studies'), ('video', 'Videos')]
TOPICS = [('xrf', 'XRF'), ('ftir', 'FT-IR'), ('physical', 'Permeability & hardness'), ('lab', 'Lab services'), ('pulse', 'Pulse & data'), ('rental', 'Renting equipment')]

R = [
    dict(t='guide', title='How to choose the right XRF analyzer for your application', d='What to weigh before you rent or buy: the elements you care about, your sample types, detection needs and how the data will be used.', img='img/xrf-tracer-3.jpg', topics=['xrf', 'rental'], meta='Guide', href='guide-choosing-xrf-analyzer.html'),
    dict(t='guide', title='Renting versus purchasing analytical equipment', d='When renting makes sense, when buying does, and what to ask either way.', img='img/xrf-titan-kit-3.jpg', topics=['rental'], meta='Guide', href='guide-rent-vs-buy-analytical-equipment.html'),
    dict(t='guide', title='Why sample preparation decides the quality of your data', d='Clean, consistent starting conditions are where defensible results begin.', img='img/sieve-and-split-2.jpg', topics=['lab'], meta='Guide', href='guide-sample-preparation.html'),
    dict(t='explainer', title='FT-IR vs XRF: what’s the difference?', d='FT-IR reads molecular structure from how bonds absorb infrared light; XRF identifies elemental composition from the X-rays a material emits.', img='img/ftir-demo-13.jpg', topics=['ftir', 'xrf'], meta='Quick answer', href='bruker-alpha-ii.html#ifaq', feat2=True),
    dict(t='explainer', title='Does my state require radiation compliance for XRF?', d='Most places in the US and Canada regulate X-ray tools. RohmTek helps you through reciprocity or filing, and provides radiation safety training.', img='img/xrf-demo.jpg', topics=['xrf', 'rental'], meta='Quick answer', href='equipment.html#faq'),
    dict(t='explainer', title='Do rentals come calibrated?', d='Every rental arrives calibrated and certified, and we can build custom calibrations on rental instruments using your reference materials.', img='img/titan-demo-5.jpg', topics=['rental', 'xrf'], meta='Quick answer', href='about.html#faq'),
    dict(t='explainer', title='How long does lab interpretation take?', d='It depends on the project, but most interpretation work is completed within 3 to 10 business days.', img='img/toc-demo.jpg', topics=['lab'], meta='Quick answer', href='lab.html#lab-faq'),
    dict(t='tool', title='Instrument finder', d='Answer three questions about your material, goal and setting to get an instrument or lab recommendation.', img='img/kit-4.jpg', topics=['rental', 'xrf', 'ftir', 'physical'], meta='Interactive', href='equipment.html#finder', feat=True),
    dict(t='tool', title='Compare instruments side by side', d='Pick up to three rental instruments and compare their specs in one table.', img='img/xrf-vanta-demo-04.jpg', topics=['rental'], meta='Interactive', href='equipment.html#equipment'),
    dict(t='tool', title='XRF element coverage', d='See which elements each XRF analyzer covers on an interactive periodic table.', img='img/xrf-pressed-pellet-01.jpg', topics=['xrf'], meta='Interactive', href='equipment.html#finder'),
    dict(t='video', title='Inside the XRD lab', d='A Bruker D8 sample changer at work in our Houston lab.', img='img/xrd-d8-loaded-sample-01.jpg', topics=['lab'], meta='Short clip', href='lab.html#xrd'),
    dict(t='video', title='Pulse in action', d='Well log data reviewed on screen in the Pulse portal.', img='img/starsteer.jpg', topics=['pulse'], meta='Short clip', href='pulse.html'),
    dict(t='case', title='Black mass recycling QA/QC', d='Verifying purity and checking for contaminants so recycled material meets strict battery specs.', img='img/ind-battery-web.jpg', topics=['xrf', 'ftir'], meta='Battery', href='about.html#cases'),
    dict(t='case', title='Incoming materials validation', d='Non-destructive, trace-element checks on incoming materials for semiconductor manufacturing.', img='img/ind-semiconductor-web.jpg', topics=['xrf'], meta='Semiconductor', href='about.html#cases'),
    dict(t='case', title='Provenance and geographic lineage', d='Non-destructive elemental analysis that helps museums and researchers verify authenticity and origin.', img='img/ind-art-web.jpg', topics=['xrf'], meta='Art & archaeology', href='about.html#cases'),
    dict(t='case', title='Cuttings and core, from job site to lab', d='Elemental and mineralogical data to support geosteering, formation evaluation and completions.', img='img/ind-oil-gas-web.jpg', topics=['xrf', 'lab', 'physical'], meta='Oil & gas', href='about.html#cases'),
]
SHOT = {'tracer': 'shot-tracer', 'titan': 'shot-titan', 'ctx': 'shot-ctx', 'alpha': 'shot-alpha', 'vanta': 'shot-vanta', 'tinyperm': 'shot-tinyperm', 'niton': 'shot-niton', 'equotip': 'shot-equotip', 'mm400': 'shot-mm400'}
NAMES = {'tracer': 'Bruker Tracer 5g', 'titan': 'Bruker S1 Titan', 'ctx': 'Bruker CTX', 'alpha': 'Bruker Alpha II FT-IR', 'vanta': 'Olympus Vanta M', 'tinyperm': 'NER TinyPerm3', 'niton': 'Thermo Niton XL3t GOLDD+', 'equotip': 'Equotip Piccolo 2', 'mm400': 'Retsch MM 400 Mixer Mill'}
TOP = {'tracer': ['xrf'], 'titan': ['xrf'], 'ctx': ['xrf'], 'vanta': ['xrf'], 'niton': ['xrf'], 'alpha': ['ftir'], 'tinyperm': ['physical'], 'equotip': ['physical'], 'mm400': ['lab']}
for k, c in INSTR.items():
    R.append(dict(t='spec', title=f'{NAMES[k]} specifications', d=c['tag'][0].upper() + c['tag'][1:], img=f'img/{SHOT[k]}.webp', topics=TOP[k] + ['rental'], meta=f'{len(c["specs"])} specs', href=f'{c["slug"]}.html#specs', shot=True))
for i, r in enumerate(R):
    r['i'] = i
data = json.dumps(R, ensure_ascii=False)
counts = {t: sum(1 for r in R if r['t'] == t) for t, _ in TYPES}
chips = '<button class="chip on" type="button" data-t="all">All <span class="ct">' + str(len(R)) + '</span></button>' + ''.join(
    f'<button class="chip" type="button" data-t="{t}">{l} <span class="ct">{counts[t]}</span></button>' for t, l in TYPES)
topic_opts = '<option value="all">All topics</option>' + ''.join(f'<option value="{k}">{l}</option>' for k, l in TOPICS)

MAIN = (hero('Resources', 'Resources',
             'Guides from people who <span>run the instruments.</span>',
             'Explainers, tools, spec sheets, case studies and videos from RohmTek’s scientists and field team. Filter by type or topic, or search for what you need.',
             '<a class="btn" href="#library">Browse the library <span class="arr">→</span></a><a class="btn ghost" href="#quote">Ask a specialist</a>',
             'img/xrf-tracer-3.jpg',
             stats=[(str(len(R)), 'Resources in the library'), (str(counts['spec']), 'Instrument spec sheets'), (str(counts['tool']), 'Interactive tools'), (str(counts['case']), 'Case studies')], pos='65% 45%')
        + f'''<section class="rs-bar" id="library" aria-label="Filter resources" data-note>
  <div class="note"><b>Resource library</b>Items link to real content already on the site (instrument specs, tools, FAQs, videos, case-study project types). The three long-form guides are full articles with cited references. Type, topic, sort and search combine; the URL keeps the type so links can point at, say, #library?type=video.</div>
  <div class="wrap rs-bar-in">
    <div class="rs-ctl">
      <label class="search rs-q"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><input id="rsQ" type="search" placeholder="Search guides, specs, videos…" aria-label="Search resources"></label>
      <label class="rs-sel"><span>Topic</span><select id="rsTopic" aria-label="Filter by topic">{topic_opts}</select><svg class="rs-chev" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1 3l4 4 4-4"/></svg></label>
      <label class="rs-sel"><span>Sort</span><select id="rsSort" aria-label="Sort resources"><option value="rec">Recommended</option><option value="az">A–Z</option><option value="type">By type</option></select><svg class="rs-chev" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1 3l4 4 4-4"/></svg></label>
      <div class="rs-meta"><span id="rsCount" aria-live="polite"></span><button class="rs-clear" id="rsClear" type="button" hidden>Clear filters</button></div>
    </div>
    <div class="filters" role="group" aria-label="Filter by type" id="rsTypes">{chips}</div>
  </div>
</section>
<section class="sec rs-sec">
  <div class="wrap">
    <div class="rs-feat" id="rsFeat"></div>
    <div class="rs-grid" id="rsGrid"></div>
    <div class="rs-empty" id="rsEmpty" hidden><b>No resources match.</b><p>Try another type or topic, or <a href="#quote">ask a specialist</a>.</p></div>
  </div>
</section>
<section class="sec rs-sec">
  <div class="wrap"><div class="band rv"><div><h2>Can’t find what you need?</h2><p>Our scientists answer the phone. Tell us about your project and we’ll point you to the right instrument, method or answer.</p></div>
    <div class="acts"><a class="btn" href="#quote">Ask a specialist <span class="arr">→</span></a><a class="btn ghost" href="tel:+17134856939">Call 713-485-6939</a></div></div></div>
</section>
''' + slice_quote('resources.html', ['library']))

ICONS = {'guide': '<path d="M4 5a2 2 0 012-2h12v16H6a2 2 0 00-2 2z"/><path d="M4 19V5M8 7h6"/>',
         'explainer': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 015 .5c0 1.5-2.5 2-2.5 3.5M12 17h.01"/>',
         'tool': '<path d="M14 6l4 4-9 9H5v-4z"/><path d="M12 8l4 4"/>',
         'spec': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
         'case': '<path d="M4 8h16v11H4z"/><path d="M9 8V5h6v3"/>',
         'video': '<circle cx="12" cy="12" r="9"/><path d="M10 8.5l5 3.5-5 3.5z"/>'}

JS = r'''
/* ---------- Resources library ---------- */
{const R=''' + data + r''',TL={guide:'Guide',explainer:'Explainer',tool:'Tool',spec:'Spec sheet',case:'Case study',video:'Video'},PL={''' + ','.join(f"{t}:'{l}'" for t, l in TYPES) + r'''},
  IC={''' + ','.join(f"{t}:'{v}'" for t, v in ICONS.items()) + r'''};
  const grid=$('#rsGrid'),feat=$('#rsFeat');if(grid){
  let type='all',topic='all',sort='rec',q='';
  const ORD=['guide','explainer','tool','spec','case','video'];
  const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
  const icon=t=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[t]}</svg>`;
  const card=(r,big)=>{const tag=r.soon?'div':'a',href=r.soon?'':` href="${r.href}"`;
    return `<${tag} class="rc rc-${r.t}${big?' big':''}${r.soon?' soon':''}"${href} data-i="${r.i}">
      <div class="rc-ph${r.shot?' shot':''}"><img src="${r.img}" alt="" loading="lazy">${r.t==='video'?'<span class="rc-play" aria-hidden="true"></span>':''}<span class="rc-type">${icon(r.t)}${TL[r.t]}</span>${r.soon?'<span class="rc-soon">Coming soon</span>':''}</div>
      <div class="rc-tx"><small>${esc(r.meta)}</small><h3>${esc(r.title)}</h3><p>${esc(r.d)}</p>
      <span class="rc-go">${r.soon?'In progress':r.t==='video'?'Watch':r.t==='tool'?'Open tool':r.t==='spec'?'View specs':'Read'} <span aria-hidden="true">→</span></span></div></${tag}>`};
  function apply(){
    let L=R.filter(r=>(type==='all'||r.t===type)&&(topic==='all'||r.topics.includes(topic))&&(!q||(r.title+' '+r.d+' '+r.meta).toLowerCase().includes(q)));
    if(sort==='az')L=[...L].sort((a,b)=>a.title.localeCompare(b.title));
    else if(sort==='type')L=[...L].sort((a,b)=>ORD.indexOf(a.t)-ORD.indexOf(b.t)||a.i-b.i);
    const plain=type==='all'&&topic==='all'&&!q&&sort==='rec';
    const F=plain?[...R.filter(r=>r.feat),...R.filter(r=>r.feat2)]:[];
    feat.innerHTML=F.map((r,i)=>card(r,i===0)).join('');feat.hidden=!F.length;
    const rest=L.filter(r=>!F.includes(r));
    grid.innerHTML=rest.map(r=>card(r,false)).join('');
    $('#rsEmpty').hidden=L.length>0;
    $('#rsCount').textContent=`${L.length} resource${L.length===1?'':'s'}${type!=='all'?' · '+PL[type]:''}${topic!=='all'?' · '+$('#rsTopic').selectedOptions[0].text:''}${q?` · “${q}”`:''}`;
    $('#rsClear').hidden=plain;
    $$('#rsTypes .chip').forEach(c=>c.classList.toggle('on',c.dataset.t===type));
    $$('.rc',document).forEach((c,i)=>{c.style.setProperty('--d',Math.min(i,12)*35+'ms')});
    try{const u=new URL(location.href);type==='all'?u.searchParams.delete('type'):u.searchParams.set('type',type);history.replaceState(null,'',u.pathname+u.search+u.hash)}catch(e){}
  }
  $$('#rsTypes .chip').forEach(c=>c.addEventListener('click',()=>{type=c.dataset.t;apply()}));
  $('#rsTopic').addEventListener('change',e=>{topic=e.target.value;apply()});
  $('#rsSort').addEventListener('change',e=>{sort=e.target.value;apply()});
  let tq;$('#rsQ').addEventListener('input',e=>{clearTimeout(tq);tq=setTimeout(()=>{q=e.target.value.trim().toLowerCase();apply()},120)});
  $('#rsClear').addEventListener('click',()=>{type='all';topic='all';sort='rec';q='';$('#rsQ').value='';$('#rsTopic').value='all';$('#rsSort').value='rec';apply()});
  try{const t=new URLSearchParams(location.search).get('type');if(t&&TL[t])type=t}catch(e){}
  apply();
}}
'''

CSS = r'''

/* ================= Resources page ================= */
.rs-bar{position:sticky;top:64px;z-index:35;background:rgba(246,246,245,.95);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid var(--grey)}
.rs-bar-in{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;padding-block:12px}
.rs-bar .filters{gap:6px}
.rs-bar .chip{padding:9px 13px}
.rs-ctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.rs-ctl .search input{width:160px}
.rs-sel{display:flex;align-items:center;gap:8px;font:600 13px/1 var(--f-body);color:var(--mute)}
.rs-sel select{font:500 14px/1 var(--f-body);padding:10px 12px;border:1px solid var(--grey-2);border-radius:var(--r);background:var(--white);color:var(--ink)}
.rs-sec{background:var(--paper)}
.rs-sec+.rs-sec{padding-top:0}
.rs-meta{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px;font:500 13px/1 var(--f-mono);letter-spacing:.04em;color:var(--mute)}
.rs-clear[hidden]{display:none!important}
.rs-clear{all:unset;cursor:pointer;font:600 13px/1 var(--f-body);color:var(--green-ink);border-bottom:1px solid currentColor;padding-bottom:2px}
.rs-feat{display:grid;grid-template-columns:1.6fr 1fr;gap:16px;margin-bottom:16px}
.rs-feat[hidden]{display:none}
.rs-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.rc{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);background:var(--white);border:1px solid var(--grey);border-radius:var(--r-lg);overflow:hidden;transition:transform .35s var(--ease),box-shadow .35s,border-color .3s;animation:rcIn .5s var(--ease) both;animation-delay:var(--d,0ms)}
@keyframes rcIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
a.rc:hover{transform:translateY(-4px);box-shadow:0 22px 44px rgba(0,0,0,.09);border-color:var(--grey-2)}
a.rc:focus-visible{outline:2px solid var(--green);outline-offset:3px}
.rc-ph{position:relative;aspect-ratio:16/10;overflow:hidden;background:var(--ink)}
.rc-ph img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease)}
a.rc:hover .rc-ph img{transform:scale(1.05)}
.rc-ph.shot{background:radial-gradient(circle at 50% 44%,#fff 0,#f3f3f1 50%,#e2e2df 100%)}
.rc-ph.shot img{object-fit:contain;padding:10% 14%;mix-blend-mode:multiply}
.rc-type{position:absolute;left:12px;top:12px;display:inline-flex;align-items:center;gap:6px;font:600 12px/1 var(--f-body);background:rgba(11,13,12,.82);color:var(--white);padding:7px 10px 7px 8px;border-radius:99px;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.rc-type svg{width:15px;height:15px;color:var(--green)}
.rc-soon{position:absolute;right:12px;top:12px;font:500 11px/1 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;background:var(--white);color:var(--ink);padding:7px 9px;border-radius:99px}
.rc-play{position:absolute;left:50%;top:50%;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(35,191,37,.92);box-shadow:0 10px 30px rgba(0,0,0,.35);transition:transform .3s var(--ease)}
.rc-play::after{content:"";position:absolute;left:23px;top:18px;border-left:16px solid #04140a;border-top:11px solid transparent;border-bottom:11px solid transparent}
a.rc:hover .rc-play{transform:scale(1.08)}
.rc-tx{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.rc-tx small{font:500 11px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--green-ink)}
.rc-tx h3{font:700 19px/1.25 var(--f-display);letter-spacing:-.01em}
.rc-tx p{font-size:14.5px;color:var(--mute);line-height:1.55}
.rc-go{margin-top:auto;padding-top:8px;font:600 13.5px/1 var(--f-body);color:var(--green-ink)}
.rc.soon .rc-go{color:var(--mute)}
.rc.soon .rc-ph img{filter:grayscale(.6)}
.rc.big{flex-direction:row}
.rc.big .rc-ph{aspect-ratio:auto;flex:1.15;min-height:340px}
.rc.big .rc-tx{flex:1;padding:28px;justify-content:center}
.rc.big .rc-tx h3{font-size:clamp(24px,2.3vw,32px)}
.rc.big .rc-tx p{font-size:16px}
.rs-feat .rc:not(.big) .rc-ph{aspect-ratio:16/9}
.rs-empty{text-align:center;padding:60px 20px;border:1px dashed var(--grey-2);border-radius:var(--r-lg);background:var(--white)}
.rs-empty b{font:700 20px/1.2 var(--f-display)}
.rs-empty p{color:var(--mute);margin-top:8px}
.rs-empty a{color:var(--green-ink)}
@media (max-width:1100px){.rs-grid{grid-template-columns:1fr 1fr}.rs-feat{grid-template-columns:1fr}.rc.big{flex-direction:column}.rc.big .rc-ph{min-height:0;aspect-ratio:16/9;flex:none}}
@media (max-width:760px){.rs-bar-in{flex-direction:column;align-items:stretch}.rs-bar .filters{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-inline:-16px;padding-inline:16px}.rs-bar .filters::-webkit-scrollbar{display:none}.rs-bar .chip{flex:none}.rs-ctl{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;width:100%}.rs-ctl .search{grid-column:1/-1;width:100%;min-width:0}.rs-sel{min-width:0}.rs-sel select{min-width:0}.rs-ctl .search input{width:100%}.rs-sel span{display:none}.rs-sel select{width:100%}.rs-bar{position:static}}
@media (max-width:620px){.rs-grid{grid-template-columns:1fr}.rs-bar{top:56px}}

/* Resources toolbar v2: search-first row, chips below, count inline */
.rs-bar .rs-bar-in{display:grid;grid-template-columns:1fr;gap:12px;padding-block:14px 12px;flex-direction:initial;align-items:initial}
.rs-bar .rs-ctl{display:flex;flex-wrap:nowrap;gap:10px;align-items:center;width:100%}
.rs-bar .rs-q{flex:1 1 auto;max-width:520px;height:44px}
.rs-bar .rs-q input{width:100%;font-size:15px}
.rs-bar .rs-sel{position:relative;display:block;flex:none}
.rs-bar .rs-sel span{position:absolute;left:16px;top:50%;transform:translateY(-50%);font:500 11px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--mute);pointer-events:none;display:block}
.rs-bar .rs-sel select{appearance:none;-webkit-appearance:none;height:44px;border-radius:99px;border:1px solid var(--grey-2);background:var(--white);padding:0 38px 0 70px;font:500 14px/1 var(--f-body);color:var(--ink);cursor:pointer;max-width:260px;width:auto}
.rs-bar .rs-sel select:hover{border-color:var(--ink)}
.rs-bar .rs-sel select:focus-visible{outline:2px solid var(--green);outline-offset:2px}
.rs-bar .rs-chev{position:absolute;right:16px;top:50%;width:10px;height:10px;transform:translateY(-50%);pointer-events:none;color:var(--ink)}
.rs-bar .rs-meta{margin:0 0 0 auto;display:flex;gap:12px;align-items:center;white-space:nowrap;font:500 12.5px/1 var(--f-mono);letter-spacing:.04em;color:var(--mute)}
.rs-bar .rs-clear{all:unset;cursor:pointer;color:var(--green-ink);font:600 13px/1 var(--f-body);text-decoration:underline;text-underline-offset:3px}
.rs-bar .filters{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;overflow:visible}
.rs-bar + .rs-sec{padding-top:clamp(24px,3vw,36px)}
@media (max-width:900px){
  .rs-bar .rs-ctl{flex-wrap:wrap}
  .rs-bar .rs-q{flex:1 1 100%;max-width:none}
  .rs-bar .rs-sel{flex:1 1 0;min-width:0}
  .rs-bar .rs-sel select{width:100%;max-width:none}
  .rs-bar .rs-meta{flex:1 1 100%;margin:0;justify-content:space-between}
  .rs-bar .filters{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-inline:-16px;padding-inline:16px}
  .rs-bar .filters::-webkit-scrollbar{display:none}
  .rs-bar .chip{flex:none;white-space:nowrap}
  .rs-bar .rs-sel span{display:none}
  .rs-bar .rs-sel select{padding-left:16px}
}
.rs-bar .chip{white-space:nowrap}
'''

build('resources.html', 'XRF, XRD & Lab Guides, Spec Sheets & Tools | RohmTek', 'Guides, explainers, tools, instrument spec sheets, case studies and videos from RohmTek’s scientists and field team.',
      ['library'], MAIN, CSS, JS)
