#!/bin/zsh
# MÁY NÀY DỰNG RA GIỐNG MAC CHÍNH CHƯA? — chạy sau install-video-tools.sh, và mỗi khi đổi phiên bản công cụ.
#   zsh check-device.sh                  so công cụ với versions.env + dựng thử bộ thử máy, so với bản chuẩn của Mac
#   zsh check-device.sh --create-standard <video> [giây bắt đầu]   (CHỈ MAC CHÍNH) cắt 20 s, dựng bằng Mac, lưu làm bản chuẩn
# Bộ thử máy nằm trên Drive: videos/_tests-and-samples/machine-test-set/ (video gốc không lên GitHub). Chỉ định chỗ khác: MACHINE_TEST_SET=<thư mục>.
# Dựng thử bằng đúng script của skill: create-project.sh → analyze-video.sh (Whisper) → detect-faces.sh → preview-stills.mjs + render-layers.mjs (Remotion).
# Dự án thử ở ~/Movies/videos/machine-test-<giờ>/<ngày>-machine-test-<giờ> (mã video gốc đặt tay SOURCE_VIDEO_ID=machine-test-<giờ>, mỗi lần chạy một thư mục riêng), xong thì xoá. Kết quả: ĐẠT / LỆCH từng mục, mã thoát 0 = máy dùng được như Mac.
setopt nullglob
HERE=${0:A:h}; REPO=${HERE:h:h}
SKILL_DIRECTORY="$REPO/skills/video-production/edit-video-by-style"
source "$HERE/versions.env"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:$PATH"
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh" && nvm use -s "$NODE" >/dev/null 2>&1
CACHE=~/.cache/edit-video-by-style
MISMATCH=0
report_line() { if [ -z "$1" ]; then print -r -- "LỆCH công cụ so sánh không trả kết quả (xem lỗi ở dòng trên)"; MISMATCH=1; return 0; fi; print -r -- "$1"; if [[ $1 == "LỆCH"* || $1 == "THIẾU"* ]]; then MISMATCH=1; fi; return 0; }
check_tool() { if [ $2 = 0 ]; then report_line "ĐẠT  $1"; else report_line "THIẾU $1 — chạy lại install-video-tools.sh"; fi; }

# ---------- Bộ thử máy ----------
if [ -z "$MACHINE_TEST_SET" ]; then
  source "$SKILL_DIRECTORY/scripts/drive-shared.sh" 2>/dev/null && find_drive && MACHINE_TEST_SET="$DRIVE_DIR/videos/_tests-and-samples/machine-test-set"
fi
if [ "$1" = --create-standard ]; then
  [[ $OSTYPE == darwin* ]] || { echo "Bản chuẩn chỉ tạo trên Mac chính"; exit 2; }
  [ -n "$MACHINE_TEST_SET" ] || { echo "Không thấy Drive — đặt MACHINE_TEST_SET=<thư mục>"; exit 2; }
  SOURCE_VIDEO=${2:?thiếu video}; START_SECONDS=${3:-0}
  rm -rf "$MACHINE_TEST_SET"; mkdir -p "$MACHINE_TEST_SET/standard"
  ffmpeg -v error -y -ss $START_SECONDS -t 20 -i "$SOURCE_VIDEO" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k "$MACHINE_TEST_SET/clip.mp4" || exit 1
  CREATE_STANDARD=1
fi
[ -n "$MACHINE_TEST_SET" ] && [ -f "$MACHINE_TEST_SET/clip.mp4" ] || { echo "⛔ Không thấy bộ thử máy (${MACHINE_TEST_SET:-Drive}/clip.mp4). Mac: mở Google Drive. Máy khác: tải bộ thử bằng link (gdown --folder) rồi đặt MACHINE_TEST_SET=<thư mục>."; exit 2; }

