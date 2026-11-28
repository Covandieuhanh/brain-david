#!/bin/zsh
# Đặt lớp phủ tránh mặt người nói: face-position.sh <dự án>
# Dò mặt (detect-faces.sh: Vision trên Mac) 2 khung/giây trên bản sạch source-video.mp4 → checks/faces/faces.json (chỉ dò lại khi video đổi),
# rồi face-position.py đọc scenes.js → motion/src/position.js (vị trí + cỡ từng cảnh) + checks/faces/placement.md.
# Chạy lại face-position.py mỗi khi sửa mốc cảnh trong scenes.js (không cần dò lại mặt).
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL=${0:A:h:h}
P=${1:?thiếu thư mục dự án}
O="$P/checks/faces"; mkdir -p "$O"
V="$P/media/source-video.mp4"
BIN="$SKILL/scripts/detect-faces.sh"   # Vision trên Mac, YuNet + MediaPipe ở máy khác (cùng định dạng)
if [ ! -f "$O/faces.json" ] || [ "$V" -nt "$O/faces.json" ]; then
  rm -rf "${O:?}/f"; mkdir -p "$O/f"
  ffmpeg -v error -y -i "$V" -vf "fps=2,scale=360:-2" -q:v 5 "$O/f/f_%05d.jpg"
  zsh "$BIN" "$O/f" "$O/faces.json"
  rm -rf "${O:?}/f"
fi
python3 -I "$SKILL/scripts/emphasis-position.py" "$P"     # điểm nhấn trên người → motion/src/faces.js (cả khung ngang)
python3 -I "$SKILL/scripts/face-position.py" "$P"
