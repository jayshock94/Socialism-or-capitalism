"""Makes public/og.png, the picture shown when the site is shared.
Run:  python3 scripts/make-og.py   (needs Pillow: pip install pillow)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent.parent
fonts = root / "node_modules/@fontsource/overpass/files"

def font(weight, size):
    for ext in ("ttf", "woff"):
        hits = sorted(fonts.glob(f"overpass-latin-{weight}-normal.{ext}"))
        if hits:
            try:
                return ImageFont.truetype(str(hits[0]), size)
            except OSError:
                pass
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf", size)
    except OSError:
        return ImageFont.load_default()

SEA, BG, INK, PRI, PUB, WEL, LINE = "#bfe3ee", "#fbfbf2", "#13242e", "#a8551b", "#0f6f86", "#5d6973", "#d9d9cc"
im = Image.new("RGB", (1200, 630), SEA)
d = ImageDraw.Draw(im)
d.rounded_rectangle((50, 50, 1150, 580), 28, fill=BG)
d.pieslice((95, 95, 165, 165), 90, 270, fill=PRI)
d.pieslice((95, 95, 165, 165), 270, 90, fill=PUB)
d.text((185, 104), "Who Owns It?", font=font(800, 48), fill=INK)
d.text((95, 215), "Socialism or capitalism?", font=font(800, 76), fill=INK)
d.text((95, 305), "Start with who owns it.", font=font(800, 76), fill=INK)
x0, x1, y = 95, 1105, 470
for i in range(4):
    x = x0 + (x1 - x0) * i / 3
    d.line((x, y - 34, x, y + 34), fill=LINE, width=3)
for pos, col in ((4, PRI), (7, PRI), (22, INK), (42, WEL), (54, WEL), (68, PUB), (84, WEL), (88, PUB), (94, PUB)):
    x = x0 + (x1 - x0) * pos / 100
    d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=col)
f = font(800, 26)
d.text((x0, 520), "Private", font=f, fill=PRI)
d.text((600 - d.textlength("In between", font=f) / 2, 520), "In between", font=f, fill=WEL)
d.text((x1 - d.textlength("Public", font=f), 520), "Public", font=f, fill=PUB)
im.save(root / "public/og.png", optimize=True)
print("wrote public/og.png")
