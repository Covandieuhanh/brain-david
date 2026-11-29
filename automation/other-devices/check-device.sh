#!/bin/zsh
# MÁY NÀY DỰNG RA GIỐNG MAC CHÍNH CHƯA? — chạy sau install-video-tools.sh, và mỗi khi đổi phiên bản công cụ.
#   zsh check-device.sh                  so công cụ với versions.env + dựng thử bộ thử máy, so với bản chuẩn của Mac
#   zsh check-device.sh --create-standard <video> [giây bắt đầu]   (CHỈ MAC CHÍNH) cắt 20 s, dựng bằng Mac, lưu làm bản chuẩn
# Bộ thử máy nằm trên Drive: videos/_tests-and-samples/machine-test-set/ (video gốc không lên GitHub). Chỉ định chỗ khác: BO_THU=<thư mục>.
# Dựng thử bằng đúng script của skill: create-project.sh → analyze-video.sh (Whisper) → detect-faces.sh → preview-stills.mjs + render-layers.mjs (Remotion).
# Dự án thử ở ~/Movies/videos/machine-test-<giờ>/<ngày>-thu-may-<giờ> (mã video gốc đặt tay MA_GOC=machine-test-<giờ>, mỗi lần chạy một thư mục riêng), xong thì xoá. Kết quả: ĐẠT / LỆCH từng mục, mã thoát 0 = máy dùng được như Mac.
setopt nullglob
HERE=${0:A:h}; REPO=${HERE:h:h}
SK="$REPO/skills/video-production/edit-video-by-style"
source "$HERE/versions.env"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:$PATH"
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh" && nvm use -s "$NODE" >/dev/null 2>&1
CACHE=~/.cache/edit-video-by-style
LECH=0
dong() { print -r -- "$1"; if [[ $1 == LỆCH* || $1 == THIẾU* ]]; then LECH=1; fi; return 0; }
co() { if [ $2 = 0 ]; then dong "ĐẠT  $1"; else dong "THIẾU $1 — chạy lại install-video-tools.sh"; fi; }

# ---------- Bộ thử máy ----------
if [ -z "$BO_THU" ]; then
  source "$SK/scripts/drive-shared.sh" 2>/dev/null && tim_drive && BO_THU="$G/videos/_tests-and-samples/machine-test-set"
fi
if [ "$1" = --create-standard ]; then
  [[ $OSTYPE == darwin* ]] || { echo "Bản chuẩn chỉ tạo trên Mac chính"; exit 2; }
  [ -n "$BO_THU" ] || { echo "Không thấy Drive — đặt BO_THU=<thư mục>"; exit 2; }
  V=${2:?thiếu video}; T0=${3:-0}
  rm -rf "$BO_THU"; mkdir -p "$BO_THU/standard"
  ffmpeg -v error -y -ss $T0 -t 20 -i "$V" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k "$BO_THU/clip.mp4" || exit 1
  TAO_CHUAN=1
fi
[ -n "$BO_THU" ] && [ -f "$BO_THU/clip.mp4" ] || { echo "⛔ Không thấy bộ thử máy (${BO_THU:-Drive}/clip.mp4). Mac: mở Google Drive. Máy khác: tải bộ thử bằng link (gdown --folder) rồi đặt BO_THU=<thư mục>."; exit 2; }

