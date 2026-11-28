# Dùng chung cho các lệnh tạo dự án (tao-du-an.sh, tao-podcast.sh, tao-dung-ghep.sh, tao-doan-noi-bat.sh) — lá A10.
# Nạp bằng: source "<repo>/tu-dong-hoa/phieu-viec/dung-chung.sh"
PV_PY="${${(%):-%x}:A:h}/phieu-viec.py"   # zsh: đường dẫn của chính file được nạp
# pv_trong <dự án>: thư mục chưa có hoặc chỉ có phiếu việc vừa mở thì trả 0 (được tạo dự án)
pv_trong() { [ ! -e "$1" ] && return 0
  [ -z "$(cd "$1" && find . -mindepth 1 -not -path './kiem-tra' -not -path './kiem-tra/phieu-viec*' | head -1)" ]; }
# pv_mo <lá> <dự án>: dự án chưa có phiếu thì mở phiếu của lá; mở không được thì báo lỗi và trả mã khác 0 (không có dự án thiếu phiếu)
pv_mo() { if [ ! -f "$2/kiem-tra/phieu-viec.json" ]; then
    python3 -I "$PV_PY" mo "$1" "$2" >/dev/null || { echo "⛔ không mở được phiếu việc lá $1 cho $2: chạy tay python3 -I $PV_PY mo $1 \"$2\" để xem lỗi"; return 1; }
  fi
  echo "Phiếu việc: python3 -I $PV_PY tiep \"$2\""; }
