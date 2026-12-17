from kit import *
import math

# ---------------------------------------------------------------- DFW schematic map
CITIES = [
 # name, lat, lon, county, big
 ('Dallas', 32.7767, -96.7970, 'Dallas', True), ('Fort Worth', 32.7555, -97.3308, 'Tarrant', True),
 ('Arlington', 32.7357, -97.1081, 'Tarrant', False), ('Grand Prairie', 32.7460, -96.9978, 'Dallas', False),
 ('Irving', 32.8140, -96.9489, 'Dallas', False), ('Plano', 33.0198, -96.6989, 'Collin', False),
 ('Frisco', 33.1507, -96.8236, 'Collin', False), ('McKinney', 33.1972, -96.6398, 'Collin', False),
 ('Allen', 33.1032, -96.6706, 'Collin', False), ('Garland', 32.9126, -96.6389, 'Dallas', False),
 ('Mesquite', 32.7668, -96.5992, 'Dallas', False), ('Richardson', 32.9483, -96.7299, 'Dallas', False),
 ('Carrollton', 32.9756, -96.8899, 'Denton', False), ('Denton', 33.2148, -97.1331, 'Denton', False),
 ('Lewisville', 33.0462, -96.9942, 'Denton', False), ('Flower Mound', 33.0146, -97.0970, 'Denton', False),
 ('Southlake', 32.9412, -97.1342, 'Tarrant', False), ('Keller', 32.9346, -97.2292, 'Tarrant', False),
 ('Grapevine', 32.9343, -97.0781, 'Tarrant', False), ('Coppell', 32.9546, -97.0150, 'Dallas', False),
 ('Mansfield', 32.5632, -97.1417, 'Tarrant', False), ('Cedar Hill', 32.5885, -96.9561, 'Dallas', False),
 ('DeSoto', 32.5899, -96.8570, 'Dallas', False), ('Rockwall', 32.9312, -96.4597, 'Rockwall', False),
 ('Rowlett', 32.9029, -96.5639, 'Dallas', False), ('Waxahachie', 32.3866, -96.8483, 'Ellis', False),
 ('Midlothian', 32.4824, -96.9945, 'Ellis', False), ('Burleson', 32.5421, -97.3208, 'Johnson', False),
 ('Cleburne', 32.3476, -97.3867, 'Johnson', False), ('Weatherford', 32.7593, -97.7973, 'Parker', False),
 ('Aledo', 32.6957, -97.6022, 'Parker', False), ('Forney', 32.7482, -96.4719, 'Kaufman', False),
 ('Terrell', 32.7360, -96.2753, 'Kaufman', False), ('Prosper', 33.2362, -96.8011, 'Collin', False),
 ('Little Elm', 33.1626, -96.9375, 'Denton', False), ('Colleyville', 32.8810, -97.1550, 'Tarrant', False),
 ('North Richland Hills', 32.8343, -97.2289, 'Tarrant', False), ('Highland Park', 32.8335, -96.7920, 'Dallas', False),
 ('Wylie', 33.0151, -96.5389, 'Collin', False), ('Duncanville', 32.6518, -96.9083, 'Dallas', False),
]
LABEL = {'Dallas', 'Fort Worth', 'Arlington', 'Plano', 'Frisco', 'McKinney', 'Denton', 'Southlake', 'Mansfield',
         'Rockwall', 'Waxahachie', 'Weatherford', 'Irving', 'Garland', 'Burleson', 'Forney', 'Mesquite', 'Lewisville'}
HQ = (32.7460, -96.9978)
K, LAT1, LON0, PAD = 520, 33.36, -97.92, 10
def xy(lat, lon):
    return ((lon - LON0) * math.cos(math.radians(32.8)) * K + PAD, (LAT1 - lat) * K + PAD)

HWY = [
 ('30', [(32.76, -97.86), (32.745, -97.33), (32.75, -97.10), (32.755, -97.0), (32.775, -96.80), (32.80, -96.60), (32.90, -96.45), (32.95, -96.22)], (32.748, -97.55)),
 ('20', [(32.72, -97.88), (32.68, -97.45), (32.67, -97.33), (32.68, -97.10), (32.67, -97.0), (32.66, -96.85), (32.70, -96.65), (32.73, -96.47), (32.72, -96.24)], (32.672, -97.42)),
 ('35E', [(32.30, -96.86), (32.39, -96.85), (32.59, -96.86), (32.77, -96.82), (32.98, -96.90), (33.05, -97.0), (33.21, -97.12), (33.36, -97.15)], (32.48, -96.855)),
 ('35W', [(32.30, -97.33), (32.54, -97.32), (32.75, -97.32), (32.95, -97.30), (33.10, -97.22), (33.20, -97.15)], (32.86, -97.31)),
 ('75', [(32.79, -96.79), (32.95, -96.73), (33.02, -96.70), (33.10, -96.67), (33.20, -96.64), (33.36, -96.60)], (33.28, -96.62)),
 ('635', [(32.93, -97.07), (32.92, -96.98), (32.925, -96.80), (32.90, -96.66), (32.80, -96.61), (32.72, -96.62)], (32.925, -96.88)),
]
COUNTY_LBL = [('DALLAS', 32.62, -96.72), ('TARRANT', 32.90, -97.42), ('COLLIN', 33.27, -96.50), ('DENTON', 33.30, -97.30),
              ('ROCKWALL', 32.99, -96.40), ('ELLIS', 32.34, -96.66), ('JOHNSON', 32.40, -97.55), ('PARKER', 32.88, -97.80), ('KAUFMAN', 32.62, -96.35)]

def _box(x, y, anchor, w, fs):
    x0 = x if anchor == 'start' else (x - w / 2 if anchor == 'middle' else x - w)
    return (x0 - 2, y - fs * .95 - 1, x0 + w + 2, y + fs * .28 + 1)

