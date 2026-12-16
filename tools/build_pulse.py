"""Build docs/pulse.html (Pulse Data Delivery). rohmtek.com has no Pulse page, so module and
step descriptions are drafts (flagged in the design notes) for RohmTek to confirm.
    python3 -I tools/build_pulse.py
"""
import base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import SITE, build, hero, section_bar, slice_quote, slice_fleet

F = 'pulse.html'
KEEP = ['modules', 'how', 'fleet', 'login', 'quote']
clip = 'data:video/mp4;base64,' + base64.b64encode(open(os.path.join(SITE, 'video', 'pulse-hero.mp4'), 'rb').read()).decode()

MODS = [
    ('Fleet', 'See where each RohmTek instrument last reported and what it is working on.'),
    ('QC', 'Review quality-control checks on readings before results reach your team.'),
    ('Well / Core', 'Browse results by well or core, depth by depth, alongside your logs.'),
    ('Data', 'Download and share datasets in the formats your team already uses.'),
    ('Corrections', 'Track the calibration corrections applied to each dataset.'),
    ('SRM', 'Standard reference material checks that back every run.'),
]
ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">{}</svg>'
ICONS = ['<circle cx="12" cy="10" r="3"/><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/>',
         '<path d="M4 12l5 5L20 6"/>',
         '<path d="M9 3v18M15 3v18M5 7h4M5 12h4M5 17h4M15 9h4M15 14h4"/>',
         '<path d="M4 17l5-5 4 4 7-8"/><path d="M4 21h16"/>',
         '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
         '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>']
mods_html = ''.join(f'<article class="mod rv d{i % 3}"><span class="mod-ic">{ICON.format(ICONS[i])}</span><h3>{n}</h3><p>{d}</p></article>' for i, (n, d) in enumerate(MODS))

MAIN = (hero('Pulse Data', 'Pulse data delivery',
             'Your project data, <span>delivered with Pulse.</span>',
             'Track your instruments, check QC and get well and core data your team can trust, all in one portal. Pulse moves data from the job site to your team as it comes in.',
             '<a class="btn" href="#quote">Ask about Pulse <span class="arr">→</span></a><a class="btn ghost" href="#login">Client login</a>',
             'img/starsteer.jpg', video=clip,
             stats=[('52', 'Instruments tracked (sample data)'), ('10', 'Active regions (sample data)'),
                    ('6', 'Modules in one portal'), ('24/7', 'Troubleshooting for rental equipment')], pos='60% 40%')
        + section_bar([('modules', 'Inside Pulse'), ('how', 'How it works'), ('fleet', 'Fleet map'), ('login', 'Client login')], ('quote', 'Ask about Pulse'))
        + f'''<section class="sec ab-white" id="modules" data-note>
  <div class="note"><b>Inside Pulse · draft copy</b>Module names come from the Pulse interface; the one-line descriptions are drafts for the Pulse team to confirm.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Inside Pulse</span><h2 class="h2 rv d1">One portal, from instrument to answer.</h2></div><p class="lede rv d2">Everything your team needs to trust the numbers, in the same place they review them.</p></div>
    <div class="pmod-wrap">
      <div class="pmod-shot rv"><img src="img/starsteer-2.jpg" alt="Well log data on screen in the Pulse portal" loading="lazy"><span class="tag">Well / Core view</span></div>
      <div class="mods">{mods_html}</div>
    </div>
  </div>
</section>
<section class="sec dark gridded" id="how" data-note>
  <div class="note"><b>How it works · draft</b>A plain-language flow for review; confirm the steps with the Pulse team.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">How it works</span><h2 class="h2 rv d1">From the job site to your team.</h2></div></div>
    <ol class="steps4 rv">
      <li><b>01</b><span>Measure</span><p>A RohmTek instrument runs in the field or lab, calibrated for your project.</p></li>
      <li><b>02</b><span>Sync</span><p>Readings and the instrument’s location report to Pulse as they come in.</p></li>
      <li><b>03</b><span>Check</span><p>QC, reference-material checks and corrections are applied and tracked.</p></li>
      <li><b>04</b><span>Deliver</span><p>Your team reviews well and core data in one place, and shares or downloads it.</p></li>
    </ol>
  </div>
</section>
''' + slice_fleet(F, KEEP) + '''<section class="sec ab-white" id="login" data-note>
  <div class="note"><b>Client login</b>Point the login button at the live Pulse sign-in address.</div>
  <div class="wrap">
    <div class="band rv"><div><h2>Already a Pulse client?</h2><p>Log in to see your fleet, QC and project data. New to Pulse? Ask which rentals and lab programs include it.</p></div>
      <div class="acts"><a class="btn" href="#login">Log in to Pulse <span class="arr">→</span></a><a class="btn ghost" href="#quote">Ask about Pulse</a></div></div>
  </div>
</section>
''' + slice_quote(F, KEEP))

CSS = r'''
/* ================= Pulse page ================= */
.ab-white{background:var(--white)}
.pmod-wrap{display:grid;grid-template-columns:1fr 1.1fr;gap:16px;align-items:stretch}
.pmod-shot{position:relative;border-radius:var(--r-lg);overflow:hidden;background:var(--ink);min-height:340px}
.pmod-shot img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pmod-shot .tag{position:absolute;left:14px;top:14px;font:500 11px/1 var(--f-mono);letter-spacing:.08em;text-transform:uppercase;background:var(--ink);color:var(--white);padding:7px 9px;border-radius:3px}
.mods{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.mod{border:1px solid var(--grey);border-radius:var(--r-lg);padding:20px;background:var(--paper);display:grid;gap:8px;align-content:start;transition:border-color .3s,transform .3s var(--ease),box-shadow .3s}
.mod:hover{border-color:var(--ink);transform:translateY(-2px);box-shadow:0 14px 30px rgba(0,0,0,.07)}
.mod-ic{width:38px;height:38px;border-radius:10px;background:var(--ink);color:var(--green);display:grid;place-items:center}
.mod-ic svg{width:20px;height:20px}
.mod h3{font:700 18px/1.2 var(--f-display);margin-top:4px}
.mod p{font-size:14px;color:var(--mute)}
@media (max-width:1000px){.pmod-wrap{grid-template-columns:1fr}}
@media (max-width:560px){.mods{grid-template-columns:1fr}}
'''

build(F, 'Pulse Data Delivery | RohmTek', 'Pulse is RohmTek’s client portal: track instruments, check QC and get well and core data your team can trust, all in one place.',
      KEEP, MAIN, CSS, keep_blocks=('pulse',))
