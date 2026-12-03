---
description: "Khuôn ảnh thẻ bài hằng ngày cho trang Facebook công nghệ AI của David: mỗi bài một nỗi đau ở phần ngọn của một ngành, khổ 1080x1350, ba hướng thiết kế học từ hình mẫu, làm theo quy trình tạo ảnh hai lớp (ChatGPT vẽ nền, Claude ghép chữ bằng HTML)."
---

# Ảnh thẻ bài hằng ngày cho trang Facebook

Định hướng trang: `knowledge-base/career-strategy.md`, đoạn "Trang Facebook công nghệ AI". Đăng bài: quy trình quản lý trang Facebook qua Graph API (mã E4, `skills/facebook-page/SKILL.md`). Cách làm còn ở dạng nháp trong sổ việc phát sinh (`projects/new-task-log.md`), lần làm thứ hai đạt thì viết thành quy trình.

## Một bài gồm gì

Mỗi bài là một thư mục trong `~/Documents/1-career/facebook-page-management/daily-posts/week-<số tuần>/<số bài>-<tên ngắn>/` (ngoài repo):

| Tệp | Nội dung |
|---|---|
| `card.json` | `industry_label`, `series_number`, `pain_title` (nỗi đau khách tự nhận ra, khoảng 12 chữ), `solution_teaser` (hướng giải ở mức mở đầu, một câu), `catalog_post_numbers` (mục trong sổ chủ đề); tuỳ chọn `direction`, `pain_tag`, `solution_tag`, `contact_line` |
| `post.md` | chữ bài: cảnh nỗi đau → hậu quả → công nghệ và AI làm được gì (không nói cách làm chi tiết) → lợi ích → lời mời nhắn tin cho trang → 3 hashtag |
| `image.png` | ảnh làm theo quy trình tạo ảnh hai lớp: ChatGPT vẽ nền không chữ, Claude ghép chữ bằng `automation/image-tools/text-overlay/` |
| `approved.txt` | chỉ tạo khi David duyệt; thiếu tệp này thì công cụ đăng chặn |

Sổ chủ đề `daily-posts/topic-catalog.json` (705 mục của 26 ngành, lấy từ tài liệu anh Cao Mạnh gửi, xếp ngành David giải quyết được trước) ghi trạng thái từng mục.

## Làm ảnh (quy trình tạo ảnh hai lớp, bảng phân vai đội AI mục "Tạo ảnh")

1. Viết lời nhờ ChatGPT vẽ nền theo khung có nhãn ở `skills/image-design-standard.md` mục "Khung yêu cầu gửi ChatGPT", khổ 4:5, chừa đúng vùng ghi chữ, ảnh không có chữ.
2. Lấy ảnh về bằng `automation/image-tools/save-browser-image.py`, soát theo mục "Bớt vẻ AI" của chuẩn thiết kế ảnh.
3. Chép `automation/image-tools/text-overlay/` vào thư mục bài, đặt nền là `background.png`, sửa chữ trong `overlay.html`, xuất bằng `bash render-overlay.sh <thư mục bài> 1080 1350`, soát `text-only.png` ở cỡ thật.

Ba hướng học từ bài thật của hình mẫu (`knowledge-base/role-models/3-social-media-posts.md` mục "Bài ảnh và chữ nêu nỗi đau doanh nghiệp, mời liên hệ"), mẫu bài 01 nằm ở `daily-posts/direction-samples/`:

| Hướng | Hình mẫu | Nền ChatGPT vẽ | Chữ ghép |
|---|---|---|---|
| Chữ trong cảnh thật | Gary Vaynerchuk | tấm thẻ giấy trên bàn lễ tân spa về đêm, chụp từ trên xuống | chữ viết tay Patrick Hand trên thẻ, câu kết luận ở vùng tối phía dưới |
| Thẻ chữ nền giấy | Simon Sinek, Phạm Thành Long | giấy trắng ngà, đồ vật ở một góc | tiêu đề lớn Be Vietnam Pro, từ khoá màu đồng, dấu nhận diện cố định |
| Tranh tưởng và thực tế | Phạm Thành Long | hai khung tranh nét mực, không chữ | nhãn "Chủ spa nghĩ" và "Thực tế" ở góc mỗi khung |

Mọi hướng giữ dấu nhận diện nhỏ "David Cường · Cố vấn công nghệ AI" ở cạnh dưới. Chữ đăng ngắn theo hình mẫu: câu hỏi mở đầu, vài dòng ngắn, lời mời nhắn trang.

`render-card.py` (thẻ chỉ có chữ, không có lớp nền) không còn dùng cho bài đăng vì sai quy trình tạo ảnh hai lớp; chỉ giữ để dựng nhanh bản nháp bố cục chữ.

## Viết bài

- Chọn trong mỗi ngành những mục có nỗi đau chủ doanh nghiệp nhận ra ngay, không đi theo thứ tự trong tài liệu.
- Không con số bịa, không báo giá, không hứa kết quả, không giọng bán hàng; giọng David (`skills/video-production/brand-profiles/david-brand-voice.md`, mục "Bài công nghệ AI").
- Tiêu chí khán giả: `knowledge-base/role-models/3-social-media-posts.md` mục 3.6.
