---
description: "Lỗi thường gặp khi dựng video (ffmpeg, Remotion, Whisper…) và cách tránh."
---

# Lỗi đã gặp và cách tránh

## Quy trình
- **AI làm thiếu bước dù đã đọc skill** (Codex, tập DJI 0057, 27–28/11/2026: sửa trên bản dựng cũ, tự viết script ghép và chuẩn âm, video không có hiệu ứng mới): đi theo phiếu việc (`automation/work-ticket/README.md`); lệnh tạo dự án tự mở phiếu, cổng giao chặn video chưa qua phiếu, bản cuối không có dấu xuất chính thức bị `check-final.py` chặn.

- **Bản đủ phiếu nhưng chuyển động quá thưa (DJI 0056):** kế hoạch chỉ nêu những cảnh đã chọn, bỏ sót các đoạn ý còn lại. Duyệt bằng ảnh tĩnh đã xác nhận bố cục nhưng bỏ lọt nhịp chuyển động khi phát. Phiếu B6 yêu cầu bản đồ ý và biên bản phát liền mạch theo khối 17.

## Công cụ
- **ffmpeg của Homebrew không có `drawtext`** (không có freetype) nên không viết chữ bằng ffmpeg được; mọi chữ được làm trong
  Remotion hoặc Pillow.
- **`python3 -I` tắt thư mục user-site** nên Pillow (cài `--user`) không import được. Script cần Pillow (`credits-card.py --card`, `safe-zone.py`) chạy bằng `python3` thường; script khác chạy `-I` cho an toàn.
- `timeout` không có trên macOS — không dùng.
- **Whisper ở nơi ồn** bịa đặt "Hãy subscribe cho kênh…" và lặp câu hàng chục lần ở bản chép dài; mốc từng từ lệch 0,5–2 s thì điểm cắt dùng `break-points.py`, mốc phụ đề kiểm bằng `check-caption-sync.py` (khối 01–03).
- **Chép kịch bản tập trước** nghĩa là nhân bản kiểu trình bày, nên mỗi tài nguyên phải được chẩn đoán lại (`layout-design/selection-guide.md` bước 0); render bị chặn nếu thiếu bước này.
- Lệnh `rm` với biến: luôn `"${VAR:?}"` để không bao giờ xoá nhầm khi biến rỗng (Claude Code chặn dạng `rm -f "$X/$Y"`).
- npm báo `allow-scripts` cho esbuild thì chạy `npm approve-scripts esbuild` (create-project.sh đã làm).

## Video gốc bất thường
- iPhone đã cắt khung (ví dụ: 770×1368) hoặc 720p: component vẽ theo 1080×1920 nên `apply-cleanup.py` tự phóng về khung chuẩn (tỉ lệ ≈ 9:16 thì đúng 1080×1920). Luôn chạy bước làm sạch, kể cả khi không cắt gì.
- Quay ngoài trời / micro điện thoại: lời nói chỉ to hơn nền ồn khoảng 8–10 dB thì ngưỡng cố định "nền + 12 dB" coi cả video là im lặng ("Không thấy lời nói thật"). Ngưỡng hiện nay lấy min(nền + 12, điểm giữa nền và lời nói).

## Remotion
- Cảnh chiếu lại video gốc (`layout` person-box, `callToAction`) đọc khung từ file gốc lớn (1,6 GB) thì quá hạn chờ 28 s khi máy tính bận. render-layers.mjs đã đặt `timeoutInMilliseconds: 240000`, 2 luồng cho cảnh có video; lỗi giữa chừng thì `TIEP=1 node render-layers.mjs` chạy tiếp. Chỉ render mỗi lúc MỘT dự án (8 GB RAM).
- Không đặt `"type": "module"` trong package.json — import không đuôi (`./scenes`) sẽ hỏng.
- `defaultProps` phải là dữ liệu thuần (JSON) — truyền tên loại cảnh (`type`), không truyền component/hàm.
- Chữ trong khung `overflow: hidden` (hiệu ứng trồi lên) **cắt mất dấu dưới** (ạ, ợ) nên thêm `paddingBottom` và `marginBottom` âm.
- Chờ font bằng `delayRender` và `document.fonts.load` (đã có trong source.jsx); thiếu thì khung đầu dùng font dự phòng.
- Máy 8 GB RAM: `concurrency: 4`. Lần chạy đầu tải Chrome headless (khoảng 100 MB).
- Chữ to (kinetic, hook) tự co cỡ theo dòng dài nhất (≈ 0,46 em/ký tự với Barlow Condensed in hoa có dấu) thì không xuống hàng lẻ; đổi font thì đo lại hệ số.
- Chữ dài tự xuống dòng thì đè lên phần tử bên dưới. Component nên tự giảm cỡ chữ theo độ dài; luôn kiểm tra bằng ảnh chụp.

