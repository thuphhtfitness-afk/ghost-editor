# HTA fashion cut (template)

Template dựng reel outfit 9:16 cho HT Apparel, nằm trong artifact studio (tab Dựng video → template "Fashion cut theo nhạc").
Template không chứa footage hay nhạc. Cấu trúc tính theo **số nhịp** nên dùng được với bài nhạc bất kỳ.

## Phân tích video reference (11,03s, 720×1280, 30 fps)

Đo bằng ffmpeg (scene score) và librosa (beat/onset), không ước lượng bằng mắt.

- Nhạc: **~99,4 BPM**, 1 nhịp = 0,604s. Mỗi nửa nhịp (0,30s) có onset nên lưới cắt là nửa nhịp.
- **15 điểm cắt / 11s**, trung bình 1 cảnh mỗi 0,69s. Mọi điểm cắt nằm trong khoảng ±0,14s quanh một onset nửa nhịp. Cắt hơi lệch là để chuyển động của người mẫu tự nhiên, không ép đúng từng frame.
- Không có transition hay SFX. Chỉ cắt thẳng; 2 chỗ là jump cut trong cùng một take.
- Bối cảnh cố định (phòng ngủ, ánh sáng cửa sổ), máy quay đứng ngang tầm ngực/hông, model nhìn camera trong ~70% số cảnh.

| # | Thời gian | Dài | Nhịp | Khung | Outfit | Nội dung | Kiểu cắt |
|---|---|---|---|---|---|---|---|
| 1 | 0,00–1,00 | 1,00 | 1,66 | Cận (mặt + vai) | A: áo len trắng + váy kẻ | Hất tóc, nhìn camera | Hook |
| 2 | 1,00–1,60 | 0,60 | 1,0 | Toàn thân | A | Đứng thẳng, thấy cả boots | Cắt thẳng |
| 3 | 1,60–2,30 | 0,70 | 1,16 | Trung | A | Tay chạm cổ áo | Cắt theo pose |
| 4 | 2,30–3,53 | 1,23 | 2,04 | Detail | A | Đưa tay áo về phía camera: chất vải, gấu tay | **Giữ detail** |
| 5 | 3,53–4,10 | 0,57 | 0,94 | Trung, nghiêng | A | Profile 3/4 sau lưng | Cắt thẳng |
| 6 | 4,10–4,67 | 0,57 | 0,94 | Toàn thân | A | Đứng thẳng | Cắt thẳng |
| 7 | 4,67–5,20 | 0,53 | 0,88 | Toàn thân | A | Đổi pose | **Jump cut** |
| 8 | 5,20–5,80 | 0,60 | 0,99 | Trung | B: thêm áo da đen | Đổi outfit, tay trong túi | Cắt thẳng |
| 9 | 5,80–6,57 | 0,77 | 1,27 | Toàn thân | B | Đứng, cả bộ | Giữ hơi lâu |
| 10 | 6,57–7,07 | 0,50 | 0,83 | Trung | B | Tay vuốt tóc | Cắt theo chuyển động |
| 11 | 7,07–7,80 | 0,73 | 1,21 | Trung/detail | B | Mở vạt áo, tay ở cạp váy | Giữ detail |
| 12 | 7,80–8,37 | 0,57 | 0,94 | Trung | B | Xoay 3/4 | Cắt thẳng |
| 13 | 8,37–9,03 | 0,67 | 1,10 | Trung | B | Kéo cổ áo | Jump cut |
| 14 | 9,03–9,53 | 0,50 | 0,83 | Trung–toàn | B | Đứng nghiêng | Cắt thẳng |
| 15 | 9,53–10,13 | 0,60 | 0,99 | Cận | A (bỏ áo da) | Quay lại outfit đầu | Cắt thẳng |
| 16 | 10,13–11,03 | 0,90 | 1,49 | Cận/trung | A | Pose kết, tay ở hông | Giữ kết |

**Nhịp dựng:** cảnh thường dài 1 nhịp (0,5–0,7s), xen các cảnh giữ 1,5–2 nhịp (cảnh 1, 4, 16) làm khoảng nghỉ cho mắt. Đổi outfit ở khoảng 47% thời lượng và quay lại outfit đầu ở 86%.
**Khung hình:** cận → toàn → trung → detail → trung, không có 3 cảnh cùng loại liền nhau, trừ đoạn trung ở outfit B.

## Template dựng (preset "HTA editorial 11s · 2 outfit")

