---
description: "Khối đăng bài (khối 19): cách tải lên và hẹn giờ trên YouTube Studio (đang dùng cho kênh 4 phút mỗi ngày cùng David Cường sau khi David đồng ý bản cuối); phần trang Facebook, TikTok qua trình duyệt vẫn tạm ngưng, gói đăng ở khối phát hành (khối 15)."
---

# Khối 19-posting: Đăng / hẹn giờ lên YouTube, trang Facebook, TikTok qua trình duyệt

> **Đang dùng cho kênh YouTube "4 phút mỗi ngày cùng David Cường"** (David xác nhận hai lần ngày 05/12/2026): Claude tải lên và hẹn giờ theo mục YouTube bên dưới, chỉ sau khi David xem bản cuối và nói đồng ý cho đúng video đó ("oke", "đồng ý", "đăng" hay lời cùng nghĩa); dùng Claude in Chrome trên Chrome thật mà David đã đăng nhập, hoặc Playwright với hồ sơ Chrome riêng khi tệp quá lớn. Lần đăng thật đầu tiên Claude làm chậm, chụp từng bước và sửa mục YouTube theo giao diện thật.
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
  David đã đăng nhập cả 3 nền tảng trong hồ sơ này (`~/.cache/david-mxh-chrome`). Khi hết phiên đăng nhập, Claude nhờ David đăng nhập lại, không tự nhập.

## YouTube (Studio) — bản dài + Shorts
**Ảnh bìa tuỳ chỉnh cần kênh đã xác minh số điện thoại** (chưa xác minh thì Studio hiện hộp thoại "Xác minh"). David tự xác minh, Claude không làm thay.
1. `https://studio.youtube.com/channel/<id>/videos/upload?d=ud` → ô chọn file → `upload` video.
2. **Chi tiết:** Tiêu đề (tối đa 100 ký tự, theo publishing.md) · Mô tả (tóm ý + "Vấn đề"/"Kết quả" + chương + link nhắn tin trang nếu bài Mời) ·
   Hình thu nhỏ (thumbnail-1.jpg; chỉ video ngang) · "Không, nội dung này không dành cho trẻ em" · Thẻ / ngôn ngữ: Tiếng Việt.
3. **Thành phần video:** màn hình kết thúc (nếu có `youtubeEndSeconds`: 2 video + nút đăng ký) · thẻ.
4. **Chế độ hiển thị → Lên lịch** → ngày + giờ (múi giờ Việt Nam, 20:00) → **Lên lịch** (cú bấm cuối).
5. Sau khi hẹn: ghim bình luận "Vấn đề / Kết quả" (Studio thì Bình luận) khi video đã lên, hoặc Claude nhắc David làm.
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

## Facebook cá nhân
Claude không đăng tự động. Sau khi bài trên trang đã lên, Claude gửi David câu chia sẻ (1–2 câu, giọng văn gần gũi) kèm link bài trang để David bấm "Chia sẻ".
