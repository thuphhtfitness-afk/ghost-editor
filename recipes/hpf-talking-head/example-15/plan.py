# HPF talking head (person-edited look), video 1: "Ngồi cả ngày, đau lưng dưới?" -- 0174 hook, 0173 from 0:18, 0174 body.
# Cut on purpose: 0173 0:38-0:54 (xương chậu: jargon, and contradicts 0174's "mông vểnh"), 0173 1:08-end (trails off, crew talk),
# 0174 "mechanic tức là" (jargon), 0174 crew talk 0:00-0:14.
import json, os
B = 10000
WIDE, MED, CLOSE = 1.35, 1.7, 2.1
PIECES = [
    (B + 31.60, B + 34.18, MED),     # 0 HOOK: mọi người rất hay đau ở cái phần lưng dưới này
    (B + 22.58, B + 28.16, WIDE),    # 1 rất nhiều bạn văn phòng hay nói tôi bị võng lưng... hệ quả của việc ngồi nhiều thôi
    (18.40, 21.12, WIDE),            # 2 theo thói quen, để trông chân thẳng hơn
    (21.14, 25.06, CLOSE),           # 3 mọi người duỗi gối hết cỡ, quá mức bình thường  -> knees
    (25.08, 29.56, WIDE),            # 4 cuộc sống hiện tại, hầu như ai cũng ngồi nhiều
    (29.58, 38.22, CLOSE),           # 5 lồng ngực đổ về trước... dáng đứng bị gù  -> chest/shoulders
    (54.00, 58.26, WIDE),            # 6 và để "sinh tồn" với tình trạng này, mọi người có xu hướng
    (59.18, 63.46, CLOSE),           # 7 duỗi thẳng hết gối, đùi trước hơi gồng  -> knees/thighs
    (63.46, 67.64, WIDE),            # 8 để trọng tâm dồn lại phía trước cho cơ thể cân bằng
    (B + 16.16, B + 21.24, CLOSE),   # 9 duỗi hết gối thì mông vểnh ra sau  -> hips/lower back
    (B + 34.22, B + 42.76, WIDE),    # 10 không chỉ vì võng lưng mà đau, mà do ngồi quá lâu
    (B + 42.74, B + 44.40, MED),     # 11 khiến cho toàn bộ cái
    (B + 45.52, B + 54.36, MED),     # 12 cơ chế vận động đi sai... mới khiến mọi người đau
    (B + 61.30, B + 61.94, WIDE),    # 13 và để
    (B + 63.02, B + 70.14, WIDE),    # 14 bù đắp lại việc ngồi nhiều, vô hình chung mình bù trừ bằng những cái sai khác
]
FOCUS = {0: (0.42, 0.50), 3: (0.56, 0.69), 5: (0.55, 0.47), 7: (0.56, 0.67), 9: (0.57, 0.58),
         11: (0.30, 0.48), 12: (0.30, 0.48)}
BROLL = []


B, C = 10000, 20000            # virtual-time offsets: 0174 at B, 0175 at C
SOURCES = [(0, "raw/0173.mp4", "tx/0173.json", "build/vad_0173.json"),
           (B, "raw/0174.mp4", "tx/0174.json", "build/vad_0174.json"),
           (C, "raw/0175.mp4", "tx/0175.json", "build/vad_0175.json")]
SRC, TX, VAD = SOURCES[0][1], SOURCES[0][2], SOURCES[0][3]
FPS = 30
FACE = (0.42, 0.58)
GAP_KEEP = 0.45                 # "edited by a person": keep breaths and short pauses
PAD_IN, PAD_OUT = 0.10, 0.16


def _speech():
    out = []
    for off, _s, _t, vad in SOURCES:
        if not os.path.exists(vad):
            return None
        out += [(s + off, e + off) for s, e in json.load(open(vad))]
    return sorted(out)


def subpieces():
    """silences inside a piece are cut, but the framing stays the same (no zoom jump on every cut)"""
    sp = _speech()
    out = []
    for pi, (a, b, z) in enumerate(PIECES):
        regs = []
        for s, e in (sp or [(a, b)]):
            s2, e2 = max(a, s - PAD_IN), min(b, e + PAD_OUT)
            if e2 - s2 > 0.12:
                if regs and s2 - regs[-1][1] < GAP_KEEP:
                    regs[-1][1] = max(regs[-1][1], e2)
                else:
                    regs.append([s2, e2])
        for s, e in (regs or [[a, b]]):
            out.append((s, e, z, pi))
    return out


def timeline():
    out, t = [], 0
    for a, b, z, pi in subpieces():
        n = max(1, round((b - a) * FPS))
        out.append((a, a + n / FPS, t / FPS, n, z, pi))
        t += n
    return out, t


_TL = None


def to_edit(orig_t):
    if isinstance(orig_t, str) and orig_t.startswith("@"):
        return float(orig_t[1:])
    global _TL
    if _TL is None:
        _TL = timeline()[0]
    best = None
    for a, b, es, n, z, pi in _TL:
        if a - 1e-6 <= orig_t <= b + 1e-6:
            return es + (orig_t - a)
        if a > orig_t and (best is None or a < best[0]) and a - orig_t < 1.0:
            best = (a, es)
    if best:
        return best[1]
    cand = [(orig_t - b, es + n / FPS) for a, b, es, n, z, pi in _TL if b <= orig_t and orig_t - b < 1.0]
    return min(cand)[1] if cand else None


def piece_start(i):
    return min(es for a, b, es, n, z, pi in timeline()[0] if pi == i)


def piece_end(i):
    return max(es + n / FPS for a, b, es, n, z, pi in timeline()[0] if pi == i)