# ---------- 1. Công cụ đúng bản khoá ----------
print "== 1. Công cụ (so với versions.env)"
ffmpeg -version 2>/dev/null | head -1 | grep -q "version n\?$FFMPEG"; check_tool "ffmpeg $FFMPEG ($(ffmpeg -version 2>/dev/null | head -1 | awk '{print $3}'))" $?
whisper-cli --version 2>&1 | grep -q "$WHISPER_CPP"; check_tool "whisper.cpp $WHISPER_CPP" $?
[ -s ~/whisper-models/ggml-large-v3-turbo.bin ]; check_tool "mô hình Whisper" $?
[ "$(node -v 2>/dev/null)" = "v$NODE" ]; check_tool "node $NODE ($(node -v 2>/dev/null))" $?
python3 -c "import PIL,sys;sys.exit(PIL.__version__!='$PILLOW')" 2>/dev/null; check_tool "Pillow $PILLOW" $?
$CACHE/podcast-venv/bin/python -c "import numpy" 2>/dev/null; check_tool "môi trường podcast (numpy)" $?
~/.venvs/pyannote/bin/python -c "import pyannote.audio,torch,sys;sys.exit(pyannote.audio.__version__!='$PYANNOTE_AUDIO' or not torch.__version__.startswith('$TORCH'))" 2>/dev/null; check_tool "pyannote $PYANNOTE_AUDIO + torch $TORCH" $?
[ -d ~/.cache/torch/pyannote/models--pyannote--speaker-diarization-3.1 ] && report_line "ĐẠT  mô hình tách người nói" || print "CHÚ Ý mô hình tách người nói chưa có (podcast nhiều người sẽ đoán theo giọng) — xem install-video-tools.sh"
if [[ $OSTYPE != darwin* ]]; then
  $CACHE/face-venv/bin/python -c "import cv2" 2>/dev/null && [ -s $CACHE/face_detection_yunet_2023mar.onnx ] && [ -s $CACHE/face_landmarker.task ]; check_tool "dò mặt (YuNet)" $?
  $CACHE/face-venv/bin/python -c "import mediapipe" 2>/dev/null && report_line "ĐẠT  đo độ mở miệng (MediaPipe)" || print "CHÚ Ý chưa có MediaPipe (máy chip ARM) — dò được mặt, đoán người nói theo miệng kém hơn Mac"
fi
command -v zsh >/dev/null && command -v rsync >/dev/null; check_tool "zsh, rsync" $?
if grep -qi microsoft /proc/version 2>/dev/null && command -v powershell.exe >/dev/null; then
  [ "$(powershell.exe -NoProfile -Command "[Environment]::GetEnvironmentVariable('PYTHONUTF8','User')" 2>/dev/null | tr -d '\r\n ')" = 1 ]; check_tool "Python phía Windows dùng UTF-8 (PYTHONUTF8=1)" $?
fi

# ---------- 2. Dựng thử ----------
print "\n== 2. Dựng thử 20 s (đúng script của skill)"
TEST_NAME=machine-test-$(date +%H%M%S)
CREATE_OUTPUT=$(SOURCE_VIDEO_ID=$TEST_NAME zsh "$SKILL_DIRECTORY/scripts/create-project.sh" "$MACHINE_TEST_SET/clip.mp4" "" $TEST_NAME 2>&1) || { print -r -- "$CREATE_OUTPUT"; report_line "LỆCH tạo dự án"; exit 1; }
PROJECT=${${(f)CREATE_OUTPUT}[-1]}
report_line "ĐẠT  tạo dự án + cài Remotion $REMOTION ($(grep -m1 '"version"' $PROJECT/motion/node_modules/remotion/package.json | grep -o '[0-9.]*'))"
remove_test_project() { rm -rf "${VIDEOS_ROOT:-$HOME/Movies/videos}/$TEST_NAME"; }   # chỉ xoá thư mục của đúng lần chạy này
trap remove_test_project EXIT
SOURCE_CHECKS="$PROJECT/checks/source"
zsh "$SKILL_DIRECTORY/scripts/analyze-video.sh" "$PROJECT/media/source-video.mp4" "$SOURCE_CHECKS" >/dev/null || report_line "LỆCH Whisper không chạy"
mkdir -p "$PROJECT/checks/faces/frames"
ffmpeg -v error -y -i "$PROJECT/media/source-video.mp4" -vf "fps=2,scale=360:-2" -q:v 5 "$PROJECT/checks/faces/frames/frame_%05d.jpg"
zsh "$SKILL_DIRECTORY/scripts/detect-faces.sh" "$PROJECT/checks/faces/frames" "$PROJECT/checks/faces/faces.json" >/dev/null 2>&1 || report_line "LỆCH dò mặt không chạy"

if [ -n "$CREATE_STANDARD" ]; then
  cp "$SOURCE_CHECKS/transcript.srt" "$MACHINE_TEST_SET/standard/"; cp "$PROJECT/checks/faces/faces.json" "$MACHINE_TEST_SET/standard/"
  python3 -I "$SKILL_DIRECTORY/scripts/captions.py" "$PROJECT" >/dev/null && cp "$PROJECT/motion/src/captions.js" "$MACHINE_TEST_SET/"
  python3 - "$PROJECT/motion/src/scenes.js" "$MACHINE_TEST_SET/scenes.js" <<'EOF'
