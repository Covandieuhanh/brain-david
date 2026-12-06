---
description: "Quy trình dựng nhanh một tập của kênh YouTube 4 phút mỗi ngày cùng David Cường: bản dài cả video, khung ba phần, gói đăng có số ngày cuối tiêu đề."
---

# Dựng nhanh một tập kênh "4 phút mỗi ngày cùng David Cường"

Rút gọn từ tập Ngày 1 (04/12/2026). Đây là cách áp quy trình dựng video tự quay (mã B6) cho kênh này: dùng đúng khuôn dựng `create-video.sh` và phiếu việc của B6, chỉ cố định sẵn các lựa chọn để không phải chẩn đoán lại mỗi tối. Kế hoạch kênh: `~/Documents/1-career/youtube-channel-four-minutes-daily/README.md`.

## Lựa chọn cố định của kênh

| Mục | Cố định | Vì sao |
|---|---|---|
| Đầu ra | bản dài cả video, không cắt (video trên 3 phút giữ nguyên khoảng lặng và tiếng ờ ừm); không làm highlight trừ khi David yêu cầu | luật video dài không cắt |
| Khung | khung gốc của điện thoại (`keepOriginalFrame: true`) | quay một chỗ cố định mỗi tối |
| Mở đầu | khung ba phần: đoạn mở đại diện (câu điều thấu hiểu hôm nay, khoảng 15 giây, chọn đúng câu David nói trong video) → intro câm khoảng 5 giây, bốn cảnh ngắn trong chính video, chữ "4 PHÚT MỖI NGÀY" và "DAVID CƯỜNG" → toàn bộ video gốc | khối mở đầu (khối 06) |
| Tuyến nhạc | `heartfelt` (lắng, ấm) | kênh tối muộn, giọng tâm tình |
| Phạm trù | Con người; không giá, không bán | kế hoạch kênh |
| Cảnh đồ hoạ | 10 đến 14 cảnh trong kho đã duyệt, mỗi cảnh một ý David vừa nói; đỉnh cảm xúc là câu chúc hoặc câu khẳng định của David | bộ nhận diện chung |
| Màn chốt | câu chào cuối nguyên văn của David | khối kết (khối 08) |
| Màn kết YouTube | `youtubeEndSeconds: 20`; Claude tự gắn trong YouTube Studio ở bước 9 | khối kết (khối 08) |
| Kiểu dẫn dắt | Không (mời bình luận "Vấn đề" hoặc "Kết quả") trừ khi phiếu lọc gán khác | khối kết (khối 08) |

## Các bước (theo phiếu việc của B6)

