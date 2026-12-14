from plan import *
from plan import _at, _end, Q
import plan as _p
FIX = {"gủ": "gù"}
FIX_AT = {}
KEY = []
NO_BOX = True
CAP_Y = 1640
E = lambda i, t: float(_at(i, t)[1:])
TITLE = dict(l1="DÁNG GÙ", l2="VÌ NGỒI NHIỀU?", **{"from": 0.25}, until=E(0, 29.60), y=330, s1=92, s2=92)
import json as _json
CHAIN = dict(t0=E(0, 29.90), t1=E(0, 33.25), clip_t0=E(0, 29.60), track=_json.load(open("track_hook.json")),
             plumb_x=590, label_side=-1,
             pts=[(570, 548, "tai"), (518, 676, "cổ"), (604, 792, "vai"), (590, 1240, "hông")])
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
    (0, 27.24, 28.02, "Cuộc sống hiện tại"),
    (0, 28.04, 29.55, "hầu như mọi người đều sẽ ngồi nhiều."),
    (0, 29.60, 31.04, "Và hệ quả của nó là"),
    (0, 31.06, 33.34, "mọi người sẽ có phần lồng ngực"),
    (0, 33.36, 34.22, "hơi đổ về phía trước,"),
    (0, 34.24, 35.40, "hay là mọi người hay gọi"),
    (0, 35.42, 36.64, "dân dã với nhau là"),
    (0, 36.66, 38.10, "trông dáng đứng bị gù."),
    (1, B + 73.84, B + 75.36, "Và để giải quyết vấn đề này,"),
    (1, B + 75.38, B + 76.94, "chắc chắn là về lâu về dài"),
    (2, B + 76.96, B + 78.00, "thì mọi người cần phải có"),
    (2, B + 78.02, B + 79.14, "một chế độ tập luyện làm sao"),
    (2, B + 79.16, B + 80.85, "để cho tất cả các nhóm cơ"),
    (2, B + 81.44, B + 82.76, "trên cơ thể của mọi người"),
    (2, B + 82.78, B + 84.54, "tập luyện đa dạng các chuyển động,"),
    (2, B + 84.56, B + 85.66, "để giúp cơ thể của mọi người"),
    (2, B + 85.68, B + 86.92, "khoẻ mạnh và cân bằng trở lại."),
    (3, C + 51.63, C + 52.87, "Và để xử lý vấn đề này"),
    (3, C + 52.89, C + 54.19, "thì mọi người nên tập trung vào"),
    (3, C + 54.21, C + 55.65, "toàn bộ phần mặt sau,"),
    (3, C + 55.67, C + 57.81, "bao gồm phần đùi sau,"),
    (3, C + 57.83, C + 58.58, "cơ mông."),
    (3, C + 64.41, C + 66.29, "Ví dụ như với phần đùi sau"),
    (3, C + 66.31, C + 67.29, "thì mọi người sẽ có"),
    (3, C + 67.31, C + 68.35, "Romanian deadlift,"),
    (3, C + 68.37, C + 69.62, "có hip thrust."),
    (3, C + 58.59, C + 59.95, "Và đặc biệt hơn nữa,"),
    (3, C + 59.97, C + 61.45, "đấy là hãy tập các bài tập"),
    (3, C + 61.47, C + 63.15, "giúp phần lưng của mọi người khoẻ,"),
    (3, C + 63.17, C + 64.38, "đặc biệt là phần lưng trên."),
    (3, C + 70.55, C + 71.63, "Và đặc biệt có một bài tập"),
    (3, C + 71.65, C + 72.95, "có thể xử lý cho mọi người"),
    (3, C + 72.97, C + 74.85, "vừa làm khoẻ phần lưng phía trên,"),
    (3, C + 74.87, C + 76.75, "vừa tăng độ linh hoạt của lồng ngực,"),
    (3, C + 76.77, C + 77.75, "giúp mọi người hết bị gù,"),
    (3, C + 77.77, C + 78.75, "đấy là face pull."),
    (3, C + 79.17, C + 80.67, "Đây cũng có thể gọi là bài tập thần thánh"),
    (3, C + 80.69, C + 82.10, "dành cho những người có tình trạng gù."),
]
SFX = [(0.0, "sfx/riser.wav", -4)] + [(F(t) - 0.02, "sfx/shutter.wav", -5) for t in (58.59, 67.31, 69.07, 78.19)]
SUBS = [(E(i, a), E(i, b) + 0.02, t) for i, a, b, t in _S]
