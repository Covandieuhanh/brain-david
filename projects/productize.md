---
description: "Dự án công cụ gom và đóng gói: mọi nguồn hằng ngày được phân loại theo hướng nghề rồi thành sản phẩm bán được; kế hoạch và lịch chạy."
---

# Công cụ gom và đóng gói: mọi thứ hằng ngày thành sản phẩm bán được

Skill: `skills/productize/SKILL.md` (chỉ Mac chính). Script gom: `automation/data-collection/collect.py` (chỉ Mac chính).

## Mục tiêu
Không ý nào, nỗi đau nào, bài học nào bị bỏ sót. Mọi thứ phát sinh mỗi ngày (phiên Claude, tin nhắn, việc qua bot, lời trong video,
bài đăng, số liệu) tự được gom, phân loại theo ba hướng nghề (`knowledge-base/david.md` 4.1) và được đưa dần vào **sản phẩm bán được** và **gói có
các bước để trainer lại**.

## Kế hoạch
| Nhịp | Làm gì | Ra gì |
|---|---|---|
| **Mỗi đêm 23:00** | Script gom phần mới (không tốn token) → Claude phân loại | `data-store/days/<ngày>.md`, thêm dòng vào `raw-materials.md`, cộng `pain-points.md` |
| **Sáng thứ 6 06:30** (ngày tổng kết tuần) | Claude đóng gói từ nguyên liệu tuần | bổ sung gói đang chạy, bài phễu nháp, đề xuất gói mới khi ít nhất 5 người cùng gặp một nỗi đau, phiếu tuần, tin Telegram |

David chốt 14/11/2026: nhịp đêm + tuần; gói đang chạy tự bổ sung, gói mới chỉ đề xuất khi ít nhất 5 người cùng gặp một nỗi đau (khớp mốc phễu); kho thô chỉ ở máy.

## Quy trình
1. **Gom** (`collect.py`): script đọc phần mới kể từ lần trước ở mọi nguồn, ghi một file ngày trong `~/Documents/2-personal/notebook-bot/data-store/`.
2. **Phân loại** (skill, việc 1): Claude ghi mỗi ý một dòng: hướng · tầng / mục tiêu · nỗi đau · bán được gì · dạng sản phẩm.
3. **Đếm nỗi đau**: Claude gộp cùng một nỗi đau vào một dòng, đếm số người khác nhau gặp nó.
4. **Đóng gói** (skill, việc 2): nguyên liệu thuộc gói đang chạy thì bổ sung bài học, ví dụ, câu hỏi thường gặp; nguyên liệu kể chuyện thật thì thành bài phễu nháp; nỗi đau có ít nhất 5 người thì thành phiếu đề xuất gói mới.
5. **Báo** cho David qua Telegram; David chọn gói mới và duyệt bài trước khi đăng.

## Thực thi
- [x] David duyệt thiết kế (14/11)
- [x] Script gom + skill + lịch đêm và tuần (14/11)
- [x] Chạy thử lượt đầu (14/11)
- [ ] Chạy thử đóng gói lần 1 (Chủ nhật 15/11 06:30, dòng `chỉ ngày` trong `automation/schedule/run-schedule-table.md`); lần 2 thứ 6 20/11 06:30
- [ ] Sau 2 tuần: rà soát xem phân loại có đúng hướng không, nỗi đau nào đạt ngưỡng, sửa skill theo `continuous-learning`
