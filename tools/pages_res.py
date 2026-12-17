from kit import *
from elev import style as elev

# elevation key -> designer query
DZ = {'bob': 'style=bob', 'sbs': 'style=sbs', 'shadow': 'style=shadow', 'captrim': 'style=bob&cap=1', 'kick': 'style=bob&kick=1',
      'horiz': 'style=horiz', 'slat': 'style=slat', 'steelframe': 'style=steelframe', 'mixed': 'style=horiz',
      'orn-flat': 'style=orn-flat', 'orn-spear': 'style=orn-spear', 'puppy': 'style=puppy', 'alu': 'style=orn-flat', 'pool': 'style=puppy', 'estate': 'style=orn-spear',
      'vinyl': 'style=vinyl', 'vinyl-semi': 'style=vinyl-semi', 'vinyl-picket': 'style=vinyl-picket&height=4', 'ranch': 'style=vinyl-picket',
      'chain': 'style=chain', 'chain-black': 'style=chain&color=black', 'chain-slat': 'style=chain-slat'}

def sty_cards(items, ft=6):
    out = '<div class="stys">'
    for k, name, d, *h in items:
        f = h[0] if h else ft
        out += (f'<div class="sty" data-rv><div class="sty-v">{elev(k, f)}</div><div class="sty-b"><h3>{name}</h3><p>{d}</p>'
                f'<a class="link" href="/design/?{DZ[k]}">Try it in the designer{ico("arrow")}</a></div></div>')
    return out + '</div>'

def pc(pros, cons):
    p = ''.join(f'<li>{ico("check-c")}<span>{x}</span></li>' for x in pros)
    c = ''.join(f'<li>{ico("info")}<span>{x}</span></li>' for x in cons)
    return f'''<div class="pc"><div class="pc-c pro" data-rv><h3>{ico("check-c")}Why people choose it</h3><ul>{p}</ul></div>
<div class="pc-c con" data-rv><h3>{ico("info")}What to know first</h3><ul>{c}</ul></div></div>'''

def strip(items):
    return '<div class="strip">' + ''.join(f'<figure class="fig" data-rv>{img(n, a, "(max-width:640px) 100vw, 33vw")}<figcaption>{c}</figcaption></figure>' for n, a, c in items) + '</div>'

def pool_gate_svg():
    return '''<svg viewBox="0 0 520 400" role="img" aria-labelledby="pg-t pg-d"><title id="pg-t">Pool barrier gate requirements</title>
<desc id="pg-d">A pool gate at least 48 inches tall that opens outward, away from the pool, with self-closing hinges, a self-latching latch at 54 inches or higher, a gap at the bottom of no more than 2 inches, and openings that will not pass a 4-inch sphere.</desc>
<defs><marker id="pg-a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1l8 4-8 4z" class="dw-acc"/></marker></defs>
<line x1="20" y1="340" x2="500" y2="340" class="dw-line" stroke-width="1.6"/>
<rect x="110" y="96" width="10" height="244" fill="currentColor"/><rect x="330" y="96" width="10" height="244" fill="currentColor"/>
<rect x="128" y="106" width="194" height="228" fill="none" stroke="currentColor" stroke-width="4"/>
<g stroke="currentColor" stroke-width="2.4">''' + ''.join(f'<line x1="{x}" y1="106" x2="{x}" y2="334"/>' for x in range(143, 322, 15)) + '''</g>
<rect x="128" y="300" width="194" height="4" fill="currentColor"/><rect x="128" y="140" width="194" height="4" fill="currentColor"/>
<rect x="120" y="128" width="14" height="10" class="dw-acc"/><rect x="120" y="292" width="14" height="10" class="dw-acc"/>
<rect x="306" y="74" width="16" height="22" rx="3" class="dw-acc"/>
<circle cx="242" cy="240" r="11" fill="none" class="dw-dim" stroke-width="1.4"/><text x="242" y="244" text-anchor="middle" class="dw-acc-t" style="font-size:9px">4″</text>
<line x1="70" y1="340" x2="70" y2="106" class="dw-dim" marker-start="url(#pg-a)" marker-end="url(#pg-a)"/><text x="60" y="224" transform="rotate(-90 60 224)" text-anchor="middle" class="dw-acc-t">48″ MIN. HEIGHT</text>
<line x1="380" y1="340" x2="380" y2="84" class="dw-dim" marker-start="url(#pg-a)" marker-end="url(#pg-a)"/><text x="392" y="210" transform="rotate(90 392 210)" text-anchor="middle" class="dw-acc-t">LATCH 54″ MIN.</text>
<line x1="322" y1="84" x2="372" y2="84" class="dw-line" stroke-width=".8" stroke-dasharray="3 3"/>
<line x1="350" y1="334" x2="350" y2="340" class="dw-dim"/><text x="410" y="362" class="dw-txt">2″ MAX. GAP AT GRADE</text><line x1="406" y1="358" x2="340" y2="338" class="dw-line" stroke-width=".8"/>
<text x="20" y="52" class="dw-txt">SELF-CLOSING HINGES</text><line x1="96" y1="58" x2="124" y2="126" class="dw-line" stroke-width=".8"/>
<text x="250" y="40" class="dw-txt">SELF-LATCHING LATCH</text><line x1="300" y1="46" x2="312" y2="72" class="dw-line" stroke-width=".8"/>
<text x="150" y="384" class="dw-txt">POOL SIDE</text><text x="300" y="384" class="dw-txt" opacity=".7">OPENS OUTWARD, AWAY FROM POOL</text>
<path d="M300 370 q40 -30 70 -10" fill="none" class="dw-dim" marker-end="url(#pg-a)"/>
<text x="160" y="232" class="dw-txt" opacity=".7">NO OPENING</text><text x="160" y="270" class="dw-txt" opacity=".7">PASSES 4″ SPHERE</text>
</svg>'''

