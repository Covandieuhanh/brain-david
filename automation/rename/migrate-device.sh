#!/bin/bash
# Chuyển một máy đã cài bộ não trước đợt đổi tên sang tiếng Anh (quy trình đặt tên và đổi tên, mã A11, 29/11/2026) sang tên mới. Chạy một lần trên máy đó
# (Windows thì trong WSL), chạy lại nhiều lần không sao:
#   bash automation/rename/migrate-device.sh [--video-only]
# Việc làm: kéo bản mới; đổi tên thư mục trạng thái và bộ nhớ đệm trên máy; đổi tên dự án trong ~/Movies và kho phiếu việc theo
# knowledge-base/rename-table.md; đổi tên hai thư mục riêng của David nếu máy có (1-career, 2-personal, sổ nhớ notebook-bot; tên bên
# trong do bảng riêng trên Mac chính lo); cài lại hook, lối tắt skill, bộ nhớ (install-brain.sh) và Codex nếu có. Không can thiệp vào thư mục
# khoá bot (~/.claude/channels/).
set -uo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
ROLE_FLAG=""; [ "${1:-}" = "--video-only" ] && ROLE_FLAG="--video-only"
[ "$(uname)" = Darwin ] || ROLE_FLAG="--video-only"
# Kho nhật ký phiên trên máy: chuyển TRƯỚC khi kéo bản mới, vì hook nhật ký chạy mã mới ngay và tự tạo kho mới với mã máy mới.
# Đã có cả hai kho thì gộp: giữ mã máy cũ, chép nhật ký cũ sang, kho cũ vào Thùng rác (máy không có Thùng rác thì cất trong kho mới, thư mục old-state-<ngày giờ>).
OLD_STATE="$HOME/.bo-nao-david"; NEW_STATE="$HOME/.brain-david"  # keep-old-name
if [ -d "$OLD_STATE" ]; then
  if [ ! -e "$NEW_STATE" ]; then mv "$OLD_STATE" "$NEW_STATE"
  else
    mkdir -p "$NEW_STATE/work-log"
    for log_directory in "$OLD_STATE"/work-log/*; do [ -e "$log_directory" ] || continue
      if [ -e "$NEW_STATE/work-log/$(basename "$log_directory")" ]; then cp -Rn "$log_directory/" "$NEW_STATE/work-log/$(basename "$log_directory")/"; else mv "$log_directory" "$NEW_STATE/work-log/"; fi
    done
    [ -f "$OLD_STATE/device" ] && cp "$OLD_STATE/device" "$NEW_STATE/device"
    if [ -d "$HOME/.Trash" ]; then mv "$OLD_STATE" "$HOME/.Trash/bo-nao-david-state-$(date +%Y%m%d%H%M%S)"; else mv "$OLD_STATE" "$NEW_STATE/old-state-$(date +%Y%m%d%H%M%S)"; fi  # keep-old-name
  fi
  echo "  kho nhật ký phiên → $NEW_STATE"
fi
cd "$REPO" && git pull -q --rebase --autostash origin main || echo "⚠ Chưa kéo được bản mới, vẫn đổi tên trên máy theo bản đang có"

rename_if_present() {   # rename_if_present <tên cũ> <tên mới>: đổi khi tên cũ còn và tên mới chưa có
  if [ -e "$1" ] && [ ! -e "$2" ]; then mv "$1" "$2" && echo "  $1 → $2"; fi
}
echo "Đổi tên trạng thái trên máy:"
rename_if_present "$HOME/.local/share/phieu-viec" "$HOME/.local/share/work-ticket"
rename_if_present "$HOME/.local/share/work-ticket/dat.jsonl" "$HOME/.local/share/work-ticket/passed.jsonl"   # keep-old-name
rename_if_present "$HOME/.claude/hoc-lien-tuc" "$HOME/.claude/continuous-learning"
rename_if_present "$HOME/.claude/vai-may" "$HOME/.claude/machine-role"
rename_if_present "$HOME/.cache/dung-video-theo-phong-cach" "$HOME/.cache/edit-video-by-style"
rename_if_present "$HOME/.cache/edit-video-by-style/mat-venv" "$HOME/.cache/edit-video-by-style/face-venv"
rename_if_present "$HOME/.cache/edit-video-by-style/khuon-mat" "$HOME/.cache/edit-video-by-style/faces"
rename_if_present "$HOME/Movies/cho-dang" "$HOME/Movies/ready-to-post"
rename_if_present "$HOME/Movies/tai-ve" "$HOME/Movies/downloads"
rename_if_present "$HOME/Documents/1-nghe-nghiep" "$HOME/Documents/1-career"   # keep-old-name
rename_if_present "$HOME/Documents/2-ca-nhan" "$HOME/Documents/2-personal"   # keep-old-name
rename_if_present "$HOME/Documents/2-personal/so-tay" "$HOME/Documents/2-personal/notebook-bot"   # keep-old-name
rename_if_present "$HOME/Documents/bo-nao-veltrix" "$HOME/Documents/brain-veltrix"   # keep-old-name
[ -f "$HOME/.claude/machine-role" ] && sed -i.backup -e 's/^chi-video$/video-only/' -e 's/^chinh$/main/' "$HOME/.claude/machine-role" && rm -f "$HOME/.claude/machine-role.backup"
grep -qx video-only "$HOME/.claude/machine-role" 2>/dev/null && ROLE_FLAG="--video-only"   # máy đã ghi vai chỉ dựng video thì giữ vai đó

echo "Đổi tên dự án và kho phiếu theo bảng:"
for directory in "$HOME/Movies" "$HOME/.local/share/work-ticket" "$HOME/.claude/continuous-learning"; do
  [ -d "$directory" ] && python3 -I "$REPO/automation/rename/rename.py" "$REPO/knowledge-base/rename-table.md" "$directory" --apply 2>&1 | tail -1
done
# Đợt đổi tên trong mã ngày 01/12/2026: dấu xuất của dự án video, sổ tín hiệu tự học, mốc máy gom, trạng thái bot sang khoá tiếng Anh
find "$HOME/Movies/videos" -maxdepth 6 -path "*/checks/export-stamp.json" 2>/dev/null | while read -r stamp; do python3 -I "$REPO/automation/rename/migrate-export-stamp.py" "$stamp" --write >/dev/null; done
python3 -I "$REPO/automation/rename/migrate-signals.py" 2>/dev/null || true
# Kho nhật ký phiên: chép dự phòng bằng bản sao nhân bản (không tốn thêm dung lượng trên APFS) rồi đổi khoá tiếng Việt cũ sang khoá tiếng Anh.
if [ -d "$NEW_STATE/work-log" ] && python3 -I "$REPO/automation/rename/migrate-work-log.py" --dry-run | grep -qv ' 0 tệp'; then
  BACKUP_DIRECTORY="$HOME/.Trash"; [ -d "$BACKUP_DIRECTORY" ] || BACKUP_DIRECTORY="$NEW_STATE"
  cp -cR "$NEW_STATE/work-log" "$BACKUP_DIRECTORY/work-log-before-key-rename-$(date +%Y%m%d%H%M%S)" 2>/dev/null || cp -R "$NEW_STATE/work-log" "$BACKUP_DIRECTORY/work-log-before-key-rename-$(date +%Y%m%d%H%M%S)"
  python3 -I "$REPO/automation/rename/migrate-work-log.py"
