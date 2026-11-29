#!/bin/bash
# Cài bot Sổ nhớ (chạy lại bao nhiêu lần cũng được, không ghi đè dữ liệu).
set -e
GOC="$(cd "$(dirname "$0")" && pwd)"
DATA="$HOME/Documents/2-personal/notebook-bot"
NHAN="com.david.notebook-bot"
PLIST="$HOME/Library/LaunchAgents/$NHAN.plist"

mkdir -p "$DATA/inbox" "$DATA/work-log" "$DATA/.claude" "$DATA/.status" "$HOME/.claude/channels/so-tay"
cp "$GOC/bot-rules.md" "$DATA/CLAUDE.md"
cp "$GOC/settings.json" "$DATA/.claude/settings.json"

tao() { [ -e "$DATA/$1" ] || printf '%s\n\n' "$2" > "$DATA/$1"; }
tao task-list.md "# Việc cần làm"
tao appointments.md "# Lịch/hẹn"
tao ideas.md "# Ý tưởng"
tao contacts.md "# Người"
tao knowledge.md "# Kiến thức"
tao task-reminder.md "# Nhắc đúng giờ (múi giờ của Mac)"
tao finance.md "# Tài chính (nhập · xuất · tồn)"
tao groups.md "# Các nhóm của Sổ nhớ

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
p = os.path.expanduser("~/.claude.json"); d = json.load(open(p))
d.setdefault("projects", {}).setdefault(sys.argv[1], {})["hasTrustDialogAccepted"] = True
json.dump(d, open(p + ".tmp", "w"), indent=2); os.replace(p + ".tmp", p)
PY

chmod +x "$GOC/bot-watchdog.sh"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$NHAN</string>
  <key>ProgramArguments</key><array><string>/usr/bin/screen</string><string>-DmS</string><string>notebook-bot-watchdog</string><string>/bin/bash</string><string>$GOC/bot-watchdog.sh</string></array>
  <key>ProcessType</key><string>Interactive</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardErrorPath</key><string>$DATA/.status/launchd.err</string>
</dict></plist>
EOF
launchctl bootout "gui/$(id -u)/$NHAN" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Đã cài. Dữ liệu: $DATA · xem phiên bot: screen -r notebook-bot (thoát: Ctrl-A rồi D)"
