#!/usr/bin/env bash
# Dựng lại một bộ slide giảng quy trình, kiểm chữ tràn khung, xuất PDF, chụp từng slide và ghép tờ xem nhanh.
# Chạy: bash render-slide-deck.sh <tên gói>   (ví dụ 1-operations-profile; cần Google Chrome hoặc Chromium; tờ xem nhanh cần ffmpeg)
# Kết quả trong thư mục <tên gói>/: index.html, <tên gói>-slides.pdf, contact-sheet.jpg, screenshot/slide-XX.png (không đưa lên GitHub)
set -euo pipefail
cd "$(dirname "$0")"
NAME="${1:?Ghi tên gói, ví dụ 1-operations-profile}"
python3 -I build-slide-deck.py "content/$NAME.json"

CHROME="${CHROME:-}"
for candidate in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome || true)" "$(command -v chromium || true)" "$(command -v chromium-browser || true)"; do
  if [ -z "$CHROME" ] && [ -n "$candidate" ] && [ -x "$candidate" ]; then CHROME="$candidate"; fi
done
[ -n "$CHROME" ] || { echo "Không tìm thấy Google Chrome hoặc Chromium"; exit 3; }

PAGE="file://$PWD/$NAME/index.html"
REPORT=$("$CHROME" --headless=new --disable-gpu --window-size=1920,1080 --virtual-time-budget=6000 --dump-dom "$PAGE?check" 2>/dev/null \
  | python3 -I -c 'import sys,re,html; m=re.search(r"<pre id=\"overflow-report\">(.*?)</pre>", sys.stdin.read(), re.S); print(html.unescape(m.group(1)) if m else "KHONG-DOC-DUOC")')
if [ "$REPORT" != "KHONG-TRAN" ]; then echo "Chữ hoặc sơ đồ tràn khung:"; echo "$REPORT"; TRAN=1; else echo "Kiểm tràn khung: đạt"; TRAN=0; fi

mkdir -p "$NAME/screenshot"
rm -f "$NAME"/screenshot/slide-*.png
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 \
  --print-to-pdf="$PWD/$NAME/$NAME-slides.pdf" "$PAGE" 2>/dev/null
TOTAL=$(grep -c '<section class="slide' "$NAME/index.html")
for number in $(seq 1 "$TOTAL"); do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=4000 \
    --screenshot="$PWD/$NAME/screenshot/$(printf 'slide-%02d.png' "$number")" "$PAGE#$number" 2>/dev/null &
  if (( number % 6 == 0 )); then wait; fi
done
wait

ROWS=$(( (TOTAL + 3) / 4 ))
ffmpeg -loglevel error -y -pattern_type glob -i "$NAME/screenshot/slide-*.png" \
  -vf "scale=480:270,tile=4x${ROWS}:padding=12:margin=12:color=0x3c3c3c" -frames:v 1 -q:v 3 "$NAME/contact-sheet.jpg" \
  || echo "Chưa có ffmpeg nên bỏ qua tờ xem nhanh"
echo "Đã xuất PDF và $TOTAL ảnh chụp vào $PWD/$NAME"
exit $TRAN