## Ảnh (Openverse / Wikimedia)
- Openverse chậm, hay quá hạn chờ 30 s thì đặt hạn chờ 90 s, thử lại, chạy tuần tự.
- Openverse có lúc ngừng hoạt động hẳn (mọi lượt gọi quá hạn chờ) nên `openverse-image-library.py` tự chuyển sang API Wikimedia Commons (lọc bỏ NC/ND, ảnh < 1000 px); từ khoá nên cụ thể, có tên địa danh ("Tokyo street pedestrians" ra ảnh, "walking shoes" trả rỗng).
- **Wikimedia trả 429 cho urllib của Python** và cho tải song song, nên dùng curl, chạy tuần tự, nghỉ 0,4–0,5 s giữa các lượt.
- Wikimedia chỉ cho độ rộng thu nhỏ chuẩn (500, 960, 1280); độ rộng khác trả lỗi 400.
- Không đưa email/tên người dùng vào User-Agent.
- Ảnh có người nổi tiếng dễ nhận ra (ví dụ: vận động viên hút xì gà) thì bỏ. Clip-art giữa ảnh chụp thì lạc tông, bỏ.
- Ảnh CC BY / BY-SA bắt buộc ghi nguồn nên ghi vào `image-credits.txt` để dán vào mô tả bài đăng (video không có màn nguồn ảnh cuối).
  Cách ghi nguồn này hợp lệ khi video đăng kèm mô tả; Claude nhắc người dùng dán vào mỗi lần đăng.

## ffmpeg ghép video
- `split` một ảnh lặp vô hạn ra nhiều nhánh làm bộ nhớ tăng rất lớn, nên làm sẵn ảnh có alpha thay vì ghép mask lúc chạy.
- Clip ProRes 4444 alpha: `yuva444p10le`; overlay bằng `setpts=PTS-STARTPTS+<giây>/TB` + `eof_action=pass`.
- Âm thanh gốc 44,1 kHz ghép với đoạn câm 48 kHz thì dùng `aresample=48000` trước `concat`.
- **`anullsrc` mặc định là u8 (8-bit)** nên `concat` với tiếng gốc hạ CẢ bài xuống 8-bit cộng dither, làm tiếng rè/xì suốt video (dải > 12 kHz tăng khoảng 11 dB; rõ nhất ở bản thu nhỏ tiếng). Luôn `aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo` cho MỌI nhánh audio trước `concat`/`amix`. Kiểm: năng lượng `highpass=f=12000` của bản cuối ≈ bản gốc (±1 dB).
- Mốc thời gian luôn làm tròn về khung (`round(sec * fps)`) ở mọi nơi (scenes, timeline, preview) để khớp nhau.
- 17 clip ProRes ≈ 2 GB — Claude báo người dùng về dung lượng.

## Làm sạch video gốc (chế độ 1 video)
- **Video cũ của kênh cũ**: hay có **chữ / viền in cứng vào hình** — dải tên tập, ngày và website ở đáy (từ dòng khoảng 902/1080), viền trắng bo góc sát mép (khoảng 40 px). Luôn xem 1 khung ở giữa video **cỡ lớn** trước khi dựng; có thì cắt khung 16:9 bên trong rồi phóng lại 1920×1080 (`crop=1592:896:200:0` cho dải đáy; `crop=1808:1017:56:31` cho viền), làm TRƯỚC face-position.sh.
  Màn tít mở đầu cũ ("PODCAST TẬP 4…") và lời chào/giới thiệu kênh cũ thì cắt (shared-rules mục 2, làm lại video cũ).
- **Whisper chép ảo giác** cả bài một câu ("Hãy subscribe cho kênh Ghiền Mì Gõ…") ở video có tiếng trầm/nhạc mở đầu nên analyze-cleanup.sh tự chép lại với tiếng đã lọc (`highpass=f=120,dynaudnorm`); còn ảo giác thì thêm `-mc 0` (tắt ngữ cảnh) và chép riêng đoạn đầu rồi ghép.
- Chỉ cắt vài đoạn (lời chào) ở video dài thì **không chép lại** bản sạch: `shift-transcript-timestamps.py "$P"` dời lời bản thô sang mốc bản sạch.
  Đặt mốc cắt ở khoảng lặng thật (đo RMS 50 ms), không theo mốc từ của Whisper (lệch khoảng 0,3–0,5 s thì cắt mất một phần chữ "Đò").
- Bản thô đổi tên thành `source-video-raw.<ext>` TRƯỚC khi ghi `source-video.mp4` — macOS coi `source-video.MP4` và `source-video.mp4` là một file, ghi thẳng sẽ đè mất bản gốc đang đọc.
- Mốc trong `cut-points.json` luôn là mốc **bản thô**; mốc trong scenes.js là mốc **bản sạch** — quy đổi qua `segments.json`.
- Whisper kéo dài mốc cuối từ vào khoảng lặng nên tìm khoảng lặng bằng `silencedetect` (ngưỡng = nền ồn + 12 dB), không bằng khoảng cách giữa các từ.
- Mỗi đoạn có fade âm 15–30 ms ở hai đầu, không thì điểm cắt kêu "tách".
- ffmpeg 8 bỏ `-filter_complex_script` nên dùng `-/filter_complex <file>`.
- libx264 1080×1920 trên máy tính 8 GB mất khoảng 18 phút cho 3,5 phút video; `h264_videotoolbox -b:v 20M` chỉ khoảng 1,5 phút.
- Câu "giống câu trước" chưa chắc là nói lại: "master… thành siêu cao thủ…" là người nói giải thích lại có chủ ý nên giữ.