def _hit(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))

def _place(cities, obstacles, dotbox, bounds, f, compact):
    """Greedy label placement: try 8 positions around each dot, keep the first that is clear."""
    placed, labels = list(obstacles), {}
    for name, x, y, big in cities:
        own = dotbox.get(name)
        fs = (14 if big else 12) * f
        w = len(name) * fs * (.64 if big else .6)
        g = 7 * f
        cands = [('start', g, fs * .35), ('end', -g, fs * .35), ('middle', 0, -g), ('middle', 0, g + fs * .75),
                 ('start', g * .7, -g * .7), ('start', g * .7, g * .7 + fs * .7), ('end', -g * .7, -g * .7), ('end', -g * .7, g * .7 + fs * .7)]
        best = None
        for an, dx, dy in cands:
            bx = _box(x + dx, y + dy, an, w, fs)
            if bx[0] < bounds[0] or bx[1] < bounds[1] or bx[2] > bounds[2] or bx[3] > bounds[3]:
                continue
            cost = sum(_hit(bx, o) for o in placed if o is not own)
            if best is None or cost < best[0]:
                best = (cost, an, dx, dy, bx)
            if cost == 0:
                break
        if best is None or (compact and best[0] > 0 and not big):
            continue
        labels[name] = (best[1], x + best[2], y + best[3])
        placed.append(best[4])
    return labels

def dfw_map(compact=False):
    W, Hh = 800, 590
    f = 1.3 if compact else 1
    vx, vy, vw, vh = (40, 50, 730, 510) if compact else (0, 0, W, Hh)
    s = [f'<svg viewBox="{vx} {vy} {vw} {vh}" role="img" aria-labelledby="map-t"><title id="map-t">Schematic map of the Dallas–Fort Worth service area, centered on the Conlee Fencing yard in Grand Prairie</title>']
    s.append(f'<defs><clipPath id="mapc"><rect width="{W}" height="{Hh}"/></clipPath></defs><g clip-path="url(#mapc)">')
    hx, hy = xy(*HQ)
    mi = K / 69
    obstacles = []
    for r in (15, 30, 45):
        rx, ry = hx + r * mi * math.cos(math.radians(-62)) + 6, hy + r * mi * math.sin(math.radians(-62))
        s.append(f'<circle class="ring" cx="{hx:.1f}" cy="{hy:.1f}" r="{r*mi:.1f}"/>')
        s.append(f'<text class="ring-t" x="{rx:.1f}" y="{ry:.1f}">{r} MI</text>')
        obstacles.append(_box(rx, ry, 'start', 5 * 6.2 * f, 10 * f))
    for name, la, lo in COUNTY_LBL:
        x, y = xy(la, lo)
        if compact and not (vx + 60 < x < vx + vw - 60 and vy + 20 < y < vy + vh - 10):
            continue
        s.append(f'<text class="cty-t" x="{x:.0f}" y="{y:.0f}" text-anchor="middle">{name} CO.</text>')
    for label, pts, lp in HWY:
        d = 'M' + 'L'.join(f'{xy(a, b)[0]:.1f} {xy(a, b)[1]:.1f}' for a, b in pts)
        s.append(f'<path class="hwy" d="{d}"/>')
    for label, pts, lp in HWY:
        x, y = xy(*lp)
        w, h = (10 + 7 * len(label)) * f, 16 * f
        s.append(f'<g><rect class="hwy-b" x="{x - w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3"/><text class="hwy-t" x="{x:.1f}" y="{y+3.5*f:.1f}" text-anchor="middle">{label}</text></g>')
        obstacles.append((x - w / 2 - 2, y - h / 2 - 2, x + w / 2 + 2, y + h / 2 + 2))
    hq_fs = 12.5 * f
    hq_w = len('Conlee yard · Grand Prairie') * hq_fs * .6
    obstacles.append(_box(hx, hy + 24 * f, 'middle', hq_w, hq_fs))
    obstacles.append((hx - 10, hy - 10, hx + 10, hy + 10))
    dots, todo, dotbox = [], [], {}
    for name, la, lo, county, big in CITIES:
        if name == 'Grand Prairie':
            continue
        x, y = xy(la, lo)
        r = (5 if big else 3.4) * (1.25 if compact else 1)
        dots.append((name, x, y, r, big))
        dotbox[name] = (x - r - 2, y - r - 2, x + r + 2, y + r + 2)
        obstacles.append(dotbox[name])
        if not compact or name in LABEL:
            todo.append((name, x, y, big))
    labels = _place(todo, obstacles, dotbox, (vx + 4, vy + 4, vx + vw - 4, vy + vh - 4), f, compact)
    for name, x, y, r, big in dots:
        t = ''
        if name in labels:
            an, lx, ly = labels[name]
            t = f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{an}">{name}</text>'
        s.append(f'<g class="city{" big" if big else ""}" data-city="{esc(name)}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>{t}</g>')
    s.append(f'<g class="hq"><circle class="pulse" cx="{hx:.1f}" cy="{hy:.1f}" r="7"/><circle cx="{hx:.1f}" cy="{hy:.1f}" r="7"/>'
             f'<text class="hq-t" x="{hx:.1f}" y="{hy+24*f:.1f}" text-anchor="middle">Conlee yard · Grand Prairie</text></g>')
    s.append('</g></svg>')
    legend = '<div class="map-legend"><span><i class="hq"></i>Yard & display center</span><span><i></i>Cities we build in every week</span><span>Rings: 15 / 30 / 45 miles</span></div>'
    return f'<div class="map{" compact" if compact else ""}">{"".join(s)}{legend}</div>'