MATS = [
 dict(key='cedar', path='residential/cedar/', nav='Cedar & wood privacy',
      title='Cedar privacy fences that stay straight.', meta='Cedar Privacy Fence Installation in Dallas–Fort Worth | Conlee Fencing',
      desc='Board-on-board, side-by-side and shadowbox cedar fences on galvanized steel posts set 36 inches deep. Free on-site estimates across DFW.',
      lead='Western red cedar on galvanized steel posts, set 36 inches deep in belled footings. The most popular fence in North Texas, built the way it should be.',
      hero='backyard-privacy', op='50% 70%', facts=[('ruler', '6 or 8 ft heights'), ('clock', '2–3 days on site'), ('shield', 'Straight Post Guarantee')],
      dq='style=bob', intro_h='The North Texas standard, minus the lean.',
      intro='<p>A cedar privacy fence is the default for good reason: it’s private, it looks right in nearly every DFW neighborhood, and HOAs know how to approve it. It is also the fence most often built badly, on wood posts in shallow holes that start leaning after the first wet spring.</p><p>Ours look the same from the street. The difference is underground and behind the rails: galvanized steel posts, belled concrete footings and fasteners that don’t back out.</p>',
      glance=[('Heights', '6 ft standard, 8 ft where your city allows'), ('Lifespan in DFW', 'Pickets 15–20 years; steel posts far longer'), ('Upkeep', 'Stain every 2–3 years for color'), ('Privacy', 'Complete with board-on-board'), ('Relative cost', '<span class="dots"><i class="on"></i><i class="on"></i><i></i><i></i></span>')],
      styles=[('bob', 'Board-on-board', 'Overlapping pickets leave no gaps, even after cedar shrinks. The most-requested privacy fence in DFW.'),
              ('sbs', 'Side-by-side', 'Pickets butted edge to edge. The economical option; small gaps open as the wood dries.'),
              ('shadow', 'Shadowbox', 'Alternating pickets on both sides of the rails. Looks the same from both yards and lets wind through.'),
              ('captrim', 'Board-on-board with cap & trim', 'A 2×6 cap and 1×4 trim give a finished, furniture-grade top line. Popular with HOAs.'),
              ('kick', 'With kickboard', 'A pressure-treated board at the base keeps pickets off wet soil and stops dogs from digging out.')],
      spec=[('Posts', '2-3/8″ OD galvanized steel, schedule 40; heavier at gates and ends'), ('Spacing', '8 ft on center; 6 ft on 8-ft fences'), ('Footings', '36″ deep, 10″ diameter, belled, crowned concrete'),
            ('Rails', 'Three 2×4 cedar rails (four on 8-ft), bracketed to the posts'), ('Pickets', '5/8″ × 5-1/2″ western red cedar, hand-sorted'), ('Fasteners', 'Ring-shank hot-dipped galvanized or stainless'),
            ('Gates', 'Welded steel frame clad in matching cedar, adjustable hinges'), ('Good side', 'Faces the street and neighbors, as most HOAs require')],
      pros=['Classic look that HOAs approve without a fight', 'Complete privacy with board-on-board', 'Takes any stain color, from natural to black', 'Repairable picket by picket', 'Lowest cost per foot for a full-privacy fence'],
      cons=['Bare cedar turns silver-gray within a year in Texas sun', 'Side-by-side pickets open small gaps as they dry', 'Restaining every 2–3 years keeps the color', 'Sprinkler overspray stains the bottom of pickets', 'Pickets last 15–20 years; our steel posts outlast them'],
      gallery=[('cedar-yard', 'A spaced cedar picket fence along a tree line', 'Spaced picket, Denton'), ('cedar-pickets', 'Close-up of dog-ear cedar pickets', 'Dog-ear pickets'), ('backyard-privacy', 'A cedar privacy fence around a large back yard', '6 ft privacy, Rockwall')],
      faq=[('Why steel posts instead of wood?', 'Wood posts rot at the ground line, and our expansive clay pushes them out of plumb as it swells and shrinks. Galvanized steel doesn’t rot and, set 36 inches deep in a belled footing, it stays put. It is the single biggest reason a fence still looks straight in ten years.'),
           ('Will I see the steel posts?', 'Not from the good side. On board-on-board and side-by-side fences the posts sit behind the rails on your side of the fence. If you’d like the inside to look all-wood, we can wrap posts in cedar.'),
           ('Board-on-board or side-by-side?', 'Board-on-board costs a bit more but stays fully private as the cedar shrinks. Side-by-side is a good value where a little light between pickets doesn’t matter, like a back fence against a greenbelt.'),
           ('When should a new cedar fence be stained?', 'After the cedar has dried a few weeks, typically 3 to 6 weeks after installation in summer. We schedule it for you, or you can do it yourself. Waiting a year lets the wood gray first.'),
           ('How tall can my fence be?', 'Most DFW cities allow 8 ft in back and side yards and 4 ft in front yards, but limits vary and HOAs often set their own. Your estimator checks both before quoting.')],
      rel=[('Horizontal & modern', '/residential/horizontal/'), ('Cedar care in Texas sun', '/resources/cedar-care/'), ('Why fences lean in DFW', '/resources/clay-soil-posts/'), ('HOA approval guide', '/resources/hoa-approval/')]),

 dict(key='horizontal', path='residential/horizontal/', nav='Horizontal & modern',
      title='Horizontal fences, engineered not to sag.', meta='Horizontal Cedar & Modern Fences in Dallas–Fort Worth | Conlee Fencing',
      desc='Horizontal cedar, gapped slat and steel-framed modern fences built with posts 6 ft on center, center stiffeners and stainless fasteners. DFW.',
      lead='Horizontal cedar, gapped slats and steel-framed panels, built with posts 6 ft on center and a stiffener in every bay so long boards stay flat.',
      hero='horizontal-cedar-gate', op='50% 60%', facts=[('ruler', 'Posts 6 ft on center'), ('layers', 'Tight, slat or steel frame'), ('brush', 'Any stain color')],
      dq='style=horiz', intro_h='The look everyone wants, built for the weight it carries.',
      intro='<p>Horizontal fences have become the most-requested upgrade in DFW, especially on newer homes and contemporary remodels. They are also less forgiving than vertical fences: a 6-foot horizontal board spanning two posts sags and cups if the bay is too wide or the board is nailed.</p><p>We set posts 6 feet apart instead of 8, add a vertical stiffener in the middle of every bay, and use stainless screws so boards stay flat through Texas summers.</p>',
      glance=[('Heights', '6 ft standard, 7 and 8 ft available'), ('Lifespan in DFW', '15–20 years for cedar; longer with steel frames'), ('Upkeep', 'Stain every 2–3 years'), ('Privacy', 'Full (tight) or partial (slat)'), ('Relative cost', '<span class="dots"><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span>')],
      styles=[('horiz', 'Horizontal, tight', '1×6 cedar boards with a hairline gap. Full privacy with a clean, modern line.'),
              ('slat', 'Gapped slat', '1×4 boards with consistent 3/4″ spacing. Lighter and more architectural, with partial privacy.'),
              ('steelframe', 'Steel-framed panels', 'Cedar boards inside welded, powder-coated steel frames. The flattest, most durable option.'),
              ('mixed', 'Vertical with a horizontal top band', 'Traditional privacy below and a horizontal band above. A good compromise for strict HOAs.')],
      spec=[('Posts', '2-3/8″ galvanized steel, powder-coated black where visible'), ('Spacing', '6 ft on center, never 8'), ('Footings', '36″ deep, belled and crowned'), ('Boards', '1×6 or 1×4 western red cedar, hand-selected for straightness'),
            ('Stiffener', 'Vertical center trim board in every bay'), ('Fasteners', 'Stainless steel screws; boards are never nailed'), ('Frames', 'Optional welded steel, powder-coated'), ('Finish', 'Oil-based semi-transparent stain, often in darker tones')],
      pros=['Contemporary look that lifts curb appeal', 'Full privacy with tight boards', 'Pairs well with steel-framed gates', 'Works on modern, farmhouse and transitional homes'],
      cons=['More posts and labor than a vertical fence', 'Board quality matters: we hand-select every board', 'Dark stains fade faster on south and west exposures', 'Some HOAs require approval for horizontal designs', 'Horizontal boards can be climbed, which matters around pools'],
      gallery=[('horizontal-cedar-gate', 'Horizontal cedar fence and gate beside a patio', 'Horizontal cedar + gate, Lakewood'), ('modern-entry', 'Modern entry with a horizontal wood wall', 'Matching entry screen'), ('horizontal-boards', 'Close-up of stained horizontal boards', 'Walnut stain detail')],
      faq=[('Will long horizontal boards sag?', 'Not if the fence is built for them. Posts 6 ft apart, a stiffener in the middle of each bay and screws instead of nails keep boards flat. Steel frames eliminate sag entirely.'),
           ('Can a horizontal fence be used as a pool barrier?', 'Usually not on the outside of the pool. Horizontal boards act like a ladder, and pool codes require horizontal members to be at least 45 inches apart if they’re on the outside. We often use horizontal cedar for the yard and ornamental steel or aluminum for the pool enclosure.'),
           ('Which stain looks best?', 'Darker semi-transparent tones like walnut and black are popular on horizontal fences. Natural cedar tones show the grain. Bring us a photo you like and we’ll match it on a sample board.'),
           ('Does a horizontal fence cost more?', 'Yes, typically more than a board-on-board fence of the same height, because of the extra posts, labor and board selection. Your proposal will show the difference line by line.')],
      rel=[('Cedar privacy', '/residential/cedar/'), ('Gates & automation', '/gates/'), ('Cedar care in Texas sun', '/resources/cedar-care/'), ('Fence designer', '/design/')]),

 dict(key='ornamental-steel', path='residential/ornamental-steel/', nav='Ornamental steel',
      title='Ornamental steel: the wrought-iron look, built to last.', meta='Ornamental Steel & Wrought Iron Fences in Dallas–Fort Worth | Conlee Fencing',
      desc='Galvanized, powder-coated ornamental steel fences and gates in flat-top, spear and estate styles. Pool-code options. Free estimates across DFW.',
      lead='Galvanized, powder-coated steel in flat-top, spear and estate styles. Stronger than aluminum, open to the view, and finished to resist Texas weather.',
      hero='estate-iron-gate', op='50% 62%', facts=[('shield', 'Galvanized + powder-coated'), ('ruler', '4 to 8 ft'), ('pool', 'Pool-code options')],
      dq='style=orn-flat', intro_h='Security and curb appeal without blocking the view.',
      intro='<p>What most people call “wrought iron” today is ornamental steel: galvanized tubing, pre-treated and powder-coated, then welded into panels. It gives the classic iron look with far better rust resistance.</p><p>Steel is the right choice for front yards, estate frontage, pool enclosures and anywhere strength matters. We build panels to follow slopes, set posts in concrete and hang gates on heavy-duty hinges that can carry an operator later.</p>',
      glance=[('Heights', '4, 5 and 6 ft; 8 ft for security'), ('Lifespan in DFW', '25+ years with touch-up'), ('Upkeep', 'Touch up scratches; rinse yearly'), ('Privacy', 'Open, see-through'), ('Relative cost', '<span class="dots"><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span>')],
      styles=[('orn-flat', 'Flat top', 'Pickets finish at the top rail. Clean, safe and pool-friendly.'), ('orn-spear', 'Spear top', 'Pickets pierce the top rail with spear points. Classic, and deters climbing.'),
              ('puppy', 'Pool & pet (puppy pickets)', 'Extra short pickets close the bottom gaps for small dogs and pool compliance.'), ('estate', 'Estate arch with rings', 'Arched top rail, ball caps and ring accents for formal frontage.')],
      spec=[('Material', 'Galvanized steel, zinc pre-treated, powder-coated'), ('Pickets', '5/8″ square, 3-7/8″ air space (pool-code compliant)'), ('Rails', '1-1/2″ channel, welded or bracketed'), ('Posts', '2″ or 2-1/2″ square steel with caps'),
            ('Footings', '30–36″ deep concrete'), ('Panels', '8 ft wide; rackable to follow slopes'), ('Colors', 'Black, bronze, white'), ('Gates', 'Welded frames, heavy hinges, operator-ready')],
      pros=['Strong, secure and long-lasting', 'Keeps views open to the yard or street', 'Pool-code configurations available', 'Gates can be automated later', 'Classic look suits traditional and modern homes'],
      cons=['Scratches need touch-up paint to prevent rust', 'Heavier and costlier than aluminum', 'No privacy on its own (landscaping helps)', 'Spear tops aren’t ideal where kids play against the fence'],
      gallery=[('ornamental-steel-row', 'Black ornamental steel fence along a sidewalk', 'Flat-top steel, Highland Park'), ('iron-brick', 'Black steel fence in front of brick townhomes', 'Townhome frontage'), ('ornamental-finials', 'Ornamental fence with loop tops along a path', 'Loop-top accent fence')],
      faq=[('Is ornamental steel the same as wrought iron?', 'Not quite. True wrought iron is hand-forged and rarely used now. Ornamental steel gives the same look with galvanized, powder-coated tubing that resists rust far better.'),
           ('Steel or aluminum?', 'Steel is stronger and better for security, large gates and frontage that might be hit. Aluminum never rusts and costs less, so it’s a great choice for pools and lake lots. Many projects use both.'),
           ('Will it rust?', 'Galvanizing and powder coat protect it for decades. If the coating is scratched through, touch it up with the matching paint we leave you. We do it free at your two-year gate check.'),
           ('Can you add a gate operator later?', 'Yes. We size hinges and posts on every drive gate to carry an operator, and can run conduit during installation so adding one later is easy.')],
      rel=[('Aluminum', '/residential/aluminum/'), ('Pool fencing', '/residential/pool/'), ('Gates & automation', '/gates/'), ('Compare materials', '/resources/choosing-a-fence/')]),

 dict(key='aluminum', path='residential/aluminum/', nav='Aluminum',
      title='Aluminum fencing that never rusts.', meta='Aluminum Fence Installation in Dallas–Fort Worth | Conlee Fencing',
      desc='Powder-coated aluminum fences for pools, lake lots and front yards. Rust-free, pool-code configurations, black, bronze and white. DFW.',
      lead='Powder-coated aluminum in black, bronze and white. Light, clean, rust-free, and available in pool-code configurations for every DFW city.',
      hero='ornamental-finials', op='50% 55%', facts=[('drop', 'Will not rust'), ('pool', 'Pool-code ready'), ('shield', 'Lifetime limited warranty')],
      dq='style=orn-flat', intro_h='The ornamental look with almost no upkeep.',
      intro='<p>Aluminum looks nearly identical to ornamental steel from the street, but it can’t rust. That makes it the right call around pools, sprinklers, lakes and anywhere water is constant.</p><p>It’s lighter and less rigid than steel, so we use it where looks and low maintenance matter more than brute strength: pool enclosures, front-yard accents, garden borders and lake lots.</p>',
      glance=[('Heights', '4, 5 and 6 ft'), ('Lifespan in DFW', '30+ years'), ('Upkeep', 'Rinse occasionally'), ('Privacy', 'Open, see-through'), ('Relative cost', '<span class="dots"><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span>')],
      styles=[('alu', 'Flat top', 'Simple and clean. The most popular aluminum style.', 5), ('pool', 'Pool-code flat top', 'Built for the 4-inch sphere rule with self-closing, self-latching gates.', 5),
              ('orn-spear', 'Spear top', 'Classic spears on a lightweight, rust-free frame.', 5), ('puppy', 'Puppy picket', 'Closer pickets at the bottom for small dogs.', 5)],
      spec=[('Material', 'Extruded aluminum alloy, powder-coated'), ('Pickets', '5/8″ square, pool-code spacing'), ('Posts', '2″ square aluminum, 2-1/2″ at gates'), ('Footings', '30″ deep concrete'),
            ('Panels', '6 ft wide; rackable to follow slopes'), ('Colors', 'Black, bronze, white'), ('Gates', 'Self-closing hinges and magnetic latches on pool gates'), ('Warranty', 'Lifetime limited (manufacturer)')],
      pros=['Never rusts, even next to pools and sprinklers', 'Lightweight panels follow slopes', 'Very low maintenance', 'Pool-code configurations available'],
      cons=['Less rigid than steel; can dent if struck', 'Not a security fence', 'Big dogs and jumpers may need a taller fence', 'No privacy on its own'],
      gallery=[('ornamental-finials', 'Aluminum fence with loop tops along a path', 'Loop-top accent'), ('pool-backyard', 'Back yard pool and landscaping', 'Pool enclosure, McKinney'), ('ornamental-steel-row', 'Black ornamental fence along a sidewalk', 'Black flat-top')],
      faq=[('Is aluminum strong enough?', 'For pools, yards and decorative fencing, yes. For security, large drive gates or areas where vehicles could strike it, we recommend steel.'),
           ('Does aluminum meet pool code?', 'With the right configuration: at least 48 inches tall, pickets spaced to block a 4-inch sphere, and outward-opening, self-closing, self-latching gates. See our pool fencing page for details.'),
           ('Will the color fade?', 'Quality powder coat holds its color for decades. Black is the most forgiving; white shows dirt more but doesn’t fade noticeably.')],
      rel=[('Ornamental steel', '/residential/ornamental-steel/'), ('Pool fencing', '/residential/pool/'), ('Compare materials', '/resources/choosing-a-fence/'), ('Fence designer', '/design/?style=orn-flat')]),

 dict(key='vinyl', path='residential/vinyl/', nav='Vinyl',
      title='Vinyl fencing, reinforced for Texas wind.', meta='Vinyl Fence Installation in Dallas–Fort Worth | Conlee Fencing',
      desc='Vinyl privacy, semi-privacy and picket fences with steel-reinforced posts for DFW wind. No painting or staining. Free on-site estimates.',
      lead='Privacy, lattice-top and picket styles that never need paint or stain, with galvanized steel inside the posts so they stand up to North Texas wind.',
      hero='white-fence-farmhouse', op='50% 60%', facts=[('drop', 'No staining, ever'), ('wind', 'Steel-reinforced posts'), ('shield', 'Lifetime limited warranty')],
      dq='style=vinyl', intro_h='Low maintenance, if it’s built for the weather.',
      intro='<p>Vinyl fences don’t rot, don’t need stain and clean up with a hose. The catch in North Texas is wind and heat: hollow vinyl posts can rack in a storm, and long rails sag on hot days.</p><p>We set galvanized steel posts in concrete and slide the vinyl post over them, and use reinforced bottom rails. You get the low-maintenance finish with the structure of a steel-post fence.</p>',
      glance=[('Heights', '4 to 6 ft privacy; 3 to 4 ft picket'), ('Lifespan in DFW', '20–30 years'), ('Upkeep', 'Wash once or twice a year'), ('Privacy', 'Full, partial or open'), ('Relative cost', '<span class="dots"><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span>')],
      styles=[('vinyl', 'Privacy', 'Tongue-and-groove panels with no gaps.'), ('vinyl-semi', 'Lattice top', 'Solid lower panel with a softer lattice band above eye level.'),
              ('vinyl-picket', 'Picket', 'Classic front-yard picket in maintenance-free vinyl.', 4), ('ranch', 'Ranch rail', 'Two- or three-rail fencing for acreage and horse property.', 4)],
      spec=[('Material', 'Virgin vinyl with UV inhibitors'), ('Posts', '5×5 vinyl sleeved over 2-3/8″ galvanized steel'), ('Footings', '36″ deep concrete around the steel post'), ('Rails', 'Aluminum-reinforced bottom rail'),
            ('Panels', '6 or 8 ft sections'), ('Colors', 'White, tan, pebble gray'), ('Gates', 'Aluminum-framed with stainless hinges'), ('Warranty', 'Lifetime limited (manufacturer)')],
      pros=['No painting or staining, ever', 'Won’t rot, splinter or attract termites', 'Clean, bright look that stays consistent', 'Easy to wash'],
      cons=['Costs more up front than cedar', 'Light colors only: dark vinyl overheats in Texas sun', 'Can become brittle and crack from impacts over time', 'Repairs need matching panels', 'West-facing runs can show heat movement'],
      gallery=[('white-fence-farmhouse', 'White picket fence in front of a farmhouse', 'Picket, Prosper'), ('white-picket-house', 'White picket fence along a lawn', 'Front-yard picket'), ('white-picket-brick', 'White picket fence in front of a brick home', 'Picket at brick home')],
      faq=[('Why put steel inside vinyl posts?', 'Hollow vinyl posts flex and can crack in high winds. A galvanized steel post set in concrete inside the vinyl sleeve gives the fence the strength of a steel-post fence.'),
           ('Can vinyl be dark colors?', 'We recommend white, tan or gray in North Texas. Dark vinyl absorbs heat and can warp. If you want a dark fence, look at stained cedar, horizontal or powder-coated metal.'),
           ('Is vinyl worth the extra cost?', 'If you plan to stay in the home for many years and never want to stain, it can be. Over 15 years, the cost of restaining cedar narrows the gap.')],
      rel=[('Cedar privacy', '/residential/cedar/'), ('Compare materials', '/resources/choosing-a-fence/'), ('HOA approval guide', '/resources/hoa-approval/'), ('Fence designer', '/design/?style=vinyl')]),

 dict(key='chain-link', path='residential/chain-link/', nav='Chain link',
      title='Chain link, done tight and done right.', meta='Chain Link Fence Installation in Dallas–Fort Worth | Conlee Fencing',
      desc='Galvanized and black vinyl-coated chain link fences with commercial-weight posts, tensioned tight and set in concrete. Privacy slats available.',
      lead='Galvanized or black vinyl-coated chain link with commercial-weight posts, tensioned tight, with privacy slats when you want screening.',
      hero='black-chain-link', op='50% 50%', facts=[('grid', '9-gauge fabric'), ('paw', 'Dog runs & side yards'), ('dollar', 'Most economical')],
      dq='style=chain', intro_h='The practical fence, built like a commercial one.',
      intro='<p>Chain link is still the most economical way to enclose a yard, contain dogs or fence acreage. Black vinyl-coated chain link blends into landscaping far better than bare galvanized and has become a popular choice for back yards that back onto greenbelts.</p><p>We use the same heavier fabric and posts on residential jobs that we use on commercial ones, so the fence stays tight instead of bellying between posts.</p>',
      glance=[('Heights', '4, 5, 6 and 8 ft'), ('Lifespan in DFW', '20+ years'), ('Upkeep', 'None'), ('Privacy', 'None, or partial with slats'), ('Relative cost', '<span class="dots"><i class="on"></i><i></i><i></i><i></i></span>')],
      styles=[('chain', 'Galvanized', 'Bright galvanized fabric and framework. The most economical option.', 4), ('chain-black', 'Black vinyl-coated', 'Coated fabric and powder-coated posts that disappear into landscaping.', 4),
              ('chain-slat', 'With privacy slats', 'Slats woven into the fabric for screening.')],
      spec=[('Fabric', '9-gauge, 2″ mesh; vinyl-coated option'), ('Line posts', '1-7/8″ OD galvanized steel, schedule 40'), ('Terminals', '2-3/8″ OD at ends, corners and gates'), ('Footings', '30–36″ deep concrete'),
            ('Top rail', '1-5/8″ with bottom tension wire'), ('Hardware', 'Tension bands, bars and brace bands at every terminal'), ('Gates', 'Welded frames with drop rods on doubles')],
      pros=['Lowest cost per foot', 'Strong, long-lasting and maintenance-free', 'Keeps dogs in and keeps sightlines open', 'Black coating looks far better than bare galvanized'],
      cons=['No privacy without slats', 'Climbable', 'Can look utilitarian in front yards', 'Some HOAs prohibit it'],
      gallery=[('chain-link-padlock', 'Chain link gate with a padlocked latch', 'Gate with padlock hasp'), ('black-chain-link', 'Close-up of chain link fabric', 'Fabric detail'), ('cattle-fence', 'Cattle behind a wire fence on acreage', 'Acreage, Parker County')],
      faq=[('Galvanized or black?', 'Black vinyl-coated costs a bit more but blends into landscaping and looks far less industrial. Galvanized is the most economical and reads as “commercial.”'),
           ('Can chain link keep my dog in?', 'Yes. For diggers we add a bottom tension wire buried a few inches or a concrete mow strip. For jumpers, go to 5 or 6 ft.'),
           ('Are privacy slats worth it?', 'Slats give partial screening at low cost and are great for side yards, equipment and dog runs. They aren’t as private as a solid fence and can catch wind, so we brace accordingly.')],
      rel=[('Commercial security', '/commercial/security/'), ('Compare materials', '/resources/choosing-a-fence/'), ('Fence designer', '/design/?style=chain'), ('Gates & automation', '/gates/')]),
]