## Đổi khung (dọc ↔ ngang)
- Component luôn vẽ trên toạ độ khung dọc 1080×1920; khung ngang chỉ do `layout.js` (Place) thu/đặt lại nên không sửa toạ độ trong component cho khung ngang. Loại cảnh toàn màn hình mới phải thêm vào `FULL` trong layout.js.
- Khung ngang từ gốc dọc: `Scrim` tự tắt (nền hai bên đã tối); `two-sides` render H.264 đặc (không alpha) khoảng 1,3× thời lượng video.
- Khung ngang từ gốc dọc mà đã nâng khung thì đáy cột lộ dải làm mờ; `lift-frame.py` nay tự bỏ qua khi `output.js` là khung ngang. Tư liệu quay màn hình đặt vào thẻ thì soát lại vùng riêng tư ở đúng khung cắt của thẻ (ô toạ độ bản đồ lộ ở mép trên, 05/12/2026).
- Dò mặt: Vision (`face-recognition.swift`) — biên dịch lần đầu khoảng 2 phút, lưu ở `~/.cache/edit-video-by-style/faces`.
- Khung cắt dọc đổi vị trí bằng `sendcmd` + `crop@rf x` (crop nhận lệnh x); đường dẫn file lệnh không được có dấu `:`.
- Người nói được đoán theo độ cử động miệng (độ lệch chuẩn của độ mở môi trong câu) — hai người cùng cười/nói chen nhau dễ sai, nên cảnh quay đánh dấu `?` trong plan.md phải đọc câu nói để quyết.
- `check-frames.sh` với mốc vượt thời lượng video thì lỗi "Could not open encoder" và giữ sheet CŨ; mốc phải < thời lượng.

## Nội dung chữ
- Tránh tên riêng chưa chắc chính tả bằng cụm chung chung (viết "ĐI BỘ MỖI NGÀY" chứ không "HARUKU") thì người dùng thấy minh hoạ sai ý. Hiện đúng tên theo Whisper và hỏi chính tả trong báo cáo.

## Vị trí lớp phủ (không che người nói)
- Dải lớp phủ cố định ở đáy che cằm/miệng khi quay selfie trong xe, cầm máy thấp (mặt nằm ở y khoảng 860–1170 trên 1920) thì người dùng chốt: hiệu ứng không toàn màn hình **không được che nhân vật**, vị trí không cố định. `face-position.sh` dò mặt (Vision, 2 khung/giây) ghi vào `position.js`; ưu tiên 2 điểm neo (đáy/đỉnh) để các cảnh không đổi vị trí thất thường.
- Vision cho khung mặt không gồm tóc/cổ thì script nới lên 0,4 chiều cao mặt và xuống 0,25; lấy phân vị 5–95% của cả cảnh (đầu lắc qua lại). Đoạn không thấy mặt (quay màn hình xe, cảnh đường) thì giữ vị trí mặc định.
- Selfie vừa đi vừa quay (IMG_3196): mặt to (cao khoảng 440 px) và nhún liên tục thì đệm cổ 0,25 mặt cộng phân vị 95% làm mọi cảnh báo "che mặt". Khung Vision kết thúc ≈ cằm nên hiện nay đệm 0,06 mặt, phân vị 93%, cho thu tới 55%. Thẻ ở 55–60% chữ khá nhỏ — cảnh nhiều chữ nhỏ nên đổi sang chữ to/biểu tượng hoặc cảnh toàn màn hình.
- `face-position.py` đọc `FULL` trong layout.js: dòng FULL có nhánh điều kiện (`...(project.podcast ? [] : ['card'])`) nên phải lấy mọi tên trong cả dòng (đã sửa); đọc thiếu thì thẻ toàn cảnh bị coi là lớp phủ và báo "che mặt" sai.
- Đổi mốc cảnh mà quên chạy lại `face-position.py` thì cảnh mới không có trong position.js nên về vị trí mặc định (có thể che mặt).

## Chữ tiếng Việt (chữ to)
- Barlow Condensed in hoa, `lineHeight` khoảng 1 và khung `overflow: hidden` chừa cố định 34/30 px nên ở cỡ 140–150 px dấu chồng dòng dưới chạm dòng trên ("NGẪU", "NHIỀU"), dấu nặng bị cắt ("BỊ" thành "BI"). Đã sửa cho CẢ HAI skill bằng `VIETNAMESE_LINE_METRICS` (podcast-frame.js: giãn 1,14, chừa
  0,5 em trên / 0,32 em dưới; chữ to tối đa 120, hook tối đa 118). Component chữ to mới phải dùng `VIETNAMESE_LINE_METRICS`. Luôn kiểm ảnh chụp phóng to Ầ Ễ Ỗ Ị Ự.

