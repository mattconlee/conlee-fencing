from kit import *

# ---------------------------------------------------------------- gallery
GAL = [
 ('horizontal-cedar-gate', 'Horizontal cedar with steel-framed gate', 'Dallas · Lakewood', 'res modern gates', False, 'Six-foot horizontal cedar around a new patio, with a matching walk gate on a welded steel frame.', [('Length', '148 LF'), ('Height', '6 ft'), ('Posts', 'Steel, 6 ft on center'), ('Finish', 'Cedar-tone oil stain'), ('On site', '3 days')]),
 ('cedar-yard', 'Spaced cedar picket along a tree line', 'Denton', 'res wood', True, 'A 4-ft spaced picket fence that keeps a dog in without walling off the trees behind it. Pickets gapped 1-1/2 inches so the line reads open from the house.', [('Length', '148 LF'), ('Height', '4 ft'), ('Posts', 'Steel, 8 ft on center'), ('Pickets', '1×4 cedar, 1-1/2″ gap'), ('On site', '2 days')]),
 ('estate-iron-gate', 'Estate frontage and powered drive gate', 'Southlake', 'res metal gates', False, 'Ornamental steel frontage with a double swing drive gate, UL 325 operator, photo eyes and a keypad on a gooseneck pedestal.', [('Length', '320 LF'), ('Height', '5 ft, 7 ft at gate'), ('Gate', '16 ft double swing'), ('Access', 'Keypad + phone app'), ('On site', '5 days')]),
 ('pool-modern', 'Aluminum pool enclosure', 'McKinney', 'res pool metal', False, 'A 5-ft aluminum barrier around a new pool, with self-closing, self-latching gates. Passed city inspection the first time.', [('Length', '186 LF'), ('Height', '5 ft'), ('Gates', '2 walk gates, pool code'), ('Color', 'Black'), ('On site', '2 days')]),
 ('security-razor', 'Industrial perimeter with razor coil', 'Grand Prairie', 'com security', False, 'An 8-ft industrial chain link perimeter with razor coil around a 14-acre logistics yard, plus two cantilever gates with card access.', [('Length', '6,200 LF'), ('Height', '8 ft + coil'), ('Gates', '2 × 36 ft cantilever'), ('Access', 'Card readers, exit loops'), ('Duration', '5 weeks')]),
 ('ornamental-steel-row', 'Flat-top ornamental steel', 'Highland Park', 'res metal', True, 'Four-foot flat-top steel along a front walk, with panels racked to follow a gentle slope.', [('Length', '96 LF'), ('Height', '4 ft'), ('Color', 'Satin black'), ('On site', '1 day')]),
 ('sliding-gate', 'Custom panel slide gate', 'Preston Hollow', 'res gates', False, 'A laser-cut steel panel slide gate on a V-track with a UL 325 operator, photo eyes and edge sensors.', [('Opening', '18 ft'), ('Type', 'V-track slide'), ('Operator', 'UL 325, battery backup'), ('Access', 'Remotes + keypad')]),
 ('tennis-court', 'Tennis court enclosure and windscreen', 'Mansfield', 'com sports', False, 'Ten-foot black vinyl-coated chain link around two courts, with windscreen and walk gates.', [('Length', '720 LF'), ('Height', '10 ft'), ('Fabric', '9-gauge, black'), ('Duration', '1 week')]),
 ('white-fence-farmhouse', 'Vinyl picket at a new farmhouse', 'Prosper', 'res vinyl', False, 'A white vinyl picket fence with steel-reinforced posts along a new front yard.', [('Length', '140 LF'), ('Height', '4 ft'), ('Posts', 'Vinyl over galvanized steel'), ('On site', '1 day')]),
 ('backyard-privacy', 'Side-by-side cedar perimeter', 'Rockwall', 'res wood', False, 'A full back-yard perimeter replacing a leaning fence on wood posts. Old concrete removed.', [('Length', '264 LF'), ('Height', '6 ft'), ('Removal', '250 LF + footings'), ('On site', '3 days')]),
 ('iron-brick', 'Townhome frontage', 'Uptown Dallas', 'com metal', True, 'Commercial-weight ornamental steel along a row of townhomes, with pedestrian gates on maglocks.', [('Length', '410 LF'), ('Height', '4 ft'), ('Gates', '6 pedestrian'), ('Duration', '1 week')]),
 ('modern-entry', 'Walnut entry screen', 'Arlington', 'res modern', False, 'A horizontal screen wall in walnut-stained cedar to frame a modern entry.', [('Length', '36 LF'), ('Height', '7 ft'), ('Finish', 'Dark walnut'), ('On site', '1 day')]),
 ('razor-wall', 'Razor coil retrofit', 'Irving', 'com security', False, 'Razor coil added above an existing masonry wall and chain link line to stop climb-overs.', [('Length', '1,150 LF'), ('Type', 'Single coil, 30″'), ('Duration', '4 days')]),
 ('ranch-gate', 'Ranch gate and pipe fence', 'Aledo', 'res gates chain', False, 'A galvanized ranch gate on a pipe-fence frontage for acreage.', [('Opening', '16 ft'), ('Fence', 'Pipe and wire'), ('On site', '2 days')]),
 ('pool-portrait', 'Amenity pool barrier', 'Fort Worth', 'com pool metal', True, 'A code-compliant barrier for an apartment amenity pool, with self-closing gates and panic hardware.', [('Length', '280 LF'), ('Height', '5 ft'), ('Gates', '3, self-closing'), ('Duration', '1 week')]),
 ('sports-courts', 'Multi-court complex', 'Frisco', 'com sports', False, 'Perimeter and divider fencing for a four-court sports complex.', [('Length', '960 LF'), ('Height', '10 ft'), ('Duration', '2 weeks')]),
 ('white-picket-house', 'Vinyl picket and lawn', 'Colleyville', 'res vinyl', False, 'A classic white picket along a corner lot, with a matching walk gate.', [('Length', '118 LF'), ('Height', '3.5 ft'), ('On site', '1 day')]),
 ('chain-link-padlock', 'Chain link walk gate', 'Garland', 'res chain', False, 'A galvanized chain link gate with a padlock hasp for a side-yard equipment area.', [('Opening', '4 ft'), ('Height', '5 ft'), ('On site', 'Half day')]),
 ('black-stained-wood', 'Semi-solid black on cedar', 'Plano', 'res wood', False, 'Side-by-side cedar finished in a semi-solid black stain for a contemporary yard.', [('Length', '176 LF'), ('Height', '6 ft'), ('Finish', 'Semi-solid black'), ('On site', '2 days + stain')]),
 ('construction-sign', 'Temporary construction fence', 'Dallas', 'com', False, 'Rental panels with screen around a downtown renovation, installed overnight.', [('Length', '640 LF'), ('Panels', '6 × 12 ft on stands'), ('Term', '9 months')]),
 ('cattle-fence', 'Livestock fence on acreage', 'Weatherford', 'res chain', False, 'Woven wire on steel line posts with braced H-corners for cattle.', [('Length', '3,400 LF'), ('Height', '4.5 ft'), ('Duration', '1 week')]),
]
CHIPS = [('all', 'All'), ('res', 'Residential'), ('com', 'Commercial'), ('wood', 'Wood'), ('modern', 'Horizontal & modern'), ('metal', 'Steel & aluminum'), ('vinyl', 'Vinyl'), ('chain', 'Chain link & wire'), ('pool', 'Pool'), ('gates', 'Gates')]

