from kit import *

AUTHOR = 'Dana Whitfield, AFA Certified Fence Contractor'

def article(slug, nav, title, lead, image, op, mins, sections, rel_slugs, meta, desc, faqs=None):
    crumbs = [('Home', '/'), ('Resources', '/resources/'), (nav, None)]
    toc = ''.join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in sections)
    prose = ''.join(f'<h2 id="{i}">{h}</h2>{c}' for i, h, c in sections)
    sink = []
    if faqs:
        prose += '<h2 id="questions">Common questions</h2>' + faq(faqs, sink)
        toc += '<li><a href="#questions">Common questions</a></li>'
    body = phero(title, lead, crumbs, image, op, [('clock', f'{mins} min read'), ('users', AUTHOR), ('cal', 'Updated Dec 2026')], eb='Homeowner guide')
    tcta = f'<div class="toc-cta"><b>Talk it through on site.</b><p>Free estimates, written proposals in 48 hours.</p>{btn("Free estimate", "/estimate/", "primary", "arrow", "sm")}</div>'
    others = [r for r in RESOURCES if r[1] != f'/resources/{slug}/' and r[1] in [f'/resources/{x}/' for x in rel_slugs]]
    body += f'''<section class="band" aria-label="Article"><div class="wrap"><div class="art">
<aside><nav class="toc" aria-label="On this page"><b>On this page</b><ol>{toc}</ol>{tcta}</nav></aside>
<article class="prose">{prose}<div class="byline"><span class="av">DW</span><div><b>{AUTHOR}</b><span>Estimating manager at Conlee Fencing. Has walked more than 9,000 DFW property lines.</span></div></div></article>
</div></div></section>
<section class="band stone" aria-labelledby="h-more"><div class="wrap">{sh("Keep reading", "More from the resource center.", "", link("All guides", "/resources/"))}{rel([(t, h) for t, h, d, i in others])}</div></section>{cta_band()}'''
    return dict(path=f'resources/{slug}/', title=meta, desc=desc, body=body, crumbs=crumbs, faq=sink, og=image)

def cmp_table():
    rows = [('Cedar privacy', 'Privacy, HOA neighborhoods', '15–20 yrs', 'Stain every 2–3 yrs', 2), ('Horizontal cedar', 'Modern privacy, curb appeal', '15–20 yrs', 'Stain every 2–3 yrs', 3),
            ('Ornamental steel', 'Front yards, pools, security', '25+ yrs', 'Touch up scratches', 3), ('Aluminum', 'Pools, lakes, accents', '30+ yrs', 'Rinse', 3),
            ('Vinyl', 'Low-maintenance privacy', '20–30 yrs', 'Wash', 3), ('Chain link', 'Dogs, acreage, budget', '20+ yrs', 'None', 1)]
    d = lambda n: '<span class="dots" aria-label="' + f'{n} of 4' + '">' + ''.join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(4)) + '</span>'
    tr = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{e}</td><td>{d(f)}</td></tr>' for a, b, c, e, f in rows)
    return f'<div class="table-wrap"><table class="cmp"><caption class="sr">Fence materials for North Texas</caption><thead><tr><th scope="col">Material</th><th scope="col">Best for</th><th scope="col">Lifespan</th><th scope="col">Upkeep</th><th scope="col">Relative cost</th></tr></thead><tbody>{tr}</tbody></table></div>'

