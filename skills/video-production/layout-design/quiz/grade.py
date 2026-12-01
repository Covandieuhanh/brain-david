# Chấm bài kiểm suy luận dựng video (layout-design/quiz/README.md).
#   python3 -I grade.py <answer-sheet.json>        — bài làm: [{"id": "d01", "principle": "Chia đoạn", "approach": "diagram chain, bước đang nói sáng", "reason": "…"}, …]
#   python3 -I grade.py --answer-key                 — in bài làm mẫu (đáp án) để thử công cụ chấm
# Một đoạn ĐẠT khi: (1) "principle" có ít nhất một nguyên lý trong answer.principles; (2) "approach" chạm ít nhất một cách trong
# answer.accepted_approaches (so theo từ khoá); (3) "approach" không chạm cách nào trong answer.forbidden_approaches.
# Đạt từ 8/10 trở lên → máy này lập luận được. Đoạn lệch in ra để David chấm.
import json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = json.loads((HERE / 'questions.json').read_text(encoding='utf-8'))
PRINCIPLES = json.loads((HERE.parent / 'principles.json').read_text(encoding='utf-8'))['principles']

def normalize(text):
    return unicodedata.normalize('NFC', str(text)).lower().strip()

def contains_keyword(keyword, approach):   # từ khoá đứng riêng ("nhan" không khớp "nhanh")
    keyword = keyword.strip()
    if not re.search(r'\w', keyword): return keyword in approach   # ký hiệu như "^"
    return re.search(r'(?<!\w)' + re.escape(keyword) + r'(?!\w)', approach) is not None

def matches(option, approach):   # một cách làm ghép bằng "+" thì phải chạm đủ mọi từ khoá
    return all(contains_keyword(keyword, approach) for keyword in normalize(option).split('+'))

def grade_segment(segment, answer_line):
    reasons = []
    answer = segment['answer']
    principles = [normalize(name) for name in answer_line.get('principle', '').replace('+', ',').replace('/', ',').split(',') if name.strip()]
    unknown_names = [name for name in principles if name not in {normalize(known) for known in PRINCIPLES}]
    if unknown_names: reasons.append(f'tên nguyên lý không có: {", ".join(unknown_names)}')
    principle_matches = any(name in [normalize(expected) for expected in answer['principles']] for name in principles)
    if not principle_matches: reasons.append(f'nguyên lý chính phải là một trong: {", ".join(answer["principles"])}')
    approach = normalize(answer_line.get('approach', ''))
    approach_matches = any(matches(option, approach) for option in answer['accepted_approaches'])
    if not approach_matches: reasons.append(f'cách làm chưa chạm: {" | ".join(answer["accepted_approaches"])}')
    violations = [option for option in answer.get('forbidden_approaches', []) if matches(option, approach)]
    if violations: reasons.append(f'làm điều không nên: {", ".join(violations)}')
    return principle_matches and approach_matches and not violations and not unknown_names, reasons

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--answer-key':
        print(json.dumps([{'id': segment['id'], 'principle': segment['answer']['principles'][0], 'approach': segment['answer']['accepted_approaches'][0].replace('+', ' ')}
                          for segment in QUESTIONS['segments']], ensure_ascii=False, indent=1))
        return
    if len(sys.argv) < 2:
        print('cách dùng: grade.py <answer-sheet.json> | --answer-key'); sys.exit(2)
    answer_sheet = {line['id']: line for line in json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))}
    passed = 0
    pass_threshold = QUESTIONS.get('pass_threshold', 8)
    for segment in QUESTIONS['segments']:
        segment_ok, reasons = grade_segment(segment, answer_sheet.get(segment['id'], {}))
        passed += segment_ok
        print(f"{'✓' if segment_ok else '✗'} {segment['id']} · {segment['type']}" + ('' if segment_ok else '\n   ' + '\n   '.join(reasons)))
    total = len(QUESTIONS['segments'])
    print(f'\nĐạt {passed}/{total} → ' + ('MÁY NÀY LẬP LUẬN ĐƯỢC' if passed >= pass_threshold else 'CHƯA ĐẠT — đọc lại viewer-needs.md + solved-cases.md, gửi đoạn ✗ cho David chấm'))
    sys.exit(0 if passed >= pass_threshold else 1)

if __name__ == '__main__':
    main()
