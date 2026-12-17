from kit import *
from pages_res import pc, strip

def slide_gate_svg():
    braces = ''.join(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="currentColor" stroke-width="2"/>' for x0, y0, x1, y1 in
                     [(490, 250, 532, 114), (532, 114, 575, 250), (575, 250, 617, 114), (617, 114, 660, 250)])
    return f'''<svg viewBox="0 0 760 336" role="img" aria-labelledby="sg-t sg-d"><title id="sg-t">Cantilever slide gate, elevation</title>
<desc id="sg-d">A cantilever slide gate rides on enclosed roller trucks mounted to two support posts beside the opening, with a counterbalance tail about half the width of the opening, so nothing touches the ground in the drive. An operator, photo eyes and a safety edge provide entrapment protection.</desc>
<defs><marker id="sg-a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1l8 4-8 4z" class="dw-acc"/></marker>
<pattern id="sg-m" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0 4L4 0L8 4L4 8Z" fill="none" stroke="currentColor" stroke-width=".6" opacity=".5"/></pattern></defs>
<line x1="10" y1="270" x2="750" y2="270" class="dw-line" stroke-width="1.6"/>
<rect x="60" y="112" width="430" height="134" fill="url(#sg-m)"/>
{braces}
<rect x="56" y="110" width="604" height="146" fill="none" stroke="currentColor" stroke-width="3"/>
<line x1="56" y1="180" x2="490" y2="180" stroke="currentColor" stroke-width="2"/><line x1="490" y1="110" x2="490" y2="256" stroke="currentColor" stroke-width="2.4"/>
<rect x="56" y="244" width="604" height="12" fill="none" stroke="currentColor" stroke-width="2.4"/>
<rect x="30" y="84" width="12" height="186" fill="currentColor"/>
<rect x="510" y="80" width="12" height="190" fill="currentColor" opacity=".9"/><rect x="620" y="80" width="12" height="190" fill="currentColor" opacity=".9"/>
<rect x="505" y="238" width="22" height="16" rx="3" class="dw-acc"/><rect x="615" y="238" width="22" height="16" rx="3" class="dw-acc"/>
<rect x="505" y="104" width="22" height="12" rx="3" class="dw-acc" opacity=".75"/><rect x="615" y="104" width="22" height="12" rx="3" class="dw-acc" opacity=".75"/>
<rect x="680" y="222" width="46" height="48" fill="none" stroke="currentColor" stroke-width="1.8"/><text x="703" y="250" text-anchor="middle" class="dw-txt">OP</text>
<rect x="56" y="110" width="7" height="146" class="dw-acc" opacity=".9"/>
<circle cx="36" cy="228" r="4" class="dw-acc"/><circle cx="516" cy="228" r="4" class="dw-acc"/>
<line x1="40" y1="228" x2="512" y2="228" class="dw-dim" stroke-dasharray="4 4"/>
<text x="150" y="222" class="dw-txt" opacity=".8">PHOTO EYE BEAM</text>
<text x="66" y="98" class="dw-txt">SAFETY EDGE ON LEADING EDGE</text>
<line x1="490" y1="40" x2="660" y2="40" class="dw-dim" marker-start="url(#sg-a)" marker-end="url(#sg-a)"/><text x="575" y="30" text-anchor="middle" class="dw-acc-t">TAIL ≈ 50% OF OPENING</text>
<line x1="490" y1="44" x2="490" y2="106" class="dw-line" stroke-width=".6" stroke-dasharray="3 3"/><line x1="660" y1="44" x2="660" y2="106" class="dw-line" stroke-width=".6" stroke-dasharray="3 3"/>
<line x1="42" y1="292" x2="490" y2="292" class="dw-dim" marker-start="url(#sg-a)" marker-end="url(#sg-a)"/><text x="266" y="314" text-anchor="middle" class="dw-acc-t">CLEAR OPENING · NO TRACK IN THE DRIVE</text>
<text x="570" y="296" text-anchor="middle" class="dw-txt">ROLLER TRUCKS + GUARDS</text><line x1="600" y1="284" x2="622" y2="256" class="dw-line" stroke-width=".7"/>
<text x="748" y="320" text-anchor="end" class="dw-txt">UL 325 OPERATOR</text><line x1="720" y1="308" x2="708" y2="272" class="dw-line" stroke-width=".7"/>
</svg>'''

