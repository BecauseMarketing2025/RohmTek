"""Build docs/equipment.html from the homepage's shared parts.

Re-run after changing index.html so both pages stay in sync:
    python3 -I tools/build_equipment.py
"""
import os, re
import sys as _sys; _sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__))); import seo
MAIN_FOR_CRUMBS = '<nav class="crumbs"><a href="index.html">Home</a><span aria-current="page">Equipment rentals</span></nav>'

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'docs')
src = seo.home_source(SITE)


def cut(a, b, s=src):
    i = s.index(a)
    j = s.index(b, i)
    return s[i:j]


# ids that exist on the equipment page; every other "#id" link points back to the homepage
KEEP = {'equipment', 'finder', 'quote', 'faq', 'top'}


def relink(html):
    html = re.sub(r'href="#([\w-]+)"', lambda m: m.group(0) if m.group(1) in KEEP else f'href="index.html#{m.group(1)}"', html)
    return html.replace('href="equipment.html"', 'href="#equipment"').replace('href=\\"equipment.html\\"', 'href=\\"#equipment\\"')


head = src[:src.index('</style>')]
head = re.sub(r'<!--seo-->.*?<!--/seo-->', lambda _m: seo.head_tags('/equipment.html', 'Analytical Instrument Rentals: XRF, FT-IR & More | RohmTek', 'Request analytical instrument rentals from RohmTek: handheld XRF, FT-IR, permeability, hardness and sample prep, confirmed by a specialist.', [seo.crumbs_ld(MAIN_FOR_CRUMBS, seo.url('/equipment.html'))]), head, count=1, flags=re.S)

chrome_top = relink(cut('<!-- ============ UTILITY BAR ============ -->', '<main id="top">'))
chrome_top = re.sub(r'(<a class="logo"[^>]*href=")[^"]*(")', r'\1index.html\2', chrome_top)
finder = relink(cut('<!-- ============ INSTRUMENT FINDER ============ -->', '<!-- ============ WHY ============ -->'))
faq = relink(cut('<section class="sec" id="faq" data-note>', '<!-- ============ QUOTE ============ -->'))
quote = relink(cut('<!-- ============ QUOTE ============ -->', '<!-- ============ FINAL CTA ============ -->'))
footer = relink(cut('<!-- ============ FOOTER ============ -->', '<script>\n'))
filters = cut('<div class="filters" role="group" aria-label="Filter by type" id="filters">', '<div class="eq-right">').rstrip()
search = re.search(r'<label class="search">.*?</label>', src, re.S).group(0)
bruker_strip = re.search(r'<a class="fd-promo rv" href="bruker.html">.*?</a>', src, re.S).group(0)  # same strip as the homepage rental fleet

# ---------- script: shared blocks only ----------
js = src[src.index('<script>\n') + 9: src.rindex('</script>')]


def drop(a, b):
    global js
    i = js.index(a)
    j = js.index(b, i)
    js = js[:i] + js[j:]


drop('/* ---------- Hero slider with visible timer ---------- */', '/* ---------- Equipment carousel + quote list ---------- */')
drop('/* ---------- Why: sticky image swap ---------- */', '/* ---------- Form: 3-step wizard ---------- */')
drop('/* ---------- Pulse fleet map (sample data) ---------- */', '/* ---------- Design notes toggle ---------- */')
js = js.replace('href="equipment.html"', 'href="#equipment"').replace('href=\\"equipment.html\\"', 'href=\\"#equipment\\"')
js = js.replace('<button class="txt" type="button" id="fdReset">Start over</button>', '${r.lab?\'\':\'<button class="txt" type="button" id="fdShow">Show these in the catalog</button>\'}<button class="txt" type="button" id="fdReset">Start over</button>')
assert 'id="fdShow"' in js
js = js.replace("r.setProperty('--proof-h',proofEl.offsetHeight+'px');", "r.setProperty('--proof-h',(proofEl?proofEl.offsetHeight:0)+'px');")
js = js.replace("const SEL='.svc,.spot-ph", "const SEL='.eqc-ph,.svc,.spot-ph")
js = js.replace("const label=t=>{if(t.matches('.svc'))", "const label=t=>{if(t.matches('.eqc-ph')){const p=PRODUCTS.find(x=>x.id===t.dataset.open);return p?p.name:'Instrument'}if(t.matches('.svc'))")
js = js.replace("t.matches('.spot-ph.studio')", "t.matches('.spot-ph.studio,.eqc-ph')")
assert '.eqc-ph,.svc' in js and "matches('.eqc-ph'))" in js

