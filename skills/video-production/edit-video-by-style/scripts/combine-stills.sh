#!/bin/zsh
# Ghép các khung chụp từ preview-stills.mjs (checks/motion/<id>@<giây>.png) lên đúng khung video gốc + khung an toàn
# → checks/stills.jpg để Claude xem một lượt. Dùng: combine-stills.sh <dự án>
set -e
export PATH=/opt/homebrew/bin:$PATH
P=${1:?}; C="$P/checks/motion"; G="$P/media/safe-area.png"
SRC=$(ls "$P"/media/source-video.* | head -1)
SW=270; MAXC=7
[ -f "$P/media/background-horizontal.mp4" ] && { SRC="$P/media/background-horizontal.mp4"; SW=640; MAXC=3; }   # pillar: nền ngang đã ghép (column-background.py)
D="$P/checks/stills-temporary"; rm -rf "${D:?}"; mkdir -p "$D"
i=0
for f in $(ls "$C"/*@*.png | grep -v '/captions@' | sort -t@ -k2 -n); do
  t=${f##*@}; t=${t%.png}
  # Có ảnh phụ đề cùng mốc (node preview-stills.mjs captions@<giây>) → đè lên cảnh trước khi ghép
  if [ -f "$C/captions@$t.png" ]; then ffmpeg -v error -y -i "$f" -i "$C/captions@$t.png" -filter_complex overlay -update 1 "$D/_m.png"; f="$D/_m.png"; fi
  if [ -f "$G" ]; then ffmpeg -v error -y -ss $t -i "$SRC" -i "$f" -i "$G" -filter_complex "[0:v:0][1:v]overlay[a];[a][2:v]overlay,scale=$SW:-2" -frames:v 1 "$D/c$(printf %03d $i).jpg"
  else ffmpeg -v error -y -ss $t -i "$SRC" -i "$f" -filter_complex "[0:v:0][1:v]overlay,scale=$SW:-2" -frames:v 1 "$D/c$(printf %03d $i).jpg"; fi
  i=$((i+1))
done
COLS=$(( i < MAXC ? i : MAXC )); ROWS=$(( (i + COLS - 1) / COLS ))
ffmpeg -v error -y -pattern_type glob -i "$D/c*.jpg" -vf "tile=${COLS}x${ROWS}:padding=6:color=white" "$P/checks/stills.jpg"
echo "$P/checks/stills.jpg ($i khung)"
