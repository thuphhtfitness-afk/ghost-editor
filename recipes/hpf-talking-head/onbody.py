"""Anatomy layer drawn ON the client's back (ref-1 style): Gray409 upper back, mid-trapezius + rhomboids in one accent
colour, rest of the plate pale; tracked to the body by template matching, shown only on skin (hair, strap and top stay
in front). usage: onbody.py frames_dir out.mp4"""
import sys, glob, json, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
fr_dir, out = sys.argv[1], sys.argv[2]
P = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
PLATE = P.get("plate", "anat2/Gray409.png")
C7_PLATE = (400, 235)
C7_0 = P.get("c7", (570, 915))          # in the first frame (1080x1920)
SC = P.get("scale", 1.18)
ACC = np.array([232, 64, 52], float)
REG = P["regions"]
BODY = [(330, 205), (470, 205), (520, 285), (705, 300), (705, 565), (95, 565), (95, 300), (280, 285)]
pl = np.asarray(Image.open(PLATE).convert("L"), float)
H0, W0 = pl.shape
L = pl / 255.0
ink = np.clip((0.97 - L) / 0.6, 0, 1)                       # line work / shading, paper -> 0
hl = Image.new("L", (W0, H0)); d = ImageDraw.Draw(hl)
for poly in REG.values():
    d.polygon([tuple(p) for p in poly], fill=255)
hl = np.asarray(hl.filter(ImageFilter.GaussianBlur(5)), float) / 255
bm = Image.new("L", (W0, H0)); ImageDraw.Draw(bm).polygon(BODY, fill=255)
bm = np.asarray(bm.filter(ImageFilter.GaussianBlur(18)), float) / 255
shade = 0.18 + 1.0 * L                                      # muscle shading from the engraving
rgb = np.zeros((H0, W0, 3))
pale = np.array([245, 240, 236], float)
rgb[:] = pale * (0.35 + 0.65 * L)[..., None]
rgb = rgb * (1 - hl[..., None]) + (ACC * shade[..., None]).clip(0, 255) * hl[..., None]
alpha = bm * (0.62 * (0.30 + 0.70 * ink) * (1 - hl) + 0.92 * hl)
lay = np.dstack([rgb, alpha * 255]).astype(np.uint8)
lay = Image.fromarray(lay, "RGBA").resize((round(W0 * SC), round(H0 * SC)), Image.LANCZOS)
frames = sorted(glob.glob(f"{fr_dir}/*.png"))
f0 = cv2.imread(frames[0]); g0 = cv2.cvtColor(f0, cv2.COLOR_BGR2GRAY)
tx, ty, tw, th = C7_0[0] - 200, C7_0[1] - 60, 400, 360
tpl = g0[ty:ty + th, tx:tx + tw]
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
fade_n = P.get("fade", 6)
dx = dy = 0
for i, f in enumerate(frames):
    im = cv2.imread(f); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    sx0, sy0 = max(0, tx + dx - 120), max(0, ty + dy - 60)
    win = g[sy0:sy0 + th + 120, sx0:sx0 + tw + 240]
    r = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
    dx, dy = sx0 + ml[0] - tx, sy0 + ml[1] - ty
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    skin = cv2.inRange(hsv, (0, 30, 60), (25, 190, 255)) | cv2.inRange(hsv, (165, 30, 60), (180, 190, 255))
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    skin = cv2.GaussianBlur(skin, (0, 0), 3) / 255.0
    ox = round(C7_0[0] + dx - C7_PLATE[0] * SC); oy = round(C7_0[1] + dy - C7_PLATE[1] * SC)
    full = Image.new("RGBA", (1080, 1920)); full.alpha_composite(lay, (0, 0)) if False else full.paste(lay, (ox, oy), lay)
    a = np.asarray(full, float); al = a[..., 3] / 255 * skin * min(1, (i + 1) / fade_n)
    base = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(float)
    outf = base * (1 - al[..., None]) + a[..., :3] * al[..., None]
    p.stdin.write(outf.clip(0, 255).astype(np.uint8).tobytes())
    if i % 10 == 0:
        print(i, dx, dy, round(mv, 3), file=sys.stderr)
p.stdin.close(); p.wait()
