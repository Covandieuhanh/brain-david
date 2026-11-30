#!/bin/bash
# Gửi David một tin báo cáo qua bot Thư ký (bot Telegram duy nhất), và ghi vào sổ để bot tra lại được.
# Dùng: bash automation/notebook-bot/report.sh "✅ Xong: … · Còn lại: … · Chờ anh: …"
# Mọi phiên Claude trên Mac đều dùng được (thói quen cuối việc). Chỉ gửi cho David (allowFrom trong access.json).
# --send-only: chỉ gửi, không ghi sổ báo cáo (bot-watchdog dùng cho nhắc giờ và cảnh báo).
# Gửi hỏng (mất mạng…) sau 3 lần thử: tin vào hàng chờ .status/send-queue/, bot-watchdog gửi lại khi có mạng (kèm giờ gốc).
# BAO_CAO_KHONG_CHO=1: không đưa vào hàng chờ (bot-watchdog tự thử lại nhắc giờ, và khi gửi lại từ hàng chờ).
# --image <file>: gửi kèm một ảnh (gửi ảnh trước, tin chữ ngay sau) — lịch đăng bài dùng để David chép bài + ảnh đi đăng.
# --notebook và --nut '<json>': cờ của thời hai bot, vẫn nhận để lời gọi cũ không hỏng nhưng không còn tác dụng (một bot, không nút bấm).
GHI=1; ANH=""
while [ $# -gt 0 ]; do
  case "$1" in
    --send-only) GHI=0; shift ;;
    --image) ANH="$2"; shift 2 ;;
    --notebook) shift ;;
    --nut) shift 2 ;;
    *) break ;;
  esac
done
TIN="$*"
[ -z "$TIN" ] && { echo "Thiếu nội dung báo cáo"; exit 1; }
KENH="$HOME/.claude/channels/so-tay"
SO="$HOME/Documents/2-personal/notebook-bot/claude-report.md"
LUC=$(date "+%Y-%m-%d %H:%M")

if [ "$GHI" = 1 ]; then
  [ -e "$SO" ] || printf '# Báo cáo của các phiên Claude\n\n' > "$SO"
  printf -- '- %s · %s\n' "$LUC" "$(echo "$TIN" | tr '\n' ' ')" >> "$SO"
fi

TOKEN=$(sed -n 's/^TELEGRAM_BOT_TOKEN=//p' "$KENH/.env" 2>/dev/null)
CHAT=$(python3 -c "import json;print(json.load(open('$KENH/access.json'))['allowFrom'][0])" 2>/dev/null)
if [ -z "$TOKEN" ] || [ -z "$CHAT" ]; then echo "Chưa cài bot gửi tin: chỉ ghi vào sổ"; exit 0; fi

if [ -n "$ANH" ]; then
  if [ -f "$ANH" ]; then
    curl -s -m 60 "https://api.telegram.org/bot$TOKEN/sendPhoto" -F "chat_id=$CHAT" -F "photo=@$ANH" | grep -q '"ok":true' \
      || echo "Gửi ảnh lỗi: $ANH"
  else echo "Không thấy ảnh: $ANH"; fi
fi
# Số #N ở dòng đầu cho MỌI tin gửi David (David yêu cầu 20/11, 29/11 hai lần, 30/11, 01/12: tin máy gửi thẳng vẫn thiếu số).
# Dùng chung dãy số với bot: mục "Số tin đã gửi" cuối interests.md, số tiếp theo = số lớn nhất + 1. Tin đã có "#<số>" ở đầu
# (bot tự đánh, hoặc tin gửi lại từ hàng chờ) thì giữ nguyên. Chỉ ghi sổ khi đã gửi được hoặc đã vào hàng chờ, nên gửi hỏng rồi thử lại vẫn giữ số.
SOTIN="$HOME/Documents/2-personal/notebook-bot/interests.md"; GHISO=""
if ! [[ "$TIN" =~ ^#[0-9] ]] && [ -f "$SOTIN" ]; then
  N=$(( $(grep -oE '^- #[0-9]+' "$SOTIN" | tr -dc '0-9\n' | sort -n | tail -1) + 1 ))
  TIN="#$N · $TIN"
  GHISO="- #$N · $LUC · $(echo "$TIN" | head -1 | sed -E 's/^#[0-9]+ · //' | cut -c1-120) (máy gửi thẳng)"
fi
ghi_so() { [ -n "$GHISO" ] && printf '%s\n' "$GHISO" >> "$SOTIN"; }
for LAN in 1 2 3; do
  KQ=$(curl -s -m 20 "https://api.telegram.org/bot$TOKEN/sendMessage" \
    --data-urlencode "chat_id=$CHAT" --data-urlencode "text=$TIN")
  echo "$KQ" | grep -q '"ok":true' && { ghi_so; echo "Đã báo David qua Telegram"; exit 0; }
  [ "$LAN" -lt 3 ] && sleep 5
done
if [ "${BAO_CAO_KHONG_CHO:-0}" != 1 ]; then
  CHO="$HOME/Documents/2-personal/notebook-bot/.status/send-queue"; mkdir -p "$CHO"
  printf '%s\n%s' "$LUC" "$TIN" > "$CHO/$(date +%s)-$$.notebook-bot.txt"; ghi_so
  echo "Gửi Telegram lỗi: đã vào hàng chờ, có mạng máy tự gửi lại"; exit 1
fi
echo "Gửi Telegram lỗi"; exit 1
