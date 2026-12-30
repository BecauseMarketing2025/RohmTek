"""Build docs/about.html (About RohmTek) from the homepage's shared parts.

Covers every item in the Company menu: About, Team & Credentials, Case Studies, Resources, FAQ, Contact.
Copy is drawn from rohmtek.com (About, Lab Services, Industries) and the supplied bios; anything not
published there is a bracketed placeholder.
Re-run after changing index.html:
    python3 -I tools/build_about.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import seo

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'docs')
src = seo.home_source(SITE)


def cut(a, b, s=src):
    i = s.index(a)
    j = s.index(b, i)
    return s[i:j]


KEEP = {'top', 'story', 'name', 'journey', 'team', 'cases', 'events', 'resources', 'faq', 'quote'}


def relink(html):
    html = html.replace('href="about.html#', 'href="#').replace('href="about.html"', 'href="#top"')
    html = re.sub(r'href="#([\w-]+)"', lambda m: m.group(0) if m.group(1) in KEEP else f'href="index.html#{m.group(1)}"', html)
    return html


head = src[:src.index('</style>')]

chrome_top = relink(cut('<!-- ============ UTILITY BAR ============ -->', '<main id="top">'))
chrome_top = re.sub(r'(<a class="logo"[^>]*href=")[^"]*(")', r'\1index.html\2', chrome_top)
resources = relink(cut('<section class="sec light" id="resources" data-note>', '<section class="sec" id="faq" data-note>'))
faq = relink(cut('<section class="sec" id="faq" data-note>', '<!-- ============ QUOTE ============ -->'))
quote = relink(cut('<!-- ============ QUOTE ============ -->', '<!-- ============ FINAL CTA ============ -->'))
footer = relink(cut('<!-- ============ FOOTER ============ -->', '<script>\n'))
finder = relink(cut('<!-- ============ INSTRUMENT FINDER ============ -->', '<!-- ============ WHY ============ -->'))
filters = cut('<div class="filters" role="group" aria-label="Filter by type" id="filters">', '<div class="eq-right">').rstrip()
search = re.search(r'<label class="search">.*?</label>', src, re.S).group(0)
bio_dlg = cut('<dialog class="eqd bio" id="bioDlg"', '<div class="creds rv">').strip()
mark = '<svg class="mk" aria-hidden="true"><use href="#rt-mark"/></svg>'

# ---------- script: the homepage's shared blocks ----------
js = src[src.index('<script>\n') + 9: src.rindex('</script>')]


def drop(a, b):
    global js
    i = js.index(a)
    j = js.index(b, i)
    js = js[:i] + js[j:]


drop('/* ---------- Hero slider with visible timer ---------- */', '/* ---------- Equipment carousel + quote list ---------- */')
drop('/* ---------- Why: sticky image swap ---------- */', '/* ---------- Form: 3-step wizard ---------- */')
drop('/* ---------- Pulse fleet map (sample data) ---------- */', '/* ---------- Design notes toggle ---------- */')
js = js.replace("r.setProperty('--proof-h',proofEl.offsetHeight+'px');", "r.setProperty('--proof-h',(proofEl?proofEl.offsetHeight:0)+'px');")
js = js.replace('href="about.html#', 'href="#').replace('href=\\"about.html#', 'href=\\"#')

PAGE_JS = r'''
/* ---------- About page ---------- */
function selectInd(){} /* industries live on the homepage */
/* fade-in on scroll (the homepage's version sits in a block this page leaves out) */
{const rv=$$('.rv');
  const rio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  rv.forEach(el=>{const r=el.getBoundingClientRect();if(r.top<innerHeight)el.classList.add('in');else rio.observe(el)});
  setTimeout(()=>rv.forEach(el=>el.classList.add('in')),6000);}
/* in-page navigation: highlight the section on screen, keep the active link in view */
{const nav=document.getElementById('abNav');if(nav){
  const links=[...nav.querySelectorAll('a[href^="#"]')],secs=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
  let curA=null;const setOn=id=>{links.forEach(a=>{const on=a.getAttribute('href')==='#'+id;a.classList.toggle('on',on);if(on){a.setAttribute('aria-current','true');if(curA!==a){curA=a;const r=nav.querySelector('.abnav-in');r.scrollTo({left:a.offsetLeft-r.clientWidth/2+a.offsetWidth/2,behavior:reduce?'auto':'smooth'})}}else a.removeAttribute('aria-current')})};
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting)setOn(e.target.id)})},{rootMargin:'-45% 0px -50% 0px'});
  secs.forEach(s=>io.observe(s));
  const stuck=new IntersectionObserver(([e])=>nav.classList.toggle('stuck',e.intersectionRatio<1),{threshold:[1],rootMargin:'-65px 0px 0px 0px'});stuck.observe(nav);
}}
'''
js = js.replace('/* ---------- Design notes toggle ---------- */', PAGE_JS + '\n/* ---------- Design notes toggle ---------- */')

# ---------- content ----------
VALUES = [
    ('Results should be defensible', 'Fast is great, but only if it’s right. Our equipment and services are built to deliver data that holds up to scrutiny.'),
    ('Access matters', 'Scientific progress shouldn’t stall waiting for hard-to-find tools or complex procurement. We make analytical tools easier to rent, ship and use.'),
    ('Partnership over transactions', 'We don’t just drop off a tool and disappear. We help you design workflows, troubleshoot problems and deliver meaningful results.'),
]
JOURNEY = [
    ('Why we started', 'RohmTek was founded by scientists and analysts who saw a gap: too many organizations were stuck without the right tools to move their projects forward. We decided to enable clients to generate their own data with fit-for-purpose tools.'),
    ('Our expertise', 'Deep roots in sample repository science and geological fieldwork, including the Core Research Center at the Bureau of Economic Geology at UT Austin. The founding team has built geochemical characterization labs across continents.'),
    ('Growth and reach', 'What began as a niche consultancy has grown into a trusted lab and rental partner serving government agencies, research labs, energy companies and environmental consultants across the country.'),
    ('Our name', 'RohmTek is named for its portable analytical technologies, “Roam-Tech”, employing the ohm (the SI unit of resistance) with a nod to a founding team that left big-brand legacy labs to build something new.'),
    ('Where we operate', 'From the wellsite to the scrap yard, the university lab to the museum, and aerospace programs to energy development, with a state-of-the-art laboratory in Houston.'),
]
STATS = [
    ('TOP 10', 'Reynolds Cup 2024, globally ranked in clays'),
    ('TOP 3', 'Commercial lab in the Reynolds Cup 2024'),
    ('3rd', 'Company built by the same core founding team'),
    ('09', 'Industries served, from energy to art'),
]
TEAM = [
    dict(img='img/nathan-ganser.jpg', spec='Geoscience', name='Nathan Ganser', title='CEO &amp; Co-founder', note='Forbes 30 Under 30 · Energy', bio='nathan'),
    dict(img='img/milly-wright-2026.jpg', spec='Chemostratigraphy', name='Milly Wright', title='Co-founder &amp; Commercial Director', note='20+ yrs in inorganic geochemistry', bio='milly'),
    dict(img='img/austin-morrell.jpg', spec='Geochemistry', name='Austin Morrell', title='Co-founder &amp; Technical Director', note='Technical lead since 2022', bio='austin'),
    dict(img='img/michael-nieto.jpg', spec='Core &amp; lab operations', name='Michael Nieto', title='Co-founder &amp; Director of Operations', note='15 yrs in geoscience &amp; lab work', bio='michael'),
    dict(img='img/jarred-garza.jpg', spec='Finance &amp; administration', name='Jarred Garza', title='Co-founder &amp; Director of Administration', note='10+ yrs in energy', bio='jarred'),
    dict(img='img/edward-yao-2026.jpg', spec='Lab &amp; project delivery', name='Edward Yao', title='Director of Project Management', note='XRF · XRD · organic geochemistry', bio='edward'),
    dict(img='img/giovanni-zanoni-2026.jpg', spec='X-ray diffraction', name='Giovanni Zanoni', title='Sr. Technical Advisor &amp; XRD Analyst', note='600+ projects · 6,000 samples', bio='giovanni'),
]
SCI = []  # science team: add dict(img, spec, name, title, focus) entries to bring the section back
CREDS = ['Reynolds Cup 2024 · Top 10 in clays', 'Past President · Gulf Coast Section SEPM', 'Forbes 30 Under 30 · Energy (2016)', '[Accreditations / memberships]']
CASES = [
    ('img/ind-battery-web.jpg', 'Battery manufacturing', 'Black mass recycling QA/QC', 'Verifying purity and checking for contaminants so recycled material meets strict battery specs.', 'Tracer 5g · Alpha II FT-IR'),
    ('img/ind-semiconductor-web.jpg', 'Semiconductor', 'Incoming materials validation', 'Non-destructive, trace-element checks on incoming materials for quality and compliance.', 'Niton XL3t · S1 Titan'),
    ('img/ind-art-web.jpg', 'Art & archaeology', 'Provenance and geographic lineage', 'Non-destructive elemental analysis that helps museums and researchers verify authenticity and origin.', 'Tracer 5g'),
    ('img/ind-oil-gas-web.jpg', 'Oil & gas', 'Cuttings and core, wellsite to lab', 'Elemental and mineralogical data to support geosteering, formation evaluation and completions.', 'Tracer 5g · S1 Titan · TinyPerm3'),
]


def team_card(t, i):
    if t['img']:
        ph = (f'<img src="{t["img"]}" alt="" loading="lazy">' if 'placeholder' in t['img'] else f'<img src="{t["img"]}" alt="{t["name"]}, {t["title"]}" loading="lazy">')
    else:
        ph = '<div class="tm-ph" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" cy="8.5" r="4"/><path d="M4 21c1.2-4.2 4.3-6.3 8-6.3s6.8 2.1 8 6.3"/></svg><span>Photo to come</span></div>'
    btn = (f'<button class="pc-open" type="button" data-bio="{t["bio"]}" aria-label="Read {t["name"]}’s bio"><span>Read bio</span></button>' if t['bio'] else '')
    note = f'<em>{t["note"]}</em>' if t['note'] else ''
    cls = 'tm-card' + (' tm-phimg' if 'placeholder' in t['img'] else '') + (' live pc-bio' if t['bio'] else '') + (' tm-empty' if not t['img'] else '')
    return (f'<figure class="{cls} rv d{i % 3}">{ph}<figcaption><small>{t["spec"]}</small><b>{t["name"]}</b>'
            f'<span>{t["title"]}</span>{note}</figcaption>{btn}</figure>')


values_html = ''.join(f'<article class="ab-val rv d{i}"><span class="ab-n">0{i+1}</span><h3>{t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(VALUES))
journey_html = ''.join(f'<li class="rv d{min(i,3)}"><span class="jn">0{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(JOURNEY))
stats_html = ''.join(f'<div class="ab-stat"><b>{n}</b><span>{l}</span></div>' for n, l in STATS)
team_html = ''.join(team_card(t, i) for i, t in enumerate(TEAM))
def sci_card(t, i):
    ph = 'placeholder' in t['img']
    img = f'<img src="{t["img"]}" alt="" loading="lazy">' if ph else f'<img src="{t["img"]}" alt="{t["name"]}, {t["title"]}" loading="lazy">'
    return (f'<figure class="tm-mini{" tm-mini-ph" if ph else ""} rv d{i % 4}"><div class="tm-mini-ph-wrap">{img}</div><figcaption><small>{t["spec"]}</small>'
            f'<b>{t["name"]}</b><span>{t["title"]}</span><em>{t["focus"]}</em></figcaption></figure>')
rest_html = ''.join(sci_card(t, i) for i, t in enumerate(SCI))
sci_block = (f'<h3 class="tm-sub rv">Science team</h3>\n    <div class="tm-grid tm-rest">{rest_html}</div>' if SCI else '')
creds_html = ''.join(f'<span class="{"cr-ph" if c.startswith("[") else ""}">{c}</span>' for c in CREDS)
f0 = CASES[0]
# no finished case studies yet: once one is ready, turn its card back into a link and drop SOON
SOON = '<div class="soon-ov"><span>Coming soon</span></div>'
cases_html = (f'<div class="case-feat soon-card rv"><div class="ph"><img src="{f0[0]}" alt="" loading="lazy"></div>'
              f'<div class="case-tx"><small>{f0[1]}</small><h3>{f0[2]}</h3><p>{f0[3]}</p><span class="case-eq">{f0[4]}</span>'
              f'</div>{SOON}</div><div class="case-side">'
              + ''.join(f'<div class="case-sm soon-card rv d{i+1}"><div class="ph"><img src="{c[0]}" alt="" loading="lazy"></div>'
                        f'<div class="case-tx"><small>{c[1]}</small><h3>{c[2]}</h3><p>{c[3]}</p><span class="case-eq">{c[4]}</span></div>{SOON}</div>'
                        for i, c in enumerate(CASES[1:])) + '</div>')


# ---------- upcoming events (placeholders until RohmTek supplies the calendar) ----------
EV_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
EV_CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
EVENTS = [('[MMM]', '[DD]', '[Conference]', '[Event name]', '[City, ST]', '[Venue]', '[Booth #]'),
          ('[MMM]', '[DD]', '[Trade show]', '[Event name]', '[City, ST]', '[Venue]', '[Booth #]'),
          ('[MMM]', '[DD]', '[Symposium]', '[Event name]', '[City, ST]', '[Venue]', '[Booth #]'),
          ('[MMM]', '[DD]', '[Workshop]', '[Event name]', '[City, ST]', '[Venue]', '[Booth #]')]
events_html = ''.join(
    f'<article class="ev rv d{i % 4}"><div class="ev-date"><span>{m}</span><b>{d}</b><i>[YYYY]</i></div>'
    f'<div class="ev-tx"><span class="ev-type">{t}</span><h3>{n}</h3>'
    f'<p class="ev-meta">{EV_PIN}{c} · {v}</p><p class="ev-meta">{EV_CAL}[Dates] · {bo}</p>'
    f'<a class="ev-go" href="#quote">Book a meeting <span aria-hidden="true">→</span></a></div></article>'
    for i, (m, d, t, n, c, v, bo) in enumerate(EVENTS))

NAV = [('story', 'Our story'), ('name', 'Our name'), ('journey', 'Journey'), ('team', 'Team & credentials'), ('cases', 'Case studies'), ('events', 'Events'),
       ('resources', 'Resources'), ('faq', 'FAQ'), ('quote', 'Contact')]
nav_html = ''.join(f'<a href="#{i}">{t}</a>' for i, t in NAV)

MAIN = f'''<main id="top">
<!-- ============ ABOUT HERO ============ -->
<section class="abh" data-note>
  <div class="note"><b>About · hero</b>Copy from rohmtek.com/about-us. The sticky bar under the hero jumps to every item in the Company menu.</div>
  <div class="abh-bg" aria-hidden="true"><img src="img/rt-helmet.jpg" alt=""></div>
  <div class="wrap abh-in">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">About RohmTek</span></nav>
    <h1><small class="eyebrow">About RohmTek</small> Scientists, technologists and <span>field-tested</span> problem solvers.</h1>
    <p class="lede">Trusted by clients, researchers, contractors and institutions when results matter most. We make data generation easy, and make sure it holds up.</p>
    <div class="abh-ctas"><a class="btn" href="#team">Meet the team <span class="arr">→</span></a><a class="btn ghost" href="#quote">Talk to a specialist</a></div>
    <div class="ab-stats">{stats_html}</div>
  </div>
</section>

<nav class="abnav" id="abNav" aria-label="About RohmTek sections"><div class="wrap abnav-in">{nav_html}<a class="abnav-cta" href="#quote">Request a quote <span aria-hidden="true">→</span></a></div></nav>

<!-- ============ STORY ============ -->
<section class="sec ab-story" id="story" data-note>
  <div class="note"><b>Story · mission, team, beliefs, Do More</b>All copy from rohmtek.com/about-us.</div>
  <div class="wrap">
    <div class="ab-intro">
      <div><span class="eyebrow rv">Our mission</span><h2 class="h2 rv d1">We exist to make data generation easy.</h2></div>
      <div class="ab-intro-r rv d2"><p class="lede">We put the power to produce high-quality data in our clients’ hands, and make sure it holds up in decision makers’ offices, boardrooms and peer-reviewed journals.</p>
        <p>Our team comes from commercial testing laboratories, academic research institutions and field operations centers, bringing decades of combined experience across geoscience, engineering, materials analysis, logistics and instrument optimization.</p></div>
    </div>
    <div class="ab-vals-head rv"><span class="eyebrow">What we believe</span></div>
    <div class="ab-vals">{values_html}</div>
    <div class="ab-domore rv">
      <div class="ab-dm-k"><span class="eyebrow">A common culture</span><b>DO MORE</b></div>
      <div class="ab-dm-t"><p>Our founding team instilled a concept that has permeated RohmTek: the Do More mentality. The strength of the company is our team. We are advocates for our clients and for the analytical techniques we employ, so we never settle for “good enough.”</p>
        <blockquote>“We believe that in every aspect of our business it is our job to ask ‘how can we do more?’”<cite>Nathan Ganser · CEO &amp; Co-founder</cite></blockquote></div>
    </div>
  </div>
</section>

<!-- ============ OUR NAME ============ -->
<section class="sec light ab-name" id="name" data-note>
  <div class="note"><b>Our name · etymology</b>Meaning from the “Our Name” section of rohmtek.com/about-us (Roam-Tech + the ohm, with a nod to the founders). Pronunciation (“Rome”) confirmed by the client.</div>
  <div class="wrap">
    <div class="an-top">
      <div><span class="eyebrow rv">Our name</span><h2 class="h2 rv d1">Say it like <span class="an-hl">“Rome.”</span></h2>
        <p class="an-say rv d2"><b>Rohm·Tek</b><span>/rōm·tek/</span><em>Rhymes with roam. Not “rah-um.”</em></p></div>
      <div class="rv d2"><p class="lede">RohmTek is named for its portable analytical technologies, “Roam-Tech,” employing the ohm: the SI measurement of resistance in physics.</p>
        <p>It is also a nod to the rebellious nature of the founding team, who left big-brand legacy labs to build RohmTek.</p></div>
    </div>
    <div class="an-eq" role="list">
      <div class="an-part rv" role="listitem"><span class="an-n">01</span><b>Roam</b><p>Portable analytical technology that goes where the samples are.</p></div>
      <span class="an-op" aria-hidden="true">+</span>
      <div class="an-part rv d1" role="listitem"><span class="an-n">02</span><b>Ohm <i>Ω</i></b><p>The SI unit of resistance in physics.</p></div>
      <span class="an-op" aria-hidden="true">+</span>
      <div class="an-part rv d2" role="listitem"><span class="an-n">03</span><b>Resistance</b><p>A founding team that left legacy labs to build something of its own.</p></div>
      <span class="an-op" aria-hidden="true">=</span>
      <div class="an-part an-res rv d3" role="listitem"><span class="an-n">Say “Rome-Tek”</span><b>RohmTek</b><p>The right tools, the right data, the right support.</p></div>
    </div>
  </div>
</section>

<!-- ============ JOURNEY ============ -->
<section class="sec dark gridded ab-journey" id="journey" data-note>
  <div class="note"><b>Journey · timeline</b>“From niche to necessity”, from rohmtek.com/about-us.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">The RohmTek journey</span><h2 class="h2 rv d1">From niche to necessity.</h2></div><p class="lede rv d2">The third company built by the same core founding team, with a legacy of building labs and fit-for-purpose tools.</p></div>
    <ol class="jr">{journey_html}</ol>
  </div>
</section>

<!-- ============ TEAM ============ -->
<section class="sec ab-team" id="team" data-note>
  <div class="note"><b>Team &amp; credentials · 7 people</b>Names, titles, bios and headshots are from the client’s Team Bios document (Dec 2026). Nathan Ganser’s bio is the existing one from rohmtek.com. The Science team row is hidden until those names arrive. Credentials still to confirm: [Accreditations / memberships].</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Team &amp; credentials</span><h2 class="h2 rv d1">Scientists who answer the phone.</h2></div><p class="lede rv d2">When you call, you reach someone who has run the instrument and read the spectrum.</p></div>
    <h3 class="tm-sub rv">Leadership</h3>
    <div class="tm-grid tm-lead">{team_html}</div>
{sci_block}
    <div class="tm-creds rv"><span class="cr-l">Credentials</span>{creds_html}</div>
  </div>
  {bio_dlg}
</section>

<!-- ============ CASE STUDIES ============ -->
<section class="sec light ab-cases" id="cases" data-note>
  <div class="note"><b>Case studies</b>Project types are taken from the example projects on rohmtek.com/industries-served. Results, client names and approvals are still needed to turn each into a full case study; until then the cards show “Coming soon” on hover (a badge on touch screens) and do not link anywhere.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Case studies</span><h2 class="h2 rv d1">Problems we help solve.</h2></div><a class="txt-link rv" href="index.html#industries">All industries →</a></div>
    <div class="cases">{cases_html}</div>
  </div>
</section>

<!-- ============ EVENTS ============ -->
<section class="sec dark gridded ab-events" id="events" data-note>
  <div class="note"><b>Upcoming events · placeholders</b>Four placeholder cards for the conferences and trade shows RohmTek is attending. Replace each bracketed field (date, event, city, venue, booth) with the real calendar; past events should drop off. “Book a meeting” opens the request form.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Upcoming events</span><h2 class="h2 rv d1">Meet us <span class="hl-g">on the road.</span></h2></div><p class="lede rv d2">Find RohmTek at the conferences and trade shows below. Stop by the booth, or book time with a specialist before you go.</p></div>
    <div class="evs">{events_html}</div>
    <div class="ev-foot rv"><span>Going to an event we should know about?</span><a class="txt-link" href="#quote">Tell us where you’ll be →</a></div>
  </div>
</section>

{resources}{faq}{quote}
<div hidden aria-hidden="true">{filters}{search}<div id="rail"></div><article id="spot"></article><div id="emptyNote"></div><div id="fdHome">{finder}</div></div>
</main>
'''

PAGE_CSS = r'''
/* ================= About page ================= */
html{scroll-snap-type:none!important}
.sec{min-height:0!important}
.utility,.sec,.final{scroll-snap-align:none!important}
:target{scroll-margin-top:124px}
section[id]{scroll-margin-top:124px}
/* hero */
.abh{position:relative;margin-top:-76px;padding:calc(76px + clamp(40px,8vh,96px)) 0 clamp(32px,5vh,48px);background:var(--black);color:var(--white);overflow:hidden;isolation:isolate}
.abh-bg{position:absolute;inset:0;z-index:-1}
.abh-bg img{width:100%;height:100%;object-fit:cover;object-position:70% 45%}
.abh-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.95) 0,rgba(0,0,0,.8) 45%,rgba(0,0,0,.35) 100%),linear-gradient(0deg,rgba(0,0,0,.92),transparent 50%),linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px,linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px}
.crumbs{display:flex;gap:10px;align-items:center;font:500 12px/1 var(--f-mono);letter-spacing:.08em;color:var(--mute-d);margin-bottom:22px}
.crumbs a{text-decoration:none;color:var(--mute-d)}.crumbs a:hover{color:var(--white)}
.crumbs [aria-current]{color:var(--white)}
.abh h1{font:700 clamp(38px,4.6vw,68px)/1.02 var(--f-display);letter-spacing:-.025em;max-width:19ch;margin:14px 0 18px}
.abh h1 span{color:var(--green)}
.abh .lede{color:#cdd2cf;max-width:54ch}
.abh-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.ab-stats{display:grid;grid-template-columns:repeat(4,1fr);margin-top:clamp(40px,8vh,80px);border-top:1px solid var(--line-d)}
.ab-stat{padding:20px 20px 0 0;display:grid;gap:8px;align-content:start}
.ab-stat+.ab-stat{padding-left:20px;border-left:1px solid var(--line-d)}
.ab-stat b{font:700 clamp(28px,3vw,40px)/1 var(--f-display);letter-spacing:-.02em;color:var(--white)}
.ab-stat:first-child b{color:var(--green)}
.ab-stat span{font-size:13.5px;color:var(--mute-d);max-width:26ch}
/* sticky section nav */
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
/* story */
.ab-story{background:var(--white)}
.ab-name{background:var(--paper)}
.an-top{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,80px);align-items:end}
.an-hl{color:var(--green)}
.an-say{margin-top:20px;display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;font-size:15px}
.an-say b{font:700 20px/1 var(--f-display)}
.an-say span{font:500 14px/1 var(--f-mono);color:var(--ink);background:var(--white);border:1px solid var(--grey);border-radius:999px;padding:6px 10px}
.an-say em{font-style:normal;color:var(--mute)}
.an-eq{margin-top:clamp(36px,6vh,64px);display:grid;grid-template-columns:1fr auto 1fr auto 1fr auto 1.15fr;align-items:stretch;gap:12px}
.an-part{background:var(--white);border:1px solid var(--grey);border-radius:var(--r-lg);padding:24px 22px 26px;display:flex;flex-direction:column;gap:10px}
.an-n{font:500 11px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.an-part b{font:700 26px/1.1 var(--f-display);letter-spacing:-.01em}
.an-part b i{font-style:normal;color:var(--green)}
.an-part p{color:var(--mute);font-size:14.5px;margin:0}
.an-op{align-self:center;font:300 30px/1 var(--f-display);color:var(--green)}
.an-res{background:var(--ink);border-color:var(--ink);color:var(--white)}
.an-res .an-n{color:var(--green)}
.an-res p{color:#c9cfcc}
@media (max-width:1000px){.an-eq{grid-template-columns:1fr 1fr}.an-op{display:none}.an-top{grid-template-columns:1fr}}
@media (max-width:560px){.an-eq{grid-template-columns:1fr}}

.ab-intro{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,80px);align-items:end}
.ab-intro .h2{max-width:14ch}
.ab-intro-r{display:grid;gap:16px}
.ab-intro-r p:not(.lede){color:var(--mute);max-width:58ch}
.ab-vals-head{margin-top:clamp(48px,8vh,88px)}
.ab-vals{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:18px}
.ab-val{position:relative;border:1px solid var(--grey);border-radius:var(--r-lg);padding:28px 26px 30px;background:var(--paper);transition:border-color .3s,transform .3s var(--ease),box-shadow .3s}
.ab-val:hover{border-color:var(--grey-2);transform:translateY(-3px);box-shadow:0 18px 40px rgba(0,0,0,.07)}
.ab-val::before{content:"";position:absolute;left:26px;top:0;width:32px;height:3px;background:var(--green);border-radius:0 0 3px 3px}
.ab-n{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green-ink)}
.ab-val h3{font:700 22px/1.2 var(--f-display);letter-spacing:-.01em;margin:14px 0 10px}
.ab-val p{color:var(--mute);font-size:15px}
.ab-domore{margin-top:clamp(40px,7vh,72px);display:grid;grid-template-columns:auto 1fr;gap:clamp(24px,4vw,64px);align-items:center;background:var(--ink);color:var(--white);border-radius:var(--r-lg);padding:clamp(28px,4vw,48px);position:relative;overflow:hidden}
.ab-domore::after{content:"";position:absolute;right:-60px;bottom:-60px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(35,191,37,.22),transparent 70%);pointer-events:none}
.ab-dm-k{display:grid;gap:10px}
.ab-dm-k b{font:700 clamp(44px,6vw,84px)/.95 var(--f-display);letter-spacing:-.01em;color:var(--green)}
.ab-dm-t{display:grid;gap:18px;position:relative;z-index:1}
.ab-dm-t p{color:#cdd2cf;max-width:62ch}
.ab-dm-t blockquote{margin:0;padding-left:18px;border-left:2px solid var(--green);font:500 clamp(17px,1.5vw,21px)/1.45 var(--f-display)}
.ab-dm-t cite{display:block;margin-top:8px;font:500 12px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;font-style:normal;color:var(--mute-d)}
/* journey */
.ab-journey .sec-head .lede{max-width:46ch}
.jr{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;counter-reset:j}
.jr li{position:relative;border-top:2px solid var(--line-d);padding:26px 4px 0 0;display:grid;gap:10px;align-content:start}
.jr li::before{content:"";position:absolute;left:0;top:-7px;width:12px;height:12px;border-radius:50%;background:var(--ink);border:2px solid var(--green)}
.jr li:first-child{border-top-color:var(--green)}
.jn{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green)}
.jr h3{font:700 19px/1.2 var(--f-display)}
.jr p{font-size:14px;color:var(--mute-d);line-height:1.55}
/* team */
.ab-team{background:var(--white)}
.tm-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.tm-sub{font:500 12px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin:0 0 14px;display:flex;align-items:center;gap:12px}
.tm-sub::after{content:"";flex:1;height:1px;background:var(--grey)}
.tm-grid+.tm-sub{margin-top:clamp(28px,5vh,44px)}
.tm-lead{grid-template-columns:repeat(12,1fr)}
.tm-lead .tm-card{grid-column:span 3;aspect-ratio:4/4.8}
.tm-lead .tm-card:nth-child(-n+3){grid-column:span 4;aspect-ratio:4/4.6}
.tm-card.tm-phimg{background:#1c293c}
.tm-lead .tm-card.tm-phimg{aspect-ratio:auto;display:flex;flex-direction:column;justify-content:space-between}
.tm-phimg::after{display:none}
.tm-card.tm-phimg img{position:relative;inset:auto;height:auto;aspect-ratio:1;flex:none}
.tm-card.tm-phimg figcaption{position:relative;left:auto;right:auto;bottom:auto;padding:0 20px 18px;margin-top:-13%}
.tm-mini-ph .tm-mini-ph-wrap{background:#1c293c}
.tm-mini-ph img{height:auto;aspect-ratio:1}
.tm-lead .tm-card:nth-child(n+4) b{font-size:19px}
.tm-rest{grid-template-columns:repeat(4,1fr);gap:12px}
.tm-mini{margin:0;display:grid;grid-template-columns:84px 1fr;gap:14px;align-items:center;padding:12px;border:1px solid var(--grey);border-radius:var(--r-lg);background:var(--white);transition:border-color .3s,box-shadow .3s}
.tm-mini:hover{border-color:var(--grey-2);box-shadow:0 10px 28px -18px rgba(0,0,0,.35)}
.tm-mini-ph-wrap{aspect-ratio:4/4.6;border-radius:10px;overflow:hidden;background:var(--ink)}
.tm-mini img{width:100%;height:100%;object-fit:cover;object-position:50% 22%;display:block}
.tm-mini figcaption{display:grid;gap:3px;min-width:0}
.tm-mini small{font:500 10.5px/1.3 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--green-ink)}
.tm-mini b{font:700 17px/1.2 var(--f-display);color:var(--ink)}
.tm-mini span{font-size:13px;color:var(--ink)}
.tm-mini em{font-style:normal;font-size:12.5px;line-height:1.4;color:var(--mute)}
.tm-rest .tm-card{aspect-ratio:3/4}
.tm-rest .tm-card b{font-size:16px}
.tm-rest .tm-card span{font-size:12.5px}
.tm-rest .tm-card figcaption{left:14px;right:14px;bottom:14px}
.tm-rest .tm-ph svg{width:44px;height:44px}
.tm-rest .tm-ph{padding-bottom:56px}
.tm-card{margin:0;position:relative;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/4.6;background:var(--ink);color:var(--white);isolation:isolate}
.tm-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 22%;transition:transform .8s var(--ease)}
.tm-card:hover img{transform:scale(1.04)}
.tm-card::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.88) 0,rgba(0,0,0,.08) 55%,transparent);pointer-events:none}
.tm-card figcaption{position:absolute;left:20px;right:20px;bottom:18px;z-index:2;display:grid;gap:5px}
.tm-card small{font:500 11px/1.3 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--green)}
.tm-card b{font:700 22px/1.15 var(--f-display)}
.tm-card span{font-size:14px;color:#cdd2cf}
.tm-card em{font:500 11.5px/1 var(--f-mono);font-style:normal;color:var(--mute-d);margin-top:2px}
.tm-card .pc-open{z-index:3}
.tm-empty{background:linear-gradient(160deg,#1a1d1c,#0b0d0c)}
.tm-ph{position:absolute;inset:0;display:grid;place-items:center;align-content:center;gap:10px;color:#3c4240;padding-bottom:70px}
.tm-ph svg{width:72px;height:72px}
.tm-ph span{font:500 11px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:#4d5451}
.tm-empty::after{background:linear-gradient(0deg,rgba(0,0,0,.6),transparent 50%)}
.tm-empty small,.tm-empty b,.tm-empty span{opacity:.75}
.tm-creds{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:clamp(28px,5vh,44px);padding-top:22px;border-top:1px solid var(--grey)}
.tm-creds .cr-l{font:500 12px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--green-ink);margin-right:6px}
.tm-creds span:not(.cr-l){font:600 13px/1 var(--f-body);color:var(--ink);border:1px solid var(--grey-2);border-radius:99px;padding:9px 13px}
.tm-creds span.cr-ph{font:500 12px/1 var(--f-mono);color:var(--mute);border-style:dashed}
/* case studies */
.cases{display:grid;grid-template-columns:1.1fr 1fr;gap:16px}
.cases a{text-decoration:none;color:inherit}
.case-feat,.case-sm{display:grid;background:var(--white);border:1px solid var(--grey);border-radius:var(--r-lg);overflow:hidden;transition:transform .3s var(--ease),box-shadow .3s,border-color .3s}
.case-feat:hover,.case-sm:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(0,0,0,.08);border-color:var(--grey-2)}
.case-feat{grid-template-rows:1fr auto}
.case-feat .ph{position:relative;aspect-ratio:16/9;min-height:100%;overflow:hidden}.case-feat .ph img{position:absolute;inset:0}
.case-feat img,.case-sm img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease)}
.case-feat:hover img,.case-sm:hover img{transform:scale(1.04)}
.case-tx{padding:22px 24px 24px;display:grid;gap:8px;align-content:start}
.case-tx small{font:500 11px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--green-ink)}
.case-tx h3{font:700 22px/1.2 var(--f-display);letter-spacing:-.01em}
.case-sm .case-tx h3{font-size:18px}
.case-tx p{color:var(--mute);font-size:14.5px}
.case-eq{font:500 12px/1.4 var(--f-mono);color:var(--ink);margin-top:4px}
.case-side{display:grid;gap:16px}
.case-sm{grid-template-columns:160px 1fr}
.case-sm .ph{overflow:hidden}
.case-sm .case-tx{padding:16px 18px}
/* responsive */

/* events strip */
.evs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ev{display:grid;grid-template-rows:auto 1fr;border:1px solid var(--line-d);border-radius:var(--r-lg);overflow:hidden;background:rgba(255,255,255,.03);transition:border-color .3s,background .3s,transform .3s var(--ease)}
.ev:hover{border-color:var(--green);background:rgba(35,191,37,.05);transform:translateY(-3px)}
.ev-date{display:grid;grid-template-columns:auto 1fr;align-items:end;column-gap:12px;padding:18px 20px 16px;border-bottom:1px solid var(--line-d)}
.ev-date span{grid-column:1;font:500 12px/1 var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--green)}
.ev-date b{grid-column:1;font:700 44px/1 var(--f-display);letter-spacing:-.02em;color:var(--white);margin-top:6px}
.ev-date i{grid-column:2;grid-row:1/3;justify-self:end;align-self:start;font:500 11px/1 var(--f-mono);font-style:normal;letter-spacing:.1em;color:var(--mute-d)}
.ev-tx{display:flex;flex-direction:column;gap:9px;padding:18px 20px 20px}
.ev-type{align-self:flex-start;font:500 10.5px/1 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--white);border:1px solid var(--line-d);border-radius:99px;padding:6px 9px}
.ev-tx h3{font:700 20px/1.2 var(--f-display);color:var(--white)}
.ev-meta{display:flex;gap:8px;align-items:center;font-size:13.5px;color:var(--mute-d)}
.ev-meta svg{width:15px;height:15px;flex:none;color:var(--green)}
.ev-go{margin-top:auto;padding-top:10px;border-top:1px solid var(--line-d);color:var(--white);font:600 14px/1 var(--f-body);text-decoration:none;display:flex;justify-content:space-between}
.ev-go:hover{color:var(--green)}
.ev-foot{margin-top:22px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;color:var(--mute-d);font-size:14.5px}
.ev-foot .txt-link{color:var(--white)}
@media (max-width:1000px){.evs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.evs{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin-inline:-16px;padding-inline:16px;scrollbar-width:none}.evs::-webkit-scrollbar{display:none}.ev{flex:0 0 78%;scroll-snap-align:start}}
@media (max-width:1000px){.ab-stats{grid-template-columns:1fr 1fr;row-gap:18px}.ab-stat:nth-child(3){border-left:0;padding-left:0}.jr{grid-template-columns:1fr 1fr 1fr;row-gap:28px}.cases{grid-template-columns:1fr}.abnav .abnav-cta{display:none}}
@media (max-width:1000px){.tm-rest{grid-template-columns:repeat(2,1fr)}}
@media (max-width:860px){.tm-lead .tm-card,.tm-lead .tm-card:nth-child(-n+3){grid-column:auto;aspect-ratio:4/4.8}.tm-lead .tm-card:first-child{grid-column:1/-1;aspect-ratio:4/3.4}.tm-lead .tm-card.tm-phimg{aspect-ratio:auto}.tm-card.tm-phimg figcaption{padding:0 14px 14px}}
@media (max-width:560px){.tm-grid.tm-rest{grid-template-columns:1fr}}
@media (max-width:560px){.tm-lead .tm-card:not(:first-child){aspect-ratio:3/4.7}.tm-lead .tm-card img{object-position:50% 12%}.tm-lead .tm-card em{display:none}.tm-lead .tm-card:nth-child(n+2) b{font-size:17px}.tm-lead .tm-card:nth-child(n+2) span{font-size:12.5px;line-height:1.35}}
@media (max-width:360px){.tm-lead .tm-card:not(:first-child):not(.tm-phimg){aspect-ratio:3/5.6}.tm-lead .tm-card:nth-child(n+2) small{font-size:9.5px;letter-spacing:.02em;overflow-wrap:anywhere}}
@media (max-width:860px){.ab-intro{grid-template-columns:1fr}.ab-vals{grid-template-columns:1fr}.ab-domore{grid-template-columns:1fr}.tm-grid{grid-template-columns:1fr 1fr}.tm-grid:not(.tm-rest) .tm-card:first-child{grid-column:1/-1;aspect-ratio:4/3.4}}
@media (max-width:620px){.jr{grid-template-columns:1fr}.case-sm{grid-template-columns:1fr}.case-sm .ph{aspect-ratio:16/9}.tm-grid{gap:10px}.tm-card b{font-size:18px}.tm-card figcaption{left:14px;right:14px;bottom:14px}.abnav{top:56px}}
'''

head = re.sub(r'<!--seo-->.*?<!--/seo-->', lambda _m: seo.head_tags('/about.html', 'About RohmTek | Scientists Behind the Data', 'Meet RohmTek: scientists, technologists and problem solvers in Houston providing analytical instrument rentals, lab services and data interpretation.', [seo.crumbs_ld(MAIN, seo.url('/about.html'))]), head, count=1, flags=re.S)
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        + head + PAGE_CSS + '\n.abh h1>small.eyebrow{display:flex;margin:-14px 0 14px}\n</style>\n</head><body>\n'
        + chrome_top + MAIN + footer
        + '<script>\n' + js + '</script>\n</body></html>\n')
_a = page.index('<main'); page = seo.img_pass(page, _a, page.index('</section>', _a))
open(os.path.join(SITE, 'about.html'), 'w', encoding='utf-8').write(page)
print('wrote about.html', len(page), 'bytes')