1. Tạo dự án bằng `create-video.sh` (phiếu tự mở); thư mục tập đặt tên `<ngày>-four-minutes-day-<số ngày>`.
2. Chép lời, làm sạch tối thiểu (chỉ sửa lật hình nếu có), phụ đề nguyên văn.
3. Chọn câu mở đại diện, dựng khung ba phần ngay khi tạo dự án (đừng thêm sau, vì thêm sau phải ghép lại nguồn, dời mọi phụ đề và cảnh; nếu buộc phải thêm sau thì làm như mục "Thêm khung ba phần vào dự án đã có" bên dưới).
4. Chẩn đoán và kế hoạch cảnh theo bảng lựa chọn cố định ở trên; viết `scene-plan.md` ngắn.
5. Tránh che người (`face-position.sh`), chụp thử khung, rồi render và kiểm bản cuối như B6.
6. Gói đăng (`publishing/publishing.md`):
   - Ba tiêu đề, mở bằng câu hỏi hay nỗi đau của người xem, số ngày đứng cuối: "… | Ngày N"; không hứa điều video không làm (tập Ngày 1: người đọc thử hiểu "bộ não như cơ bắp" là video dạy luyện não, nên tiêu đề đề xuất là câu hỏi cố định của kênh "Hôm nay bạn hiểu ra điều gì nhất?").
   - Dòng đầu mô tả nói đúng video là gì, rồi tóm ý bằng lời David, chương, câu mời "Vấn đề" / "Kết quả", hashtag `#4phutmoingay #phattrienbanthan #thauhieubanthan`.
   - Ba thumbnail ngang và ba ảnh bìa dọc, mỗi phương án một thư mục trong `publishing/thumbnail-design/`. Phương án theo kiểu riêng của kênh (ý dưới) dựng bằng trang HTML ghép chữ `automation/image-tools/text-overlay/`; hai phương án còn lại dựng theo tiêu chuẩn đóng gói mục 5, đoạn "Khuôn ảnh" (kiểu A, D1, D2 bằng `automation/image-tools/identity-template/render-identity-image.py`; kiểu B, C bằng trang HTML ghép chữ). Với phương án kiểu riêng: người thật tách nền từ khung gốc bằng `automation/image-tools/remove-background.swift`, đặt trên cảnh nền ChatGPT vẽ (không người, không chữ) kể được nỗi đau, hoặc nền tối đặc; thêm biểu tượng, ô đối lập, dấu tích hay dấu gạch khi ý tưởng cần; chữ chính tối đa 5 chữ, chữ hẹp đậm in hoa cỡ lớn. Không dùng kiểu hộp chữ tối của `thumbnail.sh` cho kênh này (David chê "thẩm mỹ kém" ở Ngày 2, 06/12/2026). Theo luật tương phản cho mọi ảnh (tiêu chuẩn đóng gói `../../modules/15-publishing/packaging-standard.md` mục 5, đoạn "Khuôn ảnh"): không nền làm mờ, không dải mờ dần, không chuyển sắc; người tách nền phải chạm đáy khung hoặc đứng trên một khối nền đặc có ranh giới cứng.
   - Kiểu David đã chọn ở cả Ngày 1 và Ngày 2 (thumbnail ngang và ảnh bìa dọc): tiêu đề ngắn ở trên, hai ô đối lập bên dưới (cách làm cũ bị gạch, cách làm của video được tích), người thật ở giữa; người xem nhìn là thấy ngay vấn đề và lời giải. Trong ba phương án, luôn có một phương án theo kiểu này; hai phương án còn lại chọn trong các kiểu A, B, C (thumbnail ngang) và D1, D2 (ảnh bìa dọc) của tiêu chuẩn đóng gói, miễn người xem hiểu vấn đề ngay. Chữ tiêu đề giãn dòng ít nhất 1,4 và người tách nền trọn trong khung, theo [khối thumbnail (khối 14)](../../modules/14-thumbnail/README.md).
   - **Mục "Facebook cá nhân"** trong `publishing.md`, để David tự đăng lại video lên Facebook cá nhân (định hướng nghề `knowledge-base/career-strategy.md`, đoạn về kênh 4 phút):
     - Lời bài ngắn hai tới bốn câu theo ý chính của video, bằng lời David; không lời mời mua, không đường dẫn bán hàng; cuối bài là hashtag của kênh.
     - Câu bình luận đầu tiên dẫn về kênh YouTube, kèm đường dẫn kênh `https://www.youtube.com/@4phutmoingaycungDavidCuong`.
     - Ảnh xem trước là ảnh bìa dọc 9:16 cùng phương án với thumbnail đề xuất cho YouTube, ghi rõ đường dẫn tệp. Facebook đăng mọi video dưới dạng Reels nên khung xem trước luôn là khung dọc, kể cả khi video quay ngang.
     - Tệp video là bản cuối đã giao qua `ready-to-post.sh send`.
   - ChatGPT đọc thử một lượt như người xem lạ (bảng phân vai đội AI).
   - **Đổi thumbnail cho video đã công khai** (David xác nhận hai lần ngày 06/12/2026): David chỉ muốn đổi thumbnail cho video đã công khai thì Claude làm ảnh mới trong thư mục dự án và tự soát như mọi thumbnail, thay ảnh trên YouTube Studio, chụp ảnh màn hình có thông báo "Đã lưu thay đổi" làm bằng chứng; Claude không mở lại phiếu việc và không giao lại gói đăng lên Drive, vì gói đăng chỉ dùng trước khi đăng. Cách thay trên Studio: [khối đăng bài (khối 19)](../../modules/19-posting/README.md).
