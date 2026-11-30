# Dùng chung cho các lệnh tạo dự án (create-project.sh, create-podcast.sh, create-highlights.sh; create-video.sh gọi hai lệnh đầu) — quy trình phiếu việc (mã A10).
# Nạp bằng: source "<repo>/automation/work-ticket/shared.sh"
PV_PY="${${(%):-%x}:A:h}/work-ticket.py"   # zsh: đường dẫn của chính file được nạp
# pv_trong <dự án>: thư mục chưa có hoặc chỉ có phiếu việc vừa mở thì trả 0 (được tạo dự án)
pv_trong() { [ ! -e "$1" ] && return 0
  [ -z "$(cd "$1" && find . -mindepth 1 -not -path './checks' -not -path './checks/work-ticket*' | head -1)" ]; }
# pv_mo <mã quy trình> <dự án>: dự án chưa có phiếu thì mở phiếu của quy trình; mở không được thì báo lỗi và trả mã khác 0 (không có dự án thiếu phiếu)
pv_mo() { if [ ! -f "$2/checks/work-ticket.json" ]; then
    python3 -I "$PV_PY" open "$1" "$2" >/dev/null || { echo "⛔ không mở được phiếu việc quy trình $1 cho $2: chạy tay python3 -I $PV_PY open $1 \"$2\" để xem lỗi"; return 1; }
  fi
  echo "Phiếu việc: python3 -I $PV_PY next \"$2\""; }
