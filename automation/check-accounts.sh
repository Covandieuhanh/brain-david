#!/bin/bash
# Kiểm tra sau khi đổi tài khoản Claude (hoặc cài máy mới): mọi thứ tự chạy có còn chạy không.
# Dùng: bash automation/check-accounts.sh   → mỗi dòng ✅ / ❌ kèm cách sửa.
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
REPO="$(cd "$(dirname "$0")/.." && pwd)"; STATUS_DIRECTORY="$HOME/Documents/2-personal/notebook-bot/.status"; FAILED=0
ok() { echo "✅ $1"; }; fail() { echo "❌ $1 → $2"; FAILED=1; }

ACCOUNT_EMAIL=$(claude auth status 2>/dev/null | python3 -c "import json,sys;data=json.load(sys.stdin);print(data.get('email','') if data.get('loggedIn') else '')" 2>/dev/null)
[ -n "$ACCOUNT_EMAIL" ] && ok "Claude trong Terminal đã đăng nhập (phiên lịch, giao việc dùng đăng nhập này)" || fail "Claude trong Terminal chưa đăng nhập" "chạy: claude auth login"
[ -s "$HOME/.claude/channels/so-tay/claude-token" ] && ok "Bot có mã đăng nhập dài hạn (không chết khi Terminal bị đăng xuất)" || echo "⚪ Bot chưa có mã dài hạn → nên tạo: xem automation/notebook-bot/README.md mục Mã đăng nhập dài hạn"

[ -s "$REPO/automation/schedule/run-schedule-table.md" ] && ok "Lịch tự chạy có trong repo (automation/schedule/run-schedule-table.md, mở phiên hiện trong app)" || fail "Thiếu lịch tự chạy" "bash $REPO/automation/sync.sh --pull"
launchctl list 2>/dev/null | grep -q com.david.notebook-bot && ok "Máy canh bot đang chạy (nhắc giờ, tóm tắt sáng, mở phiên lịch)" || fail "Máy canh bot không chạy" "bash $REPO/automation/notebook-bot/install.sh"
[ -n "$(cat "$STATUS_DIRECTORY/heartbeat" 2>/dev/null | grep session-ok)" ] && ok "Bot Sổ nhớ đang mở" || fail "Bot Sổ nhớ chưa mở" "chờ 2 phút để máy canh tự mở; vẫn hỏng thì xem $STATUS_DIRECTORY/bot-watchdog.log"
[ -s "$HOME/.claude/channels/so-tay/.env" ] && ok "Token bot Telegram có trên máy" || fail "Thiếu token bot" "dán token vào ~/.claude/channels/so-tay/.env"
grep -q "sync.sh" "$HOME/.claude/settings.json" 2>/dev/null && ok "Hook đồng bộ GitHub + tự học đã cài" || fail "Thiếu hook" "bash $REPO/automation/install-brain.sh $REPO"
[ -L "$HOME/.claude/david.md" ] && [ -e "$HOME/.claude/david.md" ] && ok "Skill, hồ sơ, bộ nhớ trỏ vào repo" || fail "Lối tắt bộ não hỏng" "bash $REPO/automation/install-brain.sh $REPO"
claude plugin list 2>/dev/null | grep -qi telegram && ok "Plugin Telegram đã cài" || fail "Thiếu plugin Telegram" "claude plugin install telegram@claude-plugins-official --scope user"
CODEX="$(command -v codex 2>/dev/null)"; [ -z "$CODEX" ] && [ -x /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex ] && [ "$(uname)" = "Darwin" ] && CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
if [ -z "$CODEX" ]; then echo "⚪ Chưa có Codex trên máy (quy trình đội AI, automation/ai-team/README.md)"
elif "$CODEX" login status 2>&1 | grep -qi "not logged in"; then fail "Codex chưa đăng nhập" "David mở app Codex và đăng nhập ChatGPT"
else ok "Codex đã đăng nhập (đội AI giao soát qua automation/ai-team/codex-review.sh)"; fi
GEMINI="$(command -v gemini 2>/dev/null)"; [ -z "$GEMINI" ] && GEMINI="$(ls "$HOME"/.nvm/versions/node/*/bin/gemini 2>/dev/null | tail -1)"
if [ -z "$GEMINI" ]; then echo "⚪ Chưa có Gemini CLI → npm install -g @google/gemini-cli (quy trình đội AI, automation/ai-team/README.md)"
elif [ -n "${GEMINI_API_KEY:-}" ] || [ -s "${GEMINI_CLI_HOME:-$HOME}/.gemini/oauth_creds.json" ] || grep -q '"active": *"[^"]' "${GEMINI_CLI_HOME:-$HOME}/.gemini/google_accounts.json" 2>/dev/null; then ok "Gemini CLI đã đăng nhập (đội AI giao nghiên cứu qua automation/ai-team/gemini-research.sh)"
else fail "Gemini CLI chưa đăng nhập" "David mở Terminal, chạy: gemini, chọn Sign in with Google bằng tài khoản Google AI Plus"; fi
echo "Còn phải tự làm trong app (máy không kiểm được): tiện ích Claude in Chrome đăng nhập đúng tài khoản; ChatGPT, Gemini, NotebookLM trong Chrome còn đăng nhập; Zalo/Messenger/Telegram Web trong Chrome còn đăng nhập."
exit $FAILED
