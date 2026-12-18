"""Build docs/pulse.html (Pulse Data Delivery). rohmtek.com has no Pulse page, so module and
step descriptions are drafts (flagged in the design notes) for RohmTek to confirm.
    python3 -I tools/build_pulse.py
"""
import base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import SITE, build, hero, section_bar, slice_quote, slice_fleet

F = 'pulse.html'
KEEP = ['modules', 'qc', 'how', 'fleet', 'quote']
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
             '<a class="btn" href="#quote">Ask about Pulse <span class="arr">→</span></a>',
             'img/starsteer.jpg', video=clip,
             stats=[('52', 'Instruments tracked (sample data)'), ('10', 'Active regions (sample data)'),
                    ('6', 'Modules in one portal'), ('24/7', 'Troubleshooting for rental equipment')], pos='60% 40%')
        
        ).replace('<h1><small class="eyebrow">Pulse data delivery</small>', '<div class="pl-lock"><img src="img/pulse-lockup-tagline-a.png" alt="RohmTek Pulse: data portal for XRF insight" width="1400" height="273"></div>\n    <h1>', 1) + (
        section_bar([('modules', 'Inside Pulse'), ('qc', 'QC review'), ('how', 'How it works'), ('fleet', 'Fleet map')], ('quote', 'Ask about Pulse'))
        + f'''<section class="sec ab-white" id="modules" data-note>
  <div class="note"><b>Inside Pulse · draft copy</b>Module names come from the Pulse interface; the one-line descriptions are drafts for the Pulse team to confirm.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">Inside Pulse</span><h2 class="h2 rv d1">One portal, from instrument to answer.</h2></div><p class="lede rv d2">Everything your team needs to trust the numbers, in the same place they review them.</p></div>
    <div class="pmod-wrap">
      <div class="pmod-shot rv"><img src="img/pulse-scans.jpg" alt="Pulse Recent Scans screen: each scan listed with depth, mode, a Good, Attention or Rescan QC flag, a message and element ratios" loading="lazy" width="1800" height="1147"><span class="tag">Recent scans</span></div>
      <div class="mods">{mods_html}</div>
    </div>
  </div>
</section>
<section class="sec light" id="qc" data-note>
  <div class="note"><b>QC review · from the Pulse screens</b>Screenshots supplied by RohmTek (sample well data). Copy describes only what the screens show.</div>
  <div class="wrap pqc">
    <div class="pqc-t">
      <span class="eyebrow rv">QC review</span>
      <h2 class="h2 rv d1">Every scan, checked as it arrives.</h2>
      <p class="lede rv d2">Pulse flags each reading while the sample is still at the rig, so a bad scan gets fixed before it becomes a bad decision.</p>
      <ul class="pqc-l rv d2">
        <li><span class="qf qf-g">Good</span><span class="qf qf-a">Attention</span><span class="qf qf-r">Rescan</span><p>A clear QC status on every scan, with the reason spelled out.</p></li>
        <li><b>Fix it without rescanning</b><p>Wrong depth or reference? Correct it with a click, no rescan needed.</p></li>
        <li><b>Notes from the field</b><p>The mudlogger can add a note to any scan, so the office sees what happened and why.</p></li>
        <li><b>Scan info at a glance</b><p>Time, well, instrument and sample type for every reading, in English or Español.</p></li>
      </ul>
    </div>
    <figure class="pqc-shot rv d1"><img src="img/pulse-scan-detail.jpg" alt="Pulse scan detail: a Rescan flag for high barium, scan info with well and instrument, and a mudlogger note saying the sample is being rewashed" loading="lazy" width="1800" height="1351"></figure>
  </div>
</section>
<section class="sec dark gridded" id="how" data-note>
  <div class="note"><b>How it works · from the Pulse diagram</b>Scan, check, deliver: the flow diagram supplied by RohmTek. On phones the same three steps show as text.</div>
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow rv">How it works</span><h2 class="h2 rv d1">From the wellsite to your team.</h2></div><p class="lede rv d2 pflow-m">Same instrument, same checks, same data, whichever mudlogging company is on the rig.</p></div>
    <figure class="pflow rv"><img src="img/pulse-flow.png" alt="" loading="lazy" width="2200" height="1039"></figure>
    <ol class="pflow-txt">
      <li><b>01 · Scan</b><span>At the wellsite</span><p>The mudlogger scans cuttings on a rented RohmTek XRF as the well is drilled.</p></li>
      <li><b>02 · Check</b><span>RohmTek Pulse</span><p>Each scan is checked as it arrives. A bad one is flagged while the sample is still at the rig.</p></li>
      <li><b>03 · Deliver</b><span>To your team</span><p>Elements and a mineral model, sent automatically while the well is drilling, by email (CSV + LAS) or to Rogii Solo Cloud.</p></li>
    </ol>
  </div>
</section>
''' + slice_fleet(F, KEEP) + '''''' + slice_quote(F, KEEP))

CSS = r'''

/* Pulse brand + screens */
.pl-lock{margin-bottom:10px}.pl-lock img{height:clamp(52px,6vw,78px);width:auto;display:block}
.pmod-shot img{object-position:0 0}
#modules .pmod-shot .tag{top:auto;bottom:14px;background:var(--green);color:#04140a}
.pflow-m{display:none}
.pqc{display:grid;grid-template-columns:1fr 1.25fr;gap:clamp(28px,5vw,72px);align-items:center}
.pqc-l{list-style:none;margin:26px 0 0;padding:0;display:grid;gap:0;border-top:1px solid var(--grey)}
.pqc-l li{padding:16px 0;border-bottom:1px solid var(--grey);display:grid;gap:6px}
.pqc-l b{font:700 17px/1.3 var(--f-display)}
.pqc-l p{margin:0;color:var(--mute);font-size:15px}
.pqc-l li:first-child{grid-template-columns:auto auto auto 1fr;align-items:center;column-gap:8px}
.pqc-l li:first-child p{grid-column:1/-1}
.qf{font:600 12px/1 var(--f-body);padding:6px 10px;border-radius:999px;color:#0b0f0c;justify-self:start}
.qf-g{background:#2bc34a}.qf-a{background:#f5a524}.qf-r{background:#e5484d;color:#fff}
.pqc-shot{margin:0;border-radius:var(--r-lg);overflow:hidden;background:#0d1420;box-shadow:0 30px 60px rgba(0,0,0,.18)}
.pqc-shot img{display:block;width:100%;height:auto}
.pflow{margin:0;border-radius:var(--r-lg);overflow:hidden;border:1px solid rgba(255,255,255,.08)}
.pflow img{display:block;width:100%;height:auto}
.pflow-txt{display:none;list-style:none;margin:0;padding:0;gap:12px}
.pflow-txt li{border:1px solid rgba(255,255,255,.12);border-radius:var(--r-lg);padding:18px;display:grid;gap:6px}
.pflow-txt b{font:500 11px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--green)}
.pflow-txt span{font:700 19px/1.2 var(--f-display);color:var(--white)}
.pflow-txt p{margin:0;color:#b9c0bc;font-size:14.5px}
@media (max-width:1000px){.pqc{grid-template-columns:1fr}}
@media (max-width:700px){.pflow{display:none}.pflow-txt{display:grid}.pflow-m{display:block}}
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
