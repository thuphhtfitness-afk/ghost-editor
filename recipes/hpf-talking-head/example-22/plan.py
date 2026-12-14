# HPF talking head, video B v5. Owner notes on v4: intro sound, start at "cuộc sống hiện tại", ref-1 style joined posture
# dots + red plumb line, split frame at "bị gù" (model + the owner's hunch photo), fewer fillers, anatomy drawn ON the body,
# shutter sfx when an exercise is named (sounds taken from the owner's ref video 2).
import json, os
B, C = 10000, 20000
WIDE, MED, CLOSE = 1.35, 1.7, 2.1
PIECES = [
    (27.16, 38.12, WIDE),            # 0 HOOK: "cuộc sống hiện tại ... ngồi nhiều" -> lồng ngực đổ về trước -> dáng đứng bị gù
    (B + 73.80, B + 76.96, 2.8),     # 1 coach only (tight, the model is out of frame): "Và để giải quyết vấn đề này, ... về lâu về dài"
    (B + 76.96, B + 86.90, MED),     # 2 tập cho tất cả các nhóm cơ, đa dạng chuyển động, cân bằng
    (C + 51.60, C + 82.45, WIDE),    # 3 one continuous take: mặt sau -> lưng trên -> RDL, hip thrust -> face pull -> "bài tập thần thánh"
]
FOCUS = {0: (0.47, 0.50), 1: (0.29, 0.45), 2: (0.40, 0.50)}
PRE_ROLL = 1.30                 # intro sound over the held first frame + title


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
GAP_KEEP = 0.60
PAD_IN, PAD_OUT = 0.12, 0.28
TAIL_S = 3.0


def timeline():                 # the first piece starts after PRE_ROLL (plate.py holds its first frame that long)
    out, t = [], round(PRE_ROLL * FPS)
    for a, b, z, pi in subpieces():
        n = max(1, round((b - a) * FPS))
        out.append((a, a + n / FPS, t / FPS, n, z, pi))
        t += n
    return out, t
PRE_ROLL = 1.30
_END = timeline()[1] / FPS + TAIL_S


def _at(i, orig=None):
    if orig is None:
        return f"@{piece_start(i):.3f}"
    for a_, b_, es, n, z, pi in timeline()[0]:
        if pi == i and a_ - 1e-6 <= orig <= b_ + 1e-6:
            return f"@{es + orig - a_:.3f}"
    later = [es for a_, b_, es, n, z, pi in timeline()[0] if pi == i and a_ >= orig - 1e-6]
    return f"@{(min(later) if later else piece_end(i)):.3f}"


def _end(i, plus=0.0):
    return f"@{piece_end(i) + plus:.3f}"


_T = timeline()[1] / FPS
Q = lambda t: _at(3, C + t)
BROLL = [   # (t0, t1, clip, clip second, zoom, x, y[, rotation])
    # 0 HOOK: coach on camera for "cuộc sống hiện tại ... ngồi nhiều", then the black-dress model (approved)
    (_at(0, 29.60), _at(0, 34.24), "raw/0173.mp4", 29.60, 2.1, 0.55, 0.50),         # joined posture dots + red plumb line
    (_at(0, 34.24), _at(0, 36.66), "raw/0173.mp4", 34.24, 2.8, 0.556, 0.433),      # close on shoulders
    (_at(0, 36.66), _end(0, 0.25), "raw_split.mp4", 0.0, 1.0, 0.5, 0.5),           # "trông dáng đứng bị gù": hunch photo / the model
    # 1 coach only (piece framing), 2 coach-guided training (fewer inserts than v4)
    (_at(2), _at(2, B + 78.26), "raw/0174.mp4", 6.4, 1.5, 0.50, 0.45),             # approved: coach behind the model
    (_at(2, B + 78.26), _at(2, B + 80.00), "raw/0173.mp4", 0.9, 1.6, 0.47, 0.45),  # approved: the assessment shot
    (_at(2, B + 80.00), _at(2, B + 82.78), "raw/0087.mp4", 9.0, 1.0, 0.5, 0.5),    # "các nhóm cơ trên cơ thể": leg curl with coach
    # B+82.78 -> 83.80: coach on camera (approved)
    (_at(2, B + 83.80), _at(2, B + 85.40), "raw/new4.mp4", 2.0, 1.0, 0.5, 0.5, "ccw"),   # "các chuyển động": squat beside the client
    (_at(2, B + 85.40), _end(2), "raw/new2.mp4", 5.0, 1.0, 0.5, 0.5, "cw"),        # "cân bằng trở lại": cable work with coach
    # 3 one continuous take
    (Q(51.60), Q(54.21), "raw/0087.mp4", 1.0, 1.0, 0.5, 0.5),                      # "tập trung vào": the back of the body, prone
    (Q(54.21), Q(57.17), "raw_post_plain.mp4", 0.0, 1.0, 0.5, 0.5),                # "toàn bộ phần mặt sau"
    (Q(57.17), Q(58.59), "raw_post_hams.mp4", 0.0, 1.0, 0.5, 0.5),                 # "đùi sau" -> hamstrings (glute plate MISSING)
    (Q(58.59), Q(61.47), "raw/c0004.mp4", 2.0, 1.0, 0.5, 0.5, "cw"),               # "bài tập giúp lưng khoẻ": seated cable row
    (Q(61.47), Q(63.97), "raw/c0004.mp4", 9.4, 1.35, 0.55, 0.42, "cw"),            # coach's hand on her back
    (Q(63.97), Q(65.11), "raw_upperback_hot.mp4", 0.0, 1.0, 0.5, 0.5),             # "lưng trên" -> mid trap + rhomboids
    (Q(65.11), Q(66.91), "raw/rdl.mp4", 0.5, 1.00, 0.5, 0.5, "ccw"),               # "với phần đùi sau": RDL wide
    (Q(66.91), Q(68.37), "raw/rdl.mp4", 9.6, 1.6, 0.55, 0.58, "ccw"),              # RDL close
    (Q(68.37), Q(70.21), "raw/new1.mp4", 10.0, 1.2, 0.5, 0.5, "cw"),               # hip thrust
    (Q(70.21), Q(71.65), "raw/0091.mp4", 3.0, 1.0, 0.5, 0.5),                      # "có một bài tập": coach sets up the face pull
    (Q(71.65), Q(72.97), "raw/0092.mp4", 1.0, 1.00, 0.5, 0.5),                     # face pull
    (Q(72.97), Q(74.87), "raw_fp_anat.mp4", 0.0, 1.0, 0.5, 0.5),                   # "lưng phía trên": trap + rhomboids ON her back
    (Q(74.87), Q(76.43), "raw/0092.mp4", 7.5, 1.00, 0.5, 0.5),                     # arms open
    (Q(76.43), Q(77.77), "raw_chest_hot.mp4", 0.0, 1.0, 0.5, 0.5),                 # "lồng ngực" -> pectoralis major/minor
    (Q(77.77), Q(79.40), "raw/0092.mp4", 14.0, 1.45, 0.45, 0.42),                  # "đấy là face pull": coach guiding
    (Q(79.40), _end(3), "raw/0091.mp4", 9.0, 1.0, 0.5, 0.5),                       # "bài tập thần thánh ... gù": same client, coach
    (_end(3), f"@{_END:.3f}", "raw/c0004.mp4", 15.5, 1.2, 0.5, 0.45, "cw"),        # close: coach's hands on a client
]
