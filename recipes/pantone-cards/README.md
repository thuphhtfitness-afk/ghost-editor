# Pantone cards behind the person

Outfit-reel format: Pantone-style colour cards on the wall, the person cut out and drawn in front of them.

- `pantone_overlay.py IN.mp4 OUT.mp4 [--cards cards.json] [--w 31] [--y 9] [--gap 3.5] [--x 0]`:
  server-side render. Layers: frame -> cards -> person (MediaPipe `selfie_multiclass_256x256` mask,
  temporally smoothed, feathered). Needs `pip install mediapipe`, `libegl1`, the model at `models/selfie_multiclass.tflite`
  (storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/) and Inter Tight fonts in `fonts/`.
- `pantone-video.html`: the in-browser tool (published as a claude.ai artifact). It ships `@mediapipe/tasks-vision@0.10.21`
  (`vision_bundle.mjs`, `wasm/`) and the model as two base64 text parts (`model/model0.txt`, `model/model1.txt`) beside the page.