PAGE_JS = r'''
/* ---------- Equipment page ---------- */
function selectInd(){} /* industries live on the homepage */
const grid=$('#eqGrid');let sortBy='featured',recIds=null,cmp=[];
/* ---------- compare up to 3 instruments ---------- */
function cmpToggle(id,on){if(on){if(cmp.length>=3)return false;if(!cmp.includes(id))cmp.push(id)}else cmp=cmp.filter(x=>x!==id);paintCmp();return true}
function paintCmp(){
  $$('[data-cmp]',grid).forEach(c=>{c.checked=cmp.includes(c.dataset.cmp);c.disabled=!c.checked&&cmp.length>=3;c.closest('.cmp').classList.toggle('dis',c.disabled);c.closest('.cmp').title=c.disabled?'Compare up to 3 instruments':''});
  const tray=$('#cmpTray');tray.classList.toggle('show',cmp.length>0);
  $('#cmpSlots').innerHTML=[0,1,2].map(i=>{const p=PRODUCTS.find(x=>x.id===cmp[i]);return p?`<span class="slot" title="${p.mfr} ${p.name}">${pimg(p)||''}<button type="button" data-cmp-rm="${p.id}" aria-label="Remove ${p.name} from compare">×</button></span>`:'<span class="slot empty" aria-hidden="true">+</span>'}).join('');
  const go=$('#cmpGo');go.disabled=cmp.length<2;go.textContent=cmp.length<2?'Pick 2 or 3':`Compare ${cmp.length}`;
  $('#cmpN').textContent=`${cmp.length}/3`;
}
function openCmp(){
  const ps=cmp.map(id=>PRODUCTS.find(p=>p.id===id)),X=ps.map(p=>EQX[p.id]);
  const spec=(i,label)=>X.map(x=>{const [k,v]=x.specs[i]||[label,'—'];return (k!==label?`<small>${k}</small>`:'')+v});
  const rows=[['Category',ps.map(p=>p.catL)],['Technique',spec(0,'Technique')],['Use',spec(1,'Use')],['Samples',spec(2,'Samples')],
    ['Key spec',X.map(x=>x.specs[3]?`<small>${x.specs[3][0]}</small>${x.specs[3][1]}`:'—')],['Best for',X.map(x=>x.best.join(', '))],
    ['3D model',ps.map(p=>has3d(p.id)?'<span class="b3d">3D</span> Interactive':'—')],['About',ps.map(p=>p.d)]];
  $('#cmpTable').innerHTML=`<thead><tr><th class="rowh"><span class="eyebrow">${ps.length} instruments</span></th>${ps.map(p=>{const added=quote.has(p.id);return `<th><div class="cmph">
    <button class="cmp-rm" type="button" data-cmp-rm="${p.id}" aria-label="Remove ${p.name}">×</button>
    <div class="ph">${pimg(p)||'<span>PHOTO NEEDED</span>'}${b3d(p,'corner')}</div><small>${p.mfr}</small><b>${p.name}</b>
    <button class="add ${added?'added':''}" data-id="${p.id}" type="button" aria-pressed="${added}">${added?'✓ Added to quote':'+ Request availability'}</button></div></th>`}).join('')}</tr></thead>
  <tbody>${rows.map(([k,vals])=>{const same=vals.every(v=>v===vals[0]);return `<tr class="${same?'same':'diff'}"><th scope="row">${k}</th>${vals.map(v=>`<td>${v}</td>`).join('')}</tr>`}).join('')}</tbody>`;
  $$('#cmpTable .add').forEach(b=>b.addEventListener('click',()=>toggleQuote(b.dataset.id)));
  const d=$('#cmpDlg');if(!d.open)d.showModal();
}
function eqCard(p){const x=EQX[p.id],added=quote.has(p.id);
  const ph=p.shot?`<img src="${p.shot}" alt="${p.mfr} ${p.name}" loading="lazy">`:p.img?`<img class="use" src="${p.img}" alt="${p.mfr} ${p.name}" loading="lazy">`:'<span class="none">PHOTO NEEDED</span>';
  return `<article class="eqc" data-id="${p.id}">
  <button class="eqc-ph" type="button" data-open="${p.id}" aria-label="Details: ${p.mfr} ${p.name}">${ph}<span class="cat">${p.catL}</span>${tagsH(p)}${b3d(p,'corner')}</button>
  <div class="eqc-body"><small>${p.mfr}</small><h3>${p.name}</h3><p>${p.d}</p>
    <div class="best">${x.best.map(b=>`<span>${b}</span>`).join('')}</div>
    <label class="cmp"><input type="checkbox" data-cmp="${p.id}"><span>Compare</span></label></div>
  <div class="eqc-acts"><button class="add ${added?'added':''}" data-id="${p.id}" type="button" aria-pressed="${added}">${added?'✓ Added to quote':'+ Request availability'}</button><button class="det" type="button" data-open="${p.id}">Details</button></div>
</article>`}
function renderGrid(){
  const q=$('#q').value.trim().toLowerCase();
  let list=PRODUCTS.filter(p=>{const x=EQX[p.id];return (!recIds||recIds.includes(p.id))&&(fCat==='all'||p.cat===fCat)&&(!q||(p.mfr+' '+p.name+' '+p.catL+' '+x.best.join(' ')).toLowerCase().includes(q))});
  if(sortBy==='name')list=[...list].sort((a,b)=>a.name.localeCompare(b.name));
  grid.innerHTML=list.map(eqCard).join('');
  $('#eqCount').textContent=`Showing ${list.length} of ${PRODUCTS.length} instruments`;$('#recChip').hidden=!recIds;if(recIds)$('#recN').textContent=recIds.length;$('#eqEmpty').hidden=list.length>0;
  $$('.add',grid).forEach(b=>b.addEventListener('click',()=>toggleQuote(b.dataset.id)));
  $$('[data-open]',grid).forEach(b=>b.addEventListener('click',()=>openEq(b.dataset.open)));
  $$('[data-cmp]',grid).forEach(c=>c.addEventListener('change',()=>{if(!cmpToggle(c.dataset.cmp,c.checked))c.checked=false}));
  paintCmp();
}
$$('#filters .chip').forEach(b=>b.addEventListener('click',()=>{recIds=null;renderGrid()}));
$('#q').addEventListener('input',renderGrid);
$('#eqSort').addEventListener('change',e=>{sortBy=e.target.value;renderGrid()});
renderGrid();
document.addEventListener('click',e=>{const r=e.target.closest('[data-cmp-rm]');if(!r)return;cmpToggle(r.dataset.cmpRm,false);
  if($('#cmpDlg').open){cmp.length>=2?openCmp():$('#cmpDlg').close()}});
$('#cmpGo').addEventListener('click',()=>{if(cmp.length>=2)openCmp()});
$('#cmpClear').addEventListener('click',()=>{cmp=[];paintCmp()});
$('#cmpX').addEventListener('click',()=>$('#cmpDlg').close());
$('#cmpDlg').addEventListener('click',e=>{if(e.target===$('#cmpDlg'))$('#cmpDlg').close()});
$('#cmpDiff').addEventListener('change',e=>$('#cmpTable').classList.toggle('hl',e.target.checked));
/* ---------- "Help me choose": the instrument finder as a full-screen overlay ---------- */
const fdDlg=$('#fdDlg'),fdHome=$('#fdHome');
/* one finder: it sits on the page and moves into the overlay while "Help me choose" is open, keeping its answers */
function openFinder(){if(fdDlg.open)return;fdDlg.appendChild($('#finder'));fdDlg.showModal();const f=$('.opt,.btn',fdDlg);f&&f.focus({preventScroll:true})}
fdDlg.addEventListener('close',()=>fdHome.appendChild($('#finder')));
document.addEventListener('click',e=>{const a=e.target.closest('a[href="#finder"],[data-open-finder]');if(a){e.preventDefault();openFinder()}});
$('.fd-x',fdDlg).addEventListener('click',()=>fdDlg.close());
document.addEventListener('click',e=>{
  if(e.target.closest('#fdGo')&&fdDlg.open)fdDlg.close();
  if(e.target.closest('#fdShow')){const ids=$$('.fs.hit').map(x=>x.dataset.id);if(fdDlg.open)fdDlg.close();
    if(ids.length){recIds=ids;$$('#filters .chip').forEach(x=>x.classList.toggle('on',x.dataset.f==='all'));fCat='all';$('#q').value='';renderGrid()}
    $('#equipment').scrollIntoView({behavior:reduce?'auto':'smooth'})}
});
$('#recClear').addEventListener('click',()=>{recIds=null;renderGrid()});
if(location.hash==='#finder')openFinder();
/* Equipment menu items open the details box instead of jumping */
/* menu instrument links open the instrument pages */
/* details box: 3D opens inside the box; the second button returns to the card */
const _openEq=openEq;
openEq=function(id){
  _openEq(id);
  const c=eqd.querySelector('.eqd-cat:not(.eqd-3d)');
  if(c){const n=c.cloneNode(true);n.textContent='Back to catalog';c.replaceWith(n);
    n.addEventListener('click',()=>{eqd.close();const el=grid.querySelector(`[data-id="${id}"]`);el&&el.scrollIntoView({block:'center',behavior:reduce?'auto':'smooth'})})}
  const b3=eqd.querySelector('.eqd-3d');
  if(b3){const n=b3.cloneNode(true);n.textContent='View in 3D';b3.replaceWith(n);
    n.addEventListener('click',()=>{const ph=eqd.querySelector('.eqd-ph');ph.className='eqd-ph studio is3d';
      ph.innerHTML='<div class="spot-3d"><span class="s3-load">Loading 3D model…</span></div><span class="s3-hint">Drag to rotate</span>';
      mount3d(ph.querySelector('.spot-3d'),id);n.remove()})}
};
/* floating request bar: the page is request-only, so the list replaces a cart */
const qbar=$('#qbar');
function paintBar(){const n=quote.size;qbar.classList.toggle('show',n>0);
  $('#qbN').textContent=`${n} instrument${n===1?'':'s'} in your request`;
  $('#qbThumbs').innerHTML=[...quote].slice(0,4).map(id=>{const p=PRODUCTS.find(x=>x.id===id);return `<span>${pimg(p)||''}</span>`}).join('')}
const _tq=toggleQuote;toggleQuote=function(id){_tq(id);paintBar()};paintBar();
onCatalog.push(()=>{cmp=cmp.filter(hasP);if(recIds)recIds=recIds.filter(hasP);if(recIds&&!recIds.length)recIds=null;renderGrid();paintBar()});
$('#qbGo').addEventListener('click',()=>{const t=$('input[name="type"][value="rental"]');if(t){t.checked=true;t.dispatchEvent(new Event('change',{bubbles:true}))}$('#quote').scrollIntoView({behavior:reduce?'auto':'smooth'})});
'''
js = js.replace('/* ---------- Design notes toggle ---------- */', PAGE_JS + '\n/* ---------- Design notes toggle ---------- */')