# ---------------------------------------------------------------- pages
def process_page():
    crumbs = [('Home', '/'), ('How we work', None)]
    stages = [
        ('Call or request online', 'Talk to a real estimating coordinator in Grand Prairie, not a call center. We confirm your address, project and the best time to meet, usually within one business day.', 'Day 1', 'phone'),
        ('On-site estimate', 'Your estimator walks the line with a measuring wheel, checks slope, drainage, easements, trees, gate swings and what has to come out. Bring your survey and HOA rules if you have them. About 45 minutes.', 'Within 1–3 days', 'ruler'),
        ('Written proposal', 'You receive a scaled drawing, a line-item scope, material specifications, a firm price, a schedule and our warranty. It is good for 30 days. Nobody will call you to “close”.', 'Within 48 hours', 'doc'),
        ('Permits, HOA and 811', 'We pull the permit where your city requires one, prepare your HOA packet and request utility locates through Texas 811. Flags and paint show up in your yard before we dig.', '1–3 weeks', 'clip'),
        ('Install day one', 'Tear-out and haul-off, string line, post holes augered to 36 inches, belled, and posts set plumb in concrete. Footings cure overnight before any load goes on them.', 'Day 1 on site', 'shovel'),
        ('Install day two', 'Rails, pickets or panels, cap and trim, gates hung and adjusted, hardware set. Larger fences and gate operators can add a day.', 'Day 2–3 on site', 'post'),
        ('Final walkthrough', 'Your project manager walks the fence with you, checks every gate, runs a magnetic sweep for nails and screws, and registers your warranty. Balance is due after you sign off.', 'Same day', 'check-c'),
    ]
    tl = '<ol class="pstages">' + ''.join(
        f'<li data-rv><span class="ps-i">{ico(i)}</span><div><span class="ps-when">{w}</span><h3>{t}</h3><p>{d}</p></div></li>' for t, d, w, i in stages) + '</ol>'
    prop = '''<div class="doc" aria-label="Sample proposal layout" role="img">
<div class="doc-h"><div><b>Proposal</b><span>No. 26-04117 · Valid 30 days</span></div><span class="doc-mark"><svg viewBox="0 0 64 64" width="34" height="34" aria-hidden="true"><use href="#mark"/></svg></span></div>
<div class="doc-plan"><svg viewBox="0 0 300 120" aria-hidden="true"><rect x="40" y="14" width="150" height="70" fill="none" stroke="currentColor" stroke-width="1" opacity=".35"/><text x="115" y="52" font-size="9" text-anchor="middle" fill="currentColor" opacity=".5" font-family="Plex Mono,monospace">HOUSE</text>
<path d="M190 30H270V108H20V60H40" fill="none" class="doc-run" stroke-width="3"/><rect x="128" y="104" width="22" height="8" class="doc-gate"/><rect x="262" y="66" width="16" height="6" class="doc-gate" transform="rotate(90 270 69)"/>
<text x="230" y="24" font-size="8" fill="currentColor" font-family="Plex Mono,monospace">82′</text><text x="282" y="70" font-size="8" fill="currentColor" font-family="Plex Mono,monospace">78′</text><text x="80" y="118" font-size="8" fill="currentColor" font-family="Plex Mono,monospace">250′ · 6′ BOB CEDAR</text></svg></div>
<div class="doc-l"><span>Remove and haul off existing fence, 236 LF</span><i></i></div>
<div class="doc-l"><span>6′ board-on-board cedar, cap & trim, 250 LF</span><i></i></div>
<div class="doc-l"><span>2-3/8″ galv. steel posts, 36″ belled footings</span><i></i></div>
<div class="doc-l"><span>4′ walk gate, welded steel frame (2)</span><i></i></div>
<div class="doc-l"><span>Permit, HOA packet, Texas 811 locates</span><i></i></div>
<div class="doc-l"><span>Oil-based stain, cedar tone, both sides</span><i></i></div>
<div class="doc-t"><span>Firm price, line by line</span><i></i></div>
<div class="doc-f"><span>Schedule: 2–3 days on site</span><span>Warranty: 10 yr + Straight Post</span></div></div>'''
    body = phero('From first call to final walkthrough.', 'One estimator, one project manager and one crew, from start to finish. Here is exactly what happens, how long each step takes and what we need from you.', crumbs,
                 'crew-team', '50% 40%', facts=[('cal', 'Proposals in 48 hours'), ('clock', 'Most fences: 2–3 days on site'), ('users', 'In-house crews only')],
                 actions=btn('Get a free estimate', '/estimate/', 'primary', 'arrow') + btn('Call ' + CO['phone'], 'tel:' + CO['tel'], 'ghost', lead_icon='phone'))
    body += f'''<section class="band" aria-labelledby="h-st"><div class="wrap"><div class="split top wide-l">
<div>{eyebrow("Seven steps")}<h2 id="h-st" class="mb-3">The Conlee process</h2>{tl}</div>
<aside class="sticky-col"><div class="panel">{eyebrow("What’s in your proposal")}<h3 class="h3">Everything in writing.</h3><p class="mute mt-1">No “ballpark” on a napkin. Every proposal looks like this, whether it’s 60 feet of cedar or a 14-acre perimeter.</p>{prop}</div></aside>
</div></div></section>
<section class="band ink slats" aria-labelledby="h-day"><div class="wrap">
{sh("Install days", "What to expect when the crew arrives.", "Our crews arrive at 7:30, introduce themselves, and walk the line with you or your project manager before anything is removed.")}
<div class="grid-3">
<div class="tile" data-rv><div class="ti">{ico("paw")}</div><h3>Pets and kids</h3><p>We’ll tell you the night before when the old fence comes down. If you have dogs, we can build in phases so your yard is never fully open overnight.</p></div>
<div class="tile" data-rv><div class="ti">{ico("truck")}</div><h3>Access and parking</h3><p>We need a clear path along the fence line and a spot for one truck and trailer. Sprinkler heads near the line get flagged and protected.</p></div>
<div class="tile" data-rv><div class="ti">{ico("users")}</div><h3>Your neighbors</h3><p>We knock on adjoining doors before tear-out, keep their side clean, and leave a card with the PM’s number.</p></div>
<div class="tile" data-rv><div class="ti">{ico("clock")}</div><h3>Cure time</h3><p>Footings cure overnight before rails go on. It is the main reason we don’t promise “one-day” fences.</p></div>
<div class="tile" data-rv><div class="ti">{ico("refresh")}</div><h3>Weather</h3><p>Rain delays post-setting, not just comfort. If we have to move your date, you’ll hear from us the evening before, not the morning of.</p></div>
<div class="tile" data-rv><div class="ti">{ico("check-c")}</div><h3>Cleanup</h3><p>Old fence and concrete hauled off, magnetic sweep for fasteners, and sawdust blown off patios and pools before we leave.</p></div>
</div></div></section>
<section class="band stone" aria-labelledby="h-pay"><div class="wrap"><div class="split">
<div>{eyebrow("Payment")}<h2 id="h-pay">Fair terms, stated plainly.</h2><p class="lead mt-2">A deposit orders your materials. The balance is due after the final walkthrough, when you’ve seen the finished fence. Not before.</p>
{checks(["<b>25% deposit</b> to schedule and order materials", "<b>Balance at completion</b>, after you sign off on the walkthrough", "<b>Card, check, ACH or financing</b>. No surcharge for checks or ACH", "<b>Commercial</b>: AIA billing, retainage and lien waivers on request"])}
<div class="actions">{btn("Financing options", "/financing/", "ghost", "arrow")}</div></div>
<div class="fig wide" data-rv>{img("crew-drill", "A Conlee crew member fastening a rail", "(max-width:980px) 100vw, 50vw")}</div>
</div></div></section>'''
    fq = [('Do I need to be home during installation?', 'Only at the start of day one, to walk the line with the crew lead, and at the final walkthrough. Gates need to be unlocked and pets kept inside.'),
          ('What if my neighbor and I are splitting the cost?', 'We can prepare a proposal addressed to both households and split the invoice. Both owners sign the proposal so there’s no confusion about the line or the good side.'),
          ('Who marks the property line?', 'You do, with a survey or pins a surveyor has set. We build on the line you show us, typically a few inches inside it. If there’s any doubt, we recommend a pin survey before we dig.'),
          ('How long is the proposal good for?', 'Thirty days. Lumber and steel prices move, so after 30 days we’ll re-check material costs before you sign.')]
    sink = []
    body += f'''<section class="band" aria-labelledby="h-pf"><div class="wrap narrow">{sh("Questions", "About the process", center=True)}{faq(fq, sink)}</div></section>{cta_band()}'''
    return dict(path='process/', title='How We Work | Conlee Fencing, Dallas–Fort Worth', desc='Our seven-step process: free on-site estimate, a written proposal in 48 hours, permits and HOA handled, and a 2–3 day install by our own crews.',
                body=body, crumbs=crumbs, faq=sink, og='crew-team')

