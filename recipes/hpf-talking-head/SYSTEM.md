# HPF talking head: hệ thống (SYSTEM)

Skill talking head của HPF. Học từ 6 video reference:
- **Ref 1** (concept + font chữ): creator "aesthetic", 1 từ trắng nhỏ trên ngực, keyword lớn màu **kem** bằng **serif nghiêng**
  hoặc **condensed in hoa**, gõ chữ kiểu typewriter có con trỏ `|`, sticker ngôi sao lấp lánh, ô highlight kem.
- **Ref 2-4** (cảnh trám, hướng edit chuyên môn, fitness VN): caption 1 từ đậm trắng, tiêu đề đánh số ("4. ĐẨY DỌC"),
  tag nhãn màu cho cụm ý chính, icon/ảnh xuất hiện đúng chữ và *gom lại thành hàng* (tier list), cảnh trám là chính
  footage tập luyện của mình (full màn, caption vẫn chạy), jump cut + punch-in để giấu cắt.
- **Ref 5-6** (bổ sung): header từng mục giữ cố định ở trên ("1.) It's NOT a hobby" trắng + dòng 2 màu kem),
  tiêu đề hook serif lớn gõ chữ, ảnh/emoji hiện phía trên đầu, recap cả list ở cuối.

## Bất biến (cái làm nên style)
1. Mặt người nói **giữ nguyên màu như quay**, không grade. Gradient đen ở đỉnh khung (0-820 px, tối đa ~65 %) để chữ nổi;
   kicker của tiêu đề nằm trên **ô highlight kem**, chữ mực.
2. **Không gì đè lên mặt.** Đồ hoạ chỉ ở 2 vùng an toàn: **dải tường phía trên** (y 120-700: hook, header, emoji, bảng
   giá, recap) và **vùng ngực** (y 1290-1450: tag, keyword pop, caption). Đo vị trí mặt ở mọi mức zoom trước khi đặt.
3. **Caption 1 từ một lúc**, chữ thường, Be Vietnam Pro ExtraBold 66 px trắng có bóng mềm, y = 1420. Keyword pop thay chỗ caption.
4. **Hook** (đến hết ý mở đầu): kicker trắng in hoa nhỏ có ✦ + câu hỏi lớn Playfair Display Italic màu kem `#F6EAAA`,
   gõ chữ 24 ký tự/s, con trỏ nhấp nháy, emoji ✨⭐ lấp lánh.
5. **Header theo mục**: dòng 1 "N.) CỤM IN HOA" Be Vietnam Pro ExtraBold 50 trắng, dòng 2 Playfair Italic 72 kem gõ chữ.
   Giữ suốt mục, đổi mục = tiếng lật giấy.
6. **Keyword pop**: Playfair Italic kem (cảm xúc, câu chốt) hoặc Oswald 600 in hoa trắng (từ khoá kỹ thuật: CALO,
   STRESS), có glow, pop scale 0.6 -> 1 (ease back), 0.6-2.2 s.
7. **Tag**: hộp kem bo góc, chữ mực đậm, Be Vietnam Pro SemiBold 42, ngay trên caption.
8. **Emoji 3D** (Fluent, MIT) pop đúng chữ; đồ vật trong một liệt kê **gom thành hàng** và ở lại tới hết ý; badge ✓/✗
   cho "được làm / bỏ". Emoji cảm xúc (😰😋😩🤪) đặt cạnh đầu phía khoảng trống, không chạm mặt.
9. **Con số**: số cũ Oswald trắng, gạch đỏ chạy ngang đúng chữ "xuống", số mới Oswald kem glow.
10. **Cảnh trám** = footage của chính mình (coach + khách tập), full màn, <= 25 % thời lượng, <= 3 lần/phút, đặt trên câu
    mà nó minh hoạ; caption tiếp tục chạy; vào cảnh bằng 1 whoosh nhẹ.
11. **Cắt**: chọn câu theo transcript, cắt theo thời gian từng từ (a = từ đầu - 0.12, b = từ cuối + 0.22), snap theo frame,
    hình và tiếng cắt cùng điểm, fade 8 ms. Xen kẽ zoom 1.00 / 1.18 / 1.32 (punch vào mặt) để giấu jump cut; 1.32 cho câu chốt.
12. **Recap** ở 3-4 s cuối: cả list các mục, dòng kem/trắng xen kẽ. Đuôi giữ khung cuối 0.6 s.
13. Âm thanh: giọng highpass 80 Hz + compressor nhẹ, nhạc nền ducked ~17 dB dưới giọng, master -14 LUFS / -1.5 dBTP.
    SFX tiết chế (~1 mỗi 10 s, -14..-20 dB); click + flash ở chỗ hook chuyển về cảnh đầu.
