# HPF talking head trên máy Windows

Dựng thẳng từ thư mục video trên máy (vd. `DJI_001`), không cần tải lên Drive.

## 1. Cài một lần

Mở **PowerShell** và chạy từng dòng:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id Gyan.FFmpeg -e
```

Đóng PowerShell, mở lại, rồi:

```powershell
cd $HOME
git clone -b claude/busy-darwin-a38kmx https://github.com/thuphhtfitness-afk/ghost-editor.git
cd ghost-editor\recipes\hpf-talking-head
py -m pip install pillow numpy scipy faster-whisper torch rembg onnxruntime playwright
py -m playwright install chromium
```

Font + emoji (chạy trong **Git Bash**, cài kèm Git):

```bash
cd ~/ghost-editor/recipes/hpf-talking-head && bash fetch_assets.sh
```

Font nằm ở `C:\Users\<tên>\.fonts`. Nếu đặt chỗ khác, đặt biến `HPF_FONTS` trỏ tới thư mục đó.

## 2. Tài sản của kênh (không có trong repo)

Mỗi reel cần thư mục `assets/` chứa:
- `logo_ht_white.png`: logo HT trắng (từ file `đỏ Logo HT Fitness Since 2017.png`, giữ alpha, tô trắng)
- `outro_ht.mp4`: outro kênh

Nhạc nền tự tạo bằng `music_up.py` (hoặc dùng nhạc của kênh).

## 3. Mở phiên Claude Code

Trong app Claude desktop: tab **Code**, chọn thư mục `ghost-editor`, rồi gửi:

> Dùng skill HPF talking head (đọc `recipes/hpf-talking-head/SYSTEM.md` và `README.md`).
> Video gốc ở `D:\...\DJI_001` (đổi đúng đường dẫn). Dựng video từ clip `<tên file>`,
> chủ đề `<...>`. Làm việc trong thư mục build riêng, không ghi vào thư mục DJI_001.

Tất cả quy tắc của chủ kênh nằm trong `SYSTEM.md` và `taste.json`, phiên trên máy sẽ dùng y như phiên đám mây.
