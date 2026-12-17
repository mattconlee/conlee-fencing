"""Shared building blocks for the Conlee Fencing page generator."""
import json, os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = json.load(open(os.path.join(ROOT, 'tools/_img.json')))
LOGOS = json.load(open(os.path.join(ROOT, 'tools/_logo_symbols.json')))
SITE = 'https://fencing.bigblueweb.com'

CO = dict(
    name='Conlee Fencing', founded=1988, years=38, fences='26,000', crews=22, staff=85,
    rating='4.9', reviews='1,600',
    tel='+19725550148', phone='(972) 555-0148',
    tel_c='+19725550177', phone_c='(972) 555-0177',
    street='2210 Railyard Way', city='Grand Prairie', region='TX', zip='75050',
    hours='Mon–Fri 7–6 · Sat 8–1',
)
esc = H.escape

# ---------------------------------------------------------------- icons
ICONS = {
 'phone': 'M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2',
 'arrow': 'M5 12h14M13 6l6 6-6 6', 'arrow-l': 'M19 12H5M11 6l-6 6 6 6',
 'chev': 'M6 9l6 6 6-6', 'chev-r': 'M9 6l6 6-6 6', 'chev-l': 'M15 6l-6 6 6 6',
 'check': 'M5 12.5l4.5 4.5L19 7.5',
 'check-c': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8 12.5l2.8 2.8 5.7-5.8',
 'star': 'M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.8z',
 'shield': 'M12 3l7.5 3v5.5c0 4.6-3.2 8.3-7.5 9.5-4.3-1.2-7.5-4.9-7.5-9.5V6zM8.8 12l2.3 2.3 4.2-4.3',
 'clock': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3.5 2',
 'cal': 'M4 6.5h16v13.5H4zM4 10.5h16M8.5 3.5v5M15.5 3.5v5',
 'pin': 'M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11zM12 12.2a2.3 2.3 0 1 0 0-4.6 2.3 2.3 0 0 0 0 4.6',
 'ruler': 'M3.5 15.5l12-12 5 5-12 12zM7 12l2 2M9.8 9.2l1.4 1.4M12.5 6.5l2 2',
 'post': 'M9.5 7.5L12 4l2.5 3.5V21h-5zM3.5 9.5h4M16.5 9.5h4M3.5 15h4M16.5 15h4',
 'fence': 'M4.5 21V7.5L6.5 5l2 2.5V21M10 21V7.5L12 5l2 2.5V21M15.5 21V7.5l2-2.5 2 2.5V21M3 11h18M3 17h18',
 'gate': 'M4 21V3.5M20 21V3.5M6.5 6.5h11v12h-11zM6.5 18.5l11-12M10 6.5v12M14 6.5v12',
 'home': 'M3.5 11L12 4l8.5 7M5.5 9.5V20h13V9.5M10 20v-5.5h4V20',
 'building': 'M4 21V5h10v16M14 9h6v12M3 21h18M7.5 8.5h3M7.5 12h3M7.5 15.5h3M17 12.5v.1M17 16v.1',
 'users': 'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM2.5 20c.6-3.6 3.2-5.5 6.5-5.5s5.9 1.9 6.5 5.5M16 4.3a3.5 3.5 0 0 1 0 6.4M18 14.8c2 .7 3.2 2.5 3.5 5.2',
 'award': 'M12 14.5a5.5 5.5 0 1 0 0-11 5.5 5.5 0 0 0 0 11zM8.5 13.5L7 21l5-2.5 5 2.5-1.5-7.5',
 'hat': 'M3 17.5h18M4.5 17.5V15a7.5 7.5 0 0 1 15 0v2.5M10 8V5.5h4V8M12 5.5v6',
 'truck': 'M3 6.5h11v10H3zM14 10h4l3 3v3.5h-7M7 20a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM17 20a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
 'lock': 'M5.5 11h13v9.5h-13zM8.5 11V8a3.5 3.5 0 0 1 7 0v3M12 14.5V17',
 'cam': 'M4 7.5h3.5L9 5.5h6l1.5 2H20V19H4zM12 16.5a3.3 3.3 0 1 0 0-6.6 3.3 3.3 0 0 0 0 6.6',
 'info': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5.5M12 7.8v.1',
 'doc': 'M6 3.5h8l4 4v13H6zM14 3.5v4h4M9 12.5h6M9 16h6',
 'upload': 'M12 15.5v-11M7.5 9L12 4.5 16.5 9M4.5 15v4.5h15V15',
 'download': 'M12 4.5v11M7.5 11l4.5 4.5 4.5-4.5M4.5 19.5h15',
 'menu': 'M4 7h16M4 12h16M4 17h16', 'close': 'M6 6l12 12M18 6L6 18',
 'play': 'M8 5.5v13l10.5-6.5z', 'pause': 'M8.5 5.5v13M15.5 5.5v13',
 'mail': 'M3.5 6h17v12.5h-17zM4 6.5l8 6.5 8-6.5',
 'chat': 'M4 5h16v11H9l-4.5 3.5V16H4z',
 'sun': 'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4',
 'wind': 'M3 9h11a3 3 0 1 0-3-3M3 13.5h15a3 3 0 1 1-3 3M3 18h7',
 'drop': 'M12 3.5s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z',
 'layers': 'M12 4l8.5 4.5L12 13 3.5 8.5zM3.5 12.5L12 17l8.5-4.5M3.5 16.5L12 21l8.5-4.5',
 'sliders': 'M4 7h9M17 7h3M4 17h3M11 17h9M15 5v4M9 15v4',
 'brush': 'M14.5 4.5l5 5-7 7-5-5zM7.5 11.5l-2 2c-1.5 1.5-2 4-2 6.5 2.5 0 5-.5 6.5-2l2-2',
 'wrench': 'M15 4a5 5 0 0 0-4.8 6.4L4 16.6 7.4 20l6.2-6.2A5 5 0 0 0 20 9l-3 3-3-1-1-3z',
 'alert': 'M12 4l9 16H3zM12 10v4.5M12 17.3v.1',
 'plus': 'M12 5v14M5 12h14',
 'dollar': 'M12 3v18M16.5 7.5c-.7-1.4-2.4-2.3-4.5-2.3-2.6 0-4.5 1.4-4.5 3.4 0 4.8 9.5 2.6 9.5 7.2 0 2-2 3.5-4.8 3.5-2.4 0-4.2-1-5-2.6',
 'grid': 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z',
 'pool': 'M3 16.5c1.5 0 1.5-1.2 3-1.2s1.5 1.2 3 1.2 1.5-1.2 3-1.2 1.5 1.2 3 1.2 1.5-1.2 3-1.2 1.5 1.2 3 1.2M3 20.5c1.5 0 1.5-1.2 3-1.2s1.5 1.2 3 1.2 1.5-1.2 3-1.2 1.5 1.2 3 1.2 1.5-1.2 3-1.2 1.5 1.2 3 1.2M8 13V5.5a2 2 0 0 1 4 0M16 13V5.5a2 2 0 0 0-4 0M8 9h8',
 'key': 'M15 13.5a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zM11.8 12.2L4 20M6.5 17.5L9 20M9 15l2 2',
 'keypad': 'M6 3.5h12v17H6zM9 7h6v3H9zM9 13.5v.1M12 13.5v.1M15 13.5v.1M9 16.5v.1M12 16.5v.1M15 16.5v.1',
 'storm': 'M7 17.5a4.5 4.5 0 1 1 .9-8.9A6 6 0 0 1 19.5 11a3.3 3.3 0 0 1-.5 6.5M13 12l-2.5 4h3.5L11.5 21',
 'flag': 'M5 21V4M5 4.5h12l-2 4 2 4H5',
 'map': 'M3.5 6l5.5-2 6 2 5.5-2v14l-5.5 2-6-2-5.5 2zM9 4v14M15 6v14',
 'refresh': 'M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4',
 'level': 'M2.5 9h19v6h-19zM10 9v6M14 9v6M12 11v2',
 'shovel': 'M12 3v10M9 13h6l-.8 4.5a2.2 2.2 0 0 1-4.4 0zM9.5 3h5',
 'ext': 'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6',
 'clip': 'M8 4.5h8v3H8zM6 6h-.5v14.5h13V6H18M9 12h6M9 16h4',
 'target': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 16.5a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9zM12 12.5v-1',
 'percent': 'M19 5L5 19M7 9.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM17 19.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
 'search': 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4-4',
 'paw': 'M12 20c-2.8 0-5-1.6-5-3.6 0-2.4 2.6-4.9 5-4.9s5 2.5 5 4.9c0 2-2.2 3.6-5 3.6zM6 10.5a1.8 2.2 0 1 0 0-.1zM18 10.5a1.8 2.2 0 1 0 0-.1zM9.3 6.6a1.8 2.2 0 1 0 0-.1zM14.7 6.6a1.8 2.2 0 1 0 0-.1z',
 'eye': 'M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
}

