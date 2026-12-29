"""Build docs/404.html: the page shown for any address that does not exist. Known old addresses are sent on to their
new page first (a safety net behind the server redirects in launch/).
    python3 -I tools/build_404.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import SITE, build
from redirects import MAP

LINKS = [('equipment.html', 'Equipment rentals', 'Handheld XRF, FT-IR, permeability and more'), ('lab.html', 'Lab services', 'XRD, XRF, TOC, FT-IR and sample prep'),
         ('industries.html', 'Industries', 'How teams like yours use our data'), ('bruker.html', 'Bruker instruments', 'Rent, buy or get support'),
         ('pulse.html', 'Pulse data delivery', 'Field data, checked and delivered'), ('resources.html', 'Resources', 'Guides, spec sheets and tools')]
cards = ''.join(f'<a class="nf-l" href="{u}"><b>{t}</b><span>{d}</span><i aria-hidden="true">→</i></a>' for u, t, d in LINKS)
peaks = 'M0 176 C30 170 40 168 58 168 L70 60 L82 168 C120 160 140 164 158 164 L172 104 L186 164 C230 158 250 162 276 162'
MAIN = f'''<section class="nf gridded" data-note>
  <div class="note"><b>404 page</b>Shown for any address that does not exist. Old rohmtek.com addresses are redirected to their new page before anyone sees this.</div>
  <div class="wrap nf-in">
    <div class="nf-tx">
      <h1><small class="eyebrow">Error 404 · page not found</small> We scanned for that page. <span>Not detected.</span></h1>
      <p class="lede">The address may have changed or been typed differently. Everything on the site is still a click away.</p>
      <div class="nf-ctas"><a class="btn" href="index.html">Back to home <span class="arr">→</span></a><a class="btn ghost" href="index.html#quote">Ask a specialist</a></div>
      <p class="nf-call">Prefer to talk? Call <a href="tel:+17134856939">713-485-6939</a>.</p>
    </div>
    <div class="nf-art" aria-hidden="true">
      <div class="nf-el"><small>404</small><b>Nf</b><span>Not found</span></div>
      <svg viewBox="0 0 600 200" fill="none"><path class="ax" d="M0 188H600"/><path class="pk" d="{peaks}"/><path class="gap" d="M276 162H452"/><path class="pk" d="M452 162 C470 162 480 160 494 160 L508 84 L522 160 C550 156 580 160 600 160"/><text x="70" y="48">Fe</text><text x="172" y="92">Cu</text><text class="q" x="364" y="146">?</text><text x="508" y="72">Zr</text></svg>
    </div>
  </div>
  <nav class="wrap nf-ls" aria-label="Popular pages">{cards}</nav>
</section>
'''
CSS = r'''
.nf{position:relative;margin-top:-76px;padding:calc(76px + clamp(40px,9vh,104px)) 0 clamp(48px,8vh,88px);background:var(--black);color:var(--white);overflow:hidden}
.nf .wrap{position:relative;z-index:1}
.nf-in{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(32px,5vw,80px);align-items:center}
.nf h1{font:700 clamp(36px,4.6vw,66px)/1.04 var(--f-display);letter-spacing:-.025em;margin:0 0 18px}
.nf h1 small.eyebrow{display:flex;margin:0 0 18px}
.nf h1>span{color:var(--green);display:block}
.nf .lede{color:#cdd2cf;max-width:46ch}
.nf-ctas{display:flex;flex-wrap:wrap;gap:12px;margin:28px 0 18px}
.nf .btn.ghost{color:var(--white);border-color:rgba(255,255,255,.4)}
.nf-call{color:var(--mute-d);font-size:15px;margin:0}.nf-call a{color:var(--white)}
.nf-art{display:grid;gap:22px;justify-items:center}
.nf-el{width:clamp(170px,17vw,230px);aspect-ratio:1;border:2px solid var(--green);border-radius:10px;background:rgba(35,191,37,.1);padding:16px 18px;display:grid;grid-template-rows:auto 1fr auto;box-shadow:0 0 60px rgba(35,191,37,.18)}
.nf-el small{font:500 17px/1 var(--f-mono);color:#bdf0be}
.nf-el b{font:700 clamp(76px,8vw,108px)/1 var(--f-display);letter-spacing:-.04em;align-self:center;justify-self:center}
.nf-el span{font:500 14px/1 var(--f-mono);letter-spacing:.06em;color:#cdd2cf;justify-self:center}
.nf-art svg{width:100%;height:auto;max-width:520px}
.nf-art .ax{stroke:rgba(255,255,255,.2)}.nf-art .pk{stroke:var(--green);stroke-width:2.5;stroke-linejoin:round}
.nf-art .gap{stroke:rgba(255,255,255,.45);stroke-width:2;stroke-dasharray:4 7}
.nf-art text{fill:#cdd2cf;font:500 15px var(--f-mono);text-anchor:middle}.nf-art .q{font-size:26px;fill:#fff}
.nf-ls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:clamp(36px,7vh,72px)}
.nf-l{position:relative;display:grid;gap:6px;padding:18px 48px 18px 20px;border:1px solid var(--line-d);border-radius:var(--r-lg);background:rgba(255,255,255,.03);text-decoration:none;color:var(--white);transition:border-color .2s,background .2s}
.nf-l b{font:700 18px/1.2 var(--f-display)}.nf-l span{font-size:14px;color:var(--mute-d)}.nf-l i{position:absolute;right:18px;top:50%;transform:translateY(-50%);font-style:normal;color:var(--green)}
.nf-l:hover,.nf-l:focus-visible{border-color:var(--green);background:rgba(35,191,37,.08);outline:none}
@media (max-width:860px){.nf-in{grid-template-columns:minmax(0,1fr)}.nf-art{grid-template-columns:auto minmax(0,1fr);align-items:center;gap:16px}.nf-el{width:124px;padding:10px 12px}.nf-el b{font-size:54px}.nf-el span{font-size:11px}.nf-ls{grid-template-columns:minmax(0,1fr)}}
'''
F = '404.html'
build(F, 'Page Not Found | RohmTek', 'That page could not be found. Browse RohmTek equipment rentals, lab services and resources, or call 713-485-6939.', [], MAIN, CSS)
p = os.path.join(SITE, F); s = open(p, encoding='utf-8').read()
s = re.sub(r'<link rel="canonical"[^>]*>\n', '', s, count=1)
if '<meta name="robots"' not in s:
    s = s.replace('<!--seo-->\n', '<!--seo-->\n<meta name="robots" content="noindex">\n', 1)
# Served for any missing address at any depth, so links and images need the site root, not the current folder.
go = {o.strip('/'): n for o, n, *_ in MAP}
boot = ('<script>(function(){var p=location.pathname,m=p.match(/^\\/rohmtek\\//i),b=m?m[0]:"/";if(/404(\\.html)?$/.test(p))return;'
        'var G=' + json.dumps(go, separators=(',', ':')) + ',k=p.slice(b.length).replace(/^\\/+|\\/+$/g,"").toLowerCase();'
        'if(G[k]){location.replace(b+G[k].slice(1));return}'
        'document.write(\'<base href="\'+b+\'">\')})()</script>\n')
s = s.replace('<!--seo-->', boot + '<!--seo-->', 1)
s = s.replace('href="#quote"', 'href="index.html#quote"').replace('href="#top"', 'href="index.html"')
open(p, 'w', encoding='utf-8').write(s)
