"""Pantone cards behind the person.
pantone_overlay.py in.mp4 out.mp4 [--cards cards.json] [--w 31] [--y 9] [--gap 3.5] [--x 0]
cards.json: [{"hex":"#646b52","code":"17-0210 TCX","name":"Moss Green","brand":"PANTONE®"}, ...] (or "img": path for a whole-card image)
Layers: video frame -> cards -> person (MediaPipe selfie_multiclass mask, feathered + smoothed over time)."""
import sys, json, argparse, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--cards"); ap.add_argument("--w", type=float, default=31); ap.add_argument("--y", type=float, default=9)
ap.add_argument("--gap", type=float, default=3.5); ap.add_argument("--x", type=float, default=0)
ap.add_argument("--model", default=os.path.join(HERE, "models", "selfie_multiclass.tflite"))
ap.add_argument("--W", type=int, default=1080); ap.add_argument("--H", type=int, default=1920)
a = ap.parse_args()
W, H = a.W, a.H
cards = json.load(open(a.cards)) if a.cards else [
    {"hex": "#646b52", "code": "17-0210 TCX", "name": "Moss Green"}, {"hex": "#ebecf2", "code": "11-0601 TCX", "name": "Bright White"}]
F = os.path.join(HERE, "fonts")
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def card_img(c, w):
    h = int(w * 1.47); r = int(w * .03)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if c.get("img"):
        src = Image.open(c["img"]).convert("RGBA"); s = max(w / src.width, h / src.height)
        src = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
        src = src.crop(((src.width - w) // 2, (src.height - h) // 2, (src.width - w) // 2 + w, (src.height - h) // 2 + h))
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
        im.paste(src, (0, 0), m); return im
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=(255, 255, 255, 255))
    mg = w * .03; sh = h * .62
    d.rectangle((mg, mg, w - mg, mg + sh), fill=hexc(c["hex"]))
    tx = w * .07; ty = mg + sh + w * .155
    d.text((tx, ty), c.get("brand", "PANTONE®"), font=ImageFont.truetype(os.path.join(F, "InterTight-800.ttf"), int(w * .1)), fill=(20, 20, 20), anchor="ls")
    f2 = ImageFont.truetype(os.path.join(F, "InterTight-400.ttf"), int(w * .092))
    d.text((tx, ty + w * .125), c.get("code", ""), font=f2, fill=(20, 20, 20), anchor="ls")
    d.text((tx, ty + w * .245), c.get("name", ""), font=f2, fill=(20, 20, 20), anchor="ls")
    return im

# cards layer
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cw = int(W * a.w / 100); gap = W * a.gap / 100; n = len(cards)
x = (W - (n * cw + (n - 1) * gap)) / 2 + W * a.x / 100; y = int(H * a.y / 100)
for c in cards:
    layer.alpha_composite(card_img(c, cw), (int(x), y)); x += cw + gap
L = np.asarray(layer).astype(np.float32) / 255
cardA = L[..., 3:4]; cardRGB = L[..., :3] * 255

seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=a.model), running_mode=vision.RunningMode.VIDEO,
    output_confidence_masks=True, output_category_mask=False))
fps = 30
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.inp, "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                        "-i", a.inp, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
prev = None; i = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    small = np.ascontiguousarray(np.asarray(Image.fromarray(fr).resize((W // 3, H // 3), Image.BILINEAR)))
    res = seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=small), int(i * 1000 / fps))
    bg = res.confidence_masks[0].numpy_view()  # category 0 = background
    person = np.clip(1.0 - np.squeeze(bg), 0, 1).astype(np.float32)
    if prev is not None: person = 0.6 * person + 0.4 * prev  # temporal smoothing
    prev = person
    m = Image.fromarray((person * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2))
    m = np.asarray(m).astype(np.float32)[..., None] / 255
    m = np.clip((m - 0.35) / 0.3, 0, 1)  # tighten edge
    f = fr.astype(np.float32)
    comp = f * (1 - cardA) + cardRGB * cardA          # cards over background
    comp = comp * (1 - m) + f * m                     # person over cards
    enc.stdin.write(comp.astype(np.uint8).tobytes()); i += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("frames", i, "->", a.out)