def ico(name, cls=''):
    return f'<svg class="ico{(" " + cls) if cls else ""}" aria-hidden="true"><use href="#i-{name}"/></svg>'

def icon_symbols(used):
    out = []
    for n in sorted(used):
        if n in ICONS:
            out.append(f'<symbol id="i-{n}" viewBox="0 0 24 24"><path d="{ICONS[n]}"/></symbol>')
    return ''.join(out)

def logo(cls='', h=42):
    out = []
    for k in ('iron', 'galv', 'bronze'):
        w = LOGOS['logo-' + k]['w']
        out.append(f'<svg class="lg lg-{k} {cls}" viewBox="0 0 {w} 64" width="{w*h/64:.0f}" height="{h}" role="img" aria-label="Conlee Fencing"><use href="#logo-{k}"/></svg>')
    return ''.join(out)

# ---------------------------------------------------------------- images
def img(name, alt='', sizes='100vw', cls='', eager=False, pick=None, extra=''):
    m = IMG[name]
    ws = m['w']
    W = max(ws); Hh = round(W * m['ratio'])
    srcset = ', '.join(f'/assets/img/{name}-{x}.webp {x}w' for x in ws)
    p = pick or (ws[1] if len(ws) > 1 else ws[0])
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img src="/assets/img/{name}-{p}.webp" srcset="{srcset}" sizes="{sizes}" alt="{esc(alt)}" '
            f'width="{W}" height="{Hh}" {load} decoding="async"{c}{extra}>')