import sys
text = open(sys.argv[1], encoding="utf-8").read()
test_cards = """  {id: 'test-card', type: 'card', start: 1.0, end: 9.0, props: {variant: 'year', eyebrow: 'ĐI LÀM TỪ', from: 2011, to: 2026, toAt: 1.5, fromAt: 3.0, footer: 'Thử máy dựng video', footerAt: 4.5}},
  {id: 'test-card-2', type: 'card', start: 10.0, end: 18.0, props: {variant: 'year', eyebrow: 'GIỐNG MAC TỪ', from: 2020, to: 2026, toAt: 10.5, fromAt: 12.0, footer: 'Kiểm tra máy mới', footerAt: 13.5}},
"""
text = text.replace("export const SCENES = [\n", "export const SCENES = [\n" + test_cards, 1)
open(sys.argv[2], "w", encoding="utf-8").write(text)
EOF
fi
cp "$MACHINE_TEST_SET/scenes.js" "$MACHINE_TEST_SET/captions.js" "$PROJECT/motion/src/"
CAPTURE_FRAMES=(test-card@3 test-card@7 test-card-2@15.5 captions@4 captions@12)
( cd "$PROJECT/motion" && node preview-stills.mjs $CAPTURE_FRAMES >/dev/null 2>"$PROJECT/checks/capture-error.txt" ) || { tail -5 "$PROJECT/checks/capture-error.txt"; report_line "LỆCH Remotion không chụp được khung"; }
( cd "$PROJECT/motion" && node render-layers.mjs test-card-2 >/dev/null 2>"$PROJECT/checks/export-error.txt" ) || { tail -5 "$PROJECT/checks/export-error.txt"; report_line "LỆCH Remotion không xuất được cảnh"; }
[ -s "$PROJECT/media/test-card-2.mov" ] && report_line "ĐẠT  xuất cảnh ProRes có nền trong ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$PROJECT/media/test-card-2.mov" | cut -c1-4) s)"

if [ -n "$CREATE_STANDARD" ]; then
  for frame in $CAPTURE_FRAMES; do cp "$PROJECT/checks/motion/$frame.png" "$MACHINE_TEST_SET/standard/"; done
  { print "Bộ thử máy — tạo trên Mac chính $(date '+%d/%m/%Y %H:%M') từ ${SOURCE_VIDEO:t} (giây $START_SECONDS, 20 s)."
    print "Công cụ lúc tạo: $(ffmpeg -version | head -1 | awk '{print $3}'), whisper $(whisper-cli --version 2>&1 | grep -o '[0-9.]*' | head -1), node $(node -v)"; } > "$MACHINE_TEST_SET/README.txt"
  print "\n✅ Đã lưu bản chuẩn ở $MACHINE_TEST_SET"; exit 0
fi

# ---------- 3. So với bản chuẩn Mac ----------
print "\n== 3. So với bản chuẩn Mac chính"
[ -s "$SOURCE_CHECKS/transcript.srt" ] && report_line "$(python3 -I "$HERE/comparison.py" transcript "$MACHINE_TEST_SET/standard/transcript.srt" "$SOURCE_CHECKS/transcript.srt")" || report_line "LỆCH chép lời: không có kết quả"
[ -s "$PROJECT/checks/faces/faces.json" ] && report_line "$(python3 -I "$HERE/comparison.py" faces "$MACHINE_TEST_SET/standard/faces.json" "$PROJECT/checks/faces/faces.json")" || report_line "LỆCH dò mặt: không có kết quả"
for frame in $CAPTURE_FRAMES; do
  [ -f "$PROJECT/checks/motion/$frame.png" ] && report_line "$(python3 -I "$HERE/comparison.py" frame "$MACHINE_TEST_SET/standard/$frame.png" "$PROJECT/checks/motion/$frame.png")" || report_line "LỆCH thiếu khung $frame"
done
print
[ $MISMATCH = 0 ] && print "✅ MÁY NÀY DỰNG GIỐNG MAC CHÍNH — dùng được." || print "⚠ Còn mục LỆCH/THIẾU ở trên — gửi kết quả này cho Claude để sửa."
exit $MISMATCH
