"""Shared parts for RohmTek inner pages (Lab Services, Industries, Pulse).

Each page builder calls build(...) with its own <main> content. The header, mega menus, footer,
quote form and shared scripts are sliced from docs/index.html so every page stays in
sync with the homepage: re-run the builders after editing index.html.
"""
import os, re
import seo

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'docs')
SRC = seo.home_source(SITE)


def cut(a, b, s=SRC):
    i = s.index(a)
    j = s.index(b, i)
    return s[i:j]


def relinker(fname, keep):
    keep = set(keep) | {'top', 'quote'}

    def relink(html):
        html = html.replace(f'href="{fname}#', 'href="#').replace(f'href="{fname}"', 'href="#top"')
        return re.sub(r'href="#([\w-]+)"', lambda m: m.group(0) if m.group(1) in keep else f'href="index.html#{m.group(1)}"', html)
    return relink


def section_bar(items, cta=('quote', 'Request a quote')):
    links = ''.join(f'<a href="#{i}">{t}</a>' for i, t in items)
    return (f'<nav class="abnav" id="abNav" aria-label="On this page"><div class="wrap abnav-in">{links}'
            f'<a class="abnav-cta" href="#{cta[0]}">{cta[1]} <span aria-hidden="true">→</span></a></div></nav>')


def hero(crumb, eyebrow, h1, lede, ctas, img, stats=None, video=None, pos='60% 45%'):
    media = (f'<video class="pgh-vid" src="{video}" poster="{img}" muted playsinline autoplay preload="metadata"></video><img src="{img}" alt="">' if video
             else f'<img src="{img}" alt="">')
    st = ''
    if stats:
        st = '<div class="ab-stats">' + ''.join(f'<div class="ab-stat"><b>{n}</b><span>{l}</span></div>' for n, l in stats) + '</div>'
    return f'''<section class="abh pgh" data-note>
  <div class="abh-bg" aria-hidden="true" style="--pos:{pos}">{media}</div>
  <div class="wrap abh-in">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
    <h1><small class="eyebrow">{eyebrow}</small> {h1}</h1>
    <p class="lede">{lede}</p>
    <div class="abh-ctas">{ctas}</div>
    {st}
  </div>
</section>
'''


