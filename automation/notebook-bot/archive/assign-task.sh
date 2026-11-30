#!/bin/bash
# Bot Sổ nhớ giao một việc cho phiên Claude Code thật, chạy trên Mac ở chế độ Remote Control:
# phiên hiện như khung chat bình thường trong app Claude (Mac, điện thoại) và claude.ai/code, David xem và gõ tiếp được.
# Dùng: bash assign-task.sh "<yêu cầu nguyên văn của David>"     → in ra số việc
#       bash assign-task.sh --continue <số> "<lời David>"             → gõ vào phiên đó (phiên đã đóng thì mở lại)
#       bash assign-task.sh --stop <số>                           → đóng phiên đó
#       bash assign-task.sh --status <số> "<trạng thái>"      → ghi trạng thái (report.sh gọi khi phiên báo xong/hỏi)
BRAIN_DIRECTORY="$HOME/Documents/brain-david"
DATA="$HOME/Documents/2-personal/notebook-bot"
STATUS_DIRECTORY="$DATA/.status"
TASK_LEDGER="$DATA/assigned-tasks.md"
mkdir -p "$STATUS_DIRECTORY"
[ -e "$TASK_LEDGER" ] || printf '# Việc giao cho Claude qua Telegram\n\n| # | Giao lúc | Việc | Phiên | Trạng thái |\n|---|---|---|---|---|\n' > "$TASK_LEDGER"
export PATH="$HOME/.bun/bin:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