def img_url(name, w=None):
    ws = IMG[name]['w']
    w = w or (ws[1] if len(ws) > 1 else ws[0])
    if w not in ws:
        w = min(ws, key=lambda x: abs(x - w))
    return f'/assets/img/{name}-{w}.webp'

# ---------------------------------------------------------------- atoms
def btn(label, href, kind='primary', icon=None, size='', attrs='', lead_icon=None):
    k = {'primary': 'btn btn-primary', 'ink': 'btn btn-ink', 'ghost': 'btn btn-ghost', 'light': 'btn btn-light'}[kind]
    if size: k += ' btn-' + size
    li = ico(lead_icon) if lead_icon else ''
    ti = ico(icon) if icon else ''
    return f'<a class="{k}" href="{href}"{(" " + attrs) if attrs else ""}>{li}{label}{ti}</a>'

def link(label, href):
    return f'<a class="link" href="{href}">{label}{ico("arrow")}</a>'

def eyebrow(t):
    return f'<p class="eyebrow">{t}</p>'

def sh(eb, h2, lead='', act='', center=False, h='h2'):
    c = ' center' if center else ''
    right = ''
    if lead or act:
        right = f'<div>{f"<p class=lead>{lead}</p>" if lead else ""}{f"<div class=sh-act>{act}</div>" if act else ""}</div>'
    return f'<div class="sh{c}" data-rv><div>{eyebrow(eb) if eb else ""}<{h}>{h2}</{h}></div>{right}</div>'

def checks(items, two=False):
    c = ' two' if two else ''
    return f'<ul class="checks{c}">' + ''.join(f'<li>{ico("check-c")}<span>{i}</span></li>' for i in items) + '</ul>'

def spec(rows):
    return '<dl class="spec">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'

