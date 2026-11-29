#!/bin/bash
# Tự thử lệnh mở phiên lịch: mở một phiên qua chính run-schedule.sh (cùng cờ, cùng thư mục thêm) với lời giao vô hại,
# chờ tối đa 3 phút. Trả lời được THU-MO-PHIEN-OK → thoát 0. Vướng hộp hỏi / không trả lời → in màn hình, thoát 1.
# Máy canh bot tự chạy mỗi khi run-schedule.sh bị sửa; chạy tay: bash automation/schedule/test-open-session.sh
GOC="$(cd "$(dirname "$0")" && pwd)"; TT="$HOME/Documents/2-personal/notebook-bot/.status"; MH="$TT/test-open-session.txt"
bash "$GOC/run-schedule.sh" test-open-session >/dev/null || { echo "run-schedule.sh lỗi"; exit 1; }
KQ=1
for i in $(seq 1 36); do
  sleep 5; S=$(screen -ls 2>/dev/null | awk '$1 ~ /\.schedule-test-open-session$/ {print $1; exit}')
  [ -z "$S" ] && { echo "phiên thử tự tắt trước khi trả lời"; break; }
  rm -f "$MH"; screen -S "$S" -p 0 -X hardcopy "$MH" 2>/dev/null; sleep 0.5
  if [ "$(LC_ALL=C tr -d '\000' < "$MH" 2>/dev/null | LC_ALL=C grep -ac "THU-MO-PHIEN-OK")" -ge 2 ]; then KQ=0; break; fi  # dòng lời giao + dòng trả lời
  LC_ALL=C tr -d '\000' < "$MH" 2>/dev/null | LC_ALL=C grep -aqE "Enter to confirm|Esc to cancel|Do you trust|\(y/n\)" && [ $i -ge 4 ] && break
done
[ $KQ = 0 ] && echo "đạt: phiên lịch mở và trả lời bình thường" || { echo "hỏng, màn hình phiên thử:"; LC_ALL=C tr -d '\000' < "$MH" 2>/dev/null | LC_ALL=C grep -av "^[[:space:]]*$" | head -20; }
for s in $(screen -ls 2>/dev/null | awk '$1 ~ /\.schedule-test-open-session$/ {print $1}'); do screen -S "$s" -X quit; done
rm -f "$MH"; exit $KQ
