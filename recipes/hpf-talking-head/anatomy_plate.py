"""Anatomy highlight frames on black (revision notes 12/2026: accurate plate, ONE accent colour, muscles not being talked about
dimmed to low contrast, no glow / neon / hologram / flying lines, labels static next to the muscle).

The picture is a public-domain anatomical plate (Gray's Anatomy 1918, Bouglé 1899 via Wikimedia Commons). Its paper background
is flood-filled away from the borders, the figure is turned to a dim grey drawing, and only the named muscle regions
(hand-traced polygons on the plate, feathered) are shown in the accent colour with the plate's own line work kept.

usage: anatomy_plate.py <spec.json> <out dir>
spec = {"plate": "Gray409.png", "crop": [x0, y0, x1, y1], "width": 1000, "cy": 900,
        "regions": {"name": {"poly": [[x, y], ...], "label": "Cơ trám", "at": [x, y]}},   # plate pixel coordinates
        "states": {"plain": [], "hot": ["trap_mid", "rhomboid"]},                      # one PNG per state
        "open_sides": "tlr",     # crop borders that lie on paper (flood-filled); the others cut the body and fade out
        "caption": "Nhìn từ phía sau"}                                                   # optional small line
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 1080, 1920
ACCENT = (232, 64, 52)
FD = os.environ.get("HPF_FONTS", os.path.expanduser("~/.fonts")).replace("\\", "/").rstrip("/") + "/"
F_LAB = ImageFont.truetype(FD + "BeVietnamPro-SemiBold.ttf", 50)
F_CAP = ImageFont.truetype(FD + "BeVietnamPro-SemiBold.ttf", 34)
F_CR = ImageFont.truetype(FD + "BeVietnamPro-SemiBold.ttf", 24)


def figure_mask(im, sides="tblr", fade=110):
    """alpha of the figure: paper background flood-filled from the given borders (interior white fascia stays); borders
    where the crop cuts through the body fade softly into the black instead of ending in a hard box edge"""
    g = im.convert("L")
    m = g.point(lambda v: 255 if v > 228 else 0)          # candidate paper
    seed = Image.new("L", m.size, 0)
    work = m.copy()
    w, h = m.size
    seeds = [(x, 0) for x in range(0, w, 7) if "t" in sides] + [(x, h - 1) for x in range(0, w, 7) if "b" in sides] + \
            [(0, y) for y in range(0, h, 7) if "l" in sides] + [(w - 1, y) for y in range(0, h, 7) if "r" in sides]
    for x, y in seeds:
        if work.getpixel((x, y)) == 255:
            ImageDraw.floodfill(work, (x, y), 128)
    bg = work.point(lambda v: 255 if v == 128 else 0)
    a = ImageChops.invert(bg).filter(ImageFilter.GaussianBlur(1.2))
    g = Image.new("L", (w, h), 255)
    gd = ImageDraw.Draw(g)
    for i in range(fade):
        v = int(255 * (i / fade) ** 1.5)
        if "b" not in sides: gd.line((0, h - 1 - i, w, h - 1 - i), fill=v)
        if "t" not in sides: gd.line((0, i, w, i), fill=v)
    g2 = Image.new("L", (w, h), 255); gd2 = ImageDraw.Draw(g2)
    for i in range(fade):
        v = int(255 * (i / fade) ** 1.5)
        if "l" not in sides: gd2.line((i, 0, i, h), fill=v)
        if "r" not in sides: gd2.line((w - 1 - i, 0, w - 1 - i, h), fill=v)
    return ImageChops.multiply(a, ImageChops.multiply(g, g2))


def render(spec, out):
    os.makedirs(out, exist_ok=True)
    src = Image.open(spec["plate"]).convert("RGB")
    x0, y0, x1, y1 = spec["crop"]
    s = spec.get("width", 1000) / (x1 - x0)
    pl = src.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * s), int((y1 - y0) * s)), Image.LANCZOS)
    alpha = figure_mask(pl, spec.get("open_sides", "tblr"))
    lum = pl.convert("L")
    dim = lum.point(lambda v: int(38 + 0.42 * v))           # low-contrast grey drawing
    hot = Image.merge("RGB", [lum.point(lambda v, c=c: min(255, int(c * (0.30 + 0.85 * v / 255)))) for c in ACCENT])
    ox, oy = (W - pl.width) // 2, int(spec.get("cy", 900) - pl.height / 2)
    P = lambda x, y: ((x - x0) * s, (y - y0) * s)
    for state, names in spec["states"].items():
        m = Image.new("L", pl.size, 0)
        d = ImageDraw.Draw(m)
        for n in names:
            d.polygon([P(*p) for p in spec["regions"][n]["poly"]], fill=255)
        m = ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(5)), alpha)
        fig = Image.composite(hot, dim.convert("RGB"), m)
        c = Image.new("RGB", (W, H), (0, 0, 0))
        c.paste(fig, (ox, oy), alpha)
        dd = ImageDraw.Draw(c)
        for n in names:
            r = spec["regions"][n]
            if not r.get("label"):
                continue
            lx, ly = P(*r["at"])
            lx, ly = lx + ox, ly + oy
            tw = dd.textlength(r["label"], font=F_LAB)
            lx = min(max(lx, 40 + tw / 2), W - 40 - tw / 2)
            dd.text((lx - tw / 2 + 2, ly + 3), r["label"], font=F_LAB, fill=(0, 0, 0))
            dd.text((lx - tw / 2, ly), r["label"], font=F_LAB, fill=(255, 255, 255))
        if spec.get("caption"):
            tw = dd.textlength(spec["caption"], font=F_CAP)
            dd.text(((W - tw) / 2, oy + pl.height + 30), spec["caption"], font=F_CAP, fill=(150, 150, 150))
        if spec.get("credit"):
            tw = dd.textlength(spec["credit"], font=F_CR)
            dd.text((W - tw - 40, H - 330), spec["credit"], font=F_CR, fill=(90, 90, 90))
        c.save(f"{out}/{spec['name']}_{state}.png")


if __name__ == "__main__":
    sp = json.load(open(sys.argv[1]))
    for one in (sp if isinstance(sp, list) else [sp]):
        render(one, sys.argv[2])