fi
python3 -I "$REPO/automation/rename/migrate-collection-milestone.py" 2>/dev/null || true
[ -f "$REPO/automation/notebook-bot/migrate-state.py" ] && python3 -I "$REPO/automation/notebook-bot/migrate-state.py" 2>/dev/null || true
python3 -I "$REPO/automation/rename/migrate-tickets.py" --refresh-evidence checks/export-stamp.json   # khoá, mã quy trình, mã bước của phiếu cũ và sổ phiếu mở
# Gom video theo video gốc (David xác nhận hai lần ngày 29/11/2026): tập mới tự vào ~/Movies/videos/<mã video gốc>/<ngày>-<tên>.
# Thư mục kiểu cũ trên máy này thì báo để đưa lên Drive và dọn theo quy trình dọn (automation/videos/README.md), không tự xoá.
old_folders=(); for directory in "$HOME"/Movies/episode-* "$HOME/Movies/ready-to-post" "$HOME/Movies/vlog" "$HOME/Movies/self-filmed-video"; do [ -d "$directory" ] && old_folders+=("$directory"); done
if (( ${#old_folders[@]} )); then echo "⚠ Còn thư mục video kiểu cũ (trước khi gom theo video gốc):"; printf '   %s\n' "${old_folders[@]}"; echo "   → làm theo automation/videos/README.md: lập bảng ánh xạ, chạy group-by-source.py, kiểm khớp rồi mới xoá."; fi

# Thư mục repo đổi tên bo-nao-david thành brain-david (David 29/11/2026), địa chỉ GitHub cũng đổi theo  # keep-old-name
if [ "$(basename "$REPO")" = "bo-nao-david" ] && [ ! -e "$(dirname "$REPO")/brain-david" ]; then  # keep-old-name
  mv "$REPO" "$(dirname "$REPO")/brain-david" && REPO="$(dirname "$REPO")/brain-david" && cd "$REPO" && echo "  thư mục repo → $REPO"
fi
OLD_URL="$(git -C "$REPO" remote get-url origin 2>/dev/null)"; NEW_URL="$(printf '%s' "$OLD_URL" | sed -E 's#([/:]Covandieuhanh/)bo-nao-david(\.git)?$#\1brain-david.git#')"  # keep-old-name
[ "$NEW_URL" != "$OLD_URL" ] && git ls-remote -q "https://github.com/Covandieuhanh/brain-david.git" HEAD >/dev/null 2>&1 && git -C "$REPO" remote set-url origin "$NEW_URL" && echo "  địa chỉ GitHub → $NEW_URL"

echo "Cài lại hook, lối tắt skill, bộ nhớ:"
bash "$REPO/automation/install-brain.sh" "$REPO" $ROLE_FLAG | tail -3
[ -d "$HOME/.codex" ] && python3 -I "$REPO/automation/codex/install-codex.py" | tail -1
[ -n "$ROLE_FLAG" ] && echo "Máy chỉ dựng video: chạy tiếp bash $REPO/automation/other-devices/install-video-tools.sh (dựng lại môi trường dò mặt nếu thiếu)"
echo "Xong. Mở phiên mới; Codex thì vào /hooks chọn Trust cho hook mới."
