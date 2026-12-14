from plan import *
from plan import _at
FIX = {"gủ": "gù"}
FIX_AT = {}
KEY = ["lồng ngực", "gù", "đùi sau", "cơ mông", "mặt sau", "lưng trên", "face pull", "hip thrust", "romanian deadlift", "cân bằng"]
TITLE = dict(l1="DÁNG GÙ VÌ NGỒI NHIỀU?", l2="TẬP GÌ ĐỂ CẢI THIỆN", **{"from": 2.6}, until=piece_end(1) + 1.2, y=1150)
PLUMB = dict(t0=0.15, t1=2.7, x=600, top=470, bottom=1700, pts=[(485, 548, "tai"), (585, 755, "vai"), (600, 1238, "hông"), (600, 1600, "gối")])
NOTES = [(0.15, 2.7, "Đứng nghiêng trước gương: tai – vai – hông – gối có thẳng hàng?")]  # replaced below

NOTE_Y = 300
NOTES = NOTES + [(piece_start(3) + 0.3, piece_end(3), "Khoẻ mặt sau: đùi sau + cơ mông"),
         (piece_start(4) + 0.2, float(_at(4, C + 68.25)[1:]), "Romanian deadlift · khoẻ đùi sau"),
         (float(_at(4, C + 68.30)[1:]), piece_end(4), "Hip thrust · khoẻ cơ mông"),
         (piece_start(5) + 0.3, piece_end(5), "Khoẻ lưng trên"),
         (piece_start(7), piece_end(7) + 3.0, "Face pull · khoẻ lưng trên, mở ngực")]
TAIL = 3.2
_t = timeline()[1] / 30
SAFETY = (piece_start(7), _t + TAIL, "Mới tập, đang đau lưng → để HLV chọn bài trước", 1330)
CTA = (_t - 0.3, _t + TAIL, "Đặt buổi thẩm định dáng đứng với HLV HT", 1180)
WATERMARK = dict(path="assets/logo_ht_white.png", x=955, y=480, width=170, alpha=0.3)
CAP_CHARS = 30
