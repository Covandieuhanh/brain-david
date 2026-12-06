---
description: "Quy trình gom video theo video gốc và dọn máy (mã B16): mọi kết quả từ cùng một video gốc nằm chung videos/<mã video gốc>/, giống hệt trên máy và trên Drive; đưa dữ liệu kiểu cũ về cấu trúc này bằng group-by-source.py, kiểm khớp, rồi mới xoá trên máy."
---

# Quy trình gom video theo video gốc và dọn máy (mã B16)

David xác nhận hai lần ngày 29/11/2026: "ok làm và sửa quy trình gom video theo gốc nhé". Luật cấu trúc thư mục (nguồn duy nhất): `skills/video-production/shared-rules.md` mục 8 "Quy trình chung", dòng "Mỗi video gốc một thư mục". Đường dẫn trong script lấy từ `skills/video-production/edit-video-by-style/scripts/storage-location.sh`.

## Khi nào dùng

- David nói "sắp xếp lại thư mục video", "gom video theo gốc", "dọn máy cho nhẹ", "cái gì có trên Drive rồi thì xoá trên máy".
- Ổ máy trống dưới 30 GB (`df -h /System/Volumes/Data`): Google Drive cho máy tính báo "Failure writing output to destination" trong nhật ký `~/Library/Application Support/Google/DriveFS/Logs/` và tải rất chậm. Thường chiếm chỗ là thư mục dựng cũ đã bị thay và bản chép video gốc trong dự án (video gốc đã có trên Drive). Liệt kê, hỏi David rồi xoá (David 30/11/2026: "cần xử lý cho xong drive để các luồng quy trình không bị ảnh hưởng tốc độ").
- Trên máy hoặc Drive còn thư mục kiểu cũ (trước ngày 29/11/2026): `~/Movies/episode-*`, `~/Movies/ready-to-post/`, Drive `deliverables/`, `mac-backup/video/`, `source-footage/`. Lệnh `automation/rename/migrate-device.sh` báo khi thấy.
- Tập mới không cần quy trình này: các script tạo dự án tự đặt vào `~/Movies/videos/<mã video gốc>/<ngày>-<tên>/`.

## Cấu trúc đích

| Đường dẫn (máy: `~/Movies/videos/`, Drive: `videos/`) | Chứa |
|---|---|
| `<mã video gốc>/source/` | Video gốc. Mã video gốc là tên máy quay viết chữ thường kèm ngày quay, ví dụ `dji-0056-2511`; không đọc được tên máy quay thì dùng tên tệp gốc viết gọn |
| `<mã video gốc>/<ngày dựng>-<tên lần dựng>/` | Một tập: dự án dựng ở `2-full-version/`, đoạn nổi bật ở `3-highlights/` |
| `<mã video gốc>/<ngày dựng>-<tên lần dựng>/ready-to-post/` | Bản dài, đoạn nổi bật, gói đăng, ảnh bìa để đăng |
| `<tên sản phẩm>/` | Video ghép từ nhiều video gốc (ví dụ `effect-library/`, `vlog/`), danh sách video gốc ở `sources.md` |
| `_tests-and-samples/` | Bản thử, mẫu skill, bộ thử thiết bị |

## Các bước

1. **Mở phiếu việc** của quy trình gom video theo gốc và dọn máy (mã B16) cho việc này.
2. **Đối chiếu máy với Drive:** với mỗi thư mục video trên máy, so từng tệp với Drive theo tên và kích thước. Ghi rõ tệp nào chưa có trên Drive (thường là video gốc tải về Downloads và bản cuối chưa gửi).
3. **Lập bảng ánh xạ** JSON, để ngoài repo vì có tên người và tên buổi họp: `~/.local/share/rename-personal/videos-map.json`, mỗi mục `{"from": "<chỗ cũ>", "to": "videos/<mã video gốc>/<ngày>-<tên>[/ready-to-post]"}`.
   - Video gốc của từng tập tra trong sổ danh mục (`projects/content-catalog.md`), tệp `read-first.md` của buổi, thư mục `1-source/` của dự án cũ.
   - Mục trên Drive ghi đường dẫn dưới "Drive của tôi"; mục trên máy ghi bắt đầu bằng `~/`.
   - Kết quả cũ đã được bản làm lại của cùng video gốc thay thế (luật "luôn lấy bản mới nhất") thì không đưa vào bảng; video gốc của nó đã có trên Drive.
4. **Chạy thử rồi làm thật:** `python3 -I automation/videos/group-by-source.py <bảng.json>` in kế hoạch; thêm `--apply` để làm. Công cụ chuyển trong Drive trước (gộp thư mục, không tải lại), rồi chép phần còn thiếu từ máy lên (bỏ tệp tạm dựng lại được).
5. **Kiểm:** `group-by-source.py <bảng.json> --verify` phải báo mọi mục đã đúng chỗ; xoá thư mục cũ đã trống trên Drive; chạy `check-drive-upload` (hàm `check_uploaded` trong `drive-shared.sh`) cho `videos/` tới khi `pending=0`.
6. **Xoá trên máy** chỉ sau bước 5: thư mục tập cũ, bản chờ đăng cũ, video gốc trong Downloads đã có trên Drive cùng kích thước. Bản nén khác kích thước mà bản gốc đầy đủ đã có trên Drive thì cũng xoá.
7. **Báo David:** dung lượng đã giải phóng, tệp nào đã tải bổ sung, mục nào bỏ qua và vì sao.

## Điểm duyệt

Điểm chặn gửi tin, tài khoản và xoá: xoá dữ liệu trên máy chỉ khi David đã nói đúng việc đó trong yêu cầu (ví dụ "những gì có trên Drive rồi thì xoá trên máy"); không có lời đó thì liệt kê và hỏi trước. Không có điểm duyệt kế hoạch bốn phần.

## Tiêu chí nghiệm thu

- `group-by-source.py <bảng.json> --verify` đạt; Drive không còn `deliverables/`, `mac-backup/video/`, `source-footage/`.
- `check-drive-upload` báo `pending=0` cho `videos/` trước khi xoá trên máy.
- Máy không còn `~/Movies/episode-*`, `~/Movies/ready-to-post/`; trang xem kết quả (`automation/results-viewer.py`) vẫn hiện đủ các tập từ Drive.
