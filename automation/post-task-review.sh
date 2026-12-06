#!/bin/bash
# SOÁT SAU VIỆC (chuẩn mực làm việc mục 4): một lệnh chạy đủ mọi công cụ kiểm tra của bộ não trước khi báo David.
# Dùng: bash automation/post-task-review.sh        Mã trả về 1 khi có công cụ chặn báo lỗi.
# Việc sửa hàng loạt (đổi tên, thay từ, viết lại nhiều file) còn thêm một bước ngoài lệnh này: một AI khác soát diff trước khi báo.
REPO="$(cd "$(dirname "$0")/.." && pwd)"; cd "$REPO" || exit 1
FAILED=0
run_check() { local title="$1"; shift; echo "== $title"; "$@" || { echo "   ⛔ $title chưa đạt"; FAILED=1; }; }
run_check "Liên kết (0 gãy, 0 mồ côi)" python3 -I automation/links/check-links.py
run_check "Cây quy trình" python3 -I automation/check-process-tree.py
run_check "Độc lập AI (mọi AI, mọi máy)" python3 -I automation/check-ai-independence.py
run_check "Hai lớp ngôn ngữ (quy trình đặt tên và đổi tên, mã A11)" python3 -I automation/check-two-layer-language.py
run_check "Lời văn tự đủ nghĩa (luật ngôn ngữ chuẩn)" python3 -I automation/wording/standalone-wording.py
run_check "Tên trong mã (quy trình đặt tên và đổi tên, mã A11)" python3 -I automation/wording/check-code-names.py
run_check "Dòng trọn câu (quy trình viết lời văn tự đủ nghĩa, mã A13)" python3 -I automation/wording/join-wrapped-lines.py
run_check "Phiếu việc (bài kiểm)" python3 -I automation/work-ticket/test_work_ticket.py
run_check "Nâng khung (bài kiểm)" python3 -I skills/video-production/edit-video-by-style/tests/test_lift_frame.py
run_check "Cổng kiểm soát gốc" python3 -I automation/root-control-gate.py
run_check "Quét bí mật" python3 -I automation/scan-secrets.py "$REPO"
echo "== Ngôn từ"; python3 -I automation/check-wording.py | head -5
echo "== Chồng chéo bản luật"; python3 -I skills/restructure/measure-overlap.py | tail -1
echo "== Bài kiểm (đáp án mẫu phải đủ điểm)"
python3 -I knowledge-base/quiz/grade.py --answer-key > /tmp/answer-key-1.json && python3 -I knowledge-base/quiz/grade.py /tmp/answer-key-1.json | tail -1
python3 -I skills/video-production/layout-design/quiz/grade.py --answer-key > /tmp/answer-key-2.json && python3 -I skills/video-production/layout-design/quiz/grade.py /tmp/answer-key-2.json | tail -1
echo "== Cú pháp mã của file vừa đổi"
while IFS= read -r -d '' file; do
  [ -f "$file" ] || continue
  case "$file" in
    *.py) python3 -m py_compile "$file" || { echo "   ⛔ $file"; FAILED=1; };;
    *.sh) head -1 "$file" | grep -q zsh || bash -n "$file" || { echo "   ⛔ $file"; FAILED=1; };;
    *.mjs) node --check "$file" 2>/dev/null || { echo "   ⛔ $file"; FAILED=1; };;
    *.js|*.jsx) case "$file" in */assets/*|*/asset-library/*|*/motion/*|*/archive/*) ;; *) node --check "$file" 2>/dev/null || { echo "   ⛔ $file"; FAILED=1; };; esac;;
    *.html|*.css)
      # Chỉ chặn vi phạm mới so với bản đã đẩy, để vi phạm cũ trong cùng tệp không chặn việc khác.
      old_copy="$(mktemp)"; git show "HEAD:$file" > "$old_copy" 2>/dev/null || : > "$old_copy"
      line_report="$(python3 -I skills/interface-design/scripts/check-vietnamese-line-height.py --new-only "$old_copy" "$file")" || { echo "$line_report" | grep 'VI PHẠM'; echo "   ⛔ $file: khoảng cách dòng mới làm dấu tiếng Việt chồng nhau"; FAILED=1; }
      rm -f "$old_copy";;
    *.json) python3 -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" "$file" || { echo "   ⛔ $file"; FAILED=1; };;
  esac
done < <( (git diff -z --name-only HEAD; git diff -z --cached --name-only; git ls-files -z --others --exclude-standard) | sort -zu )
[ -f automation/continuous-learning/promotion.py ] && { echo "== Đề xuất thăng cấp"; python3 -I automation/continuous-learning/promotion.py | tail -6; }
[ -f automation/continuous-learning/check-coverage.py ] && { echo "== Bộ kiểm phủ luật"; python3 -I automation/continuous-learning/check-coverage.py | tail -3; }
if [ $FAILED = 0 ]; then echo "✓ Soát sau việc: đạt. Việc sửa hàng loạt: còn bước AI khác soát diff."; else echo "⛔ Soát sau việc: có công cụ chưa đạt, sửa rồi chạy lại."; exit 1; fi
