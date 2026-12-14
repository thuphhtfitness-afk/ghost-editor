from plan import *
FIX = {"gủ": "gù", "Romanian": "romanian"}
FIX_AT = {round(C + 30.31, 2): "để", round(C + 34.09, 2): "phòng", round(C + 65.95, 2): "đùi",
          round(C + 80.29, 2): "", round(C + 80.51, 2): ""}
KEY = ["lưng trên", "lồng ngực", "gù", "đùi sau", "cơ mông", "mặt sau", "face pull", "hip thrust", "romanian deadlift",
       "thay đổi lối sống", "vận động nhiều hơn", "cân bằng"]
TITLE = dict(l1="DÁNG GÙ VÌ NGỒI NHIỀU?", l2="TẬP GÌ ĐỂ CẢI THIỆN", until=piece_end(0), y=1080)
NOTE_Y = 300
NOTES = [(piece_start(3) + 0.3, piece_end(3), "Khoẻ mặt sau: đùi sau + cơ mông"),
         (piece_start(4) + 0.3, piece_end(4), "Khoẻ lưng trên"),
         (piece_start(5) + 0.3, to_edit(C + 68.25), "Romanian deadlift · khoẻ đùi sau"),
         (to_edit(C + 68.30), piece_end(5), "Hip thrust · khoẻ cơ mông"),
         (piece_start(6), piece_end(7), "Face pull · khoẻ lưng trên, mở ngực")]
TAIL = 3.2
_t = timeline()[1] / 30
SAFETY = (piece_start(7), _t + TAIL, "Mới tập, đang đau lưng → để HLV chọn bài trước", 1330)
CTA = (_t - 0.4, _t + TAIL, "Đặt buổi thẩm định dáng đứng với HLV HT", 1180)
WATERMARK = dict(path="assets/logo_ht_white.png", x=955, y=480, width=170, alpha=0.3)
CAP_CHARS = 30