def warranty_page():
    crumbs = [('Home', '/'), ('Warranty', None)]
    cov = [
        ('Workmanship', '10 years', 'Anything we built that fails because of how we built it: loose rails, popped pickets, failed welds, hardware we installed. Transferable to the next owner.'),
        ('Straight Post Guarantee', '10 years', 'If a post we set leans more than 1 inch out of plumb, measured over 4 feet, we reset it at no charge. Clay, wind or settling: it doesn’t matter why.'),
        ('Gate adjustment', '2 years', 'Gates sag a little as hinges seat and wood dries. Call us and we’ll come back to adjust any gate we built, free, for two years.'),
        ('Gate operators', '2 years labor', 'Our labor on operators, keypads and safety devices for two years. Parts carry the manufacturer’s warranty, which we register for you.'),
        ('Materials', 'Manufacturer', 'Vinyl and aluminum typically carry lifetime limited warranties; powder-coated steel and slats carry their maker’s terms. We register them in your name.'),
    ]
    rows = ''.join(f'<div class="wr" data-rv><div class="wr-k"><b>{a}</b><span>{b}</span></div><p>{c}</p></div>' for a, b, c in cov)
    body = phero('The Conlee warranty, in plain English.', 'Ten years on our workmanship. The Straight Post Guarantee on every post we set. One page, no fine print, and it transfers if you sell.', crumbs, None,
                 facts=[('shield', '10-year workmanship'), ('level', 'Straight Post Guarantee'), ('refresh', 'Transferable')], eb='Warranty')
    body += f'''<section class="band" aria-labelledby="h-cov"><div class="wrap"><div class="split top wide-l">
<div>{eyebrow("What’s covered")}<h2 id="h-cov">Coverage at a glance</h2><div class="wtable mt-3">{rows}</div></div>
<aside class="sticky-col"><div class="cert" data-rv><div class="cert-h"><svg viewBox="0 0 64 64" width="40" height="40" aria-hidden="true"><use href="#mark"/></svg><div><b>Certificate of Warranty</b><span>Registered at final walkthrough</span></div></div>
<dl><div><dt>Owner</dt><dd>Your name</dd></div><div><dt>Property</dt><dd>Your address</dd></div><div><dt>Scope</dt><dd>As built, per proposal</dd></div><div><dt>Workmanship</dt><dd>10 years from completion</dd></div><div><dt>Posts</dt><dd>Straight Post Guarantee</dd></div><div><dt>Transfer</dt><dd>Automatic on sale of home</dd></div></dl>
{seal()}</div></aside></div></div></section>
<section class="band stone" aria-labelledby="h-not"><div class="wrap"><div class="grid-2">
<div class="panel" data-rv>{eyebrow("What isn’t covered")}<h3 class="h3" id="h-not">We’d rather tell you now.</h3>
<ul class="xlist"><li>Damage from fallen trees, vehicles, or storms beyond normal Texas weather (that’s usually homeowner’s insurance, and we help with the claim)</li><li>Natural cedar behavior: graying, checking, small splits and color variation</li><li>Changes or repairs made by someone else</li><li>Sprinkler overspray damage to wood and stain</li><li>Soil erosion or grade changes made after installation</li></ul></div>
<div class="panel" data-rv>{eyebrow("How to file a claim")}<h3 class="h3">Three steps, one phone call.</h3>
<ol class="nlist"><li><b>Call or write.</b> {CO["phone"]}, or the contact form. Mention your address and a description.</li><li><b>Send a photo or two.</b> It helps us bring the right parts the first time.</li><li><b>We schedule a visit</b>, typically within 5 business days, and fix what’s covered at no cost.</li></ol>
<div class="actions">{btn("Request warranty service", "/contact/?topic=warranty", "ink", "arrow")}</div></div>
</div></div></section>
<section class="band ink slats" aria-labelledby="h-why"><div class="wrap"><div class="split">
<div><div class="draw"><div class="draw-t"><span>Detail 01 · Why posts stay straight</span><span>Not to scale</span></div>{post_section(True)}</div></div>
<div>{eyebrow("Why we can offer it")}<h2 id="h-why">A guarantee is only as good as the hole.</h2><p class="lead mt-2">Most fence warranties exclude leaning posts because most fences are built on wood posts in shallow holes. Ours are galvanized steel in belled footings 36 inches deep, so we can put the guarantee in writing.</p>
{guarantee(True)}<div class="actions">{btn("Why fences lean in DFW", "/resources/clay-soil-posts/", "ghost", "arrow")}</div></div>
</div></div></section>'''
    fq = [('Is the warranty transferable?', 'Yes. The workmanship warranty and the Straight Post Guarantee transfer automatically to the next owner of the home for the rest of the 10-year term. Nothing to file.'),
          ('Do I have to stain my cedar fence to keep the warranty?', 'No. Staining protects the wood and the look, but the structural warranty doesn’t depend on it.'),
          ('What about storm damage?', 'Damage from severe storms and fallen trees is generally a homeowner’s insurance matter. We document it with photos and a line-item estimate for your adjuster and can often start within days.'),
          ('Does the warranty cover fences built by another company?', 'No, but we repair other companies’ fences every week. A repair we do carries our one-year workmanship warranty.')]
    sink = []
    body += f'<section class="band" aria-labelledby="h-wf"><div class="wrap narrow">{sh("Questions", "Warranty questions", center=True)}{faq(fq, sink)}</div></section>{cta_band()}'
    return dict(path='warranty/', title='Warranty & Straight Post Guarantee | Conlee Fencing', desc='Ten-year transferable workmanship warranty and the Straight Post Guarantee: if a post we set leans more than an inch in ten years, we reset it free.',
                body=body, crumbs=crumbs, faq=sink)

