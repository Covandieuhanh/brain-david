#!/bin/bash
# Canh bot Sổ nhớ: launchd chạy script này suốt (KeepAlive), mỗi phút kiểm một vòng.
# Lịch tự chạy: automation/schedule/run-schedule-table.md, tới giờ mở phiên hiện trong app Claude (Remote Control), tài khoản nào cũng được.
# Tự sửa: phiên chết · thừa phiên · máy chủ Telegram chết hoặc mất kết nối mạng · phiên treo · hộp thoại chặn · đổi tài khoản (cả đổi trên app: mở sẵn đăng nhập Terminal) ·
#         làm mới ngữ cảnh 4h sáng. Việc theo giờ: tóm tắt 7h, nhắc đúng giờ (gửi thẳng, không cần Claude), sao lưu Drive 3h.
# Báo David qua Telegram (gửi thẳng) khi: chưa đăng nhập Claude · hết hạn mức · mở lại liên tục · mất mạng lâu.
# Mac ngủ / mất mạng (gặp 15–16/11: gập máy chạy pin, ngủ 15 giờ, lịch 7h bị bỏ): khi có mạng và Mac thức hẳn (hai vòng liền nhau)
#   thì chạy bù lịch lỡ (đuôi "· bù Nh"), nhắc giờ lỡ dưới 12 giờ (ghi "trễ"), gửi lại tin trong hàng chờ, gõ [SAU-MAT-MANG] vào bot, nhắn David 📶.
#   Lúc Mac chỉ tỉnh vài giây (DarkWake) thì không mở/làm mới phiên nào: phiên mở ra sẽ đông cứng khi máy ngủ lại.
export PATH="$HOME/.bun/bin:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8

SCRIPT_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"
DATA="$HOME/Documents/2-personal/notebook-bot"
STATUS_DIRECTORY="$DATA/.status"
SESSION_NAME="notebook-bot"
CHANNEL_DIRECTORY="$HOME/.claude/channels/so-tay"   # thư mục riêng: phiên Claude khác không thấy token nên không giành bot
TOKEN_FILE="$CHANNEL_DIRECTORY/.env"
# Mã đăng nhập dài hạn của Claude (~1 năm, David tự tạo bằng "claude setup-token", không lên GitHub): có thì bot dùng mã này,
# không phụ thuộc đăng nhập Terminal (đăng nhập thường có lúc mất khi Mac ngủ + mất mạng lâu, gặp 17/11 19:44).
# Phiên lịch / phiên việc hiện trong app (Remote Control) vẫn cần đăng nhập thường.
LONG_TERM_TOKEN_FILE="$CHANNEL_DIRECTORY/claude-token"
DRIVE="$HOME/Library/CloudStorage/GoogleDrive-covandieuhanh@gmail.com/Drive của tôi/mac-backup/notebook-bot"
mkdir -p "$STATUS_DIRECTORY"
LOG="$STATUS_DIRECTORY/bot-watchdog.log"
log_line() { echo "$(date '+%F %T') $*" >> "$LOG"; }

# Chỉ một bản canh chạy: bản mới tắt bản cũ còn sót.
PREVIOUS_PID=$(cat "$STATUS_DIRECTORY/watchdog.pid" 2>/dev/null)
if [ -n "$PREVIOUS_PID" ] && [ "$PREVIOUS_PID" != "$$" ] && kill -0 "$PREVIOUS_PID" 2>/dev/null; then kill "$PREVIOUS_PID"; sleep 1; fi
echo $$ > "$STATUS_DIRECTORY/watchdog.pid"

# launchd xếp tiến trình nền vào hàng ưu tiên thấp (đọc/sửa file chậm 10 giây mỗi lần): gỡ ra cho bot chạy như app thường.
taskpolicy -B -p $$ 2>/dev/null; taskpolicy -t 0 -l 0 -p $$ 2>/dev/null
# Giữ Mac không ngủ (khi cắm điện) chừng nào script còn chạy. Gập máy thì macOS vẫn ngủ.
caffeinate -is -w $$ &

# Tên "notebook-bot" là đầu của "notebook-bot-watchdog" nên screen -S "notebook-bot" bị nhầm: luôn gọi phiên bot bằng mã đủ (12345.notebook-bot).
bot_session() { screen -ls 2>/dev/null | awk -v suffix=".$SESSION_NAME" '$1 ~ suffix"$" {print $1; exit}'; }
bot_running() { [ -n "$(bot_session)" ]; }
telegram_server_pid() { pgrep -fx ".*/bun server\.ts" | head -1; }  # khớp đúng tiến trình, không khớp lệnh khác có chữ "bun server.ts"
has_long_term_token() { [ -s "$LONG_TERM_TOKEN_FILE" ]; }
bot_account() { has_long_term_token && echo "long-term-token" || terminal_account; } # bot dùng mã dài hạn nếu có, không thì đăng nhập thường
terminal_account() { env -u CLAUDE_CODE_OAUTH_TOKEN claude auth status 2>/dev/null | python3 -c "import json,sys;status=json.load(sys.stdin);print(status.get('email','') if status.get('loggedIn') else '')" 2>/dev/null; }
app_account() { # tài khoản app Claude trên Mac đang dùng = thư mục phiên app vừa được ghi gần nhất (chỉ đọc tên thư mục, không can thiệp vào mã đăng nhập)
  ls -td "$HOME/Library/Application Support/Claude/claude-code-sessions"/*/*/ 2>/dev/null | head -1 | awk -F/ '{print $(NF-2)}'; }
session_age() { echo $(( $(date +%s) - $(cat "$STATUS_DIRECTORY/opened-at" 2>/dev/null || echo 0) )); }
type_into_bot() { # gõ một tin vào phiên bot; lỗi nếu bot chưa sẵn sàng
  bot_running && [ -n "$(telegram_server_pid)" ] || return 1
  # Dán qua bộ đệm của screen: "stuff" bỏ im lặng chuỗi dài hơn ~1024 byte (tin hỏi thói quen kèm việc chưa xong ~1900 byte bị mất, gặp 14/11).
  printf '%s' "$1" > "$STATUS_DIRECTORY/typed-message.txt"
  screen -S "$(bot_session)" -p 0 -X readbuf -e utf8 "$STATUS_DIRECTORY/typed-message.txt" && screen -S "$(bot_session)" -p 0 -X paste . || return 1
  sleep 2; screen -S "$(bot_session)" -p 0 -X stuff $'\r'
}
BOT_HISTORY_DIRECTORY="$HOME/.claude/projects/$(printf %s "$HOME/Documents/2-personal/notebook-bot" | tr -c 'A-Za-z0-9' -)"   # thư mục phiên Claude của bot
bot_received() { # $1 nội dung, $2 khoá: tin thẻ máy đã vào lịch sử phiên bot chưa (dòng có đầu tin + giờ khung ở cuối)
  find "$BOT_HISTORY_DIRECTORY" -name '*.jsonl' -mmin -120 -print0 2>/dev/null | xargs -0 grep -hF -- "${1:0:24}" 2>/dev/null | grep -qF -- " ${2:0:16}\""; }
clear_waiting() { [ -f "$STATUS_DIRECTORY/bot-waiting" ] && { grep -vF -- "$1" "$STATUS_DIRECTORY/bot-waiting" > "$STATUS_DIRECTORY/bot-waiting.temporary"; mv "$STATUS_DIRECTORY/bot-waiting.temporary" "$STATUS_DIRECTORY/bot-waiting"; }; }
screen_text() { rm -f "$STATUS_DIRECTORY/screen.txt"; screen -S "$(bot_session)" -p 0 -X hardcopy "$STATUS_DIRECTORY/screen.txt" 2>/dev/null; sleep 1; LC_ALL=C tr -d '\000' < "$STATUS_DIRECTORY/screen.txt" 2>/dev/null; }
send_direct() { REPORT_SKIP_QUEUE=1 bash "$SCRIPT_DIRECTORY/report.sh" --send-only "$1" >/dev/null 2>&1; } # gửi David, không qua Claude (lỗi thì vòng sau tự thử lại, không vào hàng chờ)
send_reminder() { REPORT_SKIP_QUEUE=1 bash "$SCRIPT_DIRECTORY/report.sh" --send-only --notebook "$1" >/dev/null 2>&1; } # nhắc giờ, cảnh báo máy, 📶: đều qua bot Thư ký
late_label() { # $1 "YYYY-MM-DD HH:MM" giờ hẹn: trễ quá 60 phút thì in nhãn trễ
  local appointment_epoch=$(date -j -f "%Y-%m-%d %H:%M" "$1" +%s 2>/dev/null || echo "$NOW_EPOCH")
  [ $(( NOW_EPOCH - appointment_epoch )) -gt 3600 ] && echo " (trễ, hẹn ${1:11:5} ${1:8:2}/${1:5:2} — Mac ngủ hoặc mất mạng)"; }
