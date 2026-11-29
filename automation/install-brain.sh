#!/bin/bash
# Cài bộ não vào máy cho Claude Code: biến repo này thành bản DUY NHẤT trên máy.
# ~/.claude/david.md, CLAUDE.md, các skill, thư mục bộ nhớ và sổ danh mục được thay bằng LỐI TẮT trỏ vào repo,
# nên sửa ở máy là sửa trong repo; sync.sh chỉ còn kéo về / đẩy lên GitHub (2 chiều).
# Bản cũ trên máy được sao lưu trước khi thay. Chạy lại nhiều lần không sao.
# Dùng: bash automation/install-brain.sh [thư mục dự án sẽ mở Claude Code] [--video-only]   (mặc định: chính repo này)
#   --video-only: máy chỉ dựng video (Windows qua WSL2, Mac khác; David 20/11/2026) — đồng bộ 2 chiều như Mac chính, nhưng không cài
#   bot Telegram, lịch tự chạy, trang xem kết quả. Máy không phải Mac tự bật chế độ này. Công cụ dựng: automation/other-devices/install-video-tools.sh
set -euo pipefail
[ "${BRAIN_TEST_SANDBOX:-}" = 1 ] && { echo "Bỏ qua: đang trong lượt thử AI (BRAIN_TEST_SANDBOX=1), không cài vào máy thật."; exit 0; }
REPO="$(cd "$(dirname "$0")/.." && pwd)"
CL="$HOME/.claude"
CHI_VIDEO=0; DU_AN=""
for a in "$@"; do case "$a" in --codex) :;; --video-only) CHI_VIDEO=1;; *) DU_AN="$a";; esac; done
[ "$(uname)" = Darwin ] || CHI_VIDEO=1
DU_AN="${DU_AN:-$REPO}"
DU_AN="$(cd "$DU_AN" && pwd)"
SAO_LUU="$CL/backups/before-brain-install-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$CL/skills" "$SAO_LUU"

# Thay $2 (đường dẫn trên máy) bằng lối tắt tới $1 (trong repo); bản cũ chuyển vào sao lưu.
lien_ket() {
  local dich="$1" cho="$2"
  [ -e "$dich" ] || return 0          # tệp đích không có (đã đổi hoặc bỏ) → bỏ qua
  [ -L "$cho" ] && [ "$(readlink "$cho")" = "$dich" ] && return 0
  if [ -e "$cho" ] || [ -L "$cho" ]; then mv "$cho" "$SAO_LUU/$(basename "$cho")-$RANDOM"; fi
  mkdir -p "$(dirname "$cho")"
  ln -s "$dich" "$cho"
  echo "  $cho → $dich"
}

# Cài bộ não cho Codex (mọi skill dùng chung, chỉ dẫn toàn cục, hook phiếu việc), không cài bot hay hook của Claude.
if [ "${1:-}" = "--codex" ]; then
  python3 -I "$REPO/automation/codex/install-codex.py"; exit $?
fi

echo "Lối tắt vào repo:"
lien_ket "$REPO/knowledge-base/global-instructions.md" "$CL/CLAUDE.md"
lien_ket "$REPO/knowledge-base/david.md" "$CL/david.md"
lien_ket "$REPO" "$CL/brain"   # gốc bộ não: CLAUDE.md nạp @~/.claude/brain/AGENTS.md, đường dẫn giống nhau ở mọi máy
for s in video-production productize requirements-gathering browser-control scroll-page-design restructure message-digest continuous-learning; do
  lien_ket "$REPO/skills/$s" "$CL/skills/$s"
done
# Lối tắt để Claude nhận lệnh /<tên skill>
for s in cut-highlights multichannel-distribution analyze-reference-video edit-podcast edit-video-by-style; do
  lien_ket "$REPO/skills/video-production/$s" "$CL/skills/$s"
done

# Agent dùng chung (mô hình nhỏ cho việc đọc, tìm, tóm tắt)
for a in "$REPO"/agents/*.md; do lien_ket "$a" "$CL/agents/$(basename "$a")"; done

# Bộ nhớ gắn theo đường dẫn dự án (Claude Code đổi mọi ký tự không phải chữ/số thành dấu -)
MA="$(printf '%s' "$DU_AN" | sed 's#[^A-Za-z0-9]#-#g')"
MEM="$CL/projects/$MA/memory"
# Ghi nhớ riêng máy (device-*) đang có thì giữ lại trong repo (không lên GitHub vì .gitignore)
if [ -d "$MEM" ] && [ ! -L "$MEM" ]; then
  for f in "$MEM"/device-*.md; do [ -e "$f" ] && cp -n "$f" "$REPO/knowledge-base/memory/"; done
fi
lien_ket "$REPO/knowledge-base/memory" "$MEM"

# Sổ danh mục
lien_ket "$REPO/projects/content-catalog.md" "$HOME/Movies/_content-catalog/content-catalog.md"

# Hook đồng bộ 2 chiều: đầu phiên kéo về, cuối phiên đẩy lên
if [ $CHI_VIDEO = 1 ]; then
  python3 -I "$REPO/automation/install-hooks.py" "$REPO" --video-only
  echo "video-only" > "$CL/machine-role"     # vai trò máy: các script biết đây là máy chỉ dựng video
else
  python3 -I "$REPO/automation/install-hooks.py" "$REPO"
  echo "main" > "$CL/machine-role"
fi

# Plugin của Claude Code: chỉ Telegram. Mod giao diện đã gỡ hết 13/11/2026 (ghi nhớ rule-no-interface-mods).
if [ $CHI_VIDEO = 0 ] && command -v claude >/dev/null 2>&1; then
  claude plugin install telegram@claude-plugins-official --scope user >/dev/null 2>&1 && echo "Plugin: telegram" || echo "⚠ Chưa cài được telegram"
fi

echo "Xong. Bản cũ (nếu có): $SAO_LUU"
echo "Bộ nhớ gắn với dự án: $DU_AN"
echo "Kiểm tra công cụ dựng video: zsh \"$CL/skills/video-production/edit-video-by-style/scripts/check-environment.sh\""
[ $CHI_VIDEO = 1 ] && echo "Máy chỉ dựng video. Bước tiếp: bash \"$REPO/automation/other-devices/install-video-tools.sh\" rồi zsh \"$REPO/automation/other-devices/check-device.sh\" (bộ thử: Mac đọc từ Drive; máy khác tải bằng link, đặt BO_THU)"
exit 0
