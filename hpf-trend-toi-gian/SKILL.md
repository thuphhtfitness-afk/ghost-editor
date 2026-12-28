---
name: hpf-trend-toi-gian
description: Quy trình dựng video HPF "trend / sửa lỗi" phong cách tối giản tự nhiên (A-roll HLV + B-roll muted, title giữa khung, phụ đề typing, cảnh trám minh hoạ). Ví dụ chuẩn - "Trend kê tạ mũi chân khi tập Split Squat". Nhân viên làm theo từng bước để ra video giống hệt.
---

# HPF – Video trend phong cách tối giản (bản chuẩn v3)

Ví dụ gốc: `SplitSquat_KeTaMuiChan_Clean_9x16_v3.mp4` (89,6 s). Áp dụng cho mọi video HLV giải thích 1 lỗi/trend trong phòng tập (A-roll có tiếng + vài cảnh B-roll).

## 0. Nguyên tắc (không được phá)
- Tối giản, tự nhiên, **không bán hàng**: không sticker/icon/biểu đồ phức tạp/flash/chuyển màu/CTA/nhạc (hoặc nhạc −28 dB).
- Chữ: **Montserrat**, trắng + **outer glow đen mềm**. **Cấm** hộp nền/pill đen, **cấm** viền cứng.
- Luôn **gửi ảnh frame cho sếp duyệt trước**, chỉ xuất bản cuối khi được OK. Bản nháp xuất `-crf 30 -preset veryfast`.
- Nội dung sức khoẻ dùng chữ "hỗ trợ", không hứa chữa bệnh; HLV duyệt các nhận định chuyên môn.
- Không dùng clip chửi thề / NG / cười đùa. Ghi sẵn trong brief clip nào **cấm** (vd 0290, 0291, 0292 ngoài đoạn cho phép, 0293 giây 0–2 "Nói lại đi").
- Luôn map đúng luồng: `-map 0:v:0 -map 0:a:0` (file DJI có thêm luồng data/mjpeg).

## 1. Nguồn và cấu trúc
| Vai trò | Dùng | Ghi chú |
|---|---|---|
| A-roll | clip HLV nói (vd 0293) | giữ tiếng; nguồn 1728×3072 HEVC 59.94 fps |
| B-roll | clip chân/tạ (vd 0294, 0292 đoạn cho phép) | **tắt tiếng 100%** (`-an`) |

Timeline mẫu (giây theo A-roll gốc):
1. HOOK 12–19 (bản v3 bắt đầu 15.9 để bỏ "Ok em thử", vào thẳng câu "…đứng không vững ấy")
2. CÂU HỎI 3–12 + B-roll 0294 (1–5.5 s) phủ ~4.5 s đầu
3. Ý1 20–35 – tag "1. Mất Tripod Foot"
4. Ý2 36–56 – tag "2. Hạn chế cổ chân"
5. Ý3 57–79 + B-roll 0294 (7–10 s) phủ 3 s – tag "3. Chân sau gánh lực"
6. Ý4 + CHỐT 82–112 – tag "Thay bằng: B-Stance / RDL"; bỏ câu "Hãy subscribe…" ở cuối (watermark ASR).

B-roll hook: chọn đoạn **bàn chân trượt / mất thăng bằng rõ nhất** (0292 giây 32.0–33.9), đặt từ giây 1.1 của video; bỏ khung vuốt tóc.

## 2. Chuẩn bị
```bash
# tải/đặt file vào raw/ ; chép lời (Whisper turbo cho tiếng Việt, small hay sai)
ffmpeg -i raw/D0293.MP4 -map 0:a:0 -ac 1 -ar 16000 a293.wav
python3 -c "import whisper,json;m=whisper.load_model('turbo');r=m.transcribe('a293.wav',language='vi',word_timestamps=True);json.dump(r,open('t293t.json','w'),ensure_ascii=False)"
```
Font: Montserrat chỉ có dạng biến thiên woff2 → tạo TTF tĩnh bằng fontTools (ghép latin + latin-ext + vietnamese để không mất dấu):
```python
from fontTools.ttLib import TTFont; from fontTools.varLib import instancer; from fontTools.merge import Merger
# woff2 lấy từ npm: @fontsource-variable/montserrat  (files/montserrat-{latin,latin-ext,vietnamese}-wght-normal.woff2)
# với từng weight: SemiBold=600, Bold=700, ExtraBold=800, Black=900
# instantiateVariableFont(f,{"wght":w}) -> Merger().merge([...]) -> đổi name ID 1/4/16 = "Montserrat SemiBold" ... (để libass gọi đúng tên)
```
Dùng `ass=sub.ass:fontsdir=fonts`.

