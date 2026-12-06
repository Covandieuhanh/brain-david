#!/usr/bin/env python3
"""Phần chấm điểm của trang thiết kế giải pháp: từ mô tả tự do và các câu chọn nhanh, chọn ba giải pháp trong chín giải pháp theo chín số.

Luật cố định trong rules.json, không gọi trí tuệ nhân tạo: cùng đầu vào thì luôn ra cùng kết quả.
Chạy thử mười hai mẫu: python3 -I scoring.py --test
Chấm một câu:          python3 -I scoring.py "khách mua một lần rồi không quay lại"
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
RULES = json.loads((FOLDER / 'rules.json').read_text(encoding='utf-8'))
SETTINGS = RULES['settings']
SOLUTIONS = {solution['number']: solution for solution in RULES['solutions']}
MAXIMUM_TEXT_CHARACTERS = 1500
# Chữ viết tắt khách hay gõ, đổi về chữ đủ (đã bỏ dấu) trước khi so từ khoá.
SHORT_FORMS = {'ko': 'khong', 'k': 'khong', 'kh': 'khong', 'hok': 'khong', 'dc': 'duoc', 'ng': 'nguoi', 'kq': 'ket qua', 'sp': 'san pham', 'dv': 'dich vu', 'nv': 'nhan vien'}
CATEGORY_LADDER = {'Tài chính': [1, 4, 7], 'Thị trường': [3, 5, 8], 'Con người': [2, 6, 9]}


class InputError(ValueError):
    """Lỗi đầu vào có câu báo cho khách bằng tiếng Việt."""


def plain(text):
    """Bỏ dấu tiếng Việt, đổi đ thành d, chữ thường, chỉ giữ chữ và số, cách nhau một dấu cách."""
    text = unicodedata.normalize('NFD', text.lower()).replace('đ', 'd')
    text = ''.join(character for character in text if unicodedata.category(character) != 'Mn')
    words = [SHORT_FORMS.get(word, word) for word in re.findall(r'[a-z0-9]+', text)]
    return ' ' + ' '.join(words) + ' '


PLAIN_KEYWORDS = {
    number: [(keyword, plain(keyword), weight) for keyword, weight in solution['keywords'].items()]
    for number, solution in SOLUTIONS.items()
}


def clean_input(text, choices):
    """Kiểm kiểu và độ dài; trả về mô tả đã cắt khoảng trắng và danh sách số câu chọn nhanh không trùng, đã sắp xếp."""
    if not isinstance(text, str):
        raise InputError('Mô tả không hợp lệ.')
    text = text.strip()
    if len(text) > MAXIMUM_TEXT_CHARACTERS:
        raise InputError(f'Mô tả dài quá {MAXIMUM_TEXT_CHARACTERS} ký tự. Vui lòng viết ngắn gọn hơn.')
    if not isinstance(choices, list) or len(choices) > 9:
        raise InputError('Tình huống đã chọn không hợp lệ.')
    cleaned = set()
    for choice in choices:
        if isinstance(choice, bool) or not isinstance(choice, int) or choice not in SOLUTIONS:
            raise InputError('Tình huống đã chọn không hợp lệ.')
        cleaned.add(choice)
    return text, sorted(cleaned)


def questions():
    """Chín câu chọn nhanh theo thứ tự số, để trang hiện và để hỏi thêm khi yêu cầu mơ hồ."""
    return [{'number': number, 'question': SOLUTIONS[number]['question']} for number in sorted(SOLUTIONS)]


def score_all(text, choices):
    """Điểm từng giải pháp: cộng trọng số mỗi từ khoá xuất hiện (mỗi từ khoá tính một lần) và điểm của câu chọn nhanh."""
    plain_text = plain(text)
    scores = {}
    for number in sorted(SOLUTIONS):
        matched = [keyword for keyword, plain_keyword, weight in PLAIN_KEYWORDS[number] if plain_keyword in plain_text]
        total = sum(weight for keyword, plain_keyword, weight in PLAIN_KEYWORDS[number] if plain_keyword in plain_text)
        chosen = number in choices
        if chosen:
            total += SETTINGS['choice_weight']
        scores[number] = {'score': total, 'matched': matched, 'chosen': chosen}
    return scores


def reason_for(number, detail, first_number):
    parts = []
    if detail['chosen']:
        parts.append(f'Bạn đã chọn tình huống: "{SOLUTIONS[number]["question"]}"')
    if detail['matched']:
        # Không trích nguyên văn từ khoá ra giao diện vì từ khoá giữ cách nói thường ngày của khách để chấm điểm.
        parts.append(f'Nội dung bạn chia sẻ liên quan trực tiếp tới nhóm vấn đề: {SOLUTIONS[number]["market_name"].lower()}.')
    if parts:
        return ' '.join(parts)
    first = SOLUTIONS[first_number]
    return (f'Giải pháp {SOLUTIONS[number]["name"]} được đề xuất bổ sung vì cùng phạm trù {first["category"]} '
            f'với giải pháp {first["name"]}: nên thực thi sau giải pháp {first["name"]} để giữ vững kết quả đã đạt.')


def recommend(text, choices):
    """Trả về kết quả JSON: hỏi thêm khi yêu cầu mơ hồ, hoặc ba giải pháp theo ba mức ưu tiên."""
    text, choices = clean_input(text, choices)
    scores = score_all(text, choices)
    # Sắp theo điểm giảm dần, rồi số từ khoá khớp nhiều hơn, rồi số nhỏ hơn (bậc vào cửa trước): luôn cùng một thứ tự.
    order = sorted(SOLUTIONS, key=lambda number: (-scores[number]['score'], -len(scores[number]['matched']), number))
    best = scores[order[0]]['score']
    too_short = len(text) < SETTINGS['minimum_text_characters']
    if not choices and (too_short or best < SETTINGS['minimum_score']):
        return {
            'status': 'need_more',
            'message': ('Thông tin chưa đủ để xác định đúng giải pháp. Vui lòng chia sẻ thêm một vấn đề cụ thể đang làm doanh nghiệp '
                        'tốn thời gian hoặc thất thoát tiền, hoặc chọn các tình huống bên dưới.'),
            'questions': questions(),
        }
    picked = [number for number in order if scores[number]['score'] > 0][:3]
    first_number = picked[0]
    ladder = CATEGORY_LADDER[SOLUTIONS[first_number]['category']]
    start = ladder.index(first_number)
    for number in ladder[start + 1:] + ladder[:start] + sorted(SOLUTIONS):
        if len(picked) == 3:
            break
        if number not in picked:
            picked.append(number)
    results = []
    for position, number in enumerate(picked):
        solution = SOLUTIONS[number]
        results.append({
            'number': number,
            'name': solution['name'],
            'market_name': solution['market_name'],
            'category': solution['category'],
            'priority': SETTINGS['priority_labels'][position],
            'reason': reason_for(number, scores[number], first_number),
            'benefit': solution['benefit'],
            'seven_days': solution['seven_days'],
        })
    return {'status': 'ok', 'results': results}


def run_tests():
    samples = json.loads((FOLDER / 'test-samples.json').read_text(encoding='utf-8'))
    correct = 0
    for sample in samples['samples']:
        first = recommend(sample['text'], sample['choices'])
        second = recommend(sample['text'], sample['choices'])
        same = first == second
        got = first['results'][0]['number'] if first['status'] == 'ok' else 'hỏi thêm'
        top = [result['number'] for result in first['results']] if first['status'] == 'ok' else []
        good = got == sample['expected']
        correct += good
        print(f'{"ĐÚNG" if good else "SAI "} {sample["industry"]:<24} đáp án {sample["expected"]} · ra {got} · ba giải pháp {top} · lặp lại giống nhau: {same}')
    vague_ok = 0
    for sample in samples['vague_samples']:
        status = recommend(sample['text'], sample['choices'])['status']
        vague_ok += status == 'need_more'
        print(f'{"ĐÚNG" if status == "need_more" else "SAI "} mơ hồ "{sample["text"]}" thì {status}')
    regression_ok = 0
    for sample in samples.get('regression_samples', []):
        result = recommend(sample['text'], sample['choices'])
        got = result['results'][0]['number'] if result['status'] == 'ok' else 'hỏi thêm'
        regression_ok += got == sample['expected']
        print(f'{"ĐÚNG" if got == sample["expected"] else "SAI "} kiểm lỗi quay lại · {sample["industry"]:<18} đáp án {sample["expected"]} · ra {got}')
    print(f'Kiểm lỗi quay lại: {regression_ok}/{len(samples.get("regression_samples", []))}.')
    total = len(samples['samples'])
    print(f'Kết quả: {correct}/{total} đúng giải pháp ưu tiên một, {vague_ok}/{len(samples["vague_samples"])} câu mơ hồ được hỏi thêm.')
    return correct >= 10 and vague_ok == len(samples['vague_samples'])


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        sys.exit(0 if run_tests() else 1)
    print(json.dumps(recommend(' '.join(sys.argv[1:]), []), ensure_ascii=False, indent=2))
