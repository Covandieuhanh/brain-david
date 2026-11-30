# Dùng chung cho các lệnh tạo dự án (create-project.sh, create-podcast.sh, create-highlights.sh; create-video.sh gọi hai lệnh đầu) — quy trình phiếu việc (mã A10).
# Nạp bằng: source "<repo>/automation/work-ticket/shared.sh"
WORK_TICKET_SCRIPT="${${(%):-%x}:A:h}/work-ticket.py"   # zsh: đường dẫn của chính file được nạp
# project_directory_is_empty <dự án>: thư mục chưa có hoặc chỉ có phiếu việc vừa mở thì trả 0 (được tạo dự án)
project_directory_is_empty() { [ ! -e "$1" ] && return 0
  [ -z "$(cd "$1" && find . -mindepth 1 -not -path './checks' -not -path './checks/work-ticket*' | head -1)" ]; }
# open_work_ticket <mã quy trình> <dự án>: dự án chưa có phiếu thì mở phiếu của quy trình; mở không được thì báo lỗi và trả mã khác 0 (không có dự án thiếu phiếu)
open_work_ticket() { if [ ! -f "$2/checks/work-ticket.json" ]; then
    python3 -I "$WORK_TICKET_SCRIPT" open "$1" "$2" >/dev/null || { echo "⛔ không mở được phiếu việc quy trình $1 cho $2: chạy tay python3 -I $WORK_TICKET_SCRIPT open $1 \"$2\" để xem lỗi"; return 1; }
  fi
  echo "Phiếu việc: python3 -I $WORK_TICKET_SCRIPT next \"$2\""; }
