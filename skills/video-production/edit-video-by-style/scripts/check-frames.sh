#!/bin/zsh
# Tờ kiểm tra: check-frames.sh <dự án> <video> <giây> <giây> ...
# Cắt khung ở các mốc, phủ khung an toàn lên, ghép thành <dự án>/checks/contact-sheet.jpg để Claude xem.
set -e
export PATH=/opt/homebrew/bin:$PATH
PROJECT_DIR=${1:?}; VIDEO=${2:?}; shift 2
SAFE_AREA="$PROJECT_DIR/media/safe-area.png"
TEMPORARY_DIR="$PROJECT_DIR/checks/sheet-temporary"; rm -rf "${TEMPORARY_DIR:?}"; mkdir -p "$TEMPORARY_DIR"
i=0
for check_time in "$@"; do
  if [ -f "$SAFE_AREA" ]; then ffmpeg -v error -y -ss $check_time -i "$VIDEO" -i "$SAFE_AREA" -filter_complex "[0:v:0][1:v]overlay,scale=240:-2" -frames:v 1 "$TEMPORARY_DIR/frame-$(printf %03d $i).jpg"
  else ffmpeg -v error -y -ss $check_time -i "$VIDEO" -map 0:v:0 -vf scale=240:-2 -frames:v 1 "$TEMPORARY_DIR/frame-$(printf %03d $i).jpg"; fi
  i=$((i+1))
done
COLUMN_COUNT=$(( i < 8 ? i : 8 )); ROW_COUNT=$(( (i + COLUMN_COUNT - 1) / COLUMN_COUNT ))
ffmpeg -v error -y -pattern_type glob -i "$TEMPORARY_DIR/frame-*.jpg" -vf "tile=${COLUMN_COUNT}x${ROW_COUNT}:padding=4:color=white" "$PROJECT_DIR/checks/contact-sheet.jpg"
echo "$PROJECT_DIR/checks/contact-sheet.jpg ($i khung)"