def gallery_page():
    crumbs = [('Home', '/'), ('Gallery', None)]
    cnt = lambda k: sum(1 for g in GAL if k == 'all' or k in g[3].split())
    chips = ''.join(f'<button class="chip" type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}<small>{cnt(k)}</small></button>' for k, v in CHIPS)
    items = ''
    for n, t, loc, cats, tall, d, sp in GAL:
        tpl = (f'<template>{eyebrow(loc)}<h2>{t}</h2><p class="mute">{d}</p>{spec(sp)}'
               f'<div class="actions">{btn("Start a similar project", "/estimate/", "primary", "arrow", "sm")}</div></template>')
        items += (f'<button class="gi{" tall" if tall else ""}" type="button" data-cat="{cats}" data-alt="{esc(t)}" aria-label="{esc(t)}, {esc(loc)}: view details">'
                  f'{img(n, "", "(max-width:560px) 100vw, (max-width:980px) 50vw, 33vw")}<span class="gi-t"><b>{t}</b><span>{loc}</span></span>{tpl}</button>')
    lb = f'''<dialog class="lb" aria-label="Project details"><div class="lb-in"><div class="lb-img"></div><div class="lb-b"><div class="lb-body"></div>
<div class="lb-nav"><button type="button" data-lb-prev aria-label="Previous project">{ico("chev-l")}</button><button type="button" data-lb-next aria-label="Next project">{ico("chev-r")}</button><span class="mono mute" data-lb-n></span></div></div></div>
<button class="lb-x" type="button" aria-label="Close">{ico("close")}</button></dialog>'''
    body = phero('Project gallery', 'Residential and commercial projects from across Dallas–Fort Worth. Filter by material or project type, and open any project for the details.', crumbs, None, eb='Recent work',
                 facts=[('fence', '26,000+ fences since 1988'), ('map', '9 counties'), ('camera' if False else 'eye', 'Before & after below')])
    body += f'''<section class="band tight" aria-label="Projects" data-gal><div class="wrap"><div class="gal-h"><div class="filters" role="group" aria-label="Filter projects">{chips}</div><span class="mono mute" data-gal-count aria-live="polite"></span></div>
<div class="gal">{items}</div><p class="gal-empty">No projects in this category yet.</p></div></section>{lb}
<section class="band stone" aria-labelledby="h-ba"><div class="wrap">{sh("Before & after", "Restaining brings cedar back.", "Drag the handle to compare. Both fences were washed, brightened and sealed with an oil-based stain in one day.")}
<div class="grid-2"><figure class="m0"><div class="ba" data-ba>{img("horizontal-cedar-gate-weathered", "Horizontal cedar fence weathered gray", "(max-width:640px) 100vw, 50vw", "ba-before")}{img("horizontal-cedar-gate", "The same fence after restaining", "(max-width:640px) 100vw, 50vw", "ba-after")}<span class="ba-l l">Before</span><span class="ba-l r">After</span><input type="range" min="0" max="100" value="50" aria-label="Horizontal cedar before and after: drag to compare"><span class="ba-h"></span></div><figcaption class="cap">Horizontal cedar, Lakewood · cedar tone</figcaption></figure>
<figure class="m0"><div class="ba" data-ba>{img("cedar-yard-weathered", "Cedar picket fence weathered gray", "(max-width:640px) 100vw, 50vw", "ba-before")}{img("cedar-yard", "The same fence after restaining", "(max-width:640px) 100vw, 50vw", "ba-after")}<span class="ba-l l">Before</span><span class="ba-l r">After</span><input type="range" min="0" max="100" value="50" aria-label="Board-on-board before and after: drag to compare"><span class="ba-h"></span></div><figcaption class="cap">Board-on-board, Frisco · natural cedar</figcaption></figure></div>
<p class="small mute mt-2">Before images are digitally simulated for this concept site.</p></div></section>{cta_band("Like what you see? Let’s talk about yours.")}'''
    return dict(path='gallery/', title='Fence Project Gallery | Conlee Fencing, Dallas–Fort Worth', desc='Browse residential and commercial fence and gate projects across DFW: cedar, horizontal, ornamental steel, vinyl, chain link, pools and gates.',
                body=body, crumbs=crumbs, og='horizontal-cedar-gate')

