---
description: "Khuôn ảnh thẻ bài hằng ngày cho trang Facebook giải pháp công nghệ của David: mỗi bài một nỗi đau ở phần ngọn của một ngành, khổ 1080x1350, hướng vấn đề và giải pháp trong cùng một bài (hai khung Vấn đề và Có công nghệ, David xác nhận hai lần 04/12/2026 để người xem dễ hiểu), làm theo quy trình tạo ảnh hai lớp (ChatGPT vẽ nền, Claude ghép chữ bằng HTML)."
---

# Ảnh thẻ bài hằng ngày cho trang Facebook

Định hướng trang: `knowledge-base/career-strategy.md`, đoạn về trang Facebook "Giải pháp công nghệ cho doanh nhân". Đăng bài: quy trình quản lý trang Facebook qua Graph API (mã E4, `skills/facebook-page/SKILL.md`). Cách làm còn ở dạng nháp trong sổ việc phát sinh (`projects/new-task-log.md`); khi phiếu chấm đạt thì viết ngay thành quy trình giải pháp.

## Một bài gồm gì

Mỗi bài là một thư mục trong `~/Documents/1-career/facebook-page-management/daily-posts/week-<số tuần>/<số bài>-<tên ngắn>/` (ngoài repo):

| Tệp | Nội dung |
|---|---|
| `card.json` | khoá `two_panel` cho hướng đang dùng (`title` với phần nhấn màu cam trong [ngoặc vuông], `problem` (nhãn khung trên "Vấn đề"), `solution` (nhãn khung dưới "Có công nghệ") ngắt dòng bằng "|", `lesson_accent`, `lesson_rest`, `title_size`, `top_label`, `bottom_label`); thêm `industry_label`, `series_number`, `pain_title` (nỗi đau khách tự nhận ra, khoảng 12 chữ), `solution_teaser` (hướng giải ở mức mở đầu, một câu), `catalog_post_numbers` (mục trong sổ chủ đề), `schedule` (giờ đăng); tuỳ chọn `direction`, `pain_tag`, `solution_tag`, `contact_line` |
| `post.md` | câu hỏi mở đầu → vấn đề thực tế trong một hai câu → giải pháp công nghệ làm gì cụ thể trong hai ba câu (nêu việc máy làm, không nêu tên phần mềm, không báo giá) → lời mời nhắn trang → 3 hashtag |
| `image.png` | ảnh làm theo quy trình tạo ảnh hai lớp: ChatGPT vẽ nền không chữ, Claude ghép chữ bằng `automation/image-tools/text-overlay/` |
| `approved.txt` | chỉ tạo khi David duyệt; thiếu tệp này thì công cụ đăng chặn |

Sổ chủ đề `daily-posts/topic-catalog.json` (705 mục của 26 ngành, lấy từ tài liệu anh Cao Mạnh gửi, xếp ngành David giải quyết được trước) ghi trạng thái từng mục.

## Làm ảnh (quy trình tạo ảnh hai lớp, bảng phân vai đội AI mục "Tạo ảnh")

1. Viết lời nhờ ChatGPT vẽ nền theo khung có nhãn ở `skills/image-design-standard.md` mục "Khung yêu cầu gửi ChatGPT", khổ 4:5, chừa đúng vùng ghi chữ, ảnh không có chữ. Hướng đang dùng có khuôn lời nhờ sẵn: `two-panel-prompt.md` (chỉ thay cảnh hai khung). Vẽ nhiều ảnh thì mỗi ảnh một khung chat mới; trước khi chèn lời, xoá bản nháp ChatGPT tự lưu (khoá `composerDraft` và `conversationDrafts` trong bộ nhớ trang) và xoá ô nhập, vì ChatGPT chép bản nháp sang thẻ khác và đè lên lời mới; sau khi gửi, kiểm lời hiện trên trang đúng cảnh của bài rồi mới chờ ảnh.
2. Lấy ảnh về bằng `automation/image-tools/save-browser-image.py`, soát theo mục "Bớt vẻ AI" của chuẩn thiết kế ảnh.
3. Đặt nền là `background.png` trong thư mục bài (đổi sang PNG bằng `sips -s format png chatgpt-background-1.jpg --out background.png`), rồi chạy `python3 automation/image-tools/daily-post-card/build-two-panel-post.py <thư mục bài>` (không dùng cờ `-I` vì lệnh cần thư viện ảnh PIL để lấy màu giấy). Lệnh điền khuôn `two-panel-template.html`, xuất ảnh và chép thành `image.png`.
4. Soát `image.png`: ô nhãn không che mặt hay tóc nhân vật. Bị che thì ngắt dòng ngắn hơn hoặc dời `top_label`, `bottom_label` trong `card.json` rồi dựng lại.
5. Ghép ảnh của từng tuần thành `daily-posts/week-<số tuần>-contact-sheet.png` (mỗi bảng 21 bài, xếp theo ngày và khung giờ).

