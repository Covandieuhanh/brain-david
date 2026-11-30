#!/bin/zsh
# Ghép các khung chụp từ preview-stills.mjs (checks/motion/<id>@<giây>.png) lên đúng khung video gốc + khung an toàn
# → checks/stills.jpg để Claude xem một lượt. Dùng: combine-stills.sh <dự án>
set -e
export PATH=/opt/homebrew/bin:$PATH
PROJECT_DIR=${1:?}; STILLS_DIR="$PROJECT_DIR/checks/motion"; SAFE_AREA="$PROJECT_DIR/media/safe-area.png"
SOURCE=$(ls "$PROJECT_DIR"/media/source-video.* | head -1)
CELL_WIDTH=270; MAX_COLUMNS=7
[ -f "$PROJECT_DIR/media/background-horizontal.mp4" ] && { SOURCE="$PROJECT_DIR/media/background-horizontal.mp4"; CELL_WIDTH=640; MAX_COLUMNS=3; }   # pillar: nền ngang đã ghép (column-background.py)
TEMPORARY_DIR="$PROJECT_DIR/checks/stills-temporary"; rm -rf "${TEMPORARY_DIR:?}"; mkdir -p "$TEMPORARY_DIR"
i=0
for still in $(ls "$STILLS_DIR"/*@*.png | grep -v '/captions@' | sort -t@ -k2 -n); do
  still_time=${still##*@}; still_time=${still_time%.png}
  # Có ảnh phụ đề cùng mốc (node preview-stills.mjs captions@<giây>) → đè lên cảnh trước khi ghép
  if [ -f "$STILLS_DIR/captions@$still_time.png" ]; then ffmpeg -v error -y -i "$still" -i "$STILLS_DIR/captions@$still_time.png" -filter_complex overlay -update 1 "$TEMPORARY_DIR/merged.png"; still="$TEMPORARY_DIR/merged.png"; fi
  if [ -f "$SAFE_AREA" ]; then ffmpeg -v error -y -ss $still_time -i "$SOURCE" -i "$still" -i "$SAFE_AREA" -filter_complex "[0:v:0][1:v]overlay[a];[a][2:v]overlay,scale=$CELL_WIDTH:-2" -frames:v 1 "$TEMPORARY_DIR/cell-$(printf %03d $i).jpg"
  else ffmpeg -v error -y -ss $still_time -i "$SOURCE" -i "$still" -filter_complex "[0:v:0][1:v]overlay,scale=$CELL_WIDTH:-2" -frames:v 1 "$TEMPORARY_DIR/cell-$(printf %03d $i).jpg"; fi
  i=$((i+1))
done
COLUMN_COUNT=$(( i < MAX_COLUMNS ? i : MAX_COLUMNS )); ROW_COUNT=$(( (i + COLUMN_COUNT - 1) / COLUMN_COUNT ))
ffmpeg -v error -y -pattern_type glob -i "$TEMPORARY_DIR/cell-*.jpg" -vf "tile=${COLUMN_COUNT}x${ROW_COUNT}:padding=6:color=white" "$PROJECT_DIR/checks/stills.jpg"
echo "$PROJECT_DIR/checks/stills.jpg ($i khung)"
