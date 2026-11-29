#!/usr/bin/env python3
"""KIỂM PHIẾU CON (quy trình phiếu việc, mã A10): check-children.py "<đường dẫn>[; <đường dẫn> …]"
Dùng trong phiếu của quy trình cha, tức quy trình xử lý tài nguyên mới (mã B1) và quy trình cắt đoạn nổi bật (mã B8): mọi dự án con (bản dài, clip) phải có phiếu việc ĐẠT với bản hiện tại.
Mỗi đường dẫn là một dự án (có checks/work-ticket.json) hoặc thư mục chứa các dự án con (tìm sâu 3 tầng).
Viết "none: <lý do ít nhất 15 ký tự>" khi đúng là không có sản phẩm con (ví dụ không có ý trọn để cắt clip).
Mã thoát 0 khi mọi dự án con đạt."""
import os, subprocess, sys
from pathlib import Path

PV = Path(__file__).resolve().parent / 'work-ticket.py'
arg = ' '.join(sys.argv[1:]).strip()
if not arg:
    sys.exit(__doc__)
if arg.lower().startswith('none'):
    ly_do = arg.split(':', 1)[1].strip() if ':' in arg else ''
    if len(ly_do) < 15:
        sys.exit('⛔ "none" phải kèm lý do cụ thể (ít nhất 15 ký tự)')
    print(f'– không có sản phẩm con: {ly_do}'); sys.exit(0)
du_an = []
for p in (Path(os.path.expanduser(x.strip())) for x in arg.split(';') if x.strip()):
    if not p.exists():
        sys.exit(f'⛔ không có {p}')
    cua_p = [p] if (p / 'checks/work-ticket.json').exists() and not str(p).endswith('3-highlights') else []
    cua_p += [f.parent.parent for f in p.glob('*/checks/work-ticket.json')] + [f.parent.parent for f in p.glob('*/*/checks/work-ticket.json')]
    if not cua_p:   # kiểm riêng từng đường dẫn: đường dẫn nào không có dự án cũng bị báo
        sys.exit(f'⛔ {p}: không thấy dự án nào có phiếu việc (dự án phải tạo bằng lệnh tạo dự án của skill)')
    du_an += cua_p
loi = 0
for d in dict.fromkeys(du_an):
    r = subprocess.run([sys.executable, '-I', str(PV), 'check', str(d)], capture_output=True, text=True)
    dong = (r.stdout.strip().splitlines() or [''])[0]
    print(('✓ ' if r.returncode == 0 else '✗ ') + f'{d}: {dong}')
    loi += r.returncode != 0
if loi:
    sys.exit(f'⛔ {loi} dự án con chưa đạt phiếu')
print(f'✓ {len(set(du_an))} dự án con đều đạt')
