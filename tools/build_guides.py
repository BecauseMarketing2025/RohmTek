"""Build the long-form guide pages linked from the Resources library.
    python3 -I tools/build_guides.py
Content lives in guides_content.py. Each page: hero with photo, key takeaways, sticky contents with
scroll-spy, numbered sections, FAQ (FAQPage schema), references, the shared sign-off, related guides.
"""
import os, re, sys, json, subprocess, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import build, SITE, slice_quote
import seo
from guides_content import GUIDES, UPDATED, UPDATED_ISO

BY = {g['slug']: g for g in GUIDES}

# make sure every image used has real dimensions recorded (CLS + img_pass)
def ensure_dims(srcs):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img_dims.json')
    d = json.load(open(p)); changed = False
    for s in srcs:
        if s in d:
            continue
        out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', os.path.join(SITE, s)], capture_output=True, text=True).stdout
        w = int(re.search(r'pixelWidth: (\d+)', out).group(1)); h = int(re.search(r'pixelHeight: (\d+)', out).group(1))
        d[s] = [w, h]; seo.DIMS[s] = [w, h]; changed = True
    if changed:
        json.dump(d, open(p, 'w'), indent=0)


SIGNOFF = '''<aside class="ar-sign rv" aria-label="About RohmTek">
  <img src="img/rt-helmet.jpg" alt="RohmTek hard hat with Do More decal" loading="lazy">
  <div>
    <span class="eyebrow">From the RohmTek team</span>
    <p class="ar-sign-h">Questions about your samples or instruments? Talk to someone who does this every day.</p>
    <p>RohmTek rents analytical instruments, runs lab services from Houston, Texas, and supports field projects, so you get data you can defend. As a Certified Bruker Distributor, we also help you buy and support Bruker instruments.</p>
    <div class="ar-sign-acts"><a class="btn" href="#quote">Ask a specialist <span class="arr">→</span></a><a class="btn ghost" href="tel:+17134856939">Call 713-485-6939</a><a class="btn ghost" href="mailto:info@rohmtek.com">info@rohmtek.com</a></div>
    <p class="ar-sign-by"><b>The RohmTek Team</b> · Houston, Texas · Do More.</p>
  </div>
</aside>'''


def words(g):
    t = ' '.join([g['lede']] + g['takeaways'] + [s[2] for s in g['sections']] + [q + ' ' + a for q, a in g['faq']])
    return len(re.sub('<[^>]+>', ' ', t).split())