- **Hai dòng chữ to xếp chồng** cần khe `VIETNAMESE_LINE_METRICS.gap` = 0,24 cỡ chữ (trước 0,1): dấu nặng dòng trên và dấu chồng dòng dưới chạm nhau ("MỘT NGÀY" / "RẤT LÀ ĐẶC BIỆT" — dấu dưới Ộ chạm dấu Ấ, người dùng chỉ ra). Nhãn có thể tự xuống dòng dùng `lineHeight: VIETNAMESE_LINE_METRICS.lh + VIETNAMESE_LINE_METRICS.gap`. Ngoại lệ: dòng nằm trong ô màu (hook) đã có đệm riêng thì khe 0,06 (khe lớn đẩy ô lấn sóng âm).
- **Chữ to đứng ngay sau một dòng/khối khác** (kicker, vạch màu, "BƯỚC n", khung ảnh) phải chừa phía trên `aboveGap(size)` =
  0,4 cỡ chữ cho dấu chồng — đã gặp (IMG_3196, cảnh "cái cây"): "GỐC RỄ" đè lên dòng "Phải nuôi đến cả năm trời", và dòng đó
  lại chạm mép dưới khung ảnh (chữ đặt sát mép ảnh). Montage dọc hiện nay: ảnh y 440–1010, chữ bắt đầu 1044 (cách ảnh 34 px), chữ to tối đa 120. Viết component mới: không xếp chữ to ngay dưới chữ khác bằng margin cố định nhỏ; luôn chụp thử khung có Ố Ễ Ỗ.

- **Lớp phủ tràn xuống dải phụ đề**: ô có nội dung cao hơn dải lớp phủ (435 px trong toạ độ component) thì khi đặt sát trên phụ đề, phần thừa nằm dưới phụ đề (người dùng chỉ ra: "10 TRIỆU" bị phụ đề đè). `Place` hiện nay có mép chặn bắt buộc (`Clip`) ở đỉnh dải phụ đề (dọc tự quay y 1280; podcast `PODCAST_FRAME.contentBottom`). Mép chặn chỉ là lưới an toàn: phần tràn sẽ bị CẮT — component phải tự vừa dải (CardShell có maxHeight); chụp thử thấy chữ/hình bị cắt ở đáy thì rút nội dung hoặc giảm cỡ.

## Template dùng chung với podcast
- `podcast-frame.js`, `stage.jsx`, `timeline.jsx`, `full-screen-horizontal.jsx`, `icons.jsx`, composition `background` thuộc skill edit-podcast;
  mọi nhánh podcast chỉ bật khi `project.podcast`. Sửa template thì chụp thử cả một dự án tự quay (ví dụ: edit-img0499) lẫn một dự án podcast (dọc và ngang) trước khi coi là xong.
- `theme.js`: SAFE dọc cố định (bottom 1420, rộng 830) — đúng cho mọi dự án dọc 1080×1920 (apply-cleanup.py luôn đưa về khung này).

## Phụ đề
- Lần chạy Whisper theo từ (`-ml 1`) và theo câu cho kết quả khác nhau; cả hai đều có thể đè câu bịa đặt lên câu thật cuối video ("Hãy subscribe cho kênh Ghiền Mì Gõ…" ở chỗ David nói "Xin chào") thì đối chiếu lần chạy ở `checks/cleanup/`.
- Khung chữ phụ đề rộng khoảng 37 ký tự ở cỡ 42 px; dòng dài hơn thì `textWrap: 'balance'` chia đều 2 dòng, tránh rơi 1 chữ.

## Giao tiếp
- Người dùng không xem được video trong khung chat thì Claude gửi file bằng SendUserFile và mô tả cảnh theo mốc thời gian.
- Mật khẩu, tải video từ mạng: `../../shared-rules.md` mục 8.

## Một quy trình, một khuôn dựng
- **Hai khuôn dựng song song làm hiệu ứng mới không tới được clip nổi bật và vlog** (gặp 29/11/2026, clip nổi bật quán cà phê): hiệu ứng có mẫu chỉ nối vào `remotion-template`, còn clip nổi bật và vlog dựng bằng khuôn ghép (`show.jsx`, `pow`, `chips`, `action`) nên ra lại hiệu ứng cũ đã lưu trữ, máy soát không chặn được.
  Luật: mọi video đi qua `create-video.sh` và một khuôn duy nhất (`../../shared-rules.md` mục 8); khuôn ghép cũ chỉ còn ở `../archive/` để dựng lại dự án cũ.
- Thẻ trắng hiện trước chữ hơn 1 giây trông như khung trống: đặt `start` của thẻ bên sát mốc dòng đầu (khoảng 0,3 s trước), soát bằng bảng ảnh mỗi giây của bản cuối.