def reviews_page():
    crumbs = [('Home', '/'), ('Reviews', None)]
    tmap = {'Board-on-board cedar': 'res', 'Fence replacement': 'res', 'Ornamental steel + drive gate': 'gates', 'Horizontal cedar': 'res', 'Commercial: sports backstop': 'com',
            'Pool fence (aluminum)': 'res', 'Storm repair': 'repair', 'Cedar restain': 'repair', 'Commercial: perimeter security': 'com', 'Aluminum + vinyl': 'res', 'Vinyl privacy': 'res'}
    cards = []
    for n, city, proj, date, s, q in REVIEWS:
        st = '★' * s + '☆' * (5 - s)
        cards.append(f'<figure class="rv" data-t="{tmap.get(proj, "res")}"><span class="stars" aria-label="{s} out of 5 stars">{st}</span>'
                     f'<blockquote>“{q}”</blockquote><figcaption><span><b>{n}</b>{city} · {date}</span><span class="proj">{proj}</span></figcaption></figure>')
    chips = ''.join(f'<button class="chip" type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in
                    [('all', 'All reviews'), ('res', 'Residential'), ('gates', 'Gates'), ('repair', 'Repair & staining'), ('com', 'Commercial')])
    bars = ''.join(f'<div><span>{k} ★</span><i style="--w:{v}%"></i><span>{v}%</span></div>' for k, v in [(5, 94), (4, 4), (3, 1), (2, 0.5), (1, 0.5)])
    body = phero('4.9 stars from 1,600 neighbors.', 'Every review below is a sample written for this concept site. On a live site, this page pulls verified reviews from Google with names, dates and replies from our team.', crumbs, None, eb='Reviews',
                 facts=[('star', '4.9 average'), ('users', '1,612 Google reviews'), ('chat', 'Every review answered')])
    body += f'''<section class="band" aria-labelledby="h-rs"><div class="wrap"><div class="split top">
<div><h2 id="h-rs" class="sr">Rating summary</h2><div class="rv-sum"><strong>4.9</strong><div><span class="stars" aria-hidden="true">★★★★★</span><span>1,612 Google reviews</span></div></div><div class="rv-bars" aria-label="Rating distribution">{bars}</div></div>
<div><p class="lead">What customers mention most: <b>crews that show up when promised</b>, <b>straight lines and clean job sites</b>, and <b>estimators who explain the why</b>. When something goes wrong, we answer publicly and fix it.</p>
<div class="actions">{btn("Get a free estimate", "/estimate/", "primary", "arrow")}{btn("See our work", "/gallery/", "ghost")}</div></div></div></div></section>
<section class="band stone tight-top" aria-label="Customer reviews" data-rvf><div class="wrap"><div class="filters" role="group" aria-label="Filter reviews">{chips}</div><div class="rv-grid">{"".join(cards)}</div></div></section>
{cta_band("Join 26,000 DFW homeowners and businesses.")}'''
    return dict(path='reviews/', title='Reviews | Conlee Fencing, Dallas–Fort Worth', desc='Read what DFW homeowners, builders and property managers say about Conlee Fencing. 4.9 stars from 1,600+ Google reviews (sample content).', body=body, crumbs=crumbs)

