# HPF talking head, video B v3: "Dáng gù vì ngồi nhiều?" - anatomy-to-exercise pass (owner's EDIT INSTRUCTION + RE-EDIT FEEDBACK).
# Audio: each coach sentence kept whole (no mid-sentence cuts, no repeated idea); the hook starts at the start of the thought.
# Picture: black-dress model = the assessment character (side, back, close on shoulders, coach's hands on her);
# muscles on black (accurate plates, one accent colour) exactly when named, then that muscle's exercise.
import json, os
B, C = 10000, 20000
WIDE, MED, CLOSE = 1.35, 1.7, 2.1
PIECES = [
    (25.05, 38.10, WIDE),            # 0 HOOK: ngồi nhiều -> lồng ngực đổ về trước -> dáng đứng bị gù
    (B + 73.82, B + 86.92, MED),     # 1 về lâu dài: tập cho tất cả các nhóm cơ, đa dạng chuyển động, cân bằng
    (C + 51.61, C + 58.58, WIDE),    # 2 tập trung vào toàn bộ mặt sau: đùi sau, cơ mông  (0175 picture is empty: covered)
    (C + 64.39, C + 69.62, WIDE),    # 3 ví dụ: Romanian deadlift, hip thrust
    (C + 58.57, C + 64.38, WIDE),    # 4 bài giúp lưng khoẻ, nhất là lưng trên
    (C + 70.55, C + 78.69, WIDE),    # 5 một bài vừa khoẻ lưng trên vừa linh hoạt lồng ngực ... đấy là face pull
]
FOCUS = {0: (0.47, 0.50), 1: (0.40, 0.50)}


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
GAP_KEEP = 0.30
TAIL_S = 3.4
_END = timeline()[1] / FPS + TAIL_S


def _at(i, orig=None):
    """edit time of source second `orig` inside piece i ('@' form; pieces 2-4 share boundary seconds)"""
    if orig is None:
        return f"@{piece_start(i):.3f}"
    for a_, b_, es, n, z, pi in timeline()[0]:
        if pi == i and a_ - 1e-6 <= orig <= b_ + 1e-6:
            return f"@{es + orig - a_:.3f}"
    later = [es for a_, b_, es, n, z, pi in timeline()[0] if pi == i and a_ >= orig - 1e-6]
    return f"@{min(later) if later else piece_end(i):.3f}"     # in a trimmed pause / past the last word: next cut or piece end


def _end(i, plus=0.0):
    return f"@{piece_end(i) + plus:.3f}"


def _p(x, d):
    return f"@{float(x[1:]) + d:.3f}"


_T = timeline()[1] / FPS
BROLL = [   # (t0, t1, clip, clip second, zoom, x, y[, rotation])
    # 0 HOOK - same clip, punch in on the body part the coach names (synced to her voice)
    (_at(0, 29.60), _at(0, 34.24), "raw/0173.mp4", 29.60, 2.1, 0.55, 0.50),         # lồng ngực đổ về trước: side view + plumb
    (_at(0, 34.24), _end(0), "raw/0173.mp4", 34.24, 2.8, 0.556, 0.433),            # dáng đứng bị gù: close on shoulders
    # 1 assessment: coach's hands on the black-dress model
    (_at(1), _at(1, B + 76.96), "raw/0174.mp4", 5.6, 1.5, 0.50, 0.45),              # from behind, hand on her back
    (_at(1, B + 76.96), _at(1, B + 82.78), "raw/0173.mp4", 0.3, 1.6, 0.47, 0.45),   # the assessment shot the owner kept
    (_at(1, B + 84.56), _end(1), "raw/0174.mp4", 0.6, 1.5, 0.50, 0.45),             # coach turning her arms / shoulders
    # 2 mặt sau -> anatomy on black
    (_at(2), _at(2, C + 54.21), "raw/0175.mp4", 0.2, 1.25, 0.5, 0.45),              # her back, from behind
    (_at(2, C + 54.21), _at(2, C + 57.17), "raw_post_plain.mp4", 0.0, 1.0, 0.5, 0.5),   # posterior view, nothing lit
    (_at(2, C + 57.17), _end(2), "raw_post_hams.mp4", 0.0, 1.0, 0.5, 0.5),              # "đùi sau" -> hamstrings
    # MISSING: gluteus maximus plate (superficial posterior view) for "cơ mông" - hamstrings stay lit until it is added
    # 3 the named exercises, hard cut from the anatomy
    (_at(3), _at(3, C + 66.91), "raw/rdl.mp4", 0.5, 1.00, 0.5, 0.5, "ccw"),         # RDL wide: the hip hinge
    (_at(3, C + 66.91), _at(3, C + 68.37), "raw/rdl.mp4", 9.6, 1.6, 0.55, 0.58, "ccw"),  # RDL close, another rep
    (_at(3, C + 68.37), _end(3, 0.35), "raw/new1.mp4", 10.0, 1.2, 0.5, 0.5, "cw"),  # hip thrust (named)
    # 4 lưng khoẻ -> real back training with the coach's hand on the shoulder blades, then the upper-back muscles
    (_end(3, 0.35), _at(4, C + 61.47), "raw/c0004.mp4", 2.0, 1.0, 0.5, 0.5, "cw"),  # seated cable row, side
    (_at(4, C + 61.47), _at(4, C + 63.97), "raw/c0004.mp4", 9.4, 1.35, 0.55, 0.42, "cw"),  # coach's hand on her back
    (_at(4, C + 63.97), _at(5, C + 71.65), "raw_upperback_hot.mp4", 0.0, 1.0, 0.5, 0.5),  # "lưng trên" -> mid trap + rhomboids
    # 5 face pull: the exercise the coach names for upper back + chest
    (_at(5, C + 71.65), _at(5, C + 72.97), "raw/0092.mp4", 1.0, 1.00, 0.5, 0.5),    # face pull wide
    (_at(5, C + 72.97), _at(5, C + 74.87), "raw/0092.mp4", 4.0, 1.7, 0.5, 0.42),    # lưng phía trên -> close on upper back
    (_at(5, C + 74.87), _at(5, C + 76.43), "raw/0092.mp4", 7.5, 1.00, 0.5, 0.5),    # arms open
    (_at(5, C + 76.43), _at(5, C + 77.77), "raw_chest_hot.mp4", 0.0, 1.0, 0.5, 0.5),  # "lồng ngực" -> pectoralis major/minor
    (_at(5, C + 77.77), f"@{_T + 1.2:.3f}", "raw/0092.mp4", 14.0, 1.45, 0.45, 0.42),  # "đấy là face pull": coach guiding
    # close: back to the coach and the assessed model
    (f"@{_T + 1.2:.3f}", f"@{_END:.3f}", "raw/0174.mp4", 10.0, 1.3, 0.50, 0.45),
]
