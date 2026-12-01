#!/bin/bash
# Giao một lượt soát CHỈ ĐỌC cho Codex rồi trả kết luận để Claude kiểm lại (quy trình đội AI, automation/ai-team/README.md).
# Dùng: bash automation/ai-team/codex-review.sh <thư mục cần soát> <tệp yêu cầu .md> [thư mục kết quả] [số giây tối đa]
#   - Codex chạy với --sandbox read-only: đọc được, không sửa tệp, không chạy lệnh ghi.
#   - Kết quả: <thư mục kết quả>/codex-answer.md (câu trả lời cuối của lượt này), codex-log.txt (nhật ký), dòng mới trong codex-runs.tsv.
# Mã thoát: 0 đạt · 2 sai cách gọi · 3 không tìm thấy Codex · 4 Codex chưa đăng nhập · 5 hết hạn mức · 6 quá giờ · 7 lỗi khác.
set -u
REVIEW_DIRECTORY="${1:-}"; PROMPT_FILE="${2:-}"; OUTPUT_DIRECTORY="${3:-$PWD/codex-review}"; LIMIT="${4:-900}"
usage() { echo "Dùng: bash codex-review.sh <thư mục cần soát> <tệp yêu cầu .md> [thư mục kết quả] [số giây tối đa]"; exit 2; }
[ "$#" -ge 2 ] && [ "$#" -le 4 ] || usage
[ -d "$REVIEW_DIRECTORY" ] && [ -s "$PROMPT_FILE" ] || usage
case "$LIMIT" in ''|*[!0-9]*|0*|???????*) echo "Số giây tối đa phải là số nguyên dương, tối đa 6 chữ số."; usage ;; esac
mkdir -p "$OUTPUT_DIRECTORY" 2>/dev/null && OUTPUT_DIRECTORY="$(cd "$OUTPUT_DIRECTORY" 2>/dev/null && pwd)" && [ -n "$OUTPUT_DIRECTORY" ] || { echo "TRẠNG THÁI: không tạo được thư mục kết quả \"${3:-}\""; exit 7; }
REVIEW_DIRECTORY="$(cd "$REVIEW_DIRECTORY" && pwd)"
START=$(date +%s)

# Chạy một lệnh nền có hạn chót chung; quá giờ thì dừng cả nhóm tiến trình (TERM rồi KILL). Đặt biến TIMED_OUT và CODE.
run_limited() {
  TIMED_OUT=0
  if command -v setsid >/dev/null 2>&1; then setsid "$@" & else set -m; "$@" & set +m; fi
  local pid=$!
  while kill -0 "$pid" 2>/dev/null; do
    if [ $(( $(date +%s) - START )) -ge "$LIMIT" ]; then
      TIMED_OUT=1; kill -TERM -- "-$pid" 2>/dev/null || kill -TERM "$pid" 2>/dev/null
      sleep 5; kill -KILL -- "-$pid" 2>/dev/null || kill -KILL "$pid" 2>/dev/null
      break
    fi
    sleep 1
  done
  wait "$pid" 2>/dev/null; CODE=$?
}

# 1. Tìm tệp chạy codex: biến CODEX_BIN, đường dẫn lệnh, hoặc đi kèm app ChatGPT / app Codex trên macOS.
CODEX="${CODEX_BIN:-}"
if [ -n "$CODEX" ] && [ ! -x "$CODEX" ]; then echo "TRẠNG THÁI: CODEX_BIN=$CODEX không chạy được"; exit 3; fi
[ -z "$CODEX" ] && CODEX="$(command -v codex 2>/dev/null)"
if [ -z "$CODEX" ] && [ "$(uname)" = "Darwin" ]; then
  for candidate in /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex "$HOME/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex" /Applications/Codex.app/Contents/Resources/codex; do
    [ -x "$candidate" ] && { CODEX="$candidate"; break; }
  done
fi
[ -z "$CODEX" ] && { echo "TRẠNG THÁI: không tìm thấy Codex → cài app ChatGPT có Codex, hoặc: npm install -g @openai/codex"; exit 3; }

