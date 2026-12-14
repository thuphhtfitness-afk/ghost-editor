# HPF talking head (person-edited look v2), video B: "Dáng gù vì ngồi nhiều? Tập gì để cải thiện".
# Viewer notes acted on: open on a picture (plumb line on the model), the coach correcting the model's shoulders
# (crew-talk footage, muted) under the "long term" line, ~45 s, every line on its own exercise footage.
import json, os
B, C = 10000, 20000
WIDE, MED, CLOSE = 1.35, 1.7, 2.1
PIECES = [
    (31.00, 34.20, CLOSE),           # 0 HOOK: phần lồng ngực hơi đổ về phía trước
    (36.62, 38.24, 2.8),             # 1 trông dáng đứng bị gù
    (B + 73.82, B + 86.92, MED),     # 2 về lâu dài: tập luyện đa dạng chuyển động, cơ thể cân bằng trở lại
    (C + 51.61, C + 58.58, WIDE),    # 3 tập trung vào mặt sau: đùi sau, cơ mông
    (C + 64.39, C + 69.62, WIDE),    # 4 ví dụ: Romanian deadlift, hip thrust
    (C + 58.57, C + 64.38, WIDE),    # 5 đặc biệt: bài giúp lưng khoẻ, nhất là lưng trên
    (C + 70.55, C + 77.78, WIDE),    # 6 một bài vừa khoẻ lưng trên vừa mở ngực, giúp hết gù
    (C + 77.80, C + 78.64, WIDE),    # 7 đấy là face pull
]
FOCUS = {0: (0.55, 0.50), 1: (0.556, 0.433), 2: (0.40, 0.50)}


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
TAIL_S = 3.6
_END = timeline()[1] / FPS + TAIL_S


def _at(i, orig=None):
    """edit time inside piece i ('@' form): pieces 3-5 reuse neighbouring source seconds, so map within the piece only"""
    if orig is None:
        return f"@{piece_start(i):.3f}"
    for a_, b_, es, n, z, pi in timeline()[0]:
        if pi == i and a_ - 1e-6 <= orig <= b_ + 1e-6:
            return f"@{es + orig - a_:.3f}"
    return f"@{min(es for a_, b_, es, n, z, pi in timeline()[0] if pi == i and a_ >= orig - 1e-6):.3f}"


def _end(i):
    return f"@{piece_end(i):.3f}"


_T = timeline()[1] / FPS
# v2 (revision notes): Hook -> Assessment -> Explanation -> Exercise -> Conclusion. Every shot shows a problem, an
# assessment, a coach intervention or the movement itself; the coach is on camera only for the hook and two key lines.
# No freeze/zoompan, no reused shot, wide->close pairs on a different moment, ending on a montage, no logo card.
BROLL = [   # (t0, t1, clip, clip second, zoom, x, y, rotation)
    # piece 2 "về lâu dài... tập luyện đa dạng... cân bằng": coach on camera for the first line, then intervention
    (_at(2, B + 76.96), _at(2, B + 80.80), "raw/0173.mp4", 0.3, 1.6, 0.47, 0.45),        # coach sets the shoulders (side)
    (_at(2, B + 80.80), _at(2, B + 84.56), "raw/new4.mp4", 2.0, 1.00, 0.5, 0.5, "ccw"),   # coach squats alongside client
    (_at(2, B + 84.56), _end(2), "raw/new6.mp4", 8.0, 1.00, 0.5, 0.5),                    # coach + client goblet squat
    # piece 3 "toàn bộ phần mặt sau, đùi sau, cơ mông"
    (_at(3), _at(3, C + 52.89), "raw/0173.mp4", 9.6, 1.4, 0.47, 0.45),                 # coach explaining to the model
    (_at(3, C + 52.89), _at(3, C + 55.67), "raw/0175.mp4", 0.3, 1.25, 0.5, 0.45),        # the model's back, from behind
    (_at(3, C + 55.67), _end(3), "raw/new5.mp4", 2.0, 1.00, 0.5, 0.5, "ccw"),            # coach sets a client's hinge
    # piece 5 "bài tập giúp lưng khoẻ, đặc biệt lưng trên"
    (_at(5), _at(5, C + 61.47), "raw/new3.mp4", 1.0, 1.00, 0.5, 0.5, "ccw"),              # a back exercise (no label)
    (_at(5, C + 61.47), _end(5), "raw/0174.mp4", 7.6, 2.0, 0.60, 0.42),                  # close: coach's hand on upper back
    # piece 4 "ví dụ đùi sau: Romanian deadlift, hip thrust" -> close-ups, other reps
    (_at(4), _at(4, C + 66.31), "raw/rdl.mp4", 0.5, 1.00, 0.5, 0.5, "ccw"),               # RDL wide
    (_at(4, C + 66.31), _at(4, C + 68.30), "raw/rdl.mp4", 9.6, 1.6, 0.55, 0.58, "ccw"),   # RDL close, another rep
    (_at(4, C + 68.30), _end(4), "raw/new1.mp4", 10.0, 1.35, 0.5, 0.5, "cw"),             # hip thrust closer
    # piece 6 "một bài vừa khoẻ lưng trên vừa linh hoạt lồng ngực": coach states it, then the movement
    (_at(6), _at(6, C + 72.97), "raw/0092.mp4", 1.0, 1.00, 0.5, 0.5),                     # face pull wide (0175 is empty here)
    (_at(6, C + 72.97), _at(6, C + 74.87), "raw/0092.mp4", 4.0, 1.7, 0.5, 0.42),          # lưng trên -> close on upper back
    (_at(6, C + 74.87), _end(6), "raw/0092.mp4", 7.5, 1.00, 0.5, 0.5),                    # lồng ngực -> wide, arms open
    # piece 7 "đấy là face pull" + ending montage under the CTA
    (_at(7), f"@{_T + 1.0:.3f}", "raw/0092.mp4", 14.0, 1.45, 0.45, 0.42),                # coach guiding the face pull, close
    (f"@{_T + 1.0:.3f}", f"@{_T + 2.2:.3f}", "raw/rdl.mp4", 14.0, 1.00, 0.5, 0.5, "ccw"),  # coach watching the RDL
    (f"@{_T + 2.2:.3f}", f"@{_END:.3f}", "raw/0173.mp4", 5.2, 1.35, 0.50, 0.50),         # model standing tall after the cue
]
