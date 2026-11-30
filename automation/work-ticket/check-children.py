#!/usr/bin/env python3
"""KIỂM PHIẾU CON (quy trình phiếu việc, mã A10): check-children.py "<đường dẫn>[; <đường dẫn> …]"
Dùng trong phiếu của quy trình cha, tức quy trình xử lý tài nguyên mới (mã B1) và quy trình cắt đoạn nổi bật (mã B8): mọi dự án con (bản dài, clip) phải có phiếu việc ĐẠT với bản hiện tại.
Mỗi đường dẫn là một dự án (có checks/work-ticket.json) hoặc thư mục chứa các dự án con (tìm sâu 3 tầng).
Viết "none: <lý do ít nhất 15 ký tự>" khi đúng là không có sản phẩm con (ví dụ không có ý trọn để cắt clip).
Mã thoát 0 khi mọi dự án con đạt."""
import os, subprocess, sys
from pathlib import Path

WORK_TICKET_SCRIPT = Path(__file__).resolve().parent / 'work-ticket.py'
argument_text = ' '.join(sys.argv[1:]).strip()
if not argument_text:
    sys.exit(__doc__)
if argument_text.lower().startswith('none'):
    reason = argument_text.split(':', 1)[1].strip() if ':' in argument_text else ''
    if len(reason) < 15:
        sys.exit('⛔ "none" phải kèm lý do cụ thể (ít nhất 15 ký tự)')
    print(f'– không có sản phẩm con: {reason}'); sys.exit(0)
projects = []
for path in (Path(os.path.expanduser(item.strip())) for item in argument_text.split(';') if item.strip()):
    if not path.exists():
        sys.exit(f'⛔ không có {path}')
    projects_of_path = [path] if (path / 'checks/work-ticket.json').exists() and not str(path).endswith('3-highlights') else []
    projects_of_path += [ticket_file.parent.parent for ticket_file in path.glob('*/checks/work-ticket.json')] + [ticket_file.parent.parent for ticket_file in path.glob('*/*/checks/work-ticket.json')]
    if not projects_of_path:   # kiểm riêng từng đường dẫn: đường dẫn nào không có dự án cũng bị báo
        sys.exit(f'⛔ {path}: không thấy dự án nào có phiếu việc (dự án phải tạo bằng lệnh tạo dự án của skill)')
    projects += projects_of_path
failure_count = 0
for project in dict.fromkeys(projects):
    result = subprocess.run([sys.executable, '-I', str(WORK_TICKET_SCRIPT), 'check', str(project)], capture_output=True, text=True)
    first_line = (result.stdout.strip().splitlines() or [''])[0]
    print(('✓ ' if result.returncode == 0 else '✗ ') + f'{project}: {first_line}')
    failure_count += result.returncode != 0
if failure_count:
    sys.exit(f'⛔ {failure_count} dự án con chưa đạt phiếu')
print(f'✓ {len(set(projects))} dự án con đều đạt')
