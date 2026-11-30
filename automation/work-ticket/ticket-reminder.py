#!/usr/bin/env python3
"""Hook đầu mỗi lượt (UserPromptSubmit) cho MỌI AI có hook (Claude Code, Codex): nhắc luật phiếu việc và liệt kê phiếu đang mở
chưa đạt (quy trình phiếu việc, mã A10). Chỉ đọc, không chặn. Dùng chung một định dạng JSON mà cả hai ứng dụng nhận."""
import json, os, subprocess, sys
from pathlib import Path

WORK_TICKET_SCRIPT = Path(__file__).resolve().parent / 'work-ticket.py'
try:
    hook_input = json.load(sys.stdin)
except Exception:
    hook_input = {}
if str(hook_input.get('cwd', '')).startswith(os.path.expanduser('~/Documents/2-personal/notebook-bot')) or os.environ.get('TELEGRAM_STATE_DIR'):
    sys.exit(0)   # phiên bot Sổ nhớ: luật riêng, tiết kiệm token
open_tickets = subprocess.run([sys.executable, '-I', str(WORK_TICKET_SCRIPT), 'open-list'], capture_output=True, text=True).stdout.strip().splitlines()[:5]
context_text = (f'LUẬT PHIẾU VIỆC (bắt buộc với mọi AI dùng bộ não của David): việc nào cần tạo ra đầu ra thì AI mở phiếu việc trước khi làm bằng lệnh '
       f'`python3 -I {WORK_TICKET_SCRIPT} open <mã quy trình> <thư mục dự án>`. Mã quy trình tra trong cây quy trình `process-tree.md`; '
       f'việc chưa có quy trình riêng thì dùng mã ROOT của quy trình gốc. Lệnh tạo dự án video tự mở phiếu việc. '
       f'AI làm theo lệnh `next`, đọc trọn tệp mà lệnh đó chỉ, đánh dấu từng bước bằng lệnh `done`; '
       f'AI không báo hoàn thành khi lệnh `check` chưa đạt; video chỉ được giao bằng lệnh `ready-to-post.sh send`. '
       f'Câu hỏi nhanh, tra cứu và trao đổi thì không cần phiếu việc. '
       f'Yêu cầu nào của David khác quy trình hiện hành thì AI hỏi xác nhận hai lần trước khi đổi quy trình.')
if open_tickets:
    context_text += ' Phiếu đang mở chưa xong:\n' + '\n'.join(open_tickets)
print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': context_text}}, ensure_ascii=False))