def g_choosing():
    S = [('job', 'Start with the job the fence has to do', '''<p>Most people start with a look. Start with the job instead, because the job narrows the choice faster than any photo:</p>
<ul><li><b>Privacy</b> means a solid fence: board-on-board cedar, horizontal cedar or vinyl privacy.</li><li><b>Pets</b> means height, no gaps at the bottom and gates that latch every time. Diggers need a kickboard or a buried wire.</li>
<li><b>A pool</b> means a code-compliant barrier: usually aluminum or steel, at least 48 inches tall, with self-closing, self-latching gates.</li><li><b>Security</b> means steel, height and an anti-climb top.</li><li><b>Curb appeal</b> in a front yard usually means a low ornamental or picket fence, because most cities limit front-yard height.</li></ul>'''),
         ('climate', 'What North Texas does to a fence', '''<p>Every material on this page has to survive four things that are especially hard in DFW:</p>
<ul><li><b>Expansive clay</b> that swells when wet and shrinks when dry, pushing posts out of plumb. This is the main reason fences lean here. See <a href="/resources/clay-soil-posts/">why fences lean in DFW</a>.</li>
<li><b>Wind.</b> A 6-foot privacy fence is a sail. Spring straight-line winds and thunderstorm gusts load every post.</li><li><b>Sun.</b> UV grays bare cedar within a year and heats dark vinyl until it moves.</li><li><b>Sprinklers.</b> Daily overspray stains wood and rusts unprotected steel at the base.</li></ul>
<p>In parts of Tarrant, Parker and Johnson counties, limestone a foot or two down adds a fifth: holes need rock augers or core drills, which affects schedule and cost.</p>'''),
         ('materials', 'The materials, honestly', cmp_table() + '''<p><b>Cedar</b> is the DFW default: private, affordable and easy for HOAs to approve. It needs stain to keep its color. <b>Horizontal cedar</b> is the modern version and needs closer post spacing to stay flat.
<b>Ornamental steel</b> is strong and open; <b>aluminum</b> looks similar, can’t rust and costs less, but isn’t a security fence. <b>Vinyl</b> never needs stain but should be light-colored here and reinforced with steel. <b>Chain link</b> is the practical choice, and black-coated chain link looks far better than bare galvanized.</p>
<p>Composite and steel-framed panel systems are also available. They cost noticeably more and are worth it mainly where you want a modern look with very little upkeep.</p>'''),
         ('rules', 'Height, setbacks and the rules', '''<p>Most DFW cities allow fences up to 8 feet in back and side yards and around 4 feet in front yards, with lower limits in corner “sight triangles” where a fence could block drivers’ view. HOAs often add their own rules on height, material, stain color and which side faces out.</p>
<p>Your estimator checks both before writing your proposal. For details, read our guides to <a href="/resources/permits-property-lines/">permits and property lines</a> and <a href="/resources/hoa-approval/">HOA approval</a>.</p>'''),
         ('cost', 'What drives the price', '''<p>We don’t quote over the phone because the same material can vary widely in price from yard to yard. These are the things that move the number:</p>
<ul><li>Length and height (8-ft fences need more posts and a fourth rail)</li><li>Number and type of gates, especially drive gates and operators</li><li>Removal of an old fence and its concrete footings</li><li>Slope, which means stepping or racking panels</li><li>Rock, roots and tight access</li><li>Upgrades like cap and trim, kickboards, post wraps and stain</li></ul>
<div class="callout"><b>Our advice</b>Compare proposals line by line, not total to total. Ask every contractor what posts they use, how deep the holes are, and whether their own employees will build it.</div>''')]
    fq = [('What’s the longest-lasting fence for DFW?', 'Aluminum and powder-coated steel last the longest with the least care. For privacy, cedar on steel posts or vinyl reinforced with steel will both last decades of structure; cedar pickets need replacing sooner than the posts.'),
          ('What fence adds the most value to a home?', 'A well-built fence that matches the neighborhood. In most DFW subdivisions that’s board-on-board cedar with cap and trim, or horizontal cedar on newer homes.')]
    return article('choosing-a-fence', 'Choosing a fence', 'Choosing a fence for North Texas.', 'Materials compared honestly, for the soil, wind and sun we actually have. Written by our estimating manager.',
                   'white-picket-house', '50% 60%', 7, S, ['clay-soil-posts', 'hoa-approval', 'cedar-care'], 'Choosing a Fence for North Texas: Materials Compared | Conlee Fencing',
                   'Cedar, horizontal, steel, aluminum, vinyl or chain link? How each holds up to DFW clay, wind and sun, and what drives the cost.', fq)

