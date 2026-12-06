---
description: "Khối đăng bài (khối 19): cách tải lên và hẹn giờ trên YouTube Studio (đang dùng cho kênh 4 phút mỗi ngày cùng David Cường sau khi David đồng ý bản cuối); phần trang Facebook, TikTok qua trình duyệt vẫn tạm ngưng, gói đăng ở khối phát hành (khối 15)."
---

# Khối 19-posting: Đăng / hẹn giờ lên YouTube, trang Facebook, TikTok qua trình duyệt

> **Đang dùng cho kênh YouTube "4 phút mỗi ngày cùng David Cường"** (David xác nhận hai lần ngày 05/12/2026): Claude tải lên và hẹn giờ theo mục YouTube bên dưới, chỉ sau khi David xem bản cuối và nói đồng ý cho đúng video đó ("oke", "đồng ý", "đăng" hay lời cùng nghĩa); dùng Claude in Chrome trên Chrome thật mà David đã đăng nhập, hoặc Playwright với hồ sơ Chrome riêng khi tệp quá lớn. Mục YouTube đã sửa theo giao diện thật ở lần đăng đầu tiên (Ngày 1, 05/12/2026).
>
> **Đang dùng cho kênh TikTok @giaiphapchodoanhnhan** (David xác nhận hai lần ngày 05/12/2026): Claude tải lên rồi đăng hoặc hẹn giờ theo mục TikTok bên dưới qua TikTok Studio trên Chrome David đã đăng nhập, chỉ sau khi David xem bản cuối và nói đồng ý cho đúng video đó; bật "Tiết lộ nội dung", chọn "Thương hiệu của bạn" khi video giới thiệu giải pháp của chính đội; không đổi cài đặt kênh, không trả lời bình luận, không nhắn tin; đòi đăng nhập hay mã xác thực thì dừng và báo David.
>
> **Các kênh khác tạm ngưng:** Claude không đăng bài (`AGENTS.md` luật không tự động vào mạng xã hội và quyền riêng tư). Claude chỉ chuẩn bị gói đăng (khối 15), David tự đăng. Các bước dưới giữ để tham khảo khi David muốn bật lại. Riêng trang Facebook, việc đăng sẽ đi qua cổng lập trình chính thức của Meta (Graph API), không qua trình duyệt như các bước dưới; quy trình đó chưa dựng.

**Dùng trong:** skill `multichannel-distribution` bước 7 · **Đầu vào:** bản cuối + bài đăng trên trang xem kết quả, David đã nói "đăng" · `brand-profiles/channel.json` · `brand-profiles/david-brand-voice.md`
**Đầu ra:** bài đã hẹn giờ (hoặc đăng) + ảnh chụp xác nhận · dòng "chờ đăng / đã đăng" trong sổ danh mục
**Trạng thái:** các bước dưới lấy từ giao diện thật lúc đọc trang, chưa được kiểm bằng một lần bấm đăng thật. Ở lần đăng thật đầu tiên trên mỗi nền tảng, Claude làm chậm, chụp từng bước và sửa README này theo giao diện thật.

## Luật an toàn (không ngoại lệ)
- **Chỉ đăng khi David xem bản cuối và nói đồng ý** ("đăng", "oke", "đồng ý" hay lời cùng nghĩa), đúng bản trên trang xem kết quả (video, chữ, kênh, giờ). Nếu đổi bất cứ điều gì sau khi duyệt thì Claude hỏi lại.
  Chữ "đăng" nói trước khi có bản cuối (ví dụ "xong thì đăng") chưa được tính: Claude bàn giao bản cuối kèm gói đăng, không hỏi; chờ David nói "đăng" (`process-tree.md` mục 1 "Điểm duyệt, chế độ tự chạy, không lệch quy trình", điểm chặn gửi tin, tài khoản và xoá).
- **Không bao giờ nhập mật khẩu**, không đổi cài đặt tài khoản (tên, ảnh, bio, quyền) khi David chưa duyệt riêng việc đó.
- **Ưu tiên hẹn giờ** (theo giờ đăng trong gói đăng; gói không ghi thì thứ Ba / thứ Sáu 20:00 giờ Việt Nam) bằng chức năng có sẵn của nền tảng để David huỷ được trước giờ bài lên; thiết bị không cần bật lúc bài lên.
- **Facebook cá nhân:** Claude soạn câu, **David tự bấm chia sẻ** (tự động hoá tài khoản cá nhân dễ bị khoá).
- Trước lần bấm cuối ("Lên lịch" / "Đăng" / "Chia sẻ"): chụp màn hình phần xem trước, đối chiếu với bản đã duyệt; sau đó chụp màn hình xác nhận.
- Khi gặp mã xác minh, CAPTCHA, yêu cầu đăng nhập lại, cảnh báo bảo mật, Claude **dừng, gọi David** (không tự vượt qua).