SEO_CSS = '\n/* SEO: keyword line inside the h1 that looks like the old eyebrow */\n.abh h1>small.eyebrow{display:flex;margin:-14px 0 14px}\n.pdh h1>small.eyebrow{display:flex;margin:0 0 14px}\n'
BASE_CSS = r'''
/* ================= Inner page base ================= */
html{scroll-snap-type:none!important}
.sec{min-height:0!important}
.utility,.sec,.final{scroll-snap-align:none!important}
section[id],[id].pg-anchor{scroll-margin-top:124px}
.abh{position:relative;margin-top:-76px;padding:calc(76px + clamp(40px,8vh,96px)) 0 clamp(32px,5vh,48px);background:var(--black);color:var(--white);overflow:hidden;isolation:isolate}
.abh-bg{position:absolute;inset:0;z-index:-1}
.abh-bg img,.abh-bg video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--pos,60% 45%)}
.abh-bg video{z-index:1;transition:opacity 1s ease}
.abh-bg video.done{opacity:0}
.abh-bg::after{content:"";position:absolute;inset:0;z-index:2;background:linear-gradient(90deg,rgba(0,0,0,.95) 0,rgba(0,0,0,.8) 45%,rgba(0,0,0,.35) 100%),linear-gradient(0deg,rgba(0,0,0,.92),transparent 50%),linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px,linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px}
.crumbs{display:flex;gap:10px;align-items:center;font:500 12px/1 var(--f-mono);letter-spacing:.08em;color:var(--mute-d);margin-bottom:22px}
.crumbs a{text-decoration:none;color:var(--mute-d)}.crumbs a:hover{color:var(--white)}
.crumbs [aria-current]{color:var(--white)}
.abh h1{font:700 clamp(38px,4.6vw,68px)/1.02 var(--f-display);letter-spacing:-.025em;max-width:19ch;margin:14px 0 18px}
.abh h1 span{color:var(--green)}
.abh .lede{color:#cdd2cf;max-width:56ch}
.abh-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.ab-stats{display:grid;grid-template-columns:repeat(4,1fr);margin-top:clamp(40px,8vh,80px);border-top:1px solid var(--line-d)}
.ab-stat{padding:20px 20px 0 0;display:grid;gap:8px;align-content:start}
.ab-stat+.ab-stat{padding-left:20px;border-left:1px solid var(--line-d)}
.ab-stat b{font:700 clamp(26px,2.8vw,38px)/1 var(--f-display);letter-spacing:-.02em;color:var(--white)}
.ab-stat:first-child b{color:var(--green)}
.ab-stat span{font-size:13.5px;color:var(--mute-d);max-width:26ch}
.abnav{position:sticky;top:64px;z-index:40;background:rgba(246,246,245,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid var(--grey)}
.abnav.stuck{box-shadow:0 8px 24px rgba(0,0,0,.06)}
.abnav-in{display:flex;align-items:center;gap:4px;overflow-x:auto;scrollbar-width:none;padding-block:10px}
.abnav-in::-webkit-scrollbar{display:none}
.abnav a{flex:none;text-decoration:none;font:600 14px/1 var(--f-body);color:var(--mute);padding:10px 14px;border-radius:99px;transition:background .2s,color .2s}
.abnav a:hover{color:var(--ink);background:var(--grey)}
.abnav a.on{color:var(--white);background:var(--ink)}
.abnav a:focus-visible{outline:2px solid var(--green);outline-offset:2px}
.abnav .abnav-cta{margin-left:auto;background:var(--green);color:#04140a}
.abnav .abnav-cta:hover{background:#2fd131;color:#04140a}
/* split feature rows: image + copy, alternating */
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,72px);align-items:center}
.split.flip .split-ph{order:2}
.split-ph{position:relative;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/3;background:var(--ink)}
.split-ph img{width:100%;height:100%;object-fit:cover}
.split-ph .tag{position:absolute;left:14px;top:14px;font:500 11px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;background:var(--ink);color:var(--white);padding:7px 9px;border-radius:3px}
.split-tx{display:grid;gap:14px;align-content:start}
.split-tx .h2{max-width:16ch}
.split-tx > p{color:var(--mute);max-width:58ch}
.dark .split-tx > p{color:var(--mute-d)}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chips span,.chips a{font:600 13px/1 var(--f-body);padding:8px 12px;border-radius:99px;border:1px solid var(--grey-2);color:var(--ink);text-decoration:none;background:var(--white)}
.chips a:hover{border-color:var(--ink)}
.dark .chips span,.dark .chips a{background:rgba(255,255,255,.04);border-color:var(--line-d);color:var(--white)}
.dark .chips a:hover{border-color:var(--green)}
.chip-k{font:500 11px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:4px}
.dark .chip-k{color:var(--mute-d)}
.bul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.bul li{display:flex;gap:10px;align-items:baseline;font-size:15px}
.bul li::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--green);flex:none;transform:translateY(-2px)}
.ph-note{font:500 11.5px/1.4 var(--f-mono);color:var(--mute);border:1px dashed var(--grey-2);border-radius:4px;padding:8px 10px;justify-self:start}
.dark .ph-note{color:var(--mute-d);border-color:var(--line-d)}
/* simple accordion FAQ */
.qa{display:grid;gap:10px;max-width:880px}
.qa details{border:1px solid var(--grey);border-radius:var(--r-lg);background:var(--white);padding:0 20px}
.qa summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:18px 0;font:700 17px/1.3 var(--f-display)}
.qa summary::-webkit-details-marker{display:none}
.qa summary::after{content:"+";font:400 24px/1 var(--f-body);color:var(--green-ink);transition:transform .25s}
.qa details[open] summary::after{transform:rotate(45deg)}
.qa details p{padding:0 0 18px;color:var(--mute);max-width:70ch}
.steps4{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--grey)}
.dark .steps4{border-color:var(--line-d)}
.steps4 li{padding:20px 20px 0 0;display:grid;gap:8px;align-content:start}
.steps4 li+li{padding-left:20px;border-left:1px solid var(--grey)}
.dark .steps4 li+li{border-color:var(--line-d)}
.steps4 b{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green-ink)}
.dark .steps4 b{color:var(--green)}
.steps4 span{font:700 19px/1.2 var(--f-display)}
.steps4 p{font-size:14px;color:var(--mute);max-width:30ch}
.dark .steps4 p{color:var(--mute-d)}
.band{background:var(--ink);color:var(--white);border-radius:var(--r-lg);padding:clamp(28px,4vw,48px);display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;position:relative;overflow:hidden}
.band::after{content:"";position:absolute;right:-60px;bottom:-80px;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle,rgba(35,191,37,.22),transparent 70%);pointer-events:none}
.band h2{font:700 clamp(26px,3vw,40px)/1.1 var(--f-display);letter-spacing:-.02em;max-width:22ch}
.band p{color:#cdd2cf;max-width:56ch;margin-top:8px}
.band .acts{display:flex;gap:12px;flex-wrap:wrap;position:relative;z-index:1}
@media (max-width:1000px){.ab-stats{grid-template-columns:1fr 1fr;row-gap:18px}.ab-stat:nth-child(3){border-left:0;padding-left:0}.abnav .abnav-cta{display:none}.steps4{grid-template-columns:1fr 1fr;row-gap:20px}.steps4 li:nth-child(3){border-left:0;padding-left:0}}
@media (max-width:860px){.split{grid-template-columns:1fr}.split.flip .split-ph{order:0}}
@media (max-width:620px){.steps4{grid-template-columns:1fr}.steps4 li{border-left:0!important;padding-left:0!important}.abnav{top:56px}}
'''