def g_hoa():
    S = [('what', 'What your HOA will ask for', '''<p>Architectural control committees (ACCs) in DFW ask for nearly the same packet. Expect to provide:</p>
<ul><li>The HOA’s application form, signed by the owner</li><li>A site plan or plat showing where the fence will go, with dimensions</li><li>Style, height and material, often with a photo or drawing</li><li>Stain color, sometimes with a physical sample</li><li>Which side faces out (the “good side”)</li><li>Gate locations and any changes at the front-yard return</li></ul>'''),
         ('time', 'How long it takes', '''<p>Most DFW HOAs respond within two to six weeks. Some meet monthly, so timing your submission to their calendar matters. Your covenants say how long the committee has to respond and what happens if it doesn’t.</p>
<div class="callout"><b>Don’t build first</b>Building before approval can mean fines or being required to change or remove the fence. We schedule installation after your approval letter is in hand.</div>'''),
         ('rejections', 'Why applications get rejected', '''<ul><li><b>Height</b> over the HOA limit, especially at the front-yard return</li><li><b>Good side facing in</b> when the rules require it facing out</li><li><b>Stain color</b> not on the approved list</li><li><b>Material</b> not allowed, such as chain link in a front-facing yard</li><li><b>Incomplete site plans</b> without dimensions or property lines</li></ul>'''),
         ('packet', 'How we prepare the packet', '''<p>Your estimator collects your HOA’s rules during the estimate. With your proposal, we prepare the packet: a dimensioned site plan, a scaled elevation drawing of the style, material specifications and a stain sample board if your HOA wants one. You review it, sign the application and submit it, or we submit it for you where the HOA allows.</p>
<p>If the committee asks for changes, we revise the drawing at no charge.</p>''')]
    fq = [('Can my HOA require a specific stain color?', 'Many do, and they often publish an approved list. We can match most approved colors with an oil-based stain.'),
          ('Do I need HOA approval to replace an existing fence with the same thing?', 'Often yes. Many covenants treat any replacement as a modification. A quick email to your management company avoids surprises.')]
    return article('hoa-approval', 'HOA approval', 'HOA approval, step by step.', 'What your architectural committee will ask for, how long it takes, why applications get rejected and how we prepare the packet for you.',
                   'white-picket-brick', '50% 60%', 5, S, ['permits-property-lines', 'choosing-a-fence', 'cedar-care'], 'Fence HOA Approval in DFW: Step by Step | Conlee Fencing',
                   'What DFW HOAs ask for in a fence application, how long approval takes, common reasons for rejection and how we prepare your packet.', fq)

def g_permits():
    S = [('permit', 'Do you need a permit?', '''<p>It depends on the city. Some DFW cities require a permit for every new or replacement fence, some only above a certain height, and some only in front yards or near streets. Pool barriers are inspected almost everywhere.</p>
<p>Where a permit is required, we pull it, include the fee in your proposal and schedule any inspection.</p>'''),
         ('lines', 'Finding your property line', '''<p>Your survey (usually in your closing documents) shows the lot lines. Iron pins at the corners mark them on the ground, though they’re often buried or missing. We build on the line you show us, typically a few inches inside it.</p>
<div class="callout"><b>When in doubt, survey</b>If the line is disputed, pins are missing, or the old fence looks off, a pin survey costs far less than moving a fence. We’ll recommend one if anything looks wrong.</div>
<p>Shared fences are common. Neighbors often split the cost of a fence on the line; we can address one proposal to both households and split the invoice.</p>'''),
         ('easements', 'Easements and alleys', '''<p>Many DFW lots have utility easements along the alley or rear lot line, and some have drainage easements. Fences are generally allowed in utility easements, but utilities can remove them to reach their lines and usually won’t rebuild them. Fences in drainage easements must not block water flow.</p>'''),
         ('setbacks', 'Setbacks and sight triangles', '''<p>Front-yard fences are usually limited to about 4 feet. Corner lots have “sight triangles” near intersections and driveways where solid fences above about 3 feet aren’t allowed, so drivers can see. We check your plat and city code before drawing the fence line.</p>'''),
         ('811', 'Call 811 before anyone digs', '''<p>Texas law requires excavators to request utility locates through Texas 811 at least two business days before digging. Utilities mark their lines with paint and flags. We make the request for every project.</p>
<p>811 doesn’t mark private lines: sprinklers, landscape lighting, pool equipment lines and gas lines to grills or outbuildings. Tell your estimator where they are, and our crews probe and hand-dig near them.</p>''')]
    return article('permits-property-lines', 'Permits & property lines', 'Permits, property lines and 811.', 'Surveys, easements, setbacks, sight triangles and utility locates: what to check before a single post hole is dug.',
                   'ranch-gate', '50% 60%', 6, S, ['hoa-approval', 'choosing-a-fence', 'clay-soil-posts'], 'Fence Permits, Property Lines & 811 in DFW | Conlee Fencing',
                   'Do you need a fence permit in DFW? How to find your property line, what easements and sight triangles mean, and why we call 811 before digging.')

