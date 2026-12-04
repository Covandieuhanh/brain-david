#!/bin/bash
# Gửi David một tin báo cáo qua bot Thư ký (bot Telegram duy nhất), và ghi vào sổ để bot tra lại được.
# Dùng: bash automation/notebook-bot/report.sh "✅ Xong: … · Còn lại: … · Chờ anh: …"
# Mọi phiên Claude trên Mac đều dùng được (thói quen cuối việc). Chỉ gửi cho David (allowFrom trong access.json).
# Luật báo gọn (David xác nhận hai lần 04/12/2026; nguồn: automation/notebook-bot/README.md mục "Luật báo gọn"):
#   chỉ nhắn khi David cần làm gì; việc tự xử lý xong thì dùng --log-only (ghi sổ, không nhắn); mỗi tin tối đa 3 dòng.
# --log-only: chỉ ghi vào sổ báo cáo claude-report.md, không gửi Telegram (việc AI tự xử lý xong; tin tổng kết tuần đọc lại sổ này).
# --send-only: chỉ gửi, không ghi sổ báo cáo (bot-watchdog dùng cho nhắc giờ và cảnh báo).
# Gửi hỏng (ví dụ mất mạng) sau 3 lần thử: tin vào hàng chờ .status/send-queue/, bot-watchdog gửi lại khi có mạng (kèm giờ gốc).
# REPORT_SKIP_QUEUE=1: không đưa vào hàng chờ (bot-watchdog tự thử lại nhắc giờ, và khi gửi lại từ hàng chờ).
# --image <file>: gửi kèm một ảnh (gửi ảnh trước, tin chữ ngay sau) — lịch đăng bài dùng để David chép bài và ảnh đi đăng.
# --notebook và --button '<json>': cờ của thời hai bot, vẫn nhận để lời gọi cũ không hỏng nhưng không còn tác dụng (một bot, không nút bấm).
RECORD_REPORT=1; IMAGE=""; LOG_ONLY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --send-only) RECORD_REPORT=0; shift ;;
    --log-only) LOG_ONLY=1; shift ;;
    --image) IMAGE="$2"; shift 2 ;;
    --notebook) shift ;;
    --button) shift 2 ;;
    *) break ;;
  esac
done
MESSAGE="$*"
[ -z "$MESSAGE" ] && { echo "Thiếu nội dung báo cáo"; exit 1; }
CHANNEL_DIRECTORY="$HOME/.claude/channels/so-tay"
REPORT_FILE="$HOME/Documents/2-personal/notebook-bot/claude-report.md"
NOW_TEXT=$(date "+%Y-%m-%d %H:%M")

if [ "$RECORD_REPORT" = 1 ]; then
  [ -e "$REPORT_FILE" ] || printf '# Báo cáo của các phiên Claude\n\n' > "$REPORT_FILE"
  printf -- '- %s · %s\n' "$NOW_TEXT" "$(echo "$MESSAGE" | tr '\n' ' ')" >> "$REPORT_FILE"
fi

[ "$LOG_ONLY" = 1 ] && { echo "Đã ghi vào sổ báo cáo, không nhắn David (việc tự xử lý xong)"; exit 0; }

# Chặn tin dài: quá 3 dòng có chữ hoặc quá 500 ký tự thì bản đầy đủ ghi vào thư mục report-details của sổ,
# tin gửi đi chỉ giữ 3 dòng đầu (mỗi dòng tối đa 160 ký tự) kèm câu báo chỗ để bản đầy đủ.
TEXT_LINE_COUNT=$(printf '%s\n' "$MESSAGE" | grep -c '[^[:space:]]')
# Nhắc giờ David tự đặt (kèm danh sách việc chưa xong) và tin gửi lại khi mất mạng giữ nguyên độ dài: REPORT_KEEP_LENGTH=1.
if [ "${REPORT_KEEP_LENGTH:-0}" != 1 ] && { [ "$TEXT_LINE_COUNT" -gt 3 ] || [ "${#MESSAGE}" -gt 500 ]; }; then
  DETAIL_DIRECTORY="$HOME/Documents/2-personal/notebook-bot/report-details"; mkdir -p "$DETAIL_DIRECTORY"
  DETAIL_FILE="$DETAIL_DIRECTORY/$(date +%Y-%m-%d-%H%M%S).md"; printf '%s\n' "$MESSAGE" > "$DETAIL_FILE"
  MESSAGE="$(printf '%s\n' "$MESSAGE" | grep '[^[:space:]]' | head -3 | LC_ALL=en_US.UTF-8 cut -c1-160)
