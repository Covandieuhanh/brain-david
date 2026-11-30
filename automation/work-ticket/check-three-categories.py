#!/usr/bin/env python3
"""KIỂM PHIẾU CHẤM BA PHẠM TRÙ (knowledge-base/business-model.md mục 5b): check-three-categories.py "<ghi chú của bước giao>"
Dùng trong bước giao của quy trình gốc (mã ROOT) và bước báo cáo giao của các quy trình video (mã B1, B6, B7, B8).
Ghi chú đạt khi có đủ ba phạm trù Tài chính, Thị trường, Con người; mỗi phạm trù ngay sau tên là đúng một phán định
"Kết quả" hoặc "Vấn đề", rồi dấu ngăn (gạch, hai chấm) và bằng chứng (ít nhất 8 ký tự) trước phạm trù kế tiếp.
Mẫu: "Tài chính: Kết quả – … · Thị trường: Vấn đề – … · Con người: Kết quả – …" (nhãn **Tài chính** kiểu Markdown cũng được).
Mã thoát 0 khi đạt."""
import re, sys, unicodedata

ghi = unicodedata.normalize('NFC', ' '.join(sys.argv[1:])).strip()
if not ghi:
    sys.exit(__doc__)
PHAM_TRU = ('Tài chính', 'Thị trường', 'Con người')
NHAN = re.compile(r'\**\s*(' + '|'.join(map(re.escape, PHAM_TRU)) + r')\s*\**\s*[:：\-–—]', re.IGNORECASE)
vi_tri = [(m.group(1).lower(), m.end(), m.start()) for m in NHAN.finditer(ghi)]
loi = []
for pt in PHAM_TRU:
    lan = [i for i, v in enumerate(vi_tri) if v[0] == pt.lower()]
    if not lan:
        loi.append(f'{pt}: chưa có nhãn "{pt}:"'); continue
    i = lan[0]
    het = vi_tri[i + 1][2] if i + 1 < len(vi_tri) else len(ghi)
    doan = ghi[vi_tri[i][1]:het].strip(' *\t')
    m = re.match(r'(kết quả|vấn đề)\s*[–—\-:(,;]\s*(.*)$', doan, re.IGNORECASE | re.DOTALL)   # phán định rồi dấu ngăn, chặn "Vấn đề hóa"
    if not m:
        loi.append(f'{pt}: sau nhãn phải là "Kết quả" hoặc "Vấn đề", rồi dấu gạch "–" và bằng chứng'); continue
    bang_chung = m.group(2).strip(' :–—-·,;.')
    if re.match(r'hoặc\b', bang_chung, re.IGNORECASE):
        loi.append(f'{pt}: chỉ chọn một phán định, không ghi "Kết quả hoặc Vấn đề"')
    elif len(bang_chung) < 8:
        loi.append(f'{pt}: thiếu bằng chứng sau phán định (ít nhất 8 ký tự)')
if loi:
    sys.exit('⛔ phiếu chấm chưa đạt:\n  - ' + '\n  - '.join(loi) +
             '\nGhi theo mẫu "Tài chính: Kết quả – … · Thị trường: Vấn đề – … · Con người: Kết quả – …" (knowledge-base/business-model.md mục 5b).')
print('✓ phiếu chấm đủ ba phạm trù Tài chính, Thị trường, Con người, mỗi phạm trù có phán định và bằng chứng')