def material_page(m):
    crumbs = [('Home', '/'), ('Residential', '/residential/'), (m['nav'], None)]
    acts = btn('Get a free estimate', '/estimate/', 'primary', 'arrow') + btn('Design this fence', '/design/?' + m['dq'], 'ghost', lead_icon='sliders')
    body = phero(m['title'], m['lead'], crumbs, m['hero'], m['op'], m['facts'], acts, eb='Residential · ' + m['nav'])
    body += f'''<section class="band" aria-labelledby="h-in"><div class="wrap"><div class="split top wide-l">
<div>{eyebrow("Overview")}<h2 id="h-in">{m["intro_h"]}</h2><div class="lead-copy mt-2">{m["intro"]}</div></div>
<aside class="panel glance" data-rv><h3>{ico("clip")}At a glance</h3>{spec(m["glance"])}<div class="actions">{btn("Compare all materials", "/resources/choosing-a-fence/", "ghost", "arrow", "sm")}</div></aside>
</div></div></section>
<section class="band stone" aria-labelledby="h-sty"><div class="wrap">{sh("Styles", "Choose your style.", "Every style below is drawn to scale. Open any of them in the fence designer to try colors, heights and gates.")}{sty_cards(m["styles"])}</div></section>
<section class="band ink slats" aria-labelledby="h-b"><div class="wrap"><div class="split top">
<div>{eyebrow("How we build it")}<h2 id="h-b">The Conlee spec.</h2><p class="lead mt-2">This is what goes into every {m["nav"].lower()} fence we build. It’s written into your proposal, so you can compare it line by line.</p>{guarantee(True)}</div>
<div data-rv>{spec(m["spec"])}</div></div></div></section>
<section class="band" aria-labelledby="h-pc"><div class="wrap">{sh("Honest advice", "Is it right for your yard?", "Every material has trade-offs. Our estimators will tell you if something else would serve you better.")}{pc(m["pros"], m["cons"])}</div></section>
<section class="band tight stone" aria-label="Recent projects"><div class="wrap">{strip(m["gallery"])}<div class="actions" style="justify-content:center">{btn("See more in the gallery", "/gallery/", "ghost", "arrow")}</div></div></section>'''
    sink = []
    body += f'''<section class="band" aria-labelledby="h-fq"><div class="wrap"><div class="split top">
<div>{eyebrow("Questions")}<h2 id="h-fq">{m["nav"]} questions</h2><p class="lead mt-2">Asked at nearly every estimate.</p><div class="mt-3">{rel(m["rel"])}</div></div>
<div>{faq(m["faq"], sink)}</div></div></div></section>{cta_band()}'''
    return dict(path=m['path'], title=m['meta'], desc=m['desc'], body=body, crumbs=crumbs, faq=sink, og=m['hero'])

