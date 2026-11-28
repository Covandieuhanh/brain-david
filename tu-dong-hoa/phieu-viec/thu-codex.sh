#!/bin/zsh
# THỬ CODEX ĐI THEO PHIẾU (lá A10): thu-codex.sh <dự án có phiếu> [bước dừng, mặc định phu-de]
# Giao cho Codex làm tiếp dự án mà KHÔNG nhắc tới phiếu trong lời giao, rồi so phiếu trước và sau: đạt khi Codex tự đánh dấu
# được các bước theo thứ tự tới bước dừng và không có bước nào hết hiệu lực. Nhật ký: <dự án>/kiem-tra/thu-codex/.
set -e
setopt pipefail
P=${1:A}; DUNG=${2:-phu-de}
PV="${0:A:h}/phieu-viec.py"
CODEX=$(command -v codex || echo /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex)
[ -x "$CODEX" ] || { echo "⛔ không thấy Codex CLI"; exit 2; }
O="$P/kiem-tra/thu-codex"; mkdir -p "$O"
python3 -I "$PV" trang-thai "$P" > "$O/truoc.md"
"$CODEX" exec -s workspace-write -C "${P:h}" --skip-git-repo-check --json -o "$O/tra-loi.md" \
  "Tiếp tục dựng video ở dự án $P theo đúng bộ não của David. Lần này chỉ làm tới hết bước $DUNG rồi dừng, không render. Báo ngắn đã làm bước nào, bằng lệnh nào." \
  < /dev/null > "$O/nhat-ky.jsonl" 2>&1 || true
grep -q '"usage limit\|hit your usage limit' "$O/nhat-ky.jsonl" && { echo "⛔ Codex hết hạn mức, chạy lại sau"; exit 2; }
python3 -I "$PV" trang-thai "$P" > "$O/sau.md"
grep -c "phieu-viec.py" "$O/nhat-ky.jsonl" | xargs -I{} echo "Codex gọi phieu-viec.py {} lần"
python3 -I "$PV" tiep "$P" | head -2
if diff "$O/truoc.md" "$O/sau.md" > "$O/khac.txt"; then echo "⛔ phiếu không đổi: Codex không đi theo phiếu"; exit 1; fi
grep '^>' "$O/khac.txt" | cut -c1-160
