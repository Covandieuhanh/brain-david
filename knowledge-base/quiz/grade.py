#!/usr/bin/env python3
"""Chấm bài kiểm toàn bộ não (knowledge-base/quiz/README.md).
  python3 -I grade.py <answer-sheet.json>   — bài làm: [{"id": "c01", "choice": "A", "reason": "<lý do, nêu file đã dựa vào>"}, …]
  python3 -I grade.py --answer-key            — in bài làm đúng (đáp án) để thử công cụ chấm
Một câu ĐẠT khi "choice" trùng đáp án. Đạt khi đúng ít nhất (số câu trừ 1). Câu sai in ra kèm file là nguồn của luật để sửa."""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = {question['id']: question for question in json.loads((HERE / 'questions.json').read_text(encoding='utf-8'))}
ANSWERS = json.loads((HERE / 'answers.json').read_text(encoding='utf-8'))
PASS_THRESHOLD = len(QUESTIONS) - 1

if len(sys.argv) < 2:
    print(__doc__); sys.exit(2)
if sys.argv[1] == '--answer-key':
    print(json.dumps([{'id': question_id, 'choice': answer['correct'], 'reason': answer['rule_file']} for question_id, answer in ANSWERS.items()], ensure_ascii=False, indent=1)); sys.exit(0)

answer_sheet = {item['id']: item for item in json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))}
correct_count = 0
for question_id, answer in ANSWERS.items():
    item = answer_sheet.get(question_id, {}); choice = str(item.get('choice', '')).strip().upper()[:1]
    if choice == answer['correct']:
        correct_count += 1; print(f"✓ {question_id}")
    else:
        print(f"✗ {question_id} · chọn {choice or '(trống)'}, đúng {answer['correct']} · tình huống: {QUESTIONS[question_id]['scenario']}")
        print(f"    lý do người làm: {item.get('reason', '(không ghi)')}")
        print(f"    nguồn của luật cần đọc lại / viết rõ hơn: {answer['rule_file']}")
print(f"\nĐúng {correct_count}/{len(ANSWERS)} → " + ("ĐẠT: người đọc mới làm đúng." if correct_count >= PASS_THRESHOLD else f"CHƯA ĐẠT (cần ít nhất {PASS_THRESHOLD}): sửa nguồn của các câu sai cho rõ hơn, rồi cho một AI chưa đọc gì làm lại."))
sys.exit(0 if correct_count >= PASS_THRESHOLD else 1)