COMS = [
 dict(path='commercial/security/', nav='Security & perimeter', hero='security-razor', op='50% 40%',
      title='Perimeter security fencing.', meta='Commercial Security & Perimeter Fencing in DFW | Conlee Fencing',
      desc='Industrial chain link, anti-climb mesh, barbed wire and razor coil for logistics yards, utilities and data centers across Dallas–Fort Worth.',
      lead='Industrial chain link, anti-climb welded mesh, barbed wire and razor coil for logistics yards, utilities, data centers and equipment storage.',
      facts=[('shield', 'Up to 12 ft'), ('lock', 'Anti-climb options'), ('doc', 'Submittals in 5 days')],
      tiles=[('grid', 'Industrial chain link', '6 to 12 ft, 9- or 6-gauge fabric, heavy schedule 40 framework, installed to ASTM F567.'),
             ('layers', 'Anti-climb welded mesh', 'Tight-aperture welded panels with no finger or toe holds. Hard to cut, hard to climb.'),
             ('alert', 'Barbed wire & razor coil', 'Three-strand barbed arms, single or double coil razor wire, per site security plan.'),
             ('key', 'Gates & access control', 'Cantilever slide gates, card readers and loop detectors integrated with the fence line.'),
             ('target', 'Bollards & guard posts', 'Concrete-filled steel bollards protect gate operators and fence corners from trucks.'),
             ('wrench', 'Service agreements', 'Fence-line inspections and gate maintenance on a quarterly schedule.')],
      spec=[('Fabric', '9-gauge standard; 6-gauge for high security'), ('Framework', 'Schedule 40 galvanized; 4″ terminals, 2-7/8″ line posts'), ('Footings', 'Engineered per height and wind load; 42″+ typical at 8 ft'),
            ('Top', 'Barbed arms, razor coil or anti-climb extension'), ('Bottom', 'Tension wire, or buried fabric and concrete curb at critical sites'), ('Standards', 'ASTM F567 installation; ASTM F1043 framework')],
      gallery=[('security-razor', 'Razor coil on chain link against a blue sky', 'Razor coil, Grand Prairie'), ('razor-wall', 'Razor coil above a wall and chain link', 'Wall-mounted coil'), ('chain-link-padlock', 'Chain link gate with a padlocked latch', 'Pedestrian gate')]),
 dict(path='commercial/ornamental/', nav='Commercial ornamental', hero='iron-brick', op='50% 55%',
      title='Commercial ornamental steel.', meta='Commercial Ornamental Steel Fencing in DFW | Conlee Fencing',
      desc='Commercial and industrial-weight ornamental steel fencing for multifamily, retail, campuses and amenity pools across Dallas–Fort Worth.',
      lead='Commercial- and industrial-weight ornamental steel for multifamily communities, retail centers, campuses and amenity pools. Security that still looks good.',
      facts=[('building', 'Multifamily & retail'), ('pool', 'Amenity pool code'), ('ruler', '4 to 10 ft')],
      tiles=[('building', 'Multifamily perimeters', 'Secure, attractive perimeters with vehicle and pedestrian gates on access control.'),
             ('pool', 'Amenity pools', 'Barriers and gates built to the code for public and semi-public pools.'),
             ('home', 'Retail & hospitality', 'Patio enclosures, dumpster screens and decorative frontage.'),
             ('flag', 'Campuses & parks', 'Schools, churches and municipal parks, with bonding available.'),
             ('layers', 'Industrial weight', 'Heavier pickets and rails, 2-1/2″ and 3″ posts for higher fences and longer spans.'),
             ('brush', 'Custom colors', 'Standard black, bronze and white, or any powder-coat color by specification.')],
      spec=[('Grades', 'Commercial and industrial weight'), ('Pickets', '3/4″ or 1″ square'), ('Posts', '2-1/2″ to 4″ square'), ('Panels', '8 ft wide, rackable; custom heights'),
            ('Finish', 'Galvanized, e-coated and powder-coated'), ('Gates', 'Welded, operator-ready, with panic hardware where required')],
      gallery=[('iron-brick', 'Steel fence in front of brick townhomes', 'Townhome community'), ('ornamental-steel-row', 'Black steel fence along a sidewalk', 'Streetscape frontage'), ('pool-portrait', 'Amenity pool', 'Amenity pool enclosure')]),
 dict(path='commercial/access-control/', nav='Gates & access control', hero='sliding-gate', op='50% 55%',
      title='Gates and access control.', meta='Commercial Gates & Access Control in DFW | Conlee Fencing',
      desc='Cantilever and V-track slide gates, swing gates, barrier arms, card readers and telephone entry, installed to UL 325 and ASTM F2200 across DFW.',
      lead='Cantilever and V-track slide gates, swing gates, barrier arms, pedestrian gates and entry systems. Designed, built, automated and serviced by one company.',
      facts=[('gate', 'Openings to 40 ft'), ('keypad', 'Card, code & phone entry'), ('shield', 'UL 325 + ASTM F2200')],
      tiles=[('gate', 'Cantilever slide gates', 'No track in the drive, so nothing to clog or freeze. Our standard for wide commercial openings.'),
             ('arrow', 'V-track slide gates', 'An economical option where the drive surface is level, paved and kept clear.'),
             ('home', 'Swing gates', 'Single and double swing gates for entries where there’s room for the swing.'),
             ('flag', 'Barrier arms', 'Fast-cycling arms for parking control, often paired with a slide gate.'),
             ('keypad', 'Entry systems', 'Keypads, proximity cards, cloud-based telephone entry and vehicle tags.'),
             ('alert', 'Fire & emergency access', 'Knox key switches and emergency vehicle access as your fire marshal requires.')],
      spec=[('Gate construction', 'ASTM F2200: no openings that pass a 2-1/4″ sphere within reach of rollers and guides'), ('Operators', 'UL 325 listed, sized to gate weight and cycle count'),
            ('Entrapment protection', 'Monitored photo eyes and edge sensors on every hazard zone'), ('Signage', 'Warning signs both sides, per UL 325'), ('Loops', 'Exit and safety loops cut and sealed'), ('Service', 'Preventive maintenance agreements available')],
      gallery=[('sliding-gate', 'Custom panel slide gate', 'Custom panel slide gate'), ('estate-iron-gate', 'Ornamental steel drive gate', 'Swing drive gate'), ('gate-shadows', 'Steel gate casting shadows', 'Pedestrian gate')]),
 dict(path='commercial/builders/', nav='Builders, HOAs & multifamily', hero='backyard-privacy', op='50% 65%',
      title='Production fencing for builders, HOAs and multifamily.', meta='Builder, HOA & Multifamily Fencing Programs in DFW | Conlee Fencing',
      desc='Fence-to-close programs for home builders, HOA common-area and perimeter fencing, and multifamily projects across Dallas–Fort Worth.',
      lead='Fence-to-close programs for home builders, perimeter and common-area fencing for HOAs and master-planned communities, and multifamily packages.',
      facts=[('home', 'Lot-by-lot release'), ('clock', '5-day lot turnaround'), ('users', 'Dedicated crews')],
      tiles=[('home', 'Builder programs', 'Pricing by plan and lot type, released lot by lot through your portal, built in 5 business days.'),
             ('users', 'Dedicated crews', 'The same crews on your communities, so standards and details stay consistent.'),
             ('check-c', '48-hour punch', 'Punch items closed within two business days of notice.'),
             ('map', 'HOA perimeters', 'Board-on-board perimeters, screening and common-area fencing to HOA spec.'),
             ('building', 'Multifamily packages', 'Perimeter, pool, dog park, dumpster enclosures and gates on one contract.'),
             ('doc', 'Clean paperwork', 'Lien waivers, COIs and invoices matched to POs.')],
      spec=[('Release', 'Builder portal or PO by lot'), ('Turnaround', '5 business days from release'), ('Punch', '48 hours'), ('Materials', 'Stocked by community spec'),
            ('Insurance', '$2M GL, auto, umbrella and workers’ comp'), ('Billing', 'By lot, by phase or AIA progress billing')],
      gallery=[('backyard-privacy', 'Cedar privacy fencing around a back yard', 'Production cedar, Celina'), ('black-stained-wood', 'Cedar privacy boards stained semi-solid black', 'Stained privacy, Frisco'), ('white-fence-farmhouse', 'White picket fence in front of a new home', 'Model home picket')]),
 dict(path='commercial/sports-temporary/', nav='Sports & temporary', hero='tennis-court', op='50% 50%',
      title='Sports, recreation and temporary fencing.', meta='Sports, Tennis & Temporary Construction Fencing in DFW | Conlee Fencing',
      desc='Backstops, tennis and pickleball court fencing, field perimeters and temporary construction fence rental across Dallas–Fort Worth.',
      lead='Backstops, tennis and pickleball enclosures, field perimeters and windscreen, plus temporary construction fence and crowd control on rental.',
      facts=[('flag', 'Courts & fields'), ('cal', 'Monthly rentals'), ('truck', 'Fast mobilization')],
      tiles=[('flag', 'Backstops & fields', 'Baseball and softball backstops, outfield fence with safety cap, field perimeters.'),
             ('grid', 'Tennis & pickleball', '10 ft court enclosures with windscreen, gates and divider netting.'),
             ('users', 'Parks & schools', 'Playground and campus fencing with bonding available.'),
             ('alert', 'Temporary construction fence', 'Panels on stands or driven posts, with screen and branding.'),
             ('users', 'Events & crowd control', 'Short-term panels and barricades delivered and removed on schedule.'),
             ('wrench', 'Resurfacing coordination', 'Fence work scheduled around court resurfacing and lighting contractors.')],
      spec=[('Court fence', '10 ft, 9-gauge black vinyl-coated, 2-3/8″ line posts'), ('Windscreen', 'Custom color and logo, grommeted'), ('Backstops', 'Engineered per height and wind load'), ('Temporary panels', '6 × 12 ft on weighted stands or driven posts'),
            ('Rental terms', 'Monthly, with delivery, install and removal'), ('Screen & branding', 'Printed mesh on request')],
      gallery=[('tennis-court', 'Tennis court fencing', 'Court enclosure, Mansfield'), ('sports-courts', 'Fenced sports courts', 'Multi-court complex'), ('construction-sign', 'Temporary construction fence with a sign', 'Temporary fence')]),
]

