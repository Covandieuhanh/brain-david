---
description: "Bài kiểm suy luận dựng video: 10 đoạn từ hình mẫu, AI trên thiết bị mới tự làm rồi chấm bằng grade.py (đạt ít nhất 8/10 nghĩa là lập luận được); chạy khi cài thiết bị mới và mỗi lần đổi luật dựng."
---

# Bài kiểm suy luận dựng video

Bài này đo xem một AI (trên bất kỳ thiết bị nào) **đọc file rồi có tự lập luận đúng** cách dựng không. Đề bài: [questions.json](questions.json), 10 đoạn diễn ý từ các hình mẫu ở [solved-cases.md](../solved-cases.md) (không trùng các trường hợp đã giải). Công cụ chấm: [grade.py](grade.py).

## Khi nào chạy
- Thiết bị mới, sau `automation/other-devices/check-device.sh` (công cụ kiểm tra phần cài đặt); bài này kiểm phần **suy nghĩ**.
- Mỗi lần sửa `viewer-needs.md`, `selection-guide.md`, `solved-cases.md`.

## Cách làm (AI tự làm, không hỏi)
1. Đọc `../viewer-needs.md`, `../selection-guide.md` (bảng 4c), `../solved-cases.md`. **Không mở `answer` trong questions.json** khi làm bài.
2. Với mỗi đoạn trong mảng `segments` của `questions.json` (đọc `id`, `type`, `frame`, `text`), viết một dòng vào `answer-sheet.json`:
   `{"id": "d01", "principle": "<tên nguyên lý ở principles.json>", "approach": "<cách làm: tên kiểu trong kho, hoặc 'giữ người' / 'cảnh thật' / 'cắt chờ'>", "reason": "<cái khó của người xem>"}`.
3. Chấm: `python3 -I grade.py answer-sheet.json` cho kết quả mỗi đoạn ✓ / ✗ kèm lý do; **đạt ít nhất 8/10** nghĩa là AI trên thiết bị này lập luận được.
4. Nếu chưa đạt, AI đọc lại `solved-cases.md` phần "Rút ra theo loại", làm lại một lần; nếu vẫn chưa đạt thì gửi các đoạn ✗ (kèm dòng `reason`) cho David chấm.
   Khi David thấy đáp án sai thì `questions.json` được sửa lại (đáp án là cách nghĩ, không phải chân lý).
5. **Bộ kiểm mở rộng dần:** với lỗi dựng nào David phải sửa (sai nguyên lý, sai cách thể hiện), AI thêm một đoạn vào `questions.json` từ chính trường hợp đó (trục `knowledge-base/knowledge-axis.md` mục 4 "Luật thăng cấp"). Không bỏ đoạn cũ khi chưa ghi lý do vào sổ.

Thử công cụ chấm: `python3 -I grade.py --answer-key > /tmp/samples.json && python3 -I grade.py /tmp/samples.json` phải cho kết quả 10/10.