bot_idle_seconds() { local latest_file=$(ls -t "$BOT_HISTORY_DIRECTORY"/*.jsonl 2>/dev/null | head -1); [ -n "$latest_file" ] && echo $(( $(date +%s) - $(stat -f %m "$latest_file") )) || echo 99999; }
# Ba loại tin máy gửi (David duyệt 01/12/2026; hình mẫu Văn phòng Thư ký Nhà Trắng: điều tiết dòng thông tin, đủ và đúng lúc, không để chủ quá tải):
#   1. việc của thư ký (nhắc giờ, tổng hợp, hẹn): gửi như thường, report.sh gắn số #N;
#   2. sự cố máy tự xử lý được: không nhắn, ghi .status/machine-notes, tóm tắt sáng thêm một dòng "Máy:";
#   3. sự cố cần David tự làm: một tin lời thường, dòng đầu "Cần anh làm 1 việc", không dán màn hình kỹ thuật.
machine_note() { # loại 2. $1 khoá (mỗi khoá một dòng mỗi ngày), $2 nội dung lời thường
  grep -q "^$(date +%F) [0-9:]* · $1 · " "$STATUS_DIRECTORY/machine-notes" 2>/dev/null && return 0
  echo "$(date '+%F %H:%M') · $1 · $2" >> "$STATUS_DIRECTORY/machine-notes"; log_line "thêm dòng Máy cho tóm tắt sáng: $1"; }
alert_david() { # loại 3. $1 khoá, $2 số giây giữa hai lần báo, $3 dòng đầu, $4 nội dung (câu 1: chuyện gì, việc thư ký nào bị ảnh hưởng; câu 2: anh cần làm gì)
  local alert_file="$STATUS_DIRECTORY/alert-$1"
  [ $(( $(date +%s) - $(cat "$alert_file" 2>/dev/null || echo 0) )) -lt "$2" ] && return 0
  send_direct "$3

$4" && date +%s > "$alert_file" && log_line "báo David: $1"; }
need_david() { alert_david "$1" "$2" "Cần anh làm 1 việc" "$3"; }
task_name() { case "$1" in # tên việc tự chạy bằng lời thường cho tin gửi David
  message-digest) echo "tổng hợp tin nhắn";; nightly-collect-and-classify) echo "gom và phân loại đêm";;
  daily-standards-check) echo "kiểm chuẩn mực hằng ngày";; weekly-packaging) echo "đóng gói sản phẩm tuần";;
  weekly-self-learning) echo "tự học tuần";; *) echo "$1";; esac; }
stop_bot() { # tắt mọi phiên bot (kể cả phiên thừa) và máy chủ Telegram còn sót
  screen -ls 2>/dev/null | awk -v suffix=".$SESSION_NAME" '$1 ~ suffix"$" {print $1}' | while read -r id; do screen -S "$id" -X quit; done
  sleep 3; pkill -f "^claude --channels" 2>/dev/null; sleep 1; }
open_bot() { # $1 lý do
  echo "$(date +%s)" >> "$STATUS_DIRECTORY/open-count"
  screen -dmS "$SESSION_NAME" -h 2000 bash -c "cd '$DATA' && { [ -s '$LONG_TERM_TOKEN_FILE' ] && export CLAUDE_CODE_OAUTH_TOKEN=\$(cat '$LONG_TERM_TOKEN_FILE'); }; TELEGRAM_STATE_DIR=$CHANNEL_DIRECTORY MCP_TIMEOUT=120000 ENABLE_TOOL_SEARCH=false ENABLE_CLAUDEAI_MCP_SERVERS=false CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 exec claude --channels plugin:telegram@claude-plugins-official --permission-mode dontAsk --model sonnet --tools Read,Edit,Write,Grep,Glob,Bash"
  date +%F > "$STATUS_DIRECTORY/opened-date"; echo "$ACCOUNT" > "$STATUS_DIRECTORY/accounts"; date +%s > "$STATUS_DIRECTORY/opened-at"; rm -f "$STATUS_DIRECTORY/version-from" "$STATUS_DIRECTORY/offline-since" "$STATUS_DIRECTORY/restated"
  log_line "mở phiên bot ($1)"
  # Mở lại liên tục (>4 lần trong 30 phút) là có lỗi không tự sửa được.
  local recent_openings=$(awk -v since=$(( $(date +%s) - 1800 )) '$1>since' "$STATUS_DIRECTORY/open-count" | wc -l | tr -d ' ')
  [ "$recent_openings" -gt 4 ] && need_david reopen 3600 "Thư ký đang trục trặc: máy phải tự mở lại $recent_openings lần trong 30 phút, tin anh nhắn có thể trả lời chậm.
Anh nhờ một phiên Claude trên Mac xem giúp."
  sleep 25; [ -z "$(telegram_server_pid)" ] && { log_line "mở phiên chưa có máy chủ, nối lại"; reconnect_telegram; sleep 10; }
  # Không gõ [KHOI-DONG]: mỗi lần gõ tốn một lượt nạp ngữ cảnh, luật đã nằm trong CLAUDE.md (22/11/2026).
}
reconnect_telegram() { # nối lại máy chủ Telegram trong phiên (Claude đôi khi bỏ qua bước bật máy chủ lúc mở phiên)
  screen -S "$(bot_session)" -p 0 -X stuff "/mcp reconnect plugin:telegram:telegram"; sleep 1
  screen -S "$(bot_session)" -p 0 -X stuff $'\033'; sleep 0.5; screen -S "$(bot_session)" -p 0 -X stuff $'\r'; }
network_available() { curl -s -m 8 -o /dev/null https://api.telegram.org; }
front_matter() { awk -v key_name="$2" 'NR==1&&/^---$/{inside=1;next} inside&&/^---$/{exit} inside&&index($0,key_name":")==1{sub("^[^:]*:[ ]*","");print;exit}' "$1" 2>/dev/null; } # khung đầu lời giao lịch
result_file_of() { # $1 lời giao lịch, $2 "YYYY-MM-DD HH:MM" giờ gốc: tệp kết quả cần kiểm, khoá khung đầu "check", chỗ trống {date} là ngày của lịch
  local value; value=$(front_matter "$1" check)
  value="${value//\{date\}/${2:0:10}}"
  echo "${value/#\~/$HOME}"; }
chrome_connected() { pgrep -f "chrome-native-host chrome-extension://" >/dev/null; } # tiện ích Claude in Chrome đang nối với máy
wake_chrome() { pgrep -x "Google Chrome" >/dev/null || open -ga "Google Chrome"; } # Chrome tắt thì mở ngầm; tiện ích tự nối khi Chrome chạy
catch_up_deadline() { # $1 tên việc, $2 "YYYY-MM-DD HH:MM" giờ gốc: giờ (epoch) hết hạn chạy bù theo run-schedule-table.md
  local catch_up_hours=$(grep -E "· $1( ·|$)" "$SCRIPT_DIRECTORY/../schedule/run-schedule-table.md" | grep -oE 'bù [0-9]+h' | head -1 | tr -dc 0-9)
  echo $(( $(date -j -f "%Y-%m-%d %H:%M" "$2" +%s 2>/dev/null || echo "$NOW_EPOCH") + ${catch_up_hours:-1} * 3600 )); }
open_login() { # mất đăng nhập thường: mở Terminal "claude auth login" một lần mỗi lần mất (David bấm cho phép; không đăng nhập thay)
  [ -f "$STATUS_DIRECTORY/login-opened" ] && return
  osascript -e 'tell application "Terminal" to activate' -e 'tell application "Terminal" to do script "claude auth login"' >/dev/null 2>&1
  touch "$STATUS_DIRECTORY/login-opened"; log_line "mở Terminal đăng nhập"; }
usage_limit_hit() { # $1 tên việc: màn hình phiên lịch đang báo hết hạn mức Claude ("You've hit your ... limit")
  local schedule_screen; schedule_screen=$(screen -ls 2>/dev/null | awk -v suffix=".schedule-$1" '$1 ~ suffix"$" {print $1; exit}'); [ -z "$schedule_screen" ] && return 1
  rm -f "$STATUS_DIRECTORY/limit-screen.txt"; screen -S "$schedule_screen" -p 0 -X hardcopy "$STATUS_DIRECTORY/limit-screen.txt" 2>/dev/null; sleep 1
  LC_ALL=C tr -d '\000' < "$STATUS_DIRECTORY/limit-screen.txt" 2>/dev/null | LC_ALL=C grep -aqE "hit your .*limit"; local result=$?; rm -f "$STATUS_DIRECTORY/limit-screen.txt"; return $result; }
telegram_connected() { lsof -nP -a -p "$1" -iTCP -sTCP:ESTABLISHED 2>/dev/null | grep -q ':443'; }

# Bộ nhận tin mới (28/11/2026, David duyệt): receive-messages.py nhận tin, ghi hộp thư, gọi Claude theo đợt; không còn phiên bot trong screen.
# Công tắc: có file .status/new-message-received là cách mới; xoá file (và launchctl bootout com.david.notebook-receiver) là về phiên screen cũ.
NEW_RECEIVER=0; [ -f "$STATUS_DIRECTORY/new-message-received" ] && NEW_RECEIVER=1
if [ "$NEW_RECEIVER" = 1 ]; then
  type_into_bot() { python3 -I "$SCRIPT_DIRECTORY/receive-messages.py" --machine "$1" >/dev/null 2>>"$LOG"; }     # thẻ máy vào hàng chờ (cùng chữ thì không trùng)
  bot_received() { python3 -I "$SCRIPT_DIRECTORY/receive-messages.py" --is-queued "$1 ${2:0:16}" 2>/dev/null && return 0
    find "$BOT_HISTORY_DIRECTORY" -name '*.jsonl' -mmin -120 -print0 2>/dev/null | xargs -0 grep -hF -- "${1:0:24}" 2>/dev/null | grep -qF -- " ${2:0:16}"; }
  session_age() { echo 99999; }
fi

# Tự nạp bản mới: bash đọc script một lần lúc mở nên sửa script không có tác dụng tới khi chạy lại
# (gặp 29–30/11/2026: bản chạy từ 29/11 11:42 vẫn tìm lịch sử phiên ở tên thư mục cũ, mọi nhắc thẻ máy bị coi là bot chưa nhận, gõ ba lần rồi gửi thẳng chữ thô).
SCRIPT_FILE="$SCRIPT_DIRECTORY/$(basename "$0")"; SCRIPT_CHANGE_TIME=$(stat -f %m "$SCRIPT_FILE" 2>/dev/null)

while true; do
  if [ -n "$SCRIPT_CHANGE_TIME" ] && [ "$(stat -f %m "$SCRIPT_FILE" 2>/dev/null)" != "$SCRIPT_CHANGE_TIME" ] && bash -n "$SCRIPT_FILE" 2>/dev/null; then
    log_line "script canh bot vừa đổi trong bộ não: nạp bản mới"; pkill -f "caffeinate -is -w $$" 2>/dev/null; exec /bin/bash "$SCRIPT_FILE"
  fi
  # Luật bot (CLAUDE.md của thư mục sổ) luôn là bản trong bộ não; bot nạp bản mới ở lần dọn phiên kế tiếp.
  if [ -f "$SCRIPT_DIRECTORY/bot-rules.md" ] && ! cmp -s "$SCRIPT_DIRECTORY/bot-rules.md" "$DATA/CLAUDE.md"; then
    cp "$SCRIPT_DIRECTORY/bot-rules.md" "$DATA/CLAUDE.md" && log_line "chép luật bot mới từ bộ não vào CLAUDE.md"
  fi
  TODAY=$(date +%F); HOUR=$(date +%H); NOW_EPOCH=$(date +%s)
  # Mac thức hẳn và có mạng chưa: vòng trước cách quá 3 phút là máy vừa ngủ (hoặc chỉ tỉnh chốc lát).
  LAST_ROUND=$(cat "$STATUS_DIRECTORY/last-round" 2>/dev/null || echo "$NOW_EPOCH"); ROUND_GAP=$(( NOW_EPOCH - LAST_ROUND ))
  AWAKE_STABLE=0; [ "$ROUND_GAP" -lt 180 ] && AWAKE_STABLE=1
  NETWORK_UP=0; network_available && NETWORK_UP=1
  if [ "$NETWORK_UP" = 0 ] || [ "$AWAKE_STABLE" = 0 ]; then
    [ -f "$STATUS_DIRECTORY/interrupted-since" ] || { echo "$LAST_ROUND" > "$STATUS_DIRECTORY/interrupted-since"; log_line "gián đoạn (mạng=$NETWORK_UP, cách vòng trước ${ROUND_GAP}s)"; }
  elif [ -f "$STATUS_DIRECTORY/interrupted-since" ]; then
    INTERRUPTED_SINCE=$(cat "$STATUS_DIRECTORY/interrupted-since"); INTERRUPTION_SECONDS=$(( NOW_EPOCH - INTERRUPTED_SINCE )); rm -f "$STATUS_DIRECTORY/interrupted-since"
    log_line "có mạng và Mac thức lại sau ${INTERRUPTION_SECONDS}s"
    [ "$INTERRUPTION_SECONDS" -ge 600 ] && { echo "$INTERRUPTED_SINCE $INTERRUPTION_SECONDS" > "$STATUS_DIRECTORY/just-restated"; : > "$STATUS_DIRECTORY/catch-up-this-run"; date +%s > "$STATUS_DIRECTORY/reconnected-at"; }
  fi
  READY=0; [ "$NETWORK_UP" = 1 ] && [ "$AWAKE_STABLE" = 1 ] && READY=1
  # Giữ nhật ký gọn.
  [ "$(wc -l < "$LOG" 2>/dev/null || echo 0)" -gt 3000 ] && tail -1500 "$LOG" > "$LOG.temporary" && mv "$LOG.temporary" "$LOG"
  [ -f "$STATUS_DIRECTORY/open-count" ] && tail -50 "$STATUS_DIRECTORY/open-count" > "$STATUS_DIRECTORY/open-count.temporary" && mv "$STATUS_DIRECTORY/open-count.temporary" "$STATUS_DIRECTORY/open-count"

  if [ ! -s "$TOKEN_FILE" ]; then log_line "chưa có token"; sleep 300; continue; fi
  ACCOUNT=$(bot_account)
  if [ -z "$ACCOUNT" ]; then
    log_line "chưa đăng nhập Claude"; bot_running && stop_bot
    if [ "$READY" = 1 ]; then open_login; need_david login 21600 "Thư ký đang tắt vì Claude trên Mac bị đăng xuất.
Em đã mở Terminal: trên trình duyệt anh chọn tài khoản rồi bấm cho phép, thư ký tự chạy lại sau 1 phút."; fi
    sleep 60; continue
  fi

  if has_long_term_token && [ "$READY" = 1 ]; then
    if [ -z "$(terminal_account)" ]; then
      open_login; need_david schedule-login 21600 "Claude trên Mac bị đăng xuất nên việc tự chạy (tổng hợp tin nhắn 7:00, gom đêm) sẽ không chạy.
Em đã mở Terminal: trên trình duyệt anh bấm cho phép."
    else rm -f "$STATUS_DIRECTORY/login-opened"; fi
  fi
  has_long_term_token || rm -f "$STATUS_DIRECTORY/login-opened"
  # 1. Đúng một phiên bot đang chạy.
  SESSION_COUNT=$(screen -ls 2>/dev/null | awk -v suffix=".$SESSION_NAME" '$1 ~ suffix"$"' | wc -l | tr -d ' ')
  if [ "$SESSION_COUNT" -gt 1 ]; then log_line "có $SESSION_COUNT phiên, tắt bot thừa"; stop_bot; fi
  if [ "$NEW_RECEIVER" = 1 ]; then
    # Cách mới: tắt phiên bot cũ nếu còn (hai bên cùng nhận tin sẽ giành nhau); bộ nhận tin do launchd giữ sống.
    bot_running && { stop_bot; log_line "chế độ nhận tin mới: tắt phiên bot cũ"; }
    if [ "$READY" = 1 ] && [ $(( NOW_EPOCH - $(cat "$STATUS_DIRECTORY/notebook-heartbeat" 2>/dev/null || echo 0) )) -gt 300 ]; then
      log_line "bộ nhận tin không có nhịp, khởi động lại"; launchctl kickstart -k "gui/$(id -u)/com.david.notebook-receiver" 2>>"$LOG"
      machine_note receive-messages "bộ nhận tin ngừng hơn 5 phút, máy đã tự khởi động lại"
    fi
  elif [ "$READY" = 0 ]; then
    :  # Mac chỉ tỉnh chốc lát hoặc chưa có mạng: giữ nguyên phiên bot, chờ thức hẳn
  elif ! bot_running; then
    stop_bot; open_bot "phiên không chạy"
  elif [ "$ACCOUNT" != "$(cat "$STATUS_DIRECTORY/accounts" 2>/dev/null)" ]; then
    stop_bot; open_bot "đổi tài khoản"
  elif [ "$HOUR" -ge 4 ] && [ "$(cat "$STATUS_DIRECTORY/opened-date" 2>/dev/null)" != "$TODAY" ] && [ "$(bot_idle_seconds)" -gt 300 ]; then
    # làm mới chỉ khi bot nghỉ ≥ 5 phút: đang xử lý tin (ví dụ tin dồn sau mất mạng) mà tắt thì tin mất
    stop_bot; open_bot "làm mới hằng ngày"
  elif [ "$(session_age)" -gt 40 ]; then
    SERVER_PID=$(telegram_server_pid)
    SCREEN_TEXT=$(screen_text)
    if [ -z "$SERVER_PID" ]; then
      # 2. Máy chủ Telegram không chạy (Claude bỏ qua lúc mở phiên, bị giành, 409 kéo dài): gõ /mcp reconnect, 3 lần không được thì mở lại phiên.
      ATTEMPT=$(( $(cat "$STATUS_DIRECTORY/restated" 2>/dev/null || echo 0) + 1 ))
      if [ "$ATTEMPT" -le 3 ]; then echo "$ATTEMPT" > "$STATUS_DIRECTORY/restated"; log_line "nối lại Telegram lần $ATTEMPT"; reconnect_telegram
      else rm -f "$STATUS_DIRECTORY/restated"; stop_bot; open_bot "không có máy chủ Telegram"; fi
    elif ! telegram_connected "$SERVER_PID"; then
      # 3. Máy chủ còn nhưng không giữ kết nối tới Telegram.
      [ -f "$STATUS_DIRECTORY/offline-since" ] || echo "$NOW_EPOCH" > "$STATUS_DIRECTORY/offline-since"
      OFFLINE_SECONDS=$(( NOW_EPOCH - $(cat "$STATUS_DIRECTORY/offline-since") ))
      if network_available; then
        [ "$OFFLINE_SECONDS" -gt 180 ] && { stop_bot; open_bot "mất kết nối Telegram ${OFFLINE_SECONDS}s"; }
      else
        log_line "không có mạng ${OFFLINE_SECONDS}s"
        [ "$OFFLINE_SECONDS" -gt 1800 ] && machine_note offline "Mac mất mạng hơn 30 phút, thư ký tự nối lại khi có mạng"
      fi
    else
      rm -f "$STATUS_DIRECTORY/offline-since" "$STATUS_DIRECTORY/restated"
      # 3b. Phiên mất công cụ Telegram (gặp 02/12/2026 sau /clear: tin vẫn vào phiên nhưng bot không tải được tin thoại,
      #     không trả lời được): mở lại phiên; tin bị lỡ được missed-messages.py đưa lại ở bước tin sót.
      if [ "$(python3 -I "$SCRIPT_DIRECTORY/missed-messages.py" telegram-tools-missing --since "$(cat "$STATUS_DIRECTORY/opened-at" 2>/dev/null || echo 0)" 2>>"$LOG")" = 1 ]; then
        stop_bot; open_bot "phiên thiếu công cụ Telegram"
      fi
      # 4. Hết hạn mức gói Claude: báo David một lần mỗi 3 giờ.
      if echo "$SCREEN_TEXT" | grep -qiE "usage limit|limit reached|hit your limit|reached your|out of (extra )?usage"; then
        alert_david usage-limit 10800 "Thư ký tạm chưa trả lời được" "Gói Claude đã hết hạn mức.
Anh cứ nhắn bình thường, khi có hạn mức thư ký xử lý bù và báo lại."
      fi
      # 5. Hộp thoại chặn (chọn mục, xác nhận): bấm Esc.
      if echo "$SCREEN_TEXT" | grep -qE "Enter to (confirm|select)|to navigate"; then
        log_line "hộp thoại chặn, bấm Esc"; screen -S "$(bot_session)" -p 0 -X stuff $'\033'
      fi
      # 6. Phiên treo: đang làm (có "esc to interrupt") liên tục quá 10 phút thì ngắt, quá 15 phút thì mở lại.
      if echo "$SCREEN_TEXT" | grep -q "esc to interrupt"; then
        [ -f "$STATUS_DIRECTORY/version-from" ] || echo "$NOW_EPOCH" > "$STATUS_DIRECTORY/version-from"
        BUSY_SECONDS=$(( NOW_EPOCH - $(cat "$STATUS_DIRECTORY/version-from") ))
        if [ "$BUSY_SECONDS" -gt 900 ]; then stop_bot; open_bot "treo ${BUSY_SECONDS}s"
        elif [ "$BUSY_SECONDS" -gt 600 ] && [ ! -f "$STATUS_DIRECTORY/disconnected" ]; then log_line "bận ${BUSY_SECONDS}s, ngắt"; screen -S "$(bot_session)" -p 0 -X stuff $'\033'; touch "$STATUS_DIRECTORY/disconnected"; fi
      else
        rm -f "$STATUS_DIRECTORY/version-from" "$STATUS_DIRECTORY/disconnected"
        # 6b. Tin sót (gặp 25–27/11: hết hạn mức tuần, 6 tin David nhắn bị Claude trả lỗi rồi mất sau /clear):
        #     missed-messages.py đọc lịch sử phiên bot, tin nào lượt sau là lỗi thì gõ lại vào bot một khối [TIN-SOT].
        #     Còn hết hạn mức thì khối đó cũng lỗi và vẫn tính là sót: 30 phút sau gõ lại, tới khi bot xử lý được.
        if [ "$NEW_RECEIVER" = 0 ] && [ "$(session_age)" -gt 90 ] && [ $(( NOW_EPOCH - $(cat "$STATUS_DIRECTORY/missed-message-typed" 2>/dev/null || echo 0) )) -gt 1800 ]; then
          MISSED_BLOCK=$(python3 -I "$SCRIPT_DIRECTORY/missed-messages.py" block 2>>"$LOG")
          if [ -n "$MISSED_BLOCK" ] && type_into_bot "$MISSED_BLOCK"; then
            echo "$NOW_EPOCH" > "$STATUS_DIRECTORY/missed-message-typed"; log_line "gõ lại $(grep -c '^- #' <<< "$MISSED_BLOCK") tin sót vào bot"
          fi
        fi
        # 7. Gọn ngữ cảnh (đỡ token): bot nghỉ quá 10 phút thì /clear (22/11/2026: từ 30 xuống 10 phút, ngữ cảnh luôn nhỏ), tin sau bắt đầu sạch (mọi thứ đã nằm trong file).
        LATEST_HISTORY=$(ls -t "$BOT_HISTORY_DIRECTORY/"*.jsonl 2>/dev/null | head -1)
        if [ -n "$LATEST_HISTORY" ]; then
          HISTORY_SIGNATURE="$LATEST_HISTORY $(stat -f %m "$LATEST_HISTORY")"
          if [ $(( NOW_EPOCH - $(stat -f %m "$LATEST_HISTORY") )) -gt 600 ] && [ "$HISTORY_SIGNATURE" != "$(cat "$STATUS_DIRECTORY/cleaned" 2>/dev/null)" ]; then
            screen -S "$(bot_session)" -p 0 -X stuff "/clear"; sleep 1; screen -S "$(bot_session)" -p 0 -X stuff $'\r'
            echo "$HISTORY_SIGNATURE" > "$STATUS_DIRECTORY/cleaned"; log_line "nghỉ 10 phút, /clear"
          fi
        fi
      fi
    fi
  fi

  # Tóm tắt sáng (luật báo cáo kết quả hoặc vấn đề, README sổ nhớ): một tin duy nhất, chỉ việc David cần làm hôm nay.
  # Chờ bản tổng hợp tin nhắn hôm nay (để gộp việc từ tin nhắn vào cùng tin), quá 9 giờ thì gửi luôn.
  # Sự cố máy đã tự xử lý không đưa vào tin, chỉ chuyển sổ machine-notes sang bản trước để tra khi cần.
  # Chỉ đánh dấu đã gửi khi gõ được vào bot (bot chưa sẵn sàng thì thử lại phút sau, tới 12 giờ).
  if [ "$HOUR" -ge 7 ] && [ "$HOUR" -lt 12 ] && [ "$(cat "$STATUS_DIRECTORY/summary" 2>/dev/null)" != "$TODAY" ] \
     && { [ -f "$DATA/messages/digest-$TODAY.md" ] || [ "$HOUR" -ge 9 ]; }; then
    type_into_bot "[TOM-TAT-SANG] Gửi David tin sáng $TODAY theo luật báo cáo kết quả hoặc vấn đề: chỉ việc anh cần làm hôm nay." \
      && { echo "$TODAY" > "$STATUS_DIRECTORY/summary"; [ -f "$STATUS_DIRECTORY/machine-notes" ] && mv "$STATUS_DIRECTORY/machine-notes" "$STATUS_DIRECTORY/machine-notes.previous"; log_line "gửi tóm tắt"; }
  fi

  # Nhắc đúng giờ: dòng "- YYYY-MM-DD HH:MM · nội dung" trong task-reminder.md. Gửi thẳng qua Telegram nên bot hỏng vẫn nhắc được.
  # Chỉ nhắc mục tới giờ trong 60 phút qua (Mac ngủ dậy vẫn kịp), bỏ dòng đã dời/xong/bỏ; mỗi giờ hẹn chỉ nhắc một lần dù dòng bị sửa chữ.
  # Lỡ giờ (Mac ngủ, mất mạng) thì còn nhắc trong 12 giờ, tin ghi "trễ".
  NOW_TEXT=$(date "+%Y-%m-%d %H:%M"); WINDOW_START=$(date -v-12H "+%Y-%m-%d %H:%M")
  grep -E '^- [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} · ' "$DATA/task-reminder.md" 2>/dev/null | grep -vE '· \((đã|da) ' | while IFS= read -r line; do
    REMINDER_TIME="${line:2:16}"
    if [[ ! "$REMINDER_TIME" > "$NOW_TEXT" ]] && [[ ! "$REMINDER_TIME" < "$WINDOW_START" ]] && ! grep -qF -- "- $REMINDER_TIME · " "$STATUS_DIRECTORY/reminded" 2>/dev/null; then
      send_reminder "⏰ Nhắc ${REMINDER_TIME:11:5}$(late_label "$REMINDER_TIME")

${line:21}" && echo "$line" >> "$STATUS_DIRECTORY/reminded" && log_line "nhắc $REMINDER_TIME"
    fi
  done
  # Nhắc lặp: "- mỗi ngày / mỗi thứ 2, thứ 5 / mỗi ngày 15 HH:MM · nội dung" (repeat-reminder.py tính lần tới giờ).
  # Dòng kết bằng "+ việc chưa xong" thì tin kèm việc [ ] trong task-list.md (kể cả việc không hạn).
  python3 -I "$SCRIPT_DIRECTORY/repeat-reminder.py" --catch-up 720 "$DATA/task-reminder.md" "$STATUS_DIRECTORY/repeat-reminded" "$DATA/task-list.md" 2>>"$LOG" | while IFS=$'\t' read -r key content; do
    if [[ "$content" == "[CHUAN-BI-HEN]"* ]]; then
      # Phiếu chuẩn bị buổi hẹn ngày mai (hình mẫu Bonnie Low-Kramen, 28/11/2026): không có hẹn thì không gõ vào bot (đỡ một lượt token).
      TOMORROW=$(date -v+1d +%F)
      if ! grep -E "^- $TOMORROW" "$DATA/appointments.md" 2>/dev/null | grep -v "(đã " | grep -q .; then
        echo "$key" >> "$STATUS_DIRECTORY/repeat-reminded"; log_line "chuẩn bị hẹn: mai không có hẹn"; continue
      fi
      content="[CHUAN-BI-HEN] $TOMORROW ${content#\[CHUAN-BI-HEN\] }"
    fi
    if [[ "$content" == \[* ]]; then
      # Nội dung bắt đầu bằng thẻ máy (ví dụ [HOI-THOI-QUEN]): gõ vào phiên bot để bot đọc sổ rồi tự soạn tin.
      # Gõ xong chưa tính là đã gửi: chỉ đánh dấu khi tin hiện trong lịch sử phiên bot (gặp 14/11 16:00: gõ vào phiên sắp tắt, tin mất).
      # Chưa thấy sau 5 phút thì gõ lại (tối đa 3 lần); bot đang mở lại thì chờ; quá 3 lần hoặc trễ quá 30 phút thì gửi thẳng chữ cố định (bỏ thẻ).
      if bot_received "$content" "$key"; then
        echo "$key" >> "$STATUS_DIRECTORY/repeat-reminded"; clear_waiting "$key"; log_line "nhắc lặp qua bot ${key:0:16} (bot đã nhận)"; continue
      fi
      WAITING_RECORD=$(awk -F'\t' -v wanted="$key" '$1==wanted {print $2" "$3}' "$STATUS_DIRECTORY/bot-waiting" 2>/dev/null | tail -1)
      TYPED_AT=${WAITING_RECORD% *}; ATTEMPT=${WAITING_RECORD#* }; [ -z "$WAITING_RECORD" ] && { TYPED_AT=0; ATTEMPT=0; }
      LATE_SECONDS=$(( NOW_EPOCH - $(date -j -f "%Y-%m-%d %H:%M" "${key:0:16}" +%s 2>/dev/null || echo "$NOW_EPOCH") ))
      if [ "$ATTEMPT" -lt 3 ] && [ "$LATE_SECONDS" -lt 1800 ]; then
        [ $(( NOW_EPOCH - TYPED_AT )) -lt 300 ] && continue          # vừa gõ, chờ bot nhận (bot bận thì tin xếp hàng)
        [ "$(session_age)" -lt 90 ] && continue                # phiên vừa mở, còn đang khởi động
        if type_into_bot "$content ${key:0:16}"; then
          printf '%s\t%s\t%s\n' "$key" "$NOW_EPOCH" "$(( ATTEMPT + 1 ))" >> "$STATUS_DIRECTORY/bot-waiting"; log_line "gõ nhắc lặp vào bot ${key:0:16} lần $(( ATTEMPT + 1 ))"
        fi
        continue                                              # bot chưa sẵn sàng: phút sau thử lại
      fi
      log_line "bot không nhận nhắc lặp ${key:0:16} (lần $ATTEMPT, trễ ${LATE_SECONDS}s), gửi thẳng"; clear_waiting "$key"
      content="${content#*] }"
      # Lời giao cho bot (phần trong ngoặc là chỉ dẫn cho bot) không gửi nguyên cho David: chỉ giữ câu chính, phần việc kèm theo giữ nguyên.
      HEAD_PART="${content%%$'\x1f'*}"; TAIL_PART=""; [[ "$content" == *$'\x1f'* ]] && TAIL_PART=$'\x1f'"${content#*$'\x1f'}"
      content="${HEAD_PART%% (*}$TAIL_PART"
    fi
    send_reminder "⏰ Nhắc ${key:11:5}$(late_label "${key:0:16}")

${content//$'\x1f'/$'\n'}" && echo "$key" >> "$STATUS_DIRECTORY/repeat-reminded" && log_line "nhắc lặp ${key:0:16}"
  done
  [ -f "$STATUS_DIRECTORY/repeat-reminded" ] && tail -500 "$STATUS_DIRECTORY/repeat-reminded" > "$STATUS_DIRECTORY/repeat-reminded.temporary" && mv "$STATUS_DIRECTORY/repeat-reminded.temporary" "$STATUS_DIRECTORY/repeat-reminded"

  if [ "$HOUR" -ge 3 ] && [ -d "$(dirname "$DRIVE")" ] && [ "$(cat "$STATUS_DIRECTORY/backup" 2>/dev/null)" != "$TODAY" ]; then
    mkdir -p "$DRIVE" && rsync -a --exclude ".status" --exclude ".claude" "$DATA/" "$DRIVE/" \
      && echo "$TODAY" > "$STATUS_DIRECTORY/backup" && log_line "sao lưu Drive"
  fi

  # Múi giờ của Mac cho bot (CLAUDE.md nhập file này). Đổi múi (David chỉnh đồng hồ Mac) thì mở lại bot để nhận.
  TIMEZONE_TEXT="Múi giờ của Mac hiện là $(date +%Z) (UTC$(date +%z | sed 's/\(..\)$/:\1/')). Mọi giờ trong sổ nhớ và task-reminder.md theo múi này."
  if [ "$TIMEZONE_TEXT" != "$(cat "$STATUS_DIRECTORY/timezone.md" 2>/dev/null)" ]; then
    echo "$TIMEZONE_TEXT" > "$STATUS_DIRECTORY/timezone.md"; log_line "múi giờ: $TIMEZONE_TEXT"; bot_running && { stop_bot; open_bot "đổi múi giờ"; }
  fi

  # Đóng phiên tự động đã xong (David 28/11: phiên lịch và phiên việc Telegram để lại làm danh sách app Claude dày lên).
  # close-session.py: phiên lịch rảnh 20 phút, David chưa nhắn vào, không còn chờ kiểm kết quả; phiên việc đã xong rảnh 20 phút;
  # mọi phiên tự động rảnh quá 12 giờ. Đo rảnh bằng ~/.claude/sessions/<pid>.json (giờ sửa file lịch sử không dùng được:
  # Remote Control ghi lại file đó liên tục, nên quy tắc 12 giờ cũ không bao giờ chạy, có phiên mở 8 ngày).
  python3 -I "$SCRIPT_DIRECTORY/close-session.py" 2>>"$LOG" | while IFS=$'\t' read -r session reason; do
    log_line "đóng phiên $session ($reason)"
  done

  # Đổi tài khoản trên app Claude: Claude trong Terminal giữ đăng nhập riêng, không tự đổi theo (phiên việc chạy nhưng không hiện trên app, gặp 14/11/2026).
  # Máy mở sẵn Terminal chạy "claude auth login" và nhắn David bấm cho phép trên trình duyệt. Không tự đăng nhập thay David.
  APP_ACCOUNT=$(app_account)
  if [ -n "$APP_ACCOUNT" ] && [ "$APP_ACCOUNT" != "$(cat "$STATUS_DIRECTORY/app-account" 2>/dev/null)" ]; then
    if [ -s "$STATUS_DIRECTORY/app-account" ]; then
      log_line "app đổi tài khoản, mở đăng nhập Terminal"
      osascript -e 'tell application "Terminal" to activate' -e 'tell application "Terminal" to do script "claude auth logout; claude auth login"' >/dev/null 2>&1
      need_david app-account 0 "Anh vừa đổi tài khoản trên app Claude, Claude trên Mac cần đăng nhập lại.
Em đã mở Terminal: trên trình duyệt anh chọn đúng tài khoản mới rồi bấm cho phép."
    fi
    echo "$APP_ACCOUNT" > "$STATUS_DIRECTORY/app-account"
  fi

  # Lịch tự chạy (automation/schedule/run-schedule-table.md): tới giờ mở một phiên hiện trong app Claude, tài khoản nào cũng được.
  # Chỉ chạy khi có mạng và Mac thức hẳn; chưa thì để đó (không đánh dấu), lần lỡ được chạy bù trong hạn "· bù Nh".
  [ "$READY" = 1 ] && python3 -I "$SCRIPT_DIRECTORY/repeat-reminder.py" "$SCRIPT_DIRECTORY/../schedule/run-schedule-table.md" "$STATUS_DIRECTORY/schedule-runs-done" /dev/null 2>>"$LOG" | while IFS=$'\t' read -r key content; do
    JOB_ID="${content%% *}"; ORIGINAL_TIME="${key:0:16}"; ASSIGNMENT_PROMPT="$SCRIPT_DIRECTORY/../schedule/assignment-prompts/$JOB_ID.md"
    # Việc cần Chrome ("chrome: required"): chờ tiện ích Claude in Chrome nối xong mới mở phiên (17/11: Mac thức 06:56, lịch 07:00 chạy khi Chrome chưa nối, ra bản trống).
    # Chờ 10 phút chưa nối thì nhắn David; còn dưới 15 phút hạn bù thì chạy luôn (phiên tự chờ thêm và ghi cảnh báo).
    CHROME_WAIT_FILE="$STATUS_DIRECTORY/chrome-wait-$JOB_ID"
    if [ "$(front_matter "$ASSIGNMENT_PROMPT" chrome)" = "required" ] && ! chrome_connected; then
      [ -f "$CHROME_WAIT_FILE" ] || { echo "$NOW_EPOCH" > "$CHROME_WAIT_FILE"; log_line "lịch $JOB_ID chờ Chrome nối"; }
      wake_chrome
      [ $(( NOW_EPOCH - $(cat "$CHROME_WAIT_FILE") )) -ge 600 ] && need_david "chrome-$JOB_ID" 21600 "Việc $(task_name "$JOB_ID") đang chờ Chrome.
Anh mở Chrome, bấm biểu tượng Claude trên thanh tiện ích là máy tự chạy tiếp."
      [ $(( $(catch_up_deadline "$JOB_ID" "$ORIGINAL_TIME") - NOW_EPOCH )) -gt 900 ] && continue
      log_line "lịch $JOB_ID hết chờ Chrome, chạy luôn"
    fi
    [ -f "$CHROME_WAIT_FILE" ] && { log_line "lịch $JOB_ID: Chrome đã nối sau $(( NOW_EPOCH - $(cat "$CHROME_WAIT_FILE") ))s"; rm -f "$CHROME_WAIT_FILE"; }
    if [ -n "$(late_label "$ORIGINAL_TIME")" ]; then
      bash "$SCRIPT_DIRECTORY/../schedule/run-schedule.sh" "$JOB_ID" "$ORIGINAL_TIME" >/dev/null 2>>"$LOG" && { log_line "chạy bù lịch $JOB_ID (gốc $ORIGINAL_TIME)"; echo "$JOB_ID (lịch ${ORIGINAL_TIME:11:5} ${ORIGINAL_TIME:8:2}/${ORIGINAL_TIME:5:2})" >> "$STATUS_DIRECTORY/catch-up-this-run"; }
    else
      bash "$SCRIPT_DIRECTORY/../schedule/run-schedule.sh" "$JOB_ID" >/dev/null 2>>"$LOG" && log_line "chạy lịch $JOB_ID (phiên hiện trong app)"
    fi
    echo "$key" >> "$STATUS_DIRECTORY/schedule-runs-done"
    echo "$NOW_EPOCH|$JOB_ID|0" >> "$STATUS_DIRECTORY/open-schedule"
    [ -n "$(result_file_of "$ASSIGNMENT_PROMPT" "$ORIGINAL_TIME")" ] && echo "$NOW_EPOCH|$JOB_ID|$ORIGINAL_TIME|1" >> "$STATUS_DIRECTORY/check-schedule"
  done

  # Canh sớm (19/11: phiên lịch kẹt ở hộp hỏi "tin cậy thư mục" suốt 3 tiếng): 3 phút sau khi mở phiên lịch, chụp màn hình.
  # Hộp hỏi tin cậy thư mục của chính bộ não (brain-david, brain-veltrix) thì tự chọn "Yes"; hộp lạ thì nhắn David ngay kèm màn hình.
  if [ -s "$STATUS_DIRECTORY/open-schedule" ]; then
    : > "$STATUS_DIRECTORY/open-schedule.temporary"
    while IFS='|' read -r SCHEDULE_OPENED_AT SCHEDULE_JOB_ID TRUST_ANSWERS; do
      [ -z "$SCHEDULE_JOB_ID" ] && continue
      [ $(( NOW_EPOCH - SCHEDULE_OPENED_AT )) -lt 180 ] && { echo "$SCHEDULE_OPENED_AT|$SCHEDULE_JOB_ID|$TRUST_ANSWERS" >> "$STATUS_DIRECTORY/open-schedule.temporary"; continue; }
      SCHEDULE_SCREEN=$(screen -ls 2>/dev/null | awk -v suffix=".schedule-$SCHEDULE_JOB_ID" '$1 ~ suffix"$" {print $1; exit}'); [ -z "$SCHEDULE_SCREEN" ] && continue
      rm -f "$STATUS_DIRECTORY/schedule-screen.txt"; screen -S "$SCHEDULE_SCREEN" -p 0 -X hardcopy "$STATUS_DIRECTORY/schedule-screen.txt" 2>/dev/null; sleep 1
      SCREEN_TEXT=$(LC_ALL=C tr -d '\000' < "$STATUS_DIRECTORY/schedule-screen.txt" 2>/dev/null | LC_ALL=C grep -av '^[[:space:]]*$'); rm -f "$STATUS_DIRECTORY/schedule-screen.txt"
      echo "$SCREEN_TEXT" | LC_ALL=C grep -aqE "Enter to confirm|Esc to cancel|Do you trust|\(y/n\)" || continue   # phiên đang chạy bình thường
      if [ "$TRUST_ANSWERS" -lt 2 ] && echo "$SCREEN_TEXT" | LC_ALL=C grep -aqE "trust" && echo "$SCREEN_TEXT" | LC_ALL=C grep -aqE "Documents/brain-(david|veltrix)"; then
        screen -S "$SCHEDULE_SCREEN" -p 0 -X stuff $'\033[B'; sleep 1; screen -S "$SCHEDULE_SCREEN" -p 0 -X stuff $'\r'
        log_line "canh sớm lịch $SCHEDULE_JOB_ID: hộp hỏi tin cậy thư mục bộ não, tự chọn Yes"; echo "$NOW_EPOCH|$SCHEDULE_JOB_ID|$(( TRUST_ANSWERS + 1 ))" >> "$STATUS_DIRECTORY/open-schedule.temporary"
      else
        need_david "stuck-$SCHEDULE_JOB_ID" 21600 "Việc $(task_name "$SCHEDULE_JOB_ID") đang dừng ở một câu hỏi trên máy Mac.
Anh mở app Claude, vào phiên \"Lịch · $SCHEDULE_JOB_ID\" và trả lời giúp." && log_line "canh sớm lịch $SCHEDULE_JOB_ID: kẹt hộp hỏi lạ, báo David" || echo "$SCHEDULE_OPENED_AT|$SCHEDULE_JOB_ID|$TRUST_ANSWERS" >> "$STATUS_DIRECTORY/open-schedule.temporary"
      fi
    done < "$STATUS_DIRECTORY/open-schedule"
    mv "$STATUS_DIRECTORY/open-schedule.temporary" "$STATUS_DIRECTORY/open-schedule"
  fi

  # Tự thử khi lệnh mở phiên lịch bị sửa (luật: thêm việc mới không được làm hỏng việc cũ): run-schedule.sh đổi thì mở thử một phiên y hệt,
  # trả lời được thì ghi sổ; kẹt thì nhắn David ngay, khỏi đợi tới giờ lịch.
  RUN_SCHEDULE_CHECKSUM=$(md5 -q "$SCRIPT_DIRECTORY/../schedule/run-schedule.sh" 2>/dev/null)
  if [ "$READY" = 1 ] && [ -n "$RUN_SCHEDULE_CHECKSUM" ] && [ "$RUN_SCHEDULE_CHECKSUM" != "$(cat "$STATUS_DIRECTORY/run-schedule.md5" 2>/dev/null)" ]; then
    echo "$RUN_SCHEDULE_CHECKSUM" > "$STATUS_DIRECTORY/run-schedule.md5"
    ( if TEST_OUTPUT=$(bash "$SCRIPT_DIRECTORY/../schedule/test-open-session.sh" 2>&1); then log_line "tự thử run-schedule.sh: đạt"
      else log_line "tự thử run-schedule.sh: hỏng"; machine_note run-schedule-test "lệnh mở việc tự chạy vừa bị sửa và mở thử thì hỏng, cần một phiên Claude sửa"; fi ) &
  fi

  # Kiểm kết quả lịch (khoá khung đầu "check: <tệp>", {date} = ngày của lịch): 90 phút sau khi mở phiên mà file chưa có / chưa mới / còn dòng UNREADABLE
  # (Chrome chưa nối, hết hạn mức, phiên treo) thì tự chạy lại một lần; lần 2 vẫn chưa được thì nhắn David.
  if [ "$READY" = 1 ] && [ -s "$STATUS_DIRECTORY/check-schedule" ]; then
    : > "$STATUS_DIRECTORY/check-schedule.temporary"
    while IFS='|' read -r CHECK_OPENED_AT CHECK_JOB_ID CHECK_ORIGINAL_TIME ATTEMPT; do
      [ -z "$CHECK_JOB_ID" ] && continue
      # Trường cuối có thể là "<số lần chạy>|login": dấu đã báo David đăng nhập cho lượt này, lưu cùng bản ghi để giờ hẹn và dấu luôn đi cùng nhau.
      ATTEMPT_FIELD=$ATTEMPT; LOGIN_NOTIFIED=0; [ "${ATTEMPT#*|}" = "login" ] && LOGIN_NOTIFIED=1; ATTEMPT=${ATTEMPT%%|*}  # bản ghi chép lại nguyên trạng thì dùng ATTEMPT_FIELD để giữ dấu
      if [ $(( NOW_EPOCH - CHECK_OPENED_AT )) -lt 5400 ]; then echo "$CHECK_OPENED_AT|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT_FIELD" >> "$STATUS_DIRECTORY/check-schedule.temporary"; continue; fi
      CHECK_ASSIGNMENT_PROMPT="$SCRIPT_DIRECTORY/../schedule/assignment-prompts/$CHECK_JOB_ID.md"; RESULT_FILE="$(result_file_of "$CHECK_ASSIGNMENT_PROMPT" "$CHECK_ORIGINAL_TIME")"
      if [ -f "$RESULT_FILE" ] && [ "$(stat -f %m "$RESULT_FILE")" -ge "$CHECK_OPENED_AT" ] && ! grep -q "UNREADABLE" "$RESULT_FILE"; then
        log_line "kiểm lịch $CHECK_JOB_ID ($CHECK_ORIGINAL_TIME): đạt"
      elif [ "$(front_matter "$CHECK_ASSIGNMENT_PROMPT" chrome)" = "required" ] && ! chrome_connected && [ "$(catch_up_deadline "$CHECK_JOB_ID" "$CHECK_ORIGINAL_TIME")" -gt "$NOW_EPOCH" ]; then
        wake_chrome; echo "$CHECK_OPENED_AT|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT_FIELD" >> "$STATUS_DIRECTORY/check-schedule.temporary"  # chờ Chrome nối rồi mới chạy lại
        need_david "chrome-$CHECK_JOB_ID" 21600 "Việc $(task_name "$CHECK_JOB_ID") chưa đọc được tin vì Chrome chưa nối.
Anh mở Chrome, bấm biểu tượng Claude trên thanh tiện ích là máy tự chạy lại."
      elif usage_limit_hit "$CHECK_JOB_ID" && [ "$(catch_up_deadline "$CHECK_JOB_ID" "$CHECK_ORIGINAL_TIME")" -gt "$NOW_EPOCH" ]; then
        # Hết hạn mức Claude (gặp 25–27/11 hết hạn mức tuần, 29/11 hết hạn mức 5 giờ: hai lần chạy đều chết ngay, mất bản tổng hợp):
        # không tính là một lần chạy hỏng; 60 phút mở lại một phiên mới cho tới khi hạn mức mở lại, trong hạn chạy bù.
        bash "$SCRIPT_DIRECTORY/../schedule/run-schedule.sh" "$CHECK_JOB_ID" "$CHECK_ORIGINAL_TIME" >/dev/null 2>>"$LOG" && { log_line "kiểm lịch $CHECK_JOB_ID ($CHECK_ORIGINAL_TIME): hết hạn mức Claude, mở lại sau"; echo "$NOW_EPOCH|$CHECK_JOB_ID|0" >> "$STATUS_DIRECTORY/open-schedule"; }
        echo "$(( NOW_EPOCH - 1800 ))|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT_FIELD" >> "$STATUS_DIRECTORY/check-schedule.temporary"
        machine_note "limit-$CHECK_JOB_ID" "việc $(task_name "$CHECK_JOB_ID") chờ hạn mức Claude, máy tự chạy lại mỗi giờ"
      elif [ "$ATTEMPT" -lt 2 ] && [ "$LOGIN_NOTIFIED" = 0 ] \
        && [ -f "$RESULT_FILE" ] && [ "$(stat -f %m "$RESULT_FILE")" -ge "$CHECK_OPENED_AT" ] && grep -q "^UNREADABLE: " "$RESULT_FILE"; then
        # Giải pháp chuẩn bị sẵn cho "trang tin nhắn đòi đăng nhập lại" (bảng giải pháp trong automation/schedule/run-schedule-table.md):
        # chạy lại ngay là vô ích vì David chưa đăng nhập, nên báo đúng nền tảng ngay lần kiểm đầu.
        # Còn hơn một giờ hạn chạy bù thì hẹn kiểm lại sau 60 phút, khi đó nhánh chạy lại bên dưới tự chạy lại một lần (số lần chạy giữ nguyên vì chưa chạy thêm);
        # không còn đủ một giờ (cộng 10 phút dự phòng cho nhịp kiểm mỗi phút) thì chỉ báo, không chạy lại.
        # Mỗi lượt lịch chỉ đi nhánh này một lần (dấu "|login" trong bản ghi hàng chờ); gửi lỗi thì phút sau thử lại.
        UNREADABLE_PLATFORMS=$(grep "^UNREADABLE: " "$RESULT_FILE" | sed 's/^UNREADABLE: //' | sort -u | paste -sd ',' - | sed 's/,/, /g')
        if [ "$(catch_up_deadline "$CHECK_JOB_ID" "$CHECK_ORIGINAL_TIME")" -gt $(( NOW_EPOCH + 4200 )) ]; then
          RERUN_ALLOWED=1; RERUN_SENTENCE="Một giờ sau máy tự chạy lại để lấy phần còn thiếu."
        else
          RERUN_ALLOWED=0; RERUN_SENTENCE="Lượt này đã gần hết hạn chạy bù nên máy không chạy lại; lần chạy sau sẽ đọc đủ."
        fi
        if need_david "login-$CHECK_JOB_ID" 0 "Việc $(task_name "$CHECK_JOB_ID") lúc ${CHECK_ORIGINAL_TIME:11:5} ${CHECK_ORIGINAL_TIME:8:2}/${CHECK_ORIGINAL_TIME:5:2} đã xong phần khác, riêng $UNREADABLE_PLATFORMS chưa đọc được vì trang đòi đăng nhập lại.
Anh mở $UNREADABLE_PLATFORMS trên Chrome và đăng nhập lại (Zalo thì quét mã QR ở chat.zalo.me). $RERUN_SENTENCE"; then
          log_line "kiểm lịch $CHECK_JOB_ID ($CHECK_ORIGINAL_TIME): thiếu $UNREADABLE_PLATFORMS, báo David đăng nhập, chạy lại sau một giờ: $RERUN_ALLOWED"
          [ "$RERUN_ALLOWED" = 1 ] && echo "$(( NOW_EPOCH - 1800 ))|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT|login" >> "$STATUS_DIRECTORY/check-schedule.temporary"
        else
          echo "$CHECK_OPENED_AT|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT_FIELD" >> "$STATUS_DIRECTORY/check-schedule.temporary"
        fi
      elif [ "$ATTEMPT" -lt 2 ] && [ "$(catch_up_deadline "$CHECK_JOB_ID" "$CHECK_ORIGINAL_TIME")" -gt "$NOW_EPOCH" ]; then
        bash "$SCRIPT_DIRECTORY/../schedule/run-schedule.sh" "$CHECK_JOB_ID" "$CHECK_ORIGINAL_TIME" >/dev/null 2>>"$LOG" && { log_line "kiểm lịch $CHECK_JOB_ID ($CHECK_ORIGINAL_TIME): chưa đạt, chạy lại"; echo "$NOW_EPOCH|$CHECK_JOB_ID|0" >> "$STATUS_DIRECTORY/open-schedule"; }
        echo "$NOW_EPOCH|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$(( ATTEMPT + 1 ))" >> "$STATUS_DIRECTORY/check-schedule.temporary"
      elif [ -f "$RESULT_FILE" ] && [ "$(stat -f %m "$RESULT_FILE")" -ge "$CHECK_OPENED_AT" ] && grep -q "^UNREADABLE: " "$RESULT_FILE"; then
        # Bản kết quả đã có nhưng còn nền tảng không đọc được (thường do trang đòi đăng nhập lại, gặp 05/12/2026 với Zalo Web):
        # báo đúng nền tảng cần đăng nhập và nói rõ phần còn lại đã xong, không gửi tin chung chung bảo David vào phiên xem.
        UNREADABLE_PLATFORMS=$(grep "^UNREADABLE: " "$RESULT_FILE" | sed 's/^UNREADABLE: //' | sort -u | paste -sd ',' - | sed 's/,/, /g')
        need_david "fail-$CHECK_JOB_ID" 0 "Việc $(task_name "$CHECK_JOB_ID") lúc ${CHECK_ORIGINAL_TIME:11:5} ${CHECK_ORIGINAL_TIME:8:2}/${CHECK_ORIGINAL_TIME:5:2} đã xong phần khác, riêng $UNREADABLE_PLATFORMS chưa đọc được vì trang đòi đăng nhập lại.
Anh mở $UNREADABLE_PLATFORMS trên Chrome và đăng nhập lại (Zalo thì quét mã QR ở chat.zalo.me)." \
          && log_line "kiểm lịch $CHECK_JOB_ID ($CHECK_ORIGINAL_TIME): thiếu $UNREADABLE_PLATFORMS, báo David đăng nhập" || echo "$CHECK_OPENED_AT|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT_FIELD" >> "$STATUS_DIRECTORY/check-schedule.temporary"
      else
        need_david "fail-$CHECK_JOB_ID" 0 "Việc $(task_name "$CHECK_JOB_ID") lúc ${CHECK_ORIGINAL_TIME:11:5} ${CHECK_ORIGINAL_TIME:8:2}/${CHECK_ORIGINAL_TIME:5:2} chạy $ATTEMPT lần vẫn chưa ra kết quả.
Anh mở app Claude, vào phiên \"Lịch · $CHECK_JOB_ID\" xem giúp (thường do Chrome chưa nối hoặc trang đòi đăng nhập)." \
          && log_line "kiểm lịch $CHECK_JOB_ID ($CHECK_ORIGINAL_TIME): thất bại, báo David" || echo "$CHECK_OPENED_AT|$CHECK_JOB_ID|$CHECK_ORIGINAL_TIME|$ATTEMPT_FIELD" >> "$STATUS_DIRECTORY/check-schedule.temporary"
      fi
    done < "$STATUS_DIRECTORY/check-schedule"
    mv "$STATUS_DIRECTORY/check-schedule.temporary" "$STATUS_DIRECTORY/check-schedule"
  fi

  # Hàng chờ gửi lại: tin report.sh gửi hỏng (mất mạng) được gửi lại khi có mạng, kèm giờ gốc.
  if [ "$NETWORK_UP" = 1 ]; then
    for queue_file in $(ls "$STATUS_DIRECTORY/send-queue/"*.txt 2>/dev/null | sort); do
      ORIGINAL_SEND_TIME=$(head -1 "$queue_file"); MESSAGE_BODY=$(tail -n +2 "$queue_file"); NOTEBOOK_FLAG=""; [[ "$queue_file" == *.notebook-bot.txt ]] && NOTEBOOK_FLAG="--notebook"
      if REPORT_SKIP_QUEUE=1 bash "$SCRIPT_DIRECTORY/report.sh" --send-only $NOTEBOOK_FLAG "↻ Gửi lại tin lúc ${ORIGINAL_SEND_TIME:11:5} ${ORIGINAL_SEND_TIME:8:2}/${ORIGINAL_SEND_TIME:5:2} (lúc đó mất mạng):
$MESSAGE_BODY" >/dev/null 2>&1; then
        rm -f "$queue_file"; log_line "gửi lại tin $ORIGINAL_SEND_TIME"; echo "$ORIGINAL_SEND_TIME" >> "$STATUS_DIRECTORY/resend-this-run"
      else break; fi
    done
  fi

  # Vừa có mạng lại sau ≥ 10 phút: gõ [SAU-MAT-MANG] vào bot (rà tin dồn), rồi nhắn David một tin 📶. Chờ 3 phút cho lịch bù và hàng chờ chạy xong.
  if [ -f "$STATUS_DIRECTORY/just-restated" ] && [ "$READY" = 1 ] && [ $(( NOW_EPOCH - $(cat "$STATUS_DIRECTORY/reconnected-at") )) -ge 180 ]; then
    read -r OFFLINE_SINCE INTERRUPTION_SECONDS < "$STATUS_DIRECTORY/just-restated"
    INTERRUPTION_TEXT="$(( INTERRUPTION_SECONDS / 3600 )) giờ $(( INTERRUPTION_SECONDS % 3600 / 60 )) phút"
    if [ ! -f "$STATUS_DIRECTORY/typed-after-offline" ]; then
      type_into_bot "[SAU-MAT-MANG] Mac vừa có mạng lại sau $INTERRUPTION_TEXT (từ $(date -r "$OFFLINE_SINCE" '+%H:%M %d/%m')). Rà tin David nhắn trong lúc đó còn chưa xử lý thì xử lý ngay." && touch "$STATUS_DIRECTORY/typed-after-offline"
    fi
    CAUGHT_UP=$(paste -sd ',' "$STATUS_DIRECTORY/catch-up-this-run" 2>/dev/null | sed 's/,/, /g'); RESENT_COUNT=$(wc -l < "$STATUS_DIRECTORY/resend-this-run" 2>/dev/null | tr -d ' ')
    MESSAGE="📶 Mac có mạng lại sau $INTERRUPTION_TEXT (ngủ hoặc mất mạng từ $(date -r "$OFFLINE_SINCE" '+%H:%M %d/%m')).
Chạy bù: ${CAUGHT_UP:-không có việc lịch nào lỡ}.
Gửi lại: ${RESENT_COUNT:-0} tin gửi hỏng.
Anh nhắn gì trong lúc đó mà chưa thấy em trả lời thì nhắn lại giúp em."
    if machine_note offline-back "Mac có mạng lại sau $INTERRUPTION_TEXT; chạy bù: ${CAUGHT_UP:-không có}; gửi lại ${RESENT_COUNT:-0} tin"; then
      log_line "báo David có mạng lại (bù: ${CAUGHT_UP:-0}; gửi lại: ${RESENT_COUNT:-0})"; rm -f "$STATUS_DIRECTORY/just-restated" "$STATUS_DIRECTORY/reconnected-at" "$STATUS_DIRECTORY/catch-up-this-run" "$STATUS_DIRECTORY/resend-this-run" "$STATUS_DIRECTORY/typed-after-offline"
    fi
  fi

  # Máy canh trang Facebook (quy trình quản lý trang Facebook qua Graph API, mã E4): 30 phút một lần quét bình luận mới,
  # có bình luận chờ thì mở phiên trả lời; từ 21:00 gửi báo cuối ngày. Chạy nền để không làm chậm vòng canh.
  FACEBOOK_PAGE_BUCKET="$TODAY $(date +%H):$(( 10#$(date +%M) / 30 ))"
  if [ "$READY" = 1 ] && [ -s "$HOME/.config/facebook-page/page-token" ] && [ "$(cat "$STATUS_DIRECTORY/facebook-page-bucket" 2>/dev/null)" != "$FACEBOOK_PAGE_BUCKET" ]; then
    echo "$FACEBOOK_PAGE_BUCKET" > "$STATUS_DIRECTORY/facebook-page-bucket"
    ( bash "$SCRIPT_DIRECTORY/../facebook-page/facebook-page-watch.sh" >/dev/null 2>>"$LOG" ) &
  fi

  # Thẻ bộ não cho bot Thư ký (CLAUDE.md của bot nhập .status/brain-card.md): làm mới mỗi 10 phút từ bộ não chung và nhật ký làm việc chung,
  # để luật, tư duy và việc Claude Code vừa làm tới bot nhanh; đổi thì phiên bot nạp bản mới ở lần dọn phiên kế tiếp (sau 10 phút nghỉ).
  BRAIN_CARD_BUCKET="$TODAY $(date +%H):$(( 10#$(date +%M) / 10 ))"
  if [ "$(cat "$STATUS_DIRECTORY/brain-card-hour" 2>/dev/null)" != "$BRAIN_CARD_BUCKET" ]; then
    python3 -I "$SCRIPT_DIRECTORY/build-brain-card.py" >/dev/null 2>>"$LOG" && echo "$BRAIN_CARD_BUCKET" > "$STATUS_DIRECTORY/brain-card-hour"
  fi

  # Nhịp sống cho lệnh kiểm tra sức khoẻ.
  echo "$NOW_EPOCH $(bot_running && echo session-ok || echo session-off) $([ -n "$(telegram_server_pid)" ] && echo telegram-ok || echo telegram-off)" > "$STATUS_DIRECTORY/heartbeat"
  date +%s > "$STATUS_DIRECTORY/last-round"
  sleep 60
done