assignment_prompt() { cat <<EOF
Đây là việc David giao qua Telegram (việc #$1). Phiên này là phiên Claude Code bình thường ở chế độ Remote Control:
David có thể xem và gõ vào đây từ app Claude (Mac, điện thoại) hoặc claude.ai/code, hoặc nhắn qua bot Telegram (lời sẽ được gõ vào phiên này).
Làm theo AGENTS.md và skill đúng với việc, như mọi phiên khác.
TRƯỚC KHI TẠO/SỬA FILE: trình đủ 4 phần (Mục tiêu · Kế hoạch · Quy trình · Thực thi, kèm điểm cần chốt có đề xuất đứng đầu) trong phiên này, gửi David bằng report.sh "#$1 ❓ Chờ anh duyệt 4 phần: <tóm tắt 2–3 dòng> (chi tiết trong phiên)" rồi dừng chờ (David 14/11). Câu hỏi nhanh, tra cứu thì trả lời thẳng.
David duyệt rồi: chạy chế độ Auto, tự làm trọn tới khi chắc dùng được, tự thử thật, không xin phép từng bước.
Xoá file, cài/gỡ phần mềm, sửa cấu hình máy hoặc Claude: máy tự cho chạy và ghi sổ; kể lại các bước đó trong tin báo cáo cuối.
Máy chỉ còn hỏi David khi đăng/gửi ra ngoài, tốn tiền, đẩy đè GitHub, xoá ổ đĩa; bị từ chối thì đừng lách, hỏi David.
Mỗi khi XONG, hoặc khi CẦN DAVID QUYẾT, chạy:
  bash automation/notebook-bot/report.sh "#$1 ✅ Xong: … · Ở đâu: … · Còn lại: …"   hoặc   "#$1 ❓ Chờ anh: <câu hỏi rõ ràng bằng tiếng Việt, có gợi ý trả lời>"
rồi dừng lượt chờ David. Tin báo cáo ngắn, tiếng Việt, không quá 5 dòng.
Xong hoàn chỉnh (mọi thứ đã lưu file, đã đẩy GitHub) thì dòng cuối tin ✅ hỏi: "Đóng phiên #$1 nhé? (trả lời: đóng)". David đồng ý thì chạy
  bash automation/notebook-bot/assign-task.sh --stop $1
EOF
}

session_id_of() { grep "^| $1 |" "$TASK_LEDGER" | awk -F'|' '{gsub(/ /,"",$5); print $5}'; }
title_of() { # cắt theo chữ (không theo byte) để không hỏng chữ có dấu
  echo "Telegram #$1 · $(grep "^| $1 |" "$TASK_LEDGER" | awk -F'|' '{print $4}' | python3 -I -c 'import sys;print(sys.stdin.read().strip()[:40])')"; }
screen_of() { screen -ls 2>/dev/null | awk -v target=".task-$1" '$1 ~ target"$" {print $1; exit}'; }

start_session() { # $1 số việc, $2 tên hiện trong app, $3 cờ phiên (--session-id / --resume) $4 id, $5 lời nhắn
  # Bỏ mọi biến môi trường CLAUDE* (phiên gọi có thể là phiên khác) và thư mục token của bot (phiên việc không được giành bot).
  # Chế độ Auto: Claude tự làm, bộ phân loại an toàn tự chặn việc trông nguy hiểm; TELEGRAM_TASK_SESSION=1 bật thêm cổng duyệt (approval-gate.py): đa số tự chạy + ghi sổ, chỉ gửi/đăng/tốn tiền/đẩy đè mới hỏi David.
  # Việc tổng hợp tin nhắn cần Claude in Chrome (đọc Zalo/Messenger/Telegram web): nhận theo lời giao hoặc tên việc trong sổ (David 17/11/2026).
  local CHROME=""
  printf '%s\n%s' "$5" "$(grep "^| $1 |" "$TASK_LEDGER" 2>/dev/null)" | grep -qiE 'tổng hợp tin|message-digest|zalo|messenger' && CHROME="--chrome"
  screen -dmS "task-$1" -h 3000 bash -c "cd '$BRAIN_DIRECTORY' && for variable in \$(env | grep -o '^CLAUDE[A-Z_]*'); do unset \$variable; done; unset TELEGRAM_STATE_DIR ENABLE_TOOL_SEARCH ENABLE_CLAUDEAI_MCP_SERVERS CLAUDE_CODE_DISABLE_AUTO_MEMORY; export TELEGRAM_TASK_SESSION=1; exec claude $3 $4 $CHROME --remote-control=\"\$1\" --permission-mode auto \"\$0\"" "$5" "$2"
}

type_into() { # gõ một tin vào phiên đang mở
  local screen_name=$(screen_of "$1"); [ -z "$screen_name" ] && return 1
  # Không bấm Esc: Esc ngắt việc đang làm. Phiên đang bận thì Claude tự xếp hàng tin này.
  screen -S "$screen_name" -p 0 -X stuff "$2"; sleep 1; screen -S "$screen_name" -p 0 -X stuff $'\r'
}

set_status() { # $1 số, $2 trạng thái mới
  python3 -I - "$TASK_LEDGER" "$1" "$2" <<'PY'
import sys
path,number,status=sys.argv[1:]; lines=open(path).read().split('\n')
for i,line in enumerate(lines):
    if line.startswith(f'| {number} |'):
        cells=line.split('|'); cells[5]=f' {status} '; lines[i]='|'.join(cells)
open(path,'w').write('\n'.join(lines))
PY
}

case "$1" in
  --continue)
    SESSION_ID=$(session_id_of "$2"); [ -z "$SESSION_ID" ] && { echo "Không có việc #$2"; exit 1; }
    if type_into "$2" "$3"; then
      set_status "$2" "đang làm (tiếp $(date +%H:%M))"; echo "Đã gõ vào phiên việc #$2"
    else
      start_session "$2" "$(title_of "$2")" --resume "$SESSION_ID" "David nhắn qua Telegram: $3"
      set_status "$2" "đang làm (mở lại $(date +%H:%M))"; echo "Phiên việc #$2 đã đóng, đã mở lại và chuyển lời."
    fi ;;
  --stop)
    SCREEN=$(screen_of "$2"); [ -n "$SCREEN" ] && screen -S "$SCREEN" -X quit && set_status "$2" "đã đóng $(date '+%d/%m %H:%M')" && echo "Đã đóng phiên việc #$2" || echo "Việc #$2 không mở" ;;
  --status)
    set_status "$2" "$3" ;;
  *)
    [ -z "$1" ] && { echo "Thiếu yêu cầu"; exit 1; }
    TASK_NUMBER=$(( $(cat "$STATUS_DIRECTORY/assigned-task-count" 2>/dev/null || echo 0) + 1 )); echo $TASK_NUMBER > "$STATUS_DIRECTORY/assigned-task-count"
    SESSION_ID=$(uuidgen | tr 'A-Z' 'a-z')
    printf '| %s | %s | %s | %s | đang làm |\n' "$TASK_NUMBER" "$(date '+%Y-%m-%d %H:%M')" "$(echo "$*" | tr '|\n' '/ ' | python3 -I -c 'import sys;print(sys.stdin.read().strip()[:120])')" "$SESSION_ID" >> "$TASK_LEDGER"
    start_session "$TASK_NUMBER" "$(title_of "$TASK_NUMBER")" --session-id "$SESSION_ID" "$(assignment_prompt $TASK_NUMBER)

Yêu cầu nguyên văn của David: $*"
    echo "Đã giao việc #$TASK_NUMBER. Anh xem trực tiếp trong app Claude (phiên \"$(title_of "$TASK_NUMBER")\"), xong hoặc cần anh quyết Claude sẽ nhắn ở đây." ;;
esac
