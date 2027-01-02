---
name: hpf-sua-tap-4-buoc
description: Edit video "sửa tập / set up" của HPF theo format 4 bước - hook kết quả, thanh tiến trình có quả đào, highlight chữ thay phụ đề, zoom theo bộ phận, ảnh anatomy có glow. Bản mẫu "4 BƯỚC SET UP để cảm nhận MÔNG NHỠ" (48s).
---

# HPF "sửa tập" dạng 4 bước set up (bản mẫu: HPF_MongNho_4BuocSetUp_9x16_v2)

Dùng khi HLV hướng dẫn học viên chỉnh tư thế trên máy hoặc bài tập, và có thể chia thành 3 đến 4 bước rõ ràng. Video 35 đến 50s, không phụ đề, chữ highlight dẫn dắt.

## 0. Quy tắc bắt buộc
- Gửi draft chất lượng thấp (crf 30) để duyệt trước, chỉ xuất bản cuối (crf 13/14 slow) khi người dùng nói OK hoặc "xuất".
- Không cắt ngang lời. Điểm cắt bám vào khoảng lặng thật (RMS 10 ms), tiếng segment ghi PCM (matroska) để không trôi âm thanh.
- Câu về sức khoẻ, hình thể ("mông cao hơn, đầy hơn") chỉ nêu như lời HLV nói, HLV phải duyệt trước khi đăng. Lời Whisper ở đoạn ồn hay sai, đánh dấu để nghe lại.
- Ảnh anatomy do người dùng cung cấp. Luôn nhắc kiểm tra quyền sử dụng (ảnh stock có watermark). Không tự lấy ảnh có bản quyền.
- Không để lộ khe mông hoặc vùng nhạy cảm. Ảnh mặt sau cơ thể phải cắt NGANG (không cắt vát) phía trên chỗ hai bên mông tách ra, bỏ hai tay.

## 1. Chọn nội dung và thứ tự
1. Hook (3 đến 5s): câu kết quả của HLV, ví dụ "khiến cái mông nhìn từ phía ngoài cao hơn và đầy hơn". Đặt lên đầu, nguyên câu, không cắt giữa chừng.
2. Các bước 1 đến 4, mỗi bước là một câu HLV hướng dẫn và (nếu có) học viên làm theo.
3. Câu hỏi của HLV cuối ("nó ăn vào đây không?") rồi câu kết ("cảm nhận được phần mông nhỡ hơn" và câu kết quả đầy đủ).
4. Nếu hook và kết lặp một câu, rút hook cho ngắn, kết giữ câu đầy đủ.
5. Bỏ đoạn HLV nói chuyện với người quay, đoạn học viên loay hoay, câu lặp, từ thừa (ờ, à, ừm).

## 2. Chuẩn bị nguồn (nhiều clip gộp một)
1. Tải từng clip Drive (`drive.usercontent.google.com/download?id=..&confirm=t`), đổi sang 1080x1920 30fps H.264 crf 15, AAC 48 kHz, concat `-c copy` thành `vN.mp4`. Ghi lại offset của từng clip.
2. `a N.wav` 16 kHz mono, chép lời bằng Whisper `turbo` với `word_timestamps=True` (model `base` nghe sai rất nhiều). Lưu `tN.json`.
3. Tự đọc chép lời, chọn ranges theo thời gian nguồn, sửa chữ nghe sai bằng cặp `fix` nếu còn dùng phụ đề.

## 3. Cấu hình (build_qa.py, cfg.json[N])
```
ranges     [[bắt đầu, kết thúc], ...]   # theo thời gian nguồn; range 0 là hook
title      ["4 BƯỚC SET UP","để cảm nhận","MÔNG NHỠ"]  # [dòng 1 to][dòng 2 nhỏ+to: "nhỏ TO"], ssm=60 để dòng nhỏ đỡ bé, tight=true để hai dòng sát nhau
nosubs     true                          # bỏ hết phụ đề
highlights [[range, "từ_khoá_chữ_thường", "NHÃN TRÊN (có thể rỗng)", "CHỮ VÀNG"], ...]
progress   [i1,i2,i3,i4]                 # chỉ số (theo thời gian, sau khi sắp xếp) của highlight mở đầu mỗi bước
peach      "ov/peach.png"                # quả đào chạy trên thanh tiến trình
overlays   [{"img","at" hoặc "word"+"range","w","x","y","dur","pre"}]   # ảnh anatomy
zooms      [[range,"từ_khoá",tx,ty,zoom,giữ_s], ...]  # tx,ty toạ độ bộ phận trong khung 1080x1920
zease      0.9                           # thời gian vào/ra zoom, càng lớn càng mượt
topgrad, eq, sp                           # giảm lóa đèn trần, chỉnh màu, tốc độ
```

