#!/bin/bash
# Giao một lượt nghiên cứu CHỈ ĐỌC cho Gemini CLI (gói Google AI Plus) rồi trả kết luận để Claude kiểm lại (quy trình đội AI, automation/ai-team/README.md).
# Dùng: bash automation/ai-team/gemini-research.sh <thư mục làm việc> <tệp yêu cầu .md> [thư mục kết quả] [số giây tối đa]
#   - Gemini chạy với --approval-mode plan: đọc tệp và tìm trên web được, không sửa tệp, không chạy lệnh ghi.
#   - Kết quả: <thư mục kết quả>/gemini-answer.md, gemini-log.txt (nhật ký), dòng mới trong gemini-runs.tsv.
# Mã thoát: 0 đạt · 2 sai cách gọi · 3 không tìm thấy Gemini CLI · 4 chưa đăng nhập · 5 hết hạn mức · 6 quá giờ · 7 lỗi khác · 8 Google không cho tài khoản này dùng Gemini CLI.
set -u
WORK_DIRECTORY="${1:-}"; PROMPT_FILE="${2:-}"; OUTPUT_DIRECTORY="${3:-$PWD/gemini-research}"; LIMIT="${4:-900}"
usage() { echo "Dùng: bash gemini-research.sh <thư mục làm việc> <tệp yêu cầu .md> [thư mục kết quả] [số giây tối đa]"; exit 2; }
[ "$#" -ge 2 ] && [ "$#" -le 4 ] || usage
[ -d "$WORK_DIRECTORY" ] && [ -s "$PROMPT_FILE" ] || usage
case "$LIMIT" in ''|*[!0-9]*|0*|???????*) echo "Số giây tối đa phải là số nguyên dương, tối đa 6 chữ số."; usage ;; esac
mkdir -p "$OUTPUT_DIRECTORY" 2>/dev/null && OUTPUT_DIRECTORY="$(cd "$OUTPUT_DIRECTORY" 2>/dev/null && pwd)" && [ -n "$OUTPUT_DIRECTORY" ] || { echo "TRẠNG THÁI: không tạo được thư mục kết quả \"${3:-}\""; exit 7; }
WORK_DIRECTORY="$(cd "$WORK_DIRECTORY" && pwd)"; PROMPT_FILE="$(cd "$(dirname "$PROMPT_FILE")" && pwd)/$(basename "$PROMPT_FILE")"
START=$(date +%s)

# 1. Tìm Gemini CLI: biến GEMINI_BIN hoặc đường dẫn lệnh. Cài: npm install -g @google/gemini-cli
GEMINI="${GEMINI_BIN:-$(command -v gemini 2>/dev/null)}"
[ -z "$GEMINI" ] && GEMINI="$(ls "$HOME"/.nvm/versions/node/*/bin/gemini 2>/dev/null | tail -1)"
[ -n "$GEMINI" ] && [ -x "$GEMINI" ] || { echo "TRẠNG THÁI: không tìm thấy Gemini CLI → npm install -g @google/gemini-cli"; exit 3; }

# Phiên đăng nhập lưu ở tệp trong ~/.gemini thay cho Keychain, để lượt chạy nền đọc được (cùng cách với lối tắt ~/.local/bin/gemini).
export GEMINI_FORCE_FILE_STORAGE="${GEMINI_FORCE_FILE_STORAGE:-true}"
# 2. Đăng nhập: khoá API trong biến môi trường, hoặc phiên đăng nhập Google đã lưu của Gemini CLI. Không đọc nội dung tệp khoá.
GEMINI_CONFIG_DIRECTORY="${GEMINI_CLI_HOME:-$HOME}/.gemini"
if [ -z "${GEMINI_API_KEY:-}" ] && [ ! -s "$GEMINI_CONFIG_DIRECTORY/oauth_creds.json" ] && ! grep -q '"active": *"[^"]' "$GEMINI_CONFIG_DIRECTORY/google_accounts.json" 2>/dev/null; then
  echo "TRẠNG THÁI: Gemini CLI chưa đăng nhập → David mở Terminal, chạy: gemini, chọn \"Sign in with Google\" bằng tài khoản Google AI Plus"; exit 4
fi

# 3. Chạy có hạn chót; đầu vào chuẩn là /dev/null để Gemini không bao giờ đứng chờ câu hỏi Y/n.
RAW_OUTPUT="$OUTPUT_DIRECTORY/gemini-raw.$$.json"; RUN_LOG="$OUTPUT_DIRECTORY/gemini-log.$$.txt"; START_MARKER="$OUTPUT_DIRECTORY/.gemini-start.$$"; rm -f "$RAW_OUTPUT" "$RUN_LOG"; touch "$START_MARKER"
( cd "$WORK_DIRECTORY" && exec "$GEMINI" --approval-mode plan --skip-trust -o json -p "$(cat "$PROMPT_FILE")" < /dev/null > "$RAW_OUTPUT" 2> "$RUN_LOG" ) &
PID=$!; TIMED_OUT=0
AUTH_PROMPT=0
while kill -0 "$PID" 2>/dev/null; do
  # Gemini hỏi mở trang đăng nhập nghĩa là phiên đăng nhập chưa lưu: dừng ngay, không chờ hết giờ.
  if grep -qi "authentication page" "$RUN_LOG" "$RAW_OUTPUT" 2>/dev/null; then AUTH_PROMPT=1; pkill -TERM -P "$PID" 2>/dev/null; kill -TERM "$PID" 2>/dev/null; break; fi
  if [ $(( $(date +%s) - START )) -ge "$LIMIT" ]; then TIMED_OUT=1; pkill -TERM -P "$PID" 2>/dev/null; kill -TERM "$PID" 2>/dev/null; sleep 3; kill -KILL "$PID" 2>/dev/null; break; fi
  sleep 1