## Chế độ ghép nhiều clip (dự án cũ dựng bằng khuôn ghép đã lưu trữ)
- **macOS không phân biệt hoa/thường tên file**: `show.jsx` và `show.js` là MỘT file nên import nhầm, lỗi "A value of `undefined` was passed to the `component` prop". Đặt tên khác hẳn (show.jsx và cut-list.js).
- **Whisper bịa đặt câu khi không có lời** ("Hãy subscribe cho kênh Ghiền Mì Gõ…" lặp cả clip) thì so với `loudness.txt`, cắt đoạn có tiếng rồi chạy lại với `-mc 0`.
- Clip iPhone có metadata xoay (−90°): ffmpeg tự áp khi chuẩn hoá (create-montage.sh) nên luôn dùng `public/video-segments/cN.mp4`, không đưa .MOV gốc vào Remotion.
- Đoạn máy cầm ngang: xoay riêng bằng `transpose=2` (mặt đất bên trái thành xuống dưới) hoặc `transpose=1`, kiểm bằng 1 khung.
- Remotion 4.0.5xx: `startFrom` đã đổi tên thành `trimBefore` (OffthreadVideo, Audio).
- Hiệu ứng, nhạc và tiếng gốc cộng lại dễ chạm 0 dB nên export-show.mjs tự loudnorm (−14 LUFS, đỉnh −1,5 dB).
- zsh KHÔNG tách biến chưa trích dẫn thành nhiều đối số: `node preview-stills.mjs $ARGS` truyền cả chuỗi làm 1 đối số nên dùng `${=ARGS}`.
- zsh: `$n:l…` trong chuỗi bị hiểu là modifier (`:l` = chữ thường) nên viết `${n}` khi ngay sau là dấu `:`.
- `glob` của ffmpeg sắp chữ cái (11.8 trước 2.3) nên ghép sheet bằng `ls | sort -n`.
- Toạ độ ước lượng từ ảnh thu nhỏ dễ sai; lấy bằng khung có lưới `drawgrid` ở đúng mốc giây trong clip.
- `node stills.mjs` đôi khi báo "Timed out … connect to the browser" lần đầu (Chrome headless khởi động chậm) thì chạy lại là được.
- Contact sheet 24 khung của clip ngắn (8 s) có bước 0,34 s — không ước lượng mốc theo số thứ tự khung như clip dài; tính lại `t = i * DUR/24`.
- Render cả video lỗi "delayRender … Fetching …/proxy?src=…cN.mp4 … not cleared after 28000ms" / "ECONNRESET": bộ trích khung quá tải với clip dài và concurrency 4 nên export-show.mjs dùng concurrency 3, timeoutInMilliseconds 120000, offthreadVideoThreads 2 (đã sửa trong template).

## Nâng khung (lift-frame.py)
- Mốc mặt dò 2 khung/giây; người đi nhanh có thể lệch — luôn xem 1–2 khung sau khi nâng. Mặt gần đỉnh (đỉnh đầu < 230) thì script tự giảm mức nâng; nếu cả hai đầu đều chật (mặt to chiếm cả khung) thì không nâng được, để nguyên.
- cut-list.js đọc bằng `node --input-type=module` — lỗi cú pháp cut-list.js (thiếu dấu phẩy sau chú thích cuối dòng) làm lift-frame.py báo
  CalledProcessError; chạy `node -e "import('file://…/cut-list.js')"` để thấy dòng lỗi.
- `cite` có `{label: undefined}` nên JSON thành `{}`: kiểm `'cite' in s`, không dùng `s.get('cite')`.

## Highlight (dùng chung template với cut-highlights; các dòng nhắc montage-template, highlight-cut-list.py chỉ đúng cho dự án cũ)
- `motion/src/highlights.js` = null ở mọi dự án thường; có dữ liệu (apply-highlights.py) thì phụ đề hiện thanh tập gốc và hiệu ứng tua (transition.jsx, chỉ khi bật `--jump-style`) và export-final.py trộn `assets/sound-effects/transition.wav`. Sửa Captions/Timeline thì chụp thử cả dự án thường lẫn highlight.
- export-final.py: chỉ số đầu vào của màn nguồn ảnh phải đếm sau mọi tiếng hiệu ứng (trước đây cố định n + 1 thì sai khi có ting).
- Highlight ở video người nói: phụ đề lên 40 px nhường thanh tập gốc thì dải lớp phủ phải dừng sớm 40 px (CAP_H = 180 trong layout.js
  + face-position.py khi highlights.js có dữ liệu), không thì ô chữ (hook) chạm phụ đề 2 dòng (gặp ở IMG_3196). Sửa CAP_H ở một nơi thì sửa cả hai.
- Highlight người nói dựng bằng montage-template: sửa `show.jsx` phần `HIGHLIGHTS/TONE/MUSIC.tracks/jump` thì chụp thử cả một dự án vlog thường (`edit-vlog-nhan-xe`) để chắc không đổi gì khi `HIGHLIGHTS = null`.
- Nhạc Pixabay to nhỏ rất khác nhau (−9 … −20 LUFS) nên đặt `gain` theo bài (highlight-cut-list.py / apply-highlights.py `GAIN`), đo lại khi thêm bài.
- Pixabay chặn tải bằng curl / fetch thẳng CDN (403) — Claude nhờ người dùng bấm "Free download"; không vượt qua chặn này.

