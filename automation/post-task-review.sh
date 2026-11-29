#!/bin/bash
# SOÁT SAU VIỆC (chuẩn mực làm việc mục 4): một lệnh chạy đủ mọi công cụ kiểm tra của bộ não trước khi báo David.
# Dùng: bash automation/post-task-review.sh        Mã trả về 1 khi có công cụ chặn báo lỗi.
# Việc sửa hàng loạt (đổi tên, thay từ, viết lại nhiều file) còn thêm một bước ngoài lệnh này: một AI khác soát diff trước khi báo.
REPO="$(cd "$(dirname "$0")/.." && pwd)"; cd "$REPO" || exit 1
LOI=0
chay() { local ten="$1"; shift; echo "== $ten"; "$@" || { echo "   ⛔ $ten chưa đạt"; LOI=1; }; }
chay "Liên kết (0 gãy, 0 mồ côi)" python3 -I automation/links/check-links.py
chay "Cây quy trình" python3 -I automation/check-process-tree.py
chay "Độc lập AI (mọi AI, mọi máy)" python3 -I automation/check-ai-independence.py
chay "Hai lớp ngôn ngữ (quy trình đặt tên và đổi tên, mã A11)" python3 -I automation/check-two-layer-language.py
chay "Lời văn tự đủ nghĩa (luật ngôn ngữ chuẩn)" python3 -I automation/wording/standalone-wording.py
chay "Phiếu việc (bài kiểm)" python3 -I automation/work-ticket/test_work_ticket.py
chay "Nâng khung (bài kiểm)" python3 -I skills/video-production/edit-video-by-style/tests/test_lift_frame.py
chay "Cổng kiểm soát gốc" python3 -I automation/root-control-gate.py
chay "Quét bí mật" python3 -I automation/scan-secrets.py "$REPO"
echo "== Ngôn từ"; python3 -I automation/check-wording.py | head -5
echo "== Chồng chéo bản luật"; python3 -I skills/restructure/measure-overlap.py | tail -1
echo "== Bài kiểm (đáp án mẫu phải đủ điểm)"
python3 -I knowledge-base/quiz/grade.py --answer-key > /tmp/answer-key-1.json && python3 -I knowledge-base/quiz/grade.py /tmp/answer-key-1.json | tail -1
python3 -I skills/video-production/layout-design/quiz/grade.py --answer-key > /tmp/answer-key-2.json && python3 -I skills/video-production/layout-design/quiz/grade.py /tmp/answer-key-2.json | tail -1
echo "== Cú pháp mã của file vừa đổi"
for f in $( (git diff --name-only HEAD; git diff --cached --name-only) | sort -u ); do
  [ -f "$f" ] || continue
  case "$f" in
    *.py) python3 -m py_compile "$f" || { echo "   ⛔ $f"; LOI=1; };;
    *.sh) head -1 "$f" | grep -q zsh || bash -n "$f" || { echo "   ⛔ $f"; LOI=1; };;
    *.mjs) node --check "$f" 2>/dev/null || { echo "   ⛔ $f"; LOI=1; };;
    *.js|*.jsx) case "$f" in */assets/*|*/asset-library/*|*/motion/*) ;; *) node --check "$f" 2>/dev/null || { echo "   ⛔ $f"; LOI=1; };; esac;;
    *.json) python3 -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" "$f" || { echo "   ⛔ $f"; LOI=1; };;
  esac
done
[ -f automation/continuous-learning/promotion.py ] && { echo "== Đề xuất thăng cấp"; python3 -I automation/continuous-learning/promotion.py | tail -6; }
[ -f automation/continuous-learning/check-coverage.py ] && { echo "== Bộ kiểm phủ luật"; python3 -I automation/continuous-learning/check-coverage.py | tail -3; }
if [ $LOI = 0 ]; then echo "✓ Soát sau việc: đạt. Việc sửa hàng loạt: còn bước AI khác soát diff."; else echo "⛔ Soát sau việc: có công cụ chưa đạt, sửa rồi chạy lại."; exit 1; fi
