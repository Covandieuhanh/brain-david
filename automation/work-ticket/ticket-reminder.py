#!/usr/bin/env python3
"""Hook đầu mỗi lượt (UserPromptSubmit) cho MỌI AI có hook (Claude Code, Codex): nhắc luật phiếu việc và liệt kê phiếu đang mở
chưa đạt (lá A10). Chỉ đọc, không chặn. Dùng chung một định dạng JSON mà cả hai ứng dụng nhận."""
import json, os, subprocess, sys
from pathlib import Path

PV = Path(__file__).resolve().parent / 'work-ticket.py'
try:
    vao = json.load(sys.stdin)
except Exception:
    vao = {}
if str(vao.get('cwd', '')).startswith(os.path.expanduser('~/Documents/2-personal/notebook-bot')) or os.environ.get('TELEGRAM_STATE_DIR'):
    sys.exit(0)   # phiên bot Sổ nhớ: luật riêng, tiết kiệm token
mo = subprocess.run([sys.executable, '-I', str(PV), 'open-list'], capture_output=True, text=True).stdout.strip().splitlines()[:5]
chu = (f'LUẬT PHIẾU VIỆC (bắt buộc với mọi AI dùng bộ não David): việc cần đầu ra thì mở phiếu trước khi làm '
       f'`python3 -I {PV} open <lá> <thư mục dự án>` (lá tra ở process-tree.md; chưa có danh sách bước riêng thì lá ROOT; lệnh tạo dự án video tự mở phiếu). '
       f'Làm theo `next`, đọc trọn file nó chỉ, đánh dấu từng bước bằng `done`; không báo xong khi `check` chưa đạt; giao video chỉ qua ready-to-post.sh send. '
       f'Câu hỏi nhanh, tra cứu, trao đổi: không cần phiếu.')
if mo:
    chu += ' Phiếu đang mở chưa xong:\n' + '\n'.join(mo)
print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': chu}}, ensure_ascii=False))
