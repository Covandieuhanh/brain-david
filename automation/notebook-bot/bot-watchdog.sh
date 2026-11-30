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

GOC="$(cd "$(dirname "$0")" && pwd)"
DATA="$HOME/Documents/2-personal/notebook-bot"
TT="$DATA/.status"
TEN="notebook-bot"
KENH="$HOME/.claude/channels/so-tay"   # thư mục riêng: phiên Claude khác không thấy token nên không giành bot
TOKEN_FILE="$KENH/.env"
# Mã đăng nhập dài hạn của Claude (~1 năm, David tự tạo bằng "claude setup-token", không lên GitHub): có thì bot dùng mã này,
# không phụ thuộc đăng nhập Terminal (đăng nhập thường có lúc mất khi Mac ngủ + mất mạng lâu, gặp 17/11 19:44).
# Phiên lịch / phiên việc hiện trong app (Remote Control) vẫn cần đăng nhập thường.
MA_FILE="$KENH/claude-token"
DRIVE="$HOME/Library/CloudStorage/GoogleDrive-covandieuhanh@gmail.com/Drive của tôi/mac-backup/notebook-bot"
mkdir -p "$TT"
LOG="$TT/bot-watchdog.log"
ghi() { echo "$(date '+%F %T') $*" >> "$LOG"; }

# Chỉ một bản canh chạy: bản mới tắt bản cũ còn sót.
CU=$(cat "$TT/watchdog.pid" 2>/dev/null)
if [ -n "$CU" ] && [ "$CU" != "$$" ] && kill -0 "$CU" 2>/dev/null; then kill "$CU"; sleep 1; fi
echo $$ > "$TT/watchdog.pid"

# launchd xếp tiến trình nền vào hàng ưu tiên thấp (đọc/sửa file chậm 10 giây mỗi lần): gỡ ra cho bot chạy như app thường.
taskpolicy -B -p $$ 2>/dev/null; taskpolicy -t 0 -l 0 -p $$ 2>/dev/null
# Giữ Mac không ngủ (khi cắm điện) chừng nào script còn chạy. Gập máy thì macOS vẫn ngủ.
caffeinate -is -w $$ &

# Tên "notebook-bot" là đầu của "notebook-bot-watchdog" nên screen -S "notebook-bot" bị nhầm: luôn gọi phiên bot bằng mã đủ (12345.notebook-bot).
sid() { screen -ls 2>/dev/null | awk -v t=".$TEN" '$1 ~ t"$" {print $1; exit}'; }
dang_chay() { [ -n "$(sid)" ]; }
may_chu() { pgrep -fx ".*/bun server\.ts" | head -1; }  # khớp đúng tiến trình, không khớp lệnh khác có chữ "bun server.ts"
co_ma() { [ -s "$MA_FILE" ]; }
tai_khoan_bot() { co_ma && echo "ma-dai-han" || tai_khoan; } # bot dùng mã dài hạn nếu có, không thì đăng nhập thường
tai_khoan() { env -u CLAUDE_CODE_OAUTH_TOKEN claude auth status 2>/dev/null | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('email','') if d.get('loggedIn') else '')" 2>/dev/null; }
tai_khoan_app() { # tài khoản app Claude trên Mac đang dùng = thư mục phiên app vừa được ghi gần nhất (chỉ đọc tên thư mục, không đụng mã đăng nhập)
  ls -td "$HOME/Library/Application Support/Claude/claude-code-sessions"/*/*/ 2>/dev/null | head -1 | awk -F/ '{print $(NF-2)}'; }
tuoi_phien() { echo $(( $(date +%s) - $(cat "$TT/opened-at" 2>/dev/null || echo 0) )); }
gui() { # gõ một tin vào phiên bot; lỗi nếu bot chưa sẵn sàng
  dang_chay && [ -n "$(may_chu)" ] || return 1
  # Dán qua bộ đệm của screen: "stuff" bỏ im lặng chuỗi dài hơn ~1024 byte (tin hỏi thói quen kèm việc chưa xong ~1900 byte bị mất, gặp 14/11).
  printf '%s' "$1" > "$TT/typed-message.txt"
  screen -S "$(sid)" -p 0 -X readbuf -e utf8 "$TT/typed-message.txt" && screen -S "$(sid)" -p 0 -X paste . || return 1
  sleep 2; screen -S "$(sid)" -p 0 -X stuff $'\r'
}
LS_BOT="$HOME/.claude/projects/$(printf %s "$HOME/Documents/2-personal/notebook-bot" | tr -c 'A-Za-z0-9' -)"   # thư mục phiên Claude của bot
da_nhan() { # $1 nội dung, $2 khoá: tin thẻ máy đã vào lịch sử phiên bot chưa (dòng có đầu tin + giờ khung ở cuối)
  find "$LS_BOT" -name '*.jsonl' -mmin -120 -print0 2>/dev/null | xargs -0 grep -hF -- "${1:0:24}" 2>/dev/null | grep -qF -- " ${2:0:16}\""; }
xoa_cho() { [ -f "$TT/bot-waiting" ] && { grep -vF -- "$1" "$TT/bot-waiting" > "$TT/bot-waiting.tmp"; mv "$TT/bot-waiting.tmp" "$TT/bot-waiting"; }; }
man_hinh() { rm -f "$TT/screen.txt"; screen -S "$(sid)" -p 0 -X hardcopy "$TT/screen.txt" 2>/dev/null; sleep 1; LC_ALL=C tr -d '\000' < "$TT/screen.txt" 2>/dev/null; }
gui_thang() { BAO_CAO_KHONG_CHO=1 bash "$GOC/report.sh" --send-only "$1" >/dev/null 2>&1; } # gửi David, không qua Claude (lỗi thì vòng sau tự thử lại, không vào hàng chờ)
gui_nhac() { BAO_CAO_KHONG_CHO=1 bash "$GOC/report.sh" --send-only --notebook "$1" >/dev/null 2>&1; } # nhắc giờ, cảnh báo máy, 📶: đều qua bot Thư ký
tre_nhan() { # $1 "YYYY-MM-DD HH:MM" giờ hẹn: trễ quá 60 phút thì in nhãn trễ
  local t=$(date -j -f "%Y-%m-%d %H:%M" "$1" +%s 2>/dev/null || echo "$BAY")
  [ $(( BAY - t )) -gt 3600 ] && echo " (trễ, hẹn ${1:11:5} ${1:8:2}/${1:5:2} — Mac ngủ hoặc mất mạng)"; }