def com_page(m):
    crumbs = [('Home', '/'), ('Commercial', '/commercial/'), (m['nav'], None)]
    acts = btn('Invite us to bid', '/commercial/bid/', 'primary', 'arrow') + btn('Call ' + CO['phone_c'], 'tel:' + CO['tel_c'], 'ghost', lead_icon='phone')
    body = phero(m['title'], m['lead'], crumbs, m['hero'], m['op'], m['facts'], acts, eb='Commercial · ' + m['nav'])
    extra = ''
    if m['path'] == 'commercial/access-control/':
        extra = f'''<section class="band" aria-labelledby="h-sg"><div class="wrap"><div class="split top wide-r">
<div>{eyebrow("Detail 07")}<h2 id="h-sg">Why we build cantilever.</h2><p class="lead mt-2">A cantilever gate hangs from roller trucks on posts beside the opening. Nothing touches the drive, so there is no track to clog with gravel or ice and no wheel to wear out under truck traffic.</p>
{checks(["Openings up to 40 ft in a single gate", "Counterbalance tail about half the opening", "Enclosed rollers with guards against pinch points", "Monitored photo eyes and edge sensors"])}</div>
<div class="draw" data-rv><div class="draw-t"><span>Cantilever slide gate · elevation</span><span>Not to scale</span></div>{slide_gate_svg()}</div></div></div></section>'''
    body += f'''<section class="band" aria-labelledby="h-s"><div class="wrap">{sh("Capabilities", "What we install.", "Fabricated in our welding shop in Grand Prairie and installed by our own commercial crews.")}{tiles(m["tiles"])}</div></section>
{extra}<section class="band ink slats" aria-labelledby="h-sp"><div class="wrap"><div class="split top">
<div>{eyebrow("Specification")}<h2 id="h-sp">Built to spec, documented to close.</h2><p class="lead mt-2">Shop drawings and product data within five business days of award. O&amp;M manuals, warranties and as-builts at closeout.</p>
<div class="actions">{btn("Send plans to the bid desk", "/commercial/bid/", "primary", "arrow")}</div></div><div data-rv>{spec(m["spec"])}</div></div></div></section>
<section class="band tight stone" aria-label="Project photos"><div class="wrap">{strip(m["gallery"])}</div></section>
<section class="band" aria-label="Related"><div class="wrap">{rel([(t, h) for t, h, d, i in COM if h != '/' + m["path"]][:4])}</div></section>
{cta_com()}'''
    return dict(path=m['path'], title=m['meta'], desc=m['desc'], body=body, crumbs=crumbs, og=m['hero'])

