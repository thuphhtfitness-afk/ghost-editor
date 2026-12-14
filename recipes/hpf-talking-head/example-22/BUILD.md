# Video B v5 "Dáng gù vì ngồi nhiều?" — reel-local inputs built before plate.py

- `sfx/riser.wav` (intro, ref video 2 @ 9.74 s, 1.34 s), `sfx/shutter.wav` (camera shutter, ref 2 @ 12.90 s, 0.40 s),
  `sfx/click.wav` (ref 2 @ 7.74 s) — owner's reference video, kept in the reel folder, not committed.
- `track_hook.json`: `python3 track.py build/broll/00_0173.mp4_29.6_*.mp4 500 420 220 230 track_hook.json`
  (head patch of the model in the hook punch-in; CHAIN dots follow it).
- `raw_split.mp4`: top = owner's hunch photo (crop 452x402+12+0 -> 1080x960), bottom = 0173 @ 38.3 s
  (crop 900x800+540+1080 -> 1080x960), `vstack`, 2.6 s, no audio.
- `raw_fp_anat.mp4`: frames of 0092 @ 4.0 s (crop 1192x2118+268+631 -> 1080x1920), then
  `python3 onbody.py frames/ raw_fp_anat.mp4 onbody_spec.json` (Gray409 mid trapezius + rhomboids on her back).
- `raw_post_*.mp4`, `raw_upperback_hot.mp4`, `raw_chest_hot.mp4`: black anatomy cards as in example-20.
