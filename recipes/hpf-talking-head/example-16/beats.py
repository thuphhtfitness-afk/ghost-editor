from plan import *
FIX = {"đuôi": "đùi", "ben": "band", "-4": ""}
FIX_AT = {round(B + 155.68, 2): "3-4"}
KEY = ["thắt lưng", "căng", "ngồi nhiều", "đùi sau", "giữ thẳng", "đầu gối", "lồng ngực", "dây band", "một tiếng", "30 giây", "45 giây", "thả lỏng"]
TITLE = dict(l1="NGỒI 1 TIẾNG LÀ LƯNG CĂNG?", l2="2 ĐỘNG TÁC NGAY VĂN PHÒNG", until=piece_end(1), y=1080)
NOTE_Y = 300
NOTES = [(piece_start(2) + 0.3, piece_end(3), "1 · Giãn đùi sau · giữ thẳng gối"),
         (piece_start(4) + 0.3, piece_end(6), "2 · Giãn ngực · dùng dây band"),
         (piece_start(7) + 0.3, piece_end(8), "Ngồi 1 tiếng → đứng lên 3–4 lần × 30–45 giây")]
TAIL = 3.2
_t = timeline()[1] / 30
SAFETY = (piece_start(9), _t + TAIL, "Đau lan xuống chân, tê chân → đi khám trước khi tập", 1330)
CTA = (_t - 0.4, _t + TAIL, "Lưu lại, chiều nay làm thử", 1180)
WATERMARK = dict(path="assets/logo_ht_white.png", x=955, y=480, width=170, alpha=0.3)
CAP_CHARS = 30
