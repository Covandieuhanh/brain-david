#!/bin/zsh
# Dò mặt trên mọi máy: detect-faces.sh <thư mục khung .jpg> <file json ra>   (cùng định dạng ra ở mọi máy)
# Mac: Vision (face-recognition.swift, như từ trước tới nay). Máy khác (Windows qua WSL2, Linux): YuNet + MediaPipe
# (face-recognition.py, quy đổi theo thước Vision bằng face-coefficients.json; môi trường do install-video-tools.sh cài).
SC=${0:A:h}
if [[ $OSTYPE == darwin* ]]; then
  export PATH=/opt/homebrew/bin:$PATH
  BIN=~/.cache/edit-video-by-style/faces
  if [ ! -x $BIN ] || [ "$SC/face-recognition.swift" -nt $BIN ]; then
    mkdir -p ${BIN:h}; swiftc -O "$SC/face-recognition.swift" -o $BIN || exit 1
  fi
  exec $BIN "$@"
fi
PY=~/.cache/edit-video-by-style/face-venv/bin/python
[ -x $PY ] || { echo "⛔ Thiếu môi trường dò mặt — chạy: bash ${0:A:h}/../../../../automation/other-devices/install-video-tools.sh"; exit 1; }
exec $PY "$SC/face-recognition.py" "$@" 2> >(grep -vE "^(W0000|I0000|INFO:)|absl::InitializeLog|inference_feedback_manager" >&2)
