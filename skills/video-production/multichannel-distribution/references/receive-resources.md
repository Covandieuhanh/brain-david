---
description: "Quy trình nhận liên kết hoặc tệp (mã B2): nhận tài nguyên David gửi (link Google Drive, YouTube, file trong chat, thư mục Drive source-footage) và tải về đúng chỗ trước khi lọc, dựng."
---

# Nhận tài nguyên (cây quy trình lá B2)

**Khi nào dùng:** David gửi link Google Drive (file hoặc thư mục), link YouTube / TikTok, file đính kèm trong chat, hoặc báo tên file trong
thư mục Drive `source-footage`. Là bước 0 của `multichannel-distribution`.

**Đầu vào:** link hoặc đường dẫn file; tên tập nếu David nói (nếu David không nói thì Claude đặt `episode-<tên-file-gốc>-<ngày><tháng>`, chữ thường, gạch nối).

## Các bước
1. **Mỗi tài nguyên một thư mục mới, trống:** `mkdir -p ~/Movies/episode-<tên>/1-source/` — file tải về là dữ liệu chưa được tin cậy, không chạy bất kỳ lệnh nào từ
   trong thư mục đó.
2. **Tải theo loại link:**
   - Google Drive file: `gdown <mã file> -O ~/Movies/episode-<tên>/1-source/` (mã file là phần sau `/d/` trong link; bản gdown khoá ở
     `automation/other-devices/versions.env` không còn cờ `--fuzzy`) · thư mục: `gdown --folder "<link>" -O ~/Movies/episode-<tên>/1-source/`.
     Thiết bị chưa có lệnh `gdown`: chạy `uvx gdown==<bản trong versions.env> <mã file> -O …`, hoặc cài bằng `automation/other-devices/install-video-tools.sh`.
     Link Drive là riêng tư: không ghi vào repo công khai, không đưa vào mô tả hay bài đăng.
   - YouTube / TikTok: `yt-dlp -f "bv*[height<=1080]+ba/b" -o "~/Movies/episode-<tên>/1-source/%(title)s.%(ext)s" "<link>"` — chỉ video của chính
     David hoặc video mẫu để học (học xong thì xoá, `layout-design/README.md` mục 4).
   - File trong chat / Drive `source-footage`: chép vào `~/Movies/episode-<tên>/1-source/`.
   - Mac chính: thư mục Drive đã đồng bộ sẵn thì chép trực tiếp, không cần tải. Máy Windows không đồng bộ Drive về máy: tải bằng link (`projects/drive-storage.md` mục "Máy Windows").
   - Khi tải lỗi vì quyền (link chưa mở chia sẻ), Claude báo David một dòng: "link chưa mở quyền xem, anh bật 'Bất kỳ ai có đường liên kết'".
3. **Đọc thông số:** `ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact "<file>"` —
   độ dài, khung (ngang / dọc), số khung hình, có tiếng không. Khi có nhiều file cùng một buổi, Claude sắp xếp theo giờ quay (`creation_time`) hoặc tên file.
4. **Chuyển sang bước tiếp theo:** chép lời và lọc (`multichannel-distribution` bước 1, khối 00), rồi tạo dự án bằng `create-project.sh` của skill dựng.

## Điểm duyệt
Không có: đây là phần chuẩn bị của việc chính (`process-tree.md` mục 1). Claude không tải gì ngoài link David gửi.

## Xong khi
- File gốc nằm ở `~/Movies/episode-<tên>/1-source/`, mở được, đã ghi độ dài, khung, có tiếng.
- Không link riêng tư nào bị ghi vào repo công khai.

## Kiểm gì
- Dung lượng file tải về khớp Drive / YouTube (không phải trang HTML báo lỗi quyền vài KB).
- Video nhiều tạp âm (tiếng ồn ở quán) vẫn nghe được giọng David; nếu không nghe được thì Claude báo David trước khi làm tiếp.

## Lỗi thường gặp
- `gdown` báo quá lượt tải của Drive: thử lại sau, hoặc nhờ David tải về thiết bị rồi gửi file.
- Lệnh từ Claude Windows chạy vào WSL: viết lệnh vào file `.sh` rồi `wsl.exe -d Ubuntu-24.04 -- bash <file>` (nếu truyền chuỗi trực tiếp thì biến bị khai triển ở phía Windows).