- create-montage.sh: lưới khung mỗi 13 s — phần dư cuối < 0,6 s (clip 13,17 s) không ra khung nào nên ffmpeg lỗi, cả dự án dừng (gặp ở vlog leo núi 48 clip) nên bỏ phần dư đó.
- Montage: lớp chữ toạ độ cố định (thẻ địa điểm top 1060…) đè phụ đề 2 dòng nên canh đáy vào `LOW_Y`.
- Hình lật ngang/lộn ngược lúc rút máy khỏi túi có độ sáng/độ tương phản/YDIF như cảnh đi bộ thường thì không dò bằng signalstats được;
  chỉ bắt được bằng mắt trên `checks/segments/` (c13 vlog leo núi).
- Remotion `bundle()` chép CẢ `public/` (clip gốc) vào thư mục tạm mỗi lần chạy, không tự xoá thì vlog 48 clip: 205 bản sót, đầy ổ, render treo/ENOSPC. Mọi script render/stills hiện nay `fs.rmSync(serveUrl)` ở cuối; script tự viết thêm cũng phải dọn.
- Chữ đè phụ đề lặp nhiều lần (thẻ địa điểm, danh sách `chips`): nguyên nhân chung là đặt vị trí bằng ƯỚC chiều cao (top cố định, n × cỡ chữ) trong khi chữ dài tự xuống dòng. Luật: lớp chữ KHÔNG BAO GIỜ đặt `top` ước lượng — neo ĐÁY vào LOW_Y (translateY(-100%)) để khối mọc lên; chữ một dòng thì tự thu cỡ theo mục dài nhất; show.jsx chặn cứng mọi lớp không toàn màn hình ở mép trên dải phụ đề (lưới an toàn, như layout.js chế độ 1 video / PF.contentBottom podcast). Chụp soát ở CUỐI mỗi lớp (vlog-cut-list.py in sẵn mốc), không chụp lúc mới hiện.
- Sửa `asset-library/` khi dự án ĐÃ tạo: dự án giữ bản chép thật (`cp -RL`) nên chép file vừa sửa vào `<dự án>/motion/src/library/` rồi mới chụp/render (đã gặp: Illus lưới 2 cột chưa vào dự án VF3).

## Điểm nhấn trên người `emphasis`
- Selfie vừa đi vừa quay: mặt xê dịch 30–40% chiều ngang trong một cảnh thì đặt chữ theo trung vị mặt sẽ đè mặt. `emphasis-position.py` ghi khoảng mặt (`l`, `r` = phân vị 10/90 suốt cảnh), emphasis.jsx đặt chữ ngoài khoảng đó và chừa 0,3 bề rộng mặt.
- Khung ngang KHÔNG đặt chữ dưới cằm (đè miệng và phụ đề). Hết chỗ thì chữ tự thu cỡ cho vừa; chữ dài thì ngắt 2 dòng (tối đa 9 ký tự / dòng) để giữ cỡ to.

- **Bố cục "người thu vào ô" (khung ngang): thẻ chữ canh giữa vùng trống bị đẩy lên đè dấu góc kênh** (BrandMark ở top 228 px) khi thẻ cao. Vùng nội dung hiện nay bắt đầu từ `max(SAFE.top, 320)`. Soát bằng ảnh rải đều cả video, không chỉ ảnh giữa cảnh.

### Lỗi khung ngang David chỉ ra (4 video cũ làm lại)
Nguyên nhân gốc chung: template được dựng cho khung dọc trước; các video ngang trước đó đều là podcast (dấu góc nằm trong sân khấu), nên khung ngang người nói chưa từng chạy với dấu góc. Lỗi không do bài học video mẫu xoá gì; riêng `layout.jsx` (từ bài học) đã chép số 300/320 theo giả định cũ.
- **Dấu góc thấp:** `top: 228` là số của khung dọc, được dùng luôn cho khung ngang (21% chiều cao). Nay `BRAND_TOP` theo khung (`theme.js`).
- **Điểm nhấn đè dấu góc** ("TỪ 98 ĐẾN 2002"): `emphasis.jsx` chỉ tránh mặt. Nay chữ cạnh mặt không lên trên `BRAND_BOT + 24`.
- **Màn chốt ngang đè dấu góc:** ô video 56% bề ngang và dấu góc vẫn vẽ. Nay ô 50%, dấu góc ẩn trong `callToAction` khung ngang, thẻ kết thúc trên thanh thời gian.
- **Thiếu thanh thời gian:** từng chỉ bật cho podcast và highlight. Nay bật cho mọi video dài (`src/progress-bar.js`), phụ đề lên trên thanh (`CAPTION_HEIGHT` +40).
- Soát: chụp `captions@<giây>` cùng cảnh để thấy dấu góc và thanh; với khung ngang luôn chụp ít nhất một cảnh điểm nhấn, một bố cục, màn chốt.

