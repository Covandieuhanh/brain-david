#!/bin/bash
# CÀI CÔNG CỤ DỰNG VIDEO ĐÚNG PHIÊN BẢN KHOÁ (versions.env) — mọi máy: Mac, Windows (qua WSL2 Ubuntu), Linux.
#   bash ~/Documents/brain-david/automation/other-devices/install-video-tools.sh
# Chạy lại nhiều lần không sao: cái gì đúng bản rồi thì bỏ qua. Cần mạng; Linux cần mật khẩu máy (sudo apt) — David tự gõ.
# Cài: ffmpeg, whisper.cpp + mô hình Whisper (1,5 GB), Node qua nvm, uv, Pillow, môi trường podcast (numpy), pyannote
# (tách người nói), dò mặt (máy không phải Mac: YuNet + MediaPipe thay Vision). Xong thì chạy check-device.sh để so với Mac chính.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
source "$HERE/versions.env"
CACHE="$HOME/.cache/edit-video-by-style"
LOCAL_BIN="$HOME/.local/bin"
mkdir -p "$CACHE" "$LOCAL_BIN" "$HOME/whisper-models"
OS=$(uname); FAILED=0
step() { printf '\n== %s\n' "$*"; }
ok() { echo "  ✓ $*"; }
fail() { echo "  ✗ $*"; FAILED=1; }
checksum_matches() { [ -s "$1" ] && [ "$( (shasum -a 256 "$1" 2>/dev/null || sha256sum "$1") | awk '{print $1}')" = "$2" ]; }
download() {   # download <url> <file> <sha>
  checksum_matches "$2" "$3" && { ok "$(basename "$2") đã có"; return 0; }
  curl -fL --retry 3 -o "$2.part" "$1" && mv "$2.part" "$2"
  checksum_matches "$2" "$3" && ok "đã tải $(basename "$2")" || fail "tải $(basename "$2") sai mã kiểm"
}
# PATH cho mọi kiểu shell (script dựng chạy bằng zsh không tương tác → chỉ đọc ~/.zshenv)
add_to_path() {
  local line='export PATH="$HOME/.local/bin:$PATH"'
  for file in "$HOME/.zshenv" "$HOME/.bashrc" "$HOME/.profile"; do
    grep -qsF "$line" "$file" || echo "$line   # công cụ dựng video (install-video-tools.sh)" >> "$file"
  done
  export PATH="$LOCAL_BIN:$PATH"
}
add_to_path

if [ "$OS" = Linux ]; then
  grep -qi microsoft /proc/version 2>/dev/null && echo "Máy: Windows qua WSL2" || echo "Máy: Linux"
  step "Gói hệ thống (apt — cần mật khẩu máy)"
  sudo apt-get update -qq
  PACKAGES="zsh rsync curl git gh build-essential cmake pkg-config xz-utils unzip python3 python3-pip python3-venv fonts-dejavu-core
       libgl1 libglib2.0-0 libnss3 libdbus-1-3 libatk1.0-0 libatk-bridge2.0-0 libgbm1 libasound2 libxrandr2 libxkbcommon0
       libxfixes3 libxcomposite1 libxdamage1 libpango-1.0-0 libcairo2 libcups2"
  for package in $PACKAGES; do   # Ubuntu 24.04 đổi tên vài gói thành ...t64
    dpkg -s "$package" >/dev/null 2>&1 || dpkg -s "${package}t64" >/dev/null 2>&1 || \
      sudo apt-get install -y -qq "$package" >/dev/null 2>&1 || sudo apt-get install -y -qq "${package}t64" >/dev/null 2>&1 || fail "không cài được $package"
  done
  ok "gói hệ thống"

  step "ffmpeg $FFMPEG"
  if ffmpeg -version 2>/dev/null | head -1 | grep -q "version n\?$FFMPEG"; then ok "$(ffmpeg -version | head -1 | cut -c1-40)"
  else
    TEMPORARY_DIRECTORY=$(mktemp -d); curl -fsSL -o "$TEMPORARY_DIRECTORY/ff.tar.xz" "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-n$FFMPEG-latest-$( [ "$(uname -m)" = aarch64 ] && echo linuxarm64 || echo linux64 )-gpl-$FFMPEG.tar.xz" \
      && rm -rf "$HOME/.local/opt/ffmpeg" && mkdir -p "$HOME/.local/opt/ffmpeg" && tar -xJf "$TEMPORARY_DIRECTORY/ff.tar.xz" -C "$HOME/.local/opt/ffmpeg" --strip-components=1 \
      && ln -sf "$HOME/.local/opt/ffmpeg/bin/ffmpeg" "$LOCAL_BIN/ffmpeg" && ln -sf "$HOME/.local/opt/ffmpeg/bin/ffprobe" "$LOCAL_BIN/ffprobe" \
      && ok "$("$LOCAL_BIN/ffmpeg" -version | head -1 | cut -c1-40)" || fail "ffmpeg"
    rm -rf "$TEMPORARY_DIRECTORY"
  fi

  step "whisper.cpp $WHISPER_CPP"
  if whisper-cli --version 2>&1 | grep -q "$WHISPER_CPP"; then ok "whisper-cli $WHISPER_CPP"
  else
    TEMPORARY_DIRECTORY=$(mktemp -d)
    CUDA_FLAG=""; command -v nvcc >/dev/null && CUDA_FLAG="-DGGML_CUDA=1"   # có card NVIDIA + CUDA trong WSL thì chép lời nhanh hơn nhiều
    curl -fsSL "https://github.com/ggml-org/whisper.cpp/archive/refs/tags/v$WHISPER_CPP.tar.gz" | tar -xz -C "$TEMPORARY_DIRECTORY" \
      && cmake -S "$TEMPORARY_DIRECTORY/whisper.cpp-$WHISPER_CPP" -B "$TEMPORARY_DIRECTORY/b" -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF $CUDA_FLAG >/dev/null \
      && cmake --build "$TEMPORARY_DIRECTORY/b" -j"$(nproc)" --target whisper-cli >/dev/null \
      && cp "$TEMPORARY_DIRECTORY/b/bin/whisper-cli" "$LOCAL_BIN/whisper-cli" && ok "whisper-cli $WHISPER_CPP${CUDA_FLAG:+ (CUDA)}" || fail "dựng whisper.cpp"
    rm -rf "$TEMPORARY_DIRECTORY"
  fi
  command -v uv >/dev/null || { step "uv"; curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null && ok "uv" || fail "uv"; }