def page(g):
    secs = g['sections']
    n = len(secs)
    toc = ''.join(f'<a href="#{i}"><span>{k+1:02d}</span>{t}</a>' for k, (i, t, _) in enumerate(secs)) + '<a href="#faq"><span>FAQ</span>Common questions</a>'
    body = ''.join(f'<section class="ar-sec rv" id="{i}"><span class="ar-n">{k+1:02d}</span><h2>{t}</h2>{h}</section>' for k, (i, t, h) in enumerate(secs))
    faq = ''.join(f'<details class="ar-q"><summary><span>{q}</span><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q, a in g['faq'])
    refs = ''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}<span class="sr-only"> (opens in a new tab)</span></a></li>' for t, u in g['refs'])
    rel = ''
    for s in g['related']:
        r = BY[s]
        rel += f'<a class="ar-rel" href="{s}"><div class="ar-rel-ph"><img src="{r["img"]}" alt="" loading="lazy"></div><div><span class="eyebrow">Guide · {r["topic"]}</span><b>{r["h1"]}</b><span class="txt-link">Read the guide →</span></div></a>'
    rel += '<a class="ar-rel ar-rel-lib" href="resources.html#library"><div class="ar-rel-ph"><img src="img/starsteer-2.jpg" alt="" loading="lazy"></div><div><span class="eyebrow">Resource library</span><b>Specs, tools, videos and quick answers</b><span class="txt-link">Browse all resources →</span></div></a>'
    keep = [x[0] for x in secs] + ['faq']
    mins = max(1, round(words(g) / 220))
    keys = ''.join(f'<li>{t}</li>' for t in g['takeaways'])
    main = f'''<div class="lg-progress" aria-hidden="true"><i id="lgBar"></i></div>
<section class="arh" data-note>
  <div class="note"><b>Guide · {g["topic"]}</b>Long-form article. RohmTek statements repeat what the site already says (rental FAQ, instrument pages, lab page); general technical points are cited under References. Review before launch.</div>
  <div class="wrap arh-grid">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="resources.html">Resources</a><span aria-hidden="true">/</span><span aria-current="page">Guide</span></nav>
      <span class="eyebrow">Guide · {g["topic"]}</span>
      <h1>{g["h1"]}</h1>
      <p class="lede">{g["lede"]}</p>
      <div class="lg-meta"><span><b>Updated</b><time datetime="{UPDATED_ISO}">{UPDATED}</time></span><span><b>Reading time</b>{mins} min</span><span><b>By</b>The RohmTek Team</span></div>
    </div>
    <figure class="arh-ph"><img src="{g["img"]}" alt="{g["img_alt"]}" fetchpriority="high"></figure>
  </div>
</section>
<div class="sec lg-wrap">
  <div class="wrap lg-grid">
    <aside class="lg-toc" aria-label="On this page"><small>On this page</small>{toc}
      <div class="lg-other"><small>Need help now?</small><a href="#quote">Ask a specialist <span aria-hidden="true">→</span></a><a href="equipment.html#finder">Instrument finder <span aria-hidden="true">→</span></a></div></aside>
    <article class="lg-doc ar-doc">
      <div class="ar-keys rv"><h2>Key takeaways</h2><ul>{keys}</ul></div>
      {body}
      <section class="ar-sec rv" id="faq"><span class="ar-n">FAQ</span><h2>Common questions</h2><div class="ar-faq">{faq}</div></section>
      <section class="ar-refs rv" aria-labelledby="refs-h"><h2 id="refs-h">References</h2><ol>{refs}</ol>
        <p>RohmTek details in this guide come from our <a href="equipment.html#faq">rental FAQ</a>, <a href="equipment.html">instrument pages</a> and <a href="lab.html">lab services</a> page. Specifications are as published by the manufacturers.</p></section>
      {SIGNOFF}
    </article>
  </div>
</div>
<section class="sec ar-more" aria-labelledby="more-h"><div class="wrap"><div class="sec-head"><span class="eyebrow">Keep reading</span><h2 id="more-h">More from the RohmTek resource library</h2></div><div class="ar-rels">{rel}</div></div></section>
''' + slice_quote(g['slug'], keep)
    url = seo.url('/' + g['slug'])
    article = {'@type': 'Article', 'headline': g['h1'][0].upper() + g['h1'][1:], 'description': seo.trim_desc(g['desc']),
               'image': [seo.url('/' + g['img'])], 'datePublished': UPDATED_ISO, 'dateModified': UPDATED_ISO,
               'author': {'@type': 'Organization', 'name': 'RohmTek', '@id': seo.SITE_URL + '/#org'},
               'publisher': {'@id': seo.SITE_URL + '/#org'}, 'mainEntityOfPage': url, 'keywords': g['keywords'],
               'wordCount': words(g), 'inLanguage': 'en-US'}
    faq_ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]}
    keep = keep + ['quote']
    build(g['slug'], g['seo_title'] + ' | RohmTek', g['desc'], keep, main, CSS, JS, extra_ld=[seo.ld(article), seo.ld(faq_ld)])
    # article-specific social tags
    p = os.path.join(SITE, g['slug']); s = open(p, encoding='utf-8').read()
    w, h = seo.DIMS[g['img']]
    s = s.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="article"><meta property="article:published_time" content="{UPDATED_ISO}">', 1)
    s = re.sub(r'(<meta property="og:image" content=")[^"]+(">)<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
               lambda m: f'{m.group(1)}{seo.url("/" + g["img"])}{m.group(2)}<meta property="og:image:width" content="{w}"><meta property="og:image:height" content="{h}">', s, count=1)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]+', lambda m: m.group(1) + seo.url('/' + g['img']), s, count=1)
    open(p, 'w', encoding='utf-8').write(s)
    print('  ', g['slug'], words(g), 'words')


from build_legal import JS as LG_JS, CSS as LG_CSS  # noqa: E402  (legal page shell: progress bar + scroll-spy)
JS = LG_JS.replace("document.querySelectorAll('.lg-sec')", "document.querySelectorAll('.ar-sec')").replace("'.lg-sec'", "'.ar-sec'")

