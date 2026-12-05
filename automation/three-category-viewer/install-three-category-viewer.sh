#!/bin/bash
# Cài launchd com.david.three-category-viewer: trang tổng ba phạm trù (http://127.0.0.1:8780) tự bật mỗi khi mở máy
# và tự chạy lại nếu tắt (David 05/12/2026: "trang này tự đọc thì cũng phải tự động hoàn toàn ... tôi chỉ xem thôi").
# Dùng: bash automation/three-category-viewer/install-three-category-viewer.sh
# Gỡ:   launchctl bootout gui/$(id -u)/com.david.three-category-viewer && rm ~/Library/LaunchAgents/com.david.three-category-viewer.plist
set -e
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
LABEL="com.david.three-category-viewer"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PYTHON="$(command -v python3)"
LOG="$HOME/Library/Logs/three-category-viewer.log"
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cat > "$PLIST" <<PLIST_CONTENT
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PYTHON</string><string>-I</string><string>$REPO/automation/three-category-viewer/three-category-viewer.py</string></array>
  <key>WorkingDirectory</key><string>$REPO</string>
  <key>EnvironmentVariables</key><dict><key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string></dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST_CONTENT
pkill -f "three-category-viewer/three-category-viewer.py" 2>/dev/null || true; sleep 1
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
sleep 2
curl -s -o /dev/null -w "Trang tổng ba phạm trù: http://127.0.0.1:8780 → %{http_code}\n" http://127.0.0.1:8780/
curl -s -o /dev/null -w "Số liệu: /api/report → %{http_code}\n" http://127.0.0.1:8780/api/report