# 2. Đăng nhập: dùng phiên đăng nhập sẵn có của Codex, không can thiệp vào tệp khoá.
run_limited sh -c '"$1" login status > "$2/codex-login.txt" 2>&1' sh "$CODEX" "$OUTPUT_DIRECTORY"
LOGIN_CODE=$CODE
if [ "$TIMED_OUT" = 1 ]; then echo "TRẠNG THÁI: quá giờ ngay ở bước kiểm đăng nhập"; exit 6; fi
if grep -qi "not logged in" "$OUTPUT_DIRECTORY/codex-login.txt"; then
  echo "TRẠNG THÁI: Codex chưa đăng nhập → David tự mở app Codex (hoặc chạy: $CODEX login) và đăng nhập ChatGPT"; exit 4
elif [ "$LOGIN_CODE" -ne 0 ] || ! grep -qi "logged in" "$OUTPUT_DIRECTORY/codex-login.txt"; then
  echo "TRẠNG THÁI: không đọc được trạng thái đăng nhập (mã $LOGIN_CODE) → xem $OUTPUT_DIRECTORY/codex-login.txt"; exit 7
fi

# 3. Chạy soát; câu trả lời ghi vào tệp riêng của lượt này để không nhận nhầm câu trả lời cũ.
RUN_ANSWER="$OUTPUT_DIRECTORY/codex-answer.$$.md"; rm -f "$RUN_ANSWER"
run_limited sh -c '"$1" exec --sandbox read-only --skip-git-repo-check --color never -C "$2" -o "$3" - < "$4" > "$5" 2>&1' \
  sh "$CODEX" "$REVIEW_DIRECTORY" "$RUN_ANSWER" "$PROMPT_FILE" "$OUTPUT_DIRECTORY/codex-log.txt"
SECONDS_USED=$(( $(date +%s) - START ))
TOKENS=$(grep -i -A1 "tokens used" "$OUTPUT_DIRECTORY/codex-log.txt" 2>/dev/null | grep -Eo '[0-9][0-9,.]*' | tail -1)

# 4. Trạng thái rõ ràng và cách tiếp tục. Xét đạt trước: nhật ký chứa cả nội dung tệp Codex đọc nên có thể có chữ "quota".
if [ "$TIMED_OUT" = 1 ]; then STATUS="quá giờ ($LIMIT giây)"; EXIT=6; HINT="chia nhỏ yêu cầu hoặc chạy lại với số giây lớn hơn"
elif [ "$CODE" -eq 0 ] && [ -s "$RUN_ANSWER" ]; then
  if [ -d "$OUTPUT_DIRECTORY/codex-answer.md" ] || ! mv -f "$RUN_ANSWER" "$OUTPUT_DIRECTORY/codex-answer.md"; then STATUS="lỗi ghi câu trả lời"; EXIT=7; HINT="xem $OUTPUT_DIRECTORY"
  else STATUS="đạt"; EXIT=0; HINT="Claude kiểm lại từng phát hiện trong codex-answer.md trước khi báo David"; fi
elif tail -n 20 "$OUTPUT_DIRECTORY/codex-log.txt" | grep -qiE "usage limit|rate limit|quota exceeded|limit reached"; then
  STATUS="hết hạn mức"; EXIT=5; HINT="chờ hạn mức ChatGPT hồi lại, trong lúc đó Claude tự soát"
else STATUS="lỗi (mã $CODE)"; EXIT=7; HINT="xem $OUTPUT_DIRECTORY/codex-log.txt"; fi
rm -f "$RUN_ANSWER"

[ -s "$OUTPUT_DIRECTORY/codex-runs.tsv" ] || printf "time\tfolder\tseconds\ttokens\tstatus\n" > "$OUTPUT_DIRECTORY/codex-runs.tsv"
printf "%s\t%s\t%s\t%s\t%s\n" "$(date '+%F %H:%M')" "$REVIEW_DIRECTORY" "$SECONDS_USED" "${TOKENS:-không hiện}" "$STATUS" >> "$OUTPUT_DIRECTORY/codex-runs.tsv"
echo "TRẠNG THÁI: $STATUS · $SECONDS_USED giây · token: ${TOKENS:-không hiện} → $HINT"
[ "$EXIT" = 0 ] && echo "Câu trả lời: $OUTPUT_DIRECTORY/codex-answer.md"
exit $EXIT
