# HPF talking head (person-edited look), video 3: "Dáng gù vì ngồi nhiều? Tập gì để cải thiện" -- 0175 + 0174 1:14-1:27.
# 0175 from 0:43 is an empty frame (voice only): every 0175 line sits on cảnh trám. Temporary b-roll from the library
# until the owner sends RDL / face pull footage: hip thrust = new1, seated rope pull = 0092, dumbbell row = new3, hinge = new5.
import json, os
B, C = 10000, 20000
WIDE, MED, CLOSE = 1.35, 1.7, 2.1
PIECES = [
    (C + 70.55, C + 77.78, WIDE),    # 0 HOOK (voice over b-roll): một bài vừa khoẻ lưng trên vừa mở ngực, giúp hết gù
    (B + 73.82, B + 86.92, WIDE),    # 1 về lâu dài: tập luyện đa dạng chuyển động cho cơ thể cân bằng trở lại
    (C + 28.01, C + 35.40, WIDE),    # 2 giải pháp triệt để: thay đổi lối sống, đến phòng tập vận động nhiều hơn
    (C + 51.61, C + 58.58, WIDE),    # 3 tập trung vào toàn bộ mặt sau: đùi sau, cơ mông
    (C + 58.57, C + 64.38, WIDE),    # 4 đặc biệt: bài giúp lưng khoẻ, nhất là lưng trên
    (C + 64.39, C + 69.62, WIDE),    # 5 ví dụ đùi sau: Romanian deadlift, hip thrust
    (C + 77.75, C + 78.64, WIDE),    # 6 đấy là face pull
    (C + 79.15, C + 81.98, WIDE),    # 7 có thể gọi là bài tập "thần thánh" cho người bị gù
]
FOCUS = {}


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


_END = timeline()[1] / FPS + 3.2
BROLL = [   # (orig t0, orig t1, clip, clip second, zoom, x, y, rotation)
    (C + 70.55, C + 77.78, "raw/0092.mp4", 1.0, 1.00, 0.5, 0.5),            # hook: seated rope pull to the face
    (C + 28.01, C + 35.40, "raw/new4.mp4", 0.5, 1.00, 0.5, 0.5, "ccw"),     # đến phòng tập vận động -> squat with the coach
    (C + 51.61, C + 55.40, "raw/new5.mp4", 2.0, 1.00, 0.5, 0.5, "ccw"),     # mặt sau -> hip hinge, coach fixing stance
    (C + 55.40, C + 58.58, "raw/new1.mp4", 3.0, 1.00, 0.5, 0.5, "cw"),      # cơ mông -> hip thrust
    (C + 58.57, C + 64.38, "raw/new3.mp4", 1.0, 1.00, 0.5, 0.5, "ccw"),     # lưng trên -> dumbbell row
    (C + 64.39, C + 68.30, "raw/new5.mp4", 5.0, 1.00, 0.5, 0.5, "ccw"),     # Romanian deadlift (stand-in: hinge)
    (C + 68.30, C + 69.62, "raw/new1.mp4", 10.0, 1.00, 0.5, 0.5, "cw"),     # hip thrust
    (C + 77.80, f"@{_END:.3f}", "raw/0092.mp4", 9.0, 1.00, 0.5, 0.5),       # face pull, held under the CTA
]
