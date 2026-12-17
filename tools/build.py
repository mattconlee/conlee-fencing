"""Build the Conlee Fencing concept site into dist/.

python3 tools/build.py
Pages are written at clean folder URLs (residential/cedar/index.html). Links are
authored root-relative and rewritten to relative paths so the site works from any
folder. Each page inlines only the SVG symbols it uses.
"""
import os, re, json, shutil, hashlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import esc, SITE

ROOT = kit.ROOT
SRC, DIST = os.path.join(ROOT, 'src'), os.path.join(ROOT, 'dist')

import pages_home, pages_res, pages_com, pages_tools, pages_co, pages_resources
PAGES = []
for m in (pages_home, pages_res, pages_com, pages_tools, pages_co, pages_resources):
    PAGES += m.pages()

def h(path):
    return hashlib.sha1(open(path, 'rb').read()).hexdigest()[:10]

# ---- assets
if os.path.exists(DIST):
    shutil.rmtree(DIST)
shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(DIST, 'assets'))
for extra in ('forms', ):
    if os.path.exists(os.path.join(SRC, extra)):
        shutil.copytree(os.path.join(SRC, extra), os.path.join(DIST, extra))
for f in ('.htaccess', 'robots.txt'):
    if os.path.exists(os.path.join(SRC, f)):
        shutil.copy(os.path.join(SRC, f), os.path.join(DIST, f))
VCSS = h(os.path.join(SRC, 'assets/css/site.css'))
VJS = h(os.path.join(SRC, 'assets/js/site.js'))

HEAD_JS = ("(function(d){var e=d.documentElement;e.className+=' js';try{var b=localStorage.getItem('cf-brand');"
           "if(b==='galv'||b==='bronze')e.setAttribute('data-brand',b);if(sessionStorage.getItem('cf-demo')==='0')e.className+=' demo-off'}catch(x){}})(document)")

SYM_RE = re.compile(r'href="#(i-[a-z0-9-]+|logo-[a-z]+|mark)"')

def relativize(html, depth):
    pre = '../' * depth
    def fix(url):
        if url.startswith('//') or not url.startswith('/'):
            return url
        u = url[1:]
        return (pre + u) if (pre + u) else './'
    html = re.sub(r'\b(href|src|action|poster|data-src|data-href|data-img)="(/[^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', html)
    def fix_set(m):
        parts = [p.strip() for p in m.group(2).split(',')]
        out = []
        for p in parts:
            bits = p.split(' ', 1)
            bits[0] = fix(bits[0])
            out.append(' '.join(bits))
        return f'{m.group(1)}="{", ".join(out)}"'
    html = re.sub(r'\b(srcset|data-srcset)="([^"]*)"', fix_set, html)
    return html

def shell(p):
    path = p['path']
    url = SITE + '/' + path
    title = p['title']
    desc = p['desc']
    og = kit.img_url(p.get('og', 'horizontal-cedar-gate'), 1280) if p.get('og') else '/assets/brand/og.jpg'
    schema = [kit.schema_org()] if path == '' else []
    crumbs = p.get('crumbs')
    if crumbs:
        schema.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + (hh or '/' + path)} for i, (t, hh) in enumerate(crumbs)]})
    if p.get('faq'):
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in p['faq']]})
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    body = kit.header(path) + f'<main id="main">{p["body"]}</main>' + kit.footer()
    if path in ('estimate/', 'commercial/bid/'):
        body = re.sub(r'<div class="mbar".*?</div>', '', body, flags=re.S)
    used = set(SYM_RE.findall(body)) | {'i-check-c', 'i-info', 'i-arrow'}
    syms = kit.icon_symbols({u[2:] for u in used if u.startswith('i-')})
    syms += ''.join(kit.LOGOS[k]['markup'] for k in ('logo-iron', 'logo-galv', 'logo-bronze', 'mark') if k in used)
    extra_head = p.get('head', '')
    doc = f'''<!DOCTYPE html>
<html lang="en" data-brand="iron">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="theme-color" content="#17191B">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Conlee Fencing">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VCSS}">
<script>{HEAD_JS}</script>
{ld}{extra_head}
</head>
<body{(' class="' + p['cls'] + '"') if p.get('cls') else ''}>
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{syms}</svg>
<a class="skip" href="#main">Skip to content</a>
{body}
<script src="/assets/js/site.js?v={VJS}" defer></script>
</body>
</html>
'''
    if path.endswith('.html'):
        return doc  # 404 is served at any URL depth: keep root-relative links
    depth = path.count('/') if path else 0
    return relativize(doc, depth)

seen = set()
for p in PAGES:
    path = p['path']
    assert path not in seen, path
    seen.add(path)
    if path.endswith('.html'):
        out = os.path.join(DIST, path)
        p_depth_path = path
    else:
        out = os.path.join(DIST, path, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = shell(p)
    if path.endswith('.html'):
        # 404 is served at any depth: keep it root-relative
        doc = doc  # relativize() already ran with depth 0
    open(out, 'w').write(doc)

# ---- link check (internal)
missing = []
for dp, dn, fn in os.walk(DIST):
    for f in fn:
        if not f.endswith('.html'):
            continue
        fp = os.path.join(dp, f)
        s = open(fp).read()
        for m in re.finditer(r'\b(?:href|src)="([^"#?]+)', s):
            u = m.group(1)
            if re.match(r'^(https?:|tel:|mailto:|data:|sms:)', u):
                continue
            tgt = os.path.normpath(os.path.join(DIST, u.lstrip('/')) if u.startswith('/') else os.path.join(dp, u))
            if u.endswith('/') or os.path.isdir(tgt):
                tgt = os.path.join(tgt, 'index.html')
            if not os.path.exists(tgt):
                missing.append((os.path.relpath(fp, DIST), u))
print(f'{len(PAGES)} pages built')
if missing:
    print('MISSING LINKS:')
    for a, b in sorted(set(missing))[:80]:
        print('  ', a, '->', b)
