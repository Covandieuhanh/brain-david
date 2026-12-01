#!/bin/bash
# Đồng bộ 2 chiều bộ não giữa máy này và GitHub.
# Trên máy đã cài (install-brain.sh), ~/.claude/david.md, CLAUDE.md, skills, bộ nhớ và sổ danh mục là LỐI TẮT trỏ vào repo này,
# nên máy và repo là một bản. Lệnh này chỉ còn việc kéo bản mới từ GitHub về và đẩy thay đổi trên máy lên.
#
# MỘT REPO (David 29/11/2026: "gộp hết mọi thứ vào link github công khai brain-david"): mọi phần của bộ não, kể cả bot Telegram,
# lịch tự chạy, trang xem kết quả của Mac chính, nằm trong repo công khai brain-david. Máy chỉ dựng video có các thư mục đó nhưng không chạy.
#
# Dùng:
#   bash automation/sync.sh          kéo về rồi đẩy lên (2 chiều) — mặc định
#   bash automation/sync.sh --push   như trên (giữ tên cũ "cập nhật não")
#   bash automation/sync.sh --pull    chỉ kéo bản mới từ GitHub về (đầu phiên)
set -uo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
MODE="${1:---push}"
run_git() { git "$@"; }

# Bỏ khối loại trừ phần riêng cũ trong .git/info/exclude (chế độ hai repo trước 29/11/2026)
EXCLUDE_FILE="$REPO/.git/info/exclude"
[ -f "$EXCLUDE_FILE" ] && grep -q '# >>> mac-only-list' "$EXCLUDE_FILE" && sed -i.backup '/# >>> mac-only-list/,/# <<< mac-only-list/d' "$EXCLUDE_FILE" && rm -f "$EXCLUDE_FILE.backup"

check_shortcuts() {
  local CLAUDE_DIRECTORY="$HOME/.claude" missing=0
  for shortcut in "$CLAUDE_DIRECTORY/david.md" "$CLAUDE_DIRECTORY/CLAUDE.md" "$CLAUDE_DIRECTORY/skills/video-production" "$CLAUDE_DIRECTORY/skills/requirements-gathering" "$CLAUDE_DIRECTORY/skills/browser-control"; do
    [ -L "$shortcut" ] || { echo "⚠ $shortcut không phải lối tắt vào repo — chạy: bash $REPO/automation/install-brain.sh $REPO"; missing=1; }
  done
  return 0
}

# Nhiều máy cùng đẩy (Mac + các máy dựng video, 20/11/2026): kéo về trước, git tự gộp khi hai máy sửa khác chỗ.
# Hai máy sửa trùng một dòng → huỷ lần gộp (repo về nguyên trạng, không mất bản nào), ghi sổ CONFLICT_LOG; đầu phiên sau Claude thấy và báo David.
CONFLICT_LOG="$HOME/.claude/logs/brain-conflict.txt"
pull_from_github() {   # pull_from_github <lệnh git> <tên repo>
  local git_command=$1 repository_name=$2 conflicted_files
  $git_command fetch -q origin || { echo "⚠ Không kết nối được GitHub ($repository_name), bỏ qua bước kéo."; return 0; }
  local output
  if ! output=$($git_command pull -q --rebase --autostash origin main 2>&1); then
    conflicted_files=$($git_command diff --name-only --diff-filter=U 2>/dev/null | tr '\n' ' ')
    $git_command rebase --abort >/dev/null 2>&1
    if [ -z "$conflicted_files" ]; then
      # Không có file trùng chỗ: không phải xung đột (git đang bận vì phiên khác cùng chạy, khoá index…). Thử lại một lần;
      # vẫn lỗi thì chỉ cảnh báo nhẹ, lần sau tự kéo (28/11/2026: báo "⛔ xung đột" giả nhiều lần qua bot Sổ nhớ).
      sleep 5
      if output=$($git_command pull -q --rebase --autostash origin main 2>&1); then return 0; fi
      conflicted_files=$($git_command diff --name-only --diff-filter=U 2>/dev/null | tr '\n' ' ')
      $git_command rebase --abort >/dev/null 2>&1
      if [ -z "$conflicted_files" ]; then
        mkdir -p "$(dirname "$CONFLICT_LOG")"
        echo "$(date '+%F %H:%M') kéo $repository_name chưa được (không phải xung đột): $(printf '%s' "$output" | tr '\n' ' ' | cut -c1-200)" >> "$(dirname "$CONFLICT_LOG")/pull-failed.txt"
        echo "⚠ Chưa kéo được bản mới của $repository_name (git đang bận, không phải xung đột); lần sau tự kéo lại."
        return 0
      fi
    fi
    mkdir -p "$(dirname "$CONFLICT_LOG")"
    echo "$(date '+%F %H:%M') máy $(hostname -s 2>/dev/null || hostname) và GitHub ($repository_name) cùng sửa trùng chỗ: ${conflicted_files:-(không rõ file)}. Bản trên máy vẫn giữ nguyên, chưa đẩy." >> "$CONFLICT_LOG"
    echo "⛔ Xung đột khi kéo về $repository_name (hai máy sửa trùng chỗ): ${conflicted_files:-xem git status}. Đã huỷ gộp, repo giữ nguyên bản trên máy. Nhờ Claude gộp thủ công rồi chạy lại sync.sh."
    exit 1
  fi
}