CSS = LG_CSS + r'''
/* ================= Guides (long-form articles) ================= */
.arh{position:relative;margin-top:-76px;padding:calc(76px + clamp(40px,7vh,80px)) 0 clamp(40px,7vh,72px);background:var(--black);color:var(--white);overflow:hidden;isolation:isolate}
.arh::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 80% at 85% 10%,rgba(35,191,37,.16),transparent 60%)}
.arh-grid{display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(28px,5vw,72px);align-items:center}
.arh h1{font:700 clamp(36px,4.6vw,64px)/1.03 var(--f-display);letter-spacing:-.03em;margin:14px 0 16px;text-wrap:balance}
.arh .lede{color:#cdd2cf;max-width:56ch;font-size:clamp(17px,1.4vw,19px);line-height:1.55}
.arh-ph{margin:0;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:4/3.4;border:1px solid var(--line-d)}
.arh-ph img{width:100%;height:100%;object-fit:cover;display:block}
.ar-doc{max-width:780px;min-width:0;grid-template-columns:minmax(0,1fr)}
.lg-grid>*{min-width:0}
.ar-keys{background:var(--paper);border:1px solid var(--grey);border-left:4px solid var(--green);border-radius:var(--r-lg);padding:clamp(20px,2.6vw,30px)}
.ar-keys h2{font:700 22px/1.2 var(--f-display);margin:0 0 12px}
.ar-keys ul{margin:0;padding-left:20px;display:grid;gap:8px}
.ar-keys li{font-size:16.5px;line-height:1.55;color:#2c3230}
.ar-keys li::marker{color:var(--green)}
.ar-sec{position:relative;padding:clamp(24px,4vh,36px) 0;border-top:1px solid var(--grey)}
.ar-n{display:inline-block;font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green-ink);margin-bottom:12px;padding:6px 9px;border:1px solid var(--grey);border-radius:99px;transition:background .3s,border-color .3s,color .3s}
.ar-sec.cur .ar-n{background:var(--green);border-color:var(--green);color:#04140a}
.ar-sec h2{font:700 clamp(26px,2.6vw,36px)/1.12 var(--f-display);letter-spacing:-.02em;margin-bottom:16px;text-wrap:balance}
.ar-sec h3{font:700 20px/1.25 var(--f-display);margin:26px 0 12px}
.ar-sec p{font-size:17.5px;line-height:1.75;color:#3c4240;margin:0 0 16px;max-width:70ch}
.ar-sec ul{margin:4px 0 18px;padding-left:22px;display:grid;gap:10px}
.ar-sec ul li{font-size:17px;line-height:1.65;color:#3c4240;padding-left:4px}
.ar-sec ul li::marker{color:var(--green)}
.ar-sec b{color:var(--ink)}
.ar-sec a,.ar-refs a,.ar-keys a{color:var(--green-ink);text-underline-offset:3px}
.ar-check{list-style:none;counter-reset:ck;margin:6px 0 18px;padding:0;display:grid;gap:8px}
.ar-check li{counter-increment:ck;position:relative;padding:12px 16px 12px 52px;background:var(--paper);border:1px solid var(--grey);border-radius:var(--r);font-size:16px;line-height:1.5}
.ar-check li::before{content:counter(ck,decimal-leading-zero);position:absolute;left:14px;top:12px;font:500 12px/1.9 var(--f-mono);color:var(--green-ink)}
.ar-fig{margin:22px 0 24px}
.ar-fig img{width:100%;height:auto;max-height:440px;object-fit:cover;border-radius:var(--r-lg);display:block}
.ar-fig figcaption{font-size:14px;color:var(--mute);margin-top:10px;padding-left:12px;border-left:2px solid var(--green)}
.ar-call{background:var(--ink);color:#dfe3e1;border-radius:var(--r-lg);padding:18px 22px;margin:20px 0}
.ar-call b{display:block;font:500 11px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--green);margin-bottom:8px}
.ar-call p{color:#dfe3e1;margin:0;font-size:16.5px;line-height:1.6}
.ar-tbl{overflow-x:auto;margin:18px 0 20px;border:1px solid var(--grey);border-radius:var(--r-lg)}
.ar-tbl:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.ar-tbl table{width:100%;border-collapse:collapse;min-width:560px;font-size:15px;line-height:1.45}
.ar-tbl th,.ar-tbl td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--grey);vertical-align:top}
.ar-tbl thead th{background:var(--ink);color:var(--white);font:500 11px/1.3 var(--f-mono);letter-spacing:.1em;text-transform:uppercase}
.ar-tbl tbody th{font-weight:600;color:var(--ink);background:var(--paper)}
.ar-tbl tbody tr:last-child>*{border-bottom:0}
.ar-faq{display:grid;gap:10px}
.ar-q{border:1px solid var(--grey);border-radius:var(--r-lg);background:var(--white)}
.ar-q summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:16px 18px;font:600 17px/1.35 var(--f-body)}
.ar-q summary::-webkit-details-marker{display:none}
.ar-q summary i{flex:none;width:28px;height:28px;border-radius:50%;border:1px solid var(--grey);position:relative}
.ar-q summary i::before,.ar-q summary i::after{content:"";position:absolute;left:50%;top:50%;width:11px;height:1.6px;background:var(--ink);transform:translate(-50%,-50%);transition:transform .25s}
.ar-q summary i::after{transform:translate(-50%,-50%) rotate(90deg)}
.ar-q[open] summary i::after{transform:translate(-50%,-50%) rotate(0)}
.ar-q[open]{border-color:var(--green)}
.ar-q p{padding:0 18px 16px;margin:0;font-size:16.5px}
.ar-refs{padding:clamp(20px,3vh,28px) 0;border-top:1px solid var(--grey)}
.ar-refs h2{font:700 20px/1.2 var(--f-display);margin-bottom:12px}
.ar-refs ol{margin:0 0 14px;padding-left:22px;display:grid;gap:8px;font-size:15px;line-height:1.5}
.ar-refs p{font-size:14.5px;color:var(--mute);line-height:1.6}
.ar-sign{display:grid;grid-template-columns:150px 1fr;gap:clamp(18px,3vw,30px);align-items:start;background:var(--ink);color:var(--white);border-radius:var(--r-lg);padding:clamp(22px,3vw,34px);margin-top:12px;border-top:4px solid var(--green)}
.ar-sign img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:var(--r)}
.ar-sign .eyebrow{color:var(--green)}
.ar-sign-h{font:700 clamp(20px,2vw,25px)/1.25 var(--f-display);margin:10px 0 10px;color:var(--white)}
.ar-sign p{color:#cdd2cf;font-size:16px;line-height:1.6;margin:0 0 14px}
.ar-sign-acts{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:16px}
.ar-sign .btn.ghost{color:var(--white);border-color:var(--line-d)}
.ar-sign-by{font-size:14px!important;margin:0!important;padding-top:14px;border-top:1px solid var(--line-d)}
.ar-sign-by b{color:var(--white)}
.ar-more{background:var(--paper)}
.ar-rels{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.ar-rel{display:grid;grid-template-rows:auto 1fr;background:var(--white);border:1px solid var(--grey);border-radius:var(--r-lg);overflow:hidden;text-decoration:none;color:var(--ink);transition:transform .3s var(--ease),box-shadow .3s,border-color .3s}
.ar-rel:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(0,0,0,.1);border-color:var(--green)}
.ar-rel-ph{aspect-ratio:16/10;overflow:hidden}
.ar-rel-ph img{width:100%;height:100%;object-fit:cover;display:block}
.ar-rel>div:last-child{padding:18px 20px;display:grid;gap:8px;align-content:start}
.ar-rel b{font:700 19px/1.25 var(--f-display)}
.ar-rel-lib{background:var(--ink);color:var(--white);border-color:var(--ink)}
.ar-rel-lib .ar-rel-ph img{object-position:55% 38%}
.ar-rel-lib .eyebrow,.ar-rel-lib .txt-link{color:var(--green)}
@media (max-width:900px){.arh-grid{grid-template-columns:1fr}.arh-ph{aspect-ratio:16/10}.ar-rels{grid-template-columns:1fr}}
@media (max-width:560px){.ar-sec p,.ar-sec ul li{font-size:16.5px}.ar-sign{grid-template-columns:1fr}.ar-sign img{width:84px}.ar-q summary{font-size:16px}}
'''

if __name__ == '__main__':
    imgs = set()
    for g in GUIDES:
        imgs.add(g['img'])
        imgs.update(re.findall(r'src="(img/[^"]+)"', ''.join(s[2] for s in g['sections'])))
    imgs.add('img/rt-helmet.jpg')
    ensure_dims(sorted(imgs))
    for g in GUIDES:
        page(g)
