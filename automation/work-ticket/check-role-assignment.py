#!/usr/bin/env python3
"""KIỂM GHI CHÚ PHÂN VAI (quy trình đội AI, automation/ai-team/README.md mục "Phân vai tự động"): check-role-assignment.py "<ghi chú của bước assign-roles>"
Ghi chú chia thành từng phần bằng dấu "·", ";", "|" hoặc xuống dòng. Mỗi phần ghi một trong hai dạng:
  "<phần việc>: tự làm vì <lý do>"   hoặc   "<phần việc>: giao <tên AI> vì <lý do>"
Tên AI hợp lệ: Codex, Gemini, ChatGPT, NotebookLM. Lý do có ít nhất 6 chữ cái. Cần ít nhất một phần."""
import re, sys, unicodedata
note = unicodedata.normalize('NFC', ' '.join(sys.argv[1:])).strip()
if not note: sys.exit(__doc__)
ALLOWED_AI = ('Codex', 'Gemini', 'ChatGPT', 'NotebookLM')
PART_PATTERN = re.compile(r'^(?P<part>[^:：]{2,}?)\s*[:：]\s*(?:Claude\s+)?(?P<assignee>tự\s+làm|giao\s+(?:cho\s+)?(?:AI\s+)?(?P<name>\S+))\s+vì\s+(?P<reason>.+)$', re.IGNORECASE | re.DOTALL)
PLACEHOLDER_WORDS = {'lý', 'do', 'abc', 'abcdef', 'xxx', 'test', 'thử', 'gì', 'đó', 'cái', 'này', 'việc'}
errors, part_count = [], 0
for part in [item.strip() for item in re.split(r'[·;|\n]', note) if item.strip()]:
    part_count += 1
    match = PART_PATTERN.match(part)
    if not match or len(re.findall(r'[^\W\d_]', match.group('part'))) < 2:
        errors.append(f'"{part[:60]}": sai mẫu, phải là "<phần việc>: tự làm vì …" hoặc "<phần việc>: giao <tên AI> vì …"')
        continue
    if match.group('name') and match.group('name').strip('.,') not in ALLOWED_AI:
        errors.append(f'"{part[:60]}": "giao" phải kèm tên AI hợp lệ ({", ".join(ALLOWED_AI)})')
        continue
    words = [word.lower() for word in re.findall(r'[^\W\d_]+', match.group('reason'))]
    meaningful_words = {word for word in words if word not in PLACEHOLDER_WORDS}
    if len(''.join(words)) < 6 or len(meaningful_words) < 2:
        errors.append(f'"{part[:60]}": lý do sau chữ "vì" quá ngắn hoặc chỉ là chữ giữ chỗ (cần ít nhất hai từ có nghĩa)')
if not part_count:
    errors.append('ghi chú trống')
if errors:
    print('Phân vai chưa đạt:\n- ' + '\n- '.join(errors)); sys.exit(1)
print(f'Phân vai đạt: {part_count} phần việc đều có người làm và lý do')