push_to_github() {   # push_to_github <lệnh git> <tên repo> <thông điệp>
  local git_command=$1 repository_name=$2
  if ! $git_command diff --cached --quiet; then
    $git_command status --short | grep -v '^??' | tail -30
    $git_command commit -q -m "$3 $(date '+%F %H:%M')"
  fi
  pull_from_github "$git_command" "$repository_name"
  if [ -n "$($git_command log origin/main..HEAD --oneline 2>/dev/null)" ]; then
    $git_command push -q origin main && echo "Đã đẩy lên GitHub ($repository_name)." || { echo "⚠ Đẩy lên GitHub thất bại ($repository_name)."; exit 1; }
  else
    echo "Máy và GitHub đã giống nhau ($repository_name)."
  fi
}

case "$MODE" in
  --pull)
    # Bot Sổ nhớ (có TELEGRAM_STATE_DIR) không dùng nội dung repo và tự dọn phiên 10 phút một lần: không kéo, không báo đồng bộ.
    [ -n "${TELEGRAM_STATE_DIR:-}" ] && exit 0
    [ -s "$CONFLICT_LOG" ] && { echo "⛔ Lần đồng bộ trước bị xung đột, bộ não máy này CHƯA lên GitHub:"; cat "$CONFLICT_LOG"; }
    pull_from_github run_git brain-david
    if [ -f "$REPO/automation/work-log/install.py" ]; then
      python3 -I "$REPO/automation/work-log/install.py" claude-code --if-brain-installed ||
        echo "⚠ Chưa cài được nhật ký phiên Claude Code."
    fi
    rm -f "$CONFLICT_LOG"; check_shortcuts; echo "Đã kéo bản mới nhất từ GitHub." ;;
  --push)
    check_shortcuts
    python3 -I "$REPO/automation/scan-secrets.py" "$REPO" || { echo "⛔ Quét thấy bí mật, không đẩy."; exit 1; }
    python3 -I "$REPO/automation/links/check-links.py" || { echo "⛔ Có link gãy (knowledge-base/link-conventions.md), sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/check-process-tree.py" || { echo "⛔ Cây quy trình chưa đạt (process-tree.md mục 2): việc gì cũng phải có quy trình, điểm duyệt, Tiêu chí nghiệm thu, sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/check-ai-independence.py" || { echo "⛔ Độc lập AI: phần dùng chung phải chạy được trên mọi AI, mọi máy (AGENTS.md, mục "Nếu bạn không phải Claude Code"), sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/root-control-gate.py" || { echo "⛔ Cổng kiểm soát gốc (knowledge-axis.md, mục 7 "Đổi trục"): tệp ở tầng trục của bộ não đổi thì phải có dòng trong sổ bằng chứng root-evidence-log.md."; exit 1; }
    python3 -I "$REPO/automation/check-two-layer-language.py" || { echo "⛔ Hai lớp ngôn ngữ (quy trình đặt tên và đổi tên, mã A11): tên máy đọc tiếng Anh đủ chữ, văn bản tiếng Việt có dấu, không viết tắt; sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/check-wording.py" || true
    python3 -I "$REPO/automation/wording/standalone-wording.py" || { echo "⛔ Lời văn tự đủ nghĩa (luật ngôn ngữ chuẩn trong AGENTS.md): gọi đủ tên thay cho mã, số luật, số tầng; chạy automation/wording/standalone-wording.py --all --apply rồi đọc lại, sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/wording/check-code-names.py" || { echo "⛔ Tên trong mã (quy trình đặt tên và đổi tên, mã A11): tên biến, tên hàm, tên khoá, tên lớp giao diện phải là từ tiếng Anh đầy đủ; sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/wording/join-wrapped-lines.py" || { echo "⛔ Dòng trọn câu (quy trình viết lời văn tự đủ nghĩa, mã A13): câu không được ngắt sang dòng mới giữa chừng; chạy automation/wording/join-wrapped-lines.py --apply rồi đẩy lại."; exit 1; }
    # Vòng tuần (continuous-learning Việc 1 (nhìn lại tuần)) quá 7 ngày thì nhắc, không chặn
    LAST_WEEKLY_REVIEW=$(ls "$REPO/projects/continuous-learning/" 2>/dev/null | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}' | sort | tail -1 | cut -c1-10)
    if [ -n "$LAST_WEEKLY_REVIEW" ] && [ $(( ( $(date +%s) - $(date -d "$LAST_WEEKLY_REVIEW" +%s 2>/dev/null || date -j -f %Y-%m-%d "$LAST_WEEKLY_REVIEW" +%s) ) / 86400 )) -gt 7 ]; then echo "⚠ Vòng tuần gần nhất $LAST_WEEKLY_REVIEW, đã quá 7 ngày: chạy bash automation/continuous-learning/weekly-cycle.sh"; fi
    # Sổ tay riêng (chỉ trên máy, không lên GitHub): kiểm + sinh chỉ mục, không chặn đẩy.
    [ -d "$HOME/Documents/2-personal/notebook-bot" ] && { python3 -I "$REPO/automation/links/check-links.py" --root "$HOME/Documents/2-personal/notebook-bot" || true; }
    run_git add -A
    push_to_github run_git brain-david "Cập nhật bộ não"
    rm -f "$CONFLICT_LOG" ;;
  *)
    echo "⛔ sync.sh: cờ lạ \"$MODE\" (dùng --pull hoặc --push). Máy cài trước 29/11/2026: chạy bash automation/rename/migrate-device.sh"; exit 2 ;;
esac