## Video nhiều người / phỏng vấn (video "5 nguyên tắc", 2 người ngồi bàn)
- Bản cũ chỉ giữ MẶT LỚN NHẤT thì không biết có người thứ hai: thẻ `side-card` đè mặt khách, ô `person-box` (ô đứng, tâm theo mặt chủ) cắt nửa mặt khách. Nay `emphasis-position.py` ghi mọi người và người đang nói; graphic đi qua `library/person-space.js`.
- Người quay nghiêng: Vision hay mất mặt nên `emphasis-position.py` lấy chỗ ngồi quen của người đó (`estimated: true`). Máy quay di chuyển nhiều (vlog đi bộ 2 người) thì cách gom chỗ ngồi theo bề ngang không còn đúng — soát kỹ khung.
- Ghép giọng với người: so cử động miệng của mỗi người với MỨC THƯỜNG của chính họ (mặt nghiêng có số đo miệng nhỏ hơn hẳn).
- Thẻ tên khách: `anchor: 'left'|'right'` — lúc giới thiệu người đang nói là chủ, nhưng thẻ phải nằm cạnh khách.
- Khung ngang: `lower` (thẻ tên dưới) không hiện chữ, `action` đẩy câu trích ra ngoài vùng an toàn nên dùng `emphasis` (thẻ tên) và `layout` `person-box` + `card` (câu hành động) cho tới khi hai cảnh đó được làm lại cho khung ngang.
- teaser.py: mỗi đoạn một đầu vào riêng; dùng chung một đầu vào cho nhiều nhánh thì ffmpeg giữ cả video trong bộ nhớ, video 14 phút bị SIGKILL.

## Video cuộc gọi hợp tác (mất 4–5 giờ, gấp nhiều lần số đo thường gặp khoảng 1 giờ) — đã chặn
| Lỗi | Hậu quả | Chặn ở đâu |
|---|---|---|
| Tự đổi khung sang dọc khi David chỉ nói "tập trung vào điện thoại" | làm lại từ đầu (khoảng 2 giờ) | SKILL "Đầu vào": khung chỉ đổi khi David nói rõ khung |
| "Tập trung vào một vùng" làm bằng cắt-phóng cả khung | rác (bàn, sổ, tường) vẫn còn quanh điện thoại | `selection-guide.md` bước 2 → khung chủ thể `subject-frame.py` |
| Chỉ dùng vài kiểu cảnh quen, video dày ý mà giữa các cảnh chỉ còn phụ đề | người xem khó theo dõi | `selection-guide.md` + `diagnosis.py` → bảng ghi chú chạy `NOTES` |
| Thử kiểu cảnh bằng chụp/render: `kinetic`, `action`, `card` > 4 dòng lỗi ở khung ngang | khoảng 45 phút đổi kiểu nhiều vòng | `review-scenes.mjs` P0/P1 theo khung |
| Cảnh `illustration` bắt đầu 4 s trước phần tử đầu | 4 s nền tối che người, không chữ (bị bỏ sót tới bản cuối) | `review-scenes.mjs` P0 "màn trống đầu cảnh" |
| Vision không dò mặt trong màn hình điện thoại → đặt hình sai phía | chỉnh thủ công faces.js | `emphasis-position.py` đọc `frames.js` |
| Ghép bản cuối khi `render-layers.mjs` còn render thẻ cuối | bản cuối mất màn kết YouTube 20 s, ghép lại 30 phút | khoá `.rendering` + `export-final.py` kiểm đủ lớp |
| `normalize-loudness.py` chặn đỉnh −2,0 dB mà AAC đẩy lên −1,0 | 3 lượt không đạt; mổ xẻ giữa chừng khoảng 40 phút | hạ ngưỡng theo phần vượt, tối đa 6 lượt; SKILL "Nhịp làm việc": lỗi skill ghi `checks/skill-errors.md`, làm tiếp |
| `renderStill` màn chốt quá hạn 28 s (đọc khung từ video gốc 1,6 GB) | chụp thử hỏng | `preview-stills.mjs` timeout 240 s |
| Tạo liên kết cứng giữa bản nguồn và `source-video.mp4` rồi ffmpeg ghi ra `source-video.mp4` | ffmpeg cắt rỗng chính nguồn, mất bản sạch (dựng lại từ bản thô) | `subject-frame.py` xoá đích trùng nguồn; **không bao giờ `ln` file nguồn vào tên file đích** |
| Ảnh tĩnh `-loop 1` làm đầu vào mà không `-t` | ffmpeg chạy mãi, file 7 GB, mất 1 giờ | `subject-frame.py` có `-t`; mọi lệnh có `-loop 1` phải có `-t` hoặc `shortest` ở MỌI nhánh |
| Theo dõi việc nền bằng cỡ file thay vì thời gian dự kiến | không thấy lệnh chạy quá lâu | quá 1,5 lần dự kiến → kiểm ngay (SKILL "Nhịp làm việc") |
| `hallucinated-transcript.py` báo nhầm câu chen 0,4 s không có trong word-timestamps.srt | phải chạy thủ công phần sau của analyze-cleanup.sh | **chưa sửa** — gặp lại thì bỏ dòng đó, ghi `checks/skill-errors.md` |


