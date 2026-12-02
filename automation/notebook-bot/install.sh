#!/bin/bash
# Cài bot Sổ nhớ (chạy lại bao nhiêu lần cũng được, không ghi đè dữ liệu).
set -e
SCRIPT_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"
DATA="$HOME/Documents/2-personal/notebook-bot"
LABEL="com.david.notebook-bot"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

mkdir -p "$DATA/inbox" "$DATA/work-log" "$DATA/.claude" "$DATA/.status" "$HOME/.claude/channels/so-tay"
cp "$SCRIPT_DIRECTORY/bot-rules.md" "$DATA/CLAUDE.md"
cp "$SCRIPT_DIRECTORY/settings.json" "$DATA/.claude/settings.json"
# Môi trường Python riêng có thư viện Telethon: find-large-file.py tải tệp trên 20 MB qua giao thức gốc Telegram.
ENVIRONMENT_DIRECTORY="$HOME/.local/share/notebook-bot-environment"
[ -x "$ENVIRONMENT_DIRECTORY/bin/python" ] || { python3 -m venv "$ENVIRONMENT_DIRECTORY" && "$ENVIRONMENT_DIRECTORY/bin/pip" install -q telethon cryptg; } || echo "Chưa cài được Telethon: tệp trên 20 MB chỉ tìm được trên Mac"

create_file() { [ -e "$DATA/$1" ] || printf '%s\n\n' "$2" > "$DATA/$1"; }
create_file task-list.md "# Việc cần làm"
create_file appointments.md "# Lịch/hẹn"
create_file ideas.md "# Ý tưởng"
create_file contacts.md "# Người"
create_file knowledge.md "# Kiến thức"
create_file task-reminder.md "# Nhắc đúng giờ (múi giờ của Mac)"
create_file finance.md "# Tài chính (nhập · xuất · tồn)"
create_file groups.md "# Các nhóm của Sổ nhớ

| File | Nhóm |
|---|---|
| task-list.md | Việc cần làm |
| appointments.md | Lịch/hẹn |
| ideas.md | Ý tưởng |
| contacts.md | Người |
| knowledge.md | Kiến thức |
| work-log/<YYYY-MM>.md | Nhật ký |
| task-reminder.md | Nhắc đúng giờ |
| finance.md | Tài chính: NHẬP / XUẤT / TỒN |
| inbox/<YYYY-MM>.md | Nguyên văn mọi tin |"

# Tin thư mục để phiên bot không hỏi lúc mở.
python3 - "$DATA" <<'PY'
import json, sys, os
path = os.path.expanduser("~/.claude.json"); config = json.load(open(path))
config.setdefault("projects", {}).setdefault(sys.argv[1], {})["hasTrustDialogAccepted"] = True
json.dump(config, open(path + ".temporary", "w"), indent=2); os.replace(path + ".temporary", path)
PY

chmod +x "$SCRIPT_DIRECTORY/bot-watchdog.sh"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>/usr/bin/screen</string><string>-DmS</string><string>notebook-bot-watchdog</string><string>/bin/bash</string><string>$SCRIPT_DIRECTORY/bot-watchdog.sh</string></array>
  <key>ProcessType</key><string>Interactive</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardErrorPath</key><string>$DATA/.status/launchd-error.log</string>
</dict></plist>
EOF
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Đã cài. Dữ liệu: $DATA · xem phiên bot: screen -r notebook-bot (thoát: Ctrl-A rồi D)"
