#!/usr/bin/env bash
# Xuất ảnh có chữ theo quy trình tạo ảnh hai lớp: ảnh nền background.png do ChatGPT vẽ, chữ ghép bằng font thật trong overlay.html.
# Cách dùng: bash render-overlay.sh <thư mục dự án> [chiều rộng] [chiều cao]
#   Thư mục dự án cần: overlay.html (chép từ mẫu này rồi sửa chữ), background.png.
#   Có tệp qr-content.txt (một dòng nội dung mã QR, ví dụ đường dẫn Zalo) thì lệnh tạo qr-code.png bằng thư viện segno.
#   Số điện thoại không ghi thẳng vào overlay.html: ghi {{CONTACT_PHONE_DISPLAY}} và {{CONTACT_NAME}}, lệnh thay bằng tệp private-contact.txt
#   (dòng 1 số điện thoại liền, dòng 2 tên) tìm ở thư mục dự án hoặc thư mục cha; nhờ vậy overlay.html đưa lên GitHub được.
#   Tệp có số điện thoại hay dữ liệu riêng (private-contact.txt, qr-content.txt, ảnh xuất ra) phải bị .gitignore chặn.
# Kết quả: overlay-<rộng>x<cao>.png, bản nét gấp đôi overlay-<rộng×2>x<cao×2>.png, và text-only.png (chỉ chữ, để soát).
set -euo pipefail
project_directory="$(cd "$1" && pwd)"
frame_width="${2:-1600}"
frame_height="${3:-900}"
[[ -f "$project_directory/overlay.html" ]] || { echo "Thiếu overlay.html trong thư mục dự án."; exit 1; }
[[ -f "$project_directory/background.png" ]] || { echo "Thiếu background.png (ảnh nền do ChatGPT vẽ, hoặc khung gốc của video đã ghép người thật khi làm thumbnail và ảnh bìa)."; exit 1; }
chrome_binary="${CHROME_BINARY:-}"
if [[ -z "$chrome_binary" ]]; then
  for candidate in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome || true)" "$(command -v chromium || true)"; do
    [[ -n "$candidate" && -x "$candidate" ]] && chrome_binary="$candidate" && break
  done
fi
[[ -z "$chrome_binary" ]] && { echo "Không tìm thấy Chrome; đặt biến CHROME_BINARY."; exit 3; }
contact_file=""
for candidate in "$project_directory/private-contact.txt" "$project_directory/../private-contact.txt"; do
  [[ -f "$candidate" ]] && contact_file="$candidate" && break
done
rendered_page="$project_directory/.overlay-rendered.html"
if [[ -n "$contact_file" ]]; then
  phone="$(sed -n 1p "$contact_file" | tr -d ' ')"
  contact_name="$(sed -n 2p "$contact_file")"
  phone_display="$(echo "$phone" | sed -E 's/^([0-9]{4})([0-9]{3})([0-9]{3})$/\1 \2 \3/')"
  sed -e "s/{{CONTACT_PHONE_DISPLAY}}/$phone_display/g" -e "s/{{CONTACT_NAME}}/$contact_name/g" "$project_directory/overlay.html" > "$rendered_page"
  [[ -f "$project_directory/qr-content.txt" ]] || echo "https://zalo.me/$phone" > "$project_directory/qr-content.txt"
else
  cp "$project_directory/overlay.html" "$rendered_page"
fi
if [[ -f "$project_directory/qr-content.txt" ]]; then
  python3 -c "import segno,sys; segno.make(open(sys.argv[1]).read().strip(), error='m').save(sys.argv[2], scale=12, border=1)" \
    "$project_directory/qr-content.txt" "$project_directory/qr-code.png"
fi
for scale in 1 2; do
  width=$((frame_width * scale)); height=$((frame_height * scale))
  "$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor="$scale" \
    --window-size=${frame_width},${frame_height} --virtual-time-budget=10000 \
    --screenshot="$project_directory/overlay-${width}x${height}.png" "file://$rendered_page" >/dev/null 2>&1
  echo "Đã xuất: $project_directory/overlay-${width}x${height}.png"
done
"$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --window-size=${frame_width},${frame_height} --virtual-time-budget=10000 \
  --screenshot="$project_directory/text-only.png" "file://$rendered_page#text-only" >/dev/null 2>&1
echo "Đã xuất: $project_directory/text-only.png (chỉ chữ, để soát)"
rm -f "$rendered_page"