(bản đầy đủ: sổ nhớ report-details/$(basename "$DETAIL_FILE"))"
fi

TOKEN=$(sed -n 's/^TELEGRAM_BOT_TOKEN=//p' "$CHANNEL_DIRECTORY/.env" 2>/dev/null)
CHAT=$(python3 -c "import json;print(json.load(open('$CHANNEL_DIRECTORY/access.json'))['allowFrom'][0])" 2>/dev/null)
if [ -z "$TOKEN" ] || [ -z "$CHAT" ]; then echo "Chưa cài bot gửi tin: chỉ ghi vào sổ"; exit 0; fi

if [ -n "$IMAGE" ]; then
  if [ -f "$IMAGE" ]; then
    curl -s -m 60 "https://api.telegram.org/bot$TOKEN/sendPhoto" -F "chat_id=$CHAT" -F "photo=@$IMAGE" | grep -q '"ok":true' \
      || echo "Gửi ảnh lỗi: $IMAGE"
  else echo "Không thấy ảnh: $IMAGE"; fi
fi
# Số #N ở dòng đầu cho MỌI tin gửi David (David yêu cầu 20/11, 29/11 hai lần, 30/11, 01/12: tin máy gửi thẳng vẫn thiếu số).
# Dùng chung dãy số với bot: mục "Số tin đã gửi" cuối interests.md, số tiếp theo = số lớn nhất + 1. Tin đã có "#<số>" ở đầu
# (bot tự đánh, hoặc tin gửi lại từ hàng chờ) thì giữ nguyên. Chỉ ghi sổ khi đã gửi được hoặc đã vào hàng chờ, nên gửi hỏng rồi thử lại vẫn giữ số.
MESSAGE_NUMBER_FILE="$HOME/Documents/2-personal/notebook-bot/interests.md"; NUMBER_LINE=""
if ! [[ "$MESSAGE" =~ ^#[0-9] ]] && [ -f "$MESSAGE_NUMBER_FILE" ]; then
  NUMBER=$(( $(grep -oE '^- #[0-9]+' "$MESSAGE_NUMBER_FILE" | tr -dc '0-9\n' | sort -n | tail -1) + 1 ))
  MESSAGE="#$NUMBER · $MESSAGE"
  NUMBER_LINE="- #$NUMBER · $NOW_TEXT · $(echo "$MESSAGE" | head -1 | sed -E 's/^#[0-9]+ · //' | cut -c1-120) (máy gửi thẳng)"
fi
record_number() { [ -n "$NUMBER_LINE" ] && printf '%s\n' "$NUMBER_LINE" >> "$MESSAGE_NUMBER_FILE"; }
for ATTEMPT in 1 2 3; do
  RESPONSE=$(curl -s -m 20 "https://api.telegram.org/bot$TOKEN/sendMessage" \
    --data-urlencode "chat_id=$CHAT" --data-urlencode "text=$MESSAGE")
  echo "$RESPONSE" | grep -q '"ok":true' && { record_number; echo "Đã báo David qua Telegram"; exit 0; }
  [ "$ATTEMPT" -lt 3 ] && sleep 5
done
if [ "${REPORT_SKIP_QUEUE:-0}" != 1 ]; then
  QUEUE_DIRECTORY="$HOME/Documents/2-personal/notebook-bot/.status/send-queue"; mkdir -p "$QUEUE_DIRECTORY"
  printf '%s\n%s' "$NOW_TEXT" "$MESSAGE" > "$QUEUE_DIRECTORY/$(date +%s)-$$.notebook-bot.txt"; record_number
  echo "Gửi Telegram lỗi: đã vào hàng chờ, có mạng máy tự gửi lại"; exit 1
fi
echo "Gửi Telegram lỗi"; exit 1
