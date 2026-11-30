---
description: "Khối 14 thumbnail YouTube 1280×720 cho video ngang, chỉ dùng hình của chính video đó."
---

# Khối 14-thumbnail: Thumbnail YouTube 1280×720 (chỉ video ngang đăng YouTube): quay hình = ChatGPT tạo từ khung thật, bố cục theo ý tưởng; podcast = nền hoạ tiết + hình + tiêu đề

**Dùng trong:** làm video, ghép vlog, podcast
**Đầu vào:** quay hình: khung của CHÍNH video này (gửi ChatGPT) / ảnh David gửi riêng cho video này · podcast không mặt: tiêu đề + tên hình
**Đầu ra:** publishing/thumb-N.jpg (+ @160)
**Tham số hồ sơ:** chung: thumbnail.*
**Sửa khối này thì chạy lại:** —

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/scripts/thumbnail.sh`
- `edit-video-by-style/assets/thumbnail-template/`

## Luật
- Skill chỉ làm thumbnail khi video xuất **ngang** và đăng YouTube (Claude tự quyết theo hướng nội dung và `channel.json`, ghi báo cáo). Video dọc: chỉ ghi mốc khung bìa đề xuất.
- **Thumbnail video ngang do ChatGPT tạo từ khung hình thật của chính video này** (Claude gửi khung hình kèm yêu cầu qua Chrome). Mỗi thumbnail bắt đầu từ một câu hỏi và một cảm xúc người xem sẽ có; chữ trên thumbnail tối đa năm chữ, được viết lại cho gợi tò mò hoặc cảm xúc nhưng chỉ nói điều có trong video; bố cục chọn theo ý tưởng (kiểu hộp tối của Sang Huỳnh là một lựa chọn), được thêm mũi tên, vòng khoanh, cảnh nền hay chia khung khi ý tưởng cần; giữ nguyên mặt David, không logo bên khác; mỗi video ít nhất hai phương án khác ý tưởng. Bản dựng bằng `thumbnail.sh` (kiểu hộp tối) là dự phòng khi ChatGPT lỗi hoặc vẽ mặt khác đi.
- Cách viết yêu cầu gửi ChatGPT, cách chọn chữ, chọn khung và cách kiểm ảnh trả về: **tiêu chuẩn đóng gói** ở `../15-publishing/packaging-standard.md` (một nguồn chung cho tiêu đề, mô tả và chữ trên thumbnail).
- Chọn khung: xem `frame-sheet.jpg`/`half_XX.jpg`, lấy khoảnh khắc cảm xúc mạnh nhất, mặt rõ, mắt mở; video ngang thì Claude tự quyết có làm thumbnail theo `channel.json`.
- Tiêu đề và thumbnail bổ sung cho nhau, không lặp chữ. Người dựng rà soát bản @160 (cỡ điện thoại); nếu không đọc được chữ thì giảm bớt chữ.
- **Chỉ hình của chính video đang làm:** thumbnail / ảnh bìa / khung bìa lấy từ khung của chính video này (hoặc ảnh David gửi RIÊNG
  cho video này) — không bao giờ lấy mặt, cảnh, ảnh từ video / dự án khác, kể cả khi "đẹp hơn" hay thuận tiện (trường hợp thumbnail podcast từng
  lấy mặt từ vlog Miếu Bà Cam là sai). AI không hỏi "lấy ảnh từ video cũ" như một lựa chọn. Podcast không mặt: theo mẫu dưới (hình vẽ
  theo nội dung là ngoại lệ duy nhất của luật lấy khung từ video).
- Lệnh bản dự phòng: `THUMBNAIL_TOP=<px> zsh edit-video-by-style/scripts/thumbnail.sh "$P" <giây | cN@giây | ảnh> "<dòng dẫn>" "<DÒNG CHÍNH>" <số> [left|right] [vị trí] [mức phóng]`.
- Ảnh ChatGPT lưu bằng ảnh chụp vùng phóng to (không tải tệp khi David chưa cho phép), xuất 1280×720 về `publishing/thumbnail-N.jpg` kèm bản @160.

## Mẫu ảnh bìa podcast không mặt (mẫu: `standard-samples/thumbnail-podcast/standard.jpg`)
Video chỉ có tiếng thì bìa **không có mặt người**, kể cả ảnh chụp riêng: bìa phải khớp thứ có trong video. Luật mặt người ở trên chỉ dùng cho video quay hình.

**Công thức:** nền hoạ tiết + một hình đại diện cho ý + tiêu đề ngắn + góc "DAVID · PODCAST".
- **Tiêu đề 2–6 từ:** ưu tiên câu hỏi người xem đang tự hỏi hoặc giải pháp ở mức gợi; có góc nhìn ngược số đông thì dùng câu đảo niềm tin. Nỗi đau dùng ít, nên kèm hướng gỡ. Không chép lại tiêu đề video.
- **Hình:** một hình vẽ theo ý của tập, không chữ. Hình nói về nội dung, không nói về định dạng: **không dùng micro, sóng âm làm hình chính**.
- **Không lộ giải pháp:** không liệt kê các bước lên bìa. Nếu bìa lộ hết giải pháp thì người xem không xem video nữa.
- **Chữ "PODCAST":** chỉ ghi nhỏ ở góc. Không ghi số tập. Giữ cùng mẫu ở mọi tập, chỉ đổi chữ + hình.
- **Đúng nội dung:** điều trên bìa phải có thật trong video. Không giật gân.
- Rà soát bản @160: người xem đọc được tiêu đề và nhận ra hình.

```bash
THUMBNAIL_ICON=list THUMBNAIL_TAG=PODCAST zsh edit-video-by-style/scripts/thumbnail.sh "$P" - "MÌNH GIỎI" "CÁI GÌ?" 1
```
`THUMBNAIL_ICON` = `list` hoặc tên trong `ICONS` của `asset-library/icons.jsx` (puzzle, target, people, tree...). Khi thiếu hình phù hợp, người dựng vẽ thêm vào `ICONS`. Nền và hình nằm ở `assets/thumbnail-template/podcast-visuals.jsx`.

**Căn cứ:** 5 kênh podcast không mặt có lượt xem cao (Better Version, Tri Kỷ Cảm Xúc, Hieu Nguyen, Vì sao thế nhỉ!, Tư Duy Và Sách) đều dùng hình theo nội dung cộng câu ngắn. Chỉ là mẫu nhỏ, có thể thử thêm bằng Test & Compare của YouTube.