def cta_com():
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="wrap cta-in"><div>{eyebrow("Commercial estimating")}<h2 id="cta-h">Send us the plans.</h2>
<p class="lead">Bid invitations, plans and specs go straight to our commercial estimating team. Most bids are returned within five business days, with clarifications and alternates spelled out.</p>
<div class="cta-ph"><a href="tel:{CO["tel_c"]}">{ico("phone")}{CO["phone_c"]}</a><span>Mon–Fri 7–5</span></div>
<div class="actions">{btn("Open the bid desk", "/commercial/bid/", "light", "arrow")}{btn("Commercial overview", "/commercial/", "ghost")}</div></div>
<div class="prequal">{ico("doc")}<h3>Prequalification package</h3><p>Available on request, same business day.</p><ul>{"".join(f"<li>{ico('check')}{x}</li>" for x in ["W-9 and certificate of insurance", "EMR letter: 0.78 (three-year)", "Written safety program, OSHA 30 supervisors", "Bonding letter: single and aggregate capacity", "Project references by market"])}</ul></div></div></section>'''

def hub():
    crumbs = [('Home', '/'), ('Commercial', None)]
    markets = [('truck', 'Industrial & logistics', 'Truck yards, distribution centers and laydown yards along I-20, I-30 and SH-161.'),
               ('building', 'Multifamily', 'Perimeter, pool, dog park and access-controlled gates.'),
               ('home', 'Home builders & HOAs', 'Fence-to-close programs and master-planned community perimeters.'),
               ('flag', 'Schools, parks & municipal', 'Campus fencing, athletic facilities and park projects. Bonding available.'),
               ('target', 'Utilities & data centers', 'Anti-climb perimeters and controlled entries for critical sites.'),
               ('users', 'Retail, churches & hospitality', 'Ornamental frontage, patio enclosures and screening.')]
    projs = [('Logistics yard', 'Grand Prairie', '6,200 LF 8 ft industrial chain link with razor coil; two 36 ft cantilever gates with card access'),
             ('Multifamily community', 'Frisco', '2,800 LF commercial ornamental steel; four vehicle gates and eight pedestrian gates on access control'),
             ('Master-planned community', 'Celina', '4,100 LF board-on-board cedar perimeter with steel posts and masonry column tie-ins'),
             ('ISD athletic complex', 'Mansfield', 'Two backstops, 1,400 LF field perimeter, eight tennis courts with windscreen'),
             ('Data center campus', 'Red Oak', '3,500 LF anti-climb welded mesh, three slide gates, guard booth tie-in')]
    pr = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in projs)
    body = phero('Commercial fencing, gates and access control.', 'A fencing subcontractor that bids clean, submits on time, mobilizes when we say and closes out without chasing. Self-performed by our own crews since 1996.', crumbs,
                 'security-razor', '50% 40%', [('doc', 'Bids in 5 business days'), ('shield', 'Bonding available'), ('hat', 'EMR 0.78')],
                 btn('Invite us to bid', '/commercial/bid/', 'primary', 'arrow') + btn('Call ' + CO['phone_c'], 'tel:' + CO['tel_c'], 'ghost', lead_icon='phone'), eb='Commercial division')
    cards = ''.join(f'<a class="mega-l svc" href="{h}" data-rv><span class="mi">{ico(i)}</span><span><b>{t}</b><span>{d}</span></span></a>' for t, h, d, i in COM)
    body += f'''<section class="band tight white" aria-label="Commercial at a glance"><div class="wrap">{stats([("1,900<small>+</small>", "Commercial projects completed"), ("0.78", "Three-year EMR"), ("40<small>ft</small>", "Single-gate openings, fabricated in-house"), ("5<small>day</small>", "Typical bid turnaround")])}</div></section>