**Lịch đăng:** mỗi ngày ba bài ở ba khung giờ 07:30, 12:00 và 20:00, mỗi khung giờ một ngành khác nhau trong cùng ngày (David xác nhận hai lần ngày 05/12/2026). Bài được làm theo lô một tháng, khoảng 90 bài, và ghép thành bảng xem theo tuần, mỗi bảng 21 bài. David duyệt cả tháng trong một lần, rồi AI hẹn giờ đủ cả tháng. Mỗi bài ghi giờ đăng ở khoá `schedule` ("YYYY-MM-DD HH:MM") trong `card.json`; số bài trong tuần đánh theo thứ tự giờ đăng.

**Hướng đang dùng: vấn đề và giải pháp trong cùng một bài** (David xác nhận hai lần 04/12/2026: "để người xem dễ hiểu"). Ảnh hai khung: khung trên nhãn "Vấn đề" là cảnh thực tế đang mất khách hay mất tiền, khung dưới nhãn "Có công nghệ" là cùng cảnh đó khi đã có giải pháp, cho thấy công nghệ làm gì cụ thể. Người xem chỉ nhìn hai khung là hiểu cả vấn đề lẫn giải pháp; mỗi nhãn tối đa ba dòng ngắn; câu kết luận ở dải dưới cùng nói kết quả cho chủ doanh nghiệp. Lời nhờ ChatGPT vẽ dùng chung đầu và cuối (chừa 13% trên cho tiêu đề, góc trên bên trái mỗi khung cho nhãn, nét mực trên giấy trắng ngà, màu cam chỉ tô một vật), chỉ thay cảnh của hai khung. Hướng trước đó, tranh tưởng và thực tế (khung trên "Chủ spa nghĩ", khung dưới "Thực tế", David chọn 03/12/2026), chỉ còn là hướng đã thử.