def g_clay():
    S = [('soil', 'The soil under your yard', '''<p>Much of Dallas–Fort Worth sits on expansive clay, especially across the Blackland Prairie east of I-35. These soils swell when they absorb water and shrink as they dry. In a dry August you can find cracks in a lawn wide enough to lose a pen in; after a wet spring the same ground has heaved upward.</p>
<p>A fence post is a lever stuck into that moving ground. Every cycle pushes it a little, and the 6-foot fence above it, catching wind like a sail, pushes back.</p>'''),
         ('fail', 'How posts fail', '''<p>Most leaning fences in DFW fail in one of three ways:</p>
<ul><li><b>Rot at the ground line.</b> Wood posts rot fastest right at grade, where air and moisture meet. A concrete collar poured around a wood post often makes it worse by holding water against the wood.</li>
<li><b>Shallow footings.</b> A post set 18 to 24 inches deep sits in the zone where clay moves most. Heave lifts and tilts the whole footing.</li>
<li><b>Wind load.</b> An 8-ft section of 6-ft privacy fence presents 48 square feet to the wind. Spaced too far apart, posts rack over in the first big storm.</li></ul>'''),
         ('fix', 'What actually works', '<div class="draw"><div class="draw-t"><span>Detail 01 · Line post in clay</span><span>Not to scale</span></div>' + post_section() + '''</div>
<ul><li><b>Galvanized steel posts</b>, which can’t rot at the ground line</li><li><b>36-inch depth</b>, below the most active layer of clay</li><li><b>A belled bottom</b> that locks the footing against being lifted</li><li><b>A crowned top</b> that sheds water away from the post</li><li><b>A gravel base</b> so the hole drains</li><li><b>Closer spacing</b>: 8 ft on center for 6-ft fences, 6 ft for 8-ft and horizontal fences</li></ul>'''),
         ('check', 'Is your fence failing?', '''<p>Walk your fence and look for:</p><ul><li>Posts leaning more than an inch over four feet</li><li>Sections that move when you push the top rail</li><li>Soft or dark wood at the base of posts</li><li>Cracked or lifted concrete collars</li><li>Gates that no longer latch</li></ul>
<p>If only a few posts are failing and the pickets are sound, a <a href="/residential/repair-staining/">steel post retrofit</a> can save the fence. If many are, replacement is usually the better value.</p>
<div class="callout dark"><b>The Straight Post Guarantee</b>Because we build this way, we guarantee it: if a post we set leans more than 1 inch out of plumb within 10 years, we reset it free.</div>''')]
    fq = [('Isn’t a concrete footing enough on its own?', 'Concrete helps, but depth and shape matter more. A shallow cylinder of concrete moves with the clay. A deeper, belled footing below the active layer resists it.'),
          ('Do steel posts rust in the ground?', 'Hot-dip galvanized posts set in concrete with a crowned top last for decades in DFW soils. The zinc coating protects the steel where it meets the concrete.')]
    return article('clay-soil-posts', 'Why fences lean', 'Why fences lean in DFW.', 'Expansive clay, shallow holes and wood posts. What happens underground, and how to build a fence that stays straight.',
                   'concrete-footing', '50% 40%', 6, S, ['choosing-a-fence', 'storm-damage', 'cedar-care'], 'Why Fences Lean in Dallas–Fort Worth: Clay Soil & Posts | Conlee Fencing',
                   'Why DFW fences lean: expansive clay, rot at the ground line and shallow footings. How steel posts in 36-inch belled footings stay straight.', fq)

