#!/bin/bash
# Chuyển một máy đã cài bộ não trước đợt đổi tên sang tiếng Anh (quy trình đặt tên và đổi tên, mã A11, 29/11/2026) sang tên mới. Chạy một lần trên máy đó
# (Windows thì trong WSL), chạy lại nhiều lần không sao:
#   bash automation/rename/migrate-device.sh [--video-only]
# Việc làm: kéo bản mới; đổi tên thư mục trạng thái và bộ nhớ đệm trên máy; đổi tên dự án trong ~/Movies và kho phiếu việc theo
# knowledge-base/rename-table.md; đổi tên hai thư mục riêng của David nếu máy có (1-career, 2-personal, sổ nhớ notebook-bot; tên bên
# trong do bảng riêng trên Mac chính lo); cài lại hook, lối tắt skill, bộ nhớ (install-brain.sh) và Codex nếu có. Không đụng thư mục
# khoá bot (~/.claude/channels/).
set -uo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
VAI=""; [ "${1:-}" = "--video-only" ] && VAI="--video-only"
[ "$(uname)" = Darwin ] || VAI="--video-only"
# Kho nhật ký phiên trên máy: chuyển TRƯỚC khi kéo bản mới, vì hook nhật ký chạy mã mới ngay và tự tạo kho mới với mã máy mới.
# Đã có cả hai kho thì gộp: giữ mã máy cũ, chép nhật ký cũ sang, kho cũ vào Thùng rác (máy không có Thùng rác thì cất trong kho mới, thư mục old-state-<ngày giờ>).
CU_TT="$HOME/.bo-nao-david"; MOI_TT="$HOME/.brain-david"  # keep-old-name
if [ -d "$CU_TT" ]; then
  if [ ! -e "$MOI_TT" ]; then mv "$CU_TT" "$MOI_TT"
  else
    mkdir -p "$MOI_TT/work-log"
    for d in "$CU_TT"/work-log/*; do [ -e "$d" ] || continue
      if [ -e "$MOI_TT/work-log/$(basename "$d")" ]; then cp -Rn "$d/" "$MOI_TT/work-log/$(basename "$d")/"; else mv "$d" "$MOI_TT/work-log/"; fi
    done
    [ -f "$CU_TT/device" ] && cp "$CU_TT/device" "$MOI_TT/device"
    if [ -d "$HOME/.Trash" ]; then mv "$CU_TT" "$HOME/.Trash/bo-nao-david-state-$(date +%Y%m%d%H%M%S)"; else mv "$CU_TT" "$MOI_TT/old-state-$(date +%Y%m%d%H%M%S)"; fi  # keep-old-name
  fi
  echo "  kho nhật ký phiên → $MOI_TT"
fi
cd "$REPO" && git pull -q --rebase --autostash origin main || echo "⚠ Chưa kéo được bản mới, vẫn đổi tên trên máy theo bản đang có"

doi() {   # doi <tên cũ> <tên mới>: đổi khi tên cũ còn và tên mới chưa có
  if [ -e "$1" ] && [ ! -e "$2" ]; then mv "$1" "$2" && echo "  $1 → $2"; fi
}
echo "Đổi tên trạng thái trên máy:"
doi "$HOME/.local/share/phieu-viec" "$HOME/.local/share/work-ticket"
doi "$HOME/.local/share/work-ticket/dat.jsonl" "$HOME/.local/share/work-ticket/passed.jsonl"   # keep-old-name
doi "$HOME/.claude/hoc-lien-tuc" "$HOME/.claude/continuous-learning"
doi "$HOME/.claude/vai-may" "$HOME/.claude/machine-role"
doi "$HOME/.cache/dung-video-theo-phong-cach" "$HOME/.cache/edit-video-by-style"
doi "$HOME/.cache/edit-video-by-style/mat-venv" "$HOME/.cache/edit-video-by-style/face-venv"
doi "$HOME/.cache/edit-video-by-style/khuon-mat" "$HOME/.cache/edit-video-by-style/faces"
doi "$HOME/Movies/cho-dang" "$HOME/Movies/ready-to-post"
doi "$HOME/Movies/tai-ve" "$HOME/Movies/downloads"
doi "$HOME/Documents/1-nghe-nghiep" "$HOME/Documents/1-career"   # keep-old-name
doi "$HOME/Documents/2-ca-nhan" "$HOME/Documents/2-personal"   # keep-old-name
doi "$HOME/Documents/2-personal/so-tay" "$HOME/Documents/2-personal/notebook-bot"   # keep-old-name
doi "$HOME/Documents/bo-nao-veltrix" "$HOME/Documents/brain-veltrix"   # keep-old-name
[ -f "$HOME/.claude/machine-role" ] && sed -i.bak -e 's/^chi-video$/video-only/' -e 's/^chinh$/main/' "$HOME/.claude/machine-role" && rm -f "$HOME/.claude/machine-role.bak"
grep -qx video-only "$HOME/.claude/machine-role" 2>/dev/null && VAI="--video-only"   # máy đã ghi vai chỉ dựng video thì giữ vai đó

echo "Đổi tên dự án và kho phiếu theo bảng:"
for d in "$HOME/Movies" "$HOME/.local/share/work-ticket" "$HOME/.claude/continuous-learning"; do
  [ -d "$d" ] && python3 -I "$REPO/automation/rename/rename.py" "$REPO/knowledge-base/rename-table.md" "$d" --apply 2>&1 | tail -1
done
python3 -I "$REPO/automation/rename/migrate-tickets.py"   # mã quy trình, mã bước của phiếu cũ và sổ phiếu mở
# Gom video theo video gốc (David xác nhận hai lần ngày 29/11/2026): tập mới tự vào ~/Movies/videos/<mã video gốc>/<ngày>-<tên>.
# Thư mục kiểu cũ trên máy này thì báo để đưa lên Drive và dọn theo quy trình dọn (automation/videos/README.md), không tự xoá.
cu=(); for d in "$HOME"/Movies/episode-* "$HOME/Movies/ready-to-post" "$HOME/Movies/vlog" "$HOME/Movies/self-filmed-video"; do [ -d "$d" ] && cu+=("$d"); done
if (( ${#cu[@]} )); then echo "⚠ Còn thư mục video kiểu cũ (trước khi gom theo video gốc):"; printf '   %s\n' "${cu[@]}"; echo "   → làm theo automation/videos/README.md: lập bảng ánh xạ, chạy group-by-source.py, kiểm khớp rồi mới xoá."; fi

# Thư mục repo đổi tên bo-nao-david thành brain-david (David 29/11/2026), địa chỉ GitHub cũng đổi theo  # keep-old-name
if [ "$(basename "$REPO")" = bo-nao-david ] && [ ! -e "$(dirname "$REPO")/brain-david" ]; then  # keep-old-name
  mv "$REPO" "$(dirname "$REPO")/brain-david" && REPO="$(dirname "$REPO")/brain-david" && cd "$REPO" && echo "  thư mục repo → $REPO"
fi
CU_URL="$(git -C "$REPO" remote get-url origin 2>/dev/null)"; MOI_URL="$(printf '%s' "$CU_URL" | sed -E 's#([/:]Covandieuhanh/)bo-nao-david(\.git)?$#\1brain-david.git#')"  # keep-old-name
[ "$MOI_URL" != "$CU_URL" ] && git ls-remote -q https://github.com/Covandieuhanh/brain-david.git HEAD >/dev/null 2>&1 && git -C "$REPO" remote set-url origin "$MOI_URL" && echo "  địa chỉ GitHub → $MOI_URL"

echo "Cài lại hook, lối tắt skill, bộ nhớ:"
bash "$REPO/automation/install-brain.sh" "$REPO" $VAI | tail -3
[ -d "$HOME/.codex" ] && python3 -I "$REPO/automation/codex/install-codex.py" | tail -1
[ -n "$VAI" ] && echo "Máy chỉ dựng video: chạy tiếp bash $REPO/automation/other-devices/install-video-tools.sh (dựng lại môi trường dò mặt nếu thiếu)"
echo "Xong. Mở phiên mới; Codex thì vào /hooks chọn Trust cho hook mới."
