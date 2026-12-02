#!/usr/bin/env bash
# Xuất ảnh bìa Facebook từ mẫu HTML bằng Chrome chạy ẩn.
# Cách dùng: bash render-cover.sh <thư mục dự án có background.png> [tệp mẫu HTML]
# Kết quả: cover-1640x624.png và cover-3280x1248.png (bản nét gấp đôi) trong thư mục dự án.
set -euo pipefail
project_directory="$1"  # thư mục có background.png
template_file="${2:-$(cd "$(dirname "$0")" && pwd)/cover-template.html}"
chrome_binary="${CHROME_BINARY:-}"
if [[ -z "$chrome_binary" ]]; then
  for candidate in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome || true)" "$(command -v chromium || true)"; do
    [[ -n "$candidate" && -x "$candidate" ]] && chrome_binary="$candidate" && break
  done
fi
[[ -z "$chrome_binary" ]] && { echo "Không tìm thấy Chrome; đặt biến CHROME_BINARY."; exit 3; }
cp "$template_file" "$project_directory/cover.html"
for scale in 1 2; do
  width=$((1640 * scale)); height=$((624 * scale))
  "$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor="$scale" \
    --window-size=1640,624 --virtual-time-budget=8000 \
    --screenshot="$project_directory/cover-${width}x${height}.png" "file://$project_directory/cover.html" >/dev/null 2>&1
  echo "Đã xuất: $project_directory/cover-${width}x${height}.png"
done
