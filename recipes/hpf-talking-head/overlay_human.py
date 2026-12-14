"""HPF talking head, "edited by a person" look (owner, Dec 2026: the old look read as AI-edited).
One font (Be Vietnam Pro), white + one gold accent, nothing bounces, no SFX, no pinned section headers.
  * TITLE: a two-line hook title over the first seconds, straight in (short fade), soft dark band behind
  * phrase captions: 2-6 words shown whole while they are said, key phrases in gold (KEY)
  * NOTES: a few small plain-language labels (what an exercise is FOR, not its English name first)
  * SAFETY / CTA: small channel lines near the end, over the picture (never a black end card)
  * WATERMARK: faint logo top-right
Reads the reel's plan.py (timeline) and beats.py. usage: --events | --still t1,t2 out.jpg [bg] | --frames"""
import json, os, sys, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.getcwd())
from plan import *            # noqa: F401,F403  timeline(), to_edit(), SOURCES / TX
import plan as _plan
from beats import *           # noqa: F401,F403

W, H = 1080, 1920
FD = os.environ.get("HPF_FONTS", os.path.expanduser("~/.fonts")).replace("\\", "/").rstrip("/") + "/"
N = lambda s: unicodedata.normalize("NFC", s)
WHITE = (255, 255, 255, 255)
GOLD = (247, 196, 64, 255)
WORD_LAG = 0.08
G = globals().get


def font(size, heavy=True):
    return ImageFont.truetype(FD + ("BeVietnamPro-ExtraBold.ttf" if heavy else "BeVietnamPro-SemiBold.ttf"), size)


F_CAP = font(G("CAP_SIZE", 56))
F_NOTE = font(44, heavy=False)
F_SMALL = font(36, heavy=False)
F_CTA = font(50)
CAP_Y = G("CAP_Y", 1470)
_cache = {}


def shadowed(parts, f, pad=24, shadow=(0, 0, 0, 170)):
    """parts = [(text, colour)] on one line; soft shadow, no glow, no stroke"""
    parts = [(N(t), c) for t, c in parts]
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    widths = [d0.textlength(t, font=f) for t, _ in parts]
    asc, desc = f.getmetrics()
    w, h = int(sum(widths)) + pad * 2, asc + desc + pad * 2
    im = Image.new("RGBA", (w, h))
    sh = Image.new("RGBA", (w, h))
    ds, d = ImageDraw.Draw(sh), ImageDraw.Draw(im)
    x = pad
    for (t, c), tw in zip(parts, widths):
        ds.text((x, pad + 3), t, font=f, fill=shadow)
        d.text((x, pad), t, font=f, fill=c)
        x += tw
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    sh.alpha_composite(im)
    return sh


