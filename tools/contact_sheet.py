"""Contact sheet: python3 contact_sheet.py OUT.png img1 img2 ... (labels = file stem)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont

out, files = sys.argv[1], sys.argv[2:]
cols, tw, th = 6, 300, 200
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * tw, rows * (th + 22)), 'white')
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
except Exception:
    font = ImageFont.load_default()
for i, f in enumerate(files):
    try:
        im = Image.open(f).convert('RGB')
    except Exception:
        continue
    w, h = im.size
    label = f"{os.path.splitext(os.path.basename(f))[0]}  {w}x{h}"
    im.thumbnail((tw - 6, th - 6))
    x, y = (i % cols) * tw, (i // cols) * (th + 22)
    sheet.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2))
    d.text((x + 6, y + th + 2), label, fill='black', font=font)
sheet.save(out)