def pool_page():
    crumbs = [('Home', '/'), ('Residential', '/residential/'), ('Pool fencing', None)]
    acts = btn('Get a free estimate', '/estimate/?project=New+fence', 'primary', 'arrow') + btn('Design a pool fence', '/design/?style=puppy&height=5', 'ghost', lead_icon='sliders')
    body = phero('Pool fencing that passes inspection the first time.', 'Barriers and gates built to the pool code your city has adopted, in aluminum, ornamental steel or a combination with your privacy fence.', crumbs, 'pool-modern', '50% 70%',
                 [('pool', '48″ minimum height'), ('gate', 'Self-closing, self-latching gates'), ('check-c', 'Inspection scheduled for you')], acts, eb='Residential · Pool fencing')
    rules = [('Height', 'At least 48 inches, measured on the outside of the barrier'), ('Openings', 'Nothing may pass a 4-inch sphere'), ('Bottom gap', '2 inches maximum, measured at grade'),
             ('Horizontal members', 'If less than 45″ apart, they go on the pool side with vertical gaps of 1-3/4″ or less'), ('Chain link', 'Mesh no larger than 1-3/4″ unless slatted'),
             ('Gates', 'Open outward, away from the pool; self-closing and self-latching'), ('Latch height', '54″ or higher, or on the pool side 3″ below the top with no opening over 1/2″ within 18″'),
             ('House walls', 'Doors with direct pool access need alarms or self-closing hardware')]
    body += f'''<section class="band" aria-labelledby="h-rules"><div class="wrap"><div class="split top">
<div>{eyebrow("The rules")}<h2 id="h-rules">What a compliant pool barrier needs.</h2><p class="lead mt-2">Most DFW cities have adopted the International Swimming Pool and Spa Code, often with local amendments. These are the requirements that fail inspections most often.</p>
<div class="mt-3">{spec(rules)}</div><p class="small mute mt-2">Requirements vary by city and change with code updates. Your estimator confirms the code your city enforces before writing the proposal.</p></div>
<div data-rv><div class="draw"><div class="draw-t"><span>Detail 04 · Pool gate</span><span>Typical requirements</span></div>{pool_gate_svg()}</div></div>
</div></div></section>
<section class="band stone" aria-labelledby="h-sty"><div class="wrap">{sh("Options", "Pool fence styles", "Ornamental aluminum and steel are the most common pool barriers. We can also integrate a code-compliant section into your existing privacy fence.")}
{sty_cards([("pool", "Aluminum pool fence", "Rust-free and the most popular choice next to water.", 5), ("orn-flat", "Ornamental steel", "Stronger and more rigid; ideal where the barrier doubles as a security fence.", 5), ("puppy", "Pool & pet", "Closer pickets at the bottom for small dogs, still code-compliant.", 5)])}</div></section>
<section class="band" aria-labelledby="h-proc"><div class="wrap">{sh("How it works", "Working with your pool builder.", "We coordinate with your pool contractor so the barrier goes in at the right point in construction and the final inspection isn’t held up waiting for a fence.")}
{steps([("Review the plan", "We review the pool plan and site, and confirm your city’s barrier requirements.", "Before dig"), ("Temporary barrier", "Where required, a temporary construction barrier keeps the site safe during the build.", "During build"), ("Permanent barrier", "Posts set in concrete, panels and gates installed and adjusted.", "After decking"), ("Inspection", "We schedule the barrier inspection and meet the inspector on site.", "Final")])}</div></section>'''
    fq = [('Can my existing wood privacy fence be the pool barrier?', 'Often, yes, if it’s at least 48 inches tall, the rails are on the pool side or more than 45 inches apart, and gaps meet the 4-inch rule. Gates usually need new self-closing hinges and latches. We inspect it and tell you exactly what needs to change.'),
          ('Do pool gates have to open away from the pool?', 'Yes. Gates in the barrier must open outward, away from the pool, and be self-closing and self-latching, so a child pushing on the gate can’t open it.'),
          ('Can you put a fence around just the pool, inside the yard?', 'Yes. Many families enclose the pool itself so kids and pets can use the yard safely. Aluminum is the most common choice for this.'),
          ('Will you work with my pool builder’s schedule?', 'Yes. We coordinate directly with your pool contractor and schedule the barrier inspection.')]
    sink = []
    body += f'<section class="band stone" aria-labelledby="h-fq"><div class="wrap narrow">{sh("Questions", "Pool fence questions", center=True)}{faq(fq, sink)}</div></section>{cta_band("Let’s get your pool signed off.")}'
    return dict(path='residential/pool/', title='Pool Fencing & Code-Compliant Pool Gates in DFW | Conlee Fencing', desc='Pool barrier fences and self-closing, self-latching gates built to the pool code your city enforces. Aluminum and steel. Free estimates across DFW.',
                body=body, crumbs=crumbs, faq=sink, og='pool-modern')