COMMON_JS = r'''
/* ---------- Inner page ---------- */
if(typeof selectInd!=='function')window.selectInd=function(){}; /* industries panel lives on the homepage */
/* fade-in on scroll (the homepage's version sits in a block inner pages leave out) */
{const rv=$$('.rv');
  const rio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  rv.forEach(el=>{const r=el.getBoundingClientRect();if(r.top<innerHeight)el.classList.add('in');else rio.observe(el)});
  setTimeout(()=>rv.forEach(el=>el.classList.add('in')),6000);}
/* section bar: highlight the section on screen, keep the active link in view */
{const nav=document.getElementById('abNav');if(nav){
  const links=[...nav.querySelectorAll('a[href^="#"]:not(.abnav-cta)')],secs=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
  let curA=null;const setOn=id=>{links.forEach(a=>{const on=a.getAttribute('href')==='#'+id;a.classList.toggle('on',on);if(on){a.setAttribute('aria-current','true');if(curA!==a){curA=a;const r=nav.querySelector('.abnav-in');r.scrollTo({left:a.offsetLeft-r.clientWidth/2+a.offsetWidth/2,behavior:reduce?'auto':'smooth'})}}else a.removeAttribute('aria-current')})};
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting)setOn(e.target.id)})},{rootMargin:'-45% 0px -50% 0px'});
  secs.forEach(s=>io.observe(s));
  const stuck=new IntersectionObserver(([e])=>nav.classList.toggle('stuck',e.intersectionRatio<1),{threshold:[1],rootMargin:'-65px 0px 0px 0px'});stuck.observe(nav);
}}
/* hero clip: plays once, then dissolves into the photo */
{const v=document.querySelector('.pgh-vid');if(v){const done=()=>v.classList.add('done');
  if(reduce){v.pause();done()}else{v.addEventListener('timeupdate',()=>{if(v.duration&&v.duration-v.currentTime<.5)done()});v.addEventListener('ended',done);v.addEventListener('error',done,true);const p=v.play();if(p&&p.catch)p.catch(done)}}}
'''