def g_cedar():
    sw = ''.join(f'<li><i style="--c:{c}"></i><b>{n}</b></li>' for n, c in [('Natural cedar', '#C8935F'), ('Cedar tone', '#B06A38'), ('Redwood', '#8A4530'), ('Dark walnut', '#5B3E2A'), ('Driftwood gray', '#8F8A82'), ('Semi-solid black', '#2B2C2D')])
    S = [('gray', 'Why cedar turns gray', '''<p>Sunlight breaks down lignin, the compound that holds wood fibers together and gives cedar its color. The surface fibers loosen and weather to silver-gray. In North Texas sun, unprotected cedar grays within a year. The wood underneath is fine; it’s a surface change.</p>'''),
         ('when', 'When to stain a new fence', '''<p>New cedar needs to dry before it will absorb stain evenly. In summer that’s typically 3 to 6 weeks after installation; longer in cool, wet weather. Sprinkle water on a picket: if it soaks in within a few minutes, the wood is ready.</p>'''),
         ('types', 'Which stain lasts', '''<ul><li><b>Oil-based semi-transparent</b> penetrates the wood, shows the grain and wears away gradually rather than peeling. This is what we recommend and use.</li><li><b>Semi-solid</b> carries more pigment, hides more grain and protects longer from UV.</li><li><b>Solid stains and paint</b> form a film that can peel and is hard to redo.</li><li><b>Clear sealers</b> repel water but block little UV, so the wood grays anyway.</li></ul>
<p>More pigment means more UV protection. Natural tones look beautiful but fade sooner than cedar tone, redwood or walnut.</p><ul class="swl">''' + sw + '</ul>'),
         ('schedule', 'A realistic schedule', '''<p>Plan to restain every 2 to 3 years on sunny south- and west-facing runs, and every 3 to 4 years in shade. When water stops beading on the surface and the color has faded noticeably, it’s time.</p>'''),
         ('diy', 'DIY or hire it out?', '''<p>Staining a fence yourself is very doable with a pump sprayer and a brush. The keys: clean first, let the wood dry 48 hours, mask everything nearby, spray, then back-brush to work the stain in. Watch the wind: overspray travels to cars and windows.</p>
<p>Our stain crews use low-pressure washing, a brightener, and spray-and-brush application, and usually finish an average fence in one day. See <a href="/residential/repair-staining/">cleaning and staining</a>.</p>
<div class="callout"><b>Check your sprinklers</b>Hard-water overspray leaves white and dark stains on the bottom of pickets. Adjust heads to spray away from the fence.</div>''')]
    return article('cedar-care', 'Cedar care', 'Cedar care in Texas sun.', 'Why cedar grays, which stains last, when to stain a new fence and a realistic restaining schedule for North Texas.',
                   'cedar-pickets', '50% 40%', 5, S, ['choosing-a-fence', 'clay-soil-posts', 'hoa-approval'], 'Cedar Fence Staining & Care in Texas | Conlee Fencing',
                   'Why cedar fences turn gray, which stains last in North Texas sun, when to stain a new fence and how often to restain.')

