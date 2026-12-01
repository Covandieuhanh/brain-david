#!/bin/zsh
# Đặt lớp phủ tránh mặt người nói: face-position.sh <dự án>
# Dò mặt (detect-faces.sh: Vision trên Mac) 2 khung/giây trên bản sạch source-video.mp4 → checks/faces/faces.json (chỉ dò lại khi video đổi),
# rồi face-position.py đọc scenes.js → motion/src/position.js (vị trí + cỡ từng cảnh) + checks/faces/placement.md.
# Chạy lại face-position.py mỗi khi sửa mốc cảnh trong scenes.js (không cần dò lại mặt).
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL_DIR=${0:A:h:h}
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"
FACES_DIR="$PROJECT_DIR/checks/faces"; mkdir -p "$FACES_DIR"
VIDEO="$PROJECT_DIR/media/source-video.mp4"
DETECTOR="$SKILL_DIR/scripts/detect-faces.sh"   # Vision trên Mac, YuNet + MediaPipe ở máy khác (cùng định dạng)
if [ ! -f "$FACES_DIR/faces.json" ] || [ "$VIDEO" -nt "$FACES_DIR/faces.json" ]; then
  rm -rf "${FACES_DIR:?}/frames"; mkdir -p "$FACES_DIR/frames"
  ffmpeg -v error -y -i "$VIDEO" -vf "fps=2,scale=360:-2" -q:v 5 "$FACES_DIR/frames/frame-%05d.jpg"
  zsh "$DETECTOR" "$FACES_DIR/frames" "$FACES_DIR/faces.json"
  rm -rf "${FACES_DIR:?}/frames"
fi
python3 -I "$SKILL_DIR/scripts/emphasis-position.py" "$PROJECT_DIR"     # điểm nhấn trên người → motion/src/faces.js (cả khung ngang)
python3 -I "$SKILL_DIR/scripts/face-position.py" "$PROJECT_DIR"