done
wait "$PID" 2>/dev/null; CODE=$?
SECONDS_USED=$(( $(date +%s) - START ))

# 4. Tách câu trả lời và số token từ đầu ra JSON (tính xong hết rồi mới ghi tệp trả lời).
TOKENS=$(python3 -I - "$RAW_OUTPUT" "$OUTPUT_DIRECTORY/gemini-answer.$$.md" <<'PY' 2>>"$RUN_LOG"
import json, sys
try:
    data = json.load(open(sys.argv[1], encoding="utf-8"))
except Exception:
    sys.exit(0)
if not isinstance(data, dict):
    sys.exit(0)
answer = data.get("response") or ""
total = 0
try:
    for model in ((data.get("stats") or {}).get("models") or {}).values():
        total += int(((model or {}).get("tokens") or {}).get("total") or 0)
except Exception:
    total = 0
if isinstance(answer, str) and answer.strip():
    open(sys.argv[2], "w", encoding="utf-8").write(answer)
print(total or "")
PY
)
# Phát hiện tệp bị sửa trong thư mục làm việc (phòng khi chế độ chỉ đọc bị cấu hình Gemini hạ xuống).
CHANGED=$(find "$WORK_DIRECTORY" -type f -newer "$START_MARKER" -not -path "*/.git/*" -not -path "$OUTPUT_DIRECTORY/*" 2>/dev/null | head -5)
rm -f "$START_MARKER"

if [ "$AUTH_PROMPT" = 1 ]; then STATUS="chưa đăng nhập"; EXIT=4; HINT="phiên đăng nhập Google chưa lưu: David chạy gemini trong Terminal, đăng nhập tới khi thấy ô nhập câu hỏi, rồi gõ /quit"
elif [ "$TIMED_OUT" = 1 ]; then STATUS="quá giờ ($LIMIT giây)"; EXIT=6; HINT="chia nhỏ yêu cầu hoặc chạy lại với số giây lớn hơn"
elif [ -n "$CHANGED" ]; then STATUS="Gemini đã sửa tệp dù chạy chỉ đọc"; EXIT=7; HINT="Claude xem và hoàn tác bằng git: $(echo $CHANGED)"
elif [ "$CODE" -eq 0 ] && [ -s "$OUTPUT_DIRECTORY/gemini-answer.$$.md" ]; then
  if [ -d "$OUTPUT_DIRECTORY/gemini-answer.md" ] || ! mv -f "$OUTPUT_DIRECTORY/gemini-answer.$$.md" "$OUTPUT_DIRECTORY/gemini-answer.md"; then STATUS="lỗi ghi câu trả lời"; EXIT=7; HINT="xem $OUTPUT_DIRECTORY"
  else STATUS="đạt"; EXIT=0; HINT="Claude kiểm nguồn của từng nhận định trong gemini-answer.md trước khi dùng"; fi
elif grep -qi "no longer supported" "$RUN_LOG"; then
  STATUS="Google không cho tài khoản cá nhân dùng Gemini CLI"; EXIT=8; HINT="dùng Gemini trên Chrome (README mục 2); hoặc David tự tạo khoá API ở Google AI Studio và đặt biến GEMINI_API_KEY"
elif grep -qiE "authentication page|sign in|login required|auth method" "$RUN_LOG"; then
  STATUS="chưa đăng nhập"; EXIT=4; HINT="David chạy: gemini, chọn Sign in with Google"
elif tail -n 30 "$RUN_LOG" | grep -qiE "quota|rate limit|resource_exhausted|status 429|code: 429"; then
  STATUS="hết hạn mức"; EXIT=5; HINT="chờ hạn mức Google hồi lại, trong lúc đó dùng Gemini trên Chrome hoặc Claude tự làm"
else STATUS="lỗi (mã $CODE)"; EXIT=7; HINT="xem $OUTPUT_DIRECTORY/gemini-log.txt"; fi
rm -f "$OUTPUT_DIRECTORY/gemini-answer.$$.md"
{ cat "$RUN_LOG" "$RAW_OUTPUT" 2>/dev/null; } >> "$OUTPUT_DIRECTORY/gemini-log.txt"; rm -f "$RUN_LOG" "$RAW_OUTPUT"

[ -s "$OUTPUT_DIRECTORY/gemini-runs.tsv" ] || printf "time\tfolder\tseconds\ttokens\tstatus\n" > "$OUTPUT_DIRECTORY/gemini-runs.tsv"
printf "%s\t%s\t%s\t%s\t%s\n" "$(date '+%F %H:%M')" "$WORK_DIRECTORY" "$SECONDS_USED" "${TOKENS:-không hiện}" "$STATUS" >> "$OUTPUT_DIRECTORY/gemini-runs.tsv"
echo "TRẠNG THÁI: $STATUS · $SECONDS_USED giây · token: ${TOKENS:-không hiện} → $HINT"
[ "$EXIT" = 0 ] && echo "Câu trả lời: $OUTPUT_DIRECTORY/gemini-answer.md"
exit $EXIT
