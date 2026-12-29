---
name: hpf-talking-head
description: Dựng video talking head HLV Q&A (HT Private Fitness) cho TikTok/Reels 9:16 — cắt gọn, hook đảo lên đầu, phụ đề typing, text highlight kèm flash + SFX "digital snap beep", logo mờ và outro HT Fitness. Dùng khi nhân viên cần dựng video HLV nói chuyện với học viên (sức khoẻ, giấc ngủ, stress, so sánh bài tập).
---

# HPF — Talking head (HLV Q&A)

Mục tiêu: video 30–45 s, **câu trả lời/hook ở đầu**, mỗi video **một ý**. Giọng wellness: dùng "hỗ trợ", "có thể thử", không hứa kết quả. HLV hoặc bác sĩ duyệt mọi câu về sức khoẻ trước khi đăng.

## 1. Chọn nội dung (quan trọng nhất)
1. Chép lời bằng Whisper `turbo` (word timestamps, `language=vi`). Sửa lỗi ASR (tiếng ồn phòng gym làm sai nhiều): ghi các chỗ đoán vào danh sách "cần nghe lại".
2. **Bỏ câu hỏi dài của học viên**; thay bằng title chữ. Bỏ đoạn ngoài lề, đùa, lặp, "ờ/à/ừm".
3. Sắp xếp: **Hook (kết luận hoặc tip)** → vì sao (2–3 ý) → câu chốt. Đảo thứ tự các đoạn được, mỗi đoạn nên là một câu trọn vẹn.
4. Mục tiêu 30–45 s sau khi tăng tốc. Video dài hơn → tách thành 2 video.

## 2. Cắt tiếng — KHÔNG cắt ngang lời nói
- Cắt trên **khoảng lặng thật** (RMS 10 ms < 0.006 trong ≥ 60 ms), không cắt theo mốc thời gian Whisper (mốc cuối từ thường sớm hơn thực tế).
- Điểm kết: tìm khoảng lặng sau từ cuối (tối đa +0.65 s), rồi **thêm 0.12 s đuôi**. Câu cuối video: +0.45 s.
- Điểm đầu: lùi tới khoảng lặng trước từ đầu (tối đa −0.3 s).
- Mỗi đoạn có afade vào 10 ms, **ra 40 ms**. Không trừ thêm vào độ dài video.
- Kết thúc đoạn phải là một câu trọn nghĩa; không để câu treo (thiếu vị ngữ). Điểm bắt đầu không được lẫn từ cuối của câu trước.

## 3. Thông số hình/tiếng
- Ra 1080×1920, H.264 yuv420p 30 fps, AAC 192k 48 kHz, −14 LUFS, +faststart.
- A-roll tăng tốc 1.05× (`setpts=PTS/1.05`, `atempo=1.05`), B-roll không tăng tốc, B-roll tắt tiếng.
- Mỗi đoạn tự chỉnh gain về khoảng −20 dB; zoom xen kẽ 1.0 / 1.06 theo đoạn; `afftdn=nr=6:nf=-40`.
- Sáng: `eq=gamma=1.18:brightness=0.04:contrast=1.04:saturation=1.06`. Footage mờ thì thêm contrast 1.16 + `unsharp=5:5:1.0:5:5:0.0`.
- **Xuất cuối: CRF 13, preset slow (bước 1) → ghép logo + outro CRF 14, preset slow.** Bản draft: CRF 30 veryfast. Luôn gửi frame/draft duyệt trước, chỉ xuất cuối khi sếp nói OK.

## 4. Chữ (tất cả Montserrat)
- Quy ước chung: trắng hoặc vàng #FFD426, viền mờ đen (`\3c&H000000&\3a&H55&\bord4\blur6\shad0`), **không hộp, không viền cứng**.
- **Phụ đề**: giữa-dưới (MarginV 500), hiệu ứng typing từng từ (không con trỏ), 3–5 từ/cụm, giữa câu viết thường, thuật ngữ viết hoa đúng (Core, Squat, Leg Press, Carb...).
- **Title** 0–3.5 s: 2 dòng ở giữa khung, Montserrat Black vàng; dòng 1 lớn, từ nối nhỏ trắng ("hay", "nhưng", "ăn nhiều"), dòng 2 lớn. Dải đen mờ phía sau (band.png) để dễ đọc. Ví dụ: `NGỦ ÍT / nhưng / NGỦ NGON?`.
- **Highlight** (1.65 s, fade 120/150 ms) ở y=1130 (nhãn trắng nhỏ, Bold 52) và y=1215 (chữ vàng lớn, Black, cỡ tự co theo độ dài, tối đa 92). Đặt ngay trên phụ đề, dưới mặt HLV. Mỗi video 5–8 highlight, chọn **từ khoá của ý chính**; highlight bắt đầu 0.15 s trước từ khoá. Hai highlight không chồng nhau (cái trước kết thúc 0.05 s trước cái sau). Nhãn trên là chủ đề ("NGỦ THIẾU", "SQUAT", "LEG PRESS · LÝ DO 1"), chữ vàng là ý ("DỄ TÍCH MỠ").
- Khai báo trong cấu hình: `"highlights": [[chỉ_số_đoạn, "từ_khoá_viết_thường", "NHÃN TRÊN", "CHỮ VÀNG"], ...]`.

## 5. Hiệu ứng flash + âm thanh
- Mỗi highlight: nháy sáng trắng ~0.1 s (`eq=brightness=0.55` 0.05 s rồi `0.2` 0.06 s) trên hình, **chưa** vẽ text (text vẽ sau flash để không bị loá).
- Âm thanh: **Digital Snap Beep** (cắt từ video "Free Camera Sound Effects", ≈ 4.05–4.35 s, fade 3 ms vào / 60 ms ra, −3 dB), volume 0.9 tại mốc highlight. Không dùng tiếng chụp ảnh tự tạo.
- Có thể thêm Swish lúc chuyển khung và Pop-up lúc hiện hình giải phẫu (thư viện SFX HFI).

## 6. B-roll / cutaway
- HLV không thể hiện động tác trong lúc nói → chèn B-roll (tắt tiếng) 3.5–4 s đúng chỗ nhắc tên động tác, crop 9:16 gốc.
- Hook chia đôi trên/dưới để so sánh 2 bài tập: nửa trên bài A, nửa dưới bài B, nhãn nhỏ ở góc sau 3.5 s; hình giải phẫu viền vàng (cần có quyền sử dụng hình).

## 7. Logo + Outro
- Logo trắng HPF: rộng 190 px, độ mờ 40 %, giữa-dưới (y=1620, dưới phụ đề), hiện dần 0.3–0.8 s.
- Outro `HT-Fitness-Outro-Logo-do-2-hang.mp4` (6.5 s, Drive/INTRO & OUTTRO) nối cuối, nâng tiếng +10 dB (gốc rất nhỏ).

## 8. Checklist trước khi gửi
- [ ] Nghe từng điểm cắt: không cụt đầu/cuối từ, không dính từ câu trước.
- [ ] Câu mở đầu video là hook; câu cuối là câu chốt trọn nghĩa.
- [ ] Highlight đúng từ khoá, không chồng nhau, không che mặt.
- [ ] −14 LUFS, 1080×1920, 30 fps, logo mờ nhỏ, outro đủ.
- [ ] Danh sách câu Whisper nghe không chắc + câu sức khoẻ cần HLV duyệt gửi kèm.
- [ ] Hình/clip bên thứ ba (anatomy, SFX) có quyền sử dụng.
