#!/bin/bash
# Bot Sổ nhớ giao một việc cho phiên Claude Code thật, chạy trên Mac ở chế độ Remote Control:
# phiên hiện như khung chat bình thường trong app Claude (Mac, điện thoại) và claude.ai/code, David xem và gõ tiếp được.
# Dùng: bash assign-task.sh "<yêu cầu nguyên văn của David>"     → in ra số việc
#       bash assign-task.sh --continue <số> "<lời David>"             → gõ vào phiên đó (phiên đã đóng thì mở lại)
#       bash assign-task.sh --stop <số>                           → đóng phiên đó
#       bash assign-task.sh --status <số> "<trạng thái>"      → ghi trạng thái (report.sh gọi khi phiên báo xong/hỏi)
NAO="$HOME/Documents/brain-david"
DATA="$HOME/Documents/2-personal/notebook-bot"
TT="$DATA/.status"
SO="$DATA/assigned-tasks.md"
mkdir -p "$TT"
[ -e "$SO" ] || printf '# Việc giao cho Claude qua Telegram\n\n| # | Giao lúc | Việc | Phiên | Trạng thái |\n|---|---|---|---|---|\n' > "$SO"
export PATH="$HOME/.bun/bin:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

LOI_DAN() { cat <<EOF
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

sid_cua() { grep "^| $1 |" "$SO" | awk -F'|' '{gsub(/ /,"",$5); print $5}'; }
ten_cua() { # cắt theo chữ (không theo byte) để không hỏng chữ có dấu
  echo "Telegram #$1 · $(grep "^| $1 |" "$SO" | awk -F'|' '{print $4}' | python3 -I -c 'import sys;print(sys.stdin.read().strip()[:40])')"; }
man_hinh_cua() { screen -ls 2>/dev/null | awk -v t=".task-$1" '$1 ~ t"$" {print $1; exit}'; }

chay() { # $1 số việc, $2 tên hiện trong app, $3 cờ phiên (--session-id / --resume) $4 id, $5 lời nhắn
  # Bỏ mọi biến môi trường CLAUDE* (phiên gọi có thể là phiên khác) và thư mục token của bot (phiên việc không được giành bot).
  # Chế độ Auto: Claude tự làm, bộ phân loại an toàn tự chặn việc trông nguy hiểm; TELEGRAM_VIEC=1 bật thêm cổng duyệt (approval-gate.py): đa số tự chạy + ghi sổ, chỉ gửi/đăng/tốn tiền/đẩy đè mới hỏi David.
  # Việc tổng hợp tin nhắn cần Claude in Chrome (đọc Zalo/Messenger/Telegram web): nhận theo lời giao hoặc tên việc trong sổ (David 17/11/2026).
  local CHROME=""
  printf '%s\n%s' "$5" "$(grep "^| $1 |" "$SO" 2>/dev/null)" | grep -qiE 'tổng hợp tin|message-digest|zalo|messenger' && CHROME="--chrome"
  screen -dmS "task-$1" -h 3000 bash -c "cd '$NAO' && for v in \$(env | grep -o '^CLAUDE[A-Z_]*'); do unset \$v; done; unset TELEGRAM_STATE_DIR ENABLE_TOOL_SEARCH ENABLE_CLAUDEAI_MCP_SERVERS CLAUDE_CODE_DISABLE_AUTO_MEMORY; export TELEGRAM_VIEC=1; exec claude $3 $4 $CHROME --remote-control=\"\$1\" --permission-mode auto \"\$0\"" "$5" "$2"
}

go_vao() { # gõ một tin vào phiên đang mở
  local s=$(man_hinh_cua "$1"); [ -z "$s" ] && return 1
  # Không bấm Esc: Esc ngắt việc đang làm. Phiên đang bận thì Claude tự xếp hàng tin này.
  screen -S "$s" -p 0 -X stuff "$2"; sleep 1; screen -S "$s" -p 0 -X stuff $'\r'
}

doi_trang_thai() { # $1 số, $2 trạng thái mới
  python3 -I - "$SO" "$1" "$2" <<'PY'
import sys
p,so,tt=sys.argv[1:]; ls=open(p).read().split('\n')
for i,l in enumerate(ls):
    if l.startswith(f'| {so} |'):
        c=l.split('|'); c[5]=f' {tt} '; ls[i]='|'.join(c)
open(p,'w').write('\n'.join(ls))
PY
}

case "$1" in
  --continue)
    SID=$(sid_cua "$2"); [ -z "$SID" ] && { echo "Không có việc #$2"; exit 1; }
    if go_vao "$2" "$3"; then
      doi_trang_thai "$2" "đang làm (tiếp $(date +%H:%M))"; echo "Đã gõ vào phiên việc #$2"
    else
      chay "$2" "$(ten_cua "$2")" --resume "$SID" "David nhắn qua Telegram: $3"
      doi_trang_thai "$2" "đang làm (mở lại $(date +%H:%M))"; echo "Phiên việc #$2 đã đóng, đã mở lại và chuyển lời."
    fi ;;
  --stop)
    S=$(man_hinh_cua "$2"); [ -n "$S" ] && screen -S "$S" -X quit && doi_trang_thai "$2" "đã đóng $(date '+%d/%m %H:%M')" && echo "Đã đóng phiên việc #$2" || echo "Việc #$2 không mở" ;;
  --status)
    doi_trang_thai "$2" "$3" ;;
  *)
    [ -z "$1" ] && { echo "Thiếu yêu cầu"; exit 1; }
    N=$(( $(cat "$TT/assigned-task-count" 2>/dev/null || echo 0) + 1 )); echo $N > "$TT/assigned-task-count"
    SID=$(uuidgen | tr 'A-Z' 'a-z')
    printf '| %s | %s | %s | %s | đang làm |\n' "$N" "$(date '+%Y-%m-%d %H:%M')" "$(echo "$*" | tr '|\n' '/ ' | python3 -I -c 'import sys;print(sys.stdin.read().strip()[:120])')" "$SID" >> "$SO"
    chay "$N" "$(ten_cua "$N")" --session-id "$SID" "$(LOI_DAN $N)

Yêu cầu nguyên văn của David: $*"
    echo "Đã giao việc #$N. Anh xem trực tiếp trong app Claude (phiên \"$(ten_cua "$N")\"), xong hoặc cần anh quyết Claude sẽ nhắn ở đây." ;;
esac