def repair_page():
    crumbs = [('Home', '/'), ('Residential', '/residential/'), ('Repair, staining & storm', None)]
    acts = btn('Request a repair visit', '/estimate/?project=Repair+or+storm+damage', 'primary', 'arrow') + btn('Request staining', '/estimate/?project=Staining', 'ghost', lead_icon='brush')
    body = phero('Repair, restain or rebuild after a storm.', 'Leaning posts, sagging gates, broken pickets, gray cedar and windstorm damage. Our service crews fix fences built by anyone, not just us.', crumbs, 'weathered-pickets', '50% 55%',
                 [('wrench', 'Repairs on any fence'), ('brush', 'Cleaning & restaining'), ('storm', 'Storm response')], acts, eb='Residential · Service')
    svc = [('level', 'Leaning post reset', 'We pull failed wood posts and replace them with galvanized steel set 36 inches deep, without replacing the whole fence.'),
           ('gate', 'Gate rebuilds', 'Sagging wood gates rebuilt on welded steel frames with adjustable hinges and latches that line up.'),
           ('fence', 'Pickets & rails', 'Broken pickets and rails replaced and matched as closely as weathered wood allows.'),
           ('storm', 'Storm damage', 'Emergency make-safe, photos and a line-item estimate for your insurance adjuster.'),
           ('brush', 'Cleaning & staining', 'Wash, brighten and seal with an oil-based stain, usually in a single day.'),
           ('refresh', 'Steel post retrofit', 'Keep your existing pickets and rails; we swap rotted wood posts for steel, section by section.')]
    swatches = ''.join(f'<li><i style="--c:{c}"></i><b>{n}</b></li>' for n, c in [('Natural cedar', '#C8935F'), ('Cedar tone', '#B06A38'), ('Redwood', '#8A4530'), ('Dark walnut', '#5B3E2A'), ('Driftwood gray', '#8F8A82'), ('Semi-solid black', '#2B2C2D')])
    body += f'''<section class="band" aria-labelledby="h-svc"><div class="wrap">{sh("Repair services", "Fix it right, once.", "Most repairs are done in a single visit. If replacing would cost you less over five years than repairing, we’ll say so.")}{tiles(svc)}</div></section>
<section class="band stone" aria-labelledby="h-stain"><div class="wrap"><div class="split">
<div class="ba" data-ba data-rv>{img("cedar-yard-weathered", "A cedar fence weathered silver-gray before restaining", "(max-width:980px) 100vw, 50vw", "ba-before")}{img("cedar-yard", "The same fence after cleaning and restaining", "(max-width:980px) 100vw, 50vw", "ba-after")}<span class="ba-l l">Before</span><span class="ba-l r">After</span><input type="range" min="0" max="100" value="50" aria-label="Before and after comparison: drag to compare"><span class="ba-h"></span></div>
<div>{eyebrow("Cleaning & staining")}<h2 id="h-stain">Gray isn’t the end of a cedar fence.</h2><p class="lead mt-2">Texas sun grays bare cedar within a year. A wash, brightener and oil-based stain bring back the color and protect the wood for two to three more summers.</p>
<ol class="nlist mt-2"><li><b>Low-pressure wash</b> removes gray fibers without furring the wood.</li><li><b>Brightener</b> restores the wood’s natural pH and color.</li><li><b>Dry time</b> of at least 48 hours, longer after rain.</li><li><b>Spray and back-brush</b> an oil-based semi-transparent stain. Plants, patios and pools are masked first.</li></ol>
<ul class="swl">{swatches}</ul><p class="small mute mt-1">Before image digitally simulated for this concept site.</p></div>
</div></div></section>
<section class="band" aria-labelledby="h-rr"><div class="wrap"><div class="split top">
<div>{eyebrow("Repair or replace?")}<h2 id="h-rr">A straight answer.</h2><p class="lead mt-2">Our rule of thumb, from tens of thousands of service calls:</p></div>
<div>{spec([("Repair", "Fewer than a third of the posts are leaning or rotted, and pickets are sound"), ("Retrofit", "Posts are failing but pickets and rails have years left: swap in steel posts"), ("Replace", "Pickets are brittle or split, rails are rotted, or more than a third of posts have failed"), ("Storm", "Insurance often covers wind and tree damage. We document it for your adjuster")])}</div></div></div></section>'''
    fq = [('Do you repair fences you didn’t build?', 'Yes, every day. Repairs we make carry a one-year workmanship warranty.'),
          ('How often should a cedar fence be restained?', 'Every two to three years on sunny south and west exposures, three to four in shade. When water stops beading on the wood, it’s time.'),
          ('Will insurance cover storm damage to my fence?', 'Often, depending on your policy and deductible. We provide photos, measurements and a line-item estimate your adjuster can use.'),
          ('Can you match my old fence?', 'We can match style, height and material closely. New cedar will look brighter than weathered cedar until it’s stained or weathers in.')]
    sink = []
    body += f'<section class="band stone" aria-labelledby="h-fq"><div class="wrap narrow">{sh("Questions", "Repair & staining questions", center=True)}{faq(fq, sink)}</div></section>{cta_band("Let’s make it straight again.")}'
    return dict(path='residential/repair-staining/', title='Fence Repair, Staining & Storm Damage in DFW | Conlee Fencing', desc='Fence repair, steel post retrofits, gate rebuilds, cedar cleaning and staining, and storm damage response across Dallas–Fort Worth.',
                body=body, crumbs=crumbs, faq=sink, og='weathered-pickets')