def about_page():
    crumbs = [('Home', '/'), ('About', None)]
    tl = [('1988', 'Ray Conlee opens for business', 'A post-hole digger, a 1979 Ford and a cedar fence for a neighbor in Grand Prairie. By the end of the year, 61 fences.'),
          ('1996', 'First commercial contract', 'Perimeter fencing for a logistics yard near the airport. The commercial division grows from there.'),
          ('2004', 'The Railyard Way yard', 'A five-acre yard with a welding shop, so gates and steel frames are built in-house instead of bought.'),
          ('2008', 'Steel posts become standard', 'After watching wood posts fail in DFW clay, every Conlee wood fence moves to galvanized steel posts and 36″ footings.'),
          ('2015', 'Gates & automation', 'A dedicated team for operators, access control and safety compliance, trained on UL 325 and ASTM F2200.'),
          ('2019', 'Second generation', 'Erin Conlee becomes president after twelve years running estimating and operations.'),
          ('2026', '22 crews, 85 people', 'More than 26,000 fences across nine counties, still built entirely by our own employees.')]
    tlh = '<ol class="tl">' + ''.join(f'<li data-rv><time>{a}</time><div><b>{b}</b><span>{c}</span></div></li>' for a, b, c in tl) + '</ol>'
    people = [('RC', 'Ray Conlee', 'Founder', 'Still walks job sites on Fridays. Has opinions about post depth.'),
              ('EC', 'Erin Conlee', 'President', 'Joined in 2007 as an estimator. Runs the company and the warranty desk.'),
              ('MW', 'Marcus Webb', 'Commercial division', 'Twenty years in commercial fencing and access control. Handles bids, bonding and submittals.'),
              ('LO', 'Luis Ortega', 'Field operations', 'Started on a crew in 2001. Trains every new installer in the yard before they set a post.'),
              ('DW', 'Dana Whitfield', 'Estimating manager', 'An AFA Certified Fence Contractor. Leads the team of nine residential estimators.')]
    ph = '<div class="people">' + ''.join(f'<div class="person" data-rv><div class="av">{a}</div><b>{n}</b><span>{r}</span><p>{d}</p></div>' for a, n, r, d in people) + '</div>'
    creds = [('award', 'American Fence Association', 'Member company with a Certified Fence Contractor on staff'), ('shield', 'Fully insured', '$2M general liability, auto and umbrella coverage'),
             ('users', 'Workers’ comp on every employee', 'Not required in Texas. We carry it anyway'), ('hat', 'OSHA 30 supervisors', 'Every crew lead and project manager'),
             ('gate', 'Gate safety trained', 'UL 325 and ASTM F2200 compliance on every automated gate'), ('doc', 'Bonding available', 'Bid, performance and payment bonds for commercial work')]
    ch = '<div class="creds">' + ''.join(f'<div class="cred">{ico(i)}<div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in creds) + '</div>'
    body = phero('Family-owned in Grand Prairie since 1988.', 'Two generations, 85 employees, 22 in-house crews and one standard: build every fence like it’s going around our own back yard.', crumbs, 'dallas-sunset', '50% 60%',
                 facts=[('cal', 'Since 1988'), ('users', '85 employees'), ('fence', '26,000+ fences')], eb='Our story')
    body += f'''<section class="band" aria-labelledby="h-st"><div class="wrap"><div class="split">
<div>{eyebrow("Three rules")}<h2 id="h-st">Dig deep. Show up. Leave it clean.</h2><p class="lead mt-2">Ray Conlee started the company with three rules, and they still hang in the crew room. Most of what customers say about us comes back to one of them.</p>
<div class="rules mt-3"><div data-rv><b>01</b><h3>Dig deep</h3><p>36-inch belled footings on steel posts, every time, even when nobody would know the difference for a few years.</p></div>
<div data-rv><b>02</b><h3>Show up</h3><p>When we say Tuesday at 7:30, the truck is in front of your house at 7:30 on Tuesday. If weather moves it, you hear the night before.</p></div>
<div data-rv><b>03</b><h3>Leave it clean</h3><p>Old fence gone, concrete gone, nails swept, neighbors’ side left the way we found it.</p></div></div></div>
<div class="fig-stack" data-rv><div class="fig tall">{img("crew-team", "Conlee crew members reviewing a project", "(max-width:980px) 100vw, 50vw")}</div><div class="fig inset sq">{img("drill-closeup", "Close-up of a drill driving a fastener", "240px")}</div></div>
</div></div></section>
<section class="band ink slats" aria-labelledby="h-tl"><div class="wrap"><div class="split top">
<div>{eyebrow("Since 1988")}<h2 id="h-tl">Thirty-eight years in DFW.</h2><p class="lead mt-2">From one truck to 22 crews, without ever handing a job to a subcontractor.</p>
{stats([("38", "Years in business"), ("22", "In-house crews"), ("85", "Employees, all W-2"), ("9", "Counties served")])}</div>
<div>{tlh}</div></div></div></section>
<section class="band" aria-labelledby="h-pp"><div class="wrap">{sh("Leadership", "The people you’ll actually talk to.", "Call the office and you’ll reach someone who works in Grand Prairie and has stood in a lot of back yards.")}{ph}</div></section>
<section class="band stone" aria-labelledby="h-cr"><div class="wrap">{sh("Credentials", "Licensed, insured and accountable.", "Texas doesn’t license fence contractors, which is exactly why these matter. Ask any contractor you’re considering for the same list.")}{ch}</div></section>
<section class="band" aria-labelledby="h-yd"><div class="wrap"><div class="split">
<div class="fig wide" data-rv>{img("gate-shadows", "A steel gate in the Conlee display yard", "(max-width:980px) 100vw, 50vw")}</div>
<div>{eyebrow("Visit us")}<h2 id="h-yd">Walk the display yard.</h2><p class="lead mt-2">Forty full-size fence and gate sections, every stain color on real cedar, and working gate operators you can open yourself. No appointment needed.</p>
{spec([("Address", f'{CO["street"]}, {CO["city"]}, TX {CO["zip"]}'), ("Hours", CO["hours"]), ("Phone", f'<a href="tel:{CO["tel"]}">{CO["phone"]}</a>')])}
<div class="actions">{btn("Contact & directions", "/contact/", "ink", "arrow")}</div></div></div></div></section>
{cta_band()}'''
    return dict(path='about/', title='About Conlee Fencing | Family-Owned in Grand Prairie Since 1988', desc='Since 1988, Conlee Fencing has built 26,000+ fences across Dallas–Fort Worth with 22 in-house crews. Meet the family and team behind the work.',
                body=body, crumbs=crumbs, og='crew-team')

def areas_page():
    crumbs = [('Home', '/'), ('Service areas', None)]
    by_county = {}
    for name, la, lo, county, big in CITIES:
        by_county.setdefault(county, []).append(name)
    lis = ''.join(f'<li data-city="{esc(n)}" tabindex="0"><b>{n}</b><span>{c} Co.</span></li>' for n, la, lo, c, b in sorted(CITIES, key=lambda x: x[0]))
    counties = [('Dallas', 'Dallas, Irving, Garland, Mesquite, Richardson, Highland Park, Grand Prairie, Cedar Hill, DeSoto'), ('Tarrant', 'Fort Worth, Arlington, Southlake, Keller, Colleyville, Grapevine, Mansfield, North Richland Hills'),
                ('Collin', 'Plano, Frisco, McKinney, Allen, Prosper, Wylie'), ('Denton', 'Denton, Lewisville, Flower Mound, Carrollton, Little Elm'), ('Rockwall', 'Rockwall, Heath, Fate'),
                ('Ellis', 'Waxahachie, Midlothian, Red Oak'), ('Johnson', 'Burleson, Cleburne, Joshua'), ('Parker', 'Weatherford, Aledo, Willow Park'), ('Kaufman', 'Forney, Terrell, Kaufman')]
    ct = ''.join(f'<div class="cty" data-rv><b>{c} County</b><span>{t}</span></div>' for c, t in counties)
    body = phero('Nine counties. One yard in the middle.', 'Our yard sits in Grand Prairie, between downtown Dallas and downtown Fort Worth. Crews roll out at 7:00 and reach most of the Metroplex within 45 minutes.', crumbs, 'dallas-day', '50% 50%',
                 facts=[('pin', 'Grand Prairie HQ'), ('map', '9 counties'), ('truck', '22 crews daily')], eb='Service areas')
    body += f'''<section class="band" aria-labelledby="h-map"><div class="wrap"><div class="split top wide-l">
<div data-rv>{dfw_map()}</div>
<div>{eyebrow("Check your address")}<h2 id="h-map">Are we in your area?</h2><p class="lead mt-2">If you’re inside the outer ring, the answer is almost certainly yes. Enter your ZIP to check.</p>
<div class="field mt-3" style="max-width:300px"><label for="zchk">ZIP code</label><input id="zchk" inputmode="numeric" maxlength="5" autocomplete="postal-code" data-zip placeholder="e.g. 75050"><div class="zipout" aria-live="polite"></div></div>
{checks(["Free on-site estimates anywhere in the nine counties", "Commercial projects statewide on request", "Storm response priority for existing customers"])}
<div class="actions">{btn("Request an estimate", "/estimate/", "primary", "arrow")}</div></div></div></div></section>
<section class="band stone" aria-labelledby="h-ct"><div class="wrap">{sh("By county", "Where we build every week.")}<div class="ctys">{ct}</div></div></section>
<section class="band" aria-labelledby="h-cl"><div class="wrap">{sh("Cities", "Cities on the map", "Hover a city to find it on the map above.")}<ul class="areas" data-map-list>{lis}</ul>
<div class="callout mt-3"><b>City rules differ</b>Height limits, permit requirements and pool barrier rules vary from city to city, and HOAs add their own. Your estimator checks both before writing your proposal. <a href="/resources/permits-property-lines/">Read the permit guide</a>.</div></div></section>
{cta_band()}'''
    return dict(path='service-areas/', title='Service Areas | Fence Contractor Across Dallas–Fort Worth | Conlee Fencing', desc='Conlee Fencing serves Dallas, Tarrant, Collin, Denton, Rockwall, Ellis, Johnson, Parker and Kaufman counties from our yard in Grand Prairie.',
                body=body, crumbs=crumbs, og='dallas-day')

def contact_page():
    crumbs = [('Home', '/'), ('Contact', None)]
    form = f'''<form class="panel" action="/forms/submit.php" method="post" data-form novalidate>
<h2 class="h3">Send us a message</h2><p class="mute mt-1 mb-2">For a fence estimate, the <a href="/estimate/">estimate request</a> is faster. For anything else, write here.</p>
<input type="hidden" name="form" value="contact"><input type="hidden" name="_t" value="">
<div class="hp" aria-hidden="true"><label>Company website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row"><div class="field"><label for="c-n">Name</label><input id="c-n" name="name" autocomplete="name" required><span class="err">Please enter your name.</span></div>
<div class="field"><label for="c-p">Phone</label><input id="c-p" name="phone" type="tel" autocomplete="tel" inputmode="tel" required data-phone><span class="err">Please enter a phone number we can call.</span></div></div>
<div class="row"><div class="field"><label for="c-e">Email <span class="opt">optional</span></label><input id="c-e" name="email" type="email" autocomplete="email"><span class="err">Please check the email address.</span></div>
<div class="field"><label for="c-t">Topic</label><select id="c-t" name="topic" required><option value="">Choose one</option><option value="estimate">Residential estimate</option><option value="commercial">Commercial project or bid</option><option value="warranty">Warranty service</option><option value="repair">Repair or storm damage</option><option value="careers">Careers</option><option value="other">Something else</option></select><span class="err">Choose a topic.</span></div></div>
<div class="field"><label for="c-m">Message</label><textarea id="c-m" name="message" required maxlength="3000"></textarea><span class="err">Please add a short message.</span></div>
<label class="chk"><input type="checkbox" name="consent" value="1" required><span>You may call or text me about this request. Message and data rates may apply.</span></label>
<button class="btn btn-primary btn-lg" type="submit">Send message{ico("arrow")}</button>
<div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div></form>'''
    info = f'''<div class="cinfo">
<a class="cbox" href="tel:{CO["tel"]}">{ico("phone")}<div><span>Residential estimates & service</span><b>{CO["phone"]}</b><small>{CO["hours"]}</small></div></a>
<a class="cbox" href="tel:{CO["tel_c"]}">{ico("building")}<div><span>Commercial estimating & bids</span><b>{CO["phone_c"]}</b><small>Mon–Fri 7–5</small></div></a>
<div class="cbox">{ico("pin")}<div><span>Yard & display center</span><b>{CO["street"]}</b><small>{CO["city"]}, TX {CO["zip"]} · walk-ins welcome</small></div></div>
<div class="cbox">{ico("storm")}<div><span>After a storm</span><b>Priority scheduling</b><small>Existing customers get first call on emergency repairs. <a href="/resources/storm-damage/">What to do first</a></small></div></div>
</div>'''
    body = phero('Talk to a real person in Grand Prairie.', 'Our office answers from 7 a.m. to 6 p.m. on weekdays and Saturday mornings. Estimates are free and on site.', crumbs, None, eb='Contact',
                 facts=[('phone', CO['phone']), ('clock', CO['hours']), ('pin', 'Grand Prairie, TX')])
    body += f'<section class="band" aria-label="Contact options"><div class="wrap"><div class="split top wide-r">{info}{form}</div></div></section>'
    return dict(path='contact/', title='Contact Conlee Fencing | Grand Prairie, TX', desc='Call (972) 555-0148, send a message, or visit the display yard in Grand Prairie. Free on-site fence estimates across Dallas–Fort Worth.', body=body, crumbs=crumbs)

def privacy_page():
    crumbs = [('Home', '/'), ('Privacy', None)]
    body = phero('Privacy', 'How this concept site handles what you type into it.', crumbs, None, cls='light')
    body += f'''<section class="band" aria-label="Privacy policy"><div class="wrap narrow"><div class="prose">
<div class="callout dark"><b>Concept site</b>Conlee Fencing is a fictional company created by Big Blue Web to demonstrate a contractor website. Forms on this site validate your entries and then discard them. Nothing is emailed, stored or shared.</div>
<h2>What a live version would collect</h2><p>On a production site, the estimate and contact forms would collect the details you enter (name, phone, email, address, project information and any photos) so the company can respond to your request and prepare an estimate.</p>
<h2>How it would be used</h2><ul><li>To contact you about your request and schedule an estimate</li><li>To prepare a proposal and, if you hire the company, to perform and warranty the work</li><li>Never sold, rented or shared with marketers</li></ul>
<h2>Cookies and storage</h2><p>This site stores two small preferences in your browser: the brand direction you chose in the concept bar, and whether you hid that bar. A quick-request form may also keep its answers for the current tab so the full estimate form can pick them up. No advertising or analytics cookies are set.</p>
<h2>Search engines</h2><p>Every page asks search engines not to index it, because this is a demonstration rather than a real business.</p>
<h2>Questions</h2><p>Questions about this concept site can go to Big Blue Web.</p></div></div></section>'''
    return dict(path='privacy/', title='Privacy | Conlee Fencing (Concept Site)', desc='How this Conlee Fencing concept site handles form entries and browser storage.', body=body, crumbs=crumbs)

def notfound_page():
    body = f'''<section class="band err-page"><div class="wrap narrow center">{eyebrow("404 · Off the line")}<h1 class="h1">We couldn’t find that page.</h1>
<p class="lead mt-2" style="margin-inline:auto;max-width:52ch">It may have moved, or the link may be mistyped. These are the pages people look for most.</p>
<div class="actions" style="justify-content:center">{btn("Go to the home page", "/", "primary", "arrow")}{btn("Get a free estimate", "/estimate/", "ghost")}</div>
<div class="rel mt-4" style="text-align:left">{"".join(f'<a href="{h}">{t}{ico("arrow")}</a>' for t, h in [("Residential fencing", "/residential/"), ("Commercial fencing", "/commercial/"), ("Gates & automation", "/gates/"), ("Project gallery", "/gallery/")])}</div>
</div></section>'''
    return dict(path='404.html', title='Page not found | Conlee Fencing', desc='The page you were looking for could not be found.', body=body)

def pages():
    return [process_page(), warranty_page(), reviews_page(), about_page(), areas_page(), contact_page(), privacy_page(), notfound_page()]