def g_storm():
    S = [('safety', 'Safety first', '''<ul><li><b>Stay away from downed power lines</b>, including lines tangled in a fence. Call your electric utility and 911.</li><li><b>Bring pets inside</b> until the yard is secure.</li><li><b>Restore pool barriers first.</b> A damaged fence around a pool is a drowning risk. Keep children away and set up a temporary barrier immediately.</li></ul>'''),
         ('document', 'Document the damage', '''<p>Before anything is moved, take photos: wide shots of each damaged run, close-ups of broken posts and footings, and anything that fell on the fence, like a tree limb. Note the date and time of the storm. Older photos of the fence before the storm help too.</p>'''),
         ('insurance', 'Insurance basics', '''<p>Most homeowner’s policies cover fences under “other structures” for wind and falling trees, subject to your deductible. Call your insurer to open a claim. An adjuster will want measurements and a line-item repair estimate.</p>
<p>We provide photos, measurements and a line-item estimate in a format adjusters can work with.</p>'''),
         ('temporary', 'Temporary fixes', '''<p>Brace leaning sections with 2×4s staked into the ground, tie loose panels together, and close gaps for pets. For larger openings, we can set temporary fence panels until the repair is built.</p>'''),
         ('chasers', 'Watch out for storm chasers', '''<p>After big storms, out-of-town crews knock on doors. Before you hire anyone, ask for a local address, proof of insurance and references. Be wary of anyone asking for a large payment before work begins or offering to “handle” your deductible.</p>
<div class="callout dark"><b>Existing customers first</b>After a major storm, Conlee customers get priority scheduling for make-safe and repairs.</div>''')]
    return article('storm-damage', 'After a windstorm', 'After a windstorm.', 'Safety, photos, insurance and temporary fixes: what to do first when a storm takes down your fence.',
                   'weathered-pickets', '50% 55%', 4, S, ['clay-soil-posts', 'choosing-a-fence', 'permits-property-lines'], 'Fence Storm Damage: What to Do First | Conlee Fencing',
                   'What to do when a storm damages your fence: safety, documenting damage, insurance claims, temporary fixes and avoiding storm chasers.')