bot_nghi_giay() { local f=$(ls -t "$LS_BOT"/*.jsonl 2>/dev/null | head -1); [ -n "$f" ] && echo $(( $(date +%s) - $(stat -f %m "$f") )) || echo 99999; }
# Ba loại tin máy gửi (David duyệt 01/12/2026; hình mẫu Văn phòng Thư ký Nhà Trắng: điều tiết dòng thông tin, đủ và đúng lúc, không để chủ quá tải):
#   1. việc của thư ký (nhắc giờ, tổng hợp, hẹn): gửi như thường, report.sh gắn số #N;
#   2. sự cố máy tự xử lý được: không nhắn, ghi .status/machine-notes, tóm tắt sáng thêm một dòng "Máy:";
#   3. sự cố cần David tự làm: một tin lời thường, dòng đầu "Cần anh làm 1 việc", không dán màn hình kỹ thuật.
may_ghi() { # loại 2. $1 khoá (mỗi khoá một dòng mỗi ngày), $2 nội dung lời thường
  grep -q "^$(date +%F) [0-9:]* · $1 · " "$TT/machine-notes" 2>/dev/null && return 0
  echo "$(date '+%F %H:%M') · $1 · $2" >> "$TT/machine-notes"; ghi "ghi dòng Máy cho tóm tắt sáng: $1"; }
bao_david() { # loại 3. $1 khoá, $2 số giây giữa hai lần báo, $3 dòng đầu, $4 nội dung (câu 1: chuyện gì, việc thư ký nào bị ảnh hưởng; câu 2: anh cần làm gì)
  local f="$TT/alert-$1"
  [ $(( $(date +%s) - $(cat "$f" 2>/dev/null || echo 0) )) -lt "$2" ] && return 0
  gui_thang "$3

$4" && date +%s > "$f" && ghi "báo David: $1"; }
can_anh() { bao_david "$1" "$2" "Cần anh làm 1 việc" "$3"; }
ten_viec() { case "$1" in # tên việc tự chạy bằng lời thường cho tin gửi David
  message-digest) echo "tổng hợp tin nhắn";; nightly-collect-and-classify) echo "gom và phân loại đêm";;
  daily-standards-check) echo "kiểm chuẩn mực hằng ngày";; weekly-packaging) echo "đóng gói sản phẩm tuần";;
  weekly-posting-schedule) echo "lịch đăng bài tuần";; weekly-self-learning) echo "tự học tuần";; *) echo "$1";; esac; }
tat_bot() { # tắt mọi phiên bot (kể cả phiên thừa) và máy chủ Telegram còn sót
  screen -ls 2>/dev/null | awk -v t=".$TEN" '$1 ~ t"$" {print $1}' | while read -r id; do screen -S "$id" -X quit; done
  sleep 3; pkill -f "^claude --channels" 2>/dev/null; sleep 1; }
mo_bot() { # $1 lý do
  echo "$(date +%s)" >> "$TT/open-count"
  screen -dmS "$TEN" -h 2000 bash -c "cd '$DATA' && { [ -s '$MA_FILE' ] && export CLAUDE_CODE_OAUTH_TOKEN=\$(cat '$MA_FILE'); }; TELEGRAM_STATE_DIR=$KENH MCP_TIMEOUT=120000 ENABLE_TOOL_SEARCH=false ENABLE_CLAUDEAI_MCP_SERVERS=false CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 exec claude --channels plugin:telegram@claude-plugins-official --permission-mode dontAsk --model sonnet --tools Read,Edit,Write,Grep,Glob,Bash"
  date +%F > "$TT/opened-date"; echo "$TK" > "$TT/accounts"; date +%s > "$TT/opened-at"; rm -f "$TT/version-from" "$TT/offline-since" "$TT/restated"
  ghi "mở phiên bot ($1)"
  # Mở lại liên tục (>4 lần trong 30 phút) là có lỗi không tự sửa được.
  local gan=$(awk -v t=$(( $(date +%s) - 1800 )) '$1>t' "$TT/open-count" | wc -l | tr -d ' ')
  [ "$gan" -gt 4 ] && can_anh reopen 3600 "Thư ký đang trục trặc: máy phải tự mở lại $gan lần trong 30 phút, tin anh nhắn có thể trả lời chậm.
Anh nhờ một phiên Claude trên Mac xem giúp."
  sleep 25; [ -z "$(may_chu)" ] && { ghi "mở phiên chưa có máy chủ, nối lại"; noi_lai; sleep 10; }
  # Không gõ [KHOI-DONG]: mỗi lần gõ tốn một lượt nạp ngữ cảnh, luật đã nằm trong CLAUDE.md (22/11/2026).
}
noi_lai() { # nối lại máy chủ Telegram trong phiên (Claude đôi khi bỏ qua bước bật máy chủ lúc mở phiên)
  screen -S "$(sid)" -p 0 -X stuff "/mcp reconnect plugin:telegram:telegram"; sleep 1
  screen -S "$(sid)" -p 0 -X stuff $'\033'; sleep 0.5; screen -S "$(sid)" -p 0 -X stuff $'\r'; }
co_mang() { curl -s -m 8 -o /dev/null https://api.telegram.org; }
fm() { awk -v k="$2" 'NR==1&&/^---$/{f=1;next} f&&/^---$/{exit} f&&index($0,k":")==1{sub("^[^:]*:[ ]*","");print;exit}' "$1" 2>/dev/null; } # khung đầu lời giao lịch
chrome_noi() { pgrep -f "chrome-native-host chrome-extension://" >/dev/null; } # tiện ích Claude in Chrome đang nối với máy
danh_thuc_chrome() { pgrep -x "Google Chrome" >/dev/null || open -ga "Google Chrome"; } # Chrome tắt thì mở ngầm; tiện ích tự nối khi Chrome chạy
het_bu() { # $1 tên việc, $2 "YYYY-MM-DD HH:MM" giờ gốc: giờ (epoch) hết hạn chạy bù theo run-schedule-table.md
  local h=$(grep -E "· $1( ·|$)" "$GOC/../schedule/run-schedule-table.md" | grep -oE 'bù [0-9]+h' | head -1 | tr -dc 0-9)
  echo $(( $(date -j -f "%Y-%m-%d %H:%M" "$2" +%s 2>/dev/null || echo "$BAY") + ${h:-1} * 3600 )); }
mo_dang_nhap() { # mất đăng nhập thường: mở Terminal "claude auth login" một lần mỗi lần mất (David bấm cho phép; không đăng nhập thay)
  [ -f "$TT/login-opened" ] && return
  osascript -e 'tell application "Terminal" to activate' -e 'tell application "Terminal" to do script "claude auth login"' >/dev/null 2>&1
  touch "$TT/login-opened"; ghi "mở Terminal đăng nhập"; }
het_han_muc() { # $1 tên việc: màn hình phiên lịch đang báo hết hạn mức Claude ("You've hit your ... limit")
  local s; s=$(screen -ls 2>/dev/null | awk -v t=".schedule-$1" '$1 ~ t"$" {print $1; exit}'); [ -z "$s" ] && return 1
  rm -f "$TT/limit-screen.txt"; screen -S "$s" -p 0 -X hardcopy "$TT/limit-screen.txt" 2>/dev/null; sleep 1
  LC_ALL=C tr -d '\000' < "$TT/limit-screen.txt" 2>/dev/null | LC_ALL=C grep -aqE "hit your .*limit"; local r=$?; rm -f "$TT/limit-screen.txt"; return $r; }
noi_telegram() { lsof -nP -a -p "$1" -iTCP -sTCP:ESTABLISHED 2>/dev/null | grep -q ':443'; }

# Bộ nhận tin mới (28/11/2026, David duyệt): receive-messages.py nhận tin, ghi hộp thư, gọi Claude theo đợt; không còn phiên bot trong screen.
# Công tắc: có file .status/new-message-received là cách mới; xoá file (và launchctl bootout com.david.notebook-receiver) là về phiên screen cũ.
MOI=0; [ -f "$TT/new-message-received" ] && MOI=1
if [ "$MOI" = 1 ]; then
  gui() { python3 -I "$GOC/receive-messages.py" --machine "$1" >/dev/null 2>>"$LOG"; }     # thẻ máy vào hàng chờ (cùng chữ thì không trùng)
  da_nhan() { python3 -I "$GOC/receive-messages.py" --is-queued "$1 ${2:0:16}" 2>/dev/null && return 0
    find "$LS_BOT" -name '*.jsonl' -mmin -120 -print0 2>/dev/null | xargs -0 grep -hF -- "${1:0:24}" 2>/dev/null | grep -qF -- " ${2:0:16}"; }
  tuoi_phien() { echo 99999; }
fi

# Tự nạp bản mới: bash đọc script một lần lúc mở nên sửa script không có tác dụng tới khi chạy lại
# (gặp 29–30/11/2026: bản chạy từ 29/11 11:42 vẫn tìm lịch sử phiên ở tên thư mục cũ, mọi nhắc thẻ máy bị coi là bot chưa nhận, gõ ba lần rồi gửi thẳng chữ thô).
BAN_SCRIPT="$GOC/$(basename "$0")"; MOC_SCRIPT=$(stat -f %m "$BAN_SCRIPT" 2>/dev/null)

while true; do
  if [ -n "$MOC_SCRIPT" ] && [ "$(stat -f %m "$BAN_SCRIPT" 2>/dev/null)" != "$MOC_SCRIPT" ] && bash -n "$BAN_SCRIPT" 2>/dev/null; then
    ghi "script canh bot vừa đổi trong bộ não: nạp bản mới"; pkill -f "caffeinate -is -w $$" 2>/dev/null; exec /bin/bash "$BAN_SCRIPT"
  fi
  # Luật bot (CLAUDE.md của thư mục sổ) luôn là bản trong bộ não; bot nạp bản mới ở lần dọn phiên kế tiếp.
  if [ -f "$GOC/bot-rules.md" ] && ! cmp -s "$GOC/bot-rules.md" "$DATA/CLAUDE.md"; then
    cp "$GOC/bot-rules.md" "$DATA/CLAUDE.md" && ghi "chép luật bot mới từ bộ não vào CLAUDE.md"
  fi
  NGAY=$(date +%F); GIO=$(date +%H); BAY=$(date +%s)
  # Mac thức hẳn và có mạng chưa: vòng trước cách quá 3 phút là máy vừa ngủ (hoặc chỉ tỉnh chốc lát).
  CUOI=$(cat "$TT/last-round" 2>/dev/null || echo "$BAY"); KHOANG=$(( BAY - CUOI ))
  ON_DINH=0; [ "$KHOANG" -lt 180 ] && ON_DINH=1
  MANG=0; co_mang && MANG=1
  if [ "$MANG" = 0 ] || [ "$ON_DINH" = 0 ]; then
    [ -f "$TT/interrupted-since" ] || { echo "$CUOI" > "$TT/interrupted-since"; ghi "gián đoạn (mạng=$MANG, cách vòng trước ${KHOANG}s)"; }
  elif [ -f "$TT/interrupted-since" ]; then
    GD_TU=$(cat "$TT/interrupted-since"); GD=$(( BAY - GD_TU )); rm -f "$TT/interrupted-since"
    ghi "có mạng và Mac thức lại sau ${GD}s"
    [ "$GD" -ge 600 ] && { echo "$GD_TU $GD" > "$TT/just-restated"; : > "$TT/catch-up-this-run"; date +%s > "$TT/reconnected-at"; }
  fi
  SAN_SANG=0; [ "$MANG" = 1 ] && [ "$ON_DINH" = 1 ] && SAN_SANG=1
  # Giữ nhật ký gọn.
  [ "$(wc -l < "$LOG" 2>/dev/null || echo 0)" -gt 3000 ] && tail -1500 "$LOG" > "$LOG.tmp" && mv "$LOG.tmp" "$LOG"
  [ -f "$TT/open-count" ] && tail -50 "$TT/open-count" > "$TT/open-count.tmp" && mv "$TT/open-count.tmp" "$TT/open-count"

  if [ ! -s "$TOKEN_FILE" ]; then ghi "chưa có token"; sleep 300; continue; fi
  TK=$(tai_khoan_bot)
  if [ -z "$TK" ]; then
    ghi "chưa đăng nhập Claude"; dang_chay && tat_bot
    if [ "$SAN_SANG" = 1 ]; then mo_dang_nhap; can_anh login 21600 "Thư ký đang tắt vì Claude trên Mac bị đăng xuất.
Em đã mở Terminal: trên trình duyệt anh chọn tài khoản rồi bấm cho phép, thư ký tự chạy lại sau 1 phút."; fi
    sleep 60; continue
  fi

  if co_ma && [ "$SAN_SANG" = 1 ]; then
    if [ -z "$(tai_khoan)" ]; then
      mo_dang_nhap; can_anh schedule-login 21600 "Claude trên Mac bị đăng xuất nên việc tự chạy (tổng hợp tin nhắn 7:00, gom đêm) sẽ không chạy.
Em đã mở Terminal: trên trình duyệt anh bấm cho phép."
    else rm -f "$TT/login-opened"; fi
  fi
  co_ma || rm -f "$TT/login-opened"
  # 1. Đúng một phiên bot đang chạy.
  SO=$(screen -ls 2>/dev/null | awk -v t=".$TEN" '$1 ~ t"$"' | wc -l | tr -d ' ')
  if [ "$SO" -gt 1 ]; then ghi "có $SO phiên, tắt bot thừa"; tat_bot; fi
  if [ "$MOI" = 1 ]; then
    # Cách mới: tắt phiên bot cũ nếu còn (hai bên cùng nhận tin sẽ giành nhau); bộ nhận tin do launchd giữ sống.
    dang_chay && { tat_bot; ghi "chế độ nhận tin mới: tắt phiên bot cũ"; }
    if [ "$SAN_SANG" = 1 ] && [ $(( BAY - $(cat "$TT/notebook-heartbeat" 2>/dev/null || echo 0) )) -gt 300 ]; then
      ghi "bộ nhận tin không có nhịp, khởi động lại"; launchctl kickstart -k "gui/$(id -u)/com.david.notebook-receiver" 2>>"$LOG"
      may_ghi receive-messages "bộ nhận tin ngừng hơn 5 phút, máy đã tự khởi động lại"
    fi
  elif [ "$SAN_SANG" = 0 ]; then
    :  # Mac chỉ tỉnh chốc lát hoặc chưa có mạng: giữ nguyên phiên bot, chờ thức hẳn
  elif ! dang_chay; then
    tat_bot; mo_bot "phiên không chạy"
  elif [ "$TK" != "$(cat "$TT/accounts" 2>/dev/null)" ]; then
    tat_bot; mo_bot "doi tai khoan"
  elif [ "$GIO" -ge 4 ] && [ "$(cat "$TT/opened-date" 2>/dev/null)" != "$NGAY" ] && [ "$(bot_nghi_giay)" -gt 300 ]; then
    # làm mới chỉ khi bot nghỉ ≥ 5 phút: đang xử lý tin (vd tin dồn sau mất mạng) mà tắt thì tin mất
    tat_bot; mo_bot "lam moi hang ngay"
  elif [ "$(tuoi_phien)" -gt 40 ]; then
    MC=$(may_chu)
    MH=$(man_hinh)
    if [ -z "$MC" ]; then
      # 2. Máy chủ Telegram không chạy (Claude bỏ qua lúc mở phiên, bị giành, 409 kéo dài): gõ /mcp reconnect, 3 lần không được thì mở lại phiên.
      LAN=$(( $(cat "$TT/restated" 2>/dev/null || echo 0) + 1 ))
      if [ "$LAN" -le 3 ]; then echo "$LAN" > "$TT/restated"; ghi "nối lại Telegram lần $LAN"; noi_lai
      else rm -f "$TT/restated"; tat_bot; mo_bot "khong co may chu Telegram"; fi
    elif ! noi_telegram "$MC"; then
      # 3. Máy chủ còn nhưng không giữ kết nối tới Telegram.
      [ -f "$TT/offline-since" ] || echo "$BAY" > "$TT/offline-since"
      MAT=$(( BAY - $(cat "$TT/offline-since") ))
      if co_mang; then
        [ "$MAT" -gt 180 ] && { tat_bot; mo_bot "mat ket noi Telegram ${MAT}s"; }
      else
        ghi "không có mạng ${MAT}s"
        [ "$MAT" -gt 1800 ] && may_ghi offline "Mac mất mạng hơn 30 phút, thư ký tự nối lại khi có mạng"
      fi
    else
      rm -f "$TT/offline-since" "$TT/restated"
      # 4. Hết hạn mức gói Claude: báo David một lần mỗi 3 giờ.
      if echo "$MH" | grep -qiE "usage limit|limit reached|hit your limit|reached your|out of (extra )?usage"; then
        bao_david usage-limit 10800 "Thư ký tạm chưa trả lời được" "Gói Claude đã hết hạn mức.
Anh cứ nhắn bình thường, khi có hạn mức thư ký xử lý bù và báo lại."
      fi
      # 5. Hộp thoại chặn (chọn mục, xác nhận): bấm Esc.
      if echo "$MH" | grep -qE "Enter to (confirm|select)|to navigate"; then
        ghi "hop thoai chan, bam Esc"; screen -S "$(sid)" -p 0 -X stuff $'\033'
      fi
      # 6. Phiên treo: đang làm (có "esc to interrupt") liên tục quá 10 phút thì ngắt, quá 15 phút thì mở lại.
      if echo "$MH" | grep -q "esc to interrupt"; then
        [ -f "$TT/version-from" ] || echo "$BAY" > "$TT/version-from"
        BAN=$(( BAY - $(cat "$TT/version-from") ))
        if [ "$BAN" -gt 900 ]; then tat_bot; mo_bot "treo ${BAN}s"
        elif [ "$BAN" -gt 600 ] && [ ! -f "$TT/disconnected" ]; then ghi "ban ${BAN}s, ngat"; screen -S "$(sid)" -p 0 -X stuff $'\033'; touch "$TT/disconnected"; fi
      else
        rm -f "$TT/version-from" "$TT/disconnected"
        # 6b. Tin sót (gặp 25–27/11: hết hạn mức tuần, 6 tin David nhắn bị Claude trả lỗi rồi mất sau /clear):
        #     missed-messages.py đọc lịch sử phiên bot, tin nào lượt sau là lỗi thì gõ lại vào bot một khối [TIN-SOT].
        #     Còn hết hạn mức thì khối đó cũng lỗi và vẫn tính là sót: 30 phút sau gõ lại, tới khi bot xử lý được.
        if [ "$MOI" = 0 ] && [ "$(tuoi_phien)" -gt 90 ] && [ $(( BAY - $(cat "$TT/missed-message-typed" 2>/dev/null || echo 0) )) -gt 1800 ]; then
          KHOI=$(python3 -I "$GOC/missed-messages.py" khoi 2>>"$LOG")
          if [ -n "$KHOI" ] && gui "$KHOI"; then
            echo "$BAY" > "$TT/missed-message-typed"; ghi "gõ lại $(grep -c '^- #' <<< "$KHOI") tin sot vao bot"
          fi
        fi
        # 7. Gọn ngữ cảnh (đỡ token): bot nghỉ quá 10 phút thì /clear (22/11/2026: từ 30 xuống 10 phút, ngữ cảnh luôn nhỏ), tin sau bắt đầu sạch (mọi thứ đã nằm trong file).
        NHAT=$(ls -t "$LS_BOT/"*.jsonl 2>/dev/null | head -1)
        if [ -n "$NHAT" ]; then
          DAU="$NHAT $(stat -f %m "$NHAT")"
          if [ $(( BAY - $(stat -f %m "$NHAT") )) -gt 600 ] && [ "$DAU" != "$(cat "$TT/cleaned" 2>/dev/null)" ]; then
            screen -S "$(sid)" -p 0 -X stuff "/clear"; sleep 1; screen -S "$(sid)" -p 0 -X stuff $'\r'
            echo "$DAU" > "$TT/cleaned"; ghi "nghỉ 10 phút, /clear"
          fi
        fi
      fi
    fi
  fi

  # Tóm tắt sáng: chỉ đánh dấu đã gửi khi gửi được (bot chưa sẵn sàng thì thử lại phút sau, tới 12h).
  if [ "$GIO" -ge 7 ] && [ "$GIO" -lt 12 ] && [ "$(cat "$TT/summary" 2>/dev/null)" != "$NGAY" ]; then
    HOM_QUA=$(grep -c "^$(date -v-1d +%F).*mở phiên bot" "$LOG")
    MAY=$(sed -E 's/^[0-9-]+ ([0-9:]+) · [^·]+ · /\1 /' "$TT/machine-notes" 2>/dev/null | paste -sd ';' - | sed 's/;/; /g')
    [ "$HOM_QUA" -gt 3 ] && MAY="${MAY:+$MAY; }thư ký tự mở lại $HOM_QUA lần hôm qua"
    gui "[TOM-TAT-SANG] Gửi David tóm tắt hôm nay $NGAY.${MAY:+ Cuối tin thêm một dòng \"Máy: ...\" kể gọn bằng lời thường các sự cố máy đã tự xử lý (không thuật ngữ kỹ thuật): $MAY}" \
      && { echo "$NGAY" > "$TT/summary"; [ -f "$TT/machine-notes" ] && mv "$TT/machine-notes" "$TT/machine-notes.previous"; ghi "gửi tóm tắt"; }
  fi

  # Nhắc đúng giờ: dòng "- YYYY-MM-DD HH:MM · nội dung" trong task-reminder.md. Gửi thẳng qua Telegram nên bot hỏng vẫn nhắc được.
  # Chỉ nhắc mục tới giờ trong 60 phút qua (Mac ngủ dậy vẫn kịp), bỏ dòng đã dời/xong/bỏ; mỗi giờ hẹn chỉ nhắc một lần dù dòng bị sửa chữ.
  # Lỡ giờ (Mac ngủ, mất mạng) thì còn nhắc trong 12 giờ, tin ghi "trễ".
  BAY_GIO=$(date "+%Y-%m-%d %H:%M"); TU=$(date -v-12H "+%Y-%m-%d %H:%M")
  grep -E '^- [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} · ' "$DATA/task-reminder.md" 2>/dev/null | grep -vE '· \((đã|da) ' | while IFS= read -r dong; do
    LUC="${dong:2:16}"
    if [[ ! "$LUC" > "$BAY_GIO" ]] && [[ ! "$LUC" < "$TU" ]] && ! grep -qF -- "- $LUC · " "$TT/reminded" 2>/dev/null; then
      gui_nhac "⏰ Nhắc ${LUC:11:5}$(tre_nhan "$LUC")

${dong:21}" && echo "$dong" >> "$TT/reminded" && ghi "nhac $LUC"
    fi
  done
  # Nhắc lặp: "- mỗi ngày / mỗi thứ 2, thứ 5 / mỗi ngày 15 HH:MM · nội dung" (repeat-reminder.py tính lần tới giờ).
  # Dòng kết bằng "+ việc chưa xong" thì tin kèm việc [ ] trong task-list.md (kể cả việc không hạn).
  python3 -I "$GOC/repeat-reminder.py" --catch-up 720 "$DATA/task-reminder.md" "$TT/repeat-reminded" "$DATA/task-list.md" 2>>"$LOG" | while IFS=$'\t' read -r khoa nd; do
    if [[ "$nd" == "[CHUAN-BI-HEN]"* ]]; then
      # Phiếu chuẩn bị buổi hẹn ngày mai (hình mẫu Bonnie Low-Kramen, 28/11/2026): không có hẹn thì không gõ vào bot (đỡ một lượt token).
      MAI=$(date -v+1d +%F)
      if ! grep -E "^- $MAI" "$DATA/appointments.md" 2>/dev/null | grep -v "(đã " | grep -q .; then
        echo "$khoa" >> "$TT/repeat-reminded"; ghi "chuẩn bị hẹn: mai không có hẹn"; continue
      fi
      nd="[CHUAN-BI-HEN] $MAI ${nd#\[CHUAN-BI-HEN\] }"
    fi
    if [[ "$nd" == \[* ]]; then
      # Nội dung bắt đầu bằng thẻ máy (vd [HOI-THOI-QUEN]): gõ vào phiên bot để bot đọc sổ rồi tự soạn tin.
      # Gõ xong chưa tính là đã gửi: chỉ đánh dấu khi tin hiện trong lịch sử phiên bot (gặp 14/11 16:00: gõ vào phiên sắp tắt, tin mất).
      # Chưa thấy sau 5 phút thì gõ lại (tối đa 3 lần); bot đang mở lại thì chờ; quá 3 lần hoặc trễ quá 30 phút thì gửi thẳng chữ cố định (bỏ thẻ).
      if da_nhan "$nd" "$khoa"; then
        echo "$khoa" >> "$TT/repeat-reminded"; xoa_cho "$khoa"; ghi "nhắc lặp qua bot ${khoa:0:16} (bot đã nhận)"; continue
      fi
      CHO=$(awk -F'\t' -v k="$khoa" '$1==k {print $2" "$3}' "$TT/bot-waiting" 2>/dev/null | tail -1)
      GO_LUC=${CHO% *}; LAN=${CHO#* }; [ -z "$CHO" ] && { GO_LUC=0; LAN=0; }
      TRE=$(( BAY - $(date -j -f "%Y-%m-%d %H:%M" "${khoa:0:16}" +%s 2>/dev/null || echo "$BAY") ))
      if [ "$LAN" -lt 3 ] && [ "$TRE" -lt 1800 ]; then
        [ $(( BAY - GO_LUC )) -lt 300 ] && continue          # vừa gõ, chờ bot nhận (bot bận thì tin xếp hàng)
        [ "$(tuoi_phien)" -lt 90 ] && continue                # phiên vừa mở, còn đang khởi động
        if gui "$nd ${khoa:0:16}"; then
          printf '%s\t%s\t%s\n' "$khoa" "$BAY" "$(( LAN + 1 ))" >> "$TT/bot-waiting"; ghi "gõ nhắc lặp vào bot ${khoa:0:16} lần $(( LAN + 1 ))"
        fi
        continue                                              # bot chưa sẵn sàng: phút sau thử lại
      fi
      ghi "bot không nhận nhắc lặp ${khoa:0:16} (lần $LAN, trễ ${TRE}s), gửi thẳng"; xoa_cho "$khoa"
      nd="${nd#*] }"
      # Lời giao cho bot (phần trong ngoặc là chỉ dẫn cho bot) không gửi nguyên cho David: chỉ giữ câu chính, phần việc kèm theo giữ nguyên.
      DAU="${nd%%$'\x1f'*}"; DUOI=""; [[ "$nd" == *$'\x1f'* ]] && DUOI=$'\x1f'"${nd#*$'\x1f'}"
      nd="${DAU%% (*}$DUOI"
    fi
    gui_nhac "⏰ Nhắc ${khoa:11:5}$(tre_nhan "${khoa:0:16}")

${nd//$'\x1f'/$'\n'}" && echo "$khoa" >> "$TT/repeat-reminded" && ghi "nhắc lặp ${khoa:0:16}"
  done
  [ -f "$TT/repeat-reminded" ] && tail -500 "$TT/repeat-reminded" > "$TT/repeat-reminded.tmp" && mv "$TT/repeat-reminded.tmp" "$TT/repeat-reminded"

  if [ "$GIO" -ge 3 ] && [ -d "$(dirname "$DRIVE")" ] && [ "$(cat "$TT/backup" 2>/dev/null)" != "$NGAY" ]; then
    mkdir -p "$DRIVE" && rsync -a --exclude ".status" --exclude ".claude" "$DATA/" "$DRIVE/" \
      && echo "$NGAY" > "$TT/backup" && ghi "sao luu Drive"
  fi

  # Múi giờ của Mac cho bot (CLAUDE.md nhập file này). Đổi múi (David chỉnh đồng hồ Mac) thì mở lại bot để nhận.
  MG="Múi giờ của Mac hiện là $(date +%Z) (UTC$(date +%z | sed 's/\(..\)$/:\1/')). Mọi giờ trong sổ nhớ và task-reminder.md theo múi này."
  if [ "$MG" != "$(cat "$TT/timezone.md" 2>/dev/null)" ]; then
    echo "$MG" > "$TT/timezone.md"; ghi "múi giờ: $MG"; dang_chay && { tat_bot; mo_bot "doi mui gio"; }
  fi

  # Đóng phiên tự động đã xong (David 28/11: phiên lịch và phiên việc Telegram để lại làm danh sách app Claude dày lên).
  # close-session.py: phiên lịch rảnh 20 phút, David chưa nhắn vào, không còn chờ kiểm kết quả; phiên việc đã xong rảnh 20 phút;
  # mọi phiên tự động rảnh quá 12 giờ. Đo rảnh bằng ~/.claude/sessions/<pid>.json (giờ sửa file lịch sử không dùng được:
  # Remote Control ghi lại file đó liên tục, nên quy tắc 12 giờ cũ không bao giờ chạy, có phiên mở 8 ngày).
  python3 -I "$GOC/close-session.py" 2>>"$LOG" | while IFS=$'\t' read -r ph ly; do
    ghi "đóng phiên $ph ($ly)"
  done

  # Đổi tài khoản trên app Claude: Claude trong Terminal giữ đăng nhập riêng, không tự đổi theo (phiên việc chạy nhưng không hiện trên app, gặp 14/11/2026).
  # Máy mở sẵn Terminal chạy "claude auth login" và nhắn David bấm cho phép trên trình duyệt. Không tự đăng nhập thay David.
  TKA=$(tai_khoan_app)
  if [ -n "$TKA" ] && [ "$TKA" != "$(cat "$TT/app-account" 2>/dev/null)" ]; then
    if [ -s "$TT/app-account" ]; then
      ghi "app đổi tài khoản, mở đăng nhập Terminal"
      osascript -e 'tell application "Terminal" to activate' -e 'tell application "Terminal" to do script "claude auth logout; claude auth login"' >/dev/null 2>&1
      can_anh app-account 0 "Anh vừa đổi tài khoản trên app Claude, Claude trên Mac cần đăng nhập lại.
Em đã mở Terminal: trên trình duyệt anh chọn đúng tài khoản mới rồi bấm cho phép."
    fi
    echo "$TKA" > "$TT/app-account"
  fi

  # Lịch tự chạy (automation/schedule/run-schedule-table.md): tới giờ mở một phiên hiện trong app Claude, tài khoản nào cũng được.
  # Chỉ chạy khi có mạng và Mac thức hẳn; chưa thì để đó (không đánh dấu), lần lỡ được chạy bù trong hạn "· bù Nh".
  [ "$SAN_SANG" = 1 ] && python3 -I "$GOC/repeat-reminder.py" "$GOC/../schedule/run-schedule-table.md" "$TT/schedule-runs-done" /dev/null 2>>"$LOG" | while IFS=$'\t' read -r khoa nd; do
    ID="${nd%% *}"; GOC_LUC="${khoa:0:16}"; LG="$GOC/../schedule/assignment-prompts/$ID.md"
    # Việc cần Chrome ("chrome: required"): chờ tiện ích Claude in Chrome nối xong mới mở phiên (17/11: Mac thức 06:56, lịch 07:00 chạy khi Chrome chưa nối, ra bản trống).
    # Chờ 10 phút chưa nối thì nhắn David; còn dưới 15 phút hạn bù thì chạy luôn (phiên tự chờ thêm và ghi cảnh báo).
    CHO_F="$TT/chrome-wait-$ID"
    if [ "$(fm "$LG" chrome)" = "required" ] && ! chrome_noi; then
      [ -f "$CHO_F" ] || { echo "$BAY" > "$CHO_F"; ghi "lịch $ID chờ Chrome nối"; }
      danh_thuc_chrome
      [ $(( BAY - $(cat "$CHO_F") )) -ge 600 ] && can_anh "chrome-$ID" 21600 "Việc $(ten_viec "$ID") đang chờ Chrome.
Anh mở Chrome, bấm biểu tượng Claude trên thanh tiện ích là máy tự chạy tiếp."
      [ $(( $(het_bu "$ID" "$GOC_LUC") - BAY )) -gt 900 ] && continue
      ghi "lịch $ID hết chờ Chrome, chạy luôn"
    fi
    [ -f "$CHO_F" ] && { ghi "lịch $ID: Chrome đã nối sau $(( BAY - $(cat "$CHO_F") ))s"; rm -f "$CHO_F"; }
    if [ -n "$(tre_nhan "$GOC_LUC")" ]; then
      bash "$GOC/../schedule/run-schedule.sh" "$ID" "$GOC_LUC" >/dev/null 2>>"$LOG" && { ghi "chạy bù lịch $ID (gốc $GOC_LUC)"; echo "$ID (lịch ${GOC_LUC:11:5} ${GOC_LUC:8:2}/${GOC_LUC:5:2})" >> "$TT/catch-up-this-run"; }
    else
      bash "$GOC/../schedule/run-schedule.sh" "$ID" >/dev/null 2>>"$LOG" && ghi "chạy lịch $ID (phiên hiện trong app)"
    fi
    echo "$khoa" >> "$TT/schedule-runs-done"
    echo "$BAY|$ID|0" >> "$TT/open-schedule"
    [ -n "$(fm "$LG" kiem)" ] && echo "$BAY|$ID|$GOC_LUC|1" >> "$TT/check-schedule"
  done

  # Canh sớm (19/11: phiên lịch kẹt ở hộp hỏi "tin cậy thư mục" suốt 3 tiếng): 3 phút sau khi mở phiên lịch, chụp màn hình.
  # Hộp hỏi tin cậy thư mục của chính bộ não (brain-david, brain-veltrix) thì tự chọn "Yes"; hộp lạ thì nhắn David ngay kèm màn hình.
  if [ -s "$TT/open-schedule" ]; then
    : > "$TT/open-schedule.tmp"
    while IFS='|' read -r MLUC MID MLAN; do
      [ -z "$MID" ] && continue
      [ $(( BAY - MLUC )) -lt 180 ] && { echo "$MLUC|$MID|$MLAN" >> "$TT/open-schedule.tmp"; continue; }
      MS=$(screen -ls 2>/dev/null | awk -v t=".schedule-$MID" '$1 ~ t"$" {print $1; exit}'); [ -z "$MS" ] && continue
      rm -f "$TT/schedule-screen.txt"; screen -S "$MS" -p 0 -X hardcopy "$TT/schedule-screen.txt" 2>/dev/null; sleep 1
      MH=$(LC_ALL=C tr -d '\000' < "$TT/schedule-screen.txt" 2>/dev/null | LC_ALL=C grep -av '^[[:space:]]*$'); rm -f "$TT/schedule-screen.txt"
      echo "$MH" | LC_ALL=C grep -aqE "Enter to confirm|Esc to cancel|Do you trust|\(y/n\)" || continue   # phiên đang chạy bình thường
      if [ "$MLAN" -lt 2 ] && echo "$MH" | LC_ALL=C grep -aqE "trust" && echo "$MH" | LC_ALL=C grep -aqE "Documents/bo-nao-(david|veltrix)"; then
        screen -S "$MS" -p 0 -X stuff $'\033[B'; sleep 1; screen -S "$MS" -p 0 -X stuff $'\r'
        ghi "canh sớm lịch $MID: hộp hỏi tin cậy thư mục bộ não, tự chọn Yes"; echo "$BAY|$MID|$(( MLAN + 1 ))" >> "$TT/open-schedule.tmp"
      else
        can_anh "stuck-$MID" 21600 "Việc $(ten_viec "$MID") đang dừng ở một câu hỏi trên máy Mac.
Anh mở app Claude, vào phiên \"Lịch · $MID\" và trả lời giúp." && ghi "canh sớm lịch $MID: kẹt hộp hỏi lạ, báo David" || echo "$MLUC|$MID|$MLAN" >> "$TT/open-schedule.tmp"
      fi
    done < "$TT/open-schedule"
    mv "$TT/open-schedule.tmp" "$TT/open-schedule"
  fi

  # Tự thử khi lệnh mở phiên lịch bị sửa (luật: thêm việc mới không được làm hỏng việc cũ): run-schedule.sh đổi thì mở thử một phiên y hệt,
  # trả lời được thì ghi sổ; kẹt thì nhắn David ngay, khỏi đợi tới giờ lịch.
  CL_SUM=$(md5 -q "$GOC/../schedule/run-schedule.sh" 2>/dev/null)
  if [ "$SAN_SANG" = 1 ] && [ -n "$CL_SUM" ] && [ "$CL_SUM" != "$(cat "$TT/run-schedule.md5" 2>/dev/null)" ]; then
    echo "$CL_SUM" > "$TT/run-schedule.md5"
    ( if KQ=$(bash "$GOC/../schedule/test-open-session.sh" 2>&1); then ghi "tự thử run-schedule.sh: đạt"
      else ghi "tu thu run-schedule.sh: hong"; may_ghi run-schedule-test "lệnh mở việc tự chạy vừa bị sửa và mở thử thì hỏng, cần một phiên Claude sửa"; fi ) &
  fi

  # Kiểm kết quả lịch ("kiem: <file>", {ngay} = ngày của lịch): 90 phút sau khi mở phiên mà file chưa có / chưa mới / còn dòng UNREADABLE
  # (Chrome chưa nối, hết hạn mức, phiên treo) thì tự chạy lại một lần; lần 2 vẫn chưa được thì nhắn David.
  if [ "$SAN_SANG" = 1 ] && [ -s "$TT/check-schedule" ]; then
    : > "$TT/check-schedule.tmp"
    while IFS='|' read -r LUC KID KGOC LAN; do
      [ -z "$KID" ] && continue
      if [ $(( BAY - LUC )) -lt 5400 ]; then echo "$LUC|$KID|$KGOC|$LAN" >> "$TT/check-schedule.tmp"; continue; fi
      KLG="$GOC/../schedule/assignment-prompts/$KID.md"; KF="$(fm "$KLG" kiem)"; KF="${KF//\{ngay\}/${KGOC:0:10}}"; KF="${KF/#\~/$HOME}"
      if [ -f "$KF" ] && [ "$(stat -f %m "$KF")" -ge "$LUC" ] && ! grep -q "UNREADABLE" "$KF"; then
        ghi "kiểm lịch $KID ($KGOC): đạt"
      elif [ "$(fm "$KLG" chrome)" = "required" ] && ! chrome_noi && [ "$(het_bu "$KID" "$KGOC")" -gt "$BAY" ]; then
        danh_thuc_chrome; echo "$LUC|$KID|$KGOC|$LAN" >> "$TT/check-schedule.tmp"  # chờ Chrome nối rồi mới chạy lại
        can_anh "chrome-$KID" 21600 "Việc $(ten_viec "$KID") chưa đọc được tin vì Chrome chưa nối.
Anh mở Chrome, bấm biểu tượng Claude trên thanh tiện ích là máy tự chạy lại."
      elif het_han_muc "$KID" && [ "$(het_bu "$KID" "$KGOC")" -gt "$BAY" ]; then
        # Hết hạn mức Claude (gặp 25–27/11 hết hạn mức tuần, 29/11 hết hạn mức 5 giờ: hai lần chạy đều chết ngay, mất bản tổng hợp):
        # không tính là một lần chạy hỏng; 60 phút mở lại một phiên mới cho tới khi hạn mức mở lại, trong hạn chạy bù.
        bash "$GOC/../schedule/run-schedule.sh" "$KID" "$KGOC" >/dev/null 2>>"$LOG" && { ghi "kiểm lịch $KID ($KGOC): hết hạn mức Claude, mở lại sau"; echo "$BAY|$KID|0" >> "$TT/open-schedule"; }
        echo "$(( BAY - 1800 ))|$KID|$KGOC|$LAN" >> "$TT/check-schedule.tmp"
        may_ghi "limit-$KID" "việc $(ten_viec "$KID") chờ hạn mức Claude, máy tự chạy lại mỗi giờ"
      elif [ "$LAN" -lt 2 ] && [ "$(het_bu "$KID" "$KGOC")" -gt "$BAY" ]; then
        bash "$GOC/../schedule/run-schedule.sh" "$KID" "$KGOC" >/dev/null 2>>"$LOG" && { ghi "kiểm lịch $KID ($KGOC): chưa đạt, chạy lại"; echo "$BAY|$KID|0" >> "$TT/open-schedule"; }
        echo "$BAY|$KID|$KGOC|$(( LAN + 1 ))" >> "$TT/check-schedule.tmp"
      else
        can_anh "fail-$KID" 0 "Việc $(ten_viec "$KID") lúc ${KGOC:11:5} ${KGOC:8:2}/${KGOC:5:2} chạy $LAN lần vẫn chưa ra kết quả.
Anh mở app Claude, vào phiên \"Lịch · $KID\" xem giúp (thường do Chrome chưa nối hoặc trang đòi đăng nhập)." \
          && ghi "kiểm lịch $KID ($KGOC): thất bại, báo David" || echo "$LUC|$KID|$KGOC|$LAN" >> "$TT/check-schedule.tmp"
      fi
    done < "$TT/check-schedule"
    mv "$TT/check-schedule.tmp" "$TT/check-schedule"
  fi

  # Hàng chờ gửi lại: tin report.sh gửi hỏng (mất mạng) được gửi lại khi có mạng, kèm giờ gốc.
  if [ "$MANG" = 1 ]; then
    for f in $(ls "$TT/send-queue/"*.txt 2>/dev/null | sort); do
      LUC0=$(head -1 "$f"); NOI=$(tail -n +2 "$f"); SN=""; [[ "$f" == *.notebook-bot.txt ]] && SN="--notebook"
      if BAO_CAO_KHONG_CHO=1 bash "$GOC/report.sh" --send-only $SN "↻ Gửi lại tin lúc ${LUC0:11:5} ${LUC0:8:2}/${LUC0:5:2} (lúc đó mất mạng):
$NOI" >/dev/null 2>&1; then
        rm -f "$f"; ghi "gửi lại tin $LUC0"; echo "$LUC0" >> "$TT/resend-this-run"
      else break; fi
    done
  fi

  # Vừa có mạng lại sau ≥ 10 phút: gõ [SAU-MAT-MANG] vào bot (rà tin dồn), rồi nhắn David một tin 📶. Chờ 3 phút cho lịch bù và hàng chờ chạy xong.
  if [ -f "$TT/just-restated" ] && [ "$SAN_SANG" = 1 ] && [ $(( BAY - $(cat "$TT/reconnected-at") )) -ge 180 ]; then
    read -r TU_LUC GD < "$TT/just-restated"
    GD_CHU="$(( GD / 3600 )) giờ $(( GD % 3600 / 60 )) phút"
    if [ ! -f "$TT/typed-after-offline" ]; then
      gui "[SAU-MAT-MANG] Mac vừa có mạng lại sau $GD_CHU (từ $(date -r "$TU_LUC" '+%H:%M %d/%m')). Rà tin David nhắn trong lúc đó còn chưa xử lý thì xử lý ngay." && touch "$TT/typed-after-offline"
    fi
    BU=$(paste -sd ',' "$TT/catch-up-this-run" 2>/dev/null | sed 's/,/, /g'); GL=$(wc -l < "$TT/resend-this-run" 2>/dev/null | tr -d ' ')
    TIN="📶 Mac có mạng lại sau $GD_CHU (ngủ hoặc mất mạng từ $(date -r "$TU_LUC" '+%H:%M %d/%m')).
Chạy bù: ${BU:-không có việc lịch nào lỡ}.
Gửi lại: ${GL:-0} tin gửi hỏng.
Anh nhắn gì trong lúc đó mà chưa thấy em trả lời thì nhắn lại giúp em."
    if may_ghi offline-back "Mac có mạng lại sau $GD_CHU; chạy bù: ${BU:-không có}; gửi lại ${GL:-0} tin"; then
      ghi "báo David có mạng lại (bù: ${BU:-0}; gửi lại: ${GL:-0})"; rm -f "$TT/just-restated" "$TT/reconnected-at" "$TT/catch-up-this-run" "$TT/resend-this-run" "$TT/typed-after-offline"
    fi
  fi

  # Thẻ bộ não cho bot Thư ký (CLAUDE.md của bot nhập .status/brain-card.md): làm mới mỗi giờ từ bộ não; đổi thì phiên sau /clear tự nạp bản mới.
  if [ "$(cat "$TT/brain-card-hour" 2>/dev/null)" != "$NGAY $GIO" ]; then
    python3 -I "$GOC/build-brain-card.py" >/dev/null 2>>"$LOG" && echo "$NGAY $GIO" > "$TT/brain-card-hour"
  fi

  # Nhịp sống cho lệnh kiểm tra sức khoẻ.
  echo "$BAY $(dang_chay && echo session-ok || echo session-off) $([ -n "$(may_chu)" ] && echo telegram-ok || echo telegram-off)" > "$TT/heartbeat"
  date +%s > "$TT/last-round"
  sleep 60
done
