#!/bin/bash
# Mở một phiên Claude Code HIỆN TRONG APP CLAUDE (Remote Control) cho một việc theo lịch. Tài khoản nào đang đăng nhập cũng được.
# Dùng: bash run-schedule.sh <tên> ["YYYY-MM-DD HH:MM" giờ gốc khi chạy bù]   (lời giao ở assignment-prompts/<tên>.md, phần sau khung --- đầu file)
export PATH="$HOME/.bun/bin:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
ID="$1"; SCRIPT_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$SCRIPT_DIRECTORY/../.." && pwd)"; PROMPT_FILE="$SCRIPT_DIRECTORY/assignment-prompts/$ID.md"
[ -f "$PROMPT_FILE" ] || { echo "Không có $PROMPT_FILE"; exit 1; }
PROMPT=$(awk 'count>=2{print} /^---$/{count++}' "$PROMPT_FILE"); [ -z "$PROMPT" ] && PROMPT=$(cat "$PROMPT_FILE")
SESSION_TITLE="Lịch · $ID · $(date +%d/%m)"
# Nạp gọn (khung đầu lời giao có "compact-load: yes"): bỏ mục lục bộ nhớ và kết nối claude.ai không dùng tới, đỡ khoảng 3.000 token mỗi phiên. Claude in Chrome vẫn còn.
COMPACT_ENVIRONMENT=""; awk 'NR==1&&/^---$/{inside=1;next} inside&&/^---$/{exit} inside' "$PROMPT_FILE" | grep -q '^compact-load: *yes' && COMPACT_ENVIRONMENT="CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 ENABLE_CLAUDEAI_MCP_SERVERS=false"
if [ -n "$2" ]; then # chạy bù: báo phiên giờ gốc để làm cho đúng ngày của lịch
  PROMPT="(Chạy bù: lịch gốc lúc $2, máy lỡ vì Mac ngủ hoặc mất mạng. \"Hôm nay\" trong lời giao là ngày ${2:0:10} của lịch gốc; tên file, tiêu đề tin theo ngày đó; vẫn đọc đủ dữ liệu tới bây giờ.)
$PROMPT"; SESSION_TITLE="Lịch · $ID · $(date -j -f %F "${2:0:10}" +%d/%m 2>/dev/null || date +%d/%m) (bù)"
fi
# Bộ não công ty (Veltrix): cho phiên lịch ghi được vào đó (mục 🏢 của tổng hợp tin).
EXTRA_DIRECTORY_FLAG=""; [ -d "$HOME/Documents/brain-veltrix" ] && EXTRA_DIRECTORY_FLAG="--add-dir $HOME/Documents/brain-veltrix"
# Đóng phiên lần trước của cùng việc nếu còn sót (bình thường notebook-bot/close-session.py đã đóng khi xong).
for session in $(screen -ls 2>/dev/null | awk -v t=".schedule-$ID" '$1 ~ t"$" {print $1}'); do pkill -TERM -P "$(pgrep -P "${session%%.*}" | head -1)" 2>/dev/null; sleep 10; screen -S "$session" -X quit 2>/dev/null; done
screen -dmS "schedule-$ID" -h 3000 bash -c "cd '$REPO' && for variable in \$(env | grep -o '^CLAUDE[A-Z_]*'); do unset \$variable; done; unset TELEGRAM_STATE_DIR ENABLE_TOOL_SEARCH ENABLE_CLAUDEAI_MCP_SERVERS CLAUDE_CODE_DISABLE_AUTO_MEMORY TELEGRAM_TASK_SESSION; exec env $COMPACT_ENVIRONMENT claude $EXTRA_DIRECTORY_FLAG --chrome --remote-control=\"\$1\" --permission-mode auto \"\$0\"" "$PROMPT" "$SESSION_TITLE"
echo "Đã mở phiên \"$SESSION_TITLE\" (xem trong app Claude)."
