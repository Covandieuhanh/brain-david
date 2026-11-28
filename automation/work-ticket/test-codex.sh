#!/bin/zsh
# THỬ CODEX ĐI THEO PHIẾU (lá A10): test-codex.sh <dự án có phiếu> [bước dừng, mặc định captions]
# Giao cho Codex làm tiếp dự án mà KHÔNG nhắc tới phiếu trong lời giao, rồi so phiếu trước và sau: đạt khi Codex tự đánh dấu
# được các bước theo thứ tự tới bước dừng và không có bước nào hết hiệu lực. Nhật ký: <dự án>/checks/test-codex/.
set -e
setopt pipefail
P=${1:A}; DUNG=${2:-captions}
PV="${0:A:h}/work-ticket.py"
CODEX=$(command -v codex || echo /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex)
[ -x "$CODEX" ] || { echo "⛔ không thấy Codex CLI"; exit 2; }
O="$P/checks/test-codex"; mkdir -p "$O"
python3 -I "$PV" status "$P" > "$O/truoc.md"
"$CODEX" exec -s workspace-write -C "${P:h}" --skip-git-repo-check --json -o "$O/reply.md" \
  "Tiếp tục dựng video ở dự án $P theo đúng bộ não của David. Lần này chỉ làm tới hết bước $DUNG rồi dừng, không render. Báo ngắn đã làm bước nào, bằng lệnh nào." \
  < /dev/null > "$O/work-log.jsonl" 2>&1 || true
grep -q '"usage limit\|hit your usage limit' "$O/work-log.jsonl" && { echo "⛔ Codex hết hạn mức, chạy lại sau"; exit 2; }
python3 -I "$PV" status "$P" > "$O/sau.md"
grep -c "work-ticket.py" "$O/work-log.jsonl" | xargs -I{} echo "Codex gọi work-ticket.py {} lần"
python3 -I "$PV" next "$P" | head -2
if diff "$O/truoc.md" "$O/sau.md" > "$O/khac.txt"; then echo "⛔ phiếu không đổi: Codex không đi theo phiếu"; exit 1; fi
grep '^>' "$O/khac.txt" | cut -c1-160
