from plan import *
FIX = {"rũi": "duỗi", "Rũi": "duỗi", "rỗi": "duỗi", "trậu": "chậu", "vệnh": "vểnh", "Bô": "vô", "mechanic": ""}
FIX_AT = {26.86: "cuộc", round(B + 20.50, 2): "phía"}
KEY = ["lưng dưới", "võng lưng", "ngồi nhiều", "gù", "duỗi gối", "duỗi thẳng hết cái gối", "mông", "ngồi quá lâu", "đau"]
TITLE = dict(l1="NGỒI CẢ NGÀY", l2="ĐAU LƯNG DƯỚI?", until=piece_end(1), y=1080)
NOTE_Y = 300
NOTES = [(piece_start(3) + 0.3, piece_end(3), "duỗi gối hết cỡ = khoá gối"),
         (piece_start(5) + 0.4, piece_end(5), "ngực đổ về trước → dáng gù"),
         (piece_start(9) + 0.3, piece_end(9), "mông vểnh ra sau → võng lưng")]
TAIL = 3.4
_t = timeline()[1] / 30
SAFETY = (piece_start(14), _t + TAIL, "Đau lan xuống chân, tê chân → nên đi khám trước", 1330)
CTA = (_t - 0.4, _t + TAIL, "Bạn ngồi mấy tiếng mỗi ngày? Comment để HLV góp ý", 1180)
WATERMARK = dict(path="assets/logo_ht_white.png", x=955, y=480, width=170, alpha=0.3)
CAP_CHARS = 30