## 3. Cắt dựng A-roll
1. Lấy mốc từng từ từ Whisper (`word_timestamps`). **Bỏ**: "ờ/à/ừm", từ lặp liền nhau ("còn còn"), khoảng lặng **> 0.3 s**.
2. Cắt theo cụm từ liên tục (gap ≤ 0.3 s gộp một cụm). Đệm **đầu −0.06 s, đuôi +0.22 s** (đuôi không vượt quá `từ kế tiếp −0.03`) → không cụt âm cuối, không chồng tiếng.
3. Mỗi cụm xuất riêng: crop zoom nhẹ (đoạn đổi ý Ý2, Ý4, Ý... dùng 1.06 luân phiên), scale 1080×1920, 30 fps, fade âm 10 ms hai đầu:
```bash
ffmpeg -ss S -to E -i raw/D0293.MP4 -map 0:v:0 -map 0:a:0 \
 -vf "crop=iw/1.06:ih/1.06,scale=1080:1920,setsar=1,fps=30" \
 -af "volume=GAINdB,afade=t=in:d=0.01,afade=t=out:st=DUR-0.012:d=0.01" \
 -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 seg/NN.mp4
```
   `GAIN` chỉ cho giọng nữ (đoạn 3–19 s): = mean_volume(HLV) − mean_volume(nữ) (v3: +7.9 dB, tối đa +9). Giọng HLV GAIN = 0.
4. Nối bằng concat demuxer (`-c copy`) → `base.mp4`.
5. **Tốc độ 1.05× chỉ cho A-roll**: `setpts=PTS/1.05` + `atempo=1.05` (giữ cao độ). Mọi mốc chữ/overlay tính **chia 1.05**; B-roll không tăng tốc.

## 4. B-roll
```bash
ffmpeg -ss A -to B -i raw/D0294.MP4 -map 0:v:0 -vf "scale=1080:1920,setsar=1,fps=30" -c:v libx264 -crf 16 -pix_fmt yuv420p -an b.mp4
```
Chèn bằng `setpts=PTS-STARTPTS+T/TB` rồi `overlay=eof_action=pass:repeatlast=0`. Không dùng chuyển cảnh, cắt cứng.

## 5. Chữ (ASS/libass, PlayRes 1080×1920)
Hiệu ứng glow dùng chung cho **mọi** chữ: `\3c&H000000&\3a&H55&\bord4\blur6\shad0` (tuyệt đối không `BorderStyle=3`).

**Title (0 – 3.5 s) – giữa khung, trải ngang**
- Dải tối: PNG 1080×1920, hình chữ nhật y 800–1120 alpha 225, Gaussian blur 55 → overlay `enable='between(t,0,3.5)'` (đen blur trên/dưới).
- Dòng 1 `KÊ TẠ MŨI CHÂN`: Montserrat **Black** 172, vàng `#FFD426` (ASS `&H26D4FF&`), `\an5\pos(540,900)`, vào t=0, `\fad(120,150)`.
- Dòng 2 `để` (trắng, 92) + `SPLIT SQUAT?` (Black 172, vàng): `\an5\pos(540,1035)`, vào **t=0.25 s**.
- Hai dòng sát nhau (cách tâm 135 px). Tắt trước khi chuyển sang cảnh hai người đứng.

