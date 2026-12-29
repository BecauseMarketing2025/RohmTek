"""Build privacy-policy.html and terms-of-use.html with RohmTek's current copy (rohmtek.com, last updated
10 April 2024), restyled: sticky contents with scroll-spy, reading progress, numbered sections.
    python3 -I tools/build_legal.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import build

UPDATED = '10 April 2024'
PRIVACY = [
    ('introduction', 'Introduction', [
        ('p', 'This Privacy Policy explains how RohmTek (“Company,” “we,” “us,” or “our”) collects, uses, and protects your personal information when you visit <a href="index.html">https://rohmtek.com</a> (the “Website”).'),
        ('p', 'We are committed to protecting your privacy and ensuring transparency in how we handle your data.'),
        ('p', 'This Privacy Policy describes:'),
        ('ul', ['The types of information we collect', 'How we collect and use that information', 'How we protect and store your data', 'When and why we may share your information'])]),
    ('scope', 'Scope of This Policy', [
        ('p', 'This Privacy Policy applies to information collected:'),
        ('ul', ['On this Website', 'Through email, text, and electronic communications between you and the Website',
                'When you interact with our ads or services on third-party websites that link to this Policy']),
        ('p', 'However, this Policy does not apply to:'),
        ('ul', ['Information collected offline or through other channels not linked to this Website', 'Third-party websites, services, or applications not controlled by RohmTek'])]),
    ('agreement', 'Your Agreement', [
        ('p', 'By using this Website, you agree to the terms of this Privacy Policy. If you do not agree, you should not use the Website.'),
        ('p', 'We may update this Policy from time to time. Continued use of the Website after changes are posted means you accept those updates.'),
        ('p', 'We encourage you to review this page regularly to stay informed.')]),
    ('children', 'Children’s Privacy (Under Age 13)', [
        ('p', 'Our Website is not intended for children under 13 years of age.'),
        ('p', 'We do not knowingly collect personal information from children under 13. If we discover that such data has been collected without verified parental consent, we will delete it promptly.'),
        ('p', 'If you believe we may have collected information from a child under 13, please contact us at <a href="mailto:info@rohmtek.com">info@rohmtek.com</a>.')]),
]
TERMS = [
    ('acceptance', 'Acceptance of Terms of Use', [
        ('p', 'These Terms of Use are entered into by and between you and RohmTek (“Company,” “we,” “us,” or “our”).'),
        ('p', 'These Terms, together with any documents they expressly incorporate by reference (collectively, the “Terms of Use”), govern your access to and use of <a href="index.html">https://rohmtek.com</a> (the “Website”), including all content, features, and services offered on or through the Website.'),
        ('p', 'Please read these Terms of Use carefully before using the Website.'),
        ('p', 'By accessing or using the Website, you agree to be bound by these Terms of Use and our <a href="privacy-policy.html">Privacy Policy</a>. If you do not agree, you must not use the Website.')]),
]


def body(blocks):
    h = ''
    for kind, v in blocks:
        h += f'<p>{v}</p>' if kind == 'p' else '<ul>' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
    return h


def page(fname, title, h1, intro, sections, other, note):
    ids = [s[0] for s in sections]
    toc = ''.join(f'<a href="#{i}"><span>0{n+1}</span>{t}</a>' for n, (i, t, _) in enumerate(sections))
    secs = ''.join(f'<section class="lg-sec rv" id="{i}"><span class="lg-n">0{n+1}</span><h2>{t}</h2>{body(b)}</section>' for n, (i, t, b) in enumerate(sections))
    words = sum(len(' '.join(x if isinstance(x, str) else ' '.join(x) for _, x in b).split()) for _, _, b in sections)
    mins = max(1, round(words / 220))
    main = f'''<div class="lg-progress" aria-hidden="true"><i id="lgBar"></i></div>
<section class="lgh" data-note>
  <div class="note"><b>Legal · {h1}</b>{note}</div>
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{h1}</span></nav>
    <span class="eyebrow">Legal</span>
    <h1>{h1}</h1>
    <p class="lede">{intro}</p>
    <div class="lg-meta"><span><b>Last updated</b>{UPDATED}</span><span><b>Sections</b>{len(sections)}</span><span><b>Reading time</b>{mins} min</span></div>
  </div>
</section>
<div class="sec lg-wrap">
  <div class="wrap lg-grid">
    <aside class="lg-toc" aria-label="On this page"><small>On this page</small>{toc}
      <div class="lg-other"><small>Also see</small><a href="{other[0]}">{other[1]} <span aria-hidden="true">→</span></a></div></aside>
    <article class="lg-doc">{secs}
      <div class="lg-contact rv"><div><h3>Questions about this policy?</h3><p>Contact RohmTek at <a href="mailto:info@rohmtek.com">info@rohmtek.com</a> or <a href="tel:+17134856939">713-485-6939</a>.</p></div><a class="btn" href="mailto:info@rohmtek.com">Email us <span class="arr">→</span></a></div>
    </article>
  </div>
</div>
'''
    build(fname, f'{title} | RohmTek', {'privacy-policy.html': 'How RohmTek collects, uses and protects personal information when you visit our website or contact us about rentals and lab services.', 'terms-of-use.html': 'The terms that govern your access to and use of the RohmTek website, including our analytical equipment rental and lab service pages.'}[fname], ids, main, CSS, JS)


JS = r'''
/* ---------- Legal page: reading progress + contents scroll-spy ---------- */
{const bar=document.getElementById('lgBar'),doc=document.querySelector('.lg-doc');
  if(bar&&doc){let raf=0;const upd=()=>{raf=0;const r=doc.getBoundingClientRect(),h=r.height-innerHeight*.6;bar.style.transform=`scaleX(${Math.min(1,Math.max(0,-r.top/Math.max(1,h)))})`};
    addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});upd()}
  const links=[...document.querySelectorAll('.lg-toc a[href^="#"]')];
  if(links.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>{const on=a.getAttribute('href')==='#'+e.target.id;a.classList.toggle('on',on);on?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});document.querySelectorAll('.lg-sec').forEach(s=>s.classList.toggle('cur',s===e.target))}}),{rootMargin:'-35% 0px -55% 0px'});
    document.querySelectorAll('.lg-sec').forEach(s=>io.observe(s))}}
'''

CSS = r'''
/* ================= Legal pages ================= */
.lg-progress{position:fixed;left:0;right:0;top:0;height:3px;z-index:70;pointer-events:none}
.lg-progress i{display:block;height:100%;background:var(--green);transform-origin:0 50%;transform:scaleX(0);box-shadow:0 0 12px rgba(35,191,37,.6)}
.lgh{position:relative;margin-top:-76px;padding:calc(76px + clamp(48px,9vh,100px)) 0 clamp(40px,7vh,72px);background:var(--black);color:var(--white);overflow:hidden;isolation:isolate}
.lgh::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 80% at 85% 10%,rgba(35,191,37,.16),transparent 60%),linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px,linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px) max(24px,calc((100vw - var(--wrap))/2 + 24px)) 0/72px 72px}
.lgh h1{font:700 clamp(44px,6vw,88px)/1 var(--f-display);letter-spacing:-.03em;margin:14px 0 16px}
.lgh .lede{color:#cdd2cf;max-width:58ch}
.lg-meta{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.lg-meta span{display:grid;gap:6px;border:1px solid var(--line-d);border-radius:var(--r-lg);padding:12px 16px;font:600 15px/1 var(--f-body);background:rgba(255,255,255,.03)}
.lg-meta b{font:500 10.5px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--green);font-weight:500}
.lg-wrap{background:var(--white)}
.lg-grid{display:grid;grid-template-columns:260px 1fr;gap:clamp(32px,6vw,96px);align-items:start}
.lg-toc{position:sticky;top:96px;display:grid;gap:2px}
.lg-toc small{font:500 11px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin:0 0 10px}
.lg-toc a{display:flex;gap:12px;align-items:baseline;text-decoration:none;color:var(--mute);font:600 14.5px/1.35 var(--f-body);padding:10px 12px;border-left:2px solid var(--grey);transition:color .2s,border-color .2s,background .2s}
.lg-toc a span{font:500 11px/1 var(--f-mono);color:var(--mute);transition:color .2s}
.lg-toc a:hover{color:var(--ink);background:var(--paper)}
.lg-toc a.on{color:var(--ink);border-left-color:var(--green);background:var(--paper)}
.lg-toc a.on span{color:var(--green-ink)}
.lg-other{margin-top:22px;padding-top:18px;border-top:1px solid var(--grey);display:grid}
.lg-other a{border:0;padding:6px 0;color:var(--green-ink)}
.lg-doc{display:grid;gap:clamp(16px,3vh,28px);max-width:760px}
.lg-sec{position:relative;padding:clamp(24px,4vh,36px) 0 clamp(24px,4vh,36px) 0;border-top:1px solid var(--grey)}
.lg-sec:first-child{border-top:0;padding-top:0}
.lg-n{display:inline-block;font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green-ink);margin-bottom:12px;padding:6px 9px;border:1px solid var(--grey);border-radius:99px;transition:background .3s,border-color .3s,color .3s}
.lg-sec.cur .lg-n{background:var(--green);border-color:var(--green);color:#04140a}
.lg-sec h2{font:700 clamp(26px,2.6vw,36px)/1.1 var(--f-display);letter-spacing:-.02em;margin-bottom:16px}
.lg-sec p{font-size:17px;line-height:1.7;color:#3c4240;margin:0 0 14px;max-width:68ch}
.lg-sec ul{list-style:none;margin:4px 0 18px;padding:0;display:grid;gap:10px}
.lg-sec li{position:relative;padding:12px 16px 12px 40px;background:var(--paper);border:1px solid var(--grey);border-radius:var(--r);font-size:16px;line-height:1.5}
.lg-sec li::before{content:"";position:absolute;left:16px;top:19px;width:8px;height:8px;border-radius:50%;background:var(--green)}
.lg-sec a,.lg-contact p a{color:var(--green-ink)}
.lg-contact{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;background:var(--ink);color:var(--white);border-radius:var(--r-lg);padding:clamp(24px,3vw,36px);margin-top:12px}
.lg-contact h3{font:700 22px/1.2 var(--f-display)}
.lg-contact p{color:#cdd2cf;margin-top:6px}
.lg-contact p a{color:var(--green)}
@media (max-width:900px){.lg-grid{grid-template-columns:1fr}.lg-toc{position:static;display:flex;flex-wrap:wrap;gap:6px}.lg-toc small{width:100%;margin-bottom:2px}.lg-toc a{border-left:0;border:1px solid var(--grey);border-radius:99px;padding:8px 12px}.lg-toc a.on{border-color:var(--ink)}.lg-other{width:100%;margin-top:6px;padding-top:10px}.lg-other a{border:0;padding:4px 0}}
@media (max-width:560px){.lg-sec p{font-size:16px}}
'''

if __name__ == '__main__':
    page('privacy-policy.html', 'Privacy Policy', 'Privacy Policy',
         'How RohmTek collects, uses and protects your personal information when you visit our website.',
         PRIVACY, ('terms-of-use.html', 'Terms of Use'),
         'Copy as published on rohmtek.com/privacy-policy (last updated 10 April 2024), restyled. The current policy does not yet describe what data is collected or how it is used, shared and stored; have counsel review before launch.')
    page('terms-of-use.html', 'Terms of Use', 'Terms of Use',
         'The terms that govern your access to and use of the RohmTek website.',
         TERMS, ('privacy-policy.html', 'Privacy Policy'),
         'Copy as published on rohmtek.com/terms-of-use (last updated 10 April 2024), restyled. The live page contains only the acceptance clause; its [PRIVACY POLICY URL] placeholder now links to the privacy page. Have counsel supply the full terms before launch.')
