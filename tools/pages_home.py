from kit import *
from elev import style as elev

SLIDES = [
 # image, nav label, caption title, caption, object-position, pan
 ('horizontal-cedar-gate', 'Horizontal cedar', 'Horizontal cedar, steel-framed gate', 'Six-foot horizontal cedar with a matching walk gate, Lakewood, Dallas', '55% 60%', '-1.5%,0,1.12,1.5%,-1%,1.03'),
 ('estate-iron-gate', 'Estate gates', 'Ornamental steel and drive gate', 'Powder-coated steel frontage with a powered swing gate, Southlake', '50% 62%', '1.5%,1%,1.12,-1%,-1%,1.03'),
 ('security-razor', 'Commercial security', 'Perimeter security', 'Eight-foot industrial chain link with razor coil, Grand Prairie logistics yard', '50% 40%', '0,2%,1.14,0,-2%,1.04'),
 ('sliding-gate', 'Gates & automation', 'Automated slide gate', 'Custom panel slide gate with a UL 325 operator, photo eyes and edge sensors', '50% 55%', '-2%,0,1.1,1%,0,1.03'),
 ('dallas-sunset', 'DFW since 1988', 'Dallas–Fort Worth since 1988', '26,000 fences across nine counties, all built by our own crews', '50% 55%', '1.5%,-1%,1.12,-1.5%,1%,1.03'),
]

def reel():
    s = []
    for i, (im, nav, t, cap, op, pan) in enumerate(SLIDES):
        x0, y0, s0, x1, y1, s1 = pan.split(',')
        m = IMG[im]
        ws = m['w']
        srcset = ', '.join(f'/assets/img/{im}-{w}.webp {w}w' for w in ws)
        W = max(ws); Hh = round(W * m['ratio'])
        if i == 0:
            tag = f'<img src="/assets/img/{im}-1280.webp" srcset="{srcset}" sizes="100vw" alt="" width="{W}" height="{Hh}" fetchpriority="high" decoding="async">'
        elif i == 1:
            tag = f'<img src="/assets/img/{im}-1280.webp" srcset="{srcset}" sizes="100vw" alt="" width="{W}" height="{Hh}" loading="lazy" decoding="async">'
        else:
            tag = f'<img data-src="/assets/img/{im}-1280.webp" data-srcset="{srcset}" sizes="100vw" alt="" width="{W}" height="{Hh}" decoding="async">'
        s.append(f'<div class="reel-s" data-dur="8" data-title="{esc(t)}" data-cap="{esc(cap)}" style="--op:{op};--x0:{x0};--y0:{y0};--s0:{s0};--x1:{x1};--y1:{y1};--s1:{s1}">{tag}</div>')
    nav = ''.join(f'<button class="reel-b" type="button" aria-label="Show photo: {esc(n)}"><i></i><span>{n}</span></button>' for _, n, *__ in SLIDES)
    return f'''<section class="hero" data-reel aria-label="Introduction">
<div class="reel" aria-hidden="true">{"".join(s)}</div><div class="hero-shade"></div>
<div class="wrap hero-in"><div class="hero-copy">
<p class="eyebrow">Residential · Commercial · Gates</p>
<h1>Fences built straight and set deep for North Texas.</h1>
<p class="hero-lead">Since 1988, Conlee Fencing has built more than 26,000 fences across Dallas–Fort Worth with our own crews, galvanized steel posts in concrete, and a guarantee in writing that they’ll stay straight.</p>
<div class="actions">{btn("Get a free estimate", "/estimate/", "primary", "arrow", "lg")}{btn("Design your fence", "/design/", "ghost", None, "lg", lead_icon="sliders")}</div>
<div class="hero-proof"><span>{ico("star")}<span><b>4.9</b> from 1,600+ Google reviews</span></span><span>{ico("users")}<span><b>22 in-house crews</b>, never subcontracted</span></span><span>{ico("shield")}<span><b>10-year</b> Straight Post Guarantee</span></span></div>
</div></div>
<div class="wrap hero-foot"><div class="reel-nav" style="--n:{len(SLIDES)}" role="group" aria-label="Photo reel">{nav}</div>
<div class="reel-ctl"><p class="reel-cap" aria-live="off"></p><button class="reel-pp" type="button" aria-pressed="false" aria-label="Pause photo reel">{ico("pause", "i-pause")}{ico("play", "i-play")}</button></div></div>
</section>'''

