# HPF talking head (person-edited look), video 2: "Ngồi 1 tiếng là lưng căng? 2 động tác ngay văn phòng" -- 0174 only.
# Cut: crew talk 1:41-1:58 (the coach re-recorded the tip as voice-over), "các bạn" slip 2:20-2:22, "3 set hoặc là dùng".
import json, os
B = 10000
WIDE, MED, CLOSE = 1.35, 1.7, 2.1
PIECES = [
    (B + 56.60, B + 61.22, MED),     # 0 HOOK: mọi người luôn cảm thấy phần thắt lưng này bị căng, do ngồi nhiều
    (B + 90.50, B + 97.12, WIDE),    # 1 muốn ngay lập tức thấy dáng đứng thay đổi... có một số tip sau
    (B + 118.16, B + 125.12, MED),   # 2 đầu tiên, giãn bớt phần đùi sau bằng bài giãn cơ thực hiện được
    (B + 125.24, B + 132.32, MED),   # 3 ngay văn phòng; quan trọng nhất: giữ thẳng hoàn toàn đầu gối
    (B + 132.72, B + 138.42, MED),   # 4 tiếp theo, giãn phần lồng ngực, các nhóm cơ phía trước
    (B + 139.06, B + 139.98, MED),   # 5 mọi người có thể chuẩn bị
    (B + 143.30, B + 147.42, MED),   # 6 thêm một số dụng cụ như dây band, ngay tại văn phòng
    (B + 147.40, B + 152.90, MED),   # 7 tần suất: ngồi một tiếng thì đứng lên thực hiện các bài này
    (B + 155.36, B + 158.12, MED),   # 8 khoảng 3-4 lần, mỗi lần 30 giây, 45 giây
    (B + 158.12, B + 163.12, MED),   # 9 ngay lập tức cơ thể được thả lỏng và cân bằng hơn
]
FOCUS = {0: (0.42, 0.50), **{i: (0.33, 0.50) for i in range(2, 10)}}
BROLL = []      # hamstring stretch + chest stretch with a band: the owner will send them (coach on camera until then)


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