def build(fname, title, desc, keep, main, page_css='', page_js='', keep_blocks=(), path=None, extra_ld=()):
    relink = relinker(fname, keep)
    head = SRC[:SRC.index('</style>')]
    path = path or seo.path_for(fname)
    tags = seo.head_tags(path, title, desc, [seo.crumbs_ld(main, seo.url(path)), *extra_ld])
    head = re.sub(r'<!--seo-->.*?<!--/seo-->', lambda m: tags, head, count=1, flags=re.S)
    chrome_top = relink(cut('<!-- ============ UTILITY BAR ============ -->', '<main id="top">'))
    chrome_top = re.sub(r'(<a class="logo"[^>]*href=")[^"]*(")', r'\1index.html\2', chrome_top)
    footer = relink(cut('<!-- ============ FOOTER ============ -->', '<script>\n'))
    finder = relink(cut('<!-- ============ INSTRUMENT FINDER ============ -->', '<!-- ============ WHY ============ -->'))
    filters = cut('<div class="filters" role="group" aria-label="Filter by type" id="filters">', '<div class="eq-right">').rstrip()
    search = re.search(r'<label class="search">.*?</label>', SRC, re.S).group(0)
    # pages without the quote form still carry a hidden copy: the shared form script expects it
    quote_stub = '' if 'id="quote"' in main else relink(cut('<!-- ============ QUOTE ============ -->', '<!-- ============ FINAL CTA ============ -->'))
    stubs = f'<div hidden aria-hidden="true">{filters}{search}<div id="rail"></div><article id="spot"></article><div id="emptyNote"></div><div id="fdHome">{finder}</div>{quote_stub}</div>\n'

    js = SRC[SRC.index('<script>\n') + 9: SRC.rindex('</script>')]

    def drop(a, b):
        nonlocal js
        i = js.index(a)
        j = js.index(b, i)
        js = js[:i] + js[j:]
    drop('/* ---------- Hero slider with visible timer ---------- */', '/* ---------- Equipment carousel + quote list ---------- */')
    drop('/* ---------- Why: sticky image swap ---------- */', '/* ---------- Form: 3-step wizard ---------- */')
    if 'pulse' not in keep_blocks:
        drop('/* ---------- Pulse fleet map (sample data) ---------- */', '/* ---------- Design notes toggle ---------- */')
    js = js.replace("r.setProperty('--proof-h',proofEl.offsetHeight+'px');", "r.setProperty('--proof-h',(proofEl?proofEl.offsetHeight:0)+'px');")
    js = js.replace(f'href="{fname}#', 'href="#')
    js = js.replace('/* ---------- Design notes toggle ---------- */', COMMON_JS + page_js + '\n/* ---------- Design notes toggle ---------- */')

    page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            + head + BASE_CSS + page_css + SEO_CSS + '\n</style>\n</head><body>\n'
            + chrome_top + '<main id="top">\n' + relink(main) + stubs + '</main>\n' + footer
            + '<script>\n' + js + '</script>\n</body></html>\n')
    a = page.index('<main id="top">'); page = seo.img_pass(page, a, page.index('</section>', a))
    open(os.path.join(SITE, fname), 'w', encoding='utf-8').write(page)
    print('wrote', fname, len(page), 'bytes')


def slice_quote(fname, keep):
    return relinker(fname, keep)(cut('<!-- ============ QUOTE ============ -->', '<!-- ============ FINAL CTA ============ -->'))


def slice_fleet(fname, keep):
    return relinker(fname, keep)(cut('<!-- ============ PULSE MAP ============ -->', '<!-- ============ PROCESS ============ -->'))