## Thứ tự hẹn giờ một đợt (video dài + clip)
1. YouTube video dài trước, lấy link, điền vào các bài còn lại. 2. Bài trang Facebook, Reels, Shorts. 3. TikTok.
- **TikTok chỉ hẹn được trong 10 ngày:** với clip xa hơn, Claude đặt việc tự chạy (scheduled task) khi ngày đăng đã nằm trong giới hạn đó; việc này cần thiết bị bật và ứng dụng Claude mở.
- **Bình luận ghim không hẹn được trước:** Claude đặt việc tự chạy ngay sau giờ bài lên, đăng đúng chữ đã duyệt.
- **Link trong mô tả TikTok không bấm được:** ghi tên kênh, không dán link. Shorts gắn "Video liên quan" về video dài.
- Gói đăng: chữ từng bài nằm chung một file; David nói "đăng" một lần cho cả đợt (điểm chặn gửi tin, tài khoản và xoá). Mẫu: [posting-plan-template.md](posting-plan-template.md) (đợt Đi trainer).

## Trình duyệt
- **Đọc / soạn / kiểm** (không cần tải file): trình duyệt riêng trong app (`mcp__Claude_Browser__*`) — David đã đăng nhập 3 nền tảng.
- **Tải video lên** cần lệnh chọn file thì **Playwright CLI + Chrome hồ sơ riêng** (trình duyệt trong app không chọn file được; YouTube chặn cách đưa file qua máy chủ cục bộ; Claude in Chrome giới hạn 10 MB/lần):
  ```bash
  playwright-cli -s=mxh open <url> --browser=chrome --headed --persistent --profile="$HOME/.cache/david-mxh-chrome"
  playwright-cli -s=mxh snapshot            # lấy ref của ô chọn file / nút
  playwright-cli -s=mxh upload "<đường dẫn final-video.mp4>"
  ```
  Hồ sơ này (`~/.cache/david-mxh-chrome`): David đăng nhập YouTube kênh 4 phút mỗi ngày ngày 05/12/2026. Khi hết phiên đăng nhập, Claude nhờ David đăng nhập lại, không tự nhập.

## YouTube (Studio) — bản dài + Shorts
**Ảnh bìa tuỳ chỉnh cần kênh đã xác minh số điện thoại** (kênh 4 phút mỗi ngày đã xác minh ngày 05/12/2026; thay ảnh cho video đã hẹn hoặc đã công khai: trang `https://studio.youtube.com/video/<mã video>/edit` (trang trắng thì tải lại, chờ khoảng 12 giây) → cuộn tới mục Hình thu nhỏ → di chuột lên ảnh đang dùng, bấm nút ba chấm ở góc trên bên phải ảnh → chọn "Thay đổi" → `playwright-cli -s=mxh upload "<ảnh>"` → nút "Lưu" góc trên bên phải, chờ thông báo "Đã lưu thay đổi" rồi chụp ảnh làm bằng chứng; giao diện từ 06/12/2026 không còn bấm được nút "Tải tệp lên" vì nút có kích thước bằng không) (chưa xác minh thì Studio hiện hộp thoại "Xác minh"; bấm "Hủy" để làm tiếp với ảnh YouTube tự chọn). David tự xác minh, Claude không làm thay; xác minh xong thì Claude thay ảnh bìa đề xuất cho video đã hẹn trước giờ công khai.