## Khung chủ thể (frames.js) và cảnh có sẵn
- `emphasis` có chữ / biểu tượng: emphasis.jsx đặt cạnh mặt trong khung gốc thì với khung chủ thể chữ rơi vào khe giữa khung và cột, bị cắt (episode-busy-all-day). `layout side-card` không có chỗ thì tự chuyển `person-box` với thẻ trống. Dùng cảnh tự vẽ đặt vào cột trống: chữ nhấn `custom/chu-cot.jsx`, ảnh thật `custom/anh-canh.jsx` (cùng công thức bangO) — mẫu ở `videos/dji-0015-1211/2026-11-12-busy-all-day/2-full-version/motion/src/custom/`.
- `montage` khung ngang (MontageL) tràn ảnh xuống vùng phụ đề / vùng đỏ, mất nhãn thì không dùng; nhiều ảnh nối nhau dùng `AnhCanh` (items).
- Công cụ kiểm tra báo P2 "cùng kiểu ve liền nhau" cả khi hai component khác nhau (ảnh / chữ) — Claude ghi lý do ở scene-plan.md.

## Ảnh khi Openverse ngừng hoạt động
- Wikimedia tìm theo tên file: từ khoá đời thường dài ("man working on computer late at night") hay rỗng / 429; dùng cụm ngắn kiểu tên file ("alarm clock", "stack of books", "wall calendar", "brain anatomy model") và chạy lại riêng các từ khoá lỗi.
- Soát lại tên ảnh trong credits.tsv sau khi tải (ví dụ: "office dog…" — ảnh tối có con chó) và logo hãng ở chính giữa (vô-lăng Mercedes) thì đổi.

## Nhạc chỉ định thủ công không có hiệu lực (25/11/2026, buổi DJI_0031)
- **Hiện tượng:** chọn ba bài cho ba video nhưng cả ba ra cùng một bài (bài đầu tuyến `knowledge`).
- **Nguyên nhân gốc:** tài liệu khối 09 và chú thích trong `export-final.py` ghi khoá `music`, còn code đọc khoá `music`, nên tài liệu lệch code; script gặp khoá lạ thì bỏ qua im lặng; quy trình không có bước đối chiếu "nhạc đã áp" với kế hoạch, chỉ thấy nhờ tình cờ đọc nhật ký ghép.
- **Loại:** cách làm (học một vòng): kế hoạch chọn nhạc đúng, công cụ và tài liệu sai.
- **Đã chặn:** sửa tài liệu khối 09 và chú thích; script dừng hẳn khi thấy khoá `music`; sau ghép đối chiếu dòng "nhạc nền: …" với `scene-plan.md`.
- **Bài học chung:** tài liệu và code không khớp nhau thì tin code và sửa tài liệu ngay; công cụ không được âm thầm bỏ qua điều nó không hiểu.

## Thẻ liệt kê dính liền, không rõ ý (26/11/2026)
- **Hiện tượng:** ba ý trong một thẻ viết thường, cách nhau bằng đúng khoảng cách dòng, không có gạch đầu dòng nên đọc như một đoạn.
- **Nguyên nhân gốc:** mẫu thẻ chỉ xếp dòng, chưa có kiểu trình bày danh sách; khi chụp thử chỉ soát che mặt, chưa soát "đếm được mấy ý".
- **Đã chặn:** mẫu thẻ tự vẽ gạch, viết hoa chữ đầu, giãn giữa các ý. Câu kiểm khi xem ảnh chụp thử: **nhìn thẻ một giây có đếm được số ý không?**

## Tấm chữ đè lên đầu người quay cận cảnh (04/12/2026, tập Ngày 1 kênh 4 phút)
- **Hiện tượng:** tấm câu then chốt (`StitchLine`) nằm giữa phía trên khung, đè lên tóc và trán David ở ba cảnh (giây 3–8, 75–81, 177–181), dù luật khối tránh che người (khối 05) đã cấm chạm đầu.
- **Nguyên nhân gốc:** ba chỗ cùng hở. Một: `stitch-line.jsx` đặt tấm ở vị trí cứng (`DEFAULT_BOX`), không đọc vị trí mặt. Hai: `check-face-coverage.py` chỉ đo khung mặt (kính tới cằm) và lấy trung bình độ trong, nên tấm đè tóc, trán vẫn báo đạt. Ba: phiếu việc dựng video tự quay (mã B6) không chạy công cụ kiểm đó, nên luật chỉ nằm trên giấy.
- **Đã chặn:** `stitch-line.jsx` tự đo vùng đầu (mặt kéo lên 60% chiều cao mặt) và chuyển tấm sang khoảng trống cạnh người khi chạm; `check-face-coverage.py` đo vùng đầu, đếm điểm ảnh bị đè đặc, ngưỡng 3%, bỏ qua mặt rất nhỏ (ảnh treo tường); bước chụp thử (`trial-preview`) của phiếu B6 bắt buộc chạy công cụ này trên đầu, giữa, cuối mỗi cảnh. Đã thử: bản cũ bị bắt cả ba chỗ (đè 20–25%), bản sửa đạt 0.