FAQ_GROUPS = [
 ('planning', 'Planning & pricing', [
  ('How much does a fence cost?', 'It depends on length, height, material, gates, slope and removal. An estimator measures on site and you receive a written, line-item proposal with a firm price, usually within 48 hours. Estimates are free.'),
  ('Why won’t you quote over the phone?', 'Because two fences of the same length can differ a lot in cost once you account for slope, removal, rock, access and gates. A measured proposal is a price you can rely on.'),
  ('How long is a proposal good for?', 'Thirty days. After that we re-check material prices before you sign.'),
  ('Do you require a deposit?', 'A 25% deposit orders materials and schedules your installation. The balance is due after the final walkthrough.'),
  ('Do you offer financing?', 'Yes, through a third-party lending partner, with plans from 12 months same-as-cash to 120 months. Checking options uses a soft credit inquiry.'),
  ('Can my neighbor and I split the cost?', 'Yes. We can address one proposal to both households and split the invoice.'),
  ('What’s the best time of year to build?', 'Any time. Spring is busiest, so lead times are longer. Late fall and winter are often fastest to schedule.'),
  ('How far in advance should I call?', 'Two to four weeks ahead is typical, plus time for HOA approval if you need it.')]),
 ('materials', 'Materials', [
  ('What fence lasts longest in DFW?', 'Aluminum and powder-coated steel last longest with least care. For privacy, cedar on steel posts or steel-reinforced vinyl.'),
  ('Why steel posts on a wood fence?', 'Wood posts rot at the ground line and lean in clay. Galvanized steel set 36 inches deep stays straight.'),
  ('Board-on-board or side-by-side?', 'Board-on-board stays fully private as cedar shrinks. Side-by-side costs less and opens small gaps.'),
  ('Is pine a good fence wood?', 'Pressure-treated pine is strong but warps and checks more than cedar. We use it for kickboards and some rails, and cedar for pickets.'),
  ('Will vinyl hold up in Texas heat?', 'Light-colored, UV-stabilized vinyl over steel posts does well. Avoid dark vinyl.'),
  ('Steel or aluminum?', 'Steel for strength and security; aluminum for pools, lakes and low maintenance.'),
  ('Do you install composite fencing?', 'Yes, on request. It costs more and suits modern designs where very low upkeep matters.'),
  ('What is a kickboard?', 'A pressure-treated board along the bottom of a wood fence that keeps pickets off wet soil and stops dogs from digging out.')]),
 ('rules', 'Permits, HOAs & property lines', [
  ('Do I need a permit?', 'It depends on your city. Where one is required, we pull it and include the fee.'),
  ('Do you handle HOA approval?', 'We prepare the full packet: site plan, drawing, specs and stain sample. You sign and submit, or we submit where allowed.'),
  ('How tall can my fence be?', 'Usually 8 ft in back yards and about 4 ft in front yards, with lower limits at corners. HOAs often set their own limits.'),
  ('Who decides where the property line is?', 'Your survey and the corner pins. We build on the line you show us, a few inches inside.'),
  ('Do I need a survey?', 'If the line is uncertain or disputed, yes. A pin survey is inexpensive compared with moving a fence.'),
  ('Can I build in a utility easement?', 'Usually, but utilities can remove the fence for access and typically won’t rebuild it.'),
  ('Who gets the good side?', 'Most HOAs and many cities require the finished side to face out, toward neighbors and the street.')]),
 ('install', 'Installation', [
  ('How long does installation take?', 'Most residential fences take 2 to 3 days on site: posts and concrete first, then rails, pickets and gates once footings cure.'),
  ('Do I need to be home?', 'Only at the start, to walk the line with the crew lead, and at the final walkthrough.'),
  ('Will you remove my old fence?', 'Yes, including haul-off and old concrete footings where they’re in the way.'),
  ('What about my sprinklers?', 'Show us where lines and heads are. We flag them, probe and hand-dig nearby. If we damage one, we repair it.'),
  ('Will my dogs be safe during the work?', 'We can build in phases so your yard isn’t open overnight, and we’ll tell you the night before when the old fence comes down.'),
  ('Do you use subcontractors?', 'Never. Every fence is built by one of our 22 in-house crews.'),
  ('What if it rains?', 'Rain delays post-setting. If your date moves, we call the evening before.')]),
 ('gates', 'Gates', [
  ('Why do wood gates sag?', 'A gate hangs its weight off one post. Wood frames rack and posts lean. We build gates on welded steel frames and heavier, deeper hinge posts.'),
  ('Can you automate my existing gate?', 'Sometimes. We inspect the gate and posts and tell you whether it can be automated safely or should be rebuilt.'),
  ('Do automatic gates work in a power outage?', 'Our operators have battery backup and a manual release.'),
  ('Are automatic gates safe?', 'When installed to UL 325 and ASTM F2200 with photo eyes and edge sensors, yes. We never skip the safety devices.'),
  ('Do you adjust gates after installation?', 'Free for two years. Just call.')]),
 ('warranty', 'Warranty & service', [
  ('What does the warranty cover?', 'Ten years on workmanship, transferable, plus the Straight Post Guarantee. Materials carry manufacturer warranties we register for you.'),
  ('What is the Straight Post Guarantee?', 'If a post we set leans more than 1 inch out of plumb within 10 years, we reset it at no charge.'),
  ('Do you repair other companies’ fences?', 'Yes. Repairs carry a one-year workmanship warranty.'),
  ('How do I request warranty service?', 'Call or use the contact form with your address and a photo. We typically visit within 5 business days.'),
  ('Do you offer staining as a service?', 'Yes. We wash, brighten and stain, usually in a single day.')]),
]

