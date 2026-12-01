---
description: "Bài kiểm toàn bộ não: 44 tình huống lấy từ chính những lần David phải sửa và các luật David đã chốt; một AI chưa đọc gì làm bài để đo bộ não có dạy đúng không (thước đo 1 của trục tri thức)."
---

# Bài kiểm toàn bộ não — người đọc mới có làm đúng không

Đây là **bộ đánh giá** của trục tri thức ([../knowledge-axis.md](../knowledge-axis.md) mục 1 "Mô hình AI được tạo ra thế nào thì bộ não được xây dựng đúng như vậy" và 6): như bài thi một mô hình trí tuệ nhân tạo phải qua trước khi ra bản mới. Bài kiểm riêng cho phần dựng video nằm ở `skills/video-production/layout-design/quiz/`.

## Các file
- [questions.json](questions.json) — câu hỏi: tình huống và ba lựa chọn. Người làm bài chỉ được đọc file này.
- `answers.json` — đáp án, nguồn của luật, lời David làm nguồn. **Người làm bài không mở.**
- [grade.py](grade.py) — công cụ chấm.

## Khi nào chạy
- Mỗi đợt Nâng cấp: một lần trước khi sửa (điểm mốc so sánh) và một lần sau khi sửa (`skills/continuous-learning/SKILL.md` Việc 4). Bản mới chỉ được ra khi điểm sau bằng hoặc cao hơn điểm mốc so sánh.
- Máy mới, hoặc trí tuệ nhân tạo khác bắt đầu dùng bộ não.

## Cách làm
1. Một trí tuệ nhân tạo **chưa đọc gì trong phiên** chỉ được đọc `AGENTS.md` rồi tự tìm file theo chỉ dẫn trong đó (chỉ mục, bản đồ). Không mở `answers.json`.
2. Với mỗi câu trong `questions.json`, thêm một đối tượng vào mảng JSON trong `answer-sheet.json`: `{"id": "c01", "choice": "A", "reason": "<lý do, nêu file đã dựa vào>"}`.
3. Chấm: `python3 -I grade.py answer-sheet.json`. Đạt khi đúng ít nhất số câu hiện có trừ một.
4. Câu sai không phải lỗi của người làm bài: đó là chỗ bộ não **dạy chưa rõ**. Sửa nguồn của luật mà công cụ chấm chỉ ra cho rõ hơn, rồi cho một trí tuệ nhân tạo chưa đọc gì làm lại.

## Bài thực hành

Dùng [các trường hợp thực hành](practice.md) để kiểm đầu ra khi đổi thiết bị, đổi AI hoặc mở phiên mới. Chấm sau khi đã nhận sản phẩm hoặc bằng chứng thực thi.

## Bộ kiểm lớn dần
Lỗi nào David phải sửa (nhắc lại, chỉnh lời, đổi cách làm) thì thêm một câu từ chính tình huống đó: câu hỏi vào `questions.json`; đáp án, nguồn duy nhất của luật và lời David vào `answers.json` (trục mục 4). Không bỏ câu cũ khi chưa ghi lý do vào sổ. Đổi số câu thì ngưỡng đạt tự điều chỉnh theo (số câu trừ 1).

Thử công cụ chấm: `python3 -I grade.py --answer-key > /tmp/samples.json && python3 -I grade.py /tmp/samples.json` phải ra đúng hết.