PAGE_CSS = r'''
/* ================= Equipment page ================= */
html{scroll-snap-type:none!important}
.sec{min-height:0!important}
.utility,.sec,.final{scroll-snap-align:none!important}
.toast{display:none!important}
/* no fade-in on this page: content is always visible, even in full-page captures */
.js .rv{opacity:1!important;transform:none!important}
.eqh{position:relative;margin-top:-76px;padding:calc(76px + clamp(44px,9vh,100px)) 0 clamp(36px,6vh,64px);background:var(--black);color:var(--white);overflow:hidden;isolation:isolate}
.eqh-bg{position:absolute;inset:0;z-index:-1}
.eqh-bg img{width:100%;height:100%;object-fit:cover;object-position:60% 40%}
.eqh-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.94) 0,rgba(0,0,0,.78) 42%,rgba(0,0,0,.45) 100%),linear-gradient(0deg,rgba(0,0,0,.9),transparent 45%),linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px,linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px}
.crumbs{display:flex;gap:10px;align-items:center;font:500 12px/1 var(--f-mono);letter-spacing:.08em;color:var(--mute-d);margin-bottom:22px}
.crumbs a{text-decoration:none;color:var(--mute-d)}.crumbs a:hover{color:var(--white)}
.crumbs [aria-current]{color:var(--white)}
.eqh h1{font:700 clamp(40px,5.6vw,80px)/1 var(--f-display);letter-spacing:-.025em;max-width:none;margin:16px 0 18px}
.eqh h1 span{color:var(--green)}
.eqh .lede{color:#cdd2cf;max-width:56ch}
.eqh-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.eqh-steps{list-style:none;margin:clamp(36px,6vh,64px) 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line-d)}
.eqh-steps li{padding:18px 20px 0 0;display:grid;gap:6px}
.eqh-steps li+li{padding-left:20px;border-left:1px solid var(--line-d)}
.eqh-steps b{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green)}
.eqh-steps span{font:700 18px/1.2 var(--f-display)}
.eqh-steps p{font-size:13.5px;color:var(--mute-d);max-width:30ch}
.req-pill{display:inline-flex;gap:8px;align-items:center;font:500 12px/1 var(--f-mono);letter-spacing:.06em;color:#dfe3e1;border:1px solid var(--line-d);border-radius:99px;padding:8px 12px;margin-left:8px;vertical-align:middle}
.req-pill i{width:7px;height:7px;border-radius:50%;background:var(--green)}
.cat-sec{background:var(--paper);padding-bottom:clamp(48px,8vh,96px)}
.cat-promo{padding-top:clamp(28px,4vh,44px)}
.cat-bar{position:sticky;top:64px;z-index:30;background:rgba(246,246,245,.94);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid var(--grey);padding:12px 0}
.cat-bar .wrap{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.cat-r{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.cat-r .rperiod{height:44px}
.cat-r .rperiod .rp-l{display:none}
.cat-r .search input{width:130px}
.cat-bar .chip{padding:9px 12px}
.cat-bar .filters{gap:6px}
.cat-meta{display:flex;justify-content:space-between;align-items:center;gap:12px;margin:26px 0 16px;font-size:14px;color:var(--mute);flex-wrap:wrap}
.cat-meta label{display:flex;gap:8px;align-items:center;font-weight:600;color:var(--ink)}
.cat-meta select{font:500 14px/1 var(--f-body);padding:9px 12px;border:1px solid var(--grey-2);border-radius:var(--r);background:var(--white);color:var(--ink)}
.eqgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.eqc{background:var(--white);border:1px solid var(--grey);border-radius:var(--r-lg);overflow:hidden;display:flex;flex-direction:column;transition:box-shadow .3s,transform .3s var(--ease),border-color .3s}
.eqc:hover{box-shadow:0 18px 40px rgba(0,0,0,.08);transform:translateY(-3px);border-color:var(--grey-2)}
.eqc-ph{all:unset;cursor:pointer;display:block;position:relative;aspect-ratio:4/3;background:radial-gradient(circle at 50% 45%,#fff 0,#f3f3f1 45%,#e2e2df 100%);overflow:hidden}
.eqc-ph img{position:absolute;left:12%;top:10%;width:76%;height:76%;object-fit:contain;mix-blend-mode:multiply;transition:transform .6s var(--ease)}
.eqc-ph img.use{left:0;top:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:normal}
.eqc:hover .eqc-ph img{transform:scale(1.05)}
.eqc-ph .cat{position:absolute;left:12px;top:12px;font:500 10.5px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;background:var(--ink);color:var(--white);padding:6px 8px;border-radius:3px}
.eqc-ph .b3d.corner{right:12px;top:12px;font-size:10.5px;padding:5px 7px 4px}
.eqc-ph .none{position:absolute;inset:0;display:grid;place-items:center;font:500 11px/1 var(--f-mono);letter-spacing:.1em;color:var(--mute)}
.eqc-ph:focus-visible{outline:2px solid var(--green);outline-offset:-2px}
@media (hover:hover) and (pointer:fine){.eqc-ph{cursor:none}}
.eqc-body{padding:18px 20px 14px;display:grid;gap:8px;flex:1;align-content:start}
.eqc-body small{font:500 11.5px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.eqc-body h3{font:700 22px/1.15 var(--f-display)}
.eqc-body p{font-size:14px;color:var(--mute);line-height:1.5}
.eqc-av{display:inline-flex;gap:8px;align-items:center;font:500 12px/1 var(--f-mono);color:var(--ink);margin-top:2px}
.eqc-av i{width:7px;height:7px;border-radius:50%;background:var(--green)}
.eqc-av.low i{background:#e0b341}
.eqc .best span{background:rgba(35,191,37,.1);color:var(--green-ink)}
.eqc .best{margin-top:2px}
.eqc-acts{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:0 20px 20px}
.eqc .det{all:unset;cursor:pointer;font:600 13.5px/1 var(--f-body);color:var(--ink);border-bottom:1px solid var(--grey-2);padding-bottom:3px}
.eqc .det:hover{border-color:var(--ink)}
.eqc .det:focus-visible{outline:2px solid var(--green);outline-offset:3px}
.cat-note{font-size:12.5px;color:var(--mute);margin-top:18px}
.cmp{display:inline-flex;align-items:center;gap:8px;margin-top:4px;font:600 13px/1 var(--f-body);color:var(--ink);cursor:pointer;justify-self:start;user-select:none}
.cmp input{appearance:none;-webkit-appearance:none;width:18px;height:18px;border:1.5px solid var(--grey-2);border-radius:4px;display:grid;place-items:center;cursor:pointer;margin:0;background:var(--white)}
.cmp input:checked{background:var(--green);border-color:var(--green)}
.cmp input:checked::after{content:"";width:5px;height:9px;border:solid #04140a;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}
.cmp input:focus-visible{outline:2px solid var(--green);outline-offset:2px}
.cmp.dis{opacity:.4;cursor:not-allowed}.cmp.dis input{cursor:not-allowed}
.cmp-tray{position:fixed;right:18px;bottom:18px;z-index:61;display:flex;align-items:center;gap:12px;background:var(--white);color:var(--ink);border:1px solid var(--grey-2);border-radius:var(--r-lg);padding:8px 10px 8px 16px;box-shadow:0 18px 40px rgba(0,0,0,.18);transform:translateY(160%);transition:transform .45s var(--ease)}
.cmp-tray.show{transform:none}
.cmp-tray:not(.show){visibility:hidden;transition-property:transform,visibility;transition-duration:.4s}
.cmp-l{font:600 13px/1.2 var(--f-body);white-space:nowrap}.cmp-l b{font:500 11.5px/1 var(--f-mono);color:var(--mute);margin-left:4px}
.cmp-tray .slots{display:flex;gap:6px}
.cmp-tray .slot{position:relative;width:46px;height:46px;border-radius:8px;background:#fff;border:1px solid var(--grey);display:grid;place-items:center;overflow:visible}
.cmp-tray .slot img{width:100%;height:100%;object-fit:contain;padding:4px;border-radius:8px}
.cmp-tray .slot.empty{border-style:dashed;color:var(--grey-2);font-size:18px}
.cmp-tray .slot button{all:unset;cursor:pointer;position:absolute;right:-6px;top:-6px;width:18px;height:18px;border-radius:50%;background:var(--ink);color:#fff;font-size:12px;display:grid;place-items:center}
.cmp-tray .btn:disabled{opacity:.45;cursor:not-allowed}
.cmp-clear{all:unset;cursor:pointer;font:600 13px/1 var(--f-body);color:var(--mute);border-bottom:1px solid var(--grey-2)}
.cmp-clear:focus-visible{outline:2px solid var(--green);outline-offset:3px}
@media (max-width:1200px){body:has(.qbar.show) .cmp-tray{bottom:84px}}
@media (max-width:620px){.cmp-tray{left:12px;right:12px;justify-content:space-between}.cmp-l{display:none}}
dialog.cmpd{padding:0;border:0;border-radius:var(--r-lg);background:var(--white);color:var(--ink);width:min(1100px,calc(100vw - 32px));max-height:calc(100svh - 40px);overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45)}
dialog.cmpd[open]{display:flex;flex-direction:column;animation:eqdIn .35s var(--ease)}
dialog.cmpd::backdrop{background:rgba(0,0,0,.65);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.cmpd-head{display:flex;align-items:center;gap:18px;padding:20px 24px;border-bottom:1px solid var(--grey)}
.cmpd-head>div{flex:1}.cmpd-head h3{font:700 24px/1.15 var(--f-display);margin-top:6px}
.cmpd .eqd-x{position:static;border-color:var(--grey-2);color:var(--ink)}
.cmp-diff{display:inline-flex;gap:8px;align-items:center;font:600 13.5px/1 var(--f-body);cursor:pointer}
.cmp-diff input{accent-color:#23bf25;width:16px;height:16px}
.cmpd-scroll{overflow:auto;flex:1}
.cmpt{width:100%;border-collapse:separate;border-spacing:0;table-layout:fixed;min-width:640px}
.cmpt th,.cmpt td{padding:12px 16px;text-align:left;vertical-align:top;border-bottom:1px solid var(--grey);font-size:14px;line-height:1.45}
.cmpt thead th{position:sticky;top:0;background:var(--white);z-index:2;border-bottom:1px solid var(--grey-2)}
.cmpt .rowh{width:150px}
.cmpt tbody th{font:500 11px/1.4 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);width:150px}
.cmpt td small{display:block;font:500 10.5px/1.3 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--mute);margin-bottom:2px}
.cmpt tbody tr:nth-child(odd) td,.cmpt tbody tr:nth-child(odd) th{background:var(--paper)}
.cmpt.hl tr.diff td{background:rgba(35,191,37,.1)!important}
.cmpt.hl tr.same td,.cmpt.hl tr.same th{opacity:.45}
.cmph{position:relative;display:grid;gap:4px}
.cmph .ph{position:relative;aspect-ratio:4/3;border-radius:8px;background:radial-gradient(circle at 50% 45%,#fff 0,#f3f3f1 45%,#e2e2df 100%);display:grid;place-items:center;overflow:hidden;margin-bottom:6px}
.cmph .ph img{width:78%;height:78%;object-fit:contain;mix-blend-mode:multiply}
.cmph .ph span{font:500 10px/1 var(--f-mono);color:var(--mute)}
.cmph small{font:500 11px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.cmph b{font:700 18px/1.2 var(--f-display)}
.cmph .add{margin-top:8px;justify-self:start;font-size:12.5px;height:36px}
.cmp-rm{all:unset;cursor:pointer;position:absolute;right:6px;top:6px;z-index:3;width:26px;height:26px;border-radius:50%;background:rgba(11,13,12,.75);color:#fff;font-size:15px;display:grid;place-items:center}
.cmp-rm:focus-visible{outline:2px solid var(--green)}
.cmpt .av{display:inline-flex;align-items:center;gap:7px}.cmpt .av i{width:7px;height:7px;border-radius:50%;background:var(--green)}.cmpt .av.low i{background:#e0b341}
.cmpd-note{font-size:12px;color:var(--mute);padding:12px 24px;border-top:1px solid var(--grey)}
.cat-l{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.eq-help{all:unset;cursor:pointer;font:600 14px/1 var(--f-body);color:var(--green-ink);border-bottom:1px solid currentColor;padding-bottom:2px}
.eq-help:focus-visible{outline:2px solid var(--green);outline-offset:3px}
.rec-chip{display:inline-flex;align-items:center;gap:6px;font:600 13px/1 var(--f-body);color:#04140a;background:rgba(35,191,37,.18);border:1px solid rgba(35,191,37,.45);border-radius:99px;padding:5px 6px 5px 12px}
.rec-chip[hidden]{display:none}
.rec-chip button{all:unset;cursor:pointer;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:16px;background:rgba(0,0,0,.08)}
.rec-chip button:focus-visible{outline:2px solid var(--green)}
dialog.fd-dlg{width:100vw;height:100svh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:var(--black);color:var(--white);overflow:auto}
dialog.fd-dlg[open]{animation:eqdIn .35s var(--ease)}
dialog.fd-dlg::backdrop{background:rgba(0,0,0,.6)}
.fd-dlg .fd-sec{min-height:100%!important;padding-block:clamp(56px,9vh,96px) clamp(28px,5vh,56px)!important;display:flex;flex-direction:column;justify-content:center}
.fd-dlg .rv{opacity:1!important;transform:none!important}
.fd-x{position:absolute;right:20px;top:18px;z-index:6;width:44px;height:44px;border-radius:50%;border:1px solid var(--line-d);background:rgba(11,13,12,.65);color:var(--white);font:400 24px/1 var(--f-body);cursor:pointer}
.fd-x:hover{border-color:var(--green)}
.fd-x:focus-visible{outline:2px solid var(--green);outline-offset:2px}
.sec{padding-block:clamp(56px,8vh,88px)!important}
.eqd-ph.is3d{cursor:grab}
.vals-sec{background:var(--white)}
.vals{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.val{border:1px solid var(--grey);border-radius:var(--r-lg);padding:22px;display:grid;gap:10px;align-content:start;background:var(--paper)}
.val .ic{width:44px;height:44px;border-radius:10px;background:var(--ink);color:var(--green);display:grid;place-items:center}
.val .ic svg{width:24px;height:24px}
.val h3{font:700 18px/1.25 var(--f-display)}
.val p{font-size:14px;color:var(--mute)}
.qbar{position:fixed;left:50%;bottom:18px;z-index:60;display:flex;gap:14px;align-items:center;background:var(--ink);color:var(--white);border:1px solid var(--line-d);border-radius:99px;padding:7px 7px 7px 12px;box-shadow:0 18px 40px rgba(0,0,0,.35);transform:translate(-50%,150%);transition:transform .45s var(--ease)}
.qbar.show{transform:translate(-50%,0)}
.qbar .th{display:flex}
.qbar .th span{width:32px;height:32px;border-radius:50%;background:#fff;overflow:hidden;border:2px solid var(--ink);margin-left:-8px;display:grid;place-items:center}
.qbar .th span:first-child{margin-left:0}
.qbar .th img{width:100%;height:100%;object-fit:contain;padding:3px}
.qbar b{font:600 14px/1.2 var(--f-body);white-space:nowrap}
.qbar .btn{height:40px;border-radius:99px;padding:0 18px}
@media (max-width:1000px){.eqgrid{grid-template-columns:repeat(2,1fr)}.vals{grid-template-columns:1fr 1fr}.eqh-steps{grid-template-columns:1fr 1fr;row-gap:16px}.eqh-steps li:nth-child(3){border-left:0;padding-left:0}}
@media (max-width:620px){.eqgrid{grid-template-columns:1fr}.vals{grid-template-columns:1fr}.cat-bar{position:static}.cat-r,.cat-r .search{width:100%}.cat-r .search input{width:100%}.qbar{left:12px;right:12px;transform:translateY(150%);justify-content:space-between}.qbar.show{transform:none}.qbar .th{display:none}}
'''