7. Giao qua `ready-to-post.sh send`, cập nhật sổ danh mục, đẩy GitHub. Tin giao mời David xem bản cuối và trả lời đồng ý để hẹn giờ đăng.
8. Sau khi David xem bản cuối và nói đồng ý cho đúng video đó ("oke", "đồng ý", "đăng", "đăng youtube" hay lời cùng nghĩa; giờ đăng mặc định 20:00 giờ Việt Nam của ngày gần nhất còn kịp, trừ khi David nói giờ khác): tải lên và hẹn giờ trên YouTube Studio theo [khối đăng bài (khối 19)](../../modules/19-posting/README.md), mục YouTube; dùng tiêu đề và thumbnail đề xuất trong gói đăng, trừ khi David chọn khác; chụp màn hình xác nhận, ghi "đã hẹn giờ <ngày giờ>" vào sổ danh mục. Kênh chưa xác minh số điện thoại thì YouTube không cho đặt thumbnail riêng: Claude vẫn hẹn giờ với ảnh YouTube tự chọn, ghi việc "David xác minh số điện thoại kênh, Claude thay thumbnail đề xuất" vào báo cáo trạng thái, không dừng việc đăng (David 05/12/2026: "đăng lên được đã").
9. Màn kết và bình luận ghim (David xác nhận hai lần ngày 05/12/2026): khi tải lên, Claude gắn màn kết trong 20 giây cuối (nút đăng ký, ô video mới nhất, một ô video của kênh có lượt xem cao nhất; kênh chưa có video thứ hai thì để màn kết tới tập sau, rồi gắn bù cho tập trước). Claude đặt một lịch tự chạy khoảng 15 phút sau giờ công khai để đăng câu bình luận ghim trong gói đăng, ghim, chụp màn hình xác nhận vào `checks/posting/`, bằng `bash automation/youtube-channel/pin-comment.sh <mã video> <publishing.md> <dự án>/checks/posting` (thử trước bằng cờ `--dry-run`); lịch không chạy được thì Claude ghim ở lần đăng kế tiếp và ghi vào báo cáo trạng thái. Claude không trả lời bình luận của người xem.

## Điểm duyệt
- Không có điểm duyệt kế hoạch bốn phần: đã có quy trình nên Claude tự dựng trọn theo bảng lựa chọn cố định, ghi "đã chọn X vì Y" trong tin giao.
- Điểm chặn đăng: Claude chỉ tải lên, hẹn giờ, gắn màn kết và ghim bình luận sau khi David xem bản cuối và nói đồng ý cho đúng video đó (`AGENTS.md`, luật không tự động vào mạng xã hội, ngoại lệ kênh YouTube "4 phút mỗi ngày cùng David Cường", David xác nhận hai lần ngày 05/12/2026). Góp ý của David sau khi giao thì Claude sửa, render lại toàn bộ và chờ lời đồng ý mới.
- Chữ nghe không chắc trong phụ đề thì Claude giữ đúng âm nghe được và hỏi David trong tin giao.

## Tiêu chí nghiệm thu
- Bản cuối 1920×1080 (hoặc khung gốc), trọn video không cắt, có khung ba phần và 20 giây màn kết YouTube, khoảng −14 LUFS.
- Máy kiểm đè đầu người (`check-face-coverage.py <dự án> check`) báo 0 lỗi; soát bảng khung mỗi 2 giây trên chính bản cuối không thấy chữ hay hình chạm đầu, tóc, trán.
- Phiếu việc của quy trình dựng video tự quay (mã B6) đạt; video và gói đăng (ba tiêu đề có "| Ngày N", mô tả có chương, ba thumbnail, ba ảnh bìa dọc, mục "Facebook cá nhân" có lời bài, câu bình luận dẫn kênh và đường dẫn ảnh bìa dọc làm ảnh xem trước) đã giao qua `ready-to-post.sh send`, Drive khớp bản trên máy.
- Sau lời đồng ý của David: video đã hẹn giờ trên kênh, ảnh chụp màn hình xác nhận nằm trong `checks/posting/` của dự án, sổ danh mục ghi ngày giờ đăng.
- Sau giờ công khai: bình luận ghim đúng nguyên văn gói đăng có nhãn "Đã ghim" (ảnh chụp trong `checks/posting/`); màn kết đã gắn khi kênh có từ hai video.

## Thêm khung ba phần vào dự án đã có

Chưa có công cụ riêng (đã ghi vào `checks/skill-errors.md` của tập Ngày 1, đề xuất `apply-three-part-frame.py`). Cách làm tay đã chạy được:
1. Ghi `checks/opening/segment-list.tsv`: dòng đoạn mở đại diện, bốn dòng cảnh intro câm, một dòng toàn bộ gốc.
2. Ghép lại `media/source-video.mp4` bằng phần ghép trong `create-video.sh`; giữ bản cũ ở `checks/opening/original-source-video.mp4`.
3. Dời mọi phụ đề và cảnh của nội dung chính thêm đúng độ dài đoạn mở cộng intro; thêm phụ đề cho đoạn mở; đặt `intro: {start, end}` trong `projects.js`.
4. Xuất lại `checks/captions/captions.json`, đánh dấu lại các bước phiếu việc đã hết hạn theo thứ tự.