# ---------------------------------------------------------------- designer
FAMS = [('wood', 'Wood privacy', 'fence'), ('modern', 'Horizontal', 'layers'), ('metal', 'Ornamental', 'post'), ('vinyl', 'Vinyl', 'home'), ('chain', 'Chain link', 'grid')]
VSTYLES = [('bob', 'wood', 'Board-on-board', 'No gaps, most popular'), ('sbs', 'wood', 'Side-by-side', 'Economical privacy'), ('shadow', 'wood', 'Shadowbox', 'Same both sides'),
           ('horiz', 'modern', 'Horizontal, tight', 'Full privacy'), ('slat', 'modern', 'Gapped slat', 'Lighter, architectural'), ('steelframe', 'modern', 'Steel-framed', 'Flattest, most durable'),
           ('orn-flat', 'metal', 'Flat top', 'Clean and pool-friendly'), ('orn-spear', 'metal', 'Spear top', 'Classic estate look'), ('puppy', 'metal', 'Pool & pet', 'Closer bottom pickets'),
           ('vinyl', 'vinyl', 'Privacy', 'Solid panels'), ('vinyl-semi', 'vinyl', 'Lattice top', 'Softer top band'), ('vinyl-picket', 'vinyl', 'Picket', 'Front-yard classic'),
           ('chain', 'chain', 'Chain link', 'Open and economical'), ('chain-slat', 'chain', 'With privacy slats', 'Partial screening')]
