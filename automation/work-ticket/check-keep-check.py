#!/usr/bin/env python3
"""KIỂM GHI CHÚ SOÁT PHẦN ĐỊNH GIỮ NGUYÊN (bước keep-check của phiếu việc quy trình gốc): check-keep-check.py "<ghi chú>"
Ghi chú chia thành từng phần bằng dấu "·", ";", "|" hoặc xuống dòng. Mỗi phần ghi một trong hai dạng:
  "<phần>: căn cứ <căn cứ đang dựa vào>, còn đúng"
  "<phần>: căn cứ đã mất vì <bằng chứng>, đưa thành điểm David quyết"
  "<phần>: căn cứ đã mất vì <bằng chứng>, David đã quyết: <nguyên văn lời David>"
Mục đích: David luôn quyết trên bằng chứng mới nhất; phần nào căn cứ đã mất thì phải thành điểm David quyết, không giữ im lặng."""
import re, sys, unicodedata
note = unicodedata.normalize('NFC', ' '.join(sys.argv[1:])).strip()
if not note: sys.exit(__doc__)
KEPT = re.compile(r'^(?P<part>[^:：]{2,}?)\s*[:：]\s*căn cứ\s+(?P<basis>.{6,}?),?\s*còn đúng\b', re.IGNORECASE | re.DOTALL)
LOST = re.compile(r'^(?P<part>[^:：]{2,}?)\s*[:：]\s*căn cứ đã mất vì\s+(?P<evidence>.{6,}?),?\s*(?:đưa thành điểm David quyết\b|David đã quyết\s*[:：]\s*\S.{2,})', re.IGNORECASE | re.DOTALL)
errors, parts = [], [item.strip() for item in re.split(r'[·;|\n]', note) if item.strip()]
for part in parts:
    if not (LOST.match(part) or KEPT.match(part)):
        errors.append(f'"{part[:70]}": sai mẫu, phải là "<phần>: căn cứ <căn cứ>, còn đúng" hoặc "<phần>: căn cứ đã mất vì <bằng chứng>, đưa thành điểm David quyết"')
if not parts:
    errors.append('ghi chú trống')
if errors:
    print('Soát phần định giữ nguyên chưa đạt:\n- ' + '\n- '.join(errors)); sys.exit(1)
lost = sum(1 for part in parts if LOST.match(part))
print(f'Soát phần định giữ nguyên đạt: {len(parts)} phần, {lost} phần thành điểm David quyết')
