from plan import *
from plan import _at
import plan as _p
FIX = {"gủ": "gù"}
FIX_AT = {}
KEY = []                       # revision notes: no gold highlight on single words
NO_BOX = True                  # no rounded boxes / panels anywhere
TITLE = dict(l1="DÁNG GÙ", l2="VÌ NGỒI NHIỀU?", **{"from": 0.2}, until=piece_end(1), y=330, s1=92, s2=92)
# plumb line on the real (moving) footage: the model is standing still while the coach checks her from behind
PLUMB = dict(t0=0.6, t1=piece_end(0), x=600, top=470, bottom=1700, pts=[(485, 548, "tai"), (585, 755, "vai"), (600, 1238, "hông"), (600, 1600, "gối")])
NOTES = []
TAIL = _p.TAIL_S
_t = timeline()[1] / 30
CTA = (_t + 0.6, _t + TAIL, "Đặt buổi thẩm định dáng đứng với HLV HT", 1640)
CAP_Y = 1640
WATERMARK = dict(path="assets/logo_ht_white.png", x=955, y=480, width=170, alpha=0.3)
CAP_CHARS = 30
SUB_EDIT = {}
SUBS = [
    (0.14, 2.40, "Nhiều người sẽ có phần lồng ngực"),
    (2.40, 3.30, "hơi đổ về phía trước,"),
    (3.32, 4.90, "nhìn dáng đứng bị gù."),
    (4.93, 7.05, "Để giải quyết vấn đề này,"),
    (7.07, 8.50, "về lâu dài,"),
    (8.51, 10.63, "mọi người cần một chế độ tập"),
    (10.65, 13.85, "giúp mọi nhóm cơ trên cơ thể"),
    (13.87, 15.63, "được tập đa dạng chuyển động,"),
    (15.65, 17.98, "để cơ thể khoẻ và cân bằng trở lại."),
    (18.03, 19.70, "Muốn xử lý tình trạng này,"),
    (19.71, 22.05, "nên tập trung vào toàn bộ mặt sau:"),
    (22.07, 24.95, "đùi sau và cơ mông."),
    (25.00, 27.88, "Ví dụ có các bài như"),
    (27.90, 30.18, "Romanian deadlift, hip thrust."),
    (30.23, 32.15, "Đặc biệt hơn,"),
    (32.17, 34.80, "hãy tập các bài giúp lưng khoẻ,"),
    (34.81, 35.98, "nhất là lưng trên."),
    (36.03, 38.42, "Có một bài tập"),
    (38.43, 40.32, "vừa giúp lưng trên khoẻ hơn,"),
    (40.33, 42.22, "vừa giúp lồng ngực linh hoạt hơn,"),
    (42.23, 43.20, "giúp cải thiện dáng gù –"),
    (43.22, 44.70, "đó là face pull."),
]