def pill(txt, f, fill=(0, 0, 0, 150), col=WHITE, padx=26, pady=14, maxw=W - 80):
    """rounded dark label (NO_BOX: plain text with the soft caption shadow, no box); a line too wide for the frame wraps onto two lines (the font has no arrow glyph: use – or :)"""
    txt = N(txt.replace("→", "–"))
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    lines = [txt]
    if d0.textlength(txt, font=f) + padx * 2 > maxw:
        ws = txt.split()
        best = min(range(1, len(ws)), key=lambda k: max(d0.textlength(" ".join(ws[:k]), font=f), d0.textlength(" ".join(ws[k:]), font=f)))
        lines = [" ".join(ws[:best]), " ".join(ws[best:])]
    if G("NO_BOX"):
        ims = [shadowed([(l_, col)], f, pad=16) for l_ in lines]
        im = Image.new("RGBA", (max(i.width for i in ims), sum(i.height for i in ims) - 16 * (len(ims) - 1)))
        y = 0
        for i in ims:
            im.alpha_composite(i, ((im.width - i.width) // 2, y)); y += i.height - 16
        return im
    asc, desc = f.getmetrics(); lh = asc + desc
    wmax = max(d0.textlength(l_, font=f) for l_ in lines)
    im = Image.new("RGBA", (int(wmax) + padx * 2, lh * len(lines) + pady * 2))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 18, fill=fill)
    for i, l_ in enumerate(lines):
        d.text(((im.width - d0.textlength(l_, font=f)) / 2, pady + i * lh), l_, font=f, fill=col)
    return im


def paste(c, im, cx, cy, a=1.0):
    if a <= 0:
        return
    if a < 1:
        im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    x = int(min(max(cx - im.width / 2, 0), W - im.width)); y = int(cy - im.height / 2)
    c.alpha_composite(im, (x, y))


def fade(t, t0, t1, d=0.12):
    if t < t0 or t >= t1:
        return 0.0
    return min(1.0, (t - t0) / d, (t1 - t) / d)


def load_words():
    d = []
    for off, _src, tx, _vad in getattr(_plan, "SOURCES", [(0, None, G("TX"), None)]):
        for seg in json.load(open(tx)):
            d.append([{**w, "s": w["s"] + off, "e": w["e"] + off} for w in seg["words"]])
    tl, total = timeline()
    out, seen = [], set()
    for a, b, es, n, z, pi in tl:
        for seg in d:
            for w in seg:
                if w["e"] > a + 0.1 and w["s"] < b - 0.05 and (w["s"], w["w"]) not in seen:
                    seen.add((w["s"], w["w"]))
                    txt = w["w"].strip(",.?")
                    txt = G("FIX_AT", {}).get(round(w["s"], 2), G("FIX", {}).get(txt, txt))
                    if txt:
                        out.append([es + max(0, w["s"] + WORD_LAG - a), es + (min(w["e"] + WORD_LAG, b) - a), txt.lower(), pi])
    return out, total


WORDS, TOTAL = load_words()
END = TOTAL / 30 + G("TAIL", 0.6)


BREAK_BEFORE = {"thì", "là", "và", "mà", "của", "để", "cho", "với", "nhưng", "khi", "nên", "như", "bởi", "do", "vì", "hay",
                "nó", "mọi", "chúng", "bằng", "trong", "ngay", "khiến", "giúp", "dành", "đấy", "tuy", "còn", "hoặc", "mỗi", "cũng"}
BREAK_AFTER = {"này", "đó", "thôi", "ra", "hơn", "rồi", "nhé", "sau", "trước", "người", "mình", "ta", "được", "lại", "nhiều"}


def phrases():
    """group words the way a person would type subtitles: short phrases, broken at pauses and at piece changes"""
    out, cur = [], []
    lim = G("CAP_CHARS", 28)
    for w in WORDS:
        if cur and (w[0] - cur[-1][1] > 0.32 or w[3] != cur[-1][3]):
            out.append(cur); cur = []
        elif cur and (len(cur) >= 7 or len(" ".join(x[2] for x in cur + [w])) > lim):
            # too long: split where the speaker paused most (a gap inside a Vietnamese compound is tiny)
            seq = cur + [w]
            def score(j):          # split before seq[j]
                sc = seq[j][0] - seq[j - 1][1]
                sc += 1.0 if seq[j][2] in BREAK_BEFORE else 0
                sc += 0.8 if seq[j - 1][2] in BREAK_AFTER else 0
                return sc + 0.01 * j
            k = max(range(2, len(cur) + 1), key=score)
            out.append(cur[:k]); cur = cur[k:]
        cur.append(w)
    if cur:
        out.append(cur)
    merged = []
    for p in out:                      # an orphan word ("là", "ra", "này") joins the phrase it belongs to
        if merged and len(p) == 1 and p[0][3] == merged[-1][-1][3] and p[0][0] - merged[-1][-1][1] < 0.9 \
                and len(" ".join(x[2] for x in merged[-1] + p)) <= lim + 8:
            merged[-1] = merged[-1] + p
        else:
            merged.append(p)
    out = merged
    res = []
    for i, p in enumerate(out):
        nxt = out[i + 1][0][0] if i + 1 < len(out) else p[-1][1] + 0.5
        res.append((p[0][0], min(max(p[-1][1] + 0.15, p[0][0] + 0.7), nxt), [x[2] for x in p]))
    return res


PHRASES = phrases()
# SUB_EDIT: {"auto phrase as transcribed": "subtitle as edited"} - localisation of the on-screen subtitles only (the voice
# stays as recorded); an edited line keeps the timing of the phrase it replaces. Printed with --events for authoring.
_SE = {N(k): v for k, v in G("SUB_EDIT", {}).items()}
PHRASES = [(a, b, [_SE[N(" ".join(w))]] if N(" ".join(w)) in _SE else w) for a, b, w in PHRASES]
# SUBS: [(t0, t1, "line")] in edit seconds - a fully localised subtitle track that replaces the automatic phrases
# (whole spoken sentences split at natural pauses, sentence case, punctuation); the recorded voice is not changed.
if G("SUBS"):
    PHRASES = [(a, b, [N(x)]) for a, b, x in SUBS]


def cap_img(words, dark=False):
    """dark=True: near-black caption with a faint light shadow, for a white still under the caption (CAP_DARK windows)"""
    key = ("cap", tuple(words), dark)
    if key in _cache:
        return _cache[key]
    txt = " ".join(words)
    hot = [False] * len(words)
    for k in G("KEY", []):
        kw = k.split()
        for i in range(len(words) - len(kw) + 1):
            if words[i:i + len(kw)] == kw:
                for j in range(i, i + len(kw)):
                    hot[j] = True
    parts = []
    for i, (w, h) in enumerate(zip(words, hot)):
        parts.append((w + (" " if i < len(words) - 1 else ""), GOLD if h else ((24, 24, 24, 255) if dark else WHITE)))
    im = shadowed(parts, F_CAP, shadow=(255, 255, 255, 120) if dark else (0, 0, 0, 170))
    if im.width > W - 60:
        im = im.resize((W - 60, int(im.height * (W - 60) / im.width)), Image.LANCZOS)
    _cache[key] = im
    return im


def title_band(y0, y1):
    key = ("band", y0, y1)
    if key not in _cache:
        g = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(g)
        for yy in range(y0, y1):
            u = (yy - y0) / (y1 - y0)
            d.line((0, yy, W, yy), fill=(0, 0, 0, int(150 * (1 - abs(2 * u - 1)) ** 0.7)))
        _cache[key] = g
    return _cache[key]


def fit(txt, size, col, maxw=W - 90):
    f = font(size)
    im = shadowed([(txt, col)], f)
    while im.width > maxw and size > 40:
        size -= 4; f = font(size); im = shadowed([(txt, col)], f)
    return im


def plumb(c, t, pl):
    """posture check drawn on a frozen frame: a dashed plumb line grows up, then ear / shoulder / hip / knee dots, each with
    a small label, appear one after another (no bounce)"""
    u = t - pl["t0"]
    a = fade(t, pl["t0"], pl["t1"], 0.15)
    if a <= 0:
        return
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    x = pl["x"]; ytop, ybot = pl["top"], pl["bottom"]
    k = min(1, u / 0.5)
    y_now = ybot - (ybot - ytop) * k
    yy = ybot
    while yy > y_now:
        d.line((x, yy, x, max(y_now, yy - 26)), fill=(255, 255, 255, 230), width=5)
        yy -= 44
    for i, (px, py, lab) in enumerate(pl["pts"]):
        ui = u - 0.55 - 0.28 * i
        if ui <= 0:
            continue
        al = int(255 * min(1, ui / 0.15))
        d.ellipse((px - 17, py - 17, px + 17, py + 17), fill=GOLD[:3] + (al,), outline=(0, 0, 0, al), width=3)
        lim = pill(lab, F_SMALL, fill=(0, 0, 0, int(150 * al / 255)))
        lay.alpha_composite(lim, (int(px - 40 - lim.width), int(py - lim.height / 2)))
    if a < 1:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    c.alpha_composite(lay)


def chain(c, t, pl):
    """reference-1 style posture check ON moving footage: a thin red vertical line, then white ring dots (ear, neck,
    shoulder, ...) joined one by one by a thin white line. pl["track"] = per-frame (dx, dy) of the body in the clip that
    starts at pl["clip_t0"] (tools/track.py), so the marks stay on the body. No glow, no bounce."""
    a = fade(t, pl["t0"], pl["t1"], 0.12)
    if a <= 0:
        return
    u = t - pl["t0"]
    tr = pl.get("track") or [(0, 0)]
    k = min(len(tr) - 1, max(0, int(round((t - pl.get("clip_t0", pl["t0"])) * 30))))
    dx, dy = tr[k]
    lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    sh = Image.new("RGBA", (W, H)); ds = ImageDraw.Draw(sh)
    if pl.get("plumb_x") is not None:
        x = pl["plumb_x"] + dx; g = min(1, u / 0.3)
        d.line((x, 0, x, H * g), fill=(230, 40, 40, 255), width=5)
    pts = [(px + dx, py + dy, lab) for px, py, lab in pl["pts"]]
    seg = pl.get("seg", 0.22)
    for i, (px, py, lab) in enumerate(pts):
        ui = u - 0.3 - seg * i
        if ui <= 0:
            break
        if i:
            qx, qy, _ = pts[i - 1]; g = min(1, ui / seg)
            ex, ey = qx + (px - qx) * g, qy + (py - qy) * g
            ds.line((qx, qy + 2, ex, ey + 2), fill=(0, 0, 0, 140), width=4)
            d.line((qx, qy, ex, ey), fill=(255, 255, 255, 255), width=4)
            if g < 1:
                break
    for i, (px, py, lab) in enumerate(pts):
        ui = u - 0.3 - seg * max(0, i - 1) - (seg if i else 0)
        if ui <= 0:
            break
        al = int(255 * min(1, ui / 0.1))
        ds.ellipse((px - 17, py - 15, px + 17, py + 19), outline=(0, 0, 0, int(al * 0.55)), width=4)
        d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=(0, 0, 0, int(al * 0.25)), outline=(255, 255, 255, al), width=4)
        d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=(255, 255, 255, al))
        if lab:
            lim = shadowed([(lab, (255, 255, 255, 255))], F_SMALL, pad=10)
            if al < 255:
                lim.putalpha(lim.split()[3].point(lambda v: int(v * al / 255)))
            side = pl.get("label_side", -1)
            lx = px - 30 - lim.width if side < 0 else px + 30
            lay.alpha_composite(lim, (int(lx), int(py - lim.height / 2)))
    sh = sh.filter(ImageFilter.GaussianBlur(2))
    sh.alpha_composite(lay); lay = sh
    if a < 1:
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    c.alpha_composite(lay)


