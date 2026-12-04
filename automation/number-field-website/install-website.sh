#!/bin/bash
# Cài lịch com.david.number-field-website: máy chủ trang Từ trường số nghe mọi địa chỉ ở cổng 80
# tự bật mỗi khi mở máy và tự chạy lại nếu tắt. Chỉ chạy trên Mac chính.
# Dùng: bash automation/number-field-website/install-website.sh
# Gỡ:   launchctl bootout gui/$(id -u)/com.david.number-field-website && rm ~/Library/LaunchAgents/com.david.number-field-website.plist
set -e
FOLDER="$(cd "$(dirname "$0")" && pwd)"
LABEL="com.david.number-field-website"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PYTHON="$(command -v python3)"
LOG="$HOME/Library/Logs/number-field-website.log"
PORT=80
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cat > "$PLIST" <<PLIST_CONTENT
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PYTHON</string><string>-I</string><string>$FOLDER/server.py</string><string>--host</string><string>0.0.0.0</string><string>--port</string><string>$PORT</string></array>
  <key>WorkingDirectory</key><string>$FOLDER</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST_CONTENT
# Tắt bản đang chạy tay (nếu có) để lịch tự chạy giữ cổng
pkill -f "number-field-website/server.py" 2>/dev/null || true; sleep 1
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
sleep 2
curl -s -o /dev/null -w "Trang Từ trường số: http://127.0.0.1:$PORT → %{http_code}\n" "http://127.0.0.1:$PORT/"
