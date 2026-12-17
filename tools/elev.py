"""Small elevation drawings of fence styles (one 8-ft section between two posts).
Same drawing language as the on-page designer: real material colours, a grade line,
and a mono dimension mark. viewBox 0 0 320 170, grade at y=150, 6 ft = 110 px."""

W, G, FT = 320, 150, 110 / 6
WOOD, WOOD_D, WOOD_B = '#C8935F', '#8C5D35', '#B07C4C'
STEEL, BLACK, WHITE, WHITE_S = '#6A7176', '#202326', '#F6F5F1', '#B9B4AA'
L, R = 34, 286   # inner faces of the two posts

_CUR = {'ft': 6}
def _wrap(inner, label=None):
    ft = _CUR['ft']
    label = label or f'{ft} FT'
    top = G - ft * FT
    dim = (f'<g class="el-dim"><line x1="14" y1="{top:.1f}" x2="14" y2="{G}" stroke="currentColor" stroke-width=".8"/>'
           f'<line x1="10" y1="{top:.1f}" x2="18" y2="{top:.1f}" stroke="currentColor" stroke-width=".8"/>'
           f'<line x1="10" y1="{G}" x2="18" y2="{G}" stroke="currentColor" stroke-width=".8"/>'
           f'<text x="9" y="{(top+G)/2:.1f}" transform="rotate(-90 9 {(top+G)/2:.1f})" text-anchor="middle" font-family="Plex Mono,monospace" font-size="8.5" fill="currentColor">{label}</text></g>')
    ground = (f'<line x1="22" y1="{G}" x2="{W-6}" y2="{G}" stroke="currentColor" stroke-width="1.2"/>'
              + ''.join(f'<line x1="{x}" y1="{G}" x2="{x-5}" y2="{G+6}" stroke="currentColor" stroke-width=".7" opacity=".45"/>' for x in range(34, W - 6, 14)))
    return f'<svg class="elev" viewBox="0 0 {W} 170" aria-hidden="true">{inner}{ground}{dim}</svg>'

def posts(color=STEEL, top=None, w=8, cap=False):
    top = G - 6 * FT - 4 if top is None else top
    s = ''
    for x in (L - w, R):
        s += f'<rect x="{x}" y="{top:.1f}" width="{w}" height="{G-top:.1f}" fill="{color}"/>'
        if cap:
            s += f'<rect x="{x-2}" y="{top-4:.1f}" width="{w+4}" height="5" fill="{color}"/>'
    return s

def pickets(x0, x1, w, gap, top, fill=WOOD, stroke=WOOD_D, dog=True, op=1):
    s = ''
    x = x0
    while x + w <= x1 + .1:
        if dog:
            d = f'M{x:.1f} {top+3:.1f}L{x+2.5:.1f} {top:.1f}H{x+w-2.5:.1f}L{x+w:.1f} {top+3:.1f}V{G}H{x:.1f}Z'
            s += f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width=".5" opacity="{op}"/>'
        else:
            s += f'<rect x="{x:.1f}" y="{top:.1f}" width="{w}" height="{G-top:.1f}" fill="{fill}" stroke="{stroke}" stroke-width=".5" opacity="{op}"/>'
        x += w + gap
    return s

def rails(top, n=3, color=WOOD_B, h=4):
    ys = [top + 10 + i * ((G - top - 26) / (n - 1)) for i in range(n)]
    return ''.join(f'<rect x="{L}" y="{y:.1f}" width="{R-L}" height="{h}" fill="{color}"/>' for y in ys)