14. Không chữ nào trên màn hình nói điều người nói không nói. Header/tag/recap chỉ tóm lời của họ.

## Sửa của chủ kênh (áp dụng cho MỌI video sau, `taste.json`)
1. **Gradient đen phía trên đủ đậm** để tiêu đề nổi; highlight kicker bằng ô kem.
2. **Emoji của một liệt kê** (☕🧋🍟) xếp **cột dọc trên mảng tường trơn bên trái đầu**, không đặt trên tường có đồ trang trí
   hay chồng lên tiêu đề.
3. **Hook = câu đắt nhất / gần gũi nhất** lấy từ giữa bài (ví dụ "cả phòng đặt đồ ăn mà mình lại không ăn thì khá dở hơi"),
   đặt lên đầu video; hết câu thì **flash trắng 0,35 s + tiếng click** rồi về cảnh mở đầu và tiêu đề.
4. **Cắt sạch khoảng lặng**: VAD (`vad.py`) -> mọi khoảng lặng > 0,22 s trong câu bị cắt còn ~0,2 s, mỗi chỗ cắt đổi cỡ khung.
5. **Cảnh trám = coach đang chỉnh tư thế cho khách** trên máy / dây kéo (footage của phòng tập), không dùng cảnh đứng chờ.
7. **Chỉ lấy giọng host.** Clip phỏng vấn có giọng người hỏi xen vào: `speaker_pitch.py <clip> <từ> <đến>` ghi cao độ từng
   đoạn nói (nam ~110-160 Hz, nữ > 175 Hz); không cắt đoạn nào của người hỏi vào reel.
8. **Mỗi reel một ý chính, không trùng reel trước** của cùng nguồn; bỏ hẳn các đoạn host tự nói là dễ sai hoặc người
   dùng yêu cầu bỏ (vd: thoát vị, ngã). Header / tag / recap chỉ dùng chữ host đã nói.
9. **Cảnh trám không lặp.** Lập bảng nguồn cho cả đợt reel: một nguồn không dùng 2 lần trong cùng reel, tối đa 2 lần
   trong cả đợt và ở khoảnh khắc khác nhau; ưu tiên cảnh khớp đúng câu (reel squat dùng cảnh squat). Không dùng cảnh
   leg curl (0087) nữa. Clip quay ngang thiếu thông tin xoay: thêm `"cw"`/`"ccw"` cuối dòng `BROLL` (plate.py xoay + cắt 9:16).
10. **Ảnh khách (case study)** = sticker giấy cắt: `sticker.py ảnh.jpg out.png --face cx,cy,r --emoji smile` (tách nền
   BiRefNet, emoji 3D che kín mặt, viền giấy trắng, bóng đổ); `CUTOUTS` trong beats.py, đặt ở dải tường cạnh đầu, sau khi
   tiêu đề tắt, không chồng chữ. Ảnh khách là dữ liệu riêng: để trong thư mục reel (`assets/`), không commit lên repo.
11. **Before -> after của khách = bảng trắng** (`BOARD` trong beats.py): bảng trắng ở dải trên, sticker before pop trên chữ
   "ban đầu", mũi tên marker xanh tự vẽ kèm mốc thời gian viết tay (Caveat) trên chữ "sau N tháng", sticker after pop trên
   "đạt mục tiêu"; nhãn dùng đúng lời host; header nhường chỗ cho bảng; giữ bảng tới câu kế tiếp để kịp nhìn ảnh after.
12. **Minh hoạ giải phẫu (anatomy) TỰ VẼ, không lấy Wikipedia/Gray** (sửa của chủ kênh): `anatomy/anatomy.html` vẽ bằng
   Canvas kiểu minh hoạ y khoa: cơ đỏ có **thớ sợi** chạy từ nguyên uỷ tới bám tận (`muscle`), gân/dây chằng trắng bạc có
   vân sợi (`band`, `hot` = tô đỏ phát sáng chỗ chịu lực), xương màu ngà đổ bóng (`bone`), sụn xanh nhạt, da hồng nhạt bao
   ngoài; chú thích Patrick Hand, ✓/✗ cạnh chữ. Có sẵn: bàn chân nhìn trong (vòm), bàn chân bẹt, gót chân nhìn sau, chân
   thẳng / chữ X, khớp gối trước (dây chằng bên trong), trong khớp gối (dây chằng chéo). Thêm thẻ mới = thêm một ô vào
   `render()`; `anatomy/anatomy_render.py <thư mục>` xuất từng thẻ PNG (dùng renderer của xilo-opus-video). `PANELS` trong
   beats.py hiện đúng chữ host nói.
