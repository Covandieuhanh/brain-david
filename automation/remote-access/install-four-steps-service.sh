#!/bin/bash
# Cài lịch tự chạy cho nền tảng Quản trị 4 bước trên Mac chính, để trang luôn sẵn ở http://127.0.0.1:8792
# và mở được từ xa qua quantri4buoc.david.vn (đường hầm Cloudflare, automation/remote-access/install-tunnel.sh).
# Dùng: bash automation/remote-access/install-four-steps-service.sh [thư mục dự án, mặc định ~/Documents/1-career/four-steps-work]
# Trang chỉ nhận tên máy trên máy và tên miền quantri4buoc trên các tên miền trong danh sách (cờ --allowed-host); yêu cầu ghi qua tên miền công khai phải có Origin https đúng tên miền.
# Trang chạy bản mẫu (cờ --demo, cơ sở dữ liệu riêng data/demo.sqlite3) như David đang dùng thử.
# Gỡ: launchctl bootout gui/$(id -u)/com.david.four-steps-work && rm ~/Library/LaunchAgents/com.david.four-steps-work.plist
set -euo pipefail
FOLDER="${1:-$HOME/Documents/1-career/four-steps-work}"
[ -f "$FOLDER/run.py" ] || { echo "Không thấy $FOLDER/run.py: máy này chưa có dự án Quản trị 4 bước." >&2; exit 1; }
LABEL="com.david.four-steps-work"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
PYTHON="$(command -v python3)"
LOG="$HOME/Library/Logs/four-steps-work.log"
PORT=8792
# david.vn là tên miền chính; nhanviec.vn là tên miền cũ, giữ tới khi David đồng ý bỏ (cùng danh sách với install-tunnel.sh).
ALLOWED_HOSTS=("quantri4buoc.david.vn" "quantri4buoc.nhanviec.vn")
HOST_ARGUMENTS=""
for host in "${ALLOWED_HOSTS[@]}"; do HOST_ARGUMENTS="$HOST_ARGUMENTS<string>--allowed-host</string><string>$host</string>"; done
cat > "$PLIST" <<PLIST_CONTENT
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PYTHON</string><string>-I</string><string>$FOLDER/run.py</string><string>--demo</string><string>--port</string><string>$PORT</string>$HOST_ARGUMENTS</array>
  <key>WorkingDirectory</key><string>$FOLDER</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST_CONTENT
# Tắt bản đang chạy tay (nếu có) để lịch tự chạy giữ cổng.
pkill -f "$FOLDER/run.py" 2>/dev/null || pkill -f "run.py --demo" 2>/dev/null || true
sleep 1
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
for attempt in 1 2 3 4 5; do
  launchctl bootstrap "gui/$(id -u)" "$PLIST" 2>/dev/null && break
  [ "$attempt" = 5 ] && { echo "Chưa nạp được dịch vụ $LABEL." >&2; exit 1; }
  sleep 2
done
sleep 2
CODE="$(curl -s -o /dev/null -m 10 -w "%{http_code}" "http://127.0.0.1:$PORT/login")" || CODE="lỗi kết nối"
echo "Quản trị 4 bước trả mã $CODE ở http://127.0.0.1:$PORT/login"
[ "$CODE" = "200" ] || { echo "Trang chưa sẵn sàng (cần mã 200), xem nhật ký $LOG." >&2; exit 1; }