## 4. Thanh tiến trình
- Một thanh liền ở y=205 (x 120 đến 960), chia 4 đoạn bằng vạch mờ. Nhãn "Bước 1" đến "Bước 4" phía trên, nhãn đang chạy chuyển vàng.
- Phần vàng đầy dần theo bước, quả đào 🍑 (Noto Color Emoji, 58px) nằm ở đầu phần vàng, chạy từ bước 1 sang bước 4. Bar hiện trước bước 1 khoảng 0,3s và mờ sau bước 4 khoảng 1,2s.

## 5. Highlight chữ thay phụ đề
- Mỗi highlight 1,65s: dòng trên trắng nhỏ, dòng dưới vàng #FFD426 lớn, glow đen mềm, không khung. Kèm flash trắng rất ngắn và tiếng beep (Digital Snap Beep).
- Đặt ở mỗi bước, mỗi bộ phận quan trọng, và câu kết quả. Khi bỏ phụ đề thì highlight dày hơn: mỗi câu hướng dẫn có một chữ.
- Viết "=>" thay mũi tên (Montserrat không có ký tự mũi tên).

## 6. Zoom theo bộ phận
- Khi HLV nhắc bộ phận (mông, tay, gót, mũi chân, gối), zoom 1,3x vào đúng vùng, vào/ra mượt 0,9s, giữ 1,2 đến 3s. Gộp các bộ phận gần nhau (tay + mông, gót + mũi chân) thành một lần zoom để khung không đổi liên tục.
- Toạ độ lấy từ khung hình thật: xuất vài khung, kẻ lưới 60x64 px (trên ảnh 360x640), nhân 3.
- Zoom áp dụng trước lớp chữ nên chữ, thanh tiến trình, ảnh anatomy không bị zoom.

## 7. Ảnh anatomy
- Hiện đúng lúc nhắc tên nhóm cơ (title ở giây 0,4 và câu kết), góc trên bên phải, rộng 460px, bo góc, giữ nền đen theo ảnh gốc nếu người dùng bảo không tách nền.
- Nhóm cơ đang nói tô đỏ sẵn, viền vàng glow nhẹ BÊN NGOÀI (không phủ lên màu cơ).

## 8. Xuất và kiểm tra
- Hook, bar, highlight, zoom, overlay đều tính theo thời gian sau khi cắt. Khi đổi ranges PHẢI xoá `jobN/seg`, `jobN/segdone`, `jobN/base.mp4` để dựng lại hình và tiếng. Không xoá thì hình, tiếng là bản cũ còn chữ là bản mới, phụ đề và tiếng sẽ lệch nhau (lỗi đã gặp).
- Kiểm tra: chép lại âm thanh của video vừa dựng, so với thời điểm chữ hiện (lệch trung vị phải ~0).
- 1080x1920, 30fps, H.264 yuv420p, AAC 192k 48 kHz, -14 LUFS (thực tế -15,1), logo mờ 190px ở y=1620, outro 6,5s.
- Gửi caption gợi ý (3 kiểu: ngắn liệt kê 4 bước, kể chuyện cảm nhận, câu hỏi) và hashtag. Không hứa kết quả hình thể trong caption.

## 9. Checklist
- [ ] Hook là câu kết quả của HLV, nguyên câu.
- [ ] Mỗi bước có highlight, bar chạy khớp.
- [ ] Không phụ đề nếu người dùng yêu cầu, highlight đủ dày.
- [ ] Zoom mượt, không quá 6 lần.
- [ ] Ảnh anatomy đúng nhóm cơ, cắt ngang, không lộ khe mông, đã nhắc bản quyền.
- [ ] Đã dựng lại hình và tiếng sau khi đổi ranges.
- [ ] Draft đã được duyệt trước khi xuất bản cuối.