22. **Thương hiệu** (sửa của chủ kênh): logo HT Fitness bản **trắng** (chuyển từ logo đỏ của kênh: giữ alpha, tô trắng)
   mờ ~30 % ở **góc trên bên phải**, trên mảng nền trơn / nan gỗ, dưới dòng tiêu đề mục (`WATERMARK x=955, y=480`: không chạm dòng tiêu đề mục; sửa lần 3 của chủ kênh), và **outro của kênh** (clip 6,5 s "Hệ sinh thái HT Fitness Việt Nam")
   nối sau lời cuối: `final.py ... --append assets/outro_ht.mp4` (âm thanh outro +8 dB có limiter, không loudnorm vì chỉ là
   vài tiếng hit). Không có clip thì `OUTRO` tự dựng (nền tối đỏ, logo nảy vào, "Theo dõi để xem thêm"). Logo là tài sản của kênh: để trong `assets/` của reel, không commit lên repo.
24. **Tiêu đề mở đầu kiểu xếp tầng** (sửa của chủ kênh, theo video mẫu): `INTRO = dict(top="VÌ SAO BẠN HAY", big="MỎI CỔ - VAI - GÁY",
   sub="...", coral=[...])`: dòng trên trắng in hoa Be Vietnam ExtraBold, dòng giữa Oswald 700 rất lớn màu san hô #F28C7A trượt
   vào từ trái (lò xo + vệt mờ chuyển động), dòng dưới hiện từng chữ, loé vàng rồi về trắng / san hô. Chữ lớn tự co cho vừa
   980 px. Vị trí mặc định: GIỮA khung, dưới mặt (`y=800`, sửa của chủ kênh), có dải nền tối gradient phía sau (đậm ~80 % ở giữa, mờ dần hai mép, hiện/tắt cùng tiêu đề); nếu dòng dưới chạm người thì gộp thành 2 tầng.
25. **Tiêu đề 2 dòng kiểu "HỘI CHỨNG / BÀN CHÂN BẸT"** (video mẫu của chủ kênh): `INTRO = dict(kind="two", l1=..., l2=...,
   photo=..., photo_until=..., y=1060)`: dòng 1 Oswald trắng rất to, dòng 2 Oswald vàng #F7C440, trồi lên từ vệt mờ, giữa khung,
   gradient tối phía sau, ảnh minh hoạ phía trên (tắt trước khi mặt host xuất hiện); phụ đề ẩn trong lúc tiêu đề hiện.
29. **Cảnh mở đầu im SFX, giọng hook của host chạy đè lên** (sửa của chủ kênh): `PRE_ROLL = 0`, cảnh mở đầu là một dòng `BROLL`
   đè lên câu hook, `FLASH = False`, `TITLE_SFX = False`; trong lúc tiêu đề 2 dòng hiện không có phụ đề / pop / tag.
30. **Không bao giờ hai lớp chữ chồng nhau**: phụ đề, pop, tag tự lùi ra khỏi thẻ minh hoạ bên cạnh (`clear_x`); nhãn chú thích ảnh
   đặt DƯỚI từng ảnh, không đè lên hình (`FLABELS` có tham số cỡ chữ).
28. **Kết video = lời chốt của chính host + outro kênh**, không thẻ kết nền đen (sửa của chủ kênh; `ENDCARD = None`). Tìm câu
   host tự tóm ý và đặt làm đoạn cuối.
26. **Mở đầu: zoom dần vào chi tiết -> dừng hình (freeze) + flash + click -> ảnh minh hoạ + tiêu đề** (vd. bàn chân bé, clip dựng sẵn
   bằng ffmpeg zoompan + tpad, `PRE_ROLL`, `TITLE_T0` = lúc dừng hình).
27. **Trẻ em trên màn hình: không lộ mặt** (sửa của chủ kênh): zoom vào phần cơ thể đang nói tới (vd. bàn chân), hoặc chọn đoạn
   bé quay lưng; không dùng đoạn thấy rõ mặt trẻ.
23. **Thẻ nhóm cơ ở cột TRÁI, không che mặt** (sửa của chủ kênh, áp dụng mặc định): `RX, CY, SC = 200, 760, 0.42`;
   **phụ đề, pop, tag luôn căn GIỮA khung** (`CAP_X = 540`, sửa của chủ kênh), emoji bên phải (x ~900). Chỉ dùng cột phải khi host quay hẳn sang trái và cột trái có người.
