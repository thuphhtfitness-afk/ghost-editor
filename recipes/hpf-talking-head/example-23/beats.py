from plan import *
from plan import _at, _end, Q
import plan as _p
FIX = {"gủ": "gù", "rũi": "duỗi", "trậu": "chậu"}
FIX_AT = {}
KEY = []
NO_BOX = True
CAP_Y = 1640
E = lambda i, t: float(_at(i, t)[1:])
TITLE = dict(l1="DÁNG GÙ", l2="VÌ NGỒI NHIỀU?", **{"from": 0.1}, until=E(1, 22.72), y=330, s1=92, s2=92)
import json as _json
_P = lambda i: float(_at(i)[1:])
_PE = lambda i: float(_end(i)[1:])
CHAINS = [
    dict(t0=_P(1) + 0.25, t1=_PE(1), clip_t0=_P(1), track=_json.load(open("track_p1.json")), plumb_x=612, label_side=-1,
         pts=[(578, 439, "hông"), (594, 850, "gối"), (600, 1139, "cổ chân")]),
    dict(t0=E(2, 29.90), t1=E(2, 33.25), clip_t0=E(2, 29.60), track=_json.load(open("track_hook.json")), plumb_x=590,
         label_side=-1, pts=[(570, 548, "tai"), (518, 676, "cổ"), (604, 792, "vai"), (590, 1240, "hông")]),
    dict(t0=E(7, 52.30), t1=_PE(7), plumb_x=507, label_side=-1, pts=[(507, 1170, "gót chân")]),
    dict(t0=_P(10) + 0.15, t1=_PE(10), plumb_x=585, label_side=-1,
         pts=[(560, 507, "hông"), (547, 880, "gối"), (573, 1120, "cổ chân")]),
]
_T = timeline()[1] / 30
TAIL = _p.TAIL_S
NOTE_Y = 330
F = lambda t: float(Q(t)[1:])
NOTES = [   # small exercise names, only while that exercise is on screen and once it has been named (or is the row)
    (F(58.59), F(63.97), "Seated Cable Row"),
    (F(67.31), F(68.37), "Romanian Deadlift"),
    (F(69.07), F(70.21), "Hip Thrust"),
    (F(78.19), F(79.40), "Face Pull"),
]
CTA = (_T + 0.2, _T + TAIL, "Đặt buổi thẩm định dáng đứng với HLV HT", 1640)
WATERMARK = dict(path="assets/logo_ht_white.png", x=955, y=480, width=170, alpha=0.3)
# subtitles = what the coach actually says (only "cái" fillers dropped, ASR slips fixed); no substituted words
_S = [
    (0, 19.99, 21.16, "Để trông chân thẳng hơn,"),
    (1, 21.18, 23.34, "mọi người sẽ duỗi gối hết cỡ,"),
    (1, 23.36, 25.08, "quá với mức bình thường của nó."),
    (2, 27.24, 28.02, "Cuộc sống hiện tại"),
    (2, 28.04, 29.55, "hầu như mọi người đều sẽ ngồi nhiều."),
    (2, 29.60, 31.04, "Và hệ quả của nó là"),
    (2, 31.06, 33.34, "mọi người sẽ có phần lồng ngực"),
    (2, 33.36, 34.22, "hơi đổ về phía trước,"),
    (2, 34.24, 35.40, "hay là mọi người hay gọi"),
    (2, 35.42, 36.64, "dân dã với nhau là"),
    (2, 36.66, 38.10, "trông dáng đứng bị gù."),
    (3, 38.56, 40.28, "Và khi mà bị gù như thế này,"),
    (4, 40.30, 41.32, "thì ví dụ mọi người"),
    (4, 41.34, 42.24, "có thể thử test ở nhà."),
    (5, 42.26, 43.34, "Ngay khi mà lồng ngực"),
    (5, 43.36, 44.24, "của mọi người gù xuống"),
    (6, 44.26, 46.32, "thì phần xương chậu của mọi người"),
    (6, 46.34, 47.86, "nó đổ ra phía trước,"),
    (6, 47.88, 48.96, "thì xương chậu của mọi người"),
    (6, 48.98, 50.26, "nó cũng sẽ vặn ra phía sau."),
    (7, 50.28, 52.28, "Và khiến cho toàn bộ trọng tâm"),
    (7, 52.30, 53.36, "của mọi người bị dồn"),
    (7, 53.38, 54.00, "ra phía gót chân."),
    (8, 54.02, 56.36, "Và để sinh tồn với tình trạng này"),
    (8, 56.38, 58.38, "thì mọi người sẽ có xu hướng là"),
    (9, 59.20, 60.70, "duỗi thẳng hết gối này ra,"),
    (9, 60.72, 62.58, "đùi trước của mọi người sẽ hơi gồng,"),
    (9, 62.60, 63.46, "duỗi thẳng hết gối ra"),
    (10, 63.48, 65.38, "và để trọng tâm dồn ngược lại"),
    (10, 65.40, 65.90, "vào phía trước"),
    (10, 65.92, 67.64, "để cho cơ thể của mình nó cân bằng."),
    (11, 67.66, 70.22, "Và điều này thì dẫn đến một việc là"),
    (12, 70.24, 71.62, "rõ ràng khi mà mọi người"),
    (12, 71.64, 72.54, "gồng hết cỡ như thế này"),
    (12, 72.56, 74.50, "thì trọng tâm của mọi người"),
    (12, 74.52, 75.92, "cảm giác là sẽ hơi đổ về phía trước."),
    (13, B + 73.84, B + 75.36, "Và để giải quyết vấn đề này,"),
    (13, B + 75.38, B + 76.94, "chắc chắn là về lâu về dài"),
    (14, B + 76.96, B + 78.00, "thì mọi người cần phải có"),
    (14, B + 78.02, B + 79.14, "một chế độ tập luyện làm sao"),
    (14, B + 79.16, B + 80.85, "để cho tất cả các nhóm cơ"),
    (14, B + 81.44, B + 82.76, "trên cơ thể của mọi người"),
    (14, B + 82.78, B + 84.54, "tập luyện đa dạng các chuyển động,"),
    (14, B + 84.56, B + 85.66, "để giúp cơ thể của mọi người"),
    (14, B + 85.68, B + 86.92, "khoẻ mạnh và cân bằng trở lại."),
    (15, C + 51.63, C + 52.87, "Và để xử lý vấn đề này"),
    (15, C + 52.89, C + 54.19, "thì mọi người nên tập trung vào"),
    (15, C + 54.21, C + 55.65, "toàn bộ phần mặt sau,"),
    (15, C + 55.67, C + 57.81, "bao gồm phần đùi sau,"),
    (15, C + 57.83, C + 58.58, "cơ mông."),
    (15, C + 64.41, C + 66.29, "Ví dụ như với phần đùi sau"),
    (15, C + 66.31, C + 67.29, "thì mọi người sẽ có"),
    (15, C + 67.31, C + 68.35, "Romanian deadlift,"),
    (15, C + 68.37, C + 69.62, "có hip thrust."),
    (15, C + 58.59, C + 59.95, "Và đặc biệt hơn nữa,"),
    (15, C + 59.97, C + 61.45, "đấy là hãy tập các bài tập"),
    (15, C + 61.47, C + 63.15, "giúp phần lưng của mọi người khoẻ,"),
    (15, C + 63.17, C + 64.38, "đặc biệt là phần lưng trên."),
    (15, C + 70.55, C + 71.63, "Và đặc biệt có một bài tập"),
    (15, C + 71.65, C + 72.95, "có thể xử lý cho mọi người"),
    (15, C + 72.97, C + 74.85, "vừa làm khoẻ phần lưng phía trên,"),
    (15, C + 74.87, C + 76.75, "vừa tăng độ linh hoạt của lồng ngực,"),
    (15, C + 76.77, C + 77.75, "giúp mọi người hết bị gù,"),
    (15, C + 77.77, C + 78.75, "đấy là face pull."),
    (15, C + 79.17, C + 80.01, "Đây cũng có thể gọi là"),
    (15, C + 80.03, C + 80.67, "bài tập thần thánh"),
    (15, C + 80.69, C + 81.23, "dành cho những người"),
    (15, C + 81.25, C + 82.10, "có tình trạng gù."),
]
# sound effects UNDER the voice (owner: no pause, no mute, never louder than the voice)
SFX = ([(0.0, "sfx/riser.wav", -14)] + [(c["t0"] + 0.3, "sfx/click.wav", -14) for c in CHAINS]
       + [(F(t) - 0.02, "sfx/shutter.wav", -7) for t in (58.59, 67.31, 69.07, 78.19)])
SUBS = [(E(i, a), E(i, b) + 0.02, t) for i, a, b, t in _S]
# split frame (both stills on white: hunched above, upright below, same direction): captions in near-black there
CAP_DARK = [(float(_at(2, 36.66)[1:]), _PE(3))]
