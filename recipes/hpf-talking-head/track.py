"""per-frame (dx, dy) of a patch in a clip, relative to frame 0; smoothed. usage: track.py clip.mp4 x y w h out.json [start_s dur_s]"""
import sys, json, subprocess, numpy as np, cv2
clip, x, y, w, h, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
cut = ["-ss", sys.argv[7], "-t", sys.argv[8]] if len(sys.argv) > 8 else []
raw = subprocess.run(["ffmpeg", "-v", "error", *cut, "-i", clip, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080)
tpl = fr[0, y:y + h, x:x + w]; dx = dy = 0; res = []
for g in fr:
    sx, sy = max(0, x + dx - 80), max(0, y + dy - 80)
    win = g[sy:sy + h + 160, sx:sx + w + 160]
    r = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
    dx, dy = sx + ml[0] - x, sy + ml[1] - y; res.append((dx, dy, round(mv, 2)))
a = np.array(res, float); k = np.ones(5) / 5
sm = [np.convolve(np.pad(a[:, i], 2, mode="edge"), k, "valid").round(1).tolist() for i in (0, 1)]
json.dump(list(zip(*sm)), open(out, "w")); print(res[::10])