def style(key, ft=6):
    _CUR['ft'] = ft
    top = G - ft * FT
    if key == 'bob':
        return _wrap(posts(top=top + 2) + pickets(L, R, 13, 5, top, WOOD_B, WOOD_D, op=.9) + pickets(L + 9, R, 13, 5, top, WOOD, WOOD_D))
    if key == 'sbs':
        return _wrap(posts(top=top + 2) + pickets(L, R, 13.4, .6, top))
    if key == 'shadow':
        return _wrap(posts(top=top + 2) + rails(top) + pickets(L, R, 13, 13, top, WOOD_B, WOOD_D) + pickets(L + 13, R, 13, 13, top))
    if key == 'captrim':
        return _wrap(posts(top=top + 8) + pickets(L, R, 13, 5, top + 10, WOOD_B, WOOD_D, dog=False, op=.9)
                     + pickets(L + 9, R, 13, 5, top + 10, WOOD, WOOD_D, dog=False)
                     + f'<rect x="{L-8}" y="{top+2:.1f}" width="{R-L+16}" height="5" fill="{WOOD_D}"/><rect x="{L}" y="{top+7:.1f}" width="{R-L}" height="6" fill="{WOOD_B}"/>')
    if key == 'kick':
        return _wrap(posts(top=top + 2) + pickets(L, R, 13.4, .6, top) + f'<rect x="{L}" y="{G-12}" width="{R-L}" height="12" fill="#7A6A52"/>')
    if key in ('horiz', 'slat'):
        gap = 0.6 if key == 'horiz' else 4.5
        h = 9.2 if key == 'horiz' else 8
        s, y = '', top
        while y + h <= G + .1:
            s += f'<rect x="{L}" y="{y:.1f}" width="{R-L}" height="{h}" fill="{WOOD}" stroke="{WOOD_D}" stroke-width=".5"/>'
            y += h + gap
        mid = (L + R) / 2
        return _wrap(s + f'<rect x="{mid-3}" y="{top:.1f}" width="6" height="{G-top:.1f}" fill="{WOOD_D}" opacity=".55"/>' + posts(BLACK, top - 2))
    if key == 'steelframe':
        s, y = '', top + 6
        while y + 8 <= G - 6:
            s += f'<rect x="{L+6}" y="{y:.1f}" width="{R-L-12}" height="8" fill="#5B4636" stroke="#3E2F24" stroke-width=".5"/>'
            y += 10
        return _wrap(f'<rect x="{L}" y="{top:.1f}" width="{R-L}" height="{G-top:.1f}" fill="none" stroke="{BLACK}" stroke-width="6"/>' + s + posts(BLACK, top - 2))
    if key == 'mixed':
        band = top + 26
        s = pickets(L, R, 13.4, .6, band, dog=False)
        y = top
        while y + 6 <= band - 2:
            s += f'<rect x="{L}" y="{y:.1f}" width="{R-L}" height="6" fill="{WOOD_D}" opacity=".9"/>'
            y += 8.5
        return _wrap(s + posts(BLACK, top - 2))
    if key in ('orn-flat', 'orn-spear', 'puppy', 'alu', 'pool'):
        col = BLACK
        rt = top + (0 if key in ('orn-flat', 'alu', 'pool', 'puppy') else 10)
        s = f'<rect x="{L}" y="{rt:.1f}" width="{R-L}" height="3.2" fill="{col}"/><rect x="{L}" y="{rt+14:.1f}" width="{R-L}" height="3.2" fill="{col}"/><rect x="{L}" y="{G-12}" width="{R-L}" height="3.2" fill="{col}"/>'
        x = L + 6
        while x < R - 2:
            ptop = top if key == 'orn-spear' else rt
            s += f'<rect x="{x:.1f}" y="{ptop:.1f}" width="2.2" height="{G-6-ptop:.1f}" fill="{col}"/>'
            if key == 'orn-spear':
                s += f'<path d="M{x-1.8:.1f} {ptop+1:.1f}L{x+1.1:.1f} {ptop-6:.1f}L{x+4:.1f} {ptop+1:.1f}Z" fill="{col}"/>'
            if key == 'puppy':
                s += f'<rect x="{x+5.4:.1f}" y="{G-40:.1f}" width="1.8" height="34" fill="{col}"/>'
            x += 10.8
        if key == 'puppy':
            s += f'<rect x="{L}" y="{G-42:.1f}" width="{R-L}" height="2.6" fill="{col}"/>'
        return _wrap(s + posts(col, top - 3, 7, cap=True), f'{ft} FT')
    if key == 'estate':
        s = ''
        x = L + 6
        while x < R - 2:
            t = (x - L) / (R - L)
            ptop = top - 14 * (1 - (2 * t - 1) ** 2)
            s += f'<rect x="{x:.1f}" y="{ptop:.1f}" width="2.4" height="{G-6-ptop:.1f}" fill="{BLACK}"/><circle cx="{x+1.2:.1f}" cy="{ptop-2:.1f}" r="2.6" fill="{BLACK}"/>'
            x += 10.8
        s += f'<path d="M{L} {top+14:.1f}Q{(L+R)/2} {top-14:.1f} {R} {top+14:.1f}" fill="none" stroke="{BLACK}" stroke-width="3"/>'
        s += f'<rect x="{L}" y="{top+26:.1f}" width="{R-L}" height="3" fill="{BLACK}"/><rect x="{L}" y="{G-12}" width="{R-L}" height="3" fill="{BLACK}"/>'
        for cx in range(int(L) + 18, int(R) - 10, 36):
            s += f'<circle cx="{cx}" cy="{top+50:.1f}" r="7" fill="none" stroke="{BLACK}" stroke-width="1.6"/>'
        return _wrap(s + posts(BLACK, top - 14, 9, cap=True), f'{ft} FT')
    if key in ('vinyl', 'vinyl-semi'):
        lat = key == 'vinyl-semi'
        ptop = top + (24 if lat else 0)
        s = f'<rect x="{L}" y="{ptop:.1f}" width="{R-L}" height="{G-ptop:.1f}" fill="{WHITE}" stroke="{WHITE_S}"/>'
        s += ''.join(f'<line x1="{x}" y1="{ptop+6:.1f}" x2="{x}" y2="{G-6}" stroke="{WHITE_S}" stroke-width=".5"/>' for x in range(int(L) + 18, int(R), 18))
        s += f'<rect x="{L}" y="{ptop:.1f}" width="{R-L}" height="6" fill="{WHITE}" stroke="{WHITE_S}"/><rect x="{L}" y="{G-6}" width="{R-L}" height="6" fill="{WHITE}" stroke="{WHITE_S}"/>'
        if lat:
            s += f'<rect x="{L}" y="{top:.1f}" width="{R-L}" height="24" fill="none" stroke="{WHITE_S}"/>'
            for i in range(-6, 30):
                x = L + i * 9
                s += f'<line x1="{x}" y1="{top+24:.1f}" x2="{x+24}" y2="{top:.1f}" stroke="{WHITE_S}" stroke-width="1.4"/><line x1="{x}" y1="{top:.1f}" x2="{x+24}" y2="{top+24:.1f}" stroke="{WHITE_S}" stroke-width="1.4"/>'
            s = f'<clipPath id="vc"><rect x="{L}" y="{top:.1f}" width="{R-L}" height="{G-top:.1f}"/></clipPath><g clip-path="url(#vc)">{s}</g>'
        return _wrap(s + posts(WHITE, top - 4, 10, cap=True).replace('/>', f' stroke="{WHITE_S}"/>'))
    if key == 'vinyl-picket':
        s = f'<rect x="{L}" y="{top+14:.1f}" width="{R-L}" height="5" fill="{WHITE}" stroke="{WHITE_S}"/><rect x="{L}" y="{G-24}" width="{R-L}" height="5" fill="{WHITE}" stroke="{WHITE_S}"/>'
        x = L + 4
        while x + 9 < R:
            s += f'<path d="M{x} {top+6:.1f}L{x+4.5} {top:.1f}L{x+9} {top+6:.1f}V{G-4}H{x}Z" fill="{WHITE}" stroke="{WHITE_S}" stroke-width=".7"/>'
            x += 17
        return _wrap(s + posts(WHITE, top - 4, 10, cap=True).replace('/>', f' stroke="{WHITE_S}"/>'), f'{ft} FT')
    if key == 'ranch':
        s = ''.join(f'<rect x="{L}" y="{top + i*30:.1f}" width="{R-L}" height="8" fill="{WHITE}" stroke="{WHITE_S}"/>' for i in range(3))
        return _wrap(s + posts(WHITE, top - 4, 10, cap=True).replace('/>', f' stroke="{WHITE_S}"/>'), f'{ft} FT')
    if key in ('chain', 'chain-black', 'chain-slat'):
        c = '#9AA1A6' if key == 'chain' else '#2A2D30'
        pid = 'cl' + key
        s = (f'<defs><pattern id="{pid}" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M0 4.5L4.5 0L9 4.5L4.5 9Z" fill="none" stroke="{c}" stroke-width=".9"/></pattern></defs>'
             f'<rect x="{L}" y="{top+2:.1f}" width="{R-L}" height="{G-top-2:.1f}" fill="url(#{pid})"/>')
        if key == 'chain-slat':
            s += ''.join(f'<rect x="{x}" y="{top+3:.1f}" width="5" height="{G-top-3:.1f}" fill="#33483A" opacity=".92"/>' for x in range(int(L) + 2, int(R) - 3, 7))
        s += f'<rect x="{L-4}" y="{top-1:.1f}" width="{R-L+8}" height="3.5" fill="{c}"/>'
        return _wrap(s + posts(c, top - 4, 6), f'{ft} FT')
    raise KeyError(key)
