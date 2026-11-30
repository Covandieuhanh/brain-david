#!/bin/bash
# Tự thử lệnh mở phiên lịch: mở một phiên qua chính run-schedule.sh (cùng cờ, cùng thư mục thêm) với lời giao vô hại,
# chờ tối đa 3 phút. Trả lời được TEST-OPEN-SESSION-OK → thoát 0. Vướng hộp hỏi / không trả lời → in màn hình, thoát 1.
# Máy canh bot tự chạy mỗi khi run-schedule.sh bị sửa; chạy tay: bash automation/schedule/test-open-session.sh
SCRIPT_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"; STATUS_DIRECTORY="$HOME/Documents/2-personal/notebook-bot/.status"; SCREEN_CAPTURE="$STATUS_DIRECTORY/test-open-session.txt"
bash "$SCRIPT_DIRECTORY/run-schedule.sh" test-open-session >/dev/null || { echo "run-schedule.sh lỗi"; exit 1; }
RESULT=1
for i in $(seq 1 36); do
  sleep 5; SESSION=$(screen -ls 2>/dev/null | awk '$1 ~ /\.schedule-test-open-session$/ {print $1; exit}')
  [ -z "$SESSION" ] && { echo "phiên thử tự tắt trước khi trả lời"; break; }
  rm -f "$SCREEN_CAPTURE"; screen -S "$SESSION" -p 0 -X hardcopy "$SCREEN_CAPTURE" 2>/dev/null; sleep 0.5
  if [ "$(LC_ALL=C tr -d '\000' < "$SCREEN_CAPTURE" 2>/dev/null | LC_ALL=C grep -ac "TEST-OPEN-SESSION-OK")" -ge 2 ]; then RESULT=0; break; fi  # dòng lời giao + dòng trả lời
  LC_ALL=C tr -d '\000' < "$SCREEN_CAPTURE" 2>/dev/null | LC_ALL=C grep -aqE "Enter to confirm|Esc to cancel|Do you trust|\(y/n\)" && [ $i -ge 4 ] && break
done
[ $RESULT = 0 ] && echo "đạt: phiên lịch mở và trả lời bình thường" || { echo "hỏng, màn hình phiên thử:"; LC_ALL=C tr -d '\000' < "$SCREEN_CAPTURE" 2>/dev/null | LC_ALL=C grep -av "^[[:space:]]*$" | head -20; }
for session in $(screen -ls 2>/dev/null | awk '$1 ~ /\.schedule-test-open-session$/ {print $1}'); do screen -S "$session" -X quit; done
rm -f "$SCREEN_CAPTURE"; exit $RESULT
