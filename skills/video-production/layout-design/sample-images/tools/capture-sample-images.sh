#!/bin/zsh
# Chụp lại ảnh mẫu từng kiểu (layout-design/layout.md mục "Ảnh mẫu"): mẫu thử + người giả, khung dọc và ngang.
#   zsh capture-sample-images.sh [lọc]     — lọc: chỉ chụp kiểu có id chứa chữ này (ví dụ right-or-wrong). Thêm kiểu mới: thêm một dòng ở sample-scenes.mjs.
# Cần: node + npm, ffmpeg, python3 có Pillow (pip install pillow). Chạy được trên Mac, Linux, Windows qua WSL2.
set -e
TOOLS_DIR=${0:A:h}; OUTPUT_DIR=${TOOLS_DIR:h}; TEMPLATE_DIR=${TOOLS_DIR:h:h:h}/edit-video-by-style/assets/remotion-template
TEMPORARY_DIR=$(mktemp -d); trap 'rm -rf "$TEMPORARY_DIR"' EXIT
python3 "$TOOLS_DIR/fake-person.py" "$TEMPORARY_DIR"
node "$TOOLS_DIR/sample-scenes.mjs" > "$TEMPORARY_DIR/scenes.js"
DURATION=$(node -e "const sourceText=require('fs').readFileSync('$TEMPORARY_DIR/scenes.js','utf8');const scenes=JSON.parse(sourceText.match(/SCENES = (\[.*\]);/)[1]);console.log(Math.ceil(scenes[scenes.length-1].end+8))")
STILL_ARGUMENTS=$(node -e "const sourceText=require('fs').readFileSync('$TEMPORARY_DIR/scenes.js','utf8');const scenes=JSON.parse(sourceText.match(/SCENES = (\[.*\]);/)[1]);console.log(scenes.filter(scene=>scene.id.includes('${1:-}')).map(scene=>scene.id+'@'+(scene.start+3.6)).join(' '))")
for frame_shape in vertical horizontal; do
  WORK_DIR=$TEMPORARY_DIR/$frame_shape; mkdir -p $WORK_DIR/media; cp -RL "$TEMPLATE_DIR" $WORK_DIR/motion; mkdir -p $WORK_DIR/motion/public/images; cp $TEMPORARY_DIR/image1.jpg $TEMPORARY_DIR/image2.jpg $WORK_DIR/motion/public/images/
  if [ $frame_shape = vertical ]; then SIZE="width: 1080, height: 1920"; FACE_BOX='{centerX: 0.5, centerY: 0.36, width: 0.22, height: 0.15}'; SCALE=480:-1; else SIZE="width: 1920, height: 1080"; FACE_BOX='{centerX: 0.66, centerY: 0.36, width: 0.124, height: 0.26}'; SCALE=800:-1; fi
  ffmpeg -v error -y -loop 1 -i $TEMPORARY_DIR/person-$frame_shape.jpg -t $DURATION -r 30 -c:v libx264 -preset ultrafast -pix_fmt yuv420p $WORK_DIR/media/source-video.mp4
  echo "export default {fpsNumerator: 30, fpsDenominator: 1, $SIZE, duration: $DURATION, source: 'source-video.mp4', topic: 'Ảnh mẫu'};" > $WORK_DIR/motion/src/projects.js
  grep -v '^//PHUDE' $TEMPORARY_DIR/scenes.js > $WORK_DIR/motion/src/scenes.js
  node -e "const sourceText=require('fs').readFileSync('$TEMPORARY_DIR/scenes.js','utf8');const scenes=JSON.parse(sourceText.match(/SCENES = (\[.*\]);/)[1]);console.log('const faceBox = $FACE_BOX; export default {'+scenes.map(scene=>JSON.stringify(scene.id)+': faceBox').join(', ')+'};')" > $WORK_DIR/motion/src/faces.js
  python3 -I "$TEMPLATE_DIR/../../../modules/brand_profile.py" talking-video $WORK_DIR/motion/src/profile.json >/dev/null
  ( cd $WORK_DIR/motion && npm install --no-fund --no-audit >/dev/null 2>&1 && node preview-stills.mjs ${=STILL_ARGUMENTS} >/dev/null )
  for still in $WORK_DIR/checks/motion/*.png; do scene_id=${${still:t:r}%@*}; seconds=${${still:t:r}#*@}
    ffmpeg -v error -y -ss $seconds -i $WORK_DIR/media/source-video.mp4 -i $still -filter_complex "[0:v][1:v]overlay,scale=$SCALE" -frames:v 1 -q:v 6 "$OUTPUT_DIR/$scene_id-$frame_shape.jpg"; done
  echo "✓ $frame_shape: $(ls $WORK_DIR/checks/motion | wc -l | tr -d ' ') ảnh → $OUTPUT_DIR"
done
# phụ đề từ khoá to: chỉ ở phụ đề dọc ngắn (video dọc tối đa 90 s, không cảnh nào đè)
if [ -z "${1:-}" ] || [[ captions == *${1}* ]]; then
  MOTION_DIR=$TEMPORARY_DIR/vertical/motion; sed -i.bak 's/duration: [0-9]*/duration: 60/' $MOTION_DIR/src/projects.js; sed -i.bak 's/^export const SCENES = .*/export const SCENES = [];/' $MOTION_DIR/src/scenes.js
  echo "export default [{start: 30, end: 34, text: 'bản nháp rẻ hơn khoảng 5 lần mà vẫn giữ chuyển động', highlights: ['^5 lần', '+giữ']}];" > $MOTION_DIR/src/captions.js
  ( cd $MOTION_DIR && node preview-stills.mjs captions@31.5 >/dev/null )
  ffmpeg -v error -y -ss 31.5 -i $TEMPORARY_DIR/vertical/media/source-video.mp4 -i $TEMPORARY_DIR/vertical/checks/motion/captions@31.5.png -filter_complex "[0:v][1:v]overlay,scale=480:-1" -frames:v 1 -q:v 6 "$OUTPUT_DIR/captions-large-keyword-vertical.jpg"
  echo "✓ phụ đề từ khoá to"
fi
