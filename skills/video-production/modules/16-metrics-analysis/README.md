---
description: "Khối 16 số liệu sau khi đăng: đọc số liệu, báo lỗi, không tự quyết định."
---

# Khối 16-metrics-analysis: Số liệu sau đăng (báo lỗi, không quyết định): ảnh chụp số liệu 7 ngày → metrics.md

**Dùng trong:** cả 4
**Đầu vào:** ảnh chụp YouTube Studio / TikTok
**Đầu ra:** metrics.md của dự án + metrics-summary.md
**Tham số hồ sơ:** —
**Sửa khối này thì chạy lại:** —

**File thật (code, một bản duy nhất):**
- `metrics-form.md` (mẫu ghi số liệu, nằm ngay trong khối này)

## Luật
- Mỗi video giao kèm `<dự án>/metrics.md` (chép từ `metrics-form.md`). 7 ngày sau khi đăng, David gửi ảnh chụp số liệu (YouTube Studio /
  TikTok / Facebook) thì Claude điền: lượt xem, tỉ lệ xem hết / thời lượng xem trung bình, giây rời nhiều nhất, % còn lại ở giây 3, CTR
  thumbnail (video ngang YouTube), lưu / chia sẻ / bình luận. Tổng hợp nhiều video ở `video-production/metrics-summary.md`.
- Số liệu dùng để **báo lỗi**, không thay hình mẫu: người xem rời đi hàng loạt ở 0–3 s nghĩa là câu mở sai; người xem rời đi ở một cảnh nghĩa là cảnh đó có lỗi. Claude so với video trước rồi đề xuất **một**
  chỉnh sửa vào `brand-profiles/<loai>` hoặc luật (kèm dẫn chứng); Claude đổi, ghi nhật ký thay đổi, báo David; màu chủ đạo, chữ ký nhận diện: điểm duyệt thông tin về David.

## Thước đo chính theo kênh David (`brand-profiles/channel.json`)
Claude ghi trước tiên **số người nhắn "gỡ"** (Messenger của trang và bình luận) và số bình luận "Vấn đề" / "Kết quả" của mỗi bài; lượt xem và tỉ lệ giữ chân
chỉ dùng để tìm chỗ người xem rời đi. Claude ghi kèm kiểu dẫn dắt của bài (Không / Gợi mở / Mời) để so sánh kiểu nào trong tỉ lệ 4 · 4 · 2 chuyển đổi tốt hơn.
Cập nhật trạng thái bài trong sổ `~/Movies/_content-catalog/content-catalog.md`.