elif [ "$OS" = Darwin ]; then
  echo "Máy: Mac"
  export PATH=/opt/homebrew/bin:$PATH
  command -v brew >/dev/null || { echo "⛔ Chưa có Homebrew. David tự chạy (cần mật khẩu máy):"; echo '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'; exit 1; }
  step "brew: ffmpeg, whisper.cpp, uv, gh, rsync"
  for package in ffmpeg whisper-cpp uv gh rsync; do brew list "$package" >/dev/null 2>&1 || brew install -q "$package" >/dev/null || fail "brew $package"; done
  ffmpeg -version | head -1 | grep -q "version $FFMPEG" && ok "ffmpeg $FFMPEG" || echo "  ⚠ ffmpeg khác bản khoá ($FFMPEG): $(ffmpeg -version | head -1 | cut -c1-30) — Homebrew chỉ có bản mới nhất; check-device.sh sẽ báo nếu video lệch"
  whisper-cli --version 2>&1 | grep -q "$WHISPER_CPP" && ok "whisper-cli $WHISPER_CPP" || echo "  ⚠ whisper.cpp khác bản khoá ($WHISPER_CPP)"
else
  echo "⛔ Hệ điều hành chưa hỗ trợ: $OS. Windows: cài WSL2 Ubuntu rồi chạy script này trong Ubuntu (setup-guide.md mục 3)."; exit 1
fi

step "Mô hình Whisper (1,5 GB)"
download "$WHISPER_MODEL_URL" "$HOME/whisper-models/ggml-large-v3-turbo.bin" "$WHISPER_MODEL_SHA"

step "Node $NODE (nvm)"
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] || curl -fsSL "https://raw.githubusercontent.com/nvm-sh/nvm/v$NVM/install.sh" | bash >/dev/null 2>&1
. "$NVM_DIR/nvm.sh"
nvm ls "$NODE" >/dev/null 2>&1 || nvm install "$NODE" >/dev/null 2>&1
nvm alias default "$NODE" >/dev/null && [ "$(nvm version "$NODE")" = "v$NODE" ] && ok "node v$NODE" || fail "node $NODE"

step "Pillow $PILLOW (python3 hệ thống)"
if python3 -c "import PIL,sys;sys.exit(PIL.__version__!='$PILLOW')" 2>/dev/null; then ok "Pillow $PILLOW"
else python3 -m pip install -q --user --break-system-packages "Pillow==$PILLOW" 2>/dev/null || python3 -m pip install -q --user "Pillow==$PILLOW"
  python3 -c "import PIL;print('  ✓ Pillow',PIL.__version__)" || fail "Pillow"; fi

step "Tải link: gdown $GDOWN, yt-dlp $YT_DLP (uv tool)"
for tool in "gdown==$GDOWN" "yt-dlp==$YT_DLP"; do
  uv tool install -q "$tool" >/dev/null 2>&1 || uv tool install -q --force "$tool" >/dev/null 2>&1 || fail "uv tool $tool"
done
command -v gdown >/dev/null && command -v yt-dlp >/dev/null && ok "gdown, yt-dlp" || fail "gdown / yt-dlp chưa có trong PATH (~/.local/bin)"

