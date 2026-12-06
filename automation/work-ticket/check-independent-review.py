#!/usr/bin/env python3
"""KIỂM GHI CHÚ LƯỢT SOÁT ĐỘC LẬP (bước independent-review của phiếu việc quy trình gốc): check-independent-review.py "<ghi chú>"
Ghi chú phải có ba phần, ngăn bằng dấu "·":
  "người soát: <Codex, Gemini, tác tử phụ đọc lạnh hoặc phiên AI khác>" · "đã soát: <tệp hoặc phần đã soát>" · "kết quả sau lần sửa cuối: Đạt"
Mục đích: chỉ giao kết quả khi lượt soát độc lập mới nhất, làm sau lần sửa cuối, trả đúng "Đạt" (chuẩn mực làm việc, mục "Cuối việc")."""
import re, sys, unicodedata
note = unicodedata.normalize('NFC', ' '.join(sys.argv[1:])).strip()
if not note: sys.exit(__doc__)
errors = []
if not re.search(r'người soát\s*[:：]\s*\S.{2,}', note, re.IGNORECASE):
    errors.append('thiếu "người soát: <ai soát>"')
if not re.search(r'đã soát\s*[:：]\s*\S.{4,}', note, re.IGNORECASE):
    errors.append('thiếu "đã soát: <tệp hoặc phần đã soát>"')
verdict = re.search(r'kết quả sau lần sửa cuối\s*[:：]\s*(?P<verdict>chưa đạt|đạt)\b', note, re.IGNORECASE)
if not verdict:
    errors.append('thiếu "kết quả sau lần sửa cuối: Đạt"')
elif verdict.group('verdict').lower() != 'đạt':
    errors.append('lượt soát sau lần sửa cuối chưa đạt: sửa tiếp rồi soát lại, chưa được giao')
if errors:
    print('Lượt soát độc lập chưa đạt:\n- ' + '\n- '.join(errors)); sys.exit(1)
print('Lượt soát độc lập đạt: lượt soát sau lần sửa cuối trả "Đạt"')
