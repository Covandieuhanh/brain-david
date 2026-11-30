#!/bin/zsh
# Kiểm tra công cụ cần cho quy trình. In ra cái còn thiếu và lệnh cài. Mọi máy: Mac, Windows (WSL2), Linux.
# Cài đủ đúng phiên bản khoá một lần: bash <repo>/automation/other-devices/install-video-tools.sh
# So kết quả dựng với Mac chính: zsh <repo>/automation/other-devices/check-device.sh
export PATH=$HOME/.local/bin:/opt/homebrew/bin:$PATH
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
MODEL=~/whisper-models/ggml-large-v3-turbo.bin
INSTALL_COMMAND="bash ${0:A:h}/../../../../automation/other-devices/install-video-tools.sh"   # repo tính từ vị trí script, không ghi cố định thư mục máy
all_ready=1
check_tool() { if eval "$2" >/dev/null 2>&1; then echo "✅ $1"; else echo "❌ $1 — cài: $3"; all_ready=0; fi; }
if [[ $OSTYPE == darwin* ]]; then
  check_tool "Homebrew" "command -v brew" '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"  (cần mật khẩu máy — người dùng tự chạy)'
  check_tool "Swift (dò mặt bằng Vision)" "command -v swiftc" "xcode-select --install  (người dùng tự chạy)"
else
  check_tool "Dò mặt (YuNet)" "~/.cache/edit-video-by-style/face-venv/bin/python -c 'import cv2'" "$INSTALL_COMMAND"
fi
check_tool "ffmpeg" "command -v ffmpeg" "$INSTALL_COMMAND"
check_tool "whisper.cpp" "command -v whisper-cli" "$INSTALL_COMMAND"
check_tool "Mô hình Whisper (1,5 GB)" "test -s $MODEL" "$INSTALL_COMMAND  (tải 1,5 GB — hỏi người dùng trước)"
check_tool "Node.js" "command -v node" "$INSTALL_COMMAND"
check_tool "Pillow (Python)" "python3 -c 'import PIL'" "$INSTALL_COMMAND"
check_tool "zsh, rsync" "command -v zsh && command -v rsync" "$INSTALL_COMMAND"
# Drive là nơi giao kết quả (ready-to-post.sh, save-to-drive.sh) và nơi bộ thử máy (check-device.sh): thiếu thì dựng được nhưng chưa giao được — cảnh báo, không chặn
if source "${0:A:h}/drive-shared.sh" 2>/dev/null && find_drive; then echo "✅ Google Drive: $DRIVE_DIR"
elif [[ $OSTYPE == darwin* ]]; then echo "⚠ Chưa thấy Google Drive — dựng được nhưng chưa giao được kết quả: $DRIVE_INSTRUCTIONS"
elif find_drive_windows; then echo "✅ Google Drive (chép từ phía Windows): $WINDOWS_DRIVE_DIR"
else echo "⚠ Chưa thấy Google Drive — dựng được nhưng chưa giao được kết quả: $DRIVE_INSTRUCTIONS"; fi
df -h ~ | awk 'NR==2 {print "💾 Ổ đĩa còn trống: " $4 " (mỗi dự án cần ~3 GB)"}'
[ $all_ready = 1 ] && echo "Sẵn sàng." || exit 1