20. **Host đứng (khung mặt cao): thẻ minh hoạ khổ DỌC ở cột bên phải** (sửa của chủ kênh), x ~660-1055, y ~340-1140
   (`RX, CY, SC = 858, 740, 0.47`); khi host đứng nghiêng quay sang phải thì cột trái (`LX = 222`). Phụ đề/pop/tag dời sang
   phía còn trống: `CAP_X`, `CAP_X_AT`.
21. **Nhắc tên nhóm cơ nào -> zoom vào cơ đó + tô sáng nhấp nháy** (`ZPANELS`): thẻ hiện cả hình trước, đúng chữ host nói tên
   cơ thì cửa sổ minh hoạ zoom (lò xo) vào cơ, cơ phát sáng đỏ và nhấp nháy; tiêu đề thẻ và nhãn đứng yên. Thẻ dọc vẽ 2 lần
   (thường / tô sáng): `anatomy/portrait_render.py <thư mục> heels_portrait.html`.
17. **Host đứng nghiêng để minh hoạ tư thế**: không che phần cơ thể đang minh hoạ; chỉ nhãn trên người, thẻ ở dải chân
   (hông vẫn lộ phía trên). Thẻ toàn màn hình (`PANELS` có màu nền) chỉ khi không còn chỗ nào khác, vì trông trống.
18. **Phụ đề**: một từ vắt qua chỗ cắt khoảng lặng chỉ hiện một lần; sửa chữ nghe sai theo đúng thời điểm bằng `FIX_AT`
   (`{giây gốc: "chữ đúng"}`, "" để ẩn) khi `FIX` theo từ sẽ làm hỏng chỗ khác (vd. "bằng" trong "thăng bằng").
19. **Bộ hình giải phẫu theo chủ đề**: `anatomy/prims.js` (bộ vẽ chung) + một trang mỗi chủ đề (`anatomy.html` bàn chân/gối,
   `heels.html` giày cao gót: bắp chân, cơ gấp hông, khung chậu, lưng võng, chuỗi đau lưng);
   `anatomy_render.py <thư mục> heels.html`. Kiểm tra chiều cong giải phẫu (lưng võng = thắt lưng cong ra trước).
14. **Chữ trên thẻ minh hoạ / cảnh trám: Montserrat** (sửa của chủ kênh; Barlow cũng được), không dùng chữ viết tay.
15. **Ảnh thật của kênh (vd. bàn chân bẹt) = tách nền + chuyển động**: tách nền rembg `birefnet-general-lite`, giữ mảng lớn
   nhất (bỏ icon, chữ, đường chú thích của ảnh gốc), đặt trên thẻ trắng `photo_card.py`, `MOVERS` trượt vào bằng lò xo, trôi
   và zoom nhẹ khi giữ, `FLABELS` nhãn Montserrat trên pill trắng có ✓/✗. Thứ tự lớp: thẻ -> ảnh -> nhãn.
16. **Video về trẻ em: cảnh trám dùng source trẻ em tập**, ưu tiên squat, không dùng source người lớn.
13. **Khung hình mặt nằm cao** (host đứng): đặt `KICKER_Y, TITLE_Y`, `RECAP_Y, RECAP_DY`, `CAP_Y`, `TAG_Y` trong beats.py,
   thẻ minh hoạ ở dải chân; zoom tối đa 1.18, FACE ~ (0.45, 0.24). Mẫu `example-7/`.
6. **Nhạc nền sôi động vừa phải** (sửa lần 2): `music_up.py` (108 BPM, kick đều, clap 2-4, pluck, bass nảy), `final.py --bed
   audio/bed_up.wav --bed-db -12.5`; vẫn sidechain hạ khi host nói, không át giọng. Có nhạc của kênh thì truyền `--bed`.

## House look (cố định)
`house.json`. Mỗi reel chỉ đổi nội dung: câu chọn, header, keyword, tag, emoji, cảnh trám.

## Slot nội dung (đổi theo reel)
- `plan.py` của reel: `PIECES` (a, b, zoom) theo thứ tự dựng (câu hook đứng đầu, `HOOK_PIECES`), `BROLL` (cửa sổ theo
  giây gốc, file, điểm vào), `FACE`, `SRC`, `VAD`.
