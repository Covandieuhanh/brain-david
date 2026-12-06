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
CLAUDE_DIRECTORY="$HOME/.claude"
VIDEO_ONLY=0; PROJECT_DIRECTORY=""
for argument in "$@"; do case "$argument" in --codex) :;; --video-only) VIDEO_ONLY=1;; *) PROJECT_DIRECTORY="$argument";; esac; done
[ "$(uname)" = Darwin ] || VIDEO_ONLY=1
PROJECT_DIRECTORY="${PROJECT_DIRECTORY:-$REPO}"
PROJECT_DIRECTORY="$(cd "$PROJECT_DIRECTORY" && pwd)"
BACKUP_DIRECTORY="$CLAUDE_DIRECTORY/backups/before-brain-install-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$CLAUDE_DIRECTORY/skills" "$BACKUP_DIRECTORY"

# Thay $2 (đường dẫn trên máy) bằng lối tắt tới $1 (trong repo); bản cũ chuyển vào sao lưu.
link_into_repo() {
  local target="$1" place="$2"
  [ -e "$target" ] || return 0          # tệp đích không có (đã đổi hoặc bỏ) → bỏ qua
  [ -L "$place" ] && [ "$(readlink "$place")" = "$target" ] && return 0
  if [ -e "$place" ] || [ -L "$place" ]; then mv "$place" "$BACKUP_DIRECTORY/$(basename "$place")-$RANDOM"; fi
  mkdir -p "$(dirname "$place")"
  ln -s "$target" "$place"
  echo "  $place → $target"
}

# Cài bộ não cho Codex (mọi skill dùng chung, chỉ dẫn toàn cục, hook phiếu việc), không cài bot hay hook của Claude.
if [ "${1:-}" = "--codex" ]; then
  python3 -I "$REPO/automation/codex/install-codex.py"; exit $?
fi

echo "Lối tắt vào repo:"
link_into_repo "$REPO/knowledge-base/global-instructions.md" "$CLAUDE_DIRECTORY/CLAUDE.md"
link_into_repo "$REPO/knowledge-base/david.md" "$CLAUDE_DIRECTORY/david.md"
link_into_repo "$REPO" "$CLAUDE_DIRECTORY/brain"   # gốc bộ não: CLAUDE.md nạp @~/.claude/brain/AGENTS.md, đường dẫn giống nhau ở mọi máy
for skill in video-production productize requirements-gathering browser-control scroll-page-design interface-design restructure message-digest continuous-learning; do
  link_into_repo "$REPO/skills/$skill" "$CLAUDE_DIRECTORY/skills/$skill"
done
# Lối tắt để Claude nhận lệnh /<tên skill>
for skill in cut-highlights multichannel-distribution analyze-reference-video edit-podcast edit-video-by-style; do
  link_into_repo "$REPO/skills/video-production/$skill" "$CLAUDE_DIRECTORY/skills/$skill"
done

# Agent dùng chung (mô hình nhỏ cho việc đọc, tìm, tóm tắt)
for agent in "$REPO"/agents/*.md; do link_into_repo "$agent" "$CLAUDE_DIRECTORY/agents/$(basename "$agent")"; done

# Bộ nhớ gắn theo đường dẫn dự án (Claude Code đổi mọi ký tự không phải chữ/số thành dấu -)
PROJECT_KEY="$(printf '%s' "$PROJECT_DIRECTORY" | sed 's#[^A-Za-z0-9]#-#g')"
MEMORY_DIRECTORY="$CLAUDE_DIRECTORY/projects/$PROJECT_KEY/memory"
# Ghi nhớ riêng máy (device-*) đang có thì giữ lại trong repo (không lên GitHub vì .gitignore)
if [ -d "$MEMORY_DIRECTORY" ] && [ ! -L "$MEMORY_DIRECTORY" ]; then
  for file in "$MEMORY_DIRECTORY"/device-*.md; do [ -e "$file" ] && cp -n "$file" "$REPO/knowledge-base/memory/"; done
fi
link_into_repo "$REPO/knowledge-base/memory" "$MEMORY_DIRECTORY"

# Sổ danh mục
link_into_repo "$REPO/projects/content-catalog.md" "$HOME/Movies/_content-catalog/content-catalog.md"

# Hook đồng bộ 2 chiều: đầu phiên kéo về, cuối phiên đẩy lên
if [ $VIDEO_ONLY = 1 ]; then
  python3 -I "$REPO/automation/install-hooks.py" "$REPO" --video-only
  echo "video-only" > "$CLAUDE_DIRECTORY/machine-role"     # vai trò máy: các script biết đây là máy chỉ dựng video
else
  python3 -I "$REPO/automation/install-hooks.py" "$REPO"
  echo "main" > "$CLAUDE_DIRECTORY/machine-role"
fi

# Plugin của Claude Code: chỉ Telegram. Mod giao diện đã gỡ hết 13/11/2026 (ghi nhớ rule-no-interface-mods).
if [ $VIDEO_ONLY = 0 ] && command -v claude >/dev/null 2>&1; then
  claude plugin install telegram@claude-plugins-official --scope user >/dev/null 2>&1 && echo "Plugin: telegram" || echo "⚠ Chưa cài được telegram"
fi

echo "Xong. Bản cũ (nếu có): $BACKUP_DIRECTORY"
echo "Bộ nhớ gắn với dự án: $PROJECT_DIRECTORY"
echo "Kiểm tra công cụ dựng video: zsh \"$CLAUDE_DIRECTORY/skills/video-production/edit-video-by-style/scripts/check-environment.sh\""
[ $VIDEO_ONLY = 1 ] && echo "Máy chỉ dựng video. Bước tiếp: bash \"$REPO/automation/other-devices/install-video-tools.sh\" rồi zsh \"$REPO/automation/other-devices/check-device.sh\" (bộ thử: Mac đọc từ Drive; máy khác tải bằng link, đặt MACHINE_TEST_SET)"
exit 0
