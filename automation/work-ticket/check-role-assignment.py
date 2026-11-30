#!/usr/bin/env python3
"""KIỂM GHI CHÚ PHÂN VAI (quy trình đội AI, automation/ai-team/README.md mục "Phân vai tự động"): check-role-assignment.py "<ghi chú của bước assign-roles>"
Ghi chú chia thành từng phần bằng dấu "·", ";", "|" hoặc xuống dòng. Mỗi phần ghi một trong hai dạng:
  "<phần việc>: tự làm vì <lý do>"   hoặc   "<phần việc>: giao <tên AI> vì <lý do>"
Tên AI hợp lệ: Codex, Gemini, ChatGPT, NotebookLM. Lý do có ít nhất 6 chữ cái. Cần ít nhất một phần."""
import re, sys, unicodedata
ghi = unicodedata.normalize('NFC', ' '.join(sys.argv[1:])).strip()
if not ghi: sys.exit(__doc__)
AI = ('Codex', 'Gemini', 'ChatGPT', 'NotebookLM')
MAU = re.compile(r'^(?P<phan>[^:：]{2,}?)\s*[:：]\s*(?:Claude\s+)?(?P<ai>tự\s+làm|giao\s+(?:cho\s+)?(?:AI\s+)?(?P<ten>\S+))\s+vì\s+(?P<ly_do>.+)$', re.IGNORECASE | re.DOTALL)
GIU_CHO = {'lý', 'do', 'abc', 'abcdef', 'xxx', 'test', 'thử', 'gì', 'đó', 'cái', 'này', 'việc'}
loi, so_phan = [], 0
for phan in [x.strip() for x in re.split(r'[·;|\n]', ghi) if x.strip()]:
    so_phan += 1
    m = MAU.match(phan)
    if not m or len(re.findall(r'[^\W\d_]', m.group('phan'))) < 2:
        loi.append(f'"{phan[:60]}": sai mẫu, phải là "<phần việc>: tự làm vì …" hoặc "<phần việc>: giao <tên AI> vì …"')
        continue
    if m.group('ten') and m.group('ten').strip('.,') not in AI:
        loi.append(f'"{phan[:60]}": "giao" phải kèm tên AI hợp lệ ({", ".join(AI)})')
        continue
    chu = [w.lower() for w in re.findall(r'[^\W\d_]+', m.group('ly_do'))]
    co_nghia = {w for w in chu if w not in GIU_CHO}
    if len(''.join(chu)) < 6 or len(co_nghia) < 2:
        loi.append(f'"{phan[:60]}": lý do sau chữ "vì" quá ngắn hoặc chỉ là chữ giữ chỗ (cần ít nhất hai từ có nghĩa)')
if not so_phan:
    loi.append('ghi chú trống')
if loi:
    print('Phân vai chưa đạt:\n- ' + '\n- '.join(loi)); sys.exit(1)
print(f'Phân vai đạt: {so_phan} phần việc đều có người làm và lý do')
