#!/bin/bash
# checks.sh <pptx> <outdir>: ảnh từng trang (macOS: Quick Look; Linux và WSL2: LibreOffice và pdftoppm) rồi ghép bảng xem nhanh
set -e
cd "$(dirname "$0")"
P="$1"; O="$2"
mkdir -p "$O"
if command -v qlmanage >/dev/null; then          # macOS: Quick Look dựng từng trang
  timeout 60 qlmanage -p -o "$O" "$P" >/dev/null 2>&1 || true
  Q=$(ls -d "$O"/*.qlpreview | head -1)
  for f in "$Q"/Attachment*.pdf; do sips -s format png "$f" --out "${f%.pdf}.png" >/dev/null 2>&1; done
  sed -i.bak 's/\(Attachment[0-9]*\)\.pdf/\1.png/g' "$Q/Preview.html" && rm -f "$Q/Preview.html.bak"
  node quicklook-page.mjs "$PWD/$Q/Preview.html" "$PWD/$O/sl"
else                                             # Linux, Windows qua WSL2: LibreOffice ra PDF rồi pdftoppm ra ảnh từng trang
  soffice --headless --convert-to pdf --outdir "$O" "$P" >/dev/null   # external-tool
  pdftoppm -png -r 80 "$O/$(basename "${P%.*}").pdf" "$O/sl"
fi
venv/bin/python spreadsheet.py "$O"