<section class="band" aria-labelledby="h-svc"><div class="wrap">{sh("Services", "What the commercial division does.")}<div class="svcs" id="h-svc">{cards}</div></div></section>
<section class="band stone" aria-labelledby="h-mk"><div class="wrap">{sh("Markets", "Who we build for.")}{tiles(markets)}</div></section>
<section class="band" aria-labelledby="h-pj"><div class="wrap">{sh("Sample projects", "Recent commercial work.", "Representative projects for this concept site.")}
<div class="table-wrap" data-rv><table class="cmp"><caption class="sr">Recent commercial projects</caption><thead><tr><th scope="col">Project</th><th scope="col">City</th><th scope="col">Scope</th></tr></thead><tbody>{pr}</tbody></table></div></div></section>
<section class="band ink slats" aria-labelledby="h-gc"><div class="wrap">{sh("For general contractors", "How we work with your team.", "One project manager from bid to closeout, with a superintendent on site for every mobilization.")}
{steps([("Bid", "Scope, clarifications, alternates and unit prices, by the bid date.", "5 business days"), ("Submittals", "Shop drawings, product data and color samples.", "5 days from award"), ("Mobilize", "Locates, layout and a crew on your schedule.", "On your schedule"), ("Install", "Daily reports and photos; inspections coordinated.", "Per schedule"), ("Closeout", "O&M manuals, warranties, as-builts and lien waivers.", "At substantial completion")])}</div></section>
{cta_com()}'''
    return dict(path='commercial/', title='Commercial Fencing, Gates & Access Control in DFW | Conlee Fencing', desc='Commercial fencing subcontractor serving Dallas–Fort Worth since 1996: security fencing, ornamental steel, gates and access control, builder programs and sports fencing.',
                body=body, crumbs=crumbs, og='security-razor')

def bid_page():
    crumbs = [('Home', '/'), ('Commercial', '/commercial/'), ('Bid desk', None)]
    scope = ''.join(f'<label class="choice sm"><input type="checkbox" name="scope[]" value="{v}"><span><b>{v}</b></span></label>' for v in
                    ['Chain link / security', 'Ornamental steel', 'Wood / builder', 'Gates & operators', 'Access control', 'Sports / courts', 'Temporary fence', 'Other'])
    form = f'''<form class="panel" action="/forms/submit.php" method="post" enctype="multipart/form-data" data-form novalidate>