def faq_page():
    crumbs = [('Home', '/'), ('Resources', '/resources/'), ('FAQ', None)]
    jump = ''.join(f'<a class="chip" href="#{k}">{t}<small>{len(q)}</small></a>' for k, t, q in FAQ_GROUPS)
    sink = []
    groups = ''.join(f'<div class="faq-g" id="{k}"><h2 class="h3">{t}</h2>{faq(q, sink)}</div>' for k, t, q in FAQ_GROUPS)
    n = sum(len(q) for _, _, q in FAQ_GROUPS)
    body = phero('Fence questions, answered.', f'{n} straight answers from our estimators on pricing, materials, permits, HOAs, installation, gates and warranty.', crumbs, None, eb='FAQ',
                 facts=[('chat', f'{n} answers'), ('phone', CO['phone']), ('clock', CO['hours'])])
    body += f'''<section class="band" aria-label="Frequently asked questions"><div class="wrap"><div class="filters jump" aria-label="Jump to a topic">{jump}</div>
<div class="faq-wrap">{groups}</div></div></section>{cta_band("Didn’t find your question?", "Call our office or request a free on-site estimate. Our estimators answer the phone from 7 to 6.")}'''
    return dict(path='resources/faq/', title='Fence FAQ: 40 Answers from DFW Estimators | Conlee Fencing', desc='Answers to common fence questions: pricing, materials, permits, HOA approval, installation, gates and warranty in Dallas–Fort Worth.',
                body=body, crumbs=crumbs, faq=sink)

def hub():
    crumbs = [('Home', '/'), ('Resources', None)]
    guides = [('concrete-footing', 'Why fences lean in DFW', 'Expansive clay, shallow holes and wood posts. What happens underground.', '/resources/clay-soil-posts/', 'Guide · 6 min'),
              ('white-picket-house', 'Choosing a fence for North Texas', 'Every material compared for our soil, wind and sun.', '/resources/choosing-a-fence/', 'Guide · 7 min'),
              ('white-picket-brick', 'HOA approval, step by step', 'What your committee asks for and how we prepare the packet.', '/resources/hoa-approval/', 'Guide · 5 min'),
              ('ranch-gate', 'Permits, property lines & 811', 'Surveys, easements, setbacks and utility locates.', '/resources/permits-property-lines/', 'Guide · 6 min'),
              ('cedar-pickets', 'Cedar care in Texas sun', 'Which stains last and how often to restain.', '/resources/cedar-care/', 'Guide · 5 min'),
              ('weathered-pickets', 'After a windstorm', 'Safety, photos, insurance and temporary fixes.', '/resources/storm-damage/', 'Guide · 4 min')]
    body = phero('Homeowner resource center.', 'Straight talk from our estimators on choosing a fence, HOAs, permits, property lines, the clay under your yard and keeping cedar looking new.', crumbs, 'concrete-footing', '50% 45%',
                 [('doc', '6 in-depth guides'), ('chat', '40-question FAQ'), ('users', 'Written by our estimators')], eb='Resources')
    body += f'''<section class="band" aria-labelledby="h-g"><div class="wrap">{sh("Guides", "Read before you build.")}<div class="cards c3" id="h-g">{"".join(card(*g) for g in guides)}</div></div></section>
<section class="band stone" aria-labelledby="h-tools"><div class="wrap"><div class="grid-3">
<a class="tile tool" href="/resources/faq/" data-rv><div class="ti">{ico("chat")}</div><h3 id="h-tools">Fence FAQ</h3><p>40 answers on pricing, materials, permits, installation, gates and warranty.</p><span class="link">Read the FAQ{ico("arrow")}</span></a>
<a class="tile tool" href="/design/" data-rv><div class="ti">{ico("sliders")}</div><h3>Fence designer</h3><p>Try styles, stain colors, heights and gates on a drawing made to scale.</p><span class="link">Open the designer{ico("arrow")}</span></a>
<a class="tile tool" href="/financing/" data-rv><div class="ti">{ico("percent")}</div><h3>Payment calculator</h3><p>Estimate a monthly payment on 12- to 120-month plans.</p><span class="link">Estimate a payment{ico("arrow")}</span></a>
</div></div></section>{cta_band()}'''
    return dict(path='resources/', title='Fence Resource Center for DFW Homeowners | Conlee Fencing', desc='Guides from our estimators: choosing a fence, HOA approval, permits and property lines, clay soil and leaning posts, cedar care and storm damage.',
                body=body, crumbs=crumbs, og='concrete-footing')

def pages():
    return [hub(), g_choosing(), g_hoa(), g_permits(), g_clay(), g_cedar(), g_storm(), faq_page()]
