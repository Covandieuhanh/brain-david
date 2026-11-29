#!/usr/bin/env zsh
# KIỂM CHUẨN HẰNG NGÀY (David 29/11/2026: "từ sau trở đi tự động hết hoàn toàn cái gì cũng phải chuẩn theo quy trình mà làm việc").
# Chỉ đọc, không sửa gì. Gom mọi bộ kiểm của các quy trình phiếu việc (mã A10), quy trình đặt tên và đổi tên (mã A11), quy trình độc lập thiết bị và AI (mã A12) và bộ não vào một báo cáo; lịch daily-standards-check đọc báo cáo
# và tự sửa theo đúng quy trình (automation/schedule/assignment-prompts/daily-standards-check.md).
#   zsh automation/standards-check.sh            → in báo cáo, ghi ~/.local/share/standards-check/report.md, mã thoát 1 khi có chỗ lệch
# Kiểm: tên tiếng Việt còn sót (repo, ~/Movies, ~/Documents, Drive đang dùng), công cụ đổi tên còn việc, hai lớp ngôn ngữ,
# độc lập máy và AI, liên kết, cây quy trình, bài kiểm người đọc, phiếu việc mở quá 7 ngày.
[ -z "${ZSH_VERSION:-}" ] && exec zsh "$0" "$@"   # gọi nhầm bằng bash thì tự chạy lại bằng zsh
setopt nullglob
R=${0:A:h:h}
OUT="$HOME/.local/share/standards-check"; mkdir -p "$OUT"; BAO="$OUT/report.md"
CHO="$HOME/.local/share/rename-personal/allowed-names.txt"   # tên riêng được giữ (có tên người nên để ngoài repo)
LOI=0
{
  echo "# Kiểm chuẩn $(date '+%Y-%m-%d %H:%M')"
  muc() {   # muc <tên> <lệnh…>: chạy một bộ kiểm, ghi kết quả
    local ten=$1; shift
    local ra; ra=$("$@" 2>&1); local ma=$?
    if [ $ma = 0 ]; then echo "- ✓ $ten"; else LOI=1; echo "- ⛔ $ten"; print -r -- "$ra" | tail -25 | sed 's/^/    /'; fi
  }
  ten_con() {   # ten_con <thư mục> <--skip …>: tìm tên tiếng Việt còn sót
    [ -d "$1" ] || return 0
    python3 -I "$R/automation/rename/find-old-names.py" "$@" --skip node_modules --skip TV --allow-file "$CHO"
  }
  cong_cu() {   # rename.py còn việc thì lệch
    local d; for d in "$R" "$HOME/Movies"; do
      [ -d "$d" ] || continue
      python3 -I "$R/automation/rename/rename.py" "$R/knowledge-base/rename-table.md" "$d" | grep -q "^Đổi tên: 0 tệp và thư mục · đổi nội dung: 0 tệp" || { echo "rename.py còn việc ở $d"; return 1; }
    done
  }
  phieu_cu() {   # phiếu việc mở quá 7 ngày chưa xong
    R="$R" python3 -I - "$HOME/.local/share/work-ticket/open-list.jsonl" <<'PY'
import json, os, sys, time
f = sys.argv[1]
if not os.path.exists(f): sys.exit(0)
cu = [json.loads(l) for l in open(f, encoding='utf-8') if l.strip()]
import subprocess
W = os.path.join(os.environ['R'], 'automation', 'work-ticket', 'work-ticket.py')
cu = [p for p in cu if time.time() - p.get('luc', 0) > 7 * 86400 and os.path.isdir(p['P'])
      and subprocess.run(['python3', '-I', W, 'check', p['P']], capture_output=True).returncode != 0]   # phiếu đã đạt thì không tính
for p in cu: print(f"phiếu mở quá 7 ngày: {p['P']} (quy trình {p['la']})")
sys.exit(1 if cu else 0)
PY
  }
  muc "Tên trong repo" ten_con "$R"
  muc "Tên trong ~/Movies" ten_con "$HOME/Movies"
  muc "Tên trong ~/Documents" ten_con "$HOME/Documents" --skip brain-david --skip bo-nao-david --skip ChatGPT --skip Codex --skip Zoom
  if source "$R/skills/video-production/edit-video-by-style/scripts/drive-shared.sh" 2>/dev/null && tim_drive; then
    muc "Tên trên Drive (deliverables, source-footage, tài liệu gốc)" ten_con "$G" --skip "Làng Taiga" --skip mac-backup --skip claude-backup-2026-11-07
  else
    echo "- · Drive: không có trên máy này, bỏ qua"
  fi
  muc "Công cụ đổi tên không còn việc (repo, ~/Movies)" cong_cu
  muc "Hai lớp ngôn ngữ (mọi tệp đã lưu)" python3 -I "$R/automation/check-two-layer-language.py" --all
  muc "Hai lớp ngôn ngữ (tệp mới, chưa lưu)" python3 -I "$R/automation/check-two-layer-language.py"
  muc "Lời văn tự đủ nghĩa (mọi tệp đã lưu)" python3 -I "$R/automation/wording/standalone-wording.py" --all
  muc "Độc lập máy và AI" python3 -I "$R/automation/check-ai-independence.py"
  muc "Liên kết bộ não" python3 -I "$R/automation/links/check-links.py"
  muc "Cây quy trình" python3 -I "$R/automation/check-process-tree.py"
  bai_kiem() { local k="$OUT/answer-key.json"; python3 -I "$R/knowledge-base/quiz/grade.py" --answer-key > "$k" && python3 -I "$R/knowledge-base/quiz/grade.py" "$k" | grep -q "→ ĐẠT"; }
  muc "Bài kiểm người đọc (đáp án mẫu đủ điểm)" bai_kiem
  muc "Phiếu việc không bỏ dở" phieu_cu
  [ $LOI = 0 ] && echo "\n✅ ĐẠT: mọi chuẩn đều giữ." || echo "\n⛔ CÓ CHỖ LỆCH: sửa theo quy trình ghi trong lời giao daily-standards-check."
} > "$BAO.new" || { echo "⛔ không ghi được báo cáo $BAO"; exit 1; }
mv "$BAO.new" "$BAO" && cat "$BAO"
grep -q "^✅ ĐẠT" "$BAO"
