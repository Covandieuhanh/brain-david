#!/bin/bash
# Cài lịch com.david.solution-designer: máy chủ trang thiết kế giải pháp nghe 127.0.0.1 cổng 8794
# tự bật mỗi khi mở máy và tự chạy lại nếu tắt. Chỉ chạy trên Mac chính.
# Dùng: bash automation/solution-designer/install-website.sh [các tên miền công khai được phép, mặc định thietkegiaiphap.david.vn và thietkegiaiphap.nhanviec.vn]
# Gỡ:   launchctl bootout gui/$(id -u)/com.david.solution-designer && rm ~/Library/LaunchAgents/com.david.solution-designer.plist
set -e
FOLDER="$(cd "$(dirname "$0")" && pwd)"
LABEL="com.david.solution-designer"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PYTHON="$(command -v python3)"
LOG="$HOME/Library/Logs/solution-designer.log"
PORT=8794
# Tên miền công khai đi qua đường hầm Cloudflare (automation/remote-access/install-tunnel.sh); thiếu cờ này máy chủ từ chối biểu mẫu gửi từ tên miền đó.
# david.vn là tên miền chính; nhanviec.vn là tên miền cũ, giữ tới khi David đồng ý bỏ.
if [ "$#" -gt 0 ]; then ALLOWED_HOSTS=("$@"); else ALLOWED_HOSTS=("thietkegiaiphap.david.vn" "thietkegiaiphap.nhanviec.vn"); fi
HOST_ARGUMENTS=""
for host in "${ALLOWED_HOSTS[@]}"; do HOST_ARGUMENTS="$HOST_ARGUMENTS<string>--allowed-host</string><string>$host</string>"; done
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cat > "$PLIST" <<PLIST_CONTENT
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PYTHON</string><string>-I</string><string>$FOLDER/server.py</string><string>--host</string><string>127.0.0.1</string><string>--port</string><string>$PORT</string>$HOST_ARGUMENTS</array>
  <key>WorkingDirectory</key><string>$FOLDER</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST_CONTENT
# Tắt bản đang chạy tay (nếu có) để lịch tự chạy giữ cổng
pkill -f "solution-designer/server.py" 2>/dev/null || true; sleep 1
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
sleep 2
CODE="$(curl -s -o /dev/null -m 10 -w "%{http_code}" "http://127.0.0.1:$PORT/")" || CODE="lỗi kết nối"
echo "Trang thiết kế giải pháp: http://127.0.0.1:$PORT → $CODE"
[ "$CODE" = "200" ] || { echo "Trang chưa sẵn sàng (cần mã 200), xem nhật ký $LOG." >&2; exit 1; }