**Phụ đề** – Montserrat SemiBold 76, trắng, `Alignment=2`, `MarginV=500` (giữa–dưới, trong vùng an toàn Reels/TikTok), căn giữa.
- Ngắt **3–5 từ**/cụm theo nghĩa (không để cụm lẻ kiểu "ấy cho", "là với"); không viết hoa giữa câu ("này mà", không "này Mà"); thuật ngữ viết đúng: Split Squat, Tripod Foot, Hip Hinge, B-Stance, RDL, single-leg. Từ khoá tô vàng nhạt `&H9EE9FF&`.
- **Typing theo lời**: mỗi từ hiện đúng lúc phát âm. Dựng bằng nhiều Dialogue: từ thứ k hiện = các từ 0..k hiển thị + phần còn lại `{\alpha&HFF&}` (trong suốt) → bố cục cố định, chữ không giật ngang. Không con trỏ, không bounce, **không tách từng ký tự** (hỏng dấu tiếng Việt).

**Tag ý chính** – Montserrat Bold 72, `\an8\pos(540,150)`, hiện 4.6 s, typing mỗi từ cách 0.2 s, cùng glow.

**Sửa lỗi ASR phổ biến**: "đang hốt→đang hot", "thêm tặng→kê thêm tạ", "kỳ chính→cốt lõi", "gặp→gập", "vối→gối", "b-stand→B-Stance", "rl→RDL". Luôn để HLV đọc lại phụ đề.

## 6. Cảnh trám minh hoạ (ví dụ Tripod Foot)
- Thời điểm: từ lúc HLV nói "Tripod Foot" (mốc từ trong transcript, −0.1 s), dài **3.8 s**; tiếng HLV vẫn chạy.
- Khung tối bo góc (x 90–990, y 330–1350, nền `#0E1014` alpha 236), tiêu đề nhỏ "Tripod Foot", hình bàn chân tối giản nét mảnh trắng 45 %.
- 3 chấm vàng `#FFD426` hiện lần lượt (+0.0 gót chân, +0.5 gót, +1.2 gốc ngón cái, +1.9 gốc ngón út, +2.5 nối tam giác vàng). Nhãn trắng Montserrat Bold 44, **nhãn nằm gọn trong khung** (kiểm tra không tràn mép).
- Vẽ bằng PIL (supersample ×2) rồi overlay PNG có `enable='between(t,a,b)'`, đặt **trước** `ass` để phụ đề nằm trên cùng.

## 7. Ghép và xuất
```
[0:v]setpts=PTS/1.05[b0]; (overlay B-roll)… (overlay card PNG)… (overlay band title) …
→ ass=sub.ass:fontsdir=fonts,format=yuv420p
[0:a]atempo=1.05,afftdn=nr=6:nf=-40,loudnorm=I=-14:TP=-1.5:LRA=11
```
Mã hoá: `-c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t <độ dài base/1.05>`.
(Input PNG lặp phải thêm `-loop 1 -t 120` và **đặt `-t` đầu ra**, nếu không video dài thừa.)
Kiểm tra: `ffprobe` (1080×1920, 30 fps, yuv420p, aac 48 kHz) và `ffmpeg -af ebur128` (≈ −14 LUFS, chấp nhận −14.4).
Tên file: `<Bài>_<Chủ đề>_Clean_9x16_vN.mp4`. Gắn logo + outro HT Fitness theo skill `hpf-sua-tap` nếu video đăng chính thức.

## 8. Checklist trước khi gửi duyệt
- [ ] Không còn "Ok em thử", "Nói lại đi", cười/chửi; câu chốt "B-Stance / RDL" đủ mạch; không có "subscribe".
- [ ] Không còn "ờ/à/ừm", quãng lặng > 0.3 s; âm cuối không cụt.
- [ ] B-roll tắt tiếng; B-roll hook đúng khoảnh khắc trượt.
- [ ] Title giữa khung, 2 dòng sát, đúng màu `#FFD426`, tắt đúng lúc; phụ đề/tag căn giữa, typing đúng nhịp.
- [ ] Mọi chữ chỉ có glow đen mềm (không hộp, không viền cứng).
- [ ] Cảnh trám 3–4 s, nhãn không tràn khung.
- [ ] Thông số xuất đúng; gửi **ảnh frame** (hook, title, cảnh trám, mỗi tag, câu chốt) cho sếp trước.
- [ ] Độ dài: brief thường ghi 60–72 s nhưng tổng đoạn thực tế ≈ 90 s → báo sếp, đề xuất bỏ Ý3 hoặc rút Ý2 nếu cần ngắn.