**Luật tiêu đề ảnh hai khung** (David góp ý 05/12/2026: tiêu đề đọc riêng chưa hiểu, chưa kích thích; chữ có dấu dòng trên dính dòng dưới):
- Tiêu đề là một câu trọn ý, đọc riêng vẫn hiểu: tình huống chủ doanh nghiệp đang gặp, rồi cái giá phải trả (mất khách, mất tiền, mất thời gian). Phần cái giá tô màu cam bằng [ngoặc vuông]. Ví dụ: "Spa xếp trùng giường, [khách chờ lâu rồi không quay lại]".
- Không dùng dạng "Câu hỏi? Cụm giải pháp" và không lặp nhãn "Vấn đề": bài dạng đó của trang Haravan có 0 lượt bày tỏ cảm xúc (`knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ").
- Tối đa hai dòng. Khoảng cách dòng 1.22 để dấu tiếng Việt dòng dưới không chạm chữ dòng trên. Cỡ chữ mặc định 48, đứng cách mép trên 36 điểm ảnh.
- Lệnh dựng tự đo viền khung tranh trên của ảnh nền: chữ tiêu đề phải cách viền ít nhất 10 điểm ảnh, chạm thì tự thu nhỏ chữ rồi dựng lại; thu tới cỡ 36 vẫn chạm thì lệnh dừng và báo cần rút ngắn tiêu đề.

**Bằng chứng của hướng hai khung (chấm lại 06/12/2026 theo tiêu chí kết quả của chính bài):** bài tranh hai ô của Phạm Thành Long mà hướng này từng dựa vào chỉ có 126 lượt bày tỏ cảm xúc nên không còn là căn cứ. Bài tranh có kết quả cao nhất đã đo (Liz Fosslien, khoảng 1,9 nghìn lượt bày tỏ cảm xúc, 571 lượt chia sẻ) là một ẩn dụ hình ảnh rẽ hai kết cục, gần như không chữ; tranh cảnh công việc chi tiết kèm nhãn có kết quả thấp. Chi tiết ở `knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ". Ba bài tiếng Việt nêu nỗi đau doanh nghiệp có kết quả cao nhất đã đo (khoảng 1,8 tới 3,2 nghìn lượt bày tỏ cảm xúc, 241 tới 490 lượt chia sẻ) đều dùng ảnh chụp thật kèm một câu hỏi nỗi đau, chưa bài tiếng Việt nào dùng tranh vẽ đạt kết quả cao. Hướng hai khung vẫn chạy theo quyết định của David; khi trang có người xem, so kết quả bài tranh với bài ảnh thật và video David đăng xen kẽ.

Ba hướng đã thử, học từ bài thật của hình mẫu (`knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ"), mẫu bài 01 nằm ở `daily-posts/direction-samples/`:

| Hướng | Nguồn từng tham khảo (chấm lại 06/12/2026: chỉ Simon Sinek và Gary Vaynerchuk còn là căn cứ) | Nền ChatGPT vẽ | Chữ ghép |
|---|---|---|---|
| Chữ trong cảnh thật | Gary Vaynerchuk | tấm thẻ giấy trên bàn lễ tân spa về đêm, chụp từ trên xuống | chữ viết tay Patrick Hand trên thẻ, câu kết luận ở vùng tối phía dưới |
| Thẻ chữ nền giấy | Simon Sinek, Phạm Thành Long | giấy trắng ngà, đồ vật ở một góc | tiêu đề lớn Be Vietnam Pro (hướng đã thử, không còn dùng; tiêu đề theo bộ nhận diện là Barlow Condensed), từ khoá màu cam, dấu nhận diện cố định |
| Tranh tưởng và thực tế (hướng đã thử, thay bằng hai khung Vấn đề và Có công nghệ) | Phạm Thành Long | hai khung tranh nét mực, không chữ | nhãn "Chủ spa nghĩ" và "Thực tế" ở góc mỗi khung |

Mọi hướng giữ dấu nhận diện nhỏ "David Cường · Cố vấn công nghệ" ở cạnh dưới. Tên, chức danh, màu cam và phông lấy từ tệp giá trị nhận diện chung (`skills/brand-guide/README.md`), lệnh dựng tự điền qua `automation/image-tools/fill-brand-tokens.py`. Chữ đăng ngắn theo hình mẫu: câu hỏi mở đầu, vài dòng ngắn, lời mời nhắn trang.

`render-card.py` (thẻ chỉ có chữ, không có lớp nền) không còn dùng cho bài đăng vì sai quy trình tạo ảnh hai lớp; chỉ giữ để dựng nhanh bản nháp bố cục chữ.

## Viết bài

- Chọn trong mỗi ngành những mục có nỗi đau chủ doanh nghiệp nhận ra ngay, không đi theo thứ tự trong tài liệu.
- Không con số bịa, không báo giá, không hứa kết quả, không giọng bán hàng; giọng David (`skills/video-production/brand-profiles/david-brand-voice.md`, mục "Bài giải pháp công nghệ").
- Tiêu chí khán giả: `knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ".
- Kiểm theo [tiêu chuẩn nội dung trên nền tảng của người khác](../../../skills/platform-policy-standard.md) mục 6 trước khi trình David duyệt lô bài: lời mời là nhắn tin cho trang, không mời bình luận một chữ để nhận quà; ảnh nền nét mực, tranh vẽ không cần nhãn AI, ảnh nền giống ảnh chụp thật thì phải bật nhãn nội dung tạo bằng AI khi đăng.