VCOLORS = [('natural', 'wood modern', 'Natural cedar', '#C8935F'), ('cedar', 'wood modern', 'Cedar tone', '#B06A38'), ('redwood', 'wood modern', 'Redwood', '#8A4530'),
           ('walnut', 'wood modern', 'Dark walnut', '#5B3E2A'), ('driftwood', 'wood modern', 'Driftwood gray', '#8F8A82'), ('black', 'wood modern', 'Semi-solid black', '#2B2C2D'),
           ('black', 'metal', 'Satin black', '#1F2224'), ('bronze', 'metal', 'Bronze', '#4B3D30'), ('white', 'metal', 'White', '#ECEAE4'),
           ('white', 'vinyl', 'White', '#F6F5F1'), ('tan', 'vinyl', 'Tan', '#E1D3B8'), ('gray', 'vinyl', 'Pebble gray', '#C7C6C0'),
           ('galv', 'chain', 'Galvanized', '#A3A9AD'), ('black', 'chain', 'Black coated', '#2A2D30'), ('green', 'chain', 'Green coated', '#2F4A3A')]

def design_page():
    crumbs = [('Home', '/'), ('Fence designer', None)]
    fam = ''.join(f'<label class="choice"><input type="radio" name="fam" value="{k}"{" checked" if k == "wood" else ""}><span><b>{ico(i)}{t}</b></span></label>' for k, t, i in FAMS)
    sty = ''.join(f'<label class="choice" data-fam="{f}"><input type="radio" name="style" value="{k}"{" checked" if k == "bob" else ""}><span><b>{t}</b>{d}</span></label>' for k, f, t, d in VSTYLES)
    col = ''.join(f'<label class="swc" data-fam="{f}"><input type="radio" name="color" value="{k}"{" checked" if k == "natural" else ""}><span><i style="--c:{c}"></i>{t}</span></label>' for k, f, t, c in VCOLORS)
    hts = ''.join(f'<label class="choice"><input type="radio" name="height" value="{h}"{" checked" if h == 6 else ""}><span><b>{h} ft</b></span></label>' for h in (4, 5, 6, 8))
    gts = ''.join(f'<label class="choice"><input type="radio" name="gate" value="{k}"{" checked" if k == "none" else ""}><span><b>{t}</b></span></label>' for k, t in [('none', 'No gate'), ('walk', '4 ft walk gate'), ('double', '10 ft double drive')])
    body = phero('Design your fence.', 'Choose a material, style, color, height and gate, and see it drawn to scale from our installation specs. Send it with your estimate request and your estimator arrives with it.', crumbs, None, eb='Fence designer',
                 facts=[('ruler', 'Drawn to scale'), ('sliders', '14 styles, 15 finishes'), ('arrow', 'Sends with your request')])
    body += f'''<section class="band tight" aria-label="Fence designer"><div class="wrap"><form class="viz" data-viz>
<div class="viz-stage"><div class="viz-top"><span>Elevation · <b data-o="style"></b></span><span class="viz-scale">Scale 1″ = 3′</span></div><div class="viz-svg" data-viz-svg aria-live="polite"></div>
<div class="viz-bar"><span>Height <b data-o="height"></b></span><span>Finish <b data-o="color"></b></span><span>Gate <b data-o="gate"></b></span></div></div>
<div class="viz-ctl">
<fieldset><legend>1 · Material</legend><div class="choices fams">{fam}</div></fieldset>
<fieldset><legend>2 · Style</legend><div class="choices two">{sty}</div></fieldset>
<fieldset><legend>3 · Finish</legend><div class="sws">{col}</div><p class="small mute mt-1">Screen colors are approximate. Your estimator brings real stain boards and powder-coat chips.</p></fieldset>
<fieldset><legend>4 · Height</legend><div class="seg">{hts}</div></fieldset>
<fieldset><legend>5 · Gate</legend><div class="seg">{gts}</div></fieldset>
<fieldset data-fam="wood"><legend>6 · Options</legend><label class="tog">Cap &amp; trim<input type="checkbox" name="cap" value="1"></label><label class="tog">Pressure-treated kickboard<input type="checkbox" name="kick" value="1"></label></fieldset>
<div class="viz-out"><h3>{ico("clip")}How we’d build it</h3><p data-viz-note class="mute"></p><dl class="spec" data-viz-spec></dl>
<div class="actions"><a class="btn btn-primary" data-viz-go href="/estimate/">Request an estimate with this design{ico("arrow")}</a><button type="button" class="btn btn-ghost" data-viz-reset>{ico("refresh")}Start over</button></div></div>
</div></form></div></section>
<section class="band stone" aria-labelledby="h-nx"><div class="wrap">{sh("Next", "From drawing to a firm price.", "The designer shows the look. Your estimator adds what a drawing can’t: your property line, slope, trees, gate swings, HOA rules and what has to come out.")}
{steps([("Send your design", "It attaches to your estimate request automatically.", "2 minutes"), ("On-site measure", "Your estimator measures and brings real material samples.", "Within 1–3 days"), ("Written proposal", "A scaled drawing, a line-item scope and a firm price.", "Within 48 hours")], 3)}</div></section>'''
    return dict(path='design/', title='Fence Designer | Design Your Fence Online | Conlee Fencing', desc='Try fence styles, stain colors, heights and gates on a scale drawing, then send your design with a free estimate request. Dallas–Fort Worth.',
                body=body, crumbs=crumbs, og='horizontal-cedar-gate')

