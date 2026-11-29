#!/bin/bash
# Chuyển một máy đã cài bộ não trước đợt đổi tên sang tiếng Anh (lá A11, 29/11/2026) sang tên mới. Chạy một lần trên máy đó
# (Windows thì trong WSL), chạy lại nhiều lần không sao:
#   bash automation/rename/migrate-device.sh [--video-only]
# Việc làm: kéo bản mới; đổi tên thư mục trạng thái và bộ nhớ đệm trên máy; đổi tên dự án trong ~/Movies và kho phiếu việc theo
# knowledge-base/rename-table.md; cài lại hook, lối tắt skill, bộ nhớ (install-brain.sh) và Codex nếu có. Không đụng thư mục riêng
# của David (~/Documents/1-…, ~/Documents/2-…) và thư mục khoá bot (~/.claude/channels/).
set -uo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
VAI=""; [ "${1:-}" = "--video-only" ] && VAI="--video-only"
[ "$(uname)" = Darwin ] || VAI="--video-only"
cd "$REPO" && git pull -q --rebase --autostash origin main || echo "⚠ Chưa kéo được bản mới, vẫn đổi tên trên máy theo bản đang có"

doi() {   # doi <tên cũ> <tên mới>: đổi khi tên cũ còn và tên mới chưa có
  if [ -e "$1" ] && [ ! -e "$2" ]; then mv "$1" "$2" && echo "  $1 → $2"; fi
}
echo "Đổi tên trạng thái trên máy:"
doi "$HOME/.local/share/phieu-viec" "$HOME/.local/share/work-ticket"
doi "$HOME/.claude/hoc-lien-tuc" "$HOME/.claude/continuous-learning"
doi "$HOME/.claude/vai-may" "$HOME/.claude/machine-role"
doi "$HOME/.cache/dung-video-theo-phong-cach" "$HOME/.cache/edit-video-by-style"
doi "$HOME/.cache/edit-video-by-style/mat-venv" "$HOME/.cache/edit-video-by-style/face-venv"
doi "$HOME/.cache/edit-video-by-style/khuon-mat" "$HOME/.cache/edit-video-by-style/faces"
doi "$HOME/Movies/cho-dang" "$HOME/Movies/ready-to-post"
doi "$HOME/Movies/tai-ve" "$HOME/Movies/downloads"
[ -f "$HOME/.claude/machine-role" ] && sed -i.bak -e 's/^chi-video$/video-only/' -e 's/^chinh$/main/' "$HOME/.claude/machine-role" && rm -f "$HOME/.claude/machine-role.bak"
grep -qx video-only "$HOME/.claude/machine-role" 2>/dev/null && VAI="--video-only"   # máy đã ghi vai chỉ dựng video thì giữ vai đó

echo "Đổi tên dự án và kho phiếu theo bảng:"
for d in "$HOME/Movies" "$HOME/.local/share/work-ticket" "$HOME/.claude/continuous-learning"; do
  [ -d "$d" ] && python3 -I "$REPO/automation/rename/rename.py" "$REPO/knowledge-base/rename-table.md" "$d" --apply 2>&1 | tail -1
done
python3 -I "$REPO/automation/rename/migrate-tickets.py"   # mã lá, mã bước của phiếu cũ và sổ phiếu mở

# Thư mục repo đổi tên bo-nao-david thành brain-david (David 29/11/2026), địa chỉ GitHub cũng đổi theo  # keep-old-name
if [ "$(basename "$REPO")" = bo-nao-david ] && [ ! -e "$(dirname "$REPO")/brain-david" ]; then  # keep-old-name
  mv "$REPO" "$(dirname "$REPO")/brain-david" && REPO="$(dirname "$REPO")/brain-david" && cd "$REPO" && echo "  thư mục repo → $REPO"
fi
git -C "$REPO" remote get-url origin | grep -q "/bo-nao-david\.git$" && git ls-remote -q https://github.com/Covandieuhanh/brain-david.git HEAD >/dev/null 2>&1 && git -C "$REPO" remote set-url origin https://github.com/Covandieuhanh/brain-david.git  # keep-old-name
doi "$HOME/.bo-nao-david" "$HOME/.brain-david"  # keep-old-name

echo "Cài lại hook, lối tắt skill, bộ nhớ:"
bash "$REPO/automation/install-brain.sh" "$REPO" $VAI | tail -3
[ -d "$HOME/.codex" ] && python3 -I "$REPO/automation/codex/install-codex.py" | tail -1
[ -n "$VAI" ] && echo "Máy chỉ dựng video: chạy tiếp bash $REPO/automation/other-devices/install-video-tools.sh (dựng lại môi trường dò mặt nếu thiếu)"
echo "Xong. Mở phiên mới; Codex thì vào /hooks chọn Trust cho hook mới."
