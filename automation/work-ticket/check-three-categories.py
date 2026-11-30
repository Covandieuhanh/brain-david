#!/usr/bin/env python3
"""KIỂM PHIẾU CHẤM BA PHẠM TRÙ (knowledge-base/business-model.md mục 5b): check-three-categories.py [--content] "<ghi chú của bước giao>"
Dùng trong bước giao của quy trình gốc (mã ROOT) và bước báo cáo giao của các quy trình video (mã B1, B6, B7, B8).
Ghi chú đạt khi có đủ ba nhãn Tài chính, Thị trường, Con người, mỗi nhãn đúng một lần, đứng đầu ghi chú hoặc sau dấu ngăn ".", "·", "|", ";"
hay xuống dòng; sau nhãn là đúng một phán định, rồi dấu ngăn (gạch, hai chấm) và bằng chứng có ít nhất 6 chữ cái.
Mẫu: "Tài chính: Kết quả – … · Thị trường: Vấn đề – … · Con người: Kết quả – …" (nhãn **Tài chính** kiểu Markdown cũng được).
Cách chấm thứ nhất (xử lý vấn đề): phán định là "Kết quả" hoặc "Vấn đề".
Cách chấm thứ hai (nội dung, mỗi phạm trù là một hướng nghề): thêm phán định "Không có". Bật bằng cờ --content (quy trình video)
hoặc bằng chữ "Nội dung:" ở đầu ghi chú (bài đăng lẻ đi qua quy trình gốc). Mã thoát 0 khi đạt."""
import re, sys, unicodedata

arguments = [argument for argument in sys.argv[1:] if argument != '--content']
note = unicodedata.normalize('NFC', ' '.join(arguments)).strip()
if not note:
    sys.exit(__doc__)
content_mode = '--content' in sys.argv[1:] or re.match(r'nội dung\s*:', note, re.IGNORECASE) is not None
VERDICTS = ['kết quả', 'vấn đề'] + (['không có'] if content_mode else [])
VERDICT_PATTERN = '(' + '|'.join(VERDICTS) + ')'
ANY_VERDICT_PATTERN = r'(kết quả|vấn đề|không có)'
CATEGORIES = ('Tài chính', 'Thị trường', 'Con người')
LABEL_PATTERN = re.compile(r'(?:^|[·|;.\n])\s*(?:nội dung\s*:\s*)?\**\s*(' + '|'.join(map(re.escape, CATEGORIES)) + r')\s*\**\s*[:：\-–—]', re.IGNORECASE)
positions = [(match.group(1).lower(), match.end(), match.start()) for match in LABEL_PATTERN.finditer(note)]
errors = []
for category in CATEGORIES:
    occurrences = [i for i, position in enumerate(positions) if position[0] == category.lower()]
    if not occurrences:
        errors.append(f'{category}: chưa có nhãn "{category}:" ở đầu ghi chú hoặc sau dấu ngăn "·"'); continue
    if len(occurrences) > 1:
        errors.append(f'{category}: nhãn xuất hiện {len(occurrences)} lần, chỉ chấm một lần'); continue
    i = occurrences[0]
    end = positions[i + 1][2] if i + 1 < len(positions) else len(note)
    segment = note[positions[i][1]:end].strip(' *\t')
    match = re.match(VERDICT_PATTERN + r'\s*[–—\-:(,;]\s*(.*)$', segment, re.IGNORECASE | re.DOTALL)
    if not match:
        allowed = '"Kết quả", "Vấn đề" hoặc "Không có"' if content_mode else '"Kết quả" hoặc "Vấn đề"'
        errors.append(f'{category}: sau nhãn phải là {allowed}, rồi dấu gạch "–" và bằng chứng'); continue
    evidence = match.group(2).strip(' :–—-·,;.')
    if re.match(r'(hoặc\b|' + ANY_VERDICT_PATTERN + r')', evidence, re.IGNORECASE):
        errors.append(f'{category}: chỉ chọn một phán định')
    elif len(re.findall(r'[^\W\d_]', evidence)) < 6:
        errors.append(f'{category}: thiếu bằng chứng hoặc lý do sau phán định (ít nhất 6 chữ cái)')
if errors:
    sys.exit('⛔ phiếu chấm chưa đạt:\n  - ' + '\n  - '.join(errors) +
             '\nGhi theo mẫu "Tài chính: Kết quả – … · Thị trường: Vấn đề – … · Con người: Kết quả – …" (knowledge-base/business-model.md mục 5b).')
print('✓ phiếu chấm đủ ba phạm trù Tài chính, Thị trường, Con người, mỗi phạm trù có phán định và bằng chứng')
