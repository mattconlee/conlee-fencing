"""Photo pipeline: raw JPEGs -> responsive WebP + manifest.

python3 tools/images.py RAW_DIR
Writes src/assets/img/<name>-<w>.webp for each width that is not larger than
the source, plus tools/_img.json {name: {w: [...], h_ratio, ...}}.
Also writes simulated "weathered" variants for the restain before/after.
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = sys.argv[1]
OUT = os.path.join(ROOT, 'src/assets/img')
os.makedirs(OUT, exist_ok=True)

HERO = {'horizontal-cedar-gate', 'estate-iron-gate', 'security-razor', 'sliding-gate', 'dallas-sunset'}
WIDTHS_HERO = [2400, 1280, 800]
WIDTHS = [1600, 960, 560]

def weather(im):
    """Grey the warm wood tones only: what bare cedar does after a few
    Texas summers. Grass, sky and concrete keep their colour."""
    a = np.asarray(im.convert('RGB')).astype(np.float32) / 255
    hsv = np.asarray(im.convert('HSV')).astype(np.float32) / 255
    h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
    wood = np.clip(1 - np.abs(h - 30) / 22, 0, 1) * np.clip((s - .18) / .25, 0, 1)
    wood = np.asarray(Image.fromarray((wood * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255
    grey = a.mean(axis=2, keepdims=True)
    silver = np.concatenate([grey * .97, grey * .98, grey * 1.0], axis=2) * .92 + .03
    m = wood[..., None] * .92
    out = a * (1 - m) + silver * m
    img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
    img = ImageEnhance.Contrast(img).enhance(.94)
    return img

manifest = {}
def emit(name, im):
    w0, h0 = im.size
    ws = WIDTHS_HERO if name in HERO else WIDTHS
    if h0 / w0 > 1.1:
        ws = [1100, 720, 480]   # portrait: cap the long edge
    done = []
    for w in ws:
        if w > w0 and done:
            continue
        w = min(w, w0)
        h = round(h0 * w / w0)
        im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=72 if w > 1000 else 76, method=6)
        done.append(w)
    manifest[name] = {'w': sorted(done), 'ratio': round(h0 / w0, 4)}

for f in sorted(os.listdir(RAW)):
    if not f.endswith('.jpg'):
        continue
    name = f[:-4]
    im = Image.open(os.path.join(RAW, f)).convert('RGB')
    emit(name, im)
    if name in ('horizontal-cedar-gate', 'cedar-yard'):
        emit(name + '-weathered', weather(im))
    print('ok', name, im.size)

json.dump(manifest, open(os.path.join(ROOT, 'tools/_img.json'), 'w'), indent=0)