step "Môi trường Python (uv, Python $PYTHON)"
make_virtual_environment() {   # make_virtual_environment <thư mục> <gói ...>  — tạo nếu chưa có, cài đúng bản
  local environment=$1; shift
  [ -x "$environment/bin/python" ] || uv venv -q --python "$PYTHON" "$environment" || { fail "venv $environment"; return 1; }
  uv pip install -q --python "$environment/bin/python" "$@" && ok "$(basename "$environment"): $*" || fail "cài vào $environment: $*"
}
make_virtual_environment "$CACHE/podcast-venv" "numpy==$NUMPY"
if [ "$OS" = Linux ]; then
  uv venv -q --python "$PYTHON" "$HOME/.venvs/pyannote" 2>/dev/null || [ -x "$HOME/.venvs/pyannote/bin/python" ]
  uv pip install -q --python "$HOME/.venvs/pyannote/bin/python" "torch==$TORCH" "torchaudio==$TORCHAUDIO" --index-url https://download.pytorch.org/whl/cpu \
    || fail "torch (bản CPU)"
fi
make_virtual_environment "$HOME/.venvs/pyannote" "torch==$TORCH" "torchaudio==$TORCHAUDIO" "pyannote.audio==$PYANNOTE_AUDIO" "huggingface_hub==0.25.2" "lightning==2.6.6" "numpy==$NUMPY"

step "Mô hình tách người nói (pyannote speaker-diarization-3.1)"
PYANNOTE_MODEL="$HOME/.cache/torch/pyannote/models--pyannote--speaker-diarization-3.1"
if [ -d "$PYANNOTE_MODEL" ]; then ok "đã có"
elif [ -s "$HOME/.cache/huggingface/token" ]; then
  HF_HUB_OFFLINE=0 "$HOME/.venvs/pyannote/bin/python" -c "from pyannote.audio import Pipeline; Pipeline.from_pretrained('pyannote/speaker-diarization-3.1', use_auth_token=True)" >/dev/null 2>&1 \
    && ok "đã tải" || fail "tải mô hình pyannote (đã đồng ý điều khoản 2 trang mô hình chưa?)"
else
  echo "  ⚠ Chưa có mô hình. Mô hình cần tài khoản Hugging Face (miễn phí). DAVID TỰ LÀM, một lần:"
  echo "     1. Đăng nhập huggingface.co, bấm đồng ý ở 2 trang: huggingface.co/pyannote/speaker-diarization-3.1 và huggingface.co/pyannote/segmentation-3.0"
  echo "     2. Tạo mã đọc (Read token) ở huggingface.co/settings/tokens, rồi chạy và dán mã vào:  ~/.venvs/pyannote/bin/huggingface-cli login"
  echo "     3. Chạy lại script này."
  echo "     Chưa làm thì podcast nhiều người vẫn dựng được (đoán người nói theo giọng), nhưng không giống hẳn Mac."
fi

if [ "$OS" != Darwin ]; then
  step "Dò mặt (thay Vision của Mac): YuNet + MediaPipe"
  [ -x "$CACHE/face-venv/bin/python" ] || uv venv -q --python "$PYTHON" "$CACHE/face-venv"
  if uv pip install -q --python "$CACHE/face-venv/bin/python" "mediapipe==$MEDIAPIPE" "opencv-python-headless==$OPENCV" 2>/dev/null; then ok "face-venv: mediapipe $MEDIAPIPE + opencv"
  else   # MediaPipe chưa có bản cho chip ARM trên Linux/Windows → vẫn dò khung mặt bằng YuNet, chỉ không đo độ mở miệng
    uv pip install -q --python "$CACHE/face-venv/bin/python" "opencv-python-headless==$OPENCV" && \
      echo "  ⚠ face-venv: chỉ có opencv (máy chip $(uname -m) chưa có MediaPipe) — dò được mặt, không đo độ mở miệng" || fail "opencv"
  fi
  download "$YUNET_URL" "$CACHE/face_detection_yunet_2023mar.onnx" "$YUNET_SHA"
  download "$LANDMARK_URL" "$CACHE/face_landmarker.task" "$LANDMARK_SHA"
  step "Font Arial (thẻ ghi nguồn ảnh, khung an toàn)"
  if [ -f /mnt/c/Windows/Fonts/arialbd.ttf ]; then ok "dùng font của Windows (C:\\Windows\\Fonts)"
  else echo "  ⚠ Không thấy Arial — cài: sudo apt install ttf-mscorefonts-installer (không có thì dùng DejaVu, chữ phần đó khác Mac)"; fi
  if grep -qi microsoft /proc/version 2>/dev/null && command -v powershell.exe >/dev/null; then
    step "Python phía Windows in chữ Việt bằng UTF-8 (biến người dùng PYTHONUTF8=1)"
    powershell.exe -NoProfile -Command "[Environment]::SetEnvironmentVariable('PYTHONUTF8','1','User')" >/dev/null 2>&1 && ok "PYTHONUTF8=1 (mở lại Claude để nhận)" || echo "  ⚠ Chưa đặt được PYTHONUTF8 — trong PowerShell: [Environment]::SetEnvironmentVariable('PYTHONUTF8','1','User')"
  fi
fi

echo
if [ $FAILED = 0 ]; then echo "✅ Cài xong. Bước tiếp: zsh \"$HERE/check-device.sh\"  (dựng thử, so với Mac chính)"
else echo "⚠ Còn mục ✗ ở trên — sửa rồi chạy lại script này."; exit 1; fi
