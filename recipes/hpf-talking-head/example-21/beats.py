from plan import *
from plan import _at, _end, Q
import plan as _p
FIX = {"gủ": "gù"}
FIX_AT = {}
KEY = []
NO_BOX = True
CAP_Y = 1640
E = lambda i, t: float(_at(i, t)[1:])
TITLE = dict(l1="DÁNG GÙ", l2="VÌ NGỒI NHIỀU?", **{"from": 0.2}, until=E(0, 29.60), y=330, s1=92, s2=92)
PLUMB = dict(t0=E(0, 29.9), t1=E(0, 34.24), x=600, top=470, bottom=1700,
             pts=[(485, 548, "tai"), (585, 755, "vai"), (600, 1238, "hông"), (600, 1600, "gối")])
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
    (0, 25.10, 26.80, "Thông thường thì chúng ta"),
    (0, 26.86, 28.02, "ở cuộc sống hiện tại"),
    (0, 28.04, 29.55, "hầu như mọi người đều sẽ ngồi nhiều."),
    (0, 29.60, 31.04, "Và hệ quả của nó là"),
    (0, 31.06, 33.34, "mọi người sẽ có phần lồng ngực"),
    (0, 33.36, 34.22, "hơi đổ về phía trước,"),
    (0, 34.24, 35.40, "hay là mọi người hay gọi"),
    (0, 35.42, 36.64, "dân dã với nhau là"),
    (0, 36.66, 38.10, "trông dáng đứng bị gù."),
    (1, B + 73.84, B + 75.36, "Và để giải quyết vấn đề này,"),
    (1, B + 75.38, B + 76.94, "chắc chắn là về lâu về dài"),
    (1, B + 76.96, B + 78.00, "thì mọi người cần phải có"),
    (1, B + 78.02, B + 79.14, "một chế độ tập luyện làm sao"),
    (1, B + 79.16, B + 80.85, "để cho tất cả các nhóm cơ"),
    (1, B + 81.44, B + 82.76, "trên cơ thể của mọi người"),
    (1, B + 82.78, B + 84.54, "tập luyện đa dạng các chuyển động,"),
    (1, B + 84.56, B + 85.66, "để giúp cơ thể của mọi người"),
    (1, B + 85.68, B + 86.92, "khoẻ mạnh và cân bằng trở lại."),
    (2, C + 51.63, C + 52.87, "Và để xử lý vấn đề này"),
    (2, C + 52.89, C + 54.19, "thì mọi người nên tập trung vào"),
    (2, C + 54.21, C + 55.65, "toàn bộ phần mặt sau,"),
    (2, C + 55.67, C + 57.81, "bao gồm phần đùi sau,"),
    (2, C + 57.83, C + 58.58, "cơ mông."),
    (2, C + 64.41, C + 66.29, "Ví dụ như với phần đùi sau"),
    (2, C + 66.31, C + 67.29, "thì mọi người sẽ có"),
    (2, C + 67.31, C + 68.35, "Romanian deadlift,"),
    (2, C + 68.37, C + 69.62, "có hip thrust."),
    (2, C + 58.59, C + 59.95, "Và đặc biệt hơn nữa,"),
    (2, C + 59.97, C + 61.45, "đấy là hãy tập các bài tập"),
    (2, C + 61.47, C + 63.15, "giúp phần lưng của mọi người khoẻ,"),
    (2, C + 63.17, C + 64.38, "đặc biệt là phần lưng trên."),
    (2, C + 70.55, C + 71.63, "Và đặc biệt có một bài tập"),
    (2, C + 71.65, C + 72.95, "có thể xử lý cho mọi người"),
    (2, C + 72.97, C + 74.85, "vừa làm khoẻ phần lưng phía trên,"),
    (2, C + 74.87, C + 76.75, "vừa tăng độ linh hoạt của lồng ngực,"),
    (2, C + 76.77, C + 77.75, "giúp mọi người hết bị gù,"),
    (2, C + 77.77, C + 78.75, "đấy là face pull."),
    (2, C + 79.17, C + 80.67, "Đây cũng có thể gọi là bài tập thần thánh"),
    (2, C + 80.69, C + 82.10, "dành cho những người có tình trạng gù."),
]
SUBS = [(E(i, a), E(i, b) + 0.02, t) for i, a, b, t in _S]