**Đổi thumbnail cho video đã công khai** (David xác nhận hai lần ngày 06/12/2026): David chỉ muốn đổi thumbnail cho video đã công khai thì Claude làm ảnh mới trong thư mục dự án và tự soát như mọi thumbnail, thay ảnh trên YouTube Studio, chụp ảnh màn hình có thông báo "Đã lưu thay đổi" làm bằng chứng; Claude không mở lại phiếu việc và không giao lại gói đăng lên Drive, vì gói đăng chỉ dùng trước khi đăng.
Giao diện thật đã kiểm khi đăng Ngày 1 kênh "4 phút mỗi ngày cùng David Cường" (05/12/2026). Thao tác bằng `playwright-cli -s=mxh run-code "<hàm async page>"` với bộ định vị theo vai trò (`getByRole`), vì bản chụp `snapshot` không thấy được hộp thoại tải lên.
1. `https://studio.youtube.com/channel/<id>/videos/upload?d=ud` → bấm nút "Chọn tệp" → `playwright-cli -s=mxh upload "<final-video.mp4>"`. Hộp thoại có bốn bước: Chi tiết → Các thành phần của video → Kiểm tra → Chế độ hiển thị; video được lưu ở chế độ riêng tư ngay khi tải lên.
2. **Chi tiết:** ô tiêu đề có tên "Thêm tiêu đề để mô tả video…" (xoá chữ "final video" rồi gõ tiêu đề theo publishing.md, tối đa 100 ký tự); ô mô tả có tên "Giới thiệu về video…" (dán nguyên mục Mô tả của publishing.md, có chương); Hình thu nhỏ: nút "Tải tệp lên" mở bằng `page.waitForEvent('filechooser')` (chỉ video ngang); chọn ô "Không, nội dung này không dành cho trẻ em".
3. **Các thành phần của video:** màn hình kết thúc và thẻ. Kênh 4 phút mỗi ngày: Claude gắn màn kết (nút đăng ký, ô video mới nhất, một ô video của kênh) trong 20 giây cuối; kênh chưa có video thứ hai thì bấm "Tiếp" và gắn bù ở tập sau qua trang `https://studio.youtube.com/video/<mã video>/edit` → "Màn hình kết thúc". Giao diện thật đã kiểm khi đăng Ngày 2 (06/12/2026): bấm "Thêm" ở dòng Màn hình kết thúc (nút `#endscreens-button`) → chọn mẫu "2 video" (hai ô cạnh nhau) → ô thứ nhất chọn "Chọn video cụ thể" (`#choose-video`) rồi bấm video của kênh, ô thứ hai để "Video đã tải lên gần đây nhất" → kéo ô (lớp `.ytp-ce-element`) theo toạ độ so với khung `video#video`, kéo góc dưới phải để đổi cỡ → nút "Lưu". Giới hạn đo được: mọi ô phải nằm trong vùng an toàn khoảng 2–98% bề ngang và 13–86% chiều cao, không chồng nhau; nút đăng ký cố định khoảng 15% bề ngang, không đổi cỡ được. Vì vậy khung chừa chỗ cũ của `asset-library/youtube-end-screen.jsx` (hai ô video ở 33–71% chiều cao, vòng tròn đăng ký ở 83%) không gắn được nút đăng ký: Ngày 2 chỉ gắn hai ô video phủ đúng hai khung, bỏ nút đăng ký. Trước tập sau phải sửa toạ độ khung chừa chỗ cho vừa vùng an toàn (hai ô video và nút đăng ký cùng lọt).
4. **Chế độ hiển thị:** bấm chữ "Lên lịch" để mở phần hẹn → bấm ô ngày (`#datepicker-trigger`), chọn hết chữ trong ô ngày và gõ "5 thg 12, 2026", nhấn Enter → bấm ô giờ, chọn đúng giờ trong danh sách thả xuống (ví dụ "20:00"; gõ tay vào ô giờ bị báo lỗi). Múi giờ theo máy (kiểm `Intl.DateTimeFormat().resolvedOptions().timeZone` là Asia/Saigon). Chụp màn hình → bấm **Lên lịch** (cú bấm cuối) → hộp "Đã lên lịch cho video" hiện giờ công khai và đường liên kết, chụp màn hình lần hai. Hai ảnh lưu ở `checks/posting/` của dự án.
   - **Không nhấn phím Escape** trong hộp thoại tải lên: Escape đóng cả hộp thoại (video thành bản nháp; mở lại bằng nút "Chỉnh sửa bản nháp", tiêu đề và mô tả vẫn giữ).