# ---------- 1. Công cụ đúng bản khoá ----------
print "== 1. Công cụ (so với versions.env)"
ffmpeg -version 2>/dev/null | head -1 | grep -q "version n\?$FFMPEG"; co "ffmpeg $FFMPEG ($(ffmpeg -version 2>/dev/null | head -1 | awk '{print $3}'))" $?
whisper-cli --version 2>&1 | grep -q "$WHISPER_CPP"; co "whisper.cpp $WHISPER_CPP" $?
[ -s ~/whisper-models/ggml-large-v3-turbo.bin ]; co "mô hình Whisper" $?
[ "$(node -v 2>/dev/null)" = "v$NODE" ]; co "node $NODE ($(node -v 2>/dev/null))" $?
python3 -c "import PIL,sys;sys.exit(PIL.__version__!='$PILLOW')" 2>/dev/null; co "Pillow $PILLOW" $?
$CACHE/podcast-venv/bin/python -c "import numpy" 2>/dev/null; co "môi trường podcast (numpy)" $?
~/.venvs/pyannote/bin/python -c "import pyannote.audio,torch,sys;sys.exit(pyannote.audio.__version__!='$PYANNOTE_AUDIO' or not torch.__version__.startswith('$TORCH'))" 2>/dev/null; co "pyannote $PYANNOTE_AUDIO + torch $TORCH" $?
[ -d ~/.cache/torch/pyannote/models--pyannote--speaker-diarization-3.1 ] && dong "ĐẠT  mô hình tách người nói" || print "CHÚ Ý mô hình tách người nói chưa có (podcast nhiều người sẽ đoán theo giọng) — xem install-video-tools.sh"
if [[ $OSTYPE != darwin* ]]; then
  $CACHE/face-venv/bin/python -c "import cv2" 2>/dev/null && [ -s $CACHE/face_detection_yunet_2023mar.onnx ] && [ -s $CACHE/face_landmarker.task ]; co "dò mặt (YuNet)" $?
  $CACHE/face-venv/bin/python -c "import mediapipe" 2>/dev/null && dong "ĐẠT  đo độ mở miệng (MediaPipe)" || print "CHÚ Ý chưa có MediaPipe (máy chip ARM) — dò được mặt, đoán người nói theo miệng kém hơn Mac"
fi
command -v zsh >/dev/null && command -v rsync >/dev/null; co "zsh, rsync" $?
if grep -qi microsoft /proc/version 2>/dev/null && command -v powershell.exe >/dev/null; then
  [ "$(powershell.exe -NoProfile -Command "[Environment]::GetEnvironmentVariable('PYTHONUTF8','User')" 2>/dev/null | tr -d '\r\n ')" = 1 ]; co "Python phía Windows dùng UTF-8 (PYTHONUTF8=1)" $?
fi

# ---------- 2. Dựng thử ----------
print "\n== 2. Dựng thử 20 s (đúng script của skill)"
TEN=thu-may-$(date +%H%M%S)
OUT=$(MA_GOC=machine-test-$TEN zsh "$SK/scripts/create-project.sh" "$BO_THU/clip.mp4" "" $TEN 2>&1) || { print -r -- "$OUT"; dong "LỆCH tạo dự án"; exit 1; }
P=${${(f)OUT}[-1]}
dong "ĐẠT  tạo dự án + cài Remotion $REMOTION ($(grep -m1 '"version"' $P/motion/node_modules/remotion/package.json | grep -o '[0-9.]*'))"
don_du_an() { rm -rf "${VIDEOS_GOC:-$HOME/Movies/videos}/machine-test-$TEN"; }   # chỉ xoá thư mục của đúng lần chạy này
trap don_du_an EXIT
M="$P/checks/source"
zsh "$SK/scripts/analyze-video.sh" "$P/media/source-video.mp4" "$M" >/dev/null || dong "LỆCH Whisper không chạy"
mkdir -p "$P/checks/faces/f"
ffmpeg -v error -y -i "$P/media/source-video.mp4" -vf "fps=2,scale=360:-2" -q:v 5 "$P/checks/faces/f/f_%05d.jpg"
zsh "$SK/scripts/detect-faces.sh" "$P/checks/faces/f" "$P/checks/faces/faces.json" >/dev/null 2>&1 || dong "LỆCH dò mặt không chạy"

