#!/bin/bash
# Máy canh trang Facebook của David: máy canh bot (automation/notebook-bot/bot-watchdog.sh) gọi 30 phút một lần, khi Mac thức và có mạng.
# 1. Quét bình luận mới bằng Graph API (không tốn Claude). Có bình luận chờ thì mở một phiên Claude theo lịch
#    (automation/schedule/run-schedule.sh facebook-page-comments) để trả lời theo giọng David hoặc chuyển David quyết.
# 2. Hẹn giờ các bài David đã duyệt mà trước đây quá xa (Facebook chỉ nhận hẹn trong khoảng 28 ngày).
# 3. Từ 21:00, mỗi ngày một lần: gửi David bản báo cuối ngày qua bot Telegram.
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
REPOSITORY="$(cd "$(dirname "$0")/../.." && pwd)"
TOOL="python3 -I $REPOSITORY/automation/facebook-page/facebook-page.py"
DATA="$HOME/Documents/1-career/facebook-page-management/data"
mkdir -p "$DATA"; echo "$(date '+%F %T') chạy máy canh" >> "$DATA/watch.log"

# Phiên trả lời bình luận lần trước còn chạy thì chờ lượt sau, không quét để khỏi giao trùng.
if ! screen -ls 2>/dev/null | grep -q '\.schedule-facebook-page-comments[[:space:]]'; then
  PENDING=$($TOOL comments 2>>"$DATA/watch.log" | python3 -c 'import json,sys
try: print(len(json.load(sys.stdin)))
except Exception: print(0)')
  if [ "${PENDING:-0}" -gt 0 ]; then
    echo "$(date '+%F %T') có $PENDING bình luận chờ, mở phiên trả lời" >> "$DATA/watch.log"
    bash "$REPOSITORY/automation/schedule/run-schedule.sh" facebook-page-comments >> "$DATA/watch.log" 2>&1
  fi
fi

$TOOL schedule-due >> "$DATA/watch.log" 2>&1

TODAY=$(date +%F)
REPORTED=$(python3 -c "import json;print(json.load(open('$DATA/state.json')).get('evening_report_date',''))" 2>/dev/null)
if [ "$(date +%H)" -ge 21 ] && [ "$REPORTED" != "$TODAY" ]; then
  $TOOL evening-report --send >> "$DATA/watch.log" 2>&1
fi