## 10. Bổ sung từ 3 video sau (Bulgarian, Squat mỏi gối, Tập bụng mà mỏi lưng)
- **Không cắt cụt:** điểm kết của mỗi range = thời điểm từ cuối vừa dứt + 0,2 đến 0,4s (không quá lúc từ kế tiếp bắt đầu). Câu kết của video kéo tới hết câu, không dừng ở chữ cuối của ý chính.
- **Hook ngắn, nói hết câu:** chọn một câu hoàn chỉnh của HLV, cắt ngay sau chữ cuối của câu đó. Nếu câu dài hơn thì bỏ, không để dở dang. Title chữ có thể là câu hỏi ("MỘT BÊN MÔNG YẾU? thử 4 BƯỚC NÀY") và khác lời HLV.
- **Một clip dài có thể tách nhiều video:** đọc hết chép lời trước, mỗi chủ đề độc lập (ví dụ squat mỏi gối và tập bụng mỏi lưng) là một video riêng.
- **Thanh tiến trình theo số bước thật:** `progress` có n phần tử thì thanh chia n đoạn (3 mẹo thì 3 đoạn). Video không chia bước (giải thích một vấn đề) thì bỏ `progress`.
- **Anatomy từ Gray's Anatomy (phạm vi công cộng):** tải ảnh từ upload.wikimedia.org (Gray392 thành bụng, Gray430 thành cơ gập hông psoas và iliacus). Wikimedia hay trả 429: thử lại cách nhau 8 đến 15s, gửi User-Agent riêng, tra thông tin bằng `titles=` thay vì tìm kiếm. Tô đỏ vùng cơ bằng mặt nạ đa giác, glow vàng bên ngoài, nền trắng bo góc, ảnh dọc rộng 340 đến 400px ở góc trên phải (x 620 đến 690, y 290). Đặt dòng chữ "CƠ THẲNG BỤNG", "CƠ GẬP HÔNG (PSOAS)" trong highlight.
- **Zoom theo bộ phận:** lấy toạ độ từ lưới 60x64 trên khung 360x640 rồi nhân 3. Mỗi bộ phận HLV nhắc có một zoom 1,3x, giữ 2 đến 3s.
- **Tên cơ và câu giải thích cần HLV duyệt:** Whisper nghe sai nhiều tên cơ (VMO thành "PMO", psoas thành "Swap"), luôn kiểm tra lại.

## 11. Bổ sung từ video Squat mỏi gối v5 và Khởi động (tính năng mới của build_qa.py)
- **Tên mốc cho thanh tiến trình:** `plabels` là danh sách tên từng mốc (ví dụ `["Vị trí mỏi","Cơ giọt nước","Mỏi lưng","So sánh"]`), `plabel` là tiền tố chung ("Bài" thay "Bước" cho video khởi động), `plfs` là cỡ chữ (28 khi tên dài). `progress` là chỉ số highlight mở đầu mỗi mốc, mốc cuối chạy tới hết video.
- **Title dời lên hoặc xuống:** `ty` (pixel, âm là lên). `ty: -500` đẩy title vào vùng trống phía trên, dải tối phía sau title dời theo. Mặc định `0` là giữa khung. Hỏi người dùng muốn vị trí nào, đừng tự đổi.
- **Cảnh so sánh chia đôi (lần đầu và làm lại):** dựng clip riêng bằng ffmpeg: hai đoạn `crop=1080:1150:0:450,scale=-2:960,pad=1080:960`, `vstack`, nhãn `drawtext` (Montserrat Black, trắng trên, vàng dưới), đường kẻ vàng giữa, tiếng lấy của đoạn "làm lại". Nối vào cuối nguồn (`concat -c copy`) thành `vN.mp4` mới, tạo `aN.wav` mới, và thêm lời của đoạn nối vào `tN.json` (chép bằng Whisper rồi cộng thêm thời lượng nguồn). Sau đó thêm một range trỏ vào đoạn nối. Pipeline chỉ cắt ra đoạn có từ trong `tN.json`, nên range không có từ sẽ bị bỏ. Gắn nhãn trung tính ("LẦN ĐẦU", "LÀM LẠI") cho tới khi HLV xác nhận lỗi.
- **Nối tiếp sau cảnh so sánh:** thêm range từ nguồn gốc ngay sau đoạn đã dùng trong cảnh so sánh, để hết mạch nói.
- **Lỗi lặp chữ ("giọt nước giọt nước"):** hai range liền nhau chồng nhau dù chỉ 0,2s thì nghe lặp. Đặt điểm kết range trước bằng điểm bắt đầu range sau, và cho range sau vào `hard` (bỏ lùi điểm bắt đầu). Kiểm tra bằng cách chép lại audio bản dựng và tìm từ giống nhau liên tiếp.
- **Nhiều ảnh anatomy trong một video:** mỗi nhóm cơ được nhắc đến một ảnh (VMO, 4 đầu đùi, gối, lưng). Tranh Gray's Anatomy (Gray430 cho đùi và gối, Gray409 cho lưng, Gray392 cho bụng) cắt bằng mặt nạ nền: lan từ mép ảnh qua vùng trắng đã nở 13px để không thủng chỗ trắng bên trong, rồi co lại. Ảnh lưng chỉ có lớp cơ nông, nói rõ với người dùng.
- **Phương án dựng tiếp khi hết clip:** đọc chép lời turbo trước. Clip gần như không có lời tiếng Việt (nhạc, tiếng ồn) thì không dựng, báo người dùng và xin clip mới.

