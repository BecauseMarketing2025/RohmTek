"""Long-form guide content for the Resources library.

Rules for this copy:
- RohmTek-specific statements repeat only what the site already says (rental FAQ, instrument
  pages, lab page). No prices, turnaround promises, accreditations or results we cannot show.
- General technical statements are cited in each guide's REFS list.
- Every guide ends with the same sign-off (rendered by build_guides.py).
"""

UPDATED = '18 December 2026'
UPDATED_ISO = '2026-12-18'

# ---------------------------------------------------------------- 1. Choosing an XRF analyzer
XRF = dict(
    slug='guide-choosing-xrf-analyzer.html',
    title='How to Choose the Right XRF Analyzer for Your Application',
    h1='How to choose the right XRF analyzer for your application',
    seo_title='How to Choose an XRF Analyzer: A Buyer’s Guide',
    desc='How to choose a handheld, portable or benchtop XRF analyzer: elements, detection limits, sample type, calibration, radiation compliance and rent vs buy.',
    lede='Before you rent or buy an XRF analyzer, get clear on the elements you need, the samples you will measure, the detection limits that matter and how the data will be used. This guide walks through each decision.',
    topic='XRF', img='img/xrf-tracer-3.jpg', img_alt='RohmTek specialist running a Bruker Tracer 5g XRF analyzer in the lab',
    keywords='XRF analyzer, handheld XRF, portable XRF, benchtop XRF, XRF analyzer rental, elemental analysis, Bruker S1 Titan, Bruker Tracer 5g, Bruker CTX, XRF detection limits',
    takeaways=[
        'Start with the decision the data has to support. Screening, sorting and grade control need different performance than research or reporting.',
        'Check element coverage first. Handheld XRF analyzers in the RohmTek fleet scan for a set list of elements between sodium and uranium, and the lightest elements need another method.',
        'Detection limits are not one number. They change with the element, the sample matrix, measurement time and instrument setup.',
        'How you present the sample often matters as much as the analyzer. Moisture, particle size and surface condition all affect results.',
        'Plan calibration, radiation compliance and data handling before the instrument ships, not after.',
    ],
    sections=[
        ('purpose', 'Start with the question, not the instrument', '''
<p>X-ray fluorescence (XRF) identifies and measures the elements in a material by exciting it with X-rays and reading the characteristic X-rays each element gives back. It is fast, usually non-destructive and works on solids, powders and many liquids, which is why it shows up everywhere from <a href="industries.html#mining">mine sites</a> and <a href="industries.html#metals">scrap yards</a> to <a href="industries.html#oil-gas">wellsites</a> and <a href="industries.html#art">museums</a>.</p>
<p>That range is also why choosing an analyzer can feel harder than it should. The best first step is to write down the decision your data needs to support:</p>
<ul>
<li><b>Screening and sorting:</b> is this material above or below a threshold, or is this alloy grade A or grade B? Speed and repeatability matter most.</li>
<li><b>Grade control and process QA/QC:</b> you need consistent, comparable numbers over time, often against a site-specific calibration.</li>
<li><b>Exploration and formation evaluation:</b> you need major, minor and trace elements across many samples, often in the field, to guide where to sample or drill next.</li>
<li><b>Research and reporting:</b> you need documented methods, known uncertainty and, in many cases, confirmation by a laboratory method.</li>
</ul>
<p>Once the purpose is clear, the rest of the choices (elements, detection limits, sample handling, form factor and calibration) follow from it.</p>'''),
        ('elements', 'Know which elements you need to measure', '''
<p>Every XRF analyzer has an element range. In the RohmTek rental fleet, the Bruker <a href="bruker-s1-titan.html">S1 Titan</a>, <a href="bruker-tracer-5g.html">Tracer 5g</a> and <a href="bruker-ctx.html">CTX</a> together scan for 54 elements between sodium (Na) and uranium (U) (iodine on select S1 Titan units), and the <a href="thermo-niton-xl3t-goldd.html">Thermo Niton XL3t GOLDD+</a> measures up to 30 elements from magnesium (Mg) to uranium, depending on calibration. Not every element in between is included: for example, the Bruker units cover select rare earths (yttrium, lanthanum, cerium). You can check coverage element by element with our <a href="equipment.html#finder">interactive XRF element coverage table</a>.</p>
<p>Light elements are the hard part. Their fluorescence X-rays have low energies and are absorbed by the air between the sample and the detector. A helium purge or vacuum path reduces that absorption, which is why research-grade analyzers such as the Tracer 5g support air and helium environments. The very lightest elements, including lithium, beryllium, boron and carbon, are outside what handheld XRF can measure. If those are your target, plan on a complementary technique or a laboratory method.</p>
<div class="ar-call"><b>Tip</b><p>Write two lists: the elements you must report, and the elements that could interfere (for example, a major element whose peaks sit close to a trace element you care about). Share both with a specialist when you ask for a recommendation.</p></div>'''),
        ('limits', 'Decide how low you need to go', '''
<p>A detection limit is the smallest concentration an instrument can reliably tell apart from zero. For XRF there is no single figure for an analyzer, because the limit depends on several things at once:</p>
<ul>
<li><b>The element.</b> Heavier elements are generally easier to detect at low levels than light ones.</li>
<li><b>The matrix.</b> The same element is easier to see in a light matrix such as soil or polymer than in a dense metal alloy.</li>
<li><b>Measurement time.</b> Longer counts improve precision, up to a point.</li>
<li><b>Instrument setup.</b> Tube voltage, filters, detector type and the beam path (air, helium or vacuum) all change performance.</li>
</ul>
<p>US EPA Method 6200, the standard field-portable XRF method for soils and sediments, makes the same point: detection limits depend on the analyte, the type of detector and the type of excitation source. The method also positions field XRF as a screening tool, to be used together with confirmatory laboratory analysis.</p>
<p>In practice, ask for performance data on a matrix like yours, and if your decision sits close to a regulatory or contractual limit, plan to confirm a share of the results in the lab. RohmTek's <a href="lab.html#elemental">laboratory elemental analysis</a> can sit alongside field XRF for that purpose.</p>'''),
        ('your-samples', 'Look hard at your samples', '''
<figure class="ar-fig"><img src="img/xrf-pressed-pellet-01.jpg" alt="Hydraulic press used to make pressed pellets for XRF analysis"><figcaption>Pressing powders into pellets gives XRF a flat, dense and consistent surface to measure.</figcaption></figure>
<p>XRF reads the surface layer of whatever is in front of the window. That makes the condition of the sample one of the biggest drivers of data quality. Field guidance for portable XRF on soils lists moisture, particle size, uniformity, homogeneity and surface condition as factors that affect results.</p>
<p>Think about how your material will be presented:</p>
<ul>
<li><b>In situ:</b> pointing the analyzer directly at a rock face, pipe or soil surface is fastest, but you measure whatever is on the surface, including coatings, weathering and moisture.</li>
<li><b>Bagged or cupped samples:</b> collecting material into a bag or sample cup improves consistency and lets you control what is measured.</li>
<li><b>Prepared samples:</b> drying, sieving, grinding and pressing into pellets gives the most comparable results, especially for light elements and trace work.</li>
</ul>
<p>If you plan to prepare samples in the field, a benchtop mill such as the <a href="retsch-mm400.html">Retsch MM400</a> can be rented alongside the analyzer. Our guide on <a href="guide-sample-preparation.html">why sample preparation decides the quality of your data</a> goes deeper.</p>'''),
        ('format', 'Match the form factor to where you will work', '''
<p>Most XRF analyzers fall into three groups:</p>
<ul>
<li><b>Handheld, point-and-shoot:</b> pistol-grip analyzers such as the <a href="bruker-s1-titan.html">Bruker S1 Titan</a> (3.3 lb with battery), <a href="olympus-vanta-m.html">Olympus Vanta M</a> and <a href="thermo-niton-xl3t-goldd.html">Thermo Niton XL3t GOLDD+</a> are built for scrap sorting, positive material identification (PMI), mining and field screening.</li>
<li><b>Handheld with research flexibility:</b> the <a href="bruker-tracer-5g.html">Bruker Tracer 5g</a> adds user-selected filters, two spot sizes and air and helium environments, and can sit in an optional benchtop stand for method development.</li>
<li><b>Portable benchtop, closed-beam:</b> the <a href="bruker-ctx.html">Bruker CTX</a> measures small or prepared samples inside a sealed chamber. Its closed-beam design suits facilities with strict rules on open-beam XRF.</li>
</ul>
<p>Also check spot size (a 3 mm spot helps with small parts, welds and inclusions; 8 mm averages over more material), environmental sealing for dust and humidity, battery life for long field days, and how data leaves the instrument (USB, software export, or a portal).</p>
<figure class="ar-fig"><img src="img/xrf-vanta-demo-04.jpg" alt="Olympus Vanta M handheld XRF analyzer mounted in its 50 kV workstation"><figcaption>A handheld analyzer can also work at the bench: here, an Olympus Vanta M in its workstation.</figcaption></figure>'''),
        ('compare', 'XRF analyzers in the RohmTek rental fleet', '''
<p>The table below summarizes published specifications for the XRF analyzers we rent. Full specifications, applications and FAQs are on each instrument page, and you can <a href="equipment.html#equipment">compare up to three instruments side by side</a>.</p>
<div class="ar-tbl" role="region" aria-label="XRF analyzer comparison" tabindex="0"><table>
<thead><tr><th scope="col">Instrument</th><th scope="col">Format</th><th scope="col">Element range</th><th scope="col">Spot size</th><th scope="col">Often used for</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="bruker-s1-titan.html">Bruker S1 Titan</a></th><td>Handheld, sealed window</td><td>54 elements, Na–U (iodine on select units)</td><td>8 mm</td><td>Alloy ID, PMI, scrap, mining</td></tr>
<tr><th scope="row"><a href="bruker-tracer-5g.html">Bruker Tracer 5g</a></th><td>Handheld or benchtop stand</td><td>53 elements, Na–U (air or helium)</td><td>3 or 8 mm</td><td>Research, method development, geology</td></tr>
<tr><th scope="row"><a href="bruker-ctx.html">Bruker CTX</a></th><td>Portable benchtop, closed beam</td><td>52 elements, Na–U</td><td>8 mm</td><td>Wellsite cuttings, prepared samples</td></tr>
<tr><th scope="row"><a href="thermo-niton-xl3t-goldd.html">Thermo Niton XL3t GOLDD+</a></th><td>Handheld</td><td>Up to 30 elements, Mg–U, depending on calibration</td><td>3 mm</td><td>Alloy ID, precious metals, soil screening</td></tr>
<tr><th scope="row"><a href="olympus-vanta-m.html">Olympus Vanta M</a></th><td>Handheld, rugged</td><td>Mg–U</td><td>3 or 8 mm</td><td>Mining, scrap, manufacturing QA</td></tr>
</tbody></table></div>
<p>Not sure which fits? The <a href="equipment.html#finder">instrument finder</a> asks three questions about your material, goal and setting and suggests an instrument or a lab method.</p>'''),
        ('calibration', 'Plan calibration before you measure', '''
<p>Analyzers ship with general calibrations for common material types, such as alloys, soils and mining samples. These work well for many screening jobs. When results need to line up with a laboratory, a contract specification or historical data, a calibration built on reference materials that match your samples usually gives better accuracy.</p>
<p>Every RohmTek rental arrives calibrated and certified, with a current calibration certificate. We can also build custom calibrations on rental instruments using your reference materials, and offer QA/QC support so you can check performance during the job. Ask about this when you request a quote rather than after the instrument arrives.</p>
<div class="ar-call"><b>Good practice</b><p>Measure a known reference sample at the start and end of each day, and at regular intervals in between. A drift in those results is your early warning that something has changed.</p></div>'''),
        ('compliance', 'Check radiation safety and registration', '''
<p>XRF analyzers use an X-ray tube, and most US states and Canadian provinces regulate X-ray devices. Requirements vary. Pennsylvania, for example, requires handheld analyzers with an X-ray tube to be registered with its Bureau of Radiation Protection within 30 days of acquisition, while Washington registers them as X-ray sources and publishes its own operating guidance. Taking an analyzer to work in another state can bring its own notification or reciprocity steps.</p>
<p>Check the rules for every state or province where the instrument will be used before it ships. RohmTek helps rental customers through reciprocity or filing, and provides radiation safety training and certification. Closed-beam benchtop designs such as the CTX can also help where open-beam use is restricted.</p>'''),
        ('data', 'Think about where the data goes', '''
<p>An analyzer that produces good numbers is only half the job. Decide in advance who needs the data, in what format and how quickly. Most analyzers export results by USB or through vendor software. For field projects with several instruments or crews, <a href="pulse.html">Pulse</a>, RohmTek's client portal for project data, shows where rented instruments last reported, runs quality checks on results as they arrive and delivers well and core data to your team in one place.</p>'''),
        ('decide', 'Rent, buy or send samples to the lab?', '''
<p>Once you know what you need, the last choice is how to get it. Renting suits defined projects, field campaigns and trying an instrument before committing. Buying suits steady, everyday use. Sending samples to a lab suits work that needs lab-grade methods, interpretation or techniques a handheld cannot provide, such as <a href="lab.html#xrd">XRD mineralogy</a>. Our guide to <a href="guide-rent-vs-buy-analytical-equipment.html">renting versus purchasing analytical equipment</a> covers the trade-offs, and as a <a href="bruker.html">Certified Bruker Distributor</a> we can help with both.</p>
<h3>Quick checklist before you request a quote</h3>
<ol class="ar-check">
<li>The decision the data supports, and any limits it is compared against</li>
<li>Elements you must report, and likely interferences</li>
<li>Sample type, condition and how it will be presented</li>
<li>Where the work happens, and for how long</li>
<li>Calibration needs and available reference materials</li>
<li>States or provinces where the analyzer will be used</li>
<li>Who receives the data, and in what format</li>
</ol>'''),
    ],
    faq=[
        ('Can a handheld XRF analyzer measure lithium or carbon?', 'No. Lithium, beryllium, boron and carbon are too light for handheld XRF. Analyzers in the RohmTek fleet start at sodium or magnesium. Light-element work needs a complementary technique or a laboratory method.'),
        ('Is handheld XRF as accurate as laboratory analysis?', 'It depends on the element, the matrix, the sample preparation and the calibration. Field XRF is excellent for fast screening and sorting, and with good preparation and a matched calibration it can produce very consistent data. EPA Method 6200 treats field XRF as a screening method used with confirmatory laboratory analysis.'),
        ('Do I need a license to use a handheld XRF analyzer?', 'Most US states and Canadian provinces regulate X-ray devices, and the requirements vary. Check with the radiation control program wherever the analyzer will be used. RohmTek helps rental customers through reciprocity or filing and provides radiation safety training.'),
        ('What is the difference between XRF, XRD and FT-IR?', 'XRF tells you which elements are present and how much. XRD identifies crystalline minerals and phases. FT-IR identifies molecular bonds and compounds, including many organics. They are often used together.'),
    ],
    refs=[
        ('US EPA, SW-846 Test Method 6200: Field Portable X-Ray Fluorescence Spectrometry', 'https://www.epa.gov/hw-sw846/sw-846-test-method-6200-field-portable-x-ray-fluorescence-spectrometry-determination'),
        ('Washington State Department of Health, Handheld XRF Analyzers', 'https://doh.wa.gov/node/6232'),
        ('Pennsylvania DEP, Handheld X-ray Fluorescence Analyzers fact sheet', 'https://dep.pa.gov/Business/RadiationProtection/RadiationControl/X-rayMachineProgram/Documents/2910-FS-DEP4233.pdf'),
        ('Maine DEP, SOP for portable XRF analysis of soils and sediments', 'https://www.maine.gov/dep/spills/publications/sops/documents/SOP-RWM-DR025%20-%20Innov-X%20XRF%20Procedure.pdf'),
        ('NERC Open Research Archive, review of portable XRF performance', 'https://nora.nerc.ac.uk/id/eprint/528893/'),
    ],
    related=['guide-rent-vs-buy-analytical-equipment.html', 'guide-sample-preparation.html'],
    figs_more=[],
)

