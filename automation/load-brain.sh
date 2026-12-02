#!/bin/bash
# Hook SessionStart (mọi phiên Claude Code, mọi thư mục): đưa vào đầu phiên bảng chỉ đường tới bộ não của David
# bằng đường dẫn đầy đủ, lệnh bắt buộc đọc trước việc đầu tiên, và trạng thái việc hiện tại (David 28/11/2026:
# "mở bất kì phiên mới nào thì cũng mặc định phải đọc qua bộ não trước").
# Nạp sẵn (qua ~/.claude/CLAUDE.md): luật chung, sáu luật AGENTS.md, mục tiêu, hồ sơ david.md; cuối bảng là phần của bot Thư ký
# (hàng chờ bộ não, tin nhắn thư ký 24 giờ qua). Phần dài đọc theo việc,
# để mỗi phiên chỉ tốn khoảng 8 nghìn token nạp sẵn thay vì khoảng 40 nghìn (David chọn 28/11/2026).
# Bỏ qua: phiên bot Sổ nhớ (đã có luật riêng, tối ưu token).
REPO="$(cd "$(dirname "$0")/.." && pwd)"
HOOK_INPUT=$(cat 2>/dev/null)
CWD=$(printf '%s' "$HOOK_INPUT" | python3 -c "import json,sys
try: print(json.load(sys.stdin).get('cwd',''))
except Exception: print('')" 2>/dev/null)
case "$CWD" in "$HOME/Documents/2-personal/notebook-bot"*) exit 0;; esac
[ -n "${TELEGRAM_STATE_DIR:-}" ] && exit 0

cat <<EOF
BỘ NÃO CỦA DAVID — đọc trước khi làm (bắt buộc ở mọi phiên, mọi thư mục)
Gốc bộ não: $REPO (đường dẫn tương đối trong AGENTS.md tính từ đây). Đã nạp sẵn: luật chung, AGENTS.md (sáu luật), goals.md, david.md.
Trước việc đầu tiên David giao (không áp dụng cho câu hỏi nhanh, tra cứu), mở đúng phần cần, đọc theo thứ tự:
1. $REPO/knowledge-base/root-thinking.md — cách nghĩ gốc của mọi việc (bốn khối)
2. $REPO/skills/working-standards.md — thói quen chung mọi việc (mục 0–4)
3. $REPO/process-tree.md — cây quy trình: tìm quy trình của việc; có quy trình thì tự làm trọn, chưa có thì trình 4 phần chờ "duyệt"
4. $REPO/status-report.md — việc đang làm, việc chờ David quyết
5. $REPO/knowledge-base/memory/MEMORY.md — mục lục bài học, quyết định: mở file liên quan
6. $REPO/knowledge-base/role-models/README.md — làm việc gì cũng học từ hình mẫu đã thành công
Tìm nhanh: grep -i "<từ khoá>" $REPO/knowledge-base/index-catalog.md rồi mở đúng file. Thuật ngữ: $REPO/knowledge-base/glossary.md
Việc công ty Veltrix: ~/Documents/brain-veltrix/AGENTS.md. Cuối việc: cập nhật bộ não và đẩy lên GitHub theo luật một GitHub công khai giữ toàn bộ bộ não.
EOF

# Trạng thái hiện tại: dòng việc của ba mục đầu status-report.md (gọn, tối đa khoảng 1.500 chữ)
if [ -f "$REPO/status-report.md" ]; then
  echo "--- Trạng thái hiện tại (status-report.md) ---"
  awk '/^## (Ưu tiên|Đang làm chưa xong|Chờ David quyết định)/{f=1; print; next} /^## /{f=0} f && /^[-|0-9]/' "$REPO/status-report.md" \
    | cut -c1-220 | head -c 1500
  echo
fi

# Phần của bot Thư ký (một bộ não chung): hàng chờ bộ não và tin David nhắn thư ký trong 24 giờ qua, để lúc mở Claude Code
# đã thấy ngay điều David vừa trao đổi từ xa (David 03/12/2026: "chung một bộ nhớ, chung một nhật ký, chung một bộ não").
if [ -f "$REPO/automation/notebook-bot/secretary-summary.py" ]; then
  python3 -I "$REPO/automation/notebook-bot/secretary-summary.py" 2>/dev/null | head -c 4000
fi
exit 0
