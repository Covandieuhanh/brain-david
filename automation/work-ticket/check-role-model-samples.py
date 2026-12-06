#!/usr/bin/env python3
"""KIỂM HÌNH MẪU ĐÃ TẬN MẮT XEM (bước study-role-models của quy trình gốc): check-role-model-samples.py "<thư mục dự án>" "<ghi chú của bước>"
Việc có sản phẩm nhìn thấy được (ảnh, thiệp, poster, banner, thumbnail, ảnh bìa, giao diện) thì phải xem bài thật của hình mẫu,
không chỉ đọc số liệu từ công cụ bên thứ ba. Ghi chú phải có "mẫu chụp: <thư mục>" trỏ tới thư mục chứa ảnh chụp bài thật của hình mẫu:
ít nhất 5 ảnh, ghi chú có chữ "việc lớn" thì ít nhất 10 ảnh. Đường dẫn tương đối tính từ thư mục dự án.
Việc được coi là có sản phẩm nhìn thấy được khi ghi chú bước này hoặc ghi chú bước assign-roles trong phiếu nhắc tới các chữ trên.
Việc không có sản phẩm nhìn thấy được thì đạt ngay."""
import json, re, sys, unicodedata
from pathlib import Path

if len(sys.argv) < 3: sys.exit(__doc__)
project = Path(sys.argv[1]).expanduser()
note = unicodedata.normalize('NFC', ' '.join(sys.argv[2:])).strip()
# Chỉ bắt đúng từ đứng riêng: chữ "bối cảnh" hay "nhanh" không được tính là việc có ảnh.
VISUAL_PATTERN = re.compile(r'(?<!\w)(ảnh|thiệp|poster|banner|backdrop|thumbnail|giao diện)(?!\w)', re.IGNORECASE)
IMAGE_SUFFIXES = {'.png', '.jpg', '.jpeg', '.webp'}

role_note = ''
ticket_file = project / 'checks' / 'work-ticket.json'
if ticket_file.exists():
    try:
        role_note = json.loads(ticket_file.read_text(encoding='utf-8')).get('steps', {}).get('assign-roles', {}).get('note', '') or ''
    except (ValueError, OSError):
        role_note = ''
role_note = unicodedata.normalize('NFC', role_note)

if not VISUAL_PATTERN.search(note) and not VISUAL_PATTERN.search(role_note):
    print('Hình mẫu đạt: việc không có sản phẩm nhìn thấy được, không cần ảnh chụp mẫu'); sys.exit(0)

match = re.search(r'mẫu chụp\s*[:：]\s*(?P<folder>[^·;|\n]+)', note, re.IGNORECASE)
if not match:
    print('Hình mẫu chưa đạt: việc có làm ảnh nên phải tận mắt xem bài thật của hình mẫu và ghi "mẫu chụp: <thư mục ảnh chụp>" '
          '(knowledge-base/role-models/README.md, điểm "sản phẩm nhìn thấy được phải xem bài thật")'); sys.exit(1)
folder = Path(match.group('folder').strip()).expanduser()
if not folder.is_absolute():
    folder = project / folder
needed = 10 if 'việc lớn' in note.lower() else 5
images = [item for item in folder.glob('*') if item.suffix.lower() in IMAGE_SUFFIXES] if folder.is_dir() else []
if len(images) < needed:
    print(f'Hình mẫu chưa đạt: thư mục mẫu chụp "{folder}" có {len(images)} ảnh, cần ít nhất {needed} ảnh chụp bài thật của hình mẫu'); sys.exit(1)
if not re.search(r'bằng chứng\s*[:：]\s*\S', note, re.IGNORECASE):
    print('Hình mẫu chưa đạt: ghi chú thiếu "bằng chứng: <kết quả đo được của chính sản phẩm được học, kèm nguồn và ngày đo>" '
          '(knowledge-base/role-models/README.md, điểm "Bằng chứng là kết quả của chính sản phẩm"); hình mẫu tự chọn mà chưa có số kiểm chứng được thì chưa tính là hình mẫu'); sys.exit(1)
print(f'Hình mẫu đạt: {len(images)} ảnh chụp bài thật của hình mẫu trong "{folder}"')