def frame(t):
    c = Image.new("RGBA", (W, H))
    if G("PLUMB"):
        plumb(c, t, PLUMB)
    if G("CHAIN"):
        chain(c, t, CHAIN)
    for ch in G("CHAINS", []):                # several posture checks in one reel
        chain(c, t, ch)
    ti = G("TITLE")
    in_title = ti and t < ti["until"]
    if in_title:
        a = fade(t, ti.get("from", 0.0), ti["until"], 0.15)
        y = ti.get("y", 1080)
        band = title_band(y - 190, y + 220)
        if a < 1:
            band = band.copy(); band.putalpha(band.split()[3].point(lambda v: int(v * a)))
        c.alpha_composite(band)
        paste(c, fit(ti["l1"], ti.get("s1", 80), WHITE), W / 2, y - 55, a)
        paste(c, fit(ti["l2"], ti.get("s2", 96), GOLD), W / 2, y + 55, a)
    for t0, t1, txt, *rest in G("NOTES", []):
        y = rest[0] if rest else G("NOTE_Y", 1180)
        paste(c, pill(txt, F_NOTE), W / 2, y, fade(t, t0, t1))
    sf = G("SAFETY")
    if sf:
        paste(c, pill(sf[2], F_SMALL, fill=(0, 0, 0, 135)), W / 2, sf[3] if len(sf) > 3 else 1330, fade(t, sf[0], sf[1]))
    cta = G("CTA")
    if cta:
        paste(c, pill(cta[2], F_CTA, fill=(0, 0, 0, 165), col=GOLD, padx=30, pady=18), W / 2, cta[3] if len(cta) > 3 else 1180,
              fade(t, cta[0], cta[1]))
    if not (in_title and ti.get("hide_caps")):
        for s0, s1, ws in PHRASES:
            if s0 <= t < s1:
                dk = any(a_ <= t < b_ for a_, b_ in G("CAP_DARK", []))
                paste(c, cap_img(ws, dk), W / 2, CAP_Y, 1)
                break
    wm = G("WATERMARK")
    if wm and t < TOTAL / 30 + 0.3:
        k = ("wm", wm["path"])
        if k not in _cache:
            im = Image.open(wm["path"]).convert("RGBA")
            _cache[k] = im.resize((wm["width"], int(im.height * wm["width"] / im.width)), Image.LANCZOS)
        paste(c, _cache[k], wm["x"], wm["y"], wm.get("alpha", 0.3))
    return c


if __name__ == "__main__":
    if sys.argv[1] == "--events":
        print(json.dumps({"total": TOTAL, "end": END, "sfx": [list(x) for x in G("SFX", [])], "words": [(round(p[0], 2), " ".join(p[2])) for p in PHRASES]},
                         ensure_ascii=False))
    elif sys.argv[1] == "--still":
        ts = [float(x) for x in sys.argv[2].split(",")]
        bg = len(sys.argv) > 4
        sheet = Image.new("RGB", (W * len(ts) // 3, H // 3))
        for i, t in enumerate(ts):
            fr = Image.open(f"build/snap/{i:02d}.png").convert("RGBA").resize((W, H)) if bg else Image.new("RGBA", (W, H), (90, 90, 90, 255))
            fr.alpha_composite(frame(t))
            sheet.paste(fr.convert("RGB").resize((W // 3, H // 3)), (i * W // 3, 0))
        sheet.save(sys.argv[3], quality=88)
    else:
        out = sys.stdout.buffer
        for i in range(int(round(END * 30))):
            out.write(frame(i / 30).tobytes())
