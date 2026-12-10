---
name: local-cutout
description: Remove photo backgrounds locally (no API key) with rembg BiRefNet-portrait, then clean edges and keep soft flyaway hair. Use for HT Apparel model photos -> transparent PNG. Triggers - tach nen, cutout, remove background, xoa vien den, giu toc bay.
---
# Local cutout (HT Apparel)
Setup once: `python -m venv v && v/bin/pip install rembg onnxruntime pillow scipy opencv-python-headless` (model birefnet-portrait downloads on first run).

Flow (one image per process, rembg runs out of memory otherwise):
1. `cut2.py in.jpg raw.png` - BiRefNet-portrait cutout.
2. `defringe.py raw.png df.png` - replace edge colours with nearest interior colours (kills dark/white halo) + slight alpha tighten. Do NOT just erode: it cuts into the body.
3. `smooth.py df.png final.png` - remove specks, fill holes, smooth contour (no "ant-trail" edges).
4. `hairsoft.py raw.png final.png final_hair.png` - HAIR RULE: hair must stay soft and airy, never stiff. Smoothing flattens flyaway strands, so in the head zone take alpha = max(smoothed, raw) and colour from nearest opaque hair. Use this whenever the subject has loose/braided/flying hair.
5. Check on grey and white backgrounds at zoom before sending.

Rules learned:
- Keep only the largest component; drop stray fragments (e.g. a bag split into black specks) unless the user wants them.
- Props in front of the body (barbell bar) cannot be inpainted cleanly; keep or crop, tell the user.
- Already-cut input with a dark outline: run defringe-style colour propagation + ~2px alpha tighten on the body only, leave the hair zone untouched.
- Brighten on request with a mild gamma/levels on RGB only.
- Thin objects (straws) can vanish with smoothing; low-res sources stay soft.
