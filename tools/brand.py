"""Conlee Fencing brand generator.

Builds the post-and-rail mark and three wordmark lockups (one per brand
direction) as pure vector paths, so the logo never depends on a web font.
Outputs:
  src/assets/brand/*.svg         standalone logo files (brand kit)
  tools/_logo_symbols.json       <symbol> markup the page builder inlines
"""
import json, os, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, 'src/assets/fonts')
OUT = os.path.join(ROOT, 'src/assets/brand')
os.makedirs(OUT, exist_ok=True)

_cache = {}
def font_instance(file, axes):
    key = (file, tuple(sorted(axes.items())))
    if key in _cache:
        return _cache[key]
    path = os.path.join(FONTS, file)
    tt = TTFont(path)
    inst = instancer.instantiateVariableFont(tt, axes)
    buf = io.BytesIO(); inst.flavor = None; inst.save(buf)
    data = buf.getvalue()
    hbface = hb.Face(data); hbfont = hb.Font(hbface)
    inst = TTFont(io.BytesIO(data))
    _cache[key] = (inst, hbfont)
    return _cache[key]


def text_path(text, file, axes, cap_top, baseline, x0, tracking=0.0, target_width=None):
    """Return (svg path d, right edge x). Text is scaled so cap height spans
    cap_top..baseline. tracking is in em; target_width forces total width by
    solving for tracking."""
    tt, hbfont = font_instance(file, axes)
    upem = tt['head'].unitsPerEm
    cap = getattr(tt['OS/2'], 'sCapHeight', 0) or 0.7 * upem
    scale = (baseline - cap_top) / cap
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": False})
    infos, poss = buf.glyph_infos, buf.glyph_positions
    gs = tt.getGlyphSet(); order = tt.getGlyphOrder()

    def layout(track_units):
        x = 0; items = []
        for i, (inf, pos) in enumerate(zip(infos, poss)):
            items.append((order[inf.codepoint], x + pos.x_offset))
            x += pos.x_advance + (track_units if i < len(infos) - 1 else 0)
        return items, x

    # measure ink bounds to place first glyph's left side bearing at x0
    from fontTools.pens.boundsPen import BoundsPen
    def ink(items):
        xmin = None; xmax = None
        for name, gx in items:
            bp = BoundsPen(gs); gs[name].draw(bp)
            if bp.bounds:
                a, _, b, _ = bp.bounds
                xmin = gx + a if xmin is None else min(xmin, gx + a)
                xmax = gx + b if xmax is None else max(xmax, gx + b)
        return xmin, xmax

    track_units = tracking * upem
    items, _ = layout(track_units)
    if target_width is not None:
        n = len(infos) - 1
        base_items, _ = layout(0)
        a, b = ink(base_items)
        need = target_width / scale - (b - a)
        track_units = need / n if n else 0
        items, _ = layout(track_units)
    a, b = ink(items)
    pen = SVGPathPen(gs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.'))
    for name, gx in items:
        # font units -> svg: x' = x0 + (gx + x - a)*scale ; y' = baseline - y*scale
        t = TransformPen(pen, (scale, 0, 0, -scale, x0 + (gx - a) * scale, baseline))
        gs[name].draw(t)
    right = x0 + (b - a) * scale
    return pen.getCommands(), right


# ---------------- the mark ----------------
# 64-unit grid. A fence post with a pointed (gothic) cap and two ranch rails
# that read as a squared C. The 3-unit gap between post and rails shows the
# joint, like a shop drawing.
POST = "M15 10L22 3L29 10V61H15Z"
RAILS = "M3 15H12V25H3ZM32 15H61V25H32ZM3 39H12V49H3ZM32 39H61V49H32Z"
RAIL_T = RAIL_B = ""
MARK = POST + RAILS

THEMES = {
    # name: (word font, word axes, word tracking, sub font, sub axes, uppercase)
    'iron':   dict(word=('archivo.woff2', {'wght': 820, 'wdth': 112}, 0.02),
                   sub=('archivo.woff2', {'wght': 640, 'wdth': 125})),
    'galv':   dict(word=('archivo.woff2', {'wght': 900, 'wdth': 68}, 0.035),
                   sub=('archivo.woff2', {'wght': 720, 'wdth': 100})),
    'bronze': dict(word=('fraunces.woff2', {'wght': 560, 'opsz': 144}, 0.045),
                   sub=('archivo.woff2', {'wght': 560, 'wdth': 112})),
}

symbols = {}
for name, cfg in THEMES.items():
    wf, wa, wt = cfg['word']
    word_d, right = text_path('CONLEE', wf, wa, cap_top=15, baseline=36.5, x0=75, tracking=wt)
    width = right - 75
    sf, sa = cfg['sub']
    sub_d, sright = text_path('FENCING', sf, sa, cap_top=41.6, baseline=49, x0=75.6, target_width=width - 1.2)
    vb_w = round(max(right, sright) + 2, 2)
    sym = (f'<symbol id="logo-{name}" viewBox="0 0 {vb_w} 64">'
           f'<path d="{POST}" fill="var(--logo-post,currentColor)"/><path d="{RAILS}" fill="var(--logo-rail,currentColor)"/>'
           f'<path d="{word_d}" fill="var(--logo-word,currentColor)"/>'
           f'<path d="{sub_d}" fill="var(--logo-sub,currentColor)"/></symbol>')
    symbols['logo-' + name] = dict(markup=sym, w=vb_w)
    # standalone files: dark-on-light and light-on-dark
    palettes = {'iron': ('#17191B', '#B4622D', '#F2EEE6'),
                'galv': ('#26313A', '#E0621B', '#EEF0F0'),
                'bronze': ('#22211F', '#8A6A42', '#F6F1E7')}
    ink, acc, light = palettes[name]
    for variant, (pc, rc, wd) in {'': (ink, acc, ink), '-reverse': (light, acc, light), '-mono': (ink, ink, ink)}.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb_w} 64" width="{vb_w*4:.0f}" height="256">'
               f'<title>Conlee Fencing</title>'
               f'<path d="{POST}" fill="{pc}"/><path d="{RAILS}" fill="{rc}"/><path d="{word_d}" fill="{wd}"/><path d="{sub_d}" fill="{wd}"/></svg>')
        open(os.path.join(OUT, f'logo-{name}{variant}.svg'), 'w').write(svg)

symbols['mark'] = dict(markup=f'<symbol id="mark" viewBox="0 0 64 64"><path d="{POST}" fill="var(--logo-post,currentColor)"/><path d="{RAILS}" fill="var(--logo-rail,currentColor)"/></symbol>', w=64)

# favicon: limestone mark on a powder-coat tile, readable in light and dark tabs
fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
       '<rect width="64" height="64" rx="12" fill="#17191B"/>'
       f'<g transform="translate(5.6 6.4) scale(.825)"><path d="{POST}" fill="#F2EEE6"/>'
       f'<path d="{RAILS}" fill="#D07A3E"/></g></svg>')
open(os.path.join(OUT, 'favicon.svg'), 'w').write(fav)
open(os.path.join(OUT, 'mark.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="{POST}" fill="#17191B"/><path d="{RAILS}" fill="#B4622D"/></svg>')

json.dump(symbols, open(os.path.join(ROOT, 'tools/_logo_symbols.json'), 'w'))
print({k: v['w'] for k, v in symbols.items()})