def faq(items, schema_sink=None):
    out = ['<div class="faq">']
    for q, a in items:
        body = a if a.strip().startswith('<') else f'<p>{a}</p>'
        out.append(f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="a">{body}</div></details>')
        if schema_sink is not None:
            schema_sink.append((q, a))
    out.append('</div>')
    return ''.join(out)

def rel(items):
    return '<div class="rel">' + ''.join(f'<a href="{h}">{t}{ico("arrow")}</a>' for t, h in items) + '</div>'

def stats(items, cls=''):
    return f'<div class="stats {cls}" data-rv>' + ''.join(f'<div><strong>{a}</strong><span>{b}</span></div>' for a, b in items) + '</div>'

def tiles(items, cols=3):
    g = {2: 'grid-2', 3: 'grid-3', 4: 'grid-4'}[cols]
    return f'<div class="{g}">' + ''.join(
        f'<div class="tile" data-rv><div class="ti">{ico(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'

def steps(items, n=None):
    n = n or len(items)
    out = [f'<ol class="steps" style="--n:{n}">']
    for t, d, when in items:
        w = f'<span class="when">{when}</span>' if when else ''
        out.append(f'<li data-rv><h3>{t}</h3><p>{d}</p>{w}</li>')
    out.append('</ol>')
    return ''.join(out)

def card(name, title, text, href, tag='', best='', alt='', sizes='(max-width:600px) 100vw, (max-width:980px) 50vw, 33vw'):
    t = f'<span class="card-tag">{tag}</span>' if tag else ''
    b = f'<p class="best"><b>Best for</b>{best}</p>' if best else ''
    return (f'<a class="card" href="{href}" data-rv><div class="card-img">{img(name, alt, sizes)}{t}</div>'
            f'<div class="card-b"><h3>{title}</h3><p>{text}</p>{b}<span class="link">Explore{ico("arrow")}</span></div></a>')

def phero(title, lead, crumbs, image=None, op='50% 50%', facts=(), actions='', eb='', cls=''):
    cr = '<ol class="crumbs">' + ''.join(
        (f'<li><a href="{h}">{t}</a></li>' if h else f'<li aria-current="page">{t}</li>') for t, h in crumbs) + '</ol>'
    im = f'<div class="phero-img" style="--op:{op}">{img(image, "", "100vw", eager=True)}</div>' if image else ''
    pc = cls + (' plain' if not image and 'light' not in cls else '')
    f = ''
    if facts:
        f = '<div class="phero-facts">' + ''.join(f'<span>{ico(i)}{t}</span>' for i, t in facts) + '</div>'
    a = f'<div class="actions">{actions}</div>' if actions else ''
    e = eyebrow(eb) if eb else ''
    return (f'<section class="phero {pc}">{im}<div class="wrap phero-in"><nav aria-label="Breadcrumb">{cr}</nav>'
            f'{e}<h1>{title}</h1><p class="lead">{lead}</p>{a}{f}</div></section>')

# ---------------------------------------------------------------- drawings
def post_section(dark=False):
    """Section through a Conlee steel-post footing in North Texas clay."""
    return '''<svg viewBox="0 0 600 600" role="img" aria-labelledby="ps-t ps-d">
<title id="ps-t">Section: steel fence post footing in expansive clay</title>
<desc id="ps-d">A 2-3/8 inch galvanized steel post set 36 inches deep in a 10 inch concrete footing with a belled bottom and a crowned top, in shrink-swell clay soil.</desc>
<defs>
 <pattern id="ps-clay" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><line x1="0" y1="0" x2="0" y2="14" stroke="currentColor" stroke-width="1" opacity=".22"/></pattern>
 <pattern id="ps-con" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".9" fill="currentColor" opacity=".35"/><circle cx="6.5" cy="6" r=".6" fill="currentColor" opacity=".3"/></pattern>
 <pattern id="ps-grav" width="12" height="10" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="2.2" fill="none" stroke="currentColor" opacity=".45"/><circle cx="9" cy="7.5" r="1.8" fill="none" stroke="currentColor" opacity=".45"/></pattern>
 <marker id="ps-ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1l8 4-8 4z" class="dw-acc"/></marker>
</defs>
<rect x="40" y="250" width="300" height="320" fill="url(#ps-clay)"/>
<line x1="20" y1="250" x2="360" y2="250" class="dw-line" stroke-width="2"/>
<path d="M30 250l6-9M60 250l5-8M95 250l7-9M250 250l6-8M290 250l5-9M325 250l6-8" class="dw-line" opacity=".6"/>
<path d="M162 548 Q160 520 168 500 L168 262 L178 250 L232 250 L242 262 L242 500 Q250 520 248 548 Z" fill="url(#ps-con)" stroke="currentColor" stroke-width="1.5"/>
<path d="M168 262 L178 250 L232 250 L242 262" fill="none" stroke="currentColor" stroke-width="1.5"/>
<rect x="160" y="548" width="90" height="22" fill="url(#ps-grav)" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<rect x="196" y="40" width="18" height="500" class="dw-acc" opacity=".92"/>
<rect x="196" y="34" width="18" height="8" rx="2" fill="currentColor"/>
<rect x="214" y="72" width="70" height="14" fill="none" stroke="currentColor" stroke-width="1.3"/>
<rect x="214" y="176" width="70" height="14" fill="none" stroke="currentColor" stroke-width="1.3"/>
<rect x="284" y="52" width="10" height="186" fill="none" stroke="currentColor" stroke-width="1.3" opacity=".7"/>
<rect x="296" y="52" width="10" height="186" fill="none" stroke="currentColor" stroke-width="1.3" opacity=".45"/>
<path d="M120 360h30M120 420h30M120 480h30" class="dw-dim" marker-end="url(#ps-ar)"/>
<path d="M290 360h-30M290 420h-30M290 480h-30" class="dw-dim" marker-end="url(#ps-ar)"/>
<line x1="80" y1="250" x2="80" y2="548" class="dw-dim" marker-start="url(#ps-ar)" marker-end="url(#ps-ar)"/>
<text x="70" y="404" class="dw-acc-t" transform="rotate(-90 70 404)" text-anchor="middle">36" MIN. DEPTH</text>
<line x1="162" y1="588" x2="248" y2="588" class="dw-dim" marker-start="url(#ps-ar)" marker-end="url(#ps-ar)"/>
<text x="205" y="582" class="dw-acc-t" text-anchor="middle">12" BELL</text>
<line x1="378" y1="110" x2="222" y2="110" class="dw-line" stroke-width=".8"/>
<text x="384" y="106" class="dw-txt">2-3/8" OD GALVANIZED STEEL</text>
<text x="384" y="121" class="dw-txt" opacity=".7">SCHEDULE 40 LINE POST</text>
<line x1="378" y1="236" x2="236" y2="252" class="dw-line" stroke-width=".8"/>
<text x="384" y="232" class="dw-txt">CONCRETE CROWNED</text>
<text x="384" y="247" class="dw-txt" opacity=".7">SHEDS WATER AWAY FROM POST</text>
<line x1="378" y1="330" x2="300" y2="330" class="dw-line" stroke-width=".8"/>
<text x="384" y="326" class="dw-txt">EXPANSIVE CLAY</text>
<text x="384" y="341" class="dw-txt" opacity=".7">SWELLS WET, SHRINKS DRY</text>
<line x1="378" y1="520" x2="248" y2="520" class="dw-line" stroke-width=".8"/>
<text x="384" y="516" class="dw-txt">BELLED BOTTOM</text>
<text x="384" y="531" class="dw-txt" opacity=".7">LOCKS FOOTING AGAINST HEAVE</text>
<line x1="378" y1="560" x2="252" y2="560" class="dw-line" stroke-width=".8"/>
<text x="384" y="556" class="dw-txt">4" GRAVEL BASE</text>
<text x="384" y="571" class="dw-txt" opacity=".7">DRAINS THE HOLE</text>
<text x="40" y="236" class="dw-txt" opacity=".7">GRADE</text>
<text x="300" y="44" class="dw-txt" opacity=".7">CEDAR PICKETS</text>
</svg>'''

def seal():
    return '''<svg class="seal" viewBox="0 0 120 120" aria-hidden="true">
<defs><path id="sealc" d="M60 60m-45 0a45 45 0 1 1 90 0a45 45 0 1 1-90 0"/></defs>
<circle cx="60" cy="60" r="58" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".5"/>
<circle cx="60" cy="60" r="34" fill="none" stroke="currentColor" stroke-width="1" opacity=".35"/>
<text font-family="Plex Mono, monospace" font-size="9.6" letter-spacing="2.2" fill="currentColor"><textPath href="#sealc">STRAIGHT POST GUARANTEE · 10 YEARS ·</textPath></text>
<g transform="translate(40 40) scale(.625)"><path d="M15 10L22 3L29 10V61H15Z" fill="currentColor"/><path d="M3 15H12V25H3ZM32 15H61V25H32ZM3 39H12V49H3ZM32 39H61V49H32Z" style="fill:var(--accent)"/></g>
</svg>'''

def guarantee(dark=False):
    return (f'<div class="badge-g">{seal()}<div><b>The Straight Post Guarantee</b>'
            '<span>If a post we set leans more than 1 inch out of plumb within 10 years, we reset it at no charge. Clay, wind or settling: it doesn’t matter why.</span></div></div>')

# ---------------------------------------------------------------- reviews
REVIEWS = [
 ('Kendra M.', 'Frisco', 'Board-on-board cedar', 'Aug 2026', 5, 'Three companies quoted us. Conlee was the only one who asked about the utility easement behind our alley and checked our HOA rules before writing the proposal. The crew set every post on day one and came back after the concrete cured. Dead straight, 200 feet of it.'),
 ('Raul and Ana T.', 'Grand Prairie', 'Fence replacement', 'Jun 2026', 5, 'Our old fence was leaning after one wet spring. Conlee explained why: wood posts, shallow holes, clay. The new one is on steel posts set 3 feet deep and it hasn’t moved through two big storms.'),
 ('David L.', 'Southlake', 'Ornamental steel + drive gate', 'Apr 2026', 5, 'They designed the drive gate, ran conduit for the operator and handled the electrician coordination. The gate has a safety edge and photo eyes. Most installers we talked to didn’t even mention those.'),
 ('Priya S.', 'Plano', 'Horizontal cedar', 'Mar 2026', 5, 'Our HOA needed a site plan and stain sample. Conlee put the whole packet together and we were approved in nine days. The horizontal fence is the best-looking thing on our street.'),
 ('Coach R. Daniels', 'Mansfield', 'Commercial: sports backstop', 'Feb 2026', 5, 'Bid was clean, submittals were complete and they finished a week ahead of our season opener. We’ll be using them for the next phase.'),
 ('Megan & Chris W.', 'McKinney', 'Pool fence (aluminum)', 'Jan 2026', 5, 'They knew the pool code better than our pool builder did. Self-closing gates, latches on the pool side at the right height, and the city inspection passed the first time.'),
 ('Tom B.', 'Arlington', 'Storm repair', 'May 2026', 5, 'After the May windstorm, half our fence was flat. Conlee had a crew out in two days, made it safe for the dogs, and had photos and a line-item estimate ready for our adjuster.'),
 ('Jessica H.', 'Keller', 'Cedar restain', 'Oct 2025', 5, 'They cleaned and restained a 9-year-old fence and it honestly looks new. They masked the pool deck and the neighbor’s side was left clean too.'),
 ('Facilities Mgr., Lone Star Logistics', 'Grand Prairie', 'Commercial: perimeter security', 'Sep 2025', 5, 'Eight-foot chain link with razor coil around a 14-acre yard, plus a 40-foot cantilever slide gate with card access. Their PM kept our operations running the entire time.'),
 ('Andrea K.', 'Flower Mound', 'Aluminum + vinyl', 'Jul 2025', 4, 'Great crew and a beautiful result. Scheduling took a week longer than quoted because of rain, but they kept us updated every step.'),
 ('Brian O.', 'Rockwall', 'Board-on-board cedar', 'Nov 2025', 5, 'They pulled the permit, called in the utility locates and were out of here in two days. Clean job site, magnetic sweep for nails, and a walkthrough at the end.'),
 ('Lauren P.', 'Fort Worth', 'Vinyl privacy', 'Dec 2025', 5, 'Honest advice. They told us vinyl wasn’t the right call along our west fence line because of the heat. They showed us a better option and explained why.'),
]

def review_cards(items, dark=False):
    out = ['<div class="rv-grid">']
    for n, city, proj, date, s, q in items:
        st = '★' * s + '☆' * (5 - s)
        out.append(f'<figure class="rv" data-rv><span class="stars" aria-label="{s} out of 5 stars">{st}</span>'
                   f'<blockquote>“{q}”</blockquote><figcaption><span><b>{n}</b>{city} · {date}</span><span class="proj">{proj}</span></figcaption></figure>')
    out.append('</div>')
    return ''.join(out)

# ---------------------------------------------------------------- quick form + CTA
def quick_form(title='Request a free estimate', sub='Tell us a little about your project. We’ll call to schedule an on-site measure within one business day.'):
    return f'''<form class="qf" action="/forms/submit.php" method="post" data-form data-quick novalidate>
<h3>{title}</h3><p>{sub}</p>
<input type="hidden" name="form" value="quick"><input type="hidden" name="_t" value="">
<div class="hp" aria-hidden="true"><label>Company website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row"><div class="field"><label for="qf-n">Name</label><input id="qf-n" name="name" autocomplete="name" required><span class="err">Please enter your name.</span></div>
<div class="field"><label for="qf-p">Phone</label><input id="qf-p" name="phone" type="tel" autocomplete="tel" inputmode="tel" required data-phone><span class="err">Please enter a phone number we can call.</span></div></div>
<div class="row"><div class="field"><label for="qf-z">ZIP code</label><input id="qf-z" name="zip" inputmode="numeric" autocomplete="postal-code" required pattern="[0-9]{{5}}" maxlength="5"><span class="err">Enter a 5-digit ZIP.</span></div>
<div class="field"><label for="qf-t">Project</label><select id="qf-t" name="project" required><option value="">Choose one</option><option>New fence</option><option>Replace my fence</option><option>Gate or gate opener</option><option>Repair or storm damage</option><option>Cedar staining</option><option>Pool fence</option><option>Commercial project</option></select><span class="err">Choose a project type.</span></div></div>
<button class="btn btn-primary btn-lg" type="submit" style="width:100%">Request my estimate{ico("arrow")}</button>
<p class="note">{ico("lock")}No obligation. We never sell or share your information.</p>
<div class="form-msg" role="status" aria-live="polite"></div>
</form>'''

def cta_band(title='Let’s walk your property line.', lead=None, form=True):
    lead = lead or ('Estimates are free and on site. Most proposals arrive within 48 hours with a drawing, a line-item scope and a firm price. '
                    'No pressure, no “today only” discounts.')
    right = quick_form() if form else ''
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="wrap cta-in"><div>
{eyebrow("Free on-site estimate")}<h2 id="cta-h">{title}</h2><p class="lead">{lead}</p>
<div class="cta-ph"><a href="tel:{CO["tel"]}">{ico("phone")}{CO["phone"]}</a><span>{CO["hours"]}</span></div>
<div class="actions">{btn("Start the full estimate request", "/estimate/", "light", "arrow")}{btn("Design your fence", "/design/", "ghost")}</div>
</div>{right}</div></section>'''

# ---------------------------------------------------------------- navigation
RES = [
 ('Cedar & wood privacy', '/residential/cedar/', 'Board-on-board, side-by-side, shadowbox', 'fence'),
 ('Horizontal & modern', '/residential/horizontal/', 'Horizontal cedar, steel frames, dark stains', 'layers'),
 ('Ornamental steel', '/residential/ornamental-steel/', 'The wrought-iron look, built to last', 'post'),
 ('Aluminum', '/residential/aluminum/', 'Rust-free ornamental, pool-ready', 'shield'),
 ('Vinyl', '/residential/vinyl/', 'Privacy and picket, no painting', 'home'),
 ('Chain link', '/residential/chain-link/', 'Black-coated and galvanized', 'grid'),
 ('Pool fencing', '/residential/pool/', 'Code-compliant barriers and gates', 'pool'),
 ('Repair, staining & storm', '/residential/repair-staining/', 'Fix, restain or rebuild after wind', 'brush'),
]
COM = [
 ('Security & perimeter', '/commercial/security/', 'Chain link, anti-climb mesh, razor coil', 'shield'),
 ('Commercial ornamental', '/commercial/ornamental/', 'Multifamily, retail and campus steel', 'building'),
 ('Gates & access control', '/commercial/access-control/', 'Slide, swing, barrier arms, entry systems', 'key'),
 ('Builders, HOAs & multifamily', '/commercial/builders/', 'Production fencing and community screens', 'users'),
 ('Sports & temporary', '/commercial/sports-temporary/', 'Backstops, courts, construction fence', 'flag'),
 ('Bid desk', '/commercial/bid/', 'Send plans and request prequal documents', 'doc'),
]
RESOURCES = [
 ('Choosing a fence for North Texas', '/resources/choosing-a-fence/', 'Materials compared, honestly', 'layers'),
 ('HOA approval, step by step', '/resources/hoa-approval/', 'What your board will ask for', 'clip'),
 ('Permits, property lines & 811', '/resources/permits-property-lines/', 'Surveys, easements, setbacks', 'map'),
 ('Why fences lean in DFW', '/resources/clay-soil-posts/', 'Clay soil and how posts fail', 'level'),
 ('Cedar care in Texas sun', '/resources/cedar-care/', 'Stain types and schedules', 'sun'),
 ('After a windstorm', '/resources/storm-damage/', 'Safety, photos and insurance', 'storm'),
 ('Fence FAQ', '/resources/faq/', '40 answers from our estimators', 'chat'),
]
ABOUT = [
 ('Our story', '/about/', 'Family-owned in Grand Prairie since 1988', 'users'),
 ('How we work', '/process/', 'From first call to final walkthrough', 'clip'),
 ('Warranty', '/warranty/', 'The Straight Post Guarantee, in writing', 'shield'),
 ('Reviews', '/reviews/', '4.9 stars from 1,600+ neighbors', 'star'),
 ('Financing', '/financing/', 'Monthly payment options', 'percent'),
 ('Service areas', '/service-areas/', '9 counties across the Metroplex', 'map'),
 ('Contact', '/contact/', 'Call, write or visit the display yard', 'phone'),
]
TOP = [
 ('Residential', '/residential/', RES, ('design', 'Design your fence online', 'Try styles, stains, heights and gates, then send the design with your estimate request.', 'horizontal-cedar-gate', '/design/'), 'Residential fence styles'),
 ('Commercial', '/commercial/', COM, ('com', 'Invite Conlee to bid', 'Plans, specs and bid dates go straight to our commercial estimating team.', 'security-razor', '/commercial/bid/'), 'Commercial division'),
 ('Gates', '/gates/', None, None, None),
 ('Gallery', '/gallery/', None, None, None),
 ('Resources', '/resources/', RESOURCES, ('res', 'Homeowner resource center', 'HOA packets, permits, property lines and the truth about clay soil.', 'concrete-footing', '/resources/'), 'Guides for homeowners'),
 ('About', '/about/', ABOUT, ('about', 'Since 1988, in Grand Prairie', 'Twenty-two in-house crews. No subcontractors, ever.', 'dallas-sunset', '/about/'), 'Company'),
]

def header(path):
    lis = []
    for i, (label, href, items, feat, title) in enumerate(TOP):
        cur = ' aria-current="page"' if path.startswith(href.strip('/')) and href != '/' and path else ''
        if not items:
            lis.append(f'<li><a class="nav-a" href="{href}"{cur}>{label}</a></li>')
            continue
        cols = ''.join(f'<a class="mega-l" href="{h}"><span class="mi">{ico(ic)}</span><span><b>{t}</b><span>{d}</span></span></a>' for t, h, d, ic in items)
        _, ft, fd, fimg, fh = feat
        three = ' three' if len(items) > 8 else ''
        foot = ''
        if label == 'Residential':
            foot = f'<div class="mega-foot"><span>Not sure which material fits?</span><a href="/resources/choosing-a-fence/">Compare every option</a><a href="/residential/">All residential services</a></div>'
        elif label == 'Commercial':
            foot = f'<div class="mega-foot"><span>Commercial estimating: <a href="tel:{CO["tel_c"]}">{CO["phone_c"]}</a></span><a href="/commercial/">Commercial overview</a></div>'
        mega = (f'<div class="mega" id="mega-{i}"><div class="wrap mega-in"><div class="mega-cols{three}"><h3>{title}</h3>{cols}{foot}</div>'
                f'<a class="mega-f" href="{fh}">{img(fimg, "", "340px")}<b>{ft}</b><span>{fd}</span></a></div></div>')
        lis.append(f'<li><button class="nav-a" type="button" aria-expanded="false" aria-controls="mega-{i}"{cur}>{label}{ico("chev")}</button>{mega}</li>')
    div = 'residential'
    if path.startswith('commercial'):
        div = 'commercial'
    rc = ' aria-current="true"' if div == 'residential' else ''
    cc = ' aria-current="true"' if div == 'commercial' else ''
    demo = f'''<div class="demo" role="note"><div class="wrap"><span class="demo-t"><span class="demo-l">Concept site by Big Blue Web. Conlee Fencing is a fictional company; figures, projects and reviews are sample content. Photography: Pexels.</span><span class="demo-s">Concept site: fictional company, sample content.</span></span>
<div class="brandsw" role="group" aria-label="Brand direction"><span>Brand</span><div class="brandsw-b">
<button type="button" data-brand-set="iron" aria-pressed="true" title="Iron &amp; Cedar"><i style="--c1:#17191B;--c2:#B4622D"></i><b>Iron &amp; Cedar</b></button>
<button type="button" data-brand-set="galv" aria-pressed="false" title="Galvanized &amp; Survey Orange"><i style="--c1:#26313A;--c2:#E0621B"></i><b>Galvanized</b></button>
<button type="button" data-brand-set="bronze" aria-pressed="false" title="Charcoal &amp; Bronze"><i style="--c1:#22211F;--c2:#8A6A42"></i><b>Bronze</b></button>
</div></div><button class="demo-x" type="button" aria-label="Hide this notice">{ico("close")}</button></div></div>'''
    util = f'''<div class="util"><div class="wrap"><div class="util-l"><nav class="div-sw" aria-label="Divisions"><a href="/residential/"{rc}>Residential</a><a href="/commercial/"{cc}>Commercial</a></nav>
<span class="util-hide">Family-owned in DFW since 1988</span></div>
<div class="util-r"><a class="util-hide util-rate" href="/reviews/"><span class="stars" aria-hidden="true">★★★★★</span>{CO["rating"]} · {CO["reviews"]}+ Google reviews</a>
<a class="util-hide" href="/financing/">Financing</a><a class="util-ph" href="tel:{CO["tel"]}">{ico("phone")}<span class="lbl">Call&nbsp;</span>{CO["phone"]}</a></div></div></div>'''
    hdr = f'''<header class="hdr"><div class="wrap hdr-in"><a class="brand" href="/" aria-label="Conlee Fencing home">{logo()}</a>
<nav class="nav" aria-label="Main"><ul>{"".join(lis)}</ul></nav>
<div class="hdr-cta"><a class="btn btn-ghost btn-sm" href="/design/">{ico("sliders")}Design your fence</a><a class="btn btn-primary btn-sm" href="/estimate/">Free estimate</a>
<a class="btn btn-ghost btn-sm hdr-ph" href="tel:{CO["tel"]}" aria-label="Call {CO["phone"]}">{ico("phone")}</a></div>
<button class="burger" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Open menu">{ico("menu")}</button></div></header>'''
    groups = ''.join(
        f'<details><summary>{label}{ico("chev")}</summary><ul>' + ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h, d, ic in items)
        + f'<li><a href="{href}">{label} overview</a></li></ul></details>' if items else f'<a class="dl" href="{href}">{label}{ico("chev-r")}</a>'
        for label, href, items, feat, title in TOP)
    drawer = f'''<div class="drawer" id="drawer" aria-hidden="true"><div class="drawer-bg" data-close></div>
<div class="drawer-p" role="dialog" aria-modal="true" aria-label="Menu"><div class="drawer-h"><a href="/" aria-label="Conlee Fencing home">{logo(h=32)}</a><button class="drawer-x" type="button" data-close aria-label="Close menu">{ico("close")}</button></div>
<div class="drawer-b">{groups}<a class="dl" href="/design/">Fence designer{ico("chev-r")}</a><a class="dl" href="/financing/">Financing{ico("chev-r")}</a></div>
<div class="drawer-f"><a class="btn btn-primary" href="/estimate/">Get a free estimate{ico("arrow")}</a><a class="btn btn-ghost" href="tel:{CO["tel"]}">{ico("phone")}{CO["phone"]}</a></div></div></div>'''
    return demo + util + hdr + drawer

def footer():
    col = lambda t, items: f'<div><h3>{t}</h3><ul>' + ''.join(f'<li><a href="{h}">{n}</a></li>' for n, h, *_ in items) + '</ul></div>'
    return f'''<footer class="ftr"><div class="wrap"><div class="ftr-top">
<div class="ftr-brand"><a href="/" aria-label="Conlee Fencing home">{logo(h=44)}</a><p>Residential and commercial fencing, gates and access control across Dallas–Fort Worth. Family-owned in Grand Prairie since 1988.</p>
<div class="ftr-c"><a href="tel:{CO["tel"]}">{ico("phone")}{CO["phone"]}</a><span>Commercial: <a href="tel:{CO["tel_c"]}" style="font-size:15px;display:inline">{CO["phone_c"]}</a></span>
<span>{CO["street"]}, {CO["city"]}, {CO["region"]} {CO["zip"]}</span><span>{CO["hours"]}</span></div></div>
{col("Residential", RES)}{col("Commercial", COM + [("Gates & automation", "/gates/")])}
{col("Company", [("About us", "/about/"), ("How we work", "/process/"), ("Warranty", "/warranty/"), ("Reviews", "/reviews/"), ("Project gallery", "/gallery/"), ("Financing", "/financing/"), ("Service areas", "/service-areas/"), ("Contact", "/contact/")])}
{col("Resources", RESOURCES + [("Fence designer", "/design/"), ("Free estimate", "/estimate/")])}
</div>
<div class="ftr-mid"><span>{ico("award")}AFA member · Certified Fence Contractor on staff</span><span>{ico("shield")}$2M general liability + workers’ comp on every employee</span><span>{ico("users")}22 in-house crews. Never subcontracted</span><span>{ico("check-c")}Straight Post Guarantee, 10 years</span></div>
<div class="ftr-bot"><span>© 2026 Conlee Fencing (concept). A Big Blue Web sample site. Not a real business.</span><nav aria-label="Legal"><a href="/privacy/">Privacy</a><a href="/service-areas/">Service areas</a><a href="/contact/">Contact</a></nav></div>
</div></footer>
<div class="mbar" aria-label="Quick actions"><a class="btn btn-ghost" href="tel:{CO["tel"]}">{ico("phone")}Call</a><a class="btn btn-primary" href="/estimate/">Free estimate{ico("arrow")}</a></div>'''

# ---------------------------------------------------------------- page shell
def schema_org():
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": SITE + "/#business",
        "name": "Conlee Fencing", "url": SITE + "/", "telephone": CO['tel'], "foundingDate": "1988",
        "image": SITE + "/assets/brand/og.jpg", "logo": SITE + "/assets/brand/logo-iron.svg",
        "address": {"@type": "PostalAddress", "streetAddress": CO['street'], "addressLocality": CO['city'], "addressRegion": "TX", "postalCode": CO['zip'], "addressCountry": "US"},
        "areaServed": [{"@type": "AdministrativeArea", "name": c + " County, TX"} for c in ["Dallas", "Tarrant", "Collin", "Denton", "Rockwall", "Ellis", "Johnson", "Parker", "Kaufman"]],
        "openingHours": ["Mo-Fr 07:00-18:00", "Sa 08:00-13:00"],
        "description": "Residential and commercial fence contractor serving Dallas-Fort Worth since 1988. Concept site with sample content.",
    }
