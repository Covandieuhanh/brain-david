#!/bin/bash
# VÒNG TUẦN (skill continuous-learning Việc 1 (nhìn lại tuần)) chạy tay ở bất kỳ máy nào: gom mọi tín hiệu rồi in ra để AI làm buổi nhìn lại tuần.
# Dùng: bash automation/continuous-learning/weekly-cycle.sh   rồi mở skill continuous-learning Việc 1 (nhìn lại tuần), ghi kết quả vào projects/continuous-learning/<YYYY-MM-DD>.md
REPO="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$REPO" || exit 1
echo "== Vòng tuần gần nhất: $(ls projects/continuous-learning/ 2>/dev/null | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}' | sort | tail -1 | cut -c1-10)"
echo "== Skill dùng và lời David sửa (30 ngày, máy này)"; python3 -I automation/continuous-learning/count-skills.py 30
[ -f automation/continuous-learning/promotion.py ] && { echo "== Đề xuất thăng cấp"; python3 -I automation/continuous-learning/promotion.py; }
[ -f automation/continuous-learning/check-coverage.py ] && { echo "== Bộ kiểm phủ luật"; python3 -I automation/continuous-learning/check-coverage.py; }
[ -f automation/continuous-learning/propose-reductions.py ] && { echo "== Đề xuất cắt giảm"; python3 -I automation/continuous-learning/propose-reductions.py; }
echo "== Chồng chéo bản luật"; python3 -I skills/restructure/measure-overlap.py | tail -2
echo "Tiếp theo: mở skill continuous-learning Việc 1 (nhìn lại tuần) với kết quả trên; ghi projects/continuous-learning/$(date +%F).md; tự sửa theo skill, báo David; thăng cấp tầng theo luật của trục, tự làm; điều cần David duyệt (điểm duyệt thông tin về David) ghi riêng."
