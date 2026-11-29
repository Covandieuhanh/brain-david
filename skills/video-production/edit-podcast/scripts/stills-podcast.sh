#!/bin/zsh
# Chụp thử podcast (trước khi render): stills-podcast.sh <dự án> <id>@<giây> ... → checks/stills.jpg
# Mỗi mốc: sân khấu nền (nen@giây) + cảnh (id@giây, bỏ qua nếu id = nen) + phụ đề (captions@giây) + khung an toàn.
set -e
export PATH=/opt/homebrew/bin:$PATH
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
BASE=${0:A:h:h:h}/edit-video-by-style   # cùng bộ video-production
P=${1:?}; shift
C="$P/checks/motion"; G="$P/media/safe-area.png"
[ -f "$G" ] || python3 "$BASE/scripts/safe-zone.py" "$P" >/dev/null
ARGS=()
for a in "$@"; do
  t=${a##*@}; id=${a%@*}
  ARGS+=("nen@$t" "captions@$t"); [ "$id" != nen ] && ARGS+=("$a")
done
( cd "$P/motion" && node preview-stills.mjs "${ARGS[@]}" >/dev/null )
D="$P/checks/stills-temporary"; rm -rf "${D:?}"; mkdir -p "$D"; i=0
SW=270; MAXC=7; grep -q "width: 1920" "$P/motion/src/projects.js" && { SW=640; MAXC=3; }   # khung ngang: ảnh to hơn
for a in "$@"; do
  t=${a##*@}; id=${a%@*}
  IN=(-i "$C/background@$t.png"); FL="[0:v]null[b0]"; k=1; prev=b0
  for f in "$C/$id@$t.png" "$C/captions@$t.png" "$G"; do
    [ "$id" = nen ] && [ "$f" = "$C/background@$t.png" ] && continue
    [ -f "$f" ] || continue
    IN+=(-i "$f"); FL="$FL;[$prev][$k:v]overlay[b$k]"; prev=b$k; k=$((k+1))
  done
  ffmpeg -v error -y "${IN[@]}" -filter_complex "$FL;[$prev]scale=$SW:-2" -frames:v 1 "$D/c$(printf %03d $i).jpg"
  i=$((i+1))
done
COLS=$(( i < MAXC ? i : MAXC )); ROWS=$(( (i + COLS - 1) / COLS ))
ffmpeg -v error -y -pattern_type glob -i "$D/c*.jpg" -vf "tile=${COLS}x${ROWS}:padding=6:color=white" "$P/checks/stills.jpg"
echo "$P/checks/stills.jpg ($i khung)"
