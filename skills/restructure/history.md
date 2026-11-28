---
description: "Lịch sử nâng cấp (trước 20/11/2026 gọi là tái bản): mỗi đợt một dòng, mốc cho công cụ đo chồng chéo."
---

# Lịch sử nâng cấp

Mỗi lần tái bản ghi một dòng (từ đợt 2 tái bản toàn bộ, tag chung `republish-<n>`). Công cụ đo (`measure-overlap.py`) lấy tag cuối của từng bộ ở đây làm mốc đếm "số lần sửa".

| Bộ | Lần | Ngày | Tag | Ghi chú |
|---|---|---|---|---|
| video | 1 | 10/11/2026 | `tai-ban-video-1` | Bảng 164 luật (`projects/upgrades/restructure-video-1.md`); David chốt 5 chỗ mâu thuẫn. Dấu ngày 165 → 3, trùng lặp 5 → 0, ghi đè thật 0 (đã sửa công cụ đo: `\bTHAY\b` chỉ bắt chữ in hoa; đo lại: Chưa cần tái bản). Mẫu chuẩn 5/5 giữ nguyên; việc thật: `episode-thu-tai-ban-video-1` David chấm đạt (bản mới tốt hơn bản cũ). |
| (đo lần đầu) | | | | Đo lần đầu 10/11/2026: bộ video NÊN TÁI BẢN (165 dấu ngày, 81 câu ghi đè, 41 lần sửa); bộ não NÊN TÁI BẢN (17 dấu ngày, 7 câu ghi đè); bộ hỏi chưa cần. |
| toàn bộ | 2 | 10/11/2026 | (không gắn tag) | Ghi bổ sung ngày 15/11: đợt 2 xong nội dung ngày 10/11 (mốc trước `tai-ban-2-truoc`) nhưng chưa gắn tag đóng mốc. |
| toàn bộ | 3 | 15/11/2026 | `republish-3` | 4 phiên con chạy song song; bảng luật video 78 · hỏi 24 · não 35 · ghi nhớ 48 (`projects/upgrades/republish-3.md`). Công cụ đo: video, hỏi 0·0·0; não ghi đè 0, trùng 0, 2 dấu ngày là ngày dữ kiện. David chốt 4 điểm (Ken Burns chỉ cấm trên hình quay, david.md bỏ ngày, đổi tên 2 ghi nhớ, tự tắt skill cũ). Mẫu chuẩn: 3 clip dọc giữ nguyên, 2 bản ngang chốt ảnh chuẩn mới (luật phụ đề nhường 08/11). Việc thật `thu-tai-ban-3` (clip dọc 46 s) David chấm đạt. Sửa kèm 3 lỗi có từ đợt chuẩn hoá tên 14/11. |
| toàn bộ | 4 | 20/11/2026 | `upgrade-4` (mốc trước `tai-ban-4-truoc`; đóng theo thước đo của vòng Nâng cấp thay cho việc thật David chấm) | Công cụ đo đổi sang đo trùng lặp / rối: bỏ ngưỡng số dòng, thêm `gan_trung` ([projects/upgrades/upgrade-4.md](../../projects/upgrades/upgrade-4.md)). Video gần trùng 49 → 16 (phần còn lại đúng thiết kế), dấu ngày 12 → 3; 17 nhóm luật gom về một nguồn duy nhất, ngày chuyển về nhật ký. Hỏi, não không đổi; ghi nhớ không trùng thật. Không đổi code dựng. `check-sample.py` không chạy được: 5 dự án mẫu đã rời Mac. |
| toàn bộ | 5 | 20–21/11/2026 | `upgrade-5` (mốc trước `nang-cap-5-truoc`) | Trục tri thức, gắn tầng (`knowledge-base/layers.json`), bộ kiểm toàn bộ não 16 câu, luật viết đủ từ (109 file bỏ viết tắt / ký hiệu), chưng cất ghi nhớ, gom các nhật ký vào `projects/upgrades/`, hồ sơ cá nhân chuyển phần định hướng nghề cũ sang lưu trữ. Đo bằng trí tuệ nhân tạo chưa đọc gì trước đó: toàn bộ não 16/16 → 16/16 (hết câu phải tự suy), video 9/10 → 10/10. Chi tiết [projects/upgrades/upgrade-5.md](../../projects/upgrades/upgrade-5.md). |
