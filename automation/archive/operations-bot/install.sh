#!/bin/bash
# Cài bot Điều hành (chạy lại bao nhiêu lần cũng được). Cần token trước: tạo bot ở @BotFather rồi
#   bash automation/archive/operations-bot/install.sh "<token BotFather đưa>"   (lần sau chạy không cần token)
# Token lưu ở ~/.claude/channels/dieu-hanh/.env (chmod 600, không lên GitHub). Người được nhắn: lấy allowFrom của bot Sổ nhớ.
set -e
SCRIPT_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"
CHANNEL_DIRECTORY="$HOME/.claude/channels/dieu-hanh"
LABEL="com.david.operations-bot"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
STATUS_DIRECTORY="$HOME/Documents/2-personal/notebook-bot/.status"
PYTHON="$(command -v /opt/homebrew/bin/python3 || command -v python3)"
mkdir -p "$CHANNEL_DIRECTORY" "$STATUS_DIRECTORY"; chmod 700 "$CHANNEL_DIRECTORY"

if [ -n "$1" ]; then
  printf 'TELEGRAM_BOT_TOKEN=%s\n' "$1" > "$CHANNEL_DIRECTORY/.env"; chmod 600 "$CHANNEL_DIRECTORY/.env"
  rm -f "$STATUS_DIRECTORY/operations-bot-offset"
fi
[ -s "$CHANNEL_DIRECTORY/.env" ] || { echo "Chưa có token: chạy lại kèm token BotFather đưa."; exit 1; }
TOKEN=$(sed -n 's/^TELEGRAM_BOT_TOKEN=//p' "$CHANNEL_DIRECTORY/.env")
BOT_USERNAME=$(curl -s -m 15 "https://api.telegram.org/bot$TOKEN/getMe" | "$PYTHON" -c 'import json,sys;data=json.load(sys.stdin);print(data["result"]["username"] if data.get("ok") else "")' 2>/dev/null || true)
[ -n "$BOT_USERNAME" ] || { echo "Token không đúng (Telegram từ chối). Kiểm lại token rồi chạy lại."; exit 1; }

cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PYTHON</string><string>-I</string><string>$SCRIPT_DIRECTORY/bot.py</string></array>
  <key>ProcessType</key><string>Interactive</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>30</integer>
  <key>StandardErrorPath</key><string>$STATUS_DIRECTORY/operations-bot-error.log</string>
</dict></plist>
EOF
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"

# Bot Sổ nhớ nhận luật mới (đã chuyển phần điều khiển Claude sang đây): chép luật, tắt phiên bot để máy canh mở lại với luật mới,
# khởi động lại máy canh để chạy bản bot-watchdog.sh mới (nhắc giờ qua Sổ nhớ, canh nhịp bot Điều hành).
DATA="$HOME/Documents/2-personal/notebook-bot"
cp "$SCRIPT_DIRECTORY/../notebook-bot/bot-rules.md" "$DATA/CLAUDE.md"
screen -ls 2>/dev/null | awk '$1 ~ /\.notebook-bot$/ {print $1}' | while read -r id; do screen -S "$id" -X quit; done
launchctl kickstart -k "gui/$(id -u)/com.david.notebook-bot" 2>/dev/null || true
echo "Đã cài bot Điều hành @$BOT_USERNAME. Mở Telegram, nhắn bot /start. Nhật ký: $STATUS_DIRECTORY/operations-bot.log"
