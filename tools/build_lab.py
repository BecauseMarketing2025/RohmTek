"""Build docs/lab.html (Laboratory Services). Copy from rohmtek.com/lab-service.
    python3 -I tools/build_lab.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import build, hero, section_bar, slice_quote

F = 'lab.html'
KEEP = ['methods', 'xrd', 'elemental', 'toc', 'ftir', 'physical', 'micro', 'prep', 'expertise', 'process', 'lab-faq', 'quote']

DISC = [
    ('Elemental analysis', 'elemental', ['ED-XRF', 'WD-XRF', 'ICP-OES', 'ICP-MS', 'CHNS/O']),
    ('Crystallography & mineralogy', 'xrd', ['XRD', 'FT-IR', 'Clay ID & quantification']),
    ('Organic analysis', 'toc', ['Total carbon (TC)', 'TOC', 'Pyrolysis']),
    ('Physical properties', 'physical', ['Permeability', 'Porosity', 'Hardness', 'Particle size (PSA)', 'Bulk density']),
    ('Petrography & microscopy', 'micro', ['Core description', 'Thin sections', 'SEM']),
]
disc_html = ''.join(
    f'<a class="disc rv d{min(i,3)}" href="#{a}"><span class="disc-n">0{i+1}</span><h3>{t}</h3><div class="chips">{"".join(f"<span>{c}</span>" for c in cs)}</div><span class="disc-go">Explore <span aria-hidden="true">→</span></span></a>'
    for i, (t, a, cs) in enumerate(DISC))


def split(id_, cls, img, alt, tag, eyebrow, h2, body, extra='', flip=False, inset=None):
    ins = f'<img class="split-inset" src="{inset[0]}" alt="{inset[1]}" loading="lazy">' if inset else ''
    return f'''<section class="sec {cls}" id="{id_}" data-note>
  <div class="wrap split{' flip' if flip else ''}">
    <div class="split-ph rv"><img src="{img}" alt="{alt}" loading="lazy">{ins}<span class="tag">{tag}</span></div>
    <div class="split-tx rv d1"><span class="eyebrow">{eyebrow}</span><h2 class="h2">{h2}</h2>{body}{extra}</div>
  </div>
</section>
'''


XRD = f'''<section class="sec dark gridded" id="xrd" data-note>
  <div class="note"><b>XRD laboratory</b>All copy and the Reynolds Cup ranking from rohmtek.com/lab-service.</div>
  <div class="wrap split">
    <div class="split-ph rv"><img src="img/xrd-d8-06.jpg" alt="Detector on a Bruker D8 X-ray diffractometer" loading="lazy"><span class="tag">XRD · Bruker D8</span></div>
    <div class="split-tx rv d1"><span class="eyebrow">Globally recognized XRD laboratory</span><h2 class="h2">Crystallography, with a focus on complex clays.</h2>
      <p>RohmTek’s XRD laboratory and expert team are commercially and academically recognized for crystallographic characterization, with a focus on complex clays and amorphous materials. XRD identifies crystalline and amorphous phases, determines specimen purity and quantifies multi-phase mixtures.</p>
      <div class="award"><b>Reynolds Cup 2024</b><span>Top 10 globally in clays, and a Top 3 commercial lab.</span></div>
      <span class="chip-k">Research-grade instrumentation</span>
      <div class="chips"><span>Bruker D8 Advance</span><span>Bruker D8 Endeavor</span><span>Advanced sample preparation laboratory</span></div>
    </div>
  </div>
  <div class="wrap xrd-two">
    <article class="rv"><h3>Full service clay speciation</h3><p>Multi-step sample preparation methods to isolate, characterize and quantify clays and other amorphous materials.</p></article>
    <article class="rv d1"><h3>Produced materials</h3><p>From geological specimens and ores to metals, thin films, construction materials and chemical compounds, characterized by crystalline structure and composition.</p></article>
  </div>
  <div class="wrap xrd-gal" aria-label="Inside the XRD lab">
    <figure class="rv"><img src="img/xrd-d8-10.jpg" alt="Inside a Bruker D8 diffractometer, X-ray tube and detector lit around the sample stage" loading="lazy"><figcaption>Bruker D8</figcaption></figure>
    <figure class="rv d1"><img src="img/xrd-d8-loaded-sample-05.jpg" alt="Hand placing a powder sample holder onto the D8 sample stage" loading="lazy"><figcaption>Loading a sample</figcaption></figure>
    <figure class="rv d2"><img src="img/xrd-d2-loaded-sample-04.jpg" alt="Analyst holding a prepared sample holder at the open diffractometer" loading="lazy"><figcaption>Prepared mount</figcaption></figure>
    <figure class="rv d3"><img src="img/xrd-clay-prep-01.jpg" alt="Clay sample tubes in a rack beside a dispersion probe" loading="lazy"><figcaption>Clay separation</figcaption></figure>
  </div>
</section>
'''

ELEM = split('elemental', 'ab-white', 'img/xrf-pressed-pellet-01.jpg', 'Pressing a pellet for XRF analysis', 'Elemental', 'Down to the atom',
             'Elemental analysis for fluids, powders and solids.',
             '<p>We determine elemental assemblages and concentrations in fluids, powders and solid materials including rock, ore, metals and other inorganic materials.</p>',
             '<div class="modes"><div><b>Commercially focused</b><p>Automated processes reduce the cost per analysis and turnaround time for programs on a budget.</p></div><div><b>Research grade</b><p>Specialized and custom calibrations and methods for high-end datasets when precision and accuracy matter.</p></div></div>'
             '<span class="chip-k">Range of services</span><div class="chips"><span>pXRF</span><span>ED-XRF</span><span>ICP-MS</span><span>ICP-OES</span><span>CHNS/O</span><span>Ion chromatography</span><span>Combustion elemental analysis</span></div>')
TOC = split('toc', 'light', 'img/toc-loading.jpg', 'A ceramic crucible being loaded into the LECO carbon analyzer under its ring light', 'Carbon · Pyrolysis', 'Industry standard carbon analysis',
            'Carbon content, and thermal maturity.',
            '<p>Trusted analysis that supports confident interpretation of carbon content and composition, using a LECO C744 Carbon Analyzer in house. Programmed pyrolysis on the Wildcat HAWK assesses hydrocarbon potential and thermal maturity.</p>',
            '<div class="two-col"><div><span class="chip-k">LECO C744</span><ul class="bul"><li>Total organic carbon (TOC)</li><li>Total inorganic carbon (TIC)</li><li>Total carbon (TC)</li></ul></div>'
            '<div><span class="chip-k">HAWK programmed pyrolysis</span><ul class="bul"><li>Volatile hydrocarbons (S1, δS1, δS2)</li><li>Remaining generative potential (S2)</li><li>Thermal maturity (Tmax)</li></ul></div></div>', flip=True, inset=('img/toc-leco-crucible.jpg', 'The crucible glowing as the sample combusts'))
FTIR = split('ftir', 'ab-white', 'img/ftir-demo-10.jpg', 'Benchtop FT-IR spectrometer', 'FT-IR', 'Quality',
             'Accurate FT-IR for quality assurance.',
             '<p>Fourier transform infrared spectroscopy identifies chemical compounds for quality assurance, quantification and verification of raw materials across industrial applications.</p>'
             '<p>Our R&amp;D team develops custom FT-IR libraries for material identification, complementing inorganic and organic techniques for faster, more reproducible datasets.</p>')
PHYS = split('physical', 'light', 'img/wip-rhob-tech.jpg', 'Lab technician holding sample jars over a water bath during a bulk density measurement', 'Physical properties', 'When chemistry alone is not enough',
             'Physical property analysis.',
             '<p>From particle size and permeability and porosity to hardness and density, we measure how materials behave, not just what they are made of.</p>',
             '<div class="chips"><span>Permeability &amp; porosity</span><span>Hardness</span><span>Particle size analysis (PSA)</span><span>Bulk density</span><span>Capillary suction time</span></div>', flip=True)
MICRO = split('micro', 'ab-white', 'img/microscope-demo-4.jpg', 'Geologist examining cuttings under a microscope', 'Microscopy', 'See beyond data',
              'Microscopy and petrographic analysis.',
              '<p>Experts, specialized scopes and scanning electron microscope services for visual inspection and chemical analysis: from photography and visual documentation to thin-section analysis and SEM with energy-dispersive X-ray spectroscopy and elemental mapping.</p>'
              '<p>Our analysts go beyond the image, describing and integrating it with your other datasets to answer your questions.</p>',
              '<div class="chips"><span>Core description</span><span>Thin section analysis</span><span>SEM-EDS &amp; elemental mapping</span><span>Photography &amp; documentation</span></div>')
PREP = split('prep', 'light', 'img/sieve-and-split-2.jpg', 'Technician sieving a sample onto a scale', 'Sample preparation', 'Clean starting conditions',
             'Every analysis starts with the prep.',
             '<p>Your materials are prepped with care so every analysis begins with clean, consistent starting conditions, from sieving and splitting to grinding and pelletizing.</p><p><a class="txt-link" href="guide-sample-preparation.html">Read the guide: why sample preparation decides the quality of your data →</a></p>',
             '<div class="chips"><span>Sieving</span><span>Splitting</span><span>Grinding</span><span>Pelletizing</span></div>', flip=True)

EXPERT = '''<section class="sec dark gridded" id="expertise" data-note>
  <div class="note"><b>Interpretation &amp; expertise</b>From rohmtek.com/lab-service: expert interpretation, consulting, project management and repository sample discovery.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Lab expertise, on demand</span><h2 class="h2 rv d1">Real solutions, not just data.</h2></div><p class="lede rv d2">Raw data, full interpretation or both. Most interpretation is completed within 3 to 10 business days, depending on the project.</p></div>
    <div class="ex3">
      <div class="ex rv"><span class="ex-n">01</span><h3>Expert interpretation</h3><p>Experienced analysts apply advanced methodologies, with detailed reporting on methods, findings and conclusions, and integrated results across tests.</p></div>
      <div class="ex rv d1"><span class="ex-n">02</span><h3>Consulting &amp; advisory</h3><p>For teams who need expert guidance on interpreting data and making informed decisions.</p><ul class="bul"><li>Data interpretation</li><li>Scientific advising</li><li>Decision-making support</li></ul></div>
      <div class="ex rv d2"><span class="ex-n">03</span><h3>Project development &amp; management</h3><p>End-to-end support for analytical programs: we design and manage your lab workflows and coordinate services across RohmTek.</p><ul class="bul"><li>Program design</li><li>Workflow coordination</li><li>Full oversight</li></ul></div>
      <div class="ex rv d3"><span class="ex-n">04</span><h3>Repository sample discovery</h3><p>For researchers seeking archived or hard-to-find samples: we find, retrieve and analyze them, on site or remotely.</p><ul class="bul"><li>Repository sourcing</li><li>Sample access</li><li>On-site analysis</li></ul></div>
    </div>
  </div>
</section>
'''

PROCESS = '''<section class="sec ab-white" id="process" data-note>
  <div class="note"><b>How it works</b>A simple four-step summary of the lab request process; confirm shipping and chain-of-custody details with RohmTek.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">How it works</span><h2 class="h2 rv d1">From your samples to defensible data.</h2></div></div>
    <ol class="steps4 rv">
      <li><b>01</b><span>Tell us the project</span><p>Your samples, objectives and schedule. We help you choose the right service.</p></li>
      <li><b>02</b><span>Confirm the plan</span><p>A specialist confirms methods, deliverables and turnaround.</p></li>
      <li><b>03</b><span>Send samples</span><p>Ship to our Houston lab. We work with clients globally; international shipping fees may apply.</p></li>
      <li><b>04</b><span>Get results</span><p>Raw data, full interpretation or both, with a real person to call if something goes wrong.</p></li>
    </ol>
  </div>
</section>
'''

QA = [
    ('What service should I choose?', 'Get in touch and we’ll work with you to chart a course aligned with your objectives and schedule, and help you find the service that fits your requirements.'),
    ('How long does interpretation take?', 'It depends on the complexity of the project, but most interpretation work is completed within 3 to 10 business days.'),
    ('How do I send my samples?', 'Start a lab request and our team will confirm the methods and send shipping instructions. Contact us anytime with questions.'),
    ('Do you work internationally?', 'Yes, we work with clients globally. International shipping fees may apply, and we’re equipped to handle logistics for international projects.'),
    ('What if something goes wrong?', 'You’re not on your own. Reach out and you’ll get a real person who understands the work and can help quickly. If an issue can’t be solved on the spot, we move fast to give you a clear next step.'),
]
faq_html = ''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in QA)
FAQ = f'''<section class="sec light" id="lab-faq" data-note>
  <div class="note"><b>Lab FAQ</b>Answers from rohmtek.com/lab-service.</div>
  <div class="wrap faq-wrap">
    <div><span class="eyebrow rv">FAQ</span><h2 class="h2 rv d1">Lab service questions.</h2><p class="lede rv d2">Still not sure? Call <a href="tel:+17134856939">713-485-6939</a> and talk to a lab specialist.</p></div>
    <div class="qa">{faq_html}</div>
  </div>
</section>
'''

MAIN = (hero('Laboratory Services', 'Laboratory services',
             'Send us samples. Get back <span>data you can defend.</span>',
             'Whether you need raw data fast or in-depth interpretation for high-stakes projects, RohmTek delivers lab services built on speed, accuracy and expertise, from elemental to mineralogical, organic to petrophysical.',
             '<a class="btn" href="#quote">Send samples <span class="arr">→</span></a><a class="btn ghost" href="#methods">Explore methods</a>',
             'img/xrd-d8-11.jpg',
             stats=[('TOP 10', 'Reynolds Cup 2024, globally ranked in clays'), ('3–10', 'Business days for most interpretation work'),
                    ('D8', 'Bruker D8 Advance and D8 Endeavor XRD'), ('HOU', 'Commercial lab in Houston, Texas')], pos='65% 40%')
        + section_bar([('methods', 'Methods'), ('xrd', 'XRD'), ('elemental', 'Elemental'), ('toc', 'Carbon & pyrolysis'), ('ftir', 'FT-IR'),
                       ('physical', 'Physical'), ('micro', 'Microscopy'), ('prep', 'Sample prep'), ('expertise', 'Expertise'), ('process', 'How it works'), ('lab-faq', 'FAQ')],
                      ('quote', 'Send samples'))
        + f'''<section class="sec ab-white" id="methods" data-note>
  <div class="note"><b>Methods overview</b>The five disciplines and techniques listed on rohmtek.com/lab-service. Each card jumps to its section.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Explore our lab services</span><h2 class="h2 rv d1">From elemental to petrophysical.</h2></div><p class="lede rv d2">High-quality lab results across a wide range of disciplines, with project management on every program.</p></div>
    <div class="discs">{disc_html}</div>
  </div>
</section>
''' + XRD + ELEM + TOC + FTIR + PHYS + MICRO + PREP + EXPERT + PROCESS + FAQ + slice_quote(F, KEEP))

CSS = r'''
.xrd-gal{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:12px;margin-top:28px}
.xrd-gal figure{position:relative;margin:0;border-radius:var(--r-lg);overflow:hidden;aspect-ratio:3/4;background:#000}
.xrd-gal figure:first-child{aspect-ratio:auto}
.xrd-gal img{width:100%;height:100%;object-fit:cover;display:block}
.xrd-gal figcaption{position:absolute;left:10px;bottom:10px;font:500 10px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;background:rgba(0,0,0,.72);color:#fff;padding:6px 8px;border-radius:3px}
@media (max-width:860px){.xrd-gal{grid-template-columns:1fr 1fr}.xrd-gal figure:first-child{grid-column:1/-1;aspect-ratio:16/10}}
.split-ph img.split-inset{position:absolute;right:14px;bottom:14px;width:26%;height:auto;aspect-ratio:2/3;object-fit:cover;border-radius:var(--r);border:3px solid var(--white);box-shadow:0 14px 30px rgba(0,0,0,.35)}
#physical .split-ph img{object-position:60% 50%}
/* ================= Lab page ================= */
.ab-white{background:var(--white)}
.discs{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.disc{display:grid;gap:12px;align-content:start;text-decoration:none;color:var(--ink);border:1px solid var(--grey);border-radius:var(--r-lg);padding:22px 20px;background:var(--paper);transition:border-color .3s,transform .3s var(--ease),box-shadow .3s}
.disc:hover{border-color:var(--ink);transform:translateY(-3px);box-shadow:0 18px 40px rgba(0,0,0,.07)}
.disc-n{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green-ink)}
.disc h3{font:700 19px/1.2 var(--f-display)}
.disc .chips span{font-size:12px;padding:6px 9px}
.disc-go{font:600 13px/1 var(--f-body);color:var(--green-ink);margin-top:auto}
.award{display:flex;gap:14px;align-items:center;border:1px solid var(--green);border-radius:var(--r-lg);padding:14px 16px;background:rgba(35,191,37,.08)}
.award b{font:700 16px/1.2 var(--f-display);color:var(--green);white-space:nowrap}
.award span{font-size:14px;color:#cdd2cf}
.xrd-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:clamp(28px,5vh,48px)}
.xrd-two article{border:1px solid var(--line-d);border-radius:var(--r-lg);padding:22px 24px;background:rgba(255,255,255,.03)}
.xrd-two h3{font:700 19px/1.2 var(--f-display);margin-bottom:8px}
.xrd-two p{color:var(--mute-d);font-size:15px}
.modes{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.modes div{border:1px solid var(--grey);border-radius:var(--r);padding:14px 16px;background:var(--paper)}
.modes b{font:700 15px/1.2 var(--f-display)}
.modes p{font-size:13.5px;color:var(--mute);margin-top:6px}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.two-col .chip-k{display:block;margin-bottom:10px}
.ex3{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.ex{border:1px solid var(--line-d);border-radius:var(--r-lg);padding:24px 22px;background:rgba(255,255,255,.03);display:grid;gap:12px;align-content:start}
.ex-n{font:500 12px/1 var(--f-mono);letter-spacing:.1em;color:var(--green)}
.ex h3{font:700 19px/1.2 var(--f-display)}
.ex p{color:var(--mute-d);font-size:14.5px}
.ex .bul li{font-size:14px;color:#dfe3e1}
.faq-wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(28px,5vw,72px);align-items:start}
.faq-wrap .lede a{color:var(--green-ink)}
@media (max-width:1100px){.discs{grid-template-columns:repeat(3,1fr)}.ex3{grid-template-columns:1fr 1fr}}
@media (max-width:860px){.xrd-two,.faq-wrap{grid-template-columns:1fr}.discs{grid-template-columns:1fr 1fr}}
@media (max-width:620px){.discs,.ex3,.modes,.two-col{grid-template-columns:1fr}.award{flex-direction:column;align-items:flex-start}}
'''

build(F, 'Laboratory Services: XRD, XRF, TOC & FT-IR | RohmTek', 'Elemental, mineralogical, organic and petrophysical lab services from RohmTek’s Houston lab: XRD, XRF, TOC, pyrolysis, FT-IR, microscopy and expert interpretation.',
      KEEP, MAIN, CSS)
