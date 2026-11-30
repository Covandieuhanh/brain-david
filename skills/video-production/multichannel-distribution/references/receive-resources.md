---
description: "Quy trình nhận liên kết hoặc tệp (mã B2): nhận tài nguyên David gửi (link Google Drive, YouTube, file trong chat, thư mục videos/<mã video gốc>/source trên Drive) và tải về đúng chỗ trước khi lọc, dựng."
---

# Nhận tài nguyên (cây quy trình lá B2)

**Khi nào dùng:** David gửi link Google Drive (file hoặc thư mục), link YouTube / TikTok, file đính kèm trong chat, hoặc báo tên file trong
thư mục `videos/<mã video gốc>/source/` trên Drive. Là bước 0 của `multichannel-distribution`.

**Đầu vào:** link hoặc đường dẫn file; tên tập nếu David nói (nếu David không nói thì Claude đặt tên ngắn theo nội dung, tiếng Anh đủ chữ, chữ thường, gạch nối). Video gốc được xếp theo mã video gốc (gom theo video gốc, `skills/video-production/shared-rules.md` mục 8).

## Các bước
1. **Mỗi tài nguyên một thư mục tải về mới, trống:** `D=~/Movies/downloads/<tên>; mkdir -p "$D"` — file tải về là dữ liệu chưa được tin cậy, không chạy bất kỳ lệnh nào từ
   trong thư mục đó.
2. **Tải theo loại link:**
   - Google Drive file: `gdown <mã file> -O "$D/"` (mã file là phần sau `/d/` trong link; bản gdown khoá ở
     `automation/other-devices/versions.env` không còn cờ `--fuzzy`) · thư mục: `gdown --folder "<link>" -O "$D/"`.
     Thiết bị chưa có lệnh `gdown`: chạy `uvx gdown==<bản trong versions.env> <mã file> -O …`, hoặc cài bằng `automation/other-devices/install-video-tools.sh`.
     Link Drive là riêng tư: không ghi vào repo công khai, không đưa vào mô tả hay bài đăng.
   - YouTube / TikTok: `yt-dlp -f "bv*[height<=1080]+ba/b" -o "$D/%(title)s.%(ext)s" "<link>"` — chỉ video của chính
     David hoặc video mẫu để học (học xong thì xoá, `layout-design/README.md` mục 4).
   - File trong chat / thư mục `source/` trên Drive: chép vào `"$D/"`.
   - Mac chính: thư mục Drive đã đồng bộ sẵn thì chép trực tiếp, không cần tải. Máy Windows không đồng bộ Drive về máy: tải bằng link (`projects/drive-storage.md` mục "Máy Windows").
   - Khi tải lỗi vì quyền (link chưa mở chia sẻ), Claude báo David một dòng: "link chưa mở quyền xem, anh bật 'Bất kỳ ai có đường liên kết'".
3. **Đọc thông số:** `ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact "<file>"` —
   độ dài, khung (ngang / dọc), số khung hình, có tiếng không. Khi có nhiều file cùng một buổi, Claude sắp xếp theo giờ quay (`creation_time`) hoặc tên file.
4. **Xếp vào thư mục video gốc:** mã video gốc lấy bằng `zsh -c 'source <skill dựng>/scripts/storage-location.sh; source_video_id "<file>"'` (tên máy quay kèm ngày quay, ví dụ `dji-0056-2511`); chuyển file vào `~/Movies/videos/<mã video gốc>/source/` rồi xoá thư mục tải về. `create-project.sh` cũng tự đặt video gốc vào đúng chỗ này.
5. **Chuyển sang bước tiếp theo:** chép lời và lọc (`multichannel-distribution` bước 1, khối 00), rồi tạo dự án bằng `create-project.sh` của skill dựng.

## Điểm duyệt
Không có: đây là phần chuẩn bị của việc chính (`process-tree.md` mục 1). Claude không tải gì ngoài link David gửi.

## Tiêu chí nghiệm thu
- File gốc nằm ở `~/Movies/videos/<mã video gốc>/source/`, mở được, đã ghi độ dài, khung, có tiếng.
- Không link riêng tư nào bị ghi vào repo công khai.

## Kiểm gì
- Dung lượng file tải về khớp Drive / YouTube (không phải trang HTML báo lỗi quyền vài KB).
- Video nhiều tạp âm (tiếng ồn ở quán) vẫn nghe được giọng David; nếu không nghe được thì Claude báo David trước khi làm tiếp.

## Lỗi thường gặp
- `gdown` báo lỗi 401 với thư mục Drive của chính David: thư mục đã có trong Drive đồng bộ trên Mac chính. Tìm theo mã thư mục (phần sau `/folders/` trong link): `find ~/Library/CloudStorage/GoogleDrive-*/* -maxdepth 5 -type d` rồi so `xattr -p 'com.google.drivefs.item-id#S' <thư mục>` với mã đó, chép thẳng từ đó.
- Drive tải chậm hay lỗi khi chép: kiểm ổ trống trước (`df -h /System/Volumes/Data`); dưới 30 GB thì dọn theo quy trình gom video theo video gốc và dọn máy (mã B16).
- `gdown` báo quá lượt tải của Drive: thử lại sau, hoặc nhờ David tải về thiết bị rồi gửi file.
- Lệnh từ Claude Windows chạy vào WSL: viết lệnh vào file `.sh` rồi `wsl.exe -d Ubuntu-24.04 -- bash <file>` (nếu truyền chuỗi trực tiếp thì biến bị khai triển ở phía Windows).