# ---------------------------------------------------------------- estimate wizard
def ch(name, value, title, sub='', icon=None, cls='', label=None):
    i = ico(icon) if icon else ''
    l = f' data-l="{esc(label)}"' if label else ''
    s = f'<span><b>{i}{title}</b>{sub}</span>' if sub else f'<span><b>{i}{title}</b></span>'
    return f'<label class="choice{(" " + cls) if cls else ""}"><input type="radio" name="{name}" value="{esc(value)}"{l}>{s}</label>'

def estimate_page():
    crumbs = [('Home', '/'), ('Free estimate', None)]
    p1 = f'''<div class="wiz-pane" data-step="1"><h2>What can we help with?</h2><p class="mute">Choose the closest match. You can add details later.</p>
<fieldset data-req><legend>Project</legend><div class="choices">
{ch("project", "New fence", "New fence", "Where there isn’t one now", "fence")}{ch("project", "Replace a fence", "Replace a fence", "Tear out and rebuild", "refresh")}
{ch("project", "Gate or opener", "Gate or opener", "New gate, rebuild or automation", "gate")}{ch("project", "Repair or storm damage", "Repair or storm damage", "Posts, pickets, gates", "wrench")}
{ch("project", "Staining", "Cleaning & staining", "Bring back gray cedar", "brush")}{ch("project", "Commercial project", "Commercial project", "Business, HOA or builder", "building")}
</div><p class="fs-err">Choose a project type.</p></fieldset>
<fieldset data-req><legend>Property</legend><div class="choices four">{ch("property", "Home", "Home", cls="sm")}{ch("property", "HOA / community", "HOA or community", cls="sm")}{ch("property", "Business", "Business", cls="sm")}{ch("property", "Rental property", "Rental", cls="sm")}</div><p class="fs-err">Choose a property type.</p></fieldset>
<div class="callout com-note" hidden><b>Commercial bid?</b>For plans, specs and bid dates, the <a href="/commercial/bid/">commercial bid desk</a> goes straight to commercial estimating.</div></div>'''
    mats = [('Wood privacy', 'fence'), ('Horizontal / modern', 'layers'), ('Ornamental steel', 'post'), ('Aluminum', 'shield'), ('Vinyl', 'home'), ('Chain link', 'grid'), ('Not sure yet', 'chat')]
    p2 = f'''<div class="wiz-pane" data-step="2"><h2>Tell us about the fence.</h2><p class="mute">Not sure? Pick “Not sure yet” and your estimator will bring samples.</p>
<div class="dprev" data-design-preview hidden><div class="dprev-h">{ico("sliders")}<b>Your design from the fence designer</b></div><div class="dprev-v" data-design-svg></div><p data-design-text class="small"></p><input type="hidden" name="design" value=""></div>
<fieldset data-req><legend>Material</legend><div class="choices">{"".join(ch("material", m, m, icon=i) for m, i in mats)}</div><p class="fs-err">Choose a material, or “Not sure yet”.</p></fieldset>
<fieldset data-req><legend>Height</legend><div class="choices four">{"".join(ch("height", h, h, cls="sm") for h in ["4 ft", "5 ft", "6 ft", "8 ft"])}</div><p class="fs-err">Choose a height.</p></fieldset>
<fieldset><legend>Options <span class="opt">optional</span></legend><div class="choices four">{"".join(f'<label class="choice sm"><input type="checkbox" name="options[]" value="{o}"><span><b>{o}</b></span></label>' for o in ["Cap & trim", "Kickboard", "Stain after install", "Post wraps"])}</div></fieldset></div>'''
    p3 = f'''<div class="wiz-pane" data-step="3"><h2>Size and site.</h2><p class="mute">Rough is fine. We measure everything on site.</p>
<fieldset data-req><legend>Approximate length</legend><div class="choices">{"".join(ch("length", v, v, cls="sm") for v in ["Under 100 ft", "100–200 ft", "200–300 ft", "300+ ft", "Not sure"])}</div><p class="fs-err">Choose a length, or “Not sure”.</p></fieldset>
<fieldset><legend>Gates</legend><div class="choices four">{ch("gates", "0", "None", cls="sm", label="No gates")}{ch("gates", "1", "1", cls="sm", label="1 gate")}{ch("gates", "2", "2", cls="sm", label="2 gates")}{ch("gates", "3+", "3+", cls="sm", label="3+ gates")}</div>
<label class="chk mt-1"><input type="checkbox" name="drive_gate" value="1" data-l="Drive gate"><span>Include a drive gate (10 ft or wider)</span></label><label class="chk"><input type="checkbox" name="opener" value="1" data-l="Gate opener"><span>I’m interested in a gate opener</span></label></fieldset>
<div class="row three"><fieldset><legend>Existing fence to remove?</legend><div class="choices">{ch("removal", "Yes", "Yes", cls="sm", label="Remove old fence")}{ch("removal", "No", "No", cls="sm", label="No removal")}</div></fieldset>
<fieldset><legend>HOA?</legend><div class="choices">{ch("hoa", "Yes", "Yes", cls="sm", label="HOA")}{ch("hoa", "No", "No", cls="sm", label="No HOA")}{ch("hoa", "Not sure", "Not sure", cls="sm", label="HOA unknown")}</div></fieldset>
<fieldset><legend>Have a survey?</legend><div class="choices">{ch("survey", "Yes", "Yes", cls="sm", label="Has survey")}{ch("survey", "No", "No", cls="sm", label="No survey")}{ch("survey", "Not sure", "Not sure", cls="sm", label="Survey unknown")}</div></fieldset></div>
<div class="field" style="max-width:360px"><label for="e-tl">Timeline</label><select id="e-tl" name="timeline"><option value="">Choose one</option><option>As soon as possible</option><option>Within a month</option><option>1–3 months</option><option>Just planning</option></select></div></div>'''
    p4 = f'''<div class="wiz-pane" data-step="4"><h2>Where, and when can we visit?</h2><p class="mute">On-site estimates take about 45 minutes. You don’t have to be home if gates are unlocked, but most people like to walk the line with us.</p>
<div class="field"><label for="e-a">Street address</label><input id="e-a" name="address" autocomplete="street-address" required><span class="err">Please enter the project address.</span></div>
<div class="row"><div class="field"><label for="e-c">City</label><input id="e-c" name="city" autocomplete="address-level2"></div>
<div class="field"><label for="e-z">ZIP code</label><input id="e-z" name="zip" inputmode="numeric" autocomplete="postal-code" required pattern="[0-9]{{5}}" maxlength="5" data-zip><span class="err">Enter a 5-digit ZIP.</span><div class="zipout" aria-live="polite"></div></div></div>
<fieldset data-req><legend>Preferred visit day</legend><div class="choices callme">{ch("visit_day", "call", "Call me to schedule", "We’ll call within one business day", "phone", label="Call to schedule")}</div><div class="days mt-1" data-days></div><p class="fs-err">Choose a day, or “Call me to schedule”.</p></fieldset>
<fieldset data-wins hidden><legend>Time window</legend><div class="choices">{ch("visit_window", "Morning 8–11", "Morning", "8–11 a.m.", cls="sm", label="8–11 a.m.")}{ch("visit_window", "Midday 11–2", "Midday", "11 a.m.–2 p.m.", cls="sm", label="11–2")}{ch("visit_window", "Afternoon 2–5", "Afternoon", "2–5 p.m.", cls="sm", label="2–5 p.m.")}</div></fieldset>
<div class="field"><span class="lbl">Photos <span class="opt">optional, up to 8</span></span><div class="drop">{ico("upload")}<div><b>Add photos</b> of the fence line, gates or damage</div><input type="file" name="photos[]" multiple accept="image/*,.heic,.pdf" aria-label="Add photos"></div><ul class="drop-list"></ul><span class="err"></span></div></div>'''
    p5 = f'''<div class="wiz-pane" data-step="5"><h2>How should we reach you?</h2><p class="mute">An estimating coordinator will call to confirm your visit. No sales calls, no sharing your information.</p>
<input type="hidden" name="form" value="estimate"><input type="hidden" name="_t" value="">
<div class="hp" aria-hidden="true"><label>Company website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row"><div class="field"><label for="e-n">Name</label><input id="e-n" name="name" autocomplete="name" required><span class="err">Please enter your name.</span></div>
<div class="field"><label for="e-p">Phone</label><input id="e-p" name="phone" type="tel" autocomplete="tel" inputmode="tel" required data-phone><span class="err">Please enter a phone number we can call.</span></div></div>
<div class="row"><div class="field"><label for="e-e">Email <span class="opt">optional</span></label><input id="e-e" name="email" type="email" autocomplete="email"><span class="err">Please check the email address.</span></div>
<fieldset><legend>Best way to reach you</legend><div class="choices">{ch("contact_pref", "Call", "Call", cls="sm")}{ch("contact_pref", "Text", "Text", cls="sm")}{ch("contact_pref", "Email", "Email", cls="sm")}</div></fieldset></div>
<div class="field"><label for="e-m">Anything else? <span class="opt">optional</span></label><textarea id="e-m" name="message" maxlength="3000" placeholder="Dogs in the yard, gate codes, neighbor sharing the cost…"></textarea></div>
<label class="chk"><input type="checkbox" name="consent" value="1" required><span>You may call or text me about this request. Message and data rates may apply. Consent is not a condition of purchase.</span></label>
<div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div></div>'''
    done = f'''<div class="wiz-pane wiz-done" data-step="done"><span class="done-i">{ico("check-c")}</span><h2>Thanks<span data-first></span>. Your request is in.</h2>
<p class="lead mt-1">Reference <b class="mono" data-ref></b></p>
<div class="callout"><b>Concept site</b>This form works and your entries passed validation, but this sample site has no inbox connected, so nothing was sent or stored.</div>
<h3 class="mt-3">What happens next on a live site</h3><ol class="nlist"><li><b>Within one business day</b>, an estimating coordinator calls to confirm your visit.</li><li><b>Your estimator</b> measures on site and brings samples. About 45 minutes.</li><li><b>Within 48 hours</b>, you receive a written proposal with a drawing and a firm price.</li></ol>
<div class="actions">{btn("Back to the home page", "/", "ink", "arrow")}{btn("Read the HOA guide", "/resources/hoa-approval/", "ghost")}</div></div>'''
    steps_l = ''.join(f'<li><i></i><span>{s}</span></li>' for s in ['Project', 'Fence', 'Size & site', 'Visit', 'Contact'])
    aside = f'''<aside class="wiz-aside"><div class="sum"><h3>Your request</h3><dl>
<div><dt>Project</dt><dd data-sum="project property"></dd></div><div><dt>Design</dt><dd data-sum="design material height options[]" data-empty="Choose in step 2"></dd></div>
<div><dt>Size</dt><dd data-sum="length gates drive_gate opener" data-empty="Choose in step 3"></dd></div><div><dt>Site</dt><dd data-sum="removal hoa survey timeline" data-empty="Optional"></dd></div>
<div><dt>Visit</dt><dd data-sum="visit_day visit_window" data-empty="Choose in step 4"></dd></div><div><dt>ZIP</dt><dd data-sum="zip" data-empty="Step 4"></dd></div></dl></div>
<div class="panel wiz-help"><b>Prefer to talk?</b><a class="wiz-ph" href="tel:{CO["tel"]}">{ico("phone")}{CO["phone"]}</a><span class="small mute">{CO["hours"]}</span>
<ul class="mini">{"".join(f"<li>{ico('check')}{x}</li>" for x in ["Free, no-obligation estimate", "Written proposal in 48 hours", "No prices over the phone: we measure first"])}</ul></div></aside>'''
    body = phero('Request your free estimate.', 'Five short steps, about two minutes. We’ll call within one business day to book your on-site measure, and you’ll have a written proposal within 48 hours of the visit.', crumbs, None, cls='light compact', eb='Free on-site estimate')
    body += f'''<section class="band tight" aria-label="Estimate request"><div class="wrap">
<form class="wiz" action="/forms/submit.php" method="post" enctype="multipart/form-data" data-form data-wiz novalidate>
<div class="wiz-main"><ol class="wiz-steps" aria-label="Progress">{steps_l}</ol>{p1}{p2}{p3}{p4}{p5}{done}
<div class="wiz-nav"><button type="button" class="btn btn-ghost" data-back>{ico("arrow-l")}Back</button><span class="count" data-count aria-live="polite"></span><button type="button" class="btn btn-primary" data-next>Continue{ico("arrow")}</button><button type="submit" class="btn btn-primary" hidden>Send my request{ico("arrow")}</button></div></div>
{aside}</form></div></section>'''
    return dict(path='estimate/', title='Free Fence Estimate | Conlee Fencing, Dallas–Fort Worth', desc='Request a free on-site fence estimate in Dallas–Fort Worth. Five quick steps, a call within one business day and a written proposal within 48 hours.',
                body=body, crumbs=crumbs, cls='page-est')