# ---------------------------------------------------------------- 2. Rent vs buy
RENT = dict(
    slug='guide-rent-vs-buy-analytical-equipment.html',
    title='Renting Versus Purchasing Analytical Equipment',
    h1='Renting versus purchasing analytical equipment',
    seo_title='Rent vs Buy Analytical Equipment: XRF & FT-IR',
    desc='When to rent and when to buy analytical instruments such as XRF and FT-IR: utilization, total cost of ownership, calibration and questions to ask.',
    lede='When renting an analytical instrument makes sense, when buying does, and the costs and questions that decide it either way.',
    topic='Rental', img='img/xrf-titan-kit-3.jpg', img_alt='RohmTek technician preparing an XRF analyzer field kit in its protective case',
    keywords='analytical equipment rental, rent vs buy XRF, XRF analyzer rental, FT-IR rental, instrument rental, rent-to-own analyzer, total cost of ownership, Bruker instruments',
    takeaways=[
        'How often and how long you will use the instrument is usually the deciding factor.',
        'Compare total cost of ownership, not purchase price against rental fee. Calibration, service, training, compliance and downtime all count.',
        'Renting is strongest for defined projects, field campaigns, surge capacity and trying a technique before committing.',
        'Buying is strongest for steady, everyday use where the instrument is part of a routine process.',
        'There is a middle ground: long rentals, rent-to-own and sending samples to a lab.',
    ],
    sections=[
        ('short', 'The short answer', '''
<p>If an instrument will be in use most working days for years, buying it usually makes sense. If you need it for a project, a season or a trial, renting usually does. Most real decisions sit somewhere in between, so it helps to look at the factors one at a time.</p>
<p>This guide uses portable XRF and FT-IR analyzers as examples, but the same thinking applies to permeameters, hardness testers, sample preparation equipment and most other <a href="equipment.html">analytical instruments</a>.</p>'''),
        ('rent', 'When renting makes sense', '''
<ul>
<li><b>Defined projects and field campaigns.</b> A drilling program, site investigation or audit with a start and end date is the classic rental case.</li>
<li><b>Trying before you commit.</b> Running a technique on your own samples is the best test of whether it answers your question. Rent-to-own is available on RohmTek rentals if the trial goes well.</li>
<li><b>Surge capacity.</b> Extra instruments for a busy period, more crews, or more sites at once.</li>
<li><b>Backup while your own instrument is away.</b> A rental can keep work moving during repair or recalibration.</li>
<li><b>Several techniques for one job.</b> You can combine instruments on one rental, for example an XRF analyzer for elements with an <a href="bruker-alpha-ii.html">FT-IR spectrometer</a> for mineral and organic identification.</li>
<li><b>Uncertain or changing needs.</b> If you are not sure which instrument or configuration fits, renting avoids locking into the wrong one.</li>
</ul>
<figure class="ar-fig"><img src="img/kit-6.jpg" alt="RohmTek field technicians loading instrument cases into a truck"><figcaption>Rentals ship with the accessories the job needs, ready for the field.</figcaption></figure>'''),
        ('buy', 'When buying makes sense', '''
<ul>
<li><b>Steady, frequent use.</b> When the instrument is part of a daily routine such as incoming material inspection or production QA/QC.</li>
<li><b>In-house method development.</b> When you build and maintain your own calibrations and methods over years.</li>
<li><b>A specific configuration.</b> When you need options, software or accessories set up exactly for your process.</li>
<li><b>Control over availability.</b> When you cannot plan around shipping and need an instrument on site at all times.</li>
</ul>
<p>If buying is the right answer, buy from someone who will support the instrument after the sale. RohmTek is a <a href="bruker.html">Certified Bruker Distributor</a>, offering new Bruker instruments, accessories and consumables, along with calibration, repair, maintenance and training.</p>'''),
        ('tco', 'Compare total cost of ownership', '''
<p>The most common mistake is comparing the purchase price with a rental fee. Owning an instrument carries costs that do not appear on the quote:</p>
<div class="ar-tbl" role="region" aria-label="Costs of owning versus renting" tabindex="0"><table>
<thead><tr><th scope="col">Cost</th><th scope="col">When you own</th><th scope="col">When you rent</th></tr></thead>
<tbody>
<tr><th scope="row">Calibration and certification</th><td>Scheduled and paid for by you, with the instrument out of service meanwhile</td><td>Arrives calibrated with a current certificate</td></tr>
<tr><th scope="row">Service and repair</th><td>Your cost and your downtime</td><td>Ask the provider how faults are handled and how fast</td></tr>
<tr><th scope="row">Accessories and consumables</th><td>Bought separately (stands, cups, film, standards, helium)</td><td>Ask what is included</td></tr>
<tr><th scope="row">Software</th><td>Licenses and updates</td><td>Often included; confirm</td></tr>
<tr><th scope="row">Training</th><td>Each new operator</td><td>Ask whether training is provided</td></tr>
<tr><th scope="row">Radiation compliance (X-ray devices)</th><td>Registration and ongoing obligations in your state</td><td>Still applies where it is used; ask for help with filing</td></tr>
<tr><th scope="row">Idle time</th><td>The instrument costs money even when unused</td><td>You pay for the period you need</td></tr>
<tr><th scope="row">Technology change</th><td>You carry the risk of the instrument aging</td><td>The provider carries it</td></tr>
</tbody></table></div>
<p>A simple way to compare: estimate how many days a year you will really use the instrument, add up the cost of owning it over its expected life (purchase price plus the yearly costs above, less any resale value), and compare that with renting for the same number of days. Talk to your finance team about how each option is treated in your budget; capital purchases and operating costs are often approved in different ways.</p>'''),
        ('middle', 'The middle ground', '''
<p>Rent or buy is not always either/or:</p>
<ul>
<li><b>Long-term rentals.</b> RohmTek rentals run from a few days to several months.</li>
<li><b>Rent-to-own.</b> Start with a rental and move to ownership if the instrument proves itself.</li>
<li><b>Own the core, rent the peaks.</b> Buy the instrument you use daily and rent extra units or other techniques when projects demand them.</li>
<li><b>Send samples instead.</b> When you need interpretation, lab-only techniques such as <a href="lab.html#xrd">XRD</a> or <a href="lab.html#toc">TOC</a>, or simply do not want to run the analysis, <a href="lab.html">lab services</a> may be the better fit. Most RohmTek interpretation work is completed within 3 to 10 business days, depending on the project.</li>
</ul>
<figure class="ar-fig"><img src="img/ftir-demo-04.jpg" alt="Bruker Alpha II benchtop FT-IR spectrometer"><figcaption>Adding a second technique, such as FT-IR, is often easier as a rental than as a purchase.</figcaption></figure>'''),
        ('how', 'How a RohmTek rental works', '''
<p>If renting looks like the right fit, the process is simple:</p>
<ol class="ar-check">
<li><b>Tell us the job.</b> Share your application, location and dates. The <a href="equipment.html#finder">instrument finder</a> is a quick way to start.</li>
<li><b>Confirm the instrument.</b> A specialist confirms the right instrument and its availability, and flags anything you will need for compliance or calibration.</li>
<li><b>Ship with what you need.</b> We prepare and ship the instrument with the accessories for your application. Most orders ship within 24 hours, and rush shipping is available.</li>
<li><b>Work with support.</b> Training includes radiation safety training and certification for X-ray instruments, and rental equipment has 24/7 troubleshooting.</li>
<li><b>Extend, add or own.</b> Combine instruments on one rental, keep it from a few days to several months, or move to rent-to-own.</li>
</ol>'''),
        ('apps', 'Renting by application', '''
<p>The rent or buy balance changes with the kind of work. A few common patterns:</p>
<ul>
<li><b><a href="industries.html#oil-gas">Oil and gas</a>:</b> wellsite analysis of cuttings is tied to drilling schedules, which makes it a natural rental. The <a href="bruker-ctx.html">Bruker CTX</a> gives real-time rock composition data to inform steering, exploration and completion decisions.</li>
<li><b><a href="industries.html#mining">Mining and critical minerals</a>:</b> exploration seasons and drilling programs suit rentals of handheld XRF such as the <a href="bruker-s1-titan.html">S1 Titan</a> or <a href="olympus-vanta-m.html">Vanta M</a>, while grade control on an operating mine often justifies owning.</li>
<li><b><a href="industries.html#metals">Metals and alloys</a>:</b> a scrap yard or fabrication shop sorting metal every day tends to buy; a one-off PMI audit or turnaround inspection tends to rent, often with a <a href="equotip-piccolo-2.html">hardness tester</a> alongside.</li>
<li><b><a href="industries.html#agriculture">Environmental work</a>:</b> site investigations with a defined scope suit renting an analyzer for soil screening, such as the <a href="thermo-niton-xl3t-goldd.html">Niton XL3t GOLDD+</a>.</li>
<li><b>Core and outcrop studies:</b> field permeability campaigns with the <a href="ner-tinyperm3.html">TinyPerm 3</a> are usually short and well-defined.</li>
</ul>
<figure class="ar-fig"><img src="img/kit-2.jpg" alt="RohmTek technician carrying instrument cases"><figcaption>Field campaigns with fixed start and end dates are the classic case for renting.</figcaption></figure>'''),
        ('ask-rent', 'Questions to ask any rental provider', '''
<ol class="ar-check">
<li>Will the instrument arrive calibrated, with a current calibration certificate?</li>
<li>Can you build a custom calibration with our reference materials?</li>
<li>Which accessories, software and consumables are included?</li>
<li>What training is provided, including radiation safety training for X-ray instruments?</li>
<li>Will you help with state registration, reciprocity or filing?</li>
<li>What support is available if something goes wrong in the field, and when?</li>
<li>How quickly can the instrument ship, and is rush shipping available?</li>
<li>Can we combine instruments on one rental, or extend if the project runs long?</li>
<li>Is rent-to-own an option?</li>
</ol>
<p>For reference, here is what RohmTek offers: every rental arrives calibrated and certified with a current certificate; we build custom calibrations on request; training includes radiation safety training and certification; we help with reciprocity or filing; rental equipment has 24/7 troubleshooting; most orders ship within 24 hours, with rush shipping available; and rentals can combine instruments and run from a few days to several months. Read more in our <a href="equipment.html#faq">rental FAQ</a>.</p>'''),
        ('ask-buy', 'Questions to ask before you buy', '''
<ol class="ar-check">
<li>Who will calibrate, service and repair the instrument, and how long will it be out of action?</li>
<li>Which calibrations and software options do we need now, and which later?</li>
<li>Who will train new operators as staff change?</li>
<li>What are the registration and radiation safety obligations where we will use it?</li>
<li>How many days a year will it really be in use?</li>
<li>Could we rent first to confirm the configuration?</li>
</ol>'''),
        ('decide', 'A quick decision guide', '''
<div class="ar-tbl" role="region" aria-label="Rent or buy decision guide" tabindex="0"><table>
<thead><tr><th scope="col">Factor</th><th scope="col">Leans rent</th><th scope="col">Leans buy</th></tr></thead>
<tbody>
<tr><th scope="row">How often</th><td>Occasional, seasonal or project-based</td><td>Most working days</td></tr>
<tr><th scope="row">How long</th><td>Days to months</td><td>Years</td></tr>
<tr><th scope="row">Certainty about the method</th><td>Still testing</td><td>Proven and routine</td></tr>
<tr><th scope="row">Number of techniques</th><td>Several, for one job</td><td>One core technique</td></tr>
<tr><th scope="row">In-house support</th><td>Limited calibration and service capacity</td><td>Trained staff and a service plan</td></tr>
<tr><th scope="row">Budget route</th><td>Project or operating budget</td><td>Capital budget available</td></tr>
</tbody></table></div>
<p>Still undecided? Our guide on <a href="guide-choosing-xrf-analyzer.html">how to choose the right XRF analyzer</a> helps you pin down the instrument first, and the <a href="equipment.html#finder">instrument finder</a> suggests a starting point in three questions.</p>'''),
    ],
    faq=[
        ('Is renting an analyzer cheaper than buying one?', 'For short or occasional use, renting usually costs less once calibration, service, training, compliance and idle time are counted. For steady, everyday use over several years, owning is often cheaper. Compare total cost of ownership for the number of days you will really use it.'),
        ('Can I rent an instrument before I buy it?', 'Yes. Renting first is a good way to test an instrument on your own samples. Rent-to-own is available on RohmTek rentals.'),
        ('Do rental instruments come calibrated?', 'RohmTek rentals arrive calibrated, certified and ready to use, with a current calibration certificate. We can also build custom calibrations using your reference materials.'),
        ('Who handles radiation registration for a rented XRF analyzer?', 'Requirements depend on the state or province where the analyzer is used. RohmTek helps rental customers through reciprocity or filing and provides radiation safety training and certification.'),
    ],
    refs=[
        ('Washington State Department of Health, Handheld XRF Analyzers', 'https://doh.wa.gov/node/6232'),
        ('Pennsylvania DEP, Handheld X-ray Fluorescence Analyzers fact sheet', 'https://dep.pa.gov/Business/RadiationProtection/RadiationControl/X-rayMachineProgram/Documents/2910-FS-DEP4233.pdf'),
    ],
    related=['guide-choosing-xrf-analyzer.html', 'guide-sample-preparation.html'],
)