| Slot | Khung | Nhịp | Kiểu | Outfit |
|---|---|---|---|---|
| 1 | Cận | 1,5 | cắt khi bắt đầu chuyển động | 1 |
| 2 | Toàn thân | 1 | cắt khi bắt đầu chuyển động | 1 |
| 3 | Trung | 1 | cắt khi bắt đầu chuyển động | 1 |
| 4 | Detail | 2 | giữ (chọn đoạn ít chuyển động) | 1 |
| 5 | Trung | 1 | cắt khi bắt đầu chuyển động | 1 |
| 6 | Toàn thân | 1 | cắt khi bắt đầu chuyển động | 1 |
| 7 | Toàn thân | 1 | jump cut (cùng take, pose sau) | 1 |
| 8 | Trung | 1 | đổi outfit | 2 |
| 9 | Toàn thân | 1,5 | giữ | 2 |
| 10 | Trung | 1 | cắt khi bắt đầu chuyển động | 2 |
| 11 | Detail | 1,25 | giữ | 2 |
| 12 | Trung | 1 | cắt khi bắt đầu chuyển động | 2 |
| 13 | Trung | 1 | jump cut | 2 |
| 14 | Toàn thân | 1 | cắt khi bắt đầu chuyển động | 2 |
| 15 | Cận | 1 | quay lại outfit đầu | 1 |
| 16 | Cận | 1,5 | giữ, pose kết | 1 |

Tổng 19,75 nhịp, khoảng 11,9s ở 100 BPM. Chọn "Độ dài video" 10, 12 hoặc 15s thì số nhịp từng slot được co giãn theo tỉ lệ, mỗi slot trong khoảng 0,75–3 nhịp.
Preset "HTA 1 outfit · 10s" dành cho footage chỉ có một bộ. "Học từ video reference" đọc một reference khác và chỉ lưu cấu trúc (loại khung, số nhịp, outfit), không lưu hình hay nhạc.

## Cách máy tự cắt và chọn

1. **Tìm điểm cắt cảnh:** lấy mẫu 3–8 hình/giây, so khác biệt giữa các frame liên tiếp. Đỉnh lớn hơn 3,2 lần trung vị lân cận thì tính là cắt; cảnh ngắn hơn 0,35s bị bỏ. Phần khác biệt còn lại (không phải điểm cắt) được dùng làm đường "chuyển động".
2. **Phân loại khung** bằng MediaPipe selfie multiclass (tóc, da, mặt, quần áo) trên frame giữa cảnh:
   - Detail: không thấy mặt nhưng có người/vải, hoặc da tay chiếm hơn 10% khung.
   - Toàn thân: người chiếm dưới 27% khung và đỉnh đầu nằm dưới 20% chiều cao khung.
   - Cận: mặt ≥ 3,6% khung và quần áo < 27%, hoặc tóc > 9% và mặt > 2,5%.
   - Còn lại là trung.
   Ngưỡng được chỉnh trên 16 cảnh của reference.
3. **Outfit:** gom nhóm theo màu trung bình của vùng quần áo (nửa trên và nửa dưới). Có thể gán outfit cho từng file hoặc từng cảnh.
4. **Chọn cảnh cho từng slot:**
   - Lấy cảnh đúng loại khung; nếu thiếu thì lấy loại gần nhất.
   - Slot "giữ" chọn đoạn ít chuyển động nhất. Slot "cắt khi bắt đầu chuyển động" chọn đoạn mà chuyển động tăng ngay sau điểm vào.
   - Không dùng lại đoạn đã dùng (cách nhau ≥ 0,3s). Jump cut ưu tiên cùng take nhưng sau ít nhất 0,5s.
   - Ưu tiên cảnh ★, bỏ cảnh ⊘.
5. **Nhịp nhạc:** tính đường onset từ năng lượng, ra BPM bằng tự tương quan (ưu tiên 90–130 BPM) rồi tìm pha beat. Mọi độ dài là bội ¼ nhịp nên điểm cắt luôn nằm trên lưới.

## Kiểm tra trước khi xuất (tự động)

- Toàn thân ≥ 0,85s
- ≥ 2 detail
- ≥ 3 loại khung, không quá 2 cảnh cùng loại liền nhau
- Tỉ lệ điểm cắt rơi đúng lúc người mẫu bắt đầu chuyển động
- Không lặp pose hay đoạn
- Không cảnh nào < 0,45s
- Độ dài cảnh không đều nhau và không quá nhiều cảnh đứng yên (tránh cảm giác slideshow)
- Lưới nhịp
- Tổng 10–15s
- Chỉ cắt thẳng
