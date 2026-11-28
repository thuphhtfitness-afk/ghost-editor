---
name: hpf-transform
description: Dựng video tuyến "HPF Transform" (HT Private Fitness): testimonial/transform của khách, phỏng vấn dọc 9:16, ảnh trước-sau trong 1 khung, phụ đề Helvetica Neue Bold trắng + butter yellow, cắt thẳng, không hiệu ứng. Dùng khi người dùng nói "tuyến HPF Transform".
---
# HPF Transform — style đã chốt (v2.1)

## Quy trình
1. Lấy nguồn: clip phỏng vấn (4K) + ảnh trước/sau. Chép lời bằng ElevenLabs Scribe (tiếng Việt, theo từng từ) → duyệt chính tả.
2. Chọn đoạn nói theo trình tự: Trước HT → Buổi đầu → Tuần đầu → Sau 2 tháng → Kết/ thành quả. Tuyệt đối không ghép câu đổi nghĩa.
3. **Gửi framecut trước khi render** (ảnh storyboard mỗi shot: TC, nguồn, phụ đề). Chờ duyệt rồi mới render.
4. Render: xuất vào `output_edited/`, không động vào file nguồn. (Script dựng v2.1 chưa có trong repo; xem ghi chú cuối.)

## Quy cách đã chốt
- 1080×1920, 30fps, **chỉ hard cut** (không dissolve/glitch/zoom xoay/whoosh). Chuyển động duy nhất: vạch wipe mở ảnh "sau", punch-in 107% xen kẽ để che jump cut.
- **Bỏ thẻ câu hỏi nền đen.** Cắt khoảng lặng/ngập ngừng > 0,36 s (nén cả hình lẫn tiếng, fade 20–30 ms).
- Font: Helvetica Neue (Bold cho phụ đề/tiêu đề, Bold Italic cho dòng nhỏ phía trên, Medium cho nhãn). **Không dùng Light.** File font có bản quyền, không đưa vào repo.
- Màu: trắng `#FFFFFF` + butter yellow `#F6E58D` (từ khoá). Nền thẻ `#0E0B07`.
- Phụ đề: cả cụm 2 dòng, căn giữa, ~y1335 (cảnh người nói), từ khoá vàng; **glow/ bóng đen nhẹ, KHÔNG stroke đậm** (`\bord3\blur5\shad2`, alpha viền ~40%).
- Tiêu đề từ khoá: Bold vàng + glow nhẹ, đặt y≈310–340; dòng nhỏ italic phía trên. **Tránh header TikTok (trên ~y250)**: khung ảnh bắt đầu y≥560; cảnh người nói thu 95% + nền mờ để chừa chỗ chữ.
- Ảnh trước/sau: **cùng 1 khung viền vàng**, **căn đỉnh vai ngang nhau** (có vạch nét đứt), nhãn TRƯỚC/SAU. Khung 3 góc chỉ cho phép ≤3–4 s, không làm thumbnail/ mở đầu.
- Cảnh so sánh 2 màn hình (Tuần 1 | Sau 2 tháng): 2 khung bằng nhau, chừa 192 px trên.
- Vòng khoanh tay màu butter yellow quanh vật thể (≤4 lần/ video).
- **Cân màu** giữa các clip phỏng vấn (đo tông da + trần; kéo clip tối sáng lên, clip sáng hạ nhẹ) — tính lại cho mỗi cặp clip mới.
- Outro: video thương hiệu HT Fitness do người dùng cung cấp (Drive `1Rdj8d0WyKUPNT4DuYsDXx4Twfa6Zmo7W`), giữ nguyên.
- Cảnh trám chỉ khi **cùng chủ đề lời nói**; không gắn tên bài tập khi chưa xác minh.

## Quy tắc nội dung (bắt buộc)
- Gọi "một bạn khách"; chỉ dùng tên khi có đồng ý bằng văn bản. Không nơi làm việc, địa danh, số cân, số cm, số calo.
- Không "chữa/ khỏi/ giảm thoát vị", không nguyên nhân y khoa, không "đốt mỡ". Chữ cuối: "Kết quả khác nhau theo từng người."
- Cảnh cận bụng/ da: không dùng.

## Việc phải làm lại mỗi video (không tự động hoá được)
Chép lời + duyệt; chọn đoạn; chọn điểm crop mặt; đo màu; căn vai nếu ảnh mới; kiểm tra bằng khung hình; người dùng nghe/ duyệt âm thanh & caption.

## Ghi chú
Script dựng v2.1 (`build3_lib.py`, `build4_render.py`, `framecut_template.py`) nằm ở thư mục `skills/hpf-transform/scripts/` trong bản làm việc HPF_Content_System của người dùng, chưa được đẩy lên repo này.
