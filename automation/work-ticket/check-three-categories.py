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

thamso = [a for a in sys.argv[1:] if a != '--content']
ghi = unicodedata.normalize('NFC', ' '.join(thamso)).strip()
if not ghi:
    sys.exit(__doc__)
noi_dung = '--content' in sys.argv[1:] or re.match(r'nội dung\s*:', ghi, re.IGNORECASE) is not None
PD = ['kết quả', 'vấn đề'] + (['không có'] if noi_dung else [])
PHAN_DINH = '(' + '|'.join(PD) + ')'
MOI_PD = r'(kết quả|vấn đề|không có)'
PHAM_TRU = ('Tài chính', 'Thị trường', 'Con người')
NHAN = re.compile(r'(?:^|[·|;.\n])\s*(?:nội dung\s*:\s*)?\**\s*(' + '|'.join(map(re.escape, PHAM_TRU)) + r')\s*\**\s*[:：\-–—]', re.IGNORECASE)
vi_tri = [(m.group(1).lower(), m.end(), m.start()) for m in NHAN.finditer(ghi)]
loi = []
for pt in PHAM_TRU:
    lan = [i for i, v in enumerate(vi_tri) if v[0] == pt.lower()]
    if not lan:
        loi.append(f'{pt}: chưa có nhãn "{pt}:" ở đầu ghi chú hoặc sau dấu ngăn "·"'); continue
    if len(lan) > 1:
        loi.append(f'{pt}: nhãn xuất hiện {len(lan)} lần, chỉ chấm một lần'); continue
    i = lan[0]
    het = vi_tri[i + 1][2] if i + 1 < len(vi_tri) else len(ghi)
    doan = ghi[vi_tri[i][1]:het].strip(' *\t')
    m = re.match(PHAN_DINH + r'\s*[–—\-:(,;]\s*(.*)$', doan, re.IGNORECASE | re.DOTALL)
    if not m:
        chon = '"Kết quả", "Vấn đề" hoặc "Không có"' if noi_dung else '"Kết quả" hoặc "Vấn đề"'
        loi.append(f'{pt}: sau nhãn phải là {chon}, rồi dấu gạch "–" và bằng chứng'); continue
    bang_chung = m.group(2).strip(' :–—-·,;.')
    if re.match(r'(hoặc\b|' + MOI_PD + r')', bang_chung, re.IGNORECASE):
        loi.append(f'{pt}: chỉ chọn một phán định')
    elif len(re.findall(r'[^\W\d_]', bang_chung)) < 6:
        loi.append(f'{pt}: thiếu bằng chứng hoặc lý do sau phán định (ít nhất 6 chữ cái)')
if loi:
    sys.exit('⛔ phiếu chấm chưa đạt:\n  - ' + '\n  - '.join(loi) +
             '\nGhi theo mẫu "Tài chính: Kết quả – … · Thị trường: Vấn đề – … · Con người: Kết quả – …" (knowledge-base/business-model.md mục 5b).')
print('✓ phiếu chấm đủ ba phạm trù Tài chính, Thị trường, Con người, mỗi phạm trù có phán định và bằng chứng')
