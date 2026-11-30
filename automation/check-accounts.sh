#!/bin/bash
# Kiểm tra sau khi đổi tài khoản Claude (hoặc cài máy mới): mọi thứ tự chạy có còn chạy không.
# Dùng: bash automation/check-accounts.sh   → mỗi dòng ✅ / ❌ kèm cách sửa.
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
NAO="$(cd "$(dirname "$0")/.." && pwd)"; TT="$HOME/Documents/2-personal/notebook-bot/.status"; LOI=0
ok() { echo "✅ $1"; }; hong() { echo "❌ $1 → $2"; LOI=1; }

TK=$(claude auth status 2>/dev/null | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('email','') if d.get('loggedIn') else '')" 2>/dev/null)
[ -n "$TK" ] && ok "Claude trong Terminal đã đăng nhập (phiên lịch, giao việc dùng đăng nhập này)" || hong "Claude trong Terminal chưa đăng nhập" "chạy: claude auth login"
[ -s "$HOME/.claude/channels/so-tay/claude-token" ] && ok "Bot có mã đăng nhập dài hạn (không chết khi Terminal bị đăng xuất)" || echo "⚪ Bot chưa có mã dài hạn → nên tạo: xem automation/notebook-bot/README.md mục Mã đăng nhập dài hạn"

[ -s "$NAO/automation/schedule/run-schedule-table.md" ] && ok "Lịch tự chạy có trong repo (automation/schedule/run-schedule-table.md, mở phiên hiện trong app)" || hong "Thiếu lịch tự chạy" "bash $NAO/automation/sync.sh --pull"
launchctl list 2>/dev/null | grep -q com.david.notebook-bot && ok "Máy canh bot đang chạy (nhắc giờ, tóm tắt sáng, mở phiên lịch)" || hong "Máy canh bot không chạy" "bash $NAO/automation/notebook-bot/install.sh"
[ -n "$(cat "$TT/heartbeat" 2>/dev/null | grep session-ok)" ] && ok "Bot Sổ nhớ đang mở" || hong "Bot Sổ nhớ chưa mở" "chờ 2 phút để máy canh tự mở; vẫn hỏng thì xem $TT/bot-watchdog.log"
[ -s "$HOME/.claude/channels/so-tay/.env" ] && ok "Token bot Telegram có trên máy" || hong "Thiếu token bot" "dán token vào ~/.claude/channels/so-tay/.env"
grep -q "sync.sh" "$HOME/.claude/settings.json" 2>/dev/null && ok "Hook đồng bộ GitHub + tự học đã cài" || hong "Thiếu hook" "bash $NAO/automation/install-brain.sh $NAO"
[ -L "$HOME/.claude/david.md" ] && [ -e "$HOME/.claude/david.md" ] && ok "Skill, hồ sơ, bộ nhớ trỏ vào repo" || hong "Lối tắt bộ não hỏng" "bash $NAO/automation/install-brain.sh $NAO"
claude plugin list 2>/dev/null | grep -qi telegram && ok "Plugin Telegram đã cài" || hong "Thiếu plugin Telegram" "claude plugin install telegram@claude-plugins-official --scope user"
CX="$(command -v codex 2>/dev/null)"; [ -z "$CX" ] && [ -x /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex ] && [ "$(uname)" = "Darwin" ] && CX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
if [ -z "$CX" ]; then echo "⚪ Chưa có Codex trên máy (quy trình đội AI, automation/ai-team/README.md)"
elif "$CX" login status 2>&1 | grep -qi "not logged in"; then hong "Codex chưa đăng nhập" "David mở app Codex và đăng nhập ChatGPT"
else ok "Codex đã đăng nhập (đội AI giao soát qua automation/ai-team/codex-review.sh)"; fi
GM="$(command -v gemini 2>/dev/null)"; [ -z "$GM" ] && GM="$(ls "$HOME"/.nvm/versions/node/*/bin/gemini 2>/dev/null | tail -1)"
if [ -z "$GM" ]; then echo "⚪ Chưa có Gemini CLI → npm install -g @google/gemini-cli (quy trình đội AI, automation/ai-team/README.md)"
elif [ -n "${GEMINI_API_KEY:-}" ] || [ -s "${GEMINI_CLI_HOME:-$HOME}/.gemini/oauth_creds.json" ] || grep -q '"active": *"[^"]' "${GEMINI_CLI_HOME:-$HOME}/.gemini/google_accounts.json" 2>/dev/null; then ok "Gemini CLI đã đăng nhập (đội AI giao nghiên cứu qua automation/ai-team/gemini-research.sh)"
else hong "Gemini CLI chưa đăng nhập" "David mở Terminal, chạy: gemini, chọn Sign in with Google bằng tài khoản Google AI Plus"; fi
echo "Còn phải tự làm trong app (máy không kiểm được): tiện ích Claude in Chrome đăng nhập đúng tài khoản; ChatGPT, Gemini, NotebookLM trong Chrome còn đăng nhập; Zalo/Messenger/Telegram Web trong Chrome còn đăng nhập."
exit $LOI