## 12. Bổ sung từ Bulgarian bản đầy đủ, Kéo cáp lưng trên, Stress tăng hay giảm cân
- **Hook gồm nhiều đoạn (`hookn`):** đặt `hookn: 2` (hoặc 3) thì `hookn` range đầu đều tính là hook, title giữa khung hiện hết các đoạn đó. Dùng khi phải nối các đoạn nói của một câu hook để bỏ chỗ ngập ngừng.
- **Bỏ chỗ ngập ngừng, chữ bị kéo dài, nói lắp:** chép lại đoạn đó bằng Whisper `turbo` có `word_timestamps` (không dùng mốc của bản chép base), cắt thành hai range liền nhau, bỏ chữ bị kéo dài ("mààà") hoặc lần nói đầu ("nhóm cơ… nhóm cơ khỏe"). Range trước kết đúng tại điểm cuối chữ cuối, range sau bắt đầu tại chữ kế tiếp, đặt cả hai vào `hard`. Sau khi dựng, chép lại audio bản dựng: không được có chữ giống nhau liền nhau, không có mẩu âm thừa ("bọn", "rồi" thay vì "ra"). Nếu whisper nghe khác nhau giữa các điểm cắt thì báo người dùng nghe lại chỗ đó.
- **Giữ cảnh tập thật không có lời (`gapr`):** pipeline chỉ cắt ra đoạn có chữ, khoảng im lặng bị bỏ. Để giữ cảnh HLV cue và học viên tập, đặt `gapr: {"<chỉ số range>": 6}` (giây, khoảng im lặng tối đa được giữ) cho range đó. Dùng để kéo dài video ngắn khi HLV nói ít.
- **Icon chạy trên thanh tiến trình (`peach`, `pw`):** `peach` là đường dẫn ảnh PNG có nền trong suốt, `pw` là chiều rộng pixel (mặc định 58, icon quả tạ dùng 70). Icon quả tạ của HT Fitness: lấy logo H, cắt bỏ chữ "HT Fitness" phía dưới, thu còn rộng 256px, thêm viền trắng mảnh cho nổi trên nền tối (`ov/dumbbell.png`). Icon căn giữa theo cả hai chiều nên dùng được ảnh không vuông.
- **Title cùng kiểu chữ (ba phần tử):** `title: [L1, small, BIG]` thì dòng 2 là chữ nhỏ trắng cộng chữ to vàng. Khi muốn hai vế cùng cỡ cùng màu (ví dụ "TĂNG CÂN, NGƯỜI TỤT CÂN?"), để `small` là chuỗi rỗng và đặt cả câu vào `BIG`, thêm `tight: true`. Đừng để từ khoá cần ngang hàng nằm ở `small` và `BIG`: chữ sẽ khác cỡ, một bên rất nhỏ.
- **Hook hỏi, thân bài đáp:** nếu clip có câu hỏi của người hỏi ở đầu ("Tại sao có người stress thì tăng cân mà có người tụt cân?") thì dùng nó làm hook thoại, rồi mới tới phần giải thích. Đừng mở bằng câu kết. Hook thoại nào đã dùng thì bỏ khỏi thân bài, tránh nghe hai lần.
- **Từ khoá highlight phải có trong chép lời:** nếu log báo `HL miss <từ>` thì đổi sang từ khác trong cùng range (ví dụ "còn" đổi thành "chiều"). Highlight cuối của thanh tiến trình phải có ít nhất một highlight sau nó, nếu không bước cuối chạy tới hết video.
- **Độ sáng:** với cảnh có đèn trần gắt, dùng `eq=gamma=1.2:brightness=0.03:contrast=1.03:saturation=1.08,curves=all='0/0 0.5/0.55 0.8/0.8 1/0.88'`: sáng hơn nhưng đèn không cháy.
- **Hiệu ứng flash mỗi highlight là có chủ ý:** khung hình lóe sáng và tiếng flash ở mỗi highlight, không phải lỗi.
- **Anatomy lưng trên:** Gray409 cắt `(40,180,660,760)`, tô cơ trám và phần giữa cơ thang (`ov/lungtren.png`). Lưng dưới thì dùng vùng thắt lưng của cùng tranh (`ov/lung2.png`). Tranh Gray chỉ có lớp cơ nông, nói rõ với người dùng.
- **Đoạn đã dùng và chưa dùng:** trước khi dựng video mới từ một nguồn, liệt kê `ranges` của các video đã dựng từ nguồn đó (`cfg.json`), tránh lặp. Khi người dùng hỏi "sao cắt nhiều thế", trả lời thẳng các đoạn đã bỏ và lý do, rồi đề xuất bản dài.
- **Độ dài:** bản ngắn khoảng 40 đến 60s, bản đầy đủ khoảng 60 đến 90s tính cả outro. Dài hơn 90s thì bỏ bớt câu ví dụ rời.
