#!/bin/zsh
# Dò mặt trên mọi máy: detect-faces.sh <thư mục khung .jpg> <file json ra>   (cùng định dạng ra ở mọi máy)
# Mac: Vision (face-recognition.swift, như từ trước tới nay). Máy khác (Windows qua WSL2, Linux): YuNet + MediaPipe
# (face-recognition.py, quy đổi theo thước Vision bằng face-coefficients.json; môi trường do install-video-tools.sh cài).
SCRIPT_DIR=${0:A:h}
if [[ $OSTYPE == darwin* ]]; then
  export PATH=/opt/homebrew/bin:$PATH
  FACES_BINARY=~/.cache/edit-video-by-style/faces
  if [ ! -x $FACES_BINARY ] || [ "$SCRIPT_DIR/face-recognition.swift" -nt $FACES_BINARY ]; then
    mkdir -p ${FACES_BINARY:h}; swiftc -O "$SCRIPT_DIR/face-recognition.swift" -o $FACES_BINARY || exit 1
  fi
  exec $FACES_BINARY "$@"
fi
FACE_PYTHON=~/.cache/edit-video-by-style/face-venv/bin/python
[ -x $FACE_PYTHON ] || { echo "⛔ Thiếu môi trường dò mặt — chạy: bash ${0:A:h}/../../../../automation/other-devices/install-video-tools.sh"; exit 1; }
exec $FACE_PYTHON "$SCRIPT_DIR/face-recognition.py" "$@" 2> >(grep -vE "^(W0000|I0000|INFO:)|absl::InitializeLog|inference_feedback_manager" >&2)
