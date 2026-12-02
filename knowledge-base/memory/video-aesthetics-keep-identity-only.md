---
name: video-aesthetics-keep-identity-only
description: "Về thẩm mỹ: mọi hiệu ứng trong kho dùng chung một bộ nhận diện lấy từ hình mẫu Sang Huỳnh (màu, font, nét, bo góc, bóng, nền); học từ hình mẫu khác chỉ lấy bố cục, thứ tự hiện, chuyển động, nhịp, viết lại một lần trong kho, chụp ảnh thử dọc và ngang, David duyệt rồi mới dùng; khi dựng chỉ chọn trong kho đã duyệt; hiểu hơn cầu kì: mỗi video ít kiểu, bỏ chữ sau người và bóng người"
metadata:
  node_type: memory type: feedback originSessionId: 39383a2e-bf70-432e-8fcc-63c950a840d4 modified: 2026-11-10T11:34:16.992Z
---

David: "Về thẩm mỹ thì tôi chỉ cần duy nhất 1 thứ là người xem có thể nhận diện được dù xem video nào cũng là của cùng 1 người làm." Câu quy trình David duyệt sau hai lần xác nhận: "Mọi hiệu ứng trong kho dùng chung một bộ nhận diện lấy từ hình mẫu Sang Huỳnh: màu, font, nét, bo góc, bóng, nền. Học từ hình mẫu khác thì chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp, rồi viết lại một lần ở kho theo bộ nhận diện này, chụp ảnh thử ở khung dọc và ngang, David duyệt rồi mới dùng. Khi dựng video, AI chỉ chọn trong kho đã duyệt, không đổi thẩm mỹ từng cảnh."

**Why:** giữ thẩm mỹ riêng của từng hình mẫu làm mỗi video chỉ dùng được hiệu ứng của một hai kênh (ghép nhiều kênh thì vỡ thẩm mỹ), còn phối lại tuỳ ý từng cảnh thì sinh lỗi nhỏ. Khoá một bộ nhận diện duy nhất, lấy từ hình mẫu đã được người xem thật kiểm qua, giải cả hai: người xem nhận ra cùng một người làm, và mọi hiệu ứng trong kho ghép được với nhau ([[video-effect-library-single-channel]]).

**How to apply:**
- Luật và số đo nằm ở một nguồn duy nhất: `skills/video-production/asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"; mã ở `asset-library/design-tokens.js` (ba biến thể `kenh` tối, `sang-huynh-sang` sáng kem, `sang-huynh-the` thẻ sáng; font Barlow Condensed và Be Vietnam Pro; từ nhấn là chữ to đậm màu nhấn gạch chân).
- Ngoại lệ duy nhất: clip sự kiện không lời (chuyến thăm, buổi gặp, hội ngộ; khuôn `event-highlight-template`) dùng biến thể thứ tư `event-gold` (vàng kim sang trọng): nền tối, chữ tiêu đề chuyển màu vàng kim viết bằng font Playfair Display (chữ có chân), vạch và chấm nhãn vàng kim; dòng phụ và nhãn nhỏ giữ Be Vietnam Pro. Mọi loại video khác, cùng phụ đề, dấu góc, thanh thời gian và màn chốt, vẫn dùng ba biến thể và hai font lấy từ hình mẫu Sang Huỳnh. (David xác nhận hai lần 02/12/2026.)
- Học hình mẫu khác: chỉ học mẫu thành công (nhóm dẫn đầu lượt xem); lấy bố cục, thứ tự hiện, chuyển động, nhịp; số đo màu và font chỉ ghi làm tư liệu. Viết lại một lần trong kho, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng.
- **Học khác dùng** (David: "tôi bảo học thôi chứ chưa bảo dùng ngay"): học xong chỉ có phiếu, số đo, mã và ảnh thử; không tự đưa vào video, bản xem hay xuất lại cho tới khi David duyệt và bảo dùng.
- Khi dựng: AI phân tích nội dung rồi chọn trong kho đã duyệt, không đổi màu, font, nền của từng cảnh, không tự chế hiệu ứng mới. Không có hiệu ứng hợp thì giữ người và phụ đề. Ngoại lệ tạm: podcast giữ sơ đồ và minh hoạ hiện có cho tới khi học được mẫu podcast, nhưng vẫn vẽ theo bộ nhận diện chung.
- Đổi bộ nhận diện chung là sửa màu chủ đạo và chữ ký nhận diện: hỏi David trước.
- Vẫn giữ mọi quy tắc chặn cũ ([[rule-learning-is-additive]]) và chữ đúng lời David ([[video-verbatim-text]]). Liên quan [[rule-davids-content]], [[video-self-balancing-layout]], [[video-shared-identity]], [[video-storytelling-graphics]].

## Hiểu hơn cầu kì

Mỗi video chỉ dùng vài kiểu hiệu ứng phù hợp nội dung nhất, do Claude tự cân đối. Thước đo là người xem hiểu nhanh hơn, không phải video trông cầu kì. Khi hình bị rối hoặc lỗi, Claude bớt hiệu ứng đi, không thêm vào.

**Why:** David xem ảnh thử các thành phần học từ Ali Abdaal và Joseph: "hiệu ứng chữ sau người là không cần đâu, nhiều hiệu ứng quá là bị rối, nhìn ảnh toàn lỗi" và "học nhiều là để ứng dụng cho phù hợp với tuỳ mỗi loại nội dung chứ không cần phải nhét hết tất cả vào cùng 1 video… quan trọng nhất là truyền tải cho người xem hiểu chứ không phải là cầu kì".

**How to apply:**
- Luật nằm ở `skills/video-production/shared-rules.md` mục 0 "Hiểu hơn cầu kì"; bước rà soát ở khối 17 ("video có rối không").
- **Chữ sau người và bóng người (tách người khỏi nền): David không dùng.** Mã nguồn đã được gỡ; các lần học mẫu sau không thêm lại.
- Kho học nhiều, khi dựng chọn ít. Luật không lặp kiểu ([[video-storytelling-graphics]], khối 07) chỉ để tránh nhàm chán, không phải để thêm kiểu.
- Đưa ảnh thử cho David: Claude chỉ gửi khi ảnh đã hết lỗi.

Gốc: khối 4 (R&D) của root-thinking.md — bản chất của thẩm mỹ kênh là người xem nhận ra cùng một người làm, nên khoá một bộ nhận diện chung cho cả kho và chỉ để bố cục, chuyển động, nhịp thay đổi theo nội dung.