SV = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
VALS = [
    (SV('<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/><path d="M4 4l2 2M20 4l-2 2"/>'), 'Calibrated and verified', 'Every unit is checked and calibrated before it ships, with a current calibration certificate, so your numbers hold up.'),
    (SV('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 012-2h4a2 2 0 012 2v2M3 12h18"/>'), 'Field-ready kits', 'Instruments arrive with the accessories, prep tools and consumables the job needs, in one case.'),
    (SV('<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>'), 'Specialist support', 'The people who recommend your setup stay on call for method questions and field troubleshooting.'),
    (SV('<path d="M2 12h4l2-5 3 10 3-7 2 2h6"/>'), 'Tracked with Pulse', 'Instrument location and data flow through Pulse, so your team sees results as they come in. [Confirm which rentals include Pulse.]'),
]
vals_html = ''.join(f'<div class="val rv"><span class="ic">{i}</span><h3>{t}</h3><p>{p}</p></div>' for i, t, p in VALS)

MAIN = f'''<main id="top">
<!-- ============ EQUIPMENT PAGE HERO ============ -->
<section class="eqh" data-note>
  <div class="note"><b>Equipment rentals · request-only</b>No prices, cart or checkout. "Request availability" builds a quote list; a specialist confirms model, accessories and dates before anything ships.</div>
  <div class="eqh-bg" aria-hidden="true"><img src="img/kit-6.jpg" alt=""></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">Equipment rentals</span></nav>
    <span class="eyebrow">Equipment rentals</span><span class="req-pill"><i></i>Request-based · quoted per project</span>
    <h1><small class="sr-only">Analytical instrument rentals: </small><span>Field-ready</span> instruments.<br>Lab-grade results.</h1>
    <p class="lede">Rent handheld XRF, FT-IR, permeability, hardness and sample-prep equipment. Tell us what you need and when. A specialist confirms the right setup, calibrates it and ships it with everything you need.</p>
    <div class="eqh-ctas"><a class="btn" href="#equipment">Browse the fleet <span class="arr">→</span></a><button class="btn ghost" type="button" data-open-finder>Help me choose</button></div>
    <ol class="eqh-steps">
      <li><b>01</b><span>Request</span><p>Add instruments and your dates to a quote request.</p></li>
      <li><b>02</b><span>Confirm</span><p>A specialist confirms the model, accessories and availability.</p></li>
      <li><b>03</b><span>Ship</span><p>Calibrated and packed as a field-ready kit. Most orders ship within 24 hours, with rush shipping for urgent needs.</p></li>
      <li><b>04</b><span>Return</span><p>Pack it in the same case it came in. We handle the rest.</p></li>
    </ol>
  </div>
</section>

<!-- ============ CATALOG ============ -->
<section class="cat-sec" id="equipment" data-note>
  <div class="note"><b>Catalog · replaces the Booqable shop</b>Every instrument on the current rental list. Tick "Compare" on up to 3 cards to open a side-by-side table. Filter, search, sort and set rental dates (they carry into the request form). "Help me choose" opens the finder as an overlay; its results can filter this grid. Cards open a details box with specs and, for the Tracer, the 3D model.</div>
  <div class="wrap cat-promo">{bruker_strip}</div>
  <div class="cat-bar"><div class="wrap">
    {filters}
    <div class="cat-r">{search}</div>
  </div></div>
  <div class="wrap">
    <div class="cat-meta"><div class="cat-l"><span id="eqCount"></span><span class="rec-chip" id="recChip" hidden>Recommended for you · <b id="recN"></b><button type="button" id="recClear" aria-label="Clear recommendation">×</button></span><button class="eq-help" type="button" data-open-finder>Not sure? Help me choose →</button></div><label for="eqSort">Sort <select id="eqSort"><option value="featured">Featured</option><option value="name">Name A–Z</option></select></label></div>
    <div class="eqgrid" id="eqGrid"></div>
    <div class="empty-note" id="eqEmpty" hidden>No instruments match. <a href="#quote">Ask a specialist</a> and we'll find one.</div>
    <p class="cat-note">Rentals are quoted per request.</p>
  </div>
  <div hidden aria-hidden="true"><div id="rail"></div><article id="spot"></article><div id="emptyNote"></div></div>
</section>

<!-- the finder lives here on the page and moves into the overlay when "Help me choose" is used -->
<div id="fdHome">
{finder}</div>
<!-- ============ WHAT'S INCLUDED ============ -->
<section class="sec vals-sec" data-note>
  <div class="note"><b>What every rental includes</b>Drawn from RohmTek's current site (calibration, field kits, advisory support) plus Pulse. Bracketed lines need confirmation.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Every rental includes</span><h2 class="h2 rv d1">More than a box in the mail.</h2></div></div>
    <div class="vals">{vals_html}</div>
  </div>
</section>

{faq}{quote}</main>

<div class="cmp-tray" id="cmpTray" role="region" aria-label="Compare instruments"><span class="cmp-l">Compare <b id="cmpN">0/3</b></span><div class="slots" id="cmpSlots"></div><button class="btn sm" id="cmpGo" type="button" disabled>Pick 2 or 3</button><button class="cmp-clear" id="cmpClear" type="button">Clear</button></div>
<dialog class="cmpd" id="cmpDlg" aria-labelledby="cmpTitle"><div class="cmpd-head"><div><span class="eyebrow">Compare instruments</span><h3 id="cmpTitle">Side by side</h3></div><label class="cmp-diff"><input type="checkbox" id="cmpDiff"> Highlight differences</label><button class="eqd-x" type="button" id="cmpX" aria-label="Close compare">×</button></div><div class="cmpd-scroll"><table class="cmpt" id="cmpTable"></table></div><p class="cmpd-note">Specs marked [Confirm] need RohmTek approval. Rentals are quoted per request.</p></dialog>
<dialog class="fd-dlg" id="fdDlg" aria-label="Instrument finder"><button class="fd-x" type="button" aria-label="Close finder">×</button></dialog>
'''

page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        + head + PAGE_CSS + '\n</style>\n</head><body>\n'
        + chrome_top + MAIN + footer
        + '<div class="qbar" id="qbar" role="status" aria-live="polite"><span class="th" id="qbThumbs"></span><b id="qbN"></b><button class="btn sm" type="button" id="qbGo">Review &amp; send <span class="arr">→</span></button></div>\n'
        + '<script>\n' + js + '</script>\n</body></html>\n')
_a = page.index('<main'); page = seo.img_pass(page, _a, page.index('</section>', _a))
open(os.path.join(SITE, 'equipment.html'), 'w', encoding='utf-8').write(page)
print('wrote equipment.html', len(page), 'bytes')