# ---------------------------------------------------------------- 3. Sample preparation
PREP = dict(
    slug='guide-sample-preparation.html',
    title='Why Sample Preparation Decides the Quality of Your Data',
    h1='Why sample preparation decides the quality of your data',
    seo_title='Sample Preparation for XRF & XRD Analysis',
    desc='How sample preparation affects XRF and XRD results: splitting, drying, particle size, grinding contamination, pressed pellets and preferred orientation.',
    lede='No instrument can fix a sample that does not represent your material. Clean, consistent preparation is where defensible results begin.',
    topic='Lab', img='img/sieve-and-split-2.jpg', img_alt='Technician sieving a sample onto a scale during sample preparation',
    keywords='sample preparation, XRF sample preparation, XRD sample preparation, riffle splitter, pressed pellets, grinding contamination, particle size, preferred orientation, laboratory services Houston',
    takeaways=[
        'The portion an instrument measures is tiny compared with the material it stands for, so splitting and subsampling matter.',
        'Riffle splitting has outperformed coning and quartering and grab sampling in published soil studies.',
        'Moisture, particle size and surface condition change XRF results, especially for light elements.',
        'Grinding media can add contamination. Choose media that do not contain the elements you are measuring.',
        'XRD needs a fine, randomly oriented powder. Clay work needs its own preparation steps.',
    ],
    sections=[
        ('representative', 'A measurement is only as good as the sample', '''
<p>An XRF analyzer reads a spot a few millimetres across. An X-ray diffractometer measures a few grams of powder or less. Those results are then used to describe a core, a stockpile, a shipment or a whole formation. Every step between collecting the material and putting it in front of the instrument either keeps the sample representative or moves it away from the truth.</p>
<p>That is why preparation often matters as much as the instrument. Errors introduced in sampling and preparation cannot be corrected by a better detector or a longer count, and they do not show up as obvious warnings in the data. They just make the numbers wrong.</p>
<p>At RohmTek, every analysis starts with preparation, from <b>sieving and splitting to grinding and pelletizing</b>, so each method begins with clean, consistent starting conditions. Here is why each step matters.</p>'''),
        ('split', 'Splitting: keep the subsample representative', '''
<p>Most materials are not uniform. Particles differ in size, density and composition, and they segregate when handled. The theory of sampling developed by Pierre Gy describes how these differences create sampling errors, and why the way a sample is reduced in size matters.</p>
<p>Published comparisons back this up. In studies of soil subsampling methods evaluated against Gy's theory, riffle splitting showed the smallest bias and best precision, while grab sampling and coning and quartering performed poorly. The same work found Gy's theory useful for predicting the minimum uncertainty a method can achieve, as long as its assumptions are met.</p>
<ul>
<li>Use a splitter (riffle or rotary) rather than scooping from the top of a bag.</li>
<li>Split in stages, and keep the reject in case a repeat is needed.</li>
<li>Clean the splitter between samples so material is not carried over.</li>
</ul>'''),
        ('dry', 'Drying and moisture', '''
<p>Water dilutes the elements you are trying to measure and absorbs low-energy X-rays. Field guidance for portable XRF on soils notes that moisture content can affect accuracy, and lists particle size, uniformity, homogeneity and surface condition among the other factors that matter.</p>
<p>Dry samples consistently, at a temperature suited to the material and the analysis. Some minerals, clays and organic matter change at higher temperatures, so the drying method should match what you plan to measure. Record what you did, so results from different batches can be compared.</p>
<figure class="ar-fig"><img src="img/wip-rhob-jar.jpg" alt="Gloved hand holding a sample jar with settled sediment"><figcaption>Consistent handling from the first step keeps results comparable across batches.</figcaption></figure>'''),
        ('size', 'Particle size and grinding', '''
<p>Coarse or uneven particles make the measured surface unrepresentative. For XRF, grain-size and mineralogical effects are strongest for the low-energy X-rays from light elements. For XRD, large crystals give too few diffracting grains and unstable peak intensities.</p>
<p>Grinding solves both problems, if it is done well:</p>
<ul>
<li><b>Grind fine and consistently.</b> For XRD powders, university facilities commonly recommend particles below about 10 µm (roughly 200 mesh). Published work on quantitative XRD has found the best results with micronized samples, with the right method depending on the minerals present.</li>
<li><b>Watch for contamination from the grinding media.</b> Tungsten carbide grinds quickly but can add tungsten and cobalt. Agate, zirconia and hardened steel each bring their own contaminants. Pick media that do not contain the elements you are reporting, and note which you used.</li>
<li><b>Clean between samples</b> and run a blank or barren material through the mill periodically to check for carry-over.</li>
<li><b>Avoid over-grinding</b> soft or layered minerals, which can damage crystal structure and affect XRD results.</li>
</ul>
<p>For field programs, a benchtop mixer mill such as the <a href="retsch-mm400.html">Retsch MM400</a> can be rented alongside your analyzer to grind rock, soil and powders before XRF or XRD analysis.</p>'''),
        ('pellet', 'Pressed pellets for XRF', '''
<figure class="ar-fig"><img src="img/xrf-pressed-pellet-01.jpg" alt="Hydraulic press used to make pressed pellets for XRF analysis"><figcaption>A pressed pellet gives the analyzer a flat, dense surface.</figcaption></figure>
<p>Loose powder has air gaps and an uneven surface. Pressing ground material into a pellet gives XRF a flat, dense and repeatable surface, which improves precision and makes results comparable between samples and over time. Pressed pellets are also well suited to building <a href="guide-choosing-xrf-analyzer.html#calibration">custom calibrations</a>, because standards and unknowns can be prepared the same way.</p>
<p>Fused beads, where the sample is dissolved in a flux and cast into glass, go a step further and remove grain-size and mineralogical effects, at the cost of more time, more equipment and dilution of trace elements. The right choice depends on which elements you need and how low you need to go. Whichever you choose, prepare standards and samples the same way.</p>'''),
        ('xrd', 'XRD: orientation and clays', '''
<p>X-ray diffraction identifies minerals from the way their crystal structures diffract X-rays. It assumes the crystals in the powder point in random directions. Platy or needle-shaped minerals, such as micas, clays and some carbonates, tend to line up when packed, which is called preferred orientation. It strengthens some peaks and weakens others, and that can skew quantitative results.</p>
<p>Fine grinding helps but does not remove preferred orientation on its own. Published work shows that loading technique and the original grain shapes still matter, and that modern Rietveld refinement can correct moderate orientation. Careful loading of the sample holder, and the right preparation for the minerals present, reduce the problem at the source.</p>
<figure class="ar-fig"><img src="img/xrd-clay-prep-01.jpg" alt="Clay sample tubes in a rack beside a dispersion probe"><figcaption>Clay separation is a multi-step process before XRD analysis.</figcaption></figure>
<p>Clays need extra care. RohmTek's <a href="lab.html#xrd">XRD laboratory</a>, with Bruker D8 Advance and D8 Endeavor diffractometers, offers full-service clay speciation using multi-step sample preparation methods to isolate, characterize and quantify clays and other amorphous materials.</p>'''),
        ('methods', 'What each method needs from the sample', '''
<p>Preparation is not one recipe. Each technique has its own sensitivities:</p>
<div class="ar-tbl" role="region" aria-label="Preparation needs by analytical method" tabindex="0"><table>
<thead><tr><th scope="col">Method</th><th scope="col">What it measures</th><th scope="col">What preparation protects against</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="lab.html#elemental">XRF</a></th><td>Elemental composition</td><td>Moisture, coarse or uneven particles, rough surfaces, contamination from grinding</td></tr>
<tr><th scope="row"><a href="lab.html#xrd">XRD</a></th><td>Crystalline minerals and phases</td><td>Coarse crystals, preferred orientation, damage from over-grinding, unseparated clays</td></tr>
<tr><th scope="row"><a href="lab.html#ftir">FT-IR</a></th><td>Molecular bonds, minerals and organics</td><td>Uneven contact with the measuring surface, contamination; often needs minimal preparation</td></tr>
<tr><th scope="row"><a href="lab.html#toc">TOC</a></th><td>Organic carbon content</td><td>Carbon from carbonates being counted as organic, unrepresentative subsamples</td></tr>
<tr><th scope="row"><a href="lab.html#physical">Physical properties</a></th><td>Bulk density and related properties</td><td>Changes in moisture and structure between collection and testing</td></tr>
</tbody></table></div>
<p>When you start a <a href="lab.html#quote">lab request</a>, our team confirms the methods with you, so preparation is planned around the analyses you actually need.</p>'''),
        ('mistakes', 'Common preparation mistakes', '''
<ul>
<li><b>Scooping from the top of the bag.</b> Fine and dense particles settle, so the top is rarely representative.</li>
<li><b>Preparing standards and samples differently.</b> A calibration only holds when standards and unknowns go through the same steps.</li>
<li><b>Using one mill for everything.</b> Grinding media and carry-over from the previous sample add elements you did not collect.</li>
<li><b>Changing the method mid-project.</b> A new sieve size, drying temperature or pellet pressure can shift results and make batches hard to compare.</li>
<li><b>Measuring wet or dirty surfaces in the field.</b> Coatings, weathering and moisture belong to the surface, not the material.</li>
<li><b>Keeping no record.</b> If the preparation is not written down, it cannot be repeated or defended.</li>
</ul>'''),
        ('qc', 'Documentation and quality control', '''
<p>Good preparation is repeatable and recorded. A few habits make results easier to defend:</p>
<ul>
<li><b>Label and track</b> every sample and split from collection to report.</li>
<li><b>Record the method:</b> drying temperature, sieve size, grinding media and time, pellet pressure.</li>
<li><b>Include duplicates</b> to measure the combined effect of splitting and preparation.</li>
<li><b>Include reference materials</b> prepared the same way as your samples.</li>
<li><b>Include blanks</b> to catch contamination from equipment.</li>
</ul>
<p>For projects that run through <a href="pulse.html">Pulse</a>, quality checks are applied to field results as they arrive, so problems surface early rather than at the reporting stage.</p>'''),
        ('send', 'Sending samples to the lab', '''
<p>If you would rather hand preparation and analysis to a specialist, start a <a href="lab.html#quote">lab request</a>. Our team confirms the methods and sends shipping instructions, and we work with clients globally (international shipping fees may apply). Most interpretation work is completed within 3 to 10 business days, depending on the complexity of the project.</p>
<figure class="ar-fig"><img src="img/xrd-d8-loaded-sample-05.jpg" alt="Hand placing a powder sample holder onto the Bruker D8 sample stage"><figcaption>A prepared powder mount going onto the D8 sample stage in our Houston lab.</figcaption></figure>
<h3>Sample preparation checklist</h3>
<ol class="ar-check">
<li>Collect enough material to represent the lot, and record where it came from</li>
<li>Split with a riffle or rotary splitter, in stages, and keep the reject</li>
<li>Dry consistently, at a temperature suited to the analysis</li>
<li>Sieve and grind to a consistent, fine particle size</li>
<li>Choose grinding media that do not contain your target elements</li>
<li>Press pellets for XRF, or load XRD mounts to minimize orientation</li>
<li>Add duplicates, blanks and reference materials, and record every step</li>
</ol>'''),
    ],
    faq=[
        ('What particle size is needed for XRD analysis?', 'University XRD facilities commonly recommend powders finer than about 10 µm (roughly 200 mesh). Published work on quantitative XRD has found the best results with micronized samples. The right method depends on the minerals present.'),
        ('Do I need to prepare samples for handheld XRF?', 'You can measure many materials directly, but moisture, particle size and surface condition affect results. Drying, sieving, grinding and pressing pellets give more consistent data, especially for light elements and trace work.'),
        ('Pressed pellet or fused bead: which is better for XRF?', 'Pressed pellets are quicker and keep trace elements undiluted. Fused beads remove grain-size and mineralogical effects but dilute the sample and take more time. The best choice depends on which elements you need and how low you need to go.'),
        ('Can grinding contaminate my samples?', 'Yes. Grinding media can add elements to the sample. Tungsten carbide, for example, can add tungsten and cobalt. Choose media that do not contain the elements you are reporting, and clean equipment between samples.'),
    ],
    refs=[
        ('Gerlach et al., Analytica Chimica Acta 490 (2003): Gy sampling theory in environmental studies', 'https://clu-in.org/conf/tio/ism1/Gerlach-subsampling-article2-2003.pdf'),
        ('Maine DEP, SOP for portable XRF analysis of soils and sediments', 'https://www.maine.gov/dep/spills/publications/sops/documents/SOP-RWM-DR025%20-%20Innov-X%20XRF%20Procedure.pdf'),
        ('Yale West Campus Materials Characterization Core, XRD sample preparation', 'https://ywcmatsci.yale.edu/facilities/xrd/sample-preparation'),
        ('University of Alberta XRD Laboratory, sample preparation', 'https://cms.eas.ualberta.ca/xrd/sample-preparation/'),
        ('Clays and Clay Minerals 56 (2008): preferred orientation in powder mounts', 'https://link.springer.com/article/10.1346/CCMN.2008.0560402'),
        ('Rigaku, XRF powder sample pulverization', 'https://rigaku.com/products/xrf-spectrometers/xrf-powder-sample-pulverization'),
        ('Rigaku, XRF fusion bead method basics', 'https://rigaku.com/products/xrf-spectrometers/xrf-fusion-bead-method-basics'),
    ],
    related=['guide-choosing-xrf-analyzer.html', 'guide-rent-vs-buy-analytical-equipment.html'],
)

GUIDES = [XRF, RENT, PREP]
