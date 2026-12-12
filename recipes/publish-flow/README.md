# HT Publish: chốt video → kênh → caption → tự đăng → Master → hiệu quả

Module thêm vào project Apps Script của Sheet **HTA + HPF Master Content Tracker**. Không sửa code cũ, mọi hàm có tiền tố `htp`.

```
Video chốt (Drive) ─► Sidebar "Chốt video" ─► Master (Caption, Giờ, Approved, link video) + Status Log
                                     └─► tab Publish Queue ─(trigger 5')─► TikTok / Instagram / Facebook
                                                                   └─► Master: Aired, Post URL, Post ID
Metrics (24h/72h/168h, script cũ đang chạy) ─(7h sáng mỗi ngày)─► tab Performance theo Content Pillar × Platform × Brand
```

## Cài (một lần)
1. Mở Sheet → Tiện ích mở rộng → Apps Script (đúng project đang chạy import/verify/metrics).
2. Thêm file script `HtPublish` (dán `HtPublish.gs`) và file HTML `HtpSidebar` (dán `HtpSidebar.html`).
3. Project Settings → Script properties:
   - `TT_CLIENT_KEY`, `TT_CLIENT_SECRET`: lấy từ bot TikTok.
   - `HTP_META_<ACC>` cho mỗi Page/IG, ví dụ `HTP_META_HPF` = `{"page_id":"…","page_token":"…","ig_user_id":"…"}`
     (Page token dài hạn, quyền `pages_manage_posts, pages_read_engagement, instagram_basic, instagram_content_publish`).
4. Chạy `htpSetup()` một lần và cấp quyền. Thao tác này tạo menu **HT Publish**, tab *Publish Queue* và *Performance*, cùng các trigger.
5. TikTok cho từng account: chạy `htpTikTokAuthUrl("HPF")` → mở link trong log → Authorize → chạy `htpTikTokSaveCode("<dán nguyên URL callback>")`.
   Trong TikTok Developer, app cần bật **Content Posting API** (scope `video.upload`, và `video.publish` nếu muốn đăng thẳng).

> Nếu `appsscript.json` có khai báo `oauthScopes`, thêm: `https://www.googleapis.com/auth/drive.readonly`,
> `https://www.googleapis.com/auth/script.external_request`, `https://www.googleapis.com/auth/script.container.ui`.

## Dùng hằng ngày
Menu **HT Publish → Chốt video & lên lịch…**: chọn content trong lịch (hoặc tạo mới), dán link Drive video, giờ đăng, tick kênh, chọn account và caption từng kênh → **Chốt & lên lịch**.

| Platform | Cách đăng |
|---|---|
| Facebook Reels | Upload ngay, Facebook tự đăng đúng giờ (hẹn giờ native, cần đặt trước ≥ 12 phút) |
| Instagram Reels | Upload trong vòng 2 giờ trước giờ đăng, đến giờ thì script publish |
| TikTok | API không có hẹn giờ, nên đến giờ script mới upload. `HTP_TT_MODE=INBOX` (mặc định): video vào hộp thư TikTok, mở app bấm Đăng. `DIRECT`: đăng thẳng, nhưng app chưa audit thì video chỉ ở chế độ riêng tư |

Trạng thái trong *Publish Queue*: `Queued → Uploaded / FB Scheduled / Inbox → Published` hoặc `Error` (xem cột Error). Muốn chạy lại thì sửa Status về `Queued`.

## Tracking
`htpBuildPerformance` lấy snapshot ở mốc 72h (thiếu thì lấy 168h, rồi 24h) của mỗi bài trong tab *Metrics*, ghép với *Master* rồi tính cho từng nhóm Pillar × Platform × Brand: số bài, views trung vị, views TB, engagement TB (thích + 2×BL + 4×CS + 2×lưu)/xem, và bài tốt nhất.