- `beats.py` của reel (KICKER, TITLE_LINES, TITLE_END, SECTIONS, POPS, TAGS, EMOJI, MARKS, CHECKLIST, NUMBERS, PRICE,
  RECAP_LINES, FIX): viết theo transcript, mọi thời điểm bằng `E(<giây gốc>)` để tự khớp sau khi cắt.
  Tiêu đề và dòng 2 của header dài tự co cỡ chữ; màn recap luôn ẩn header (không bao giờ hai khối chữ chồng nhau).
  **Ghép nhiều clip nguồn** trong một reel: `SOURCES = [(0, 0081...), (10000, 0082...)]` trong plan.py, giờ của clip 2
  viết `B + giây` (mẫu `example-6/`, 90 s ghép 0081 + 0082). Clip có display matrix xoay 90 độ được đọc đúng chiều.
  Mẫu: `example/` (dân văn phòng, bảng giá), `example-2/` (case study, checklist, số lớn), `example-3/` (squat,
  khung mặt khác: FACE 0.52/0.40), `example-4/` (người mới, gạch "KHÔNG VẬN ĐỘNG" -> "ĐI TẬP"), `example-5/` (tập hay đi làm, VS).
- Xuất bản đăng: `final.py ... --crf 14` (~11 Mbit/s, 1080x1920) để nền tảng nén lại vẫn nét.

## Quy trình
```bash
P=<thư mục reel>; H=$S/recipes/hpf-talking-head
bash $H/fetch_assets.sh                       # font có dấu tiếng Việt + emoji (một lần)
# tách audio 16 kHz mono vào $P/wav/<clip>.wav, rồi:
cd $P && python3 $H/transcribe_vi.py large-v3-turbo <clip>   # tx/<clip>.txt + .json (word timing)
# kiểm tra từ nghe chưa chắc bằng large-v3 trên đoạn ngắn, thêm vào FIX
python3 $H/vad.py wav/<clip>.wav build/vad_<clip>.json   # khoảng lặng
cp $H/example/plan.py $H/example/beats.py $P/   # sửa PIECES (hook đầu), BROLL; beats theo câu chọn
python3 $H/plate.py                           # build/plate.mp4, build/voice_raw.wav, build/broll/*
python3 $H/snaps.py <t1,...> && python3 $H/overlay.py --still <t1,...> build/sheet.jpg bg   # duyệt
python3 $H/music_synth.py <giây>              # audio/bed.wav + audio/click.wav (nếu chưa có nhạc kênh)
python3 $H/final.py finals/<tên>.mp4 [--bed <nhạc>] [--bed-db -17]
```
Duyệt sheet trước khi render: không đồ hoạ nào chạm mặt ở shot tight 1.32, chữ không tràn mép, mỗi beat đúng chữ.


## Học từ xilo-opus-video (skill làm video bằng code, cài ở ~/.claude/skills/xilo-opus-video)
- **Lò xo dạng công thức thay cho easing**: mọi pop là hàm thuần của thời gian `spring(t, w, z)`, một preset cho mỗi loại
  phần tử, cùng loại thì cùng preset trong cả reel: `sticker` (w 18, z 0.45: emoji, người cắt, badge, nảy rõ), `card`
  (w 15, z 0.72: tag, checklist), `heavy` (w 10, z 0.90: chữ lớn, con số, keyword pop, gần như không nảy). `SPRING` trong overlay.py.
- **Tự chấm điểm trước khi giao**: `qa_score.py finals/<reel>.mp4 --out qa/<reel>` -> bảng khung mỗi 2 s, bản 360 px như trên
  điện thoại, mẫu chấm 7 hạng mục vào `qa/review_log.md` (hook 2 s, đọc được trên điện thoại, chuyển động, mỗi 2-4 s có
  thứ mới, bố cục, đúng lời host / taste, âm-hình khớp). Nhìn như người lạ, ghi 3 lỗi nặng nhất kèm giây, sửa, chấm lại tới khi
  mọi hạng mục >= 8. Đoạn chuyển động nhanh: `--strip <giây>` (12 khung liền nhau).
- **Không bao giờ hai khối chữ cùng lúc ở một vùng**: header cũ tắt hẳn 0,22 s trước header mới (lỗi bắt được nhờ bản 360 px).
- **Nhạc kênh có sẵn**: `python3 ~/.claude/skills/xilo-opus-video/scripts/audio_tools.py beats <nhạc> > build/beats.json`,
  đặt đổi mục / pop lớn lên downbeat, SFX lên hit.
