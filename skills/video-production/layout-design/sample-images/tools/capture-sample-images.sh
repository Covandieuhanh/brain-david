#!/bin/zsh
# Chụp lại ảnh mẫu từng kiểu (layout-design/layout.md mục "Ảnh mẫu"): mẫu thử + người giả, khung dọc và ngang.
#   zsh capture-sample-images.sh [lọc]     — lọc: chỉ chụp kiểu có id chứa chữ này (ví dụ right-or-wrong). Thêm kiểu mới: thêm một dòng ở sample-scenes.mjs.
# Cần: node + npm, ffmpeg, python3 có Pillow (pip install pillow). Chạy được trên Mac, Linux, Windows qua WSL2.
set -e
HERE=${0:A:h}; OUT=${HERE:h}; KHUON=${HERE:h:h:h}/edit-video-by-style/assets/remotion-template
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 "$HERE/fake-person.py" "$T"
node "$HERE/sample-scenes.mjs" > "$T/scenes.js"
DUR=$(node -e "const s=require('fs').readFileSync('$T/scenes.js','utf8');const a=JSON.parse(s.match(/SCENES = (\[.*\]);/)[1]);console.log(Math.ceil(a[a.length-1].end+8))")
ARGS=$(node -e "const s=require('fs').readFileSync('$T/scenes.js','utf8');const a=JSON.parse(s.match(/SCENES = (\[.*\]);/)[1]);console.log(a.filter(x=>x.id.includes('${1:-}')).map(x=>x.id+'@'+(x.start+3.6)).join(' '))")
for o in vertical horizontal; do
  D=$T/$o; mkdir -p $D/media; cp -RL "$KHUON" $D/motion; mkdir -p $D/motion/public/images; cp $T/image1.jpg $T/image2.jpg $D/motion/public/images/
  if [ $o = vertical ]; then WH="width: 1080, height: 1920"; M='{cx: 0.5, cy: 0.36, w: 0.22, h: 0.15}'; SC=480:-1; else WH="width: 1920, height: 1080"; M='{cx: 0.66, cy: 0.36, w: 0.124, h: 0.26}'; SC=800:-1; fi
  ffmpeg -v error -y -loop 1 -i $T/person-$o.jpg -t $DUR -r 30 -c:v libx264 -preset ultrafast -pix_fmt yuv420p $D/media/source-video.mp4
  echo "export default {fpsNum: 30, fpsDen: 1, $WH, duration: $DUR, source: 'source-video.mp4', topic: 'Ảnh mẫu'};" > $D/motion/src/projects.js
  grep -v '^//PHUDE' $T/scenes.js > $D/motion/src/scenes.js
  node -e "const s=require('fs').readFileSync('$T/scenes.js','utf8');const a=JSON.parse(s.match(/SCENES = (\[.*\]);/)[1]);console.log('const m = $M; export default {'+a.map(x=>JSON.stringify(x.id)+': m').join(', ')+'};')" > $D/motion/src/faces.js
  python3 -I "$KHUON/../../../modules/brand_profile.py" talking-video $D/motion/src/profile.json >/dev/null
  ( cd $D/motion && npm install --no-fund --no-audit >/dev/null 2>&1 && node preview-stills.mjs ${=ARGS} >/dev/null )
  for f in $D/checks/motion/*.png; do n=${${f:t:r}%@*}; t=${${f:t:r}#*@}
    ffmpeg -v error -y -ss $t -i $D/media/source-video.mp4 -i $f -filter_complex "[0:v][1:v]overlay,scale=$SC" -frames:v 1 -q:v 6 "$OUT/$n-$o.jpg"; done
  echo "✓ $o: $(ls $D/checks/motion | wc -l | tr -d ' ') ảnh → $OUT"
done
# phụ đề từ khoá to: chỉ ở phụ đề dọc ngắn (video dọc ≤ 90 s, không cảnh nào đè)
if [ -z "${1:-}" ] || [[ captions == *${1}* ]]; then
  D=$T/vertical/motion; sed -i.bak 's/duration: [0-9]*/duration: 60/' $D/src/projects.js; sed -i.bak 's/^export const SCENES = .*/export const SCENES = [];/' $D/src/scenes.js
  echo "export default [{start: 30, end: 34, text: 'bản nháp rẻ hơn khoảng 5 lần mà vẫn giữ chuyển động', hl: ['^5 lần', '+giữ']}];" > $D/src/captions.js
  ( cd $D && node preview-stills.mjs captions@31.5 >/dev/null )
  ffmpeg -v error -y -ss 31.5 -i $T/vertical/media/source-video.mp4 -i $T/vertical/checks/motion/captions@31.5.png -filter_complex "[0:v][1:v]overlay,scale=480:-1" -frames:v 1 -q:v 6 "$OUT/captions-large-keyword-vertical.jpg"
  echo "✓ phụ đề từ khoá to"
fi
