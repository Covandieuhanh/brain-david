#!/bin/zsh
# Chụp thử podcast (trước khi render): stills-podcast.sh <dự án> <id>@<giây> ... → checks/stills.jpg
# Mỗi mốc: sân khấu nền (background@giây) + cảnh (id@giây, bỏ qua nếu id = background) + phụ đề (captions@giây) + khung an toàn.
set -e
export PATH=/opt/homebrew/bin:$PATH
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
SKILL_DIR=${0:A:h:h:h}/edit-video-by-style   # cùng bộ video-production
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"; shift
MOTION_CHECKS_DIR="$PROJECT_DIR/checks/motion"; SAFE_AREA="$PROJECT_DIR/media/safe-area.png"
[ -f "$SAFE_AREA" ] || python3 "$SKILL_DIR/scripts/safe-zone.py" "$PROJECT_DIR" >/dev/null
STILL_ARGUMENTS=()
for still in "$@"; do
  still_time=${still##*@}; id=${still%@*}
  STILL_ARGUMENTS+=("background@$still_time" "captions@$still_time"); [ "$id" != background ] && STILL_ARGUMENTS+=("$still")
done
( cd "$PROJECT_DIR/motion" && node preview-stills.mjs "${STILL_ARGUMENTS[@]}" >/dev/null )
TEMPORARY_DIR="$PROJECT_DIR/checks/stills-temporary"; rm -rf "${TEMPORARY_DIR:?}"; mkdir -p "$TEMPORARY_DIR"; i=0
CELL_WIDTH=270; MAX_COLUMNS=7; grep -q "width: 1920" "$PROJECT_DIR/motion/src/projects.js" && { CELL_WIDTH=640; MAX_COLUMNS=3; }   # khung ngang: ảnh to hơn
for still in "$@"; do
  still_time=${still##*@}; id=${still%@*}
  INPUTS=(-i "$MOTION_CHECKS_DIR/background@$still_time.png"); FILTER="[0:v]null[layer0]"; input_index=1; previous_layer=layer0
  for layer_file in "$MOTION_CHECKS_DIR/$id@$still_time.png" "$MOTION_CHECKS_DIR/captions@$still_time.png" "$SAFE_AREA"; do
    [ "$id" = background ] && [ "$layer_file" = "$MOTION_CHECKS_DIR/background@$still_time.png" ] && continue
    [ -f "$layer_file" ] || continue
    INPUTS+=(-i "$layer_file"); FILTER="$FILTER;[$previous_layer][$input_index:v]overlay[layer$input_index]"; previous_layer=layer$input_index; input_index=$((input_index+1))
  done
  ffmpeg -v error -y "${INPUTS[@]}" -filter_complex "$FILTER;[$previous_layer]scale=$CELL_WIDTH:-2" -frames:v 1 "$TEMPORARY_DIR/cell-$(printf %03d $i).jpg"
  i=$((i+1))
done
COLUMN_COUNT=$(( i < MAX_COLUMNS ? i : MAX_COLUMNS )); ROW_COUNT=$(( (i + COLUMN_COUNT - 1) / COLUMN_COUNT ))
ffmpeg -v error -y -pattern_type glob -i "$TEMPORARY_DIR/cell-*.jpg" -vf "tile=${COLUMN_COUNT}x${ROW_COUNT}:padding=6:color=white" "$PROJECT_DIR/checks/stills.jpg"
echo "$PROJECT_DIR/checks/stills.jpg ($i khung)"
