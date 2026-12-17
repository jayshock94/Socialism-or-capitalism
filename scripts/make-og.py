"""Makes the share pictures (public/og*.png) and the favicons (public/favicon*.svg) for Jay's Bord and its projects,
in the Deed design system: slate, the category colours, Atkinson Hyperlegible Next, and the marked wordmark.
Run:  python3 scripts/make-og.py   (needs: pip install pillow fonttools brotli)"""
from io import BytesIO
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent.parent
woff2 = root / "public/deed/fonts/atkinson-hyperlegible-next-latin-wght-normal.woff2"

# Deed light-theme values (from src/styles/deed-tokens.css)
PAGE, SURFACE, LINE, TEXT, TEXT2, MARK, ON_MARK = "#f2f5f9", "#ffffff", "#d3d9e4", "#111928", "#495770", "#fde047", "#111928"
PRIV, PUB, PAYS, PRIV_TEXT, PUB_TEXT = "#9a4a12", "#0e7490", "#5b6780", "#8a3f0c", "#0b6178"

tt = TTFont(str(woff2))
tt.flavor = None
buf = BytesIO()
tt.save(buf)
raw = buf.getvalue()

def font(weight, size):
    f = ImageFont.truetype(BytesIO(raw), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f

im = Image.new("RGB", (1200, 630), PAGE)
d = ImageDraw.Draw(im)
d.rounded_rectangle((50, 50, 1150, 580), 12, fill=SURFACE, outline=LINE, width=2)

# The marked wordmark: the name on a strip of highlighter.
wm = font(800, 44)
w = d.textlength("Who Owns It?", font=wm)
d.rounded_rectangle((90, 92, 90 + w + 28, 152), 4, fill=MARK)
d.text((104, 98), "Who Owns It?", font=wm, fill=ON_MARK)

d.text((95, 210), "Socialism or capitalism?", font=font(800, 72), fill=TEXT)
d.text((95, 295), "Start with who owns it.", font=font(800, 72), fill=TEXT)

# The ownership scale, with Deed's colours and shapes: solid = capitalism, ring = socialism,
# half = mixed, square = government pays or provides.
x0, x1, y = 95, 1105, 465
for i in range(4):
    x = x0 + (x1 - x0) * i / 3
    d.line((x, y - 30, x, y + 30), fill=LINE, width=3)
def mark(x, kind):
    r = 13
    if kind == "cap":
        d.ellipse((x - r, y - r, x + r, y + r), fill=PRIV)
    elif kind == "soc":
        d.ellipse((x - r, y - r, x + r, y + r), fill=SURFACE, outline=PUB, width=5)
    elif kind == "mix":
        d.pieslice((x - r, y - r, x + r, y + r), 90, 270, fill=PRIV)
        d.pieslice((x - r, y - r, x + r, y + r), 270, 90, fill=PUB)
    else:
        d.rectangle((x - 11, y - 11, x + 11, y + 11), fill=PAYS)
for pos, kind in ((3, "cap"), (6, "cap"), (22, "mix"), (32, "wel"), (42, "wel"), (54, "wel"), (68, "soc"), (79, "wel"), (88, "soc"), (94, "soc")):
    mark(x0 + (x1 - x0) * pos / 100, kind)
f = font(600, 26)
d.text((x0, 515), "Private", font=f, fill=PRIV_TEXT)
d.text((600 - d.textlength("In between", font=f) / 2, 515), "In between", font=f, fill=TEXT2)
d.text((x1 - d.textlength("Public", font=f), 515), "Public", font=f, fill=PUB_TEXT)

im.save(root / "public/og.png")


def card(name, line1, line2, out):
    """A share picture for the other two front pages: marked wordmark, two-line headline, room for a drawing."""
    im2 = Image.new("RGB", (1200, 630), PAGE)
    d2 = ImageDraw.Draw(im2)
    d2.rounded_rectangle((50, 50, 1150, 580), 12, fill=SURFACE, outline=LINE, width=2)
    w2 = d2.textlength(name, font=wm)
    d2.rounded_rectangle((90, 92, 90 + w2 + 28, 152), 4, fill=MARK)
    d2.text((104, 98), name, font=wm, fill=ON_MARK)
    d2.text((95, 210), line1, font=font(800, 72), fill=TEXT)
    d2.text((95, 295), line2, font=font(800, 72), fill=TEXT)
    return im2, d2

# Who Gets What?: 100 squares, 84 of them filled (84 cents on the dollar), in two rows of 50.
im2, d2 = card("Who Gets What?", "Who gets what?", "It depends how you count.", "og-who-gets-what.png")
sq, gap = 16, 4
for i in range(100):
    r, c = divmod(i, 50)
    x, y2 = 95 + c * (sq + gap), 440 + r * (sq + gap)
    if i < 84:
        d2.rounded_rectangle((x, y2, x + sq, y2 + sq), 2, fill=TEXT)
    else:
        d2.rounded_rectangle((x, y2, x + sq, y2 + sq), 2, fill=SURFACE, outline=LINE, width=2)
d2.text((95, 505), "84 cents on the dollar. Or 82. Or 92.", font=font(600, 26), fill=TEXT2)
im2.save(root / "public/og-who-gets-what.png")

# Jay's Bord: two cards side by side.
im3, d3 = card("Jay's Bord", "Small sites about", "big arguments.", "og-bord.png")
for k, label in enumerate(("Who Owns It?", "Who Gets What?")):
    x = 95 + k * 330
    d3.rounded_rectangle((x, 430, x + 300, 530), 10, fill=PAGE, outline=LINE, width=2)
    d3.text((x + 24, 462), label, font=font(700, 30), fill=TEXT)
im3.save(root / "public/og-bord.png")

def favicon(letter, name):
    (root / f"public/{name}").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="{MARK}"/>'
        f'<text x="16" y="23" text-anchor="middle" font-family="Atkinson Hyperlegible Next, Arial, sans-serif" font-weight="800" font-size="20" fill="{ON_MARK}">{letter}</text></svg>\n'
    )
favicon("J", "favicon-bord.svg")
favicon("$", "favicon-who-gets-what.svg")

# Favicon: the letter W on highlighter, on the yellow highlighter.
(root / "public/favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="{MARK}"/>'
    f'<text x="16" y="23" text-anchor="middle" font-family="Atkinson Hyperlegible Next, Arial, sans-serif" font-weight="800" font-size="20" fill="{ON_MARK}">W</text></svg>\n'
)
print("wrote the share pictures and favicons")