<h2 class="h3">Bid invitation</h2><p class="mute mt-1 mb-2">Send plans and bid details to commercial estimating. We confirm receipt the same business day.</p>
<input type="hidden" name="form" value="bid"><input type="hidden" name="_t" value="">
<div class="hp" aria-hidden="true"><label>Company website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row"><div class="field"><label for="b-co">Company</label><input id="b-co" name="company" autocomplete="organization" required><span class="err">Please enter your company.</span></div>
<div class="field"><label for="b-n">Your name</label><input id="b-n" name="name" autocomplete="name" required><span class="err">Please enter your name.</span></div></div>
<div class="row"><div class="field"><label for="b-e">Email</label><input id="b-e" name="email" type="email" autocomplete="email" required><span class="err">Please enter a valid email.</span></div>
<div class="field"><label for="b-p">Phone</label><input id="b-p" name="phone" type="tel" autocomplete="tel" inputmode="tel" required data-phone><span class="err">Please enter a phone number.</span></div></div>
<div class="row"><div class="field"><label for="b-pj">Project name</label><input id="b-pj" name="project_name" required><span class="err">Please enter the project name.</span></div>
<div class="field"><label for="b-l">City</label><input id="b-l" name="city" required><span class="err">Please enter the project city.</span></div></div>
<div class="row"><div class="field"><label for="b-d">Bid date</label><input id="b-d" name="bid_date" type="date"></div>
<div class="field"><label for="b-b">Bonding</label><select id="b-b" name="bond"><option>Not required</option><option>Bid bond</option><option>Performance & payment bonds</option><option>Not sure yet</option></select></div></div>
<fieldset><legend>Scope</legend><div class="choices four">{scope}</div></fieldset>
<div class="field"><label for="b-u">Plans link <span class="opt">optional</span></label><input id="b-u" name="plans_url" type="url" placeholder="Link to plan room or file share"><span class="hint">Or attach files below.</span></div>
<div class="field"><span class="lbl">Plans and specs <span class="opt">optional, PDF up to 10 MB each</span></span><div class="drop">{ico("upload")}<div><b>Choose files</b> or drag them here</div><input type="file" name="files[]" multiple accept=".pdf,image/*" aria-label="Attach plans and specs"></div><ul class="drop-list"></ul><span class="err"></span></div>
<div class="field"><label for="b-m">Notes <span class="opt">optional</span></label><textarea id="b-m" name="message" maxlength="3000"></textarea></div>
<button class="btn btn-primary btn-lg" type="submit">Send bid invitation{ico("arrow")}</button>
<div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div></form>'''
    body = phero('Commercial bid desk.', 'Send bid invitations, plans and specs directly to commercial estimating. Prequalification documents go out the same business day.', crumbs, None, eb='Commercial',
                 facts=[('doc', 'Bids in 5 business days'), ('phone', CO['phone_c']), ('shield', 'Bonding available')])
    aside = f'''<div class="cinfo"><div class="cbox">{ico("users")}<div><span>Commercial estimating</span><b>Marcus Webb</b><small>Director, commercial division</small></div></div>
