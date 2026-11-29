#!/bin/bash
# Mở một phiên Claude Code HIỆN TRONG APP CLAUDE (Remote Control) cho một việc theo lịch. Tài khoản nào đang đăng nhập cũng được.
# Dùng: bash run-schedule.sh <tên> ["YYYY-MM-DD HH:MM" giờ gốc khi chạy bù]   (lời giao ở assignment-prompts/<tên>.md, phần sau khung --- đầu file)
export PATH="$HOME/.bun/bin:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
ID="$1"; GOC="$(cd "$(dirname "$0")" && pwd)"; NAO="$(cd "$GOC/../.." && pwd)"; F="$GOC/assignment-prompts/$ID.md"
[ -f "$F" ] || { echo "Không có $F"; exit 1; }
LOI=$(awk 'c>=2{print} /^---$/{c++}' "$F"); [ -z "$LOI" ] && LOI=$(cat "$F")
TEN="Lịch · $ID · $(date +%d/%m)"
# Nạp gọn (khung đầu lời giao có "nap-gon: co"): bỏ mục lục bộ nhớ và kết nối claude.ai không dùng tới, đỡ ~3.000 token mỗi phiên. Claude in Chrome vẫn còn.
GON=""; awk 'NR==1&&/^---$/{f=1;next} f&&/^---$/{exit} f' "$F" | grep -q '^nap-gon: *co' && GON="CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 ENABLE_CLAUDEAI_MCP_SERVERS=false"
if [ -n "$2" ]; then # chạy bù: báo phiên giờ gốc để làm cho đúng ngày của lịch
  LOI="(Chạy bù: lịch gốc lúc $2, máy lỡ vì Mac ngủ hoặc mất mạng. \"Hôm nay\" trong lời giao là ngày ${2:0:10} của lịch gốc; tên file, tiêu đề tin theo ngày đó; vẫn đọc đủ dữ liệu tới bây giờ.)
$LOI"; TEN="Lịch · $ID · $(date -j -f %F "${2:0:10}" +%d/%m 2>/dev/null || date +%d/%m) (bù)"
fi
# Bộ não công ty (Veltrix): cho phiên lịch ghi được vào đó (mục 🏢 của tổng hợp tin).
THEM=""; [ -d "$HOME/Documents/bo-nao-veltrix" ] && THEM="--add-dir $HOME/Documents/bo-nao-veltrix"
# Đóng phiên lần trước của cùng việc nếu còn sót (bình thường notebook-bot/close-session.py đã đóng khi xong).
for s in $(screen -ls 2>/dev/null | awk -v t=".schedule-$ID" '$1 ~ t"$" {print $1}'); do screen -S "$s" -X quit; done
screen -dmS "schedule-$ID" -h 3000 bash -c "cd '$NAO' && for v in \$(env | grep -o '^CLAUDE[A-Z_]*'); do unset \$v; done; unset TELEGRAM_STATE_DIR ENABLE_TOOL_SEARCH ENABLE_CLAUDEAI_MCP_SERVERS CLAUDE_CODE_DISABLE_AUTO_MEMORY TELEGRAM_VIEC; exec env $GON claude $THEM --chrome --remote-control=\"\$1\" --permission-mode auto \"\$0\"" "$LOI" "$TEN"
echo "Đã mở phiên \"$TEN\" (xem trong app Claude)."