- **Đồ hoạ chuyển động làm bằng code** (intro, biểu đồ, giải thích nguyên lý) khi footage không có: dựng bằng xilo-opus-video
  ở 1080x1920 (`render(t)` + `render.py`), rồi đưa vào reel như một dòng `BROLL` (file mp4). Ở môi trường này đặt
  `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`.

## Kiểu "người thật dựng" (mặc định từ 12/2026, sửa của chủ kênh: video cũ "hơi AI edit")

Chạy với `HPF_OVERLAY=overlay_human.py final.py ...`; plan theo mẫu `example-15/16/17`.
- **Chuyển cảnh:** cắt thẳng; khung hình giữ nguyên trong một đoạn (không nhảy xa/gần ở mỗi lần cắt lặng, `GAP_KEEP = 0.45` giữ hơi thở).
  Chỉ đẩy cận khi lời nói nhắc tới một bộ phận, vào đúng chỗ đó trên người thật (`FOCUS = {piece: (x, y)}`). Không flash, không whoosh, không SFX.
- **Chữ:** một font (Be Vietnam Pro), trắng + một màu nhấn vàng. Phụ đề theo cụm 2-7 chữ, ngắt ở chỗ ngừng và trước hư từ
  (thì, là, và, mà...), từ khoá tô vàng (`KEY`). Không tiêu đề mục ghim, không nảy, không gõ chữ. Tiêu đề mở đầu 2 dòng hiện thẳng.
- **Ghi chú (`NOTES`)**: ít, ngắn, nói công dụng bằng tiếng Việt trước, tên bài tiếng Anh sau.
- **Theo chiến lược nội dung:** khách mục tiêu dân văn phòng 30+. Hook = hệ quả trong đời sống (đau, mỏi, dáng), không phải
  chuyện trong phòng tập. Cuối video: dòng an toàn (`SAFETY`) + CTA hỏi comment hoặc đặt buổi thẩm định (`CTA`), chữ trên hình, rồi outro.
- **Nhịp cho người xem (nhận xét lần 2 của chủ kênh: "hơi chán"):** mở bằng HÌNH, không chỉ lời (vd. dừng hình + đường dọi
  tai–vai–hông–gối, `PLUMB`); đổi hình 3-5 s có lý do (cảnh rộng → cận bộ phận → HLV chỉnh tay → cảnh tập); dùng cả đoạn hậu trường
  HLV chỉnh dáng (tắt tiếng) làm hình minh hoạ; ~40-50 s; mỗi câu nói về bài tập phải có cảnh bài đó, quay ở HT nếu có.
  Video thiếu cảnh trám bắt buộc (vd. bài giãn) thì để lại, chưa dựng.

## Revision notes "Dáng gù vì ngồi nhiều?" (12/2026): mặc định cho mọi video chuyên môn
- Cấu trúc: Hook → Đánh giá → Giải thích → Bài tập → Kết luận. Mỗi shot phải cho thấy một trong bốn thứ: **vấn đề / đánh giá /
  can thiệp của HLV / vận động**. HLV chỉ lên hình ở hook, câu chuyển ý và câu chuyên môn chính; phần còn lại lồng tiếng HLV
  (J/L-cut) lên cảnh HLV chỉnh vai, kiểm tra lưng, hướng dẫn khách, khách tập.
- Không gán bài tập vào một tác dụng mà lời thoại không nói. Bài chỉ để minh hoạ "tập lưng" thì **không gắn label tác dụng**.
- Hip thrust chỉ xuất hiện khi lời nói nhắc cơ mông; bài được gọi tên thì có wide + close ở **hai lần lặp khác nhau**.
  Không dùng hai shot gần giống nhau liền nhau, không lặp một shot để lấp thời lượng; đổi shot 2–5 s.
- Cấm: freeze + zoompan, zoom/shake giả trên footage tĩnh, swoosh, transition cong, khung bo góc / box (`NO_BOX = True`),
  label trôi liên tục, glow / viền dày, **logo bumper giữa video và cả outro logo cuối** (không `--append` outro), footage
  stock/AI.
- Chữ: không highlight vàng từng từ (`KEY = []`), không NOTES lặp lại lời nói, không thêm claim / dòng an toàn mà lời thoại
  không có. Title chỉ ở hook, đặt vùng trống phía trên; sub `CAP_Y = 1640` để không che thân người / động tác.
- Sub được biên tập tiếng Việt nói tự nhiên (`SUBS = [(t0, t1, "câu")]`): bỏ từ đệm (cái, thì, đấy là), câu trọn ý,
  không đảo ngữ kiểu dịch tiếng Anh, không phóng đại ("hết bị gù" → "cải thiện dáng gù"). Giọng thu giữ nguyên.
