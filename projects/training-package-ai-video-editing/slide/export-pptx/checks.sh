#!/bin/bash
# checks.sh <tệp pptx> <thư mục ra>: chụp ảnh từng trang (macOS dùng Quick Look; Linux và WSL2 dùng LibreOffice và pdftoppm) rồi ghép bảng xem nhanh.
set -e
cd "$(dirname "$0")"
PRESENTATION_PATH="$1"; OUTPUT_DIRECTORY="$2"
mkdir -p "$OUTPUT_DIRECTORY"
OUTPUT_DIRECTORY="$(cd "$OUTPUT_DIRECTORY" && pwd)"   # Đổi sang đường dẫn tuyệt đối để lệnh node bên dưới nhận đúng tệp.
run_with_timeout() { if command -v timeout >/dev/null; then timeout "$@"; elif command -v gtimeout >/dev/null; then gtimeout "$@"; else shift; "$@"; fi; }
if [ "$(uname)" = Darwin ] && command -v qlmanage >/dev/null; then   # macOS: Quick Look dựng từng trang.
  [ "$(uname)" = Darwin ] && run_with_timeout 60 qlmanage -p -o "$OUTPUT_DIRECTORY" "$PRESENTATION_PATH" >/dev/null 2>&1 || true
  PREVIEW_DIRECTORY=$(ls -d "$OUTPUT_DIRECTORY"/*.qlpreview | head -1)
  for page_pdf in "$PREVIEW_DIRECTORY"/Attachment*.pdf; do [ "$(uname)" = Darwin ] && sips -s format png "$page_pdf" --out "${page_pdf%.pdf}.png" >/dev/null 2>&1; done
  sed -i.bak 's/\(Attachment[0-9]*\)\.pdf/\1.png/g' "$PREVIEW_DIRECTORY/Preview.html" && rm -f "$PREVIEW_DIRECTORY/Preview.html.bak"
  node quicklook-page.mjs "$PREVIEW_DIRECTORY/Preview.html" "$OUTPUT_DIRECTORY/slide"
else                                             # Linux và Windows qua WSL2: LibreOffice xuất PDF rồi pdftoppm xuất ảnh từng trang.
  for command_name in soffice pdftoppm; do command -v "$command_name" >/dev/null || { echo "⛔ thiếu $command_name: sudo apt install libreoffice-impress poppler-utils"; exit 1; }; done
  soffice --headless --convert-to pdf --outdir "$OUTPUT_DIRECTORY" "$PRESENTATION_PATH" >/dev/null   # external-tool
  pdftoppm -png -r 80 "$OUTPUT_DIRECTORY/$(basename "${PRESENTATION_PATH%.*}").pdf" "$OUTPUT_DIRECTORY/slide"
fi
venv/bin/python contact-sheet.py "$OUTPUT_DIRECTORY"