def pages():
    mats = [
        ('backyard-privacy', 'Cedar & wood privacy', 'Board-on-board, side-by-side and shadowbox cedar on steel posts. The North Texas standard, done right.', '/residential/cedar/', 'Most popular', 'Privacy, dogs, HOA neighborhoods'),
        ('horizontal-cedar-gate', 'Horizontal & modern', 'Horizontal cedar, steel-framed panels and dark stains, engineered so long boards don’t sag.', '/residential/horizontal/', '', 'Contemporary homes, curb appeal'),
        ('ornamental-steel-row', 'Ornamental steel', 'Galvanized, powder-coated steel in flat-top, spear and estate styles. Stronger than aluminum.', '/residential/ornamental-steel/', '', 'Front yards, pools, acreage frontage'),
        ('ornamental-finials', 'Aluminum', 'Rust-free ornamental fencing, light and clean, in pool-code configurations.', '/residential/aluminum/', '', 'Pools, lake lots, accents'),
        ('white-fence-farmhouse', 'Vinyl', 'Privacy, semi-privacy and picket styles that never need paint or stain.', '/residential/vinyl/', '', 'Low maintenance, classic looks'),
        ('black-chain-link', 'Chain link', 'Galvanized or black vinyl-coated, tensioned tight and set in concrete.', '/residential/chain-link/', '', 'Dog runs, side yards, acreage'),
        ('pool-modern', 'Pool fencing', 'Barriers and self-closing, self-latching gates built to pass inspection the first time.', '/residential/pool/', 'Code-compliant', 'New pools and pool renovations'),
        ('estate-iron-gate', 'Gates & automation', 'Walk gates that don’t sag, drive gates, operators, keypads and phone entry.', '/gates/', '', 'Driveways, estates, communities'),
    ]
    mat_cards = ''.join(card(*m[:1], m[1], m[2], m[3], m[4], m[5]) for m in mats)

    std = [
        ('Galvanized steel posts, every time', 'Schedule 40, 2-3/8" line posts and heavier terminals. Wood posts rot at the ground line and clay pushes them over. Ours are hidden behind the pickets.'),
        ('36-inch belled footings', 'Deeper than most installers dig, belled at the bottom to lock against clay heave, crowned at the top to shed water.'),
        ('Posts every 8 feet, or closer', '8 ft on center for standard privacy fences, 6 ft for 8-ft fences and horizontal boards. Wind load is real here.'),
        ('Ring-shank galvanized or stainless fasteners', 'Smooth nails back out as cedar moves through Texas summers. Ours stay put.'),
        ('Gates built as their own structure', 'Welded steel gate frames or steel-reinforced wood, heavier hinge posts, and a drop rod or latch that lines up for years.'),
    ]
    std_html = '<ol class="std">' + ''.join(f'<li><div><b>{a}</b><span>{b}</span></div></li>' for a, b in std) + '</ol>'

    faq_items = [
        ('How much does a new fence cost?', 'It depends on length, height, material, gates, slope, and what has to come out first. We don’t guess over the phone: an estimator measures on site and you get a written, line-item proposal with a firm price, usually within 48 hours. Estimates are always free.'),
        ('How soon can you start?', 'Typical lead time is 2 to 4 weeks from signed proposal, a little longer in spring. Most residential fences are built in 2 to 3 days on site: posts and concrete first, then rails, pickets and gates once the footings have cured.'),
        ('Do you handle permits, HOA approval and utility locates?', 'Yes. We pull the permit where your city requires one, prepare your HOA packet (site plan, style, height, material and stain sample) and call Texas 811 to have underground utilities marked before we dig. You sign the HOA form; we do the rest.'),
        ('Do you use subcontractors?', 'No. Every Conlee fence is built by one of our 22 in-house crews: W-2 employees, trained in our yard and covered by our workers’ compensation insurance. Texas doesn’t require workers’ comp. We carry it anyway.'),
        ('Will you remove my old fence?', 'Yes. Tear-out, haul-off and disposal are line items on your proposal. We pull old concrete footings where they’re in the way of the new post line.'),
        ('What does the warranty cover?', 'Workmanship is covered for 10 years, and it transfers if you sell your home. The Straight Post Guarantee covers posts that lean more than an inch in that time. Materials carry the manufacturer’s warranty, which we register for you.'),
    ]
    sink = []
    gal = [
        ('horizontal-cedar-gate', 'Horizontal cedar + walk gate', 'Dallas · Lakewood'),
        ('estate-iron-gate', 'Estate frontage + drive gate', 'Southlake'),
        ('white-fence-farmhouse', 'Vinyl picket, new farmhouse', 'Prosper'),
        ('pool-modern', 'Aluminum pool enclosure', 'McKinney'),
        ('security-razor', 'Industrial perimeter, 14 acres', 'Grand Prairie'),
    ]
    gal_html = '<div class="gal">' + ''.join(
        f'<a class="gi{" tall" if i == 0 else ""}" href="/gallery/" data-rv>{img(n, t, "(max-width:560px) 100vw, (max-width:980px) 50vw, 33vw")}<span class="gi-t"><b>{t}</b><span>{c}</span></span></a>'
        for i, (n, t, c) in enumerate(gal)) + '</div>'

    viz_mini = f'''<div class="tease" data-rv><div class="tease-b">{eyebrow("Fence designer")}<h2 class="h2" style="font-size:clamp(1.9rem,3.2vw,2.7rem)">See it before we build it.</h2>
<p class="lead mt-1">Switch styles, stain colors, heights and gates on a true-to-scale drawing. When it looks right, send the design with your estimate request and your estimator arrives with it.</p>
<div class="actions">{btn("Open the fence designer", "/design/", "ink", "arrow")}</div></div>
<div class="tease-v">{elev("bob")}</div></div>'''

    body = reel() + f'''
<section class="band tight white" aria-label="Company at a glance"><div class="wrap">
{stats([("38<small>yrs</small>", "Family-owned in Grand Prairie since 1988"), ("26,000<small>+</small>", "Residential and commercial fences built"), ("22", "In-house install crews. No subcontractors, ever"), ("4.9<small>★</small>", "From 1,600+ verified Google reviews")])}
</div></section>

<section class="band stone slats" aria-labelledby="h-doors"><div class="wrap">
{sh("Two divisions, one standard", "Built for homeowners and for builders.", "Homeowners want privacy, a fair price and a crew that respects the yard. Builders and owners want a subcontractor that bids clean and finishes on schedule. We run a division for each, with the same posts, the same footings and the same people.")}
<div class="doors">
<a class="door" href="/residential/" data-rv><div class="door-img">{img("cedar-yard", "", "(max-width:860px) 100vw, 50vw")}<span class="door-who">Residential</span></div><div class="door-b"><h3 id="h-doors">For homeowners and HOAs</h3><p>Cedar, horizontal, ornamental steel, aluminum, vinyl, chain link and pool fencing, plus gates, repairs and staining. Free on-site estimates, written proposals in 48 hours.</p>
<ul><li>{ico("check")}Cedar privacy</li><li>{ico("check")}Horizontal & modern</li><li>{ico("check")}Ornamental steel</li><li>{ico("check")}Pool fencing</li><li>{ico("check")}Drive gates & openers</li><li>{ico("check")}Repair & restaining</li></ul>
<span class="btn btn-primary">Residential fencing{ico("arrow")}</span></div></a>
<a class="door" href="/commercial/" data-rv><div class="door-img">{img("security-razor", "", "(max-width:860px) 100vw, 50vw")}<span class="door-who">Commercial</span></div><div class="door-b"><h3>For contractors, owners and property managers</h3><p>Perimeter security, commercial ornamental, access control, builder and multifamily programs, sports and temporary fencing. Bid-ready submittals and bonding available.</p>
<ul><li>{ico("check")}Security & perimeter</li><li>{ico("check")}Gates & access control</li><li>{ico("check")}Multifamily & HOA</li><li>{ico("check")}Builder programs</li><li>{ico("check")}Sports & recreation</li><li>{ico("check")}Temporary fencing</li></ul>
<span class="btn btn-ink">Commercial division{ico("arrow")}</span></div></a>
</div></div></section>

<section class="band" aria-labelledby="h-mats"><div class="wrap">
{sh("What we build", "Every fence, built the same careful way.", "Choose the look. The structure underneath is the same Conlee standard: steel where it matters, concrete that’s deep enough, and hardware that lasts.", link("Compare all materials", "/resources/choosing-a-fence/"))}
<div class="cards c4" id="h-mats">{mat_cards}</div>
</div></section>

<section class="band ink slats" aria-labelledby="h-std"><div class="wrap"><div class="split top">
<div data-rv><div class="draw"><div class="draw-t"><span>Detail 01 · Line post in clay</span><span>Not to scale</span></div>{post_section(True)}</div></div>
<div>{eyebrow("The Conlee standard")}<h2 id="h-std">Set deep. Built straight.</h2>
<p class="lead mt-2">North Texas sits on expansive clay that swells when it’s wet and shrinks when it’s dry. That movement is why so many DFW fences lean after a few seasons. We build for it.</p>
{std_html}{guarantee(True)}
<div class="actions">{btn("Why fences lean in DFW", "/resources/clay-soil-posts/", "ghost", "arrow")}</div></div>
</div></div></section>

<section class="band" aria-labelledby="h-proc"><div class="wrap">
{sh("How it works", "From first call to final walkthrough.", "One estimator, one project manager and one crew, from start to finish. You’ll always know what happens next.", link("See the full process", "/process/"))}
{steps([("Free on-site estimate", "We measure with a laser wheel, check slope, easements and gate swings, and talk through options.", "Within 1–3 days"), ("Written proposal", "A drawing, a line-item scope and a firm price. No pressure, no “sign today” pricing.", "Within 48 hours"), ("Permits, HOA & 811", "We pull permits, prepare your HOA packet and have utilities marked before we dig.", "1–3 weeks"), ("Build", "Day one: tear-out, posts and concrete. Day two: rails, pickets and gates once footings cure.", "2–3 days on site"), ("Walkthrough", "We walk the line with you, sweep for nails, register your warranty and leave the yard clean.", "Same day")])}
</div></section>

<section class="band tight stone" aria-label="Fence designer"><div class="wrap">{viz_mini}</div></section>

<section class="band" aria-labelledby="h-gal"><div class="wrap">
{sh("Recent work", "Projects from across the Metroplex.", "From a 60-foot side yard in Arlington to a 14-acre logistics perimeter in Grand Prairie.", btn("View the full gallery", "/gallery/", "ghost", "arrow"))}
{gal_html}
<div class="split mt-4" style="align-items:center"><div data-rv>{eyebrow("Cleaning & restaining")}<h3 class="h2" id="h-gal" style="font-size:clamp(1.8rem,3vw,2.5rem)">Gray isn’t the end of a cedar fence.</h3>
<p class="lead mt-1">Texas sun grays bare cedar within a year. Our restain crews wash, brighten and seal it with an oil-based stain, usually in a single day. Drag the slider to compare.</p>
<div class="actions">{btn("Repair & staining services", "/residential/repair-staining/", "ink", "arrow")}</div></div>
<div class="ba" data-ba data-rv>{img("horizontal-cedar-gate-weathered", "The same horizontal cedar fence, weathered gray before restaining", "(max-width:980px) 100vw, 50vw", "ba-before")}{img("horizontal-cedar-gate", "The fence after cleaning and restaining with a cedar-tone oil stain", "(max-width:980px) 100vw, 50vw", "ba-after")}<span class="ba-l l">Before</span><span class="ba-l r">After</span><input type="range" min="0" max="100" value="50" aria-label="Before and after comparison: drag to compare"><span class="ba-h"></span></div></div>
</div></section>

<section class="band stone" aria-labelledby="h-rev"><div class="wrap">
<div class="sh" data-rv><div>{eyebrow("Reviews")}<h2 id="h-rev">What 1,600 neighbors say.</h2></div>
<div><div class="rv-sum"><strong>4.9</strong><div><span class="stars" aria-label="4.9 out of 5 stars">★★★★★</span><span>1,612 Google reviews · 98% five-star</span></div></div><div class="sh-act">{link("Read more reviews", "/reviews/")}</div></div></div>
{review_cards(REVIEWS[:3])}
</div></section>

<section class="band" aria-labelledby="h-trust"><div class="wrap"><div class="grid-2">
<div class="tile" data-rv style="padding:clamp(26px,4vw,44px)"><div class="ti">{ico("shield")}</div><h3 class="h3" id="h-trust" style="font-size:clamp(1.5rem,2.4vw,2rem)">A warranty you can read in one minute.</h3>
<p>10 years on workmanship, transferable to the next owner. The Straight Post Guarantee on every post we set. Manufacturer warranties registered in your name. One page, plain English.</p><div class="actions">{btn("Read the warranty", "/warranty/", "ghost", "arrow")}</div></div>
<div class="tile" data-rv style="padding:clamp(26px,4vw,44px)"><div class="ti">{ico("percent")}</div><h3 class="h3" style="font-size:clamp(1.5rem,2.4vw,2rem)">Build now, pay over time.</h3>
<p>Financing through a third-party lender, with options from 12 months same-as-cash to 120-month terms. Checking your options won’t affect your credit score.</p><div class="actions">{btn("Estimate a monthly payment", "/financing/", "ghost", "arrow")}</div></div>
</div></div></section>

<section class="band ink" aria-labelledby="h-area"><div class="wrap"><div class="split">
<div>{eyebrow("Service area")}<h2 id="h-area">Nine counties. One yard in the middle.</h2>
<p class="lead mt-2">Our yard and display center sits in Grand Prairie, halfway between downtown Dallas and downtown Fort Worth. Crews leave at 7:00 and reach most of the Metroplex before the first coffee is cold.</p>
<ul class="checks two">{"".join(f"<li>{ico('pin')}<span>{c}</span></li>" for c in ["Dallas County", "Tarrant County", "Collin County", "Denton County", "Rockwall County", "Ellis County", "Johnson County", "Parker County", "Kaufman County"])}</ul>
<div class="actions">{btn("Service areas & cities", "/service-areas/", "ghost", "arrow")}</div></div>
<div data-rv>{{{{MAP}}}}</div>
</div></div></section>

<section class="band" aria-labelledby="h-res"><div class="wrap">
{sh("Resource center", "Answers before you need them.", "Straight talk from our estimators on HOAs, permits, property lines and the soil under your yard.", link("All guides", "/resources/"))}
<div class="cards c3">
{card("concrete-footing", "Why fences lean in DFW", "Expansive clay, shallow holes and wood posts. What actually happens underground, and how to build against it.", "/resources/clay-soil-posts/", "Guide · 6 min")}
{card("white-picket-brick", "HOA approval, step by step", "What your architectural committee will ask for, how long it takes, and how we prepare the packet.", "/resources/hoa-approval/", "Guide · 5 min")}
{card("cedar-pickets", "Cedar care in Texas sun", "Why cedar grays, which stains last, and a realistic restaining schedule for North Texas.", "/resources/cedar-care/", "Guide · 5 min")}
</div></div></section>

<section class="band stone" aria-labelledby="h-faq"><div class="wrap"><div class="split top">
<div>{eyebrow("Questions")}<h2 id="h-faq">Asked at nearly every estimate.</h2><p class="lead mt-2">Straight answers. If yours isn’t here, our estimators answer the phone from 7 to 6.</p>
<div class="actions">{btn("All 40 FAQs", "/resources/faq/", "ghost", "arrow")}<a class="btn btn-ink" href="tel:{CO["tel"]}">{ico("phone")}{CO["phone"]}</a></div></div>
<div>{faq(faq_items, sink)}</div></div></div></section>
{cta_band()}'''
    import pages_co
    body = body.replace('{{MAP}}', pages_co.dfw_map(compact=True))
    return [dict(path='', title='Conlee Fencing | Fence Contractor in Dallas–Fort Worth Since 1988',
                 desc='Residential and commercial fencing, gates and access control across Dallas–Fort Worth. Steel posts, 36-inch footings, in-house crews and a 10-year Straight Post Guarantee. Concept site.',
                 body=body, faq=sink, og=None)]