<a class="cbox" href="tel:{CO["tel_c"]}">{ico("phone")}<div><span>Direct line</span><b>{CO["phone_c"]}</b><small>Mon–Fri 7–5</small></div></a>
<div class="prequal light">{ico("doc")}<h3>Prequalification package</h3><ul>{"".join(f"<li>{ico('check')}{x}</li>" for x in ["W-9 and certificate of insurance", "EMR letter (0.78, three-year)", "Safety program and OSHA 30 roster", "Bonding letter", "References by market"])}</ul></div></div>'''
    body += f'<section class="band" aria-label="Bid invitation form"><div class="wrap"><div class="split top wide-r">{aside}{form}</div></div></section>'
    return dict(path='commercial/bid/', title='Commercial Bid Desk | Conlee Fencing', desc='Send bid invitations, plans and specs to Conlee Fencing commercial estimating. Prequalification documents available the same business day.', body=body, crumbs=crumbs)

def gates_page():
    crumbs = [('Home', '/'), ('Gates & automation', None)]
    kinds = [('gate', 'Walk gates that don’t sag', 'Welded steel frames clad in your fence material, hung on heavy adjustable hinges from posts set 4 ft deep.'),
             ('home', 'Double drive gates', 'Two leaves with a drop rod and center stop, for RV, boat and trailer access.'),
             ('arrow', 'Slide gates', 'Cantilever or V-track slide gates where there’s no room for a swing.'),
             ('sliders', 'Gate operators', 'Swing arm, linear, pad-mounted and slide operators, with solar and battery backup options.'),
             ('keypad', 'Entry & access', 'Keypads, remotes, phone app control, intercoms and free-exit vehicle loops.'),
             ('shield', 'Safety built in', 'UL 325 listed operators, ASTM F2200 gate construction, photo eyes and edge sensors.')]
    body = phero('Gates and automation.', 'From a walk gate that closes with one finger to a 40-foot automated slide gate, built in our own welding shop and installed with the safety equipment most installers leave out.', crumbs,
                 'sliding-gate', '50% 55%', [('gate', 'Welded in-house'), ('sliders', 'Operators & entry'), ('shield', 'UL 325 + ASTM F2200')],
                 btn('Get a free estimate', '/estimate/?project=Gate+or+opener', 'primary', 'arrow') + btn('Commercial gates', '/commercial/access-control/', 'ghost'), eb='Gates & automation')
    body += f'''<section class="band" aria-labelledby="h-k"><div class="wrap">{sh("What we build", "Every kind of gate.", "The gate is the only moving part of a fence and the first thing to fail. We build ours as their own structure.")}{tiles(kinds)}</div></section>