5. Sau khi hẹn: Claude đặt lịch tự chạy khoảng 15 phút sau giờ công khai, chạy `bash automation/youtube-channel/pin-comment.sh <mã video> <publishing.md> <thư mục ảnh chụp>` để đăng và ghim câu bình luận ghim của gói đăng (video riêng tư thì YouTube tắt bình luận, script báo mã thoát 2; đã kiểm phần nhận biết này ngày 05/12/2026, phần đăng và ghim chạy thật lần đầu với Ngày 1 lúc 20:15 cùng ngày).
Shorts: video dọc tối đa 3 phút, theo cùng quy trình trên; tiêu đề ngắn + #Shorts không bắt buộc.

## Trang Facebook (Meta Business Suite) — Reels + bài viết
- **Reels:** `https://business.facebook.com/latest/reels_composer/?asset_id=<page_id>` → "Thêm video" → `upload` → **Mô tả** (caption theo giọng David + hashtag 2–3) → **Tiếp** (Chỉnh sửa: tải ảnh bìa dọc `cover-vertical-1.jpg` lên làm ảnh bìa) → **Tiếp** (Chia sẻ) → "Lên lịch" → ngày giờ → **Lên lịch**.
- **Bài viết chữ / ảnh:** Business Suite → Nội dung → Tạo bài viết → trang "<tên trang>" → nội dung → "Lên lịch".
- Bài **Mời**: kiểm tra trang có nút "Gửi tin nhắn" (Messenger) — link `channels.fanpage.message_link`.

## TikTok (TikTok Studio) — clip ngắn (khung theo video gốc)
1. `https://www.tiktok.com/tiktokstudio/upload?from=upload` → "Chọn video" → `upload` (tối đa 30 GB / 60 phút).
2. **Mô tả** (caption + hashtag) · **Ảnh bìa** (tải ảnh bìa dọc `cover-vertical-1.jpg` lên; ứng dụng không cho tải ảnh thì chọn khung theo giây đề xuất) · Ai có thể xem: Mọi người · cho phép bình luận.
3. **Thời điểm đăng → Lên lịch** (TikTok cho hẹn ít nhất 15 phút, tối đa 10 ngày) → ngày giờ → **Lên lịch** (cú bấm cuối).
4. Lưu ý: TikTok chặn tự động hoá khá nghiêm ngặt; nếu hiện kiểm tra bot hoặc hạn chế thì Claude dừng, nhờ David bấm.
5. **Giao diện thật (lần đăng đầu, kênh @giaiphapchodoanhnhan, 05/12/2026), làm bằng Claude in Chrome trên Chrome David đã đăng nhập:**
   - Kiểm đúng tài khoản trước: `fetch('https://www.tiktok.com/api/user/detail/self/?aid=1988')` trong trang, đọc `uniqueId`.
   - Tệp video lớn hơn 10 MB: trang chặn tải từ máy chủ cục bộ, nên cắt tệp bằng `split -b 9000000`, tạo các ô chọn tệp ẩn trong trang, đưa từng phần bằng `file_upload` (mỗi lần gọi một phần, không gộp trong một lô), ghép lại bằng `new Blob(...)`, so mã băm SHA-256 với tệp gốc, rồi gán vào ô `input[type=file]` của TikTok bằng `DataTransfer` và phát sự kiện `change`.
   - Hộp thoại "Bật kiểm tra nội dung tự động?" là cài đặt kênh: bấm Huỷ. Hai công tắc ở mục Kiểm tra cuối trang chỉ áp dụng cho bài đó: bật cả hai, chờ "Kiểm tra nội dung nhanh" xong (khoảng 10 phút) rồi mới bấm Đăng.
   - Mô tả: chọn hết, xoá tên tệp, gõ chú thích; thẻ chủ đề gõ từng thẻ, chờ hai giây rồi gõ dấu cách để chốt.
   - Ảnh bìa: "Sửa ảnh bìa" → ô ẩn "Tải ảnh bìa lên" → `file_upload` ảnh `cover-vertical-1.jpg` → Lưu.
   - Vị trí: không chọn ô gợi ý nào. Tiết lộ nội dung có tên "Khai báo nội dung bài đăng" trong "Hiển thị thêm" → bật → tích "Thương hiệu của bạn". "Nội dung do AI tạo" để tắt khi hình và giọng đều thật.

## Facebook cá nhân
Claude không đăng tự động. Sau khi bài trên trang đã lên, Claude gửi David câu chia sẻ (1–2 câu, giọng văn gần gũi) kèm link bài trang để David bấm "Chia sẻ".