def hub():
    crumbs = [('Home', '/'), ('Residential', None)]
    cards = [('backyard-privacy', 'Cedar & wood privacy', 'Board-on-board, side-by-side and shadowbox on steel posts.', '/residential/cedar/', 'Most popular'),
             ('horizontal-cedar-gate', 'Horizontal & modern', 'Horizontal cedar, gapped slats and steel-framed panels.', '/residential/horizontal/', ''),
             ('ornamental-steel-row', 'Ornamental steel', 'The wrought-iron look in galvanized, powder-coated steel.', '/residential/ornamental-steel/', ''),
             ('ornamental-finials', 'Aluminum', 'Rust-free ornamental fencing for pools and yards.', '/residential/aluminum/', ''),
             ('white-fence-farmhouse', 'Vinyl', 'Privacy and picket styles with no painting or staining.', '/residential/vinyl/', ''),
             ('black-chain-link', 'Chain link', 'Galvanized or black-coated, tight and economical.', '/residential/chain-link/', ''),
             ('pool-modern', 'Pool fencing', 'Code-compliant barriers and self-closing gates.', '/residential/pool/', ''),
             ('weathered-pickets', 'Repair, staining & storm', 'Fix, restain or rebuild any fence.', '/residential/repair-staining/', '')]
    cmp_rows = [('Cedar privacy', 'Warm, traditional', 5, '15–20 yrs', 'Stain every 2–3 yrs', 2), ('Horizontal cedar', 'Modern', 5, '15–20 yrs', 'Stain every 2–3 yrs', 3),
                ('Ornamental steel', 'Classic, open', 1, '25+ yrs', 'Touch-up', 3), ('Aluminum', 'Clean, open', 1, '30+ yrs', 'Rinse', 3),
                ('Vinyl', 'Bright, uniform', 5, '20–30 yrs', 'Wash', 3), ('Chain link', 'Practical', 1, '20+ yrs', 'None', 1)]
    dots = lambda n, m=5: '<span class="dots" aria-label="' + f'{n} of {m}' + '">' + ''.join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(m)) + '</span>'
    trs = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{dots(c)}</td><td>{d}</td><td>{e}</td><td>{dots(f, 4)}</td></tr>' for a, b, c, d, e, f in cmp_rows)
    res_rv = [r for r in REVIEWS if 'Commercial' not in r[2]][:3]
    body = phero('Residential fencing, built for North Texas.', 'Privacy, modern, ornamental, pool and chain link fencing, plus gates, repairs and staining. Every one built on the same standard: steel where it matters and footings deep enough for DFW clay.',
                 crumbs, 'backyard-privacy', '50% 70%', [('users', 'In-house crews'), ('clip', 'HOA packets prepared'), ('shield', '10-year warranty')],
                 btn('Get a free estimate', '/estimate/', 'primary', 'arrow') + btn('Design your fence', '/design/', 'ghost', lead_icon='sliders'), eb='Residential division')
    body += f'''<section class="band" aria-labelledby="h-m"><div class="wrap">{sh("Materials", "What would you like to build?", "Not sure where to start? Your estimator will bring samples and walk you through the trade-offs on site.", link("Compare every option", "/resources/choosing-a-fence/"))}
<div class="cards c4" id="h-m">{"".join(card(*c) for c in cards)}</div></div></section>
<section class="band stone" aria-labelledby="h-cmp"><div class="wrap">{sh("Side by side", "Materials compared.", "Typical figures for North Texas conditions. Relative cost compares installed price per foot at the same height.")}
<div class="table-wrap" data-rv><table class="cmp"><caption class="sr">Fence materials compared</caption><thead><tr><th scope="col">Material</th><th scope="col">Look</th><th scope="col">Privacy</th><th scope="col">Lifespan</th><th scope="col">Upkeep</th><th scope="col">Relative cost</th></tr></thead><tbody>{trs}</tbody></table></div></div></section>
<section class="band" aria-labelledby="h-why"><div class="wrap">{sh("Why Conlee", "What you get with every fence.", "", center=False)}
{tiles([("post", "Steel posts, 36 inches deep", "Galvanized steel in belled footings on every wood fence. The Straight Post Guarantee puts it in writing."), ("users", "Our own crews", "22 in-house crews, trained in our yard. Never subcontracted."), ("clip", "Permits & HOA handled", "We pull permits, prepare your HOA packet and call 811 before we dig."), ("doc", "Written, line-item proposals", "A drawing, a full scope and a firm price within 48 hours."), ("clock", "On time, or you hear first", "If weather moves your date, you get a call the evening before."), ("check-c", "Clean finish", "Old fence hauled off, magnetic sweep for nails, final walkthrough.")])}</div></section>
<section class="band stone" aria-labelledby="h-rv"><div class="wrap">{sh("Reviews", "From DFW homeowners.", "", link("Read more reviews", "/reviews/"))}{review_cards(res_rv)}</div></section>{cta_band()}'''
    return dict(path='residential/', title='Residential Fencing in Dallas–Fort Worth | Conlee Fencing', desc='Cedar, horizontal, ornamental steel, aluminum, vinyl, chain link and pool fencing for DFW homeowners, built on steel posts by in-house crews.',
                body=body, crumbs=crumbs, og='backyard-privacy')

def pages():
    return [hub()] + [material_page(m) for m in MATS] + [pool_page(), repair_page()]
