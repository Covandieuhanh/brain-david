---
description: "Khuôn ảnh thẻ bài hằng ngày cho trang Facebook công nghệ AI của David: mỗi bài một nỗi đau ở phần ngọn của một ngành, khổ 1080x1350, ba hướng thiết kế, dựng bằng HTML và Chrome chạy ngầm."
---

# Ảnh thẻ bài hằng ngày cho trang Facebook

Định hướng trang: `knowledge-base/career-strategy.md`, đoạn "Trang Facebook công nghệ AI". Đăng bài: quy trình quản lý trang Facebook qua Graph API (mã E4, `skills/facebook-page/SKILL.md`). Cách làm còn ở dạng nháp trong sổ việc phát sinh (`projects/new-task-log.md`), lần làm thứ hai đạt thì viết thành quy trình.

## Một bài gồm gì

Mỗi bài là một thư mục trong `~/Documents/1-career/facebook-page-management/daily-posts/week-<số tuần>/<số bài>-<tên ngắn>/` (ngoài repo):

| Tệp | Nội dung |
|---|---|
| `card.json` | `industry_label`, `series_number`, `pain_title` (nỗi đau khách tự nhận ra, khoảng 12 chữ), `solution_teaser` (hướng giải ở mức mở đầu, một câu), `catalog_post_numbers` (mục trong sổ chủ đề); tuỳ chọn `direction`, `pain_tag`, `solution_tag`, `contact_line` |
| `post.md` | chữ bài: cảnh nỗi đau → hậu quả → công nghệ và AI làm được gì (không nói cách làm chi tiết) → lợi ích → lời mời nhắn tin cho trang → 3 hashtag |
| `image.png` | ảnh do `render-card.py` dựng |
| `approved.txt` | chỉ tạo khi David duyệt; thiếu tệp này thì công cụ đăng chặn |

Sổ chủ đề `daily-posts/topic-catalog.json` (705 mục của 26 ngành, lấy từ tài liệu anh Cao Mạnh gửi, xếp ngành David giải quyết được trước) ghi trạng thái từng mục.

## Lệnh

```bash
python3 -I automation/image-tools/daily-post-card/render-card.py <thư mục bài> [--direction dark-copper|paper|split]
```

Ba hướng: `dark-copper` nền tối nhấn đồng (đúng bộ nhận diện ảnh bìa trang, mặc định) · `paper` nền giấy sáng, tiêu đề chữ đứng khổ hẹp in hoa · `split` chia đôi, nỗi đau trên nền đồng, hướng giải trên nền tối. Công cụ tự giữ số đi liền đơn vị và hai từ cuối câu trên một dòng.

## Viết bài

- Chọn trong mỗi ngành những mục có nỗi đau chủ doanh nghiệp nhận ra ngay, không đi theo thứ tự trong tài liệu.
- Không con số bịa, không báo giá, không hứa kết quả, không giọng bán hàng; giọng David (`skills/video-production/brand-profiles/david-brand-voice.md`, mục "Bài công nghệ AI").
- Tiêu chí khán giả: `knowledge-base/role-models/3-social-media-posts.md` mục 3.6.