# ---------------------------------------------------------------- financing
def financing_page():
    crumbs = [('Home', '/'), ('Financing', None)]
    plans = [('12 months same-as-cash', 0, 12, True, 'Deferred interest'), ('60 months', 8.99, 60, False, '8.99% APR'), ('84 months', 9.99, 84, False, '9.99% APR'), ('120 months', 11.99, 120, False, '11.99% APR')]
    pl = ''.join(f'<label class="choice"><input type="radio" name="plan" value="{n}" data-apr="{a}" data-term="{t}"{" data-sac" if s else ""}{" checked" if t == 60 else ""}><span><b>{n}</b>{d}</span></label>' for n, a, t, s, d in plans)
    calc = f'''<div class="calc" data-calc data-rv><div class="calc-in"><h2 class="h3" id="h-calc">Estimate a monthly payment</h2><p class="mute small mt-1">Use your proposal total, or a rough number to start.</p>
<label for="f-amt" class="lbl mt-2">Project amount</label><div class="amt"><output for="f-amt" data-amt>$12,000</output></div>
<input class="rng" type="range" id="f-amt" name="amount" min="2000" max="60000" step="500" value="12000"><div class="rng-l"><span>$2,000</span><span>$60,000</span></div>
<fieldset class="mt-2"><legend>Plan</legend><div class="choices two">{pl}</div></fieldset></div>
<div class="calc-out"><p class="eyebrow">Estimated payment</p><div class="big"><span data-pay>$249</span><small>/ month</small></div>
<dl><div><dt>Term</dt><dd data-term></dd></div><div><dt>Rate</dt><dd data-apr></dd></div><div><dt>Total of payments</dt><dd data-total></dd></div></dl>
<p class="note" data-plan-note></p><p class="note">Sample plans for illustration only. Actual rates and terms depend on credit approval by the lending partner.</p></div></div>'''
    body = phero('Build now, pay over time.', 'Financing through a third-party lending partner, with plans from 12 months same-as-cash to 120 months. Checking your options won’t affect your credit score.', crumbs, 'backyard-privacy', '50% 70%',
                 [('percent', 'Plans from 0% for 12 months'), ('clock', 'Decisions in minutes'), ('shield', 'Soft credit check')],
                 btn('Get a free estimate first', '/estimate/', 'primary', 'arrow'), eb='Financing')
    body += f'''<section class="band" aria-labelledby="h-calc"><div class="wrap">{calc}</div></section>
<section class="band stone" aria-labelledby="h-how"><div class="wrap">{sh("How it works", "Three steps, no paperwork pile.")}
{steps([("Get your proposal", "Financing is based on your firm price, so we start with a free on-site estimate.", "48 hours"), ("Check your options", "Apply online or with your estimator. A soft credit check shows your plans without affecting your score.", "About 5 minutes"), ("Schedule your build", "Choose a plan, sign your proposal and we order materials. Your first payment is due after installation.", "Same day")], 3)}</div></section>'''
    fq = [('Will checking my options hurt my credit?', 'No. Checking your options uses a soft credit inquiry, which doesn’t affect your score. A hard inquiry only happens if you accept a plan.'),
          ('Is there a minimum project size?', 'Financing is available on projects of $2,000 or more.'),
          ('Can I pay it off early?', 'Yes. There are no prepayment penalties on any plan.'),
          ('How does same-as-cash work?', 'Interest accrues from the start but is waived if you pay the full balance within 12 months. If a balance remains after 12 months, the deferred interest is charged. Set up autopay to stay on track.'),
          ('Who is the lender?', 'Financing is provided by a third-party lending partner, named on the application. Conlee Fencing doesn’t make credit decisions.')]
    sink = []
    body += f'<section class="band" aria-labelledby="h-fq"><div class="wrap narrow">{sh("Questions", "Financing questions", center=True)}{faq(fq, sink)}</div></section>{cta_band()}'
    return dict(path='financing/', title='Fence Financing & Payment Calculator | Conlee Fencing', desc='Finance your fence with plans from 12 months same-as-cash to 120 months. Estimate a monthly payment and check options without affecting your credit.',
                body=body, crumbs=crumbs, faq=sink)

def pages():
    return [gallery_page(), design_page(), estimate_page(), financing_page()]
