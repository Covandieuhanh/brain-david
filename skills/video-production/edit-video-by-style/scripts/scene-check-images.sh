#!/bin/bash
# ẢNH KIỂM TỪNG CẢNH: scene-check-images.sh <dự án> [ảnh ra]
# Chụp mỗi cảnh trong scenes.js ở (end − 0,8 s) — lúc mọi chữ đã hiện — ghép lên đúng khung video gốc, xếp lưới 3 cột (640 px mỗi ô).
# Dùng để soát bằng mắt trước khi render: không che ai, chữ đọc được, không đè phụ đề. Mặc định ra <dự án>/checks/scene-grid.jpg
PROJECT_DIR=$(cd "$1" && pwd); OUTPUT=${2:-$PROJECT_DIR/checks/scene-grid.jpg}
cd "$PROJECT_DIR/motion" || exit 1
STILL_ARGUMENTS=$(node --input-type=module -e "const scenesModule=await import('./src/scenes.js');console.log(scenesModule.SCENES.map(scene=>scene.id+'@'+(scene.end-0.8).toFixed(2)).join(' '))" 2>/dev/null)
[ -z "$STILL_ARGUMENTS" ] && { echo "scenes.js chưa có cảnh"; exit 1; }
rm -f "$PROJECT_DIR"/checks/motion/*.png
node preview-stills.mjs $STILL_ARGUMENTS > /dev/null 2>&1
TEMPORARY_DIR=$(mktemp -d); i=0
for still_argument in $STILL_ARGUMENTS; do still_time=${still_argument#*@}
  ffmpeg -v error -y -ss "$still_time" -i "$PROJECT_DIR/media/source-video.mp4" -i "$PROJECT_DIR/checks/motion/$still_argument.png" \
    -filter_complex "[0][1]overlay,scale=640:-2" -frames:v 1 "$TEMPORARY_DIR/cell-$(printf %03d $i).jpg"; i=$((i+1)); done
while [ $((i % 3)) -ne 0 ]; do cp "$TEMPORARY_DIR/cell-000.jpg" "$TEMPORARY_DIR/cell-$(printf %03d $i).jpg"; i=$((i+1)); done
ffmpeg -v error -y -pattern_type glob -i "$TEMPORARY_DIR/cell-*.jpg" -filter_complex "tile=3x$((i/3))" -frames:v 1 "$OUTPUT" && echo "$OUTPUT ($i ô)"
rm -rf "$TEMPORARY_DIR"
