#!/usr/bin/env zsh
# KIỂM CHUẨN HẰNG NGÀY (David 29/11/2026: "từ sau trở đi tự động hết hoàn toàn cái gì cũng phải chuẩn theo quy trình mà làm việc").
# Chỉ đọc, không sửa gì. Gom mọi bộ kiểm của các quy trình phiếu việc (mã A10), quy trình đặt tên và đổi tên (mã A11), quy trình độc lập thiết bị và AI (mã A12) và bộ não vào một báo cáo; lịch daily-standards-check đọc báo cáo
# và tự sửa theo đúng quy trình (automation/schedule/assignment-prompts/daily-standards-check.md).
#   zsh automation/standards-check.sh            → in báo cáo, ghi ~/.local/share/standards-check/report.md, mã thoát 1 khi có chỗ lệch
# Kiểm: tên tiếng Việt còn sót (repo, ~/Movies, ~/Documents, Drive đang dùng), công cụ đổi tên còn việc, hai lớp ngôn ngữ,
# độc lập máy và AI, liên kết, cây quy trình, bài kiểm người đọc, phiếu việc mở quá 7 ngày.
[ -z "${ZSH_VERSION:-}" ] && exec zsh "$0" "$@"   # gọi nhầm bằng bash thì tự chạy lại bằng zsh
setopt nullglob
REPO=${0:A:h:h}
OUTPUT_DIRECTORY="$HOME/.local/share/standards-check"; mkdir -p "$OUTPUT_DIRECTORY"; REPORT="$OUTPUT_DIRECTORY/report.md"
ALLOWED_NAMES="$HOME/.local/share/rename-personal/allowed-names.txt"   # tên riêng được giữ (có tên người nên để ngoài repo)
FAILED=0
{
  echo "# Kiểm chuẩn $(date '+%Y-%m-%d %H:%M')"
  run_check() {   # run_check <tên> <lệnh…>: chạy một bộ kiểm, ghi kết quả
    local title=$1; shift
    local output; output=$("$@" 2>&1); local exit_code=$?
    if [ $exit_code = 0 ]; then echo "- ✓ $title"; else FAILED=1; echo "- ⛔ $title"; print -r -- "$output" | tail -25 | sed 's/^/    /'; fi
  }
  find_leftover_names() {   # find_leftover_names <thư mục> <--skip …>: tìm tên tiếng Việt còn sót
    [ -d "$1" ] || return 0
    python3 -I "$REPO/automation/rename/find-old-names.py" "$@" --skip node_modules --skip "TV" --allow-file "$ALLOWED_NAMES"
  }
  rename_tool_is_clean() {   # rename.py còn việc thì lệch
    local directory; for directory in "$REPO" "$HOME/Movies"; do
      [ -d "$directory" ] || continue
      python3 -I "$REPO/automation/rename/rename.py" "$REPO/knowledge-base/rename-table.md" "$directory" | grep -q "^Đổi tên: 0 tệp và thư mục · đổi nội dung: 0 tệp" || { echo "rename.py còn việc ở $directory"; return 1; }
    done
  }
  stale_tickets() {   # phiếu việc mở quá 7 ngày chưa xong
    REPO="$REPO" python3 -I - "$HOME/.local/share/work-ticket/open-list.jsonl" <<'PY'
import json, os, sys, time
store_file = sys.argv[1]
if not os.path.exists(store_file): sys.exit(0)
tickets = [json.loads(line) for line in open(store_file, encoding='utf-8') if line.strip()]
import subprocess
work_ticket_script = os.path.join(os.environ['REPO'], 'automation', 'work-ticket', 'work-ticket.py')
tickets = [ticket for ticket in tickets if time.time() - ticket.get('timestamp', 0) > 7 * 86400 and os.path.isdir(ticket.get('project', ''))
      and subprocess.run(['python3', '-I', work_ticket_script, 'check', ticket['project']], capture_output=True).returncode != 0]   # phiếu đã đạt thì không tính
for ticket in tickets: print(f"phiếu mở quá 7 ngày: {ticket['project']} (quy trình {ticket['leaf']})")
sys.exit(1 if tickets else 0)
PY
  }
  run_check "Tên trong repo" find_leftover_names "$REPO"
  run_check "Tên trong ~/Movies" find_leftover_names "$HOME/Movies"
  run_check "Tên trong ~/Documents" find_leftover_names "$HOME/Documents" --skip brain-david --skip "bo-nao-david" --skip ChatGPT --skip Codex --skip Zoom
  if source "$REPO/skills/video-production/edit-video-by-style/scripts/drive-shared.sh" 2>/dev/null && find_drive; then
    run_check "Tên trên Drive (videos, tài liệu gốc)" find_leftover_names "$DRIVE_DIR" --skip "Làng Taiga" --skip mac-backup --skip claude-backup-2026-11-07
  else
    echo "- · Drive: không có trên máy này, bỏ qua"
  fi
  run_check "Công cụ đổi tên không còn việc (repo, ~/Movies)" rename_tool_is_clean
  run_check "Hai lớp ngôn ngữ (mọi tệp đã lưu)" python3 -I "$REPO/automation/check-two-layer-language.py" --all
  run_check "Hai lớp ngôn ngữ (tệp mới, chưa lưu)" python3 -I "$REPO/automation/check-two-layer-language.py"
  run_check "Lời văn tự đủ nghĩa (mọi tệp đã lưu)" python3 -I "$REPO/automation/wording/standalone-wording.py" --all
  run_check "Tên trong mã (mọi tệp mã đã lưu)" python3 -I "$REPO/automation/wording/check-code-names.py" --all
  run_check "Dòng trọn câu (mọi tệp Markdown)" python3 -I "$REPO/automation/wording/join-wrapped-lines.py"
  run_check "Độc lập máy và AI" python3 -I "$REPO/automation/check-ai-independence.py"
  run_check "Liên kết bộ não" python3 -I "$REPO/automation/links/check-links.py"
  run_check "Cây quy trình" python3 -I "$REPO/automation/check-process-tree.py"
  reader_quiz() { local answer_key="$OUTPUT_DIRECTORY/answer-key.json"; python3 -I "$REPO/knowledge-base/quiz/grade.py" --answer-key > "$answer_key" && python3 -I "$REPO/knowledge-base/quiz/grade.py" "$answer_key" | grep -q "→ ĐẠT"; }
  run_check "Bài kiểm người đọc (đáp án mẫu đủ điểm)" reader_quiz
  run_check "Phiếu việc không bỏ dở" stale_tickets
  [ $FAILED = 0 ] && echo "\n✅ ĐẠT: mọi chuẩn đều giữ." || echo "\n⛔ CÓ CHỖ LỆCH: sửa theo quy trình ghi trong lời giao daily-standards-check."
} > "$REPORT.new" || { echo "⛔ không ghi được báo cáo $REPORT"; exit 1; }
mv "$REPORT.new" "$REPORT" && cat "$REPORT"
grep -q "^✅ ĐẠT" "$REPORT"
