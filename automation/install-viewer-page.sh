#!/bin/bash
# Cài launchd com.david.results-viewer: trang xem kết quả video + trang bài đăng (http://localhost:8765, /post)
# tự bật mỗi khi mở máy, tự chạy lại nếu tắt (David 17/11/2026: "Có, tự bật").
# Dùng: bash automation/install-viewer-page.sh   ·   gỡ: launchctl bootout gui/$(id -u)/com.david.results-viewer && rm ~/Library/LaunchAgents/com.david.results-viewer.plist
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
LABEL="com.david.results-viewer"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PYTHON="$(command -v python3)"
LOG="$HOME/Library/Logs/results-viewer.log"
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cat > "$PLIST" <<PLIST_CONTENT
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PYTHON</string><string>$REPO/automation/results-viewer.py</string><string>--not-opened</string></array>
  <key>WorkingDirectory</key><string>$REPO</string>
  <key>EnvironmentVariables</key><dict><key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string></dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST_CONTENT
# Tắt bản đang chạy tay (nếu có) để launchd giữ cổng 8765
pkill -f "automation/results-viewer.py" 2>/dev/null || true; sleep 1
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
sleep 2
curl -s -o /dev/null -w "Trang xem: http://localhost:8765/post → %{http_code}\n" http://localhost:8765/post