- Clip 0175 sau 43 s là khung trống (chỉ có tiếng): mọi đoạn lấy tiếng từ đó phải phủ B-roll hết.
- Kết bằng montage có nghĩa (HLV hướng dẫn, khách tập, dáng đứng sau khi chỉnh) + CTA, không kết bằng talking head dài.

## Anatomy-to-exercise + re-edit feedback (12/2026, video B v3)
- **Sub = đúng lời HLV nói.** Chỉ bỏ từ đệm ("cái") và sửa lỗi nhận dạng; không thay từ khác (chủ kênh bắt lỗi "giúp mọi nhóm cơ"
  khi HLV nói "để cho tất cả các nhóm cơ"). Viết `SUBS` theo giây gốc của từng piece rồi quy đổi bằng `_at`.
- Lời thoại liền mạch: mỗi piece là một câu trọn ý (hook bắt đầu từ đầu ý, ví dụ "Thông thường thì chúng ta ở cuộc sống hiện
  tại…"); đổi hình bằng B-roll/punch-in trên cùng clip đồng bộ tiếng, không quay lại góc nói nhiều lần.
- Nhân vật: mẫu áo đen = nhân vật đánh giá (nghiêng, sau lưng, cận vai, tay HLV chạm/chỉnh). Ưu tiên cảnh trám có HLV chạm
  vào mẫu áo đen, sau đó mới tới khách tập tạ; không chèn squat/tập chung để lấp chỗ.
- Nhóm cơ được nhắc → card giải phẫu nền đen (`anatomy_plate.py`): bản vẽ chuẩn (Gray's 1918 / Bouglé 1899, public domain),
  một màu nhấn, cơ khác xám mờ, nhãn tiếng Việt tĩnh, không glow / hologram / line bay; xuất hiện đúng lúc từ đó được nói,
  ~1.5–3 s, rồi hard cut sang bài tập của nhóm cơ đó. Nhãn nhỏ tên bài (Romanian Deadlift, Hip Thrust, Face Pull…) chỉ khi bài
  đang trên hình và đã được gọi tên.
- Thiếu footage / hình giải phẫu chuẩn thì **đánh dấu thiếu**, không tự tạo. (v3 thiếu bản vẽ cơ mông lớn lớp nông.)
- C0004 = seated cable row quay ngang, lưng hở thấy xương bả vai, HLV chạm lưng (xoay "cw").

## v4 notes (12/2026)
- Chủ kênh duyệt từng giây cảnh mẫu áo đen; ngoài các giây được duyệt thì dùng footage HLV + khách khác (0087 gập đùi sau,
  0089 kéo dây ngồi, 0091/0092 face pull cùng một khách, new2 máy cáp, new5 chỉnh gập hông, new4 squat cùng khách).
- **Không ngắt cụt tiếng:** đoạn giải thích của một clip chạy thành MỘT take liền (không đảo thứ tự câu để khớp hình);
  `GAP_KEEP = 0.60`, `PAD_IN/OUT = 0.12/0.28`; để HLV nói hết ý cuối (face pull: "…bài tập thần thánh dành cho những người
  có tình trạng gù") rồi mới vào CTA.
- Đã sửa lỗi nháy 1 frame nền giữa hai cảnh chèn liền nhau (plate.py tính số frame từ mép đã làm tròn; final.py bật overlay
  theo cửa sổ nửa frame, `eof_action=repeat`). Kiểm tra bằng cách so từng frame với plate ở các đoạn plate trống.

## v5 notes (12/2026, owner feedback on v4)
- **Mở đầu = âm intro + vào thẳng ý chính.** Cắt câu dẫn ("Thông thường thì chúng ta ở…"), hook bắt đầu đúng âm đầu của
  "cuộc sống hiện tại…" (tìm bằng năng lượng âm, ASR lệch); `PRE_ROLL = 1.3` giữ khung đầu + tiêu đề trong lúc chạy âm intro
  (riser từ video tham chiếu 2 của chủ kênh). Khi có `PRE_ROLL`, `timeline()` của plan bắt đầu từ `PRE_ROLL` (như example-14).
- **Đường nối các điểm dáng đứng kiểu video tham chiếu 1:** `CHAIN` trong beats (overlay_human `chain()`): đường dọi đỏ mảnh
  dọc khung, chấm tròn trắng (tai → cổ → vai → hông) nối dần bằng đường trắng mảnh, nhãn nhỏ; vẽ TRÊN footage đang chạy và
  bám theo người bằng `track.py` (template match), không đứng hình. Không đặt chấm dưới y ~1600 (đè phụ đề).
- **"Bị gù" → chia đôi khung:** trên = ảnh minh hoạ dáng gù chủ kênh gửi, dưới = mẫu áo đen nghiêng đầu (clip dựng sẵn
  `vstack`, phụ đề nằm ở nửa dưới trên footage).
- **Ít cảnh trám hơn:** câu chuyển ý cho HLV nói trên hình (crop chặt chỉ HLV khi khung rộng có mẫu chưa duyệt), chỉ chèn
  cảnh đúng nội dung câu.
- **Giải phẫu ưu tiên vẽ lên cơ thể** (như ref 1): `onbody.py` dán bản Gray409 lên lưng trần của khách (chỉ trên vùng da, tóc/dây/áo
  vẫn ở trên), bám người theo template match, một màu nhấn cho cơ được nhắc. Card nền đen chỉ dùng khi không có footage
  góc đúng (đùi sau, ngực).
- **Gọi tên bài tập → tiếng chụp ảnh (shutter)** đúng lúc nhãn tên bài hiện. `SFX = [(t, "sfx/x.wav", dB)]` trong beats;
  final.py nhận đường dẫn .wav tại reel. Mức: intro -4 dB, shutter -5 dB (nghe rõ trên giọng, không át).

## v6 notes (12/2026): full diagnosis + solution in one reel
- Chủ kênh muốn cả phần **giải thích / chẩn đoán** của 0173 (từ 0:20: duỗi gối → ngồi nhiều → gù → xương chậu → trọng tâm
  dồn gót → duỗi gối, đùi trước gồng → trọng tâm đổ trước) rồi mới tới giải pháp + bài tập. Cắt ở cuối câu trọn ý (75.94),
  bỏ câu bị ngắt giữa chừng và phần nói chuyện ngoài lề.
- **SFX chèn dưới giọng, không dừng hình, không tắt tiếng người nói** (`PRE_ROLL = 0`); intro -14 dB, click khi hiện chấm -14 dB,
  shutter khi gọi tên bài -7 dB: luôn thấp hơn giọng ~15 dB.
- Phần chẩn đoán chỉ có một take đồng bộ: đổi khung theo từng câu bằng piece riêng (zoom + `FOCUS` vào bộ phận được nói:
  ngực, xương chậu, chân, gót), câu chuyển ý để rộng thấy HLV; đoạn HLV chạm gối mẫu giữ nguyên.
- Chấm nối chỉ đặt khi khớp thấy rõ và người đứng yên/nghiêng: mẫu hay xoay lưng nên dùng cận chân (hông–gối–cổ chân, gót chân)
  thay cho tai–vai ở các đoạn đó. Nhiều chuỗi chấm: `CHAINS = [dict(...), ...]`; `track.py` nhận thêm start/dur để bám trên plate.
- Phụ đề > 36 ký tự bị tự thu nhỏ: tách thành 2 nhịp theo thời gian từng từ.
- Còn thiếu: bản vẽ chuẩn xương chậu nhìn nghiêng và cơ đùi trước nhìn nghiêng (không tự vẽ).
- Khung chia đôi "bị gù" (sửa của chủ kênh): cả hai nửa dùng ảnh chủ kênh gửi: dáng gù ở trên, dáng thẳng ở dưới, **lật ảnh để
  hai người cùng quay một hướng**. Nền trắng nên phụ đề trong đoạn đó chuyển chữ gần đen (`CAP_DARK = [(t0, t1)]`), cùng font,
  không thêm khung. plate.py đưa mtime của clip vào tên cache, dựng lại clip cùng tên không bị dùng bản cũ.
- **Bản chốt video B (chủ kênh duyệt, 12/2026)** = example-23: chẩn đoán 0173 từ 0:20 + giải pháp/bài tập, 1:40.
- **Để người nói hết câu, không cắt vào chữ cuối** (sửa của chủ kênh): mốc từ của ASR hay kết thúc sớm, ví dụ "trước" ASR ghi
  hết ở 75.90 nhưng thực tế kéo tới ~76.17. Điểm kết piece đặt ở khoảng lặng SAU chữ cuối, đo bằng năng lượng âm (khung 20 ms),
  không đặt theo `e` của từ. Kiểm tra lại trên bản xuất: chữ cuối phải tắt hẳn trước điểm cắt ≥ 0.1 s.
