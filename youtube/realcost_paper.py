"""'Paper cut-out' look for The Real Cost Shorts (2026-11-29 style test vs the dark look; log: youtube/realcost_theme.csv).
Frames are drawn as usual on a flat paper colour; finish() lifts everything that was drawn into a cut-paper layer with a
soft drop shadow over a textured paper sheet."""
import random
from PIL import Image, ImageChops, ImageDraw, ImageFilter

PALETTE = dict(BG=(238, 228, 208), BG2=(238, 228, 208), WHITE=(44, 38, 34), GREY=(128, 116, 102), DIM=(112, 100, 88),
               ORANGE=(212, 70, 44), TAG=(56, 50, 46))
_TEX = {}


def texture(w, h):
    if (w, h) in _TEX: return _TEX[(w, h)]
    r = random.Random(42); img = Image.new('RGB', (w, h), PALETTE['BG']); d = ImageDraw.Draw(img)
    for _ in range(int(w * h / 900)):                                   # paper grain
        x, y = r.randrange(w), r.randrange(h); c = r.randint(-14, 10)
        d.point((x, y), fill=tuple(max(0, min(255, v + c)) for v in PALETTE['BG']))
    for _ in range(140):                                                # fibres
        x, y = r.randrange(w), r.randrange(h); L = r.randint(8, 26); dx = r.uniform(-1, 1) * L
        d.line([(x, y), (x + dx, y + r.uniform(-0.4, 0.4) * L)], fill=(222, 210, 186), width=1)
    v = Image.new('L', (w, h), 0); vd = ImageDraw.Draw(v)               # soft vignette
    vd.ellipse([-w * 0.25, -h * 0.15, w * 1.25, h * 1.15], fill=255); v = v.filter(ImageFilter.GaussianBlur(120))
    img = Image.composite(img, Image.new('RGB', (w, h), (214, 200, 172)), v)
    _TEX[(w, h)] = img
    return img


def flat(w, h): return Image.new('RGB', (w, h), PALETTE['BG'])


def finish(img):
    w, h = img.size
    m = ImageChops.difference(img, flat(w, h)).convert('L').point(lambda p: 255 if p > 10 else 0)
    sh = m.filter(ImageFilter.GaussianBlur(7)).point(lambda p: int(p * 0.42))
    out = texture(w, h).copy()
    out.paste((92, 72, 52), (7, 10), sh)                                # shadow under every cut-out piece
    out.paste(img, (0, 0), m)
    return out