if [ -n "$TAO_CHUAN" ]; then
  cp "$M/transcript.srt" "$BO_THU/standard/"; cp "$P/checks/faces/faces.json" "$BO_THU/standard/"
  python3 -I "$SK/scripts/captions.py" "$P" >/dev/null && cp "$P/motion/src/captions.js" "$BO_THU/"
  python3 - "$P/motion/src/scenes.js" "$BO_THU/scenes.js" <<'EOF'
import sys
s = open(sys.argv[1], encoding="utf-8").read()
c = """  {id: 'thu-the', type: 'card', start: 1.0, end: 9.0, props: {variant: 'year', eyebrow: 'ĐI LÀM TỪ', from: 2011, to: 2026, toAt: 1.5, fromAt: 3.0, footer: 'Thử máy dựng video', footerAt: 4.5}},
  {id: 'thu-the-2', type: 'card', start: 10.0, end: 18.0, props: {variant: 'year', eyebrow: 'GIỐNG MAC TỪ', from: 2020, to: 2026, toAt: 10.5, fromAt: 12.0, footer: 'Kiểm tra máy mới', footerAt: 13.5}},
"""
s = s.replace("export const SCENES = [\n", "export const SCENES = [\n" + c, 1)
open(sys.argv[2], "w", encoding="utf-8").write(s)
EOF
fi
cp "$BO_THU/scenes.js" "$BO_THU/captions.js" "$P/motion/src/"
CHUP=(thu-the@3 thu-the@7 thu-the-2@15.5 captions@4 captions@12)
( cd "$P/motion" && node preview-stills.mjs $CHUP >/dev/null 2>"$P/checks/capture-error.txt" ) || { tail -5 "$P/checks/capture-error.txt"; dong "LỆCH Remotion không chụp được khung"; }
( cd "$P/motion" && node render-layers.mjs thu-the-2 >/dev/null 2>"$P/checks/export-error.txt" ) || { tail -5 "$P/checks/export-error.txt"; dong "LỆCH Remotion không xuất được cảnh"; }
[ -s "$P/media/thu-the-2.mov" ] && dong "ĐẠT  xuất cảnh ProRes có nền trong ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/media/thu-the-2.mov" | cut -c1-4) s)"

if [ -n "$TAO_CHUAN" ]; then
  for c in $CHUP; do cp "$P/checks/motion/$c.png" "$BO_THU/standard/"; done
  { print "Bộ thử máy — tạo trên Mac chính $(date '+%d/%m/%Y %H:%M') từ ${V:t} (giây $T0, 20 s)."
    print "Công cụ lúc tạo: $(ffmpeg -version | head -1 | awk '{print $3}'), whisper $(whisper-cli --version 2>&1 | grep -o '[0-9.]*' | head -1), node $(node -v)"; } > "$BO_THU/README.txt"
  print "\n✅ Đã lưu bản chuẩn ở $BO_THU"; exit 0
fi

# ---------- 3. So với bản chuẩn Mac ----------
print "\n== 3. So với bản chuẩn Mac chính"
[ -s "$M/transcript.srt" ] && dong "$(python3 -I "$HERE/comparison.py" loi "$BO_THU/standard/transcript.srt" "$M/transcript.srt")" || dong "LỆCH chép lời: không có kết quả"
[ -s "$P/checks/faces/faces.json" ] && dong "$(python3 -I "$HERE/comparison.py" mat "$BO_THU/standard/faces.json" "$P/checks/faces/faces.json")" || dong "LỆCH dò mặt: không có kết quả"
for c in $CHUP; do
  [ -f "$P/checks/motion/$c.png" ] && dong "$(python3 -I "$HERE/comparison.py" hinh "$BO_THU/standard/$c.png" "$P/checks/motion/$c.png")" || dong "LỆCH thiếu khung $c"
done
print
[ $LECH = 0 ] && print "✅ MÁY NÀY DỰNG GIỐNG MAC CHÍNH — dùng được." || print "⚠ Còn mục LỆCH/THIẾU ở trên — gửi kết quả này cho Claude để sửa."
exit $LECH
