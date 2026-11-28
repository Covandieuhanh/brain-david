# Dùng chung cho các lệnh tạo dự án (tao-du-an.sh, tao-podcast.sh, tao-dung-ghep.sh, tao-doan-noi-bat.sh) — lá A10.
# Nạp bằng: source "<repo>/tu-dong-hoa/phieu-viec/dung-chung.sh"
PV_PY="${${(%):-%x}:A:h}/phieu-viec.py"   # zsh: đường dẫn của chính file được nạp
# pv_trong <dự án>: thư mục chưa có hoặc chỉ có phiếu việc vừa mở thì trả 0 (được tạo dự án)
pv_trong() { [ ! -e "$1" ] && return 0
  [ -z "$(cd "$1" && find . -mindepth 1 -not -path './kiem-tra' -not -path './kiem-tra/phieu-viec*' | head -1)" ]; }
# pv_mo <lá> <dự án>: dự án chưa có phiếu thì mở phiếu của lá (PHIEU_LA ghi đè lá mặc định), in lệnh xem bước kế tiếp
pv_mo() { [ -f "$2/kiem-tra/phieu-viec.json" ] || python3 -I "$PV_PY" mo "${PHIEU_LA:-$1}" "$2" >/dev/null || return 0
  echo "Phiếu việc: python3 -I $PV_PY tiep \"$2\""; }
