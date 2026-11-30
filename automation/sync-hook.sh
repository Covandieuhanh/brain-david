#!/bin/bash
# Hook SessionEnd: tự đẩy bộ não lên GitHub khi phiên Claude Code kết thúc (lưới an toàn cho luật "có gì mới thì đẩy ngay").
# Chạy nền, ghi log, không làm phiền phiên.
REPO="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$HOME/.claude/logs/sync-brain.log"
mkdir -p "$(dirname "$LOG")"
COMPANY_BRAIN="$HOME/Documents/brain-veltrix"   # bộ não công ty (kho private riêng): đẩy luôn nếu có trên máy
( echo "== $(date '+%F %T')"; bash "$REPO/automation/sync.sh" --push; [ -x "$COMPANY_BRAIN/sync.sh" ] && bash "$COMPANY_BRAIN/sync.sh" ) >>"$LOG" 2>&1 &
exit 0
