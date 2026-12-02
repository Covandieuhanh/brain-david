#!/usr/bin/env bash
# Xuất ảnh có chữ theo quy trình tạo ảnh hai lớp: ảnh nền background.png do ChatGPT vẽ, chữ ghép bằng font thật trong overlay.html.
# Cách dùng: bash render-overlay.sh <thư mục dự án> [chiều rộng] [chiều cao]
#   Thư mục dự án cần: overlay.html (chép từ mẫu này rồi sửa chữ), background.png.
#   Có tệp qr-content.txt (một dòng nội dung mã QR, ví dụ đường dẫn Zalo) thì lệnh tạo qr-code.png bằng thư viện segno.
#   Tệp có số điện thoại hay dữ liệu riêng (qr-content.txt, ảnh xuất ra) phải bị .gitignore chặn.
# Kết quả: overlay-<rộng>x<cao>.png, bản nét gấp đôi overlay-<rộng×2>x<cao×2>.png, và text-only.png (chỉ chữ, để soát).
set -euo pipefail
project_directory="$(cd "$1" && pwd)"
frame_width="${2:-1600}"
frame_height="${3:-900}"
[[ -f "$project_directory/overlay.html" ]] || { echo "Thiếu overlay.html trong thư mục dự án."; exit 1; }
[[ -f "$project_directory/background.png" ]] || { echo "Thiếu background.png (ảnh nền do ChatGPT vẽ)."; exit 1; }
chrome_binary="${CHROME_BINARY:-}"
if [[ -z "$chrome_binary" ]]; then
  for candidate in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome || true)" "$(command -v chromium || true)"; do
    [[ -n "$candidate" && -x "$candidate" ]] && chrome_binary="$candidate" && break
  done
fi
[[ -z "$chrome_binary" ]] && { echo "Không tìm thấy Chrome; đặt biến CHROME_BINARY."; exit 3; }
if [[ -f "$project_directory/qr-content.txt" ]]; then
  python3 -c "import segno,sys; segno.make(open(sys.argv[1]).read().strip(), error='m').save(sys.argv[2], scale=12, border=1)" \
    "$project_directory/qr-content.txt" "$project_directory/qr-code.png"
fi
for scale in 1 2; do
  width=$((frame_width * scale)); height=$((frame_height * scale))
  "$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor="$scale" \
    --window-size=${frame_width},${frame_height} --virtual-time-budget=10000 \
    --screenshot="$project_directory/overlay-${width}x${height}.png" "file://$project_directory/overlay.html" >/dev/null 2>&1
  echo "Đã xuất: $project_directory/overlay-${width}x${height}.png"
done
"$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --window-size=${frame_width},${frame_height} --virtual-time-budget=10000 \
  --screenshot="$project_directory/text-only.png" "file://$project_directory/overlay.html#text-only" >/dev/null 2>&1
echo "Đã xuất: $project_directory/text-only.png (chỉ chữ, để soát)"