<section class="band ink slats" aria-labelledby="h-sag"><div class="wrap"><div class="split">
<div>{eyebrow("Why gates sag")}<h2 id="h-sag">A gate is a cantilever. Build it like one.</h2><p class="lead mt-2">A wood gate hangs its full weight off one post, and that post leans toward the opening a little more every year. Wood frames rack, screws loosen and latches stop lining up.</p>
{checks(["<b>Welded steel frame</b> inside every wood or horizontal gate", "<b>Hinge posts set 4 ft deep</b>, one size heavier than line posts", "<b>Adjustable hinges</b> so we can fine-tune as the gate seats", "<b>Free adjustments for two years</b>, just call"])}</div>
<div data-rv><div class="draw"><div class="draw-t"><span>Cantilever slide gate · elevation</span><span>Not to scale</span></div>{slide_gate_svg()}</div></div>
</div></div></section>
<section class="band" aria-labelledby="h-saf"><div class="wrap"><div class="split top">
<div>{eyebrow("Safety")}<h2 id="h-saf">Automatic gates are machines. We treat them that way.</h2><p class="lead mt-2">An automated gate can weigh more than a car. UL 325 and ASTM F2200 set the rules for how operators and gates protect people from being struck or trapped, and every gate we automate meets both.</p></div>
<div>{spec([("Operator", "UL 325 listed, sized to gate weight, length and daily cycles"), ("Gate", "ASTM F2200: guarded rollers, no openings near pinch points"), ("Sensors", "Monitored photo eyes and edge sensors at each entrapment zone"), ("Pedestrians", "Separate walk gate; people never use the vehicle gate"), ("Signage", "Warning placards on both sides"), ("Power", "Battery backup; manual release for outages")])}</div></div></div></section>
<section class="band tight stone" aria-label="Gate photos"><div class="wrap">{strip([("estate-iron-gate", "Ornamental steel drive gate", "Swing drive gate, Southlake"), ("horizontal-cedar-gate", "Horizontal cedar walk gate", "Steel-framed cedar walk gate"), ("ranch-gate", "Galvanized ranch gate across a gravel drive", "Ranch gate, Parker County")])}</div></section>'''
    fq = [('Can you automate my existing gate?', 'Sometimes. The gate has to be strong enough, swing freely and hang from posts that can carry the operator. We inspect it and tell you whether it can be automated safely or should be rebuilt.'),
          ('Do automated gates work in a power outage?', 'Our operators include battery backup for a number of cycles, and every gate has a manual release.'),
          ('Swing or slide?', 'Swing gates need room to open and a level or gently sloped drive. Slide gates need room along the fence line. We look at your site and recommend the better fit.'),
          ('Can I open the gate from my phone?', 'Yes. Many operators connect to apps for remote opening, guest codes and activity logs.')]
    sink = []
    body += f'<section class="band" aria-labelledby="h-fq"><div class="wrap narrow">{sh("Questions", "Gate questions", center=True)}{faq(fq, sink)}</div></section>{cta_band()}'
    return dict(path='gates/', title='Gates, Gate Operators & Automation in DFW | Conlee Fencing', desc='Walk gates that don’t sag, drive gates, slide gates and UL 325 gate operators with keypads and phone entry. Built in-house in Grand Prairie.',
                body=body, crumbs=crumbs, faq=sink, og='sliding-gate')

def pages():
    return [hub()] + [com_page(m) for m in COMS] + [bid_page(), gates_page()]
