#!/usr/bin/env bash
# Xuất ảnh bìa Facebook hoặc Zalo từ mẫu HTML bằng Chrome chạy ẩn.
# Cách dùng: bash render-cover.sh <thư mục dự án có background.png> [tệp mẫu HTML] [facebook|zalo]
# Kết quả Facebook: cover-1640x624.png và cover-3280x1248.png (bản nét gấp đôi).
# Kết quả Zalo: cover-640x700.png, cover-1280x1400.png và cover-1280x1400.jpg (dưới 1 MB vì Zalo giới hạn dung lượng).
set -euo pipefail
project_directory="$1"  # thư mục có background.png
platform="${3:-facebook}"  # nền tảng: facebook hoặc zalo
script_directory="$(cd "$(dirname "$0")" && pwd)"
if [[ "$platform" == "zalo" ]]; then frame_width=640; frame_height=700; default_template="$script_directory/zalo-cover-template.html"
else frame_width=1640; frame_height=624; default_template="$script_directory/cover-template.html"; fi
template_file="${2:-$default_template}"
chrome_binary="${CHROME_BINARY:-}"
if [[ -z "$chrome_binary" ]]; then
  for candidate in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome || true)" "$(command -v chromium || true)"; do
    [[ -n "$candidate" && -x "$candidate" ]] && chrome_binary="$candidate" && break
  done
fi
[[ -z "$chrome_binary" ]] && { echo "Không tìm thấy Chrome; đặt biến CHROME_BINARY."; exit 3; }
cp "$template_file" "$project_directory/cover.html"
# Điền tên, chức danh, màu từ tệp giá trị nhận diện (skills/brand-guide/brand-tokens.json).
python3 "$script_directory/../fill-brand-tokens.py" "$project_directory/cover.html"
for scale in 1 2; do
  width=$((frame_width * scale)); height=$((frame_height * scale))
  "$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor="$scale" \
    --window-size=${frame_width},${frame_height} --virtual-time-budget=8000 \
    --screenshot="$project_directory/cover-${width}x${height}.png" "file://$project_directory/cover.html" >/dev/null 2>&1
  echo "Đã xuất: $project_directory/cover-${width}x${height}.png"
done
# Bản chỉ có chữ (ẩn ảnh nền có lớp background) để preview-cover.py và preview-zalo-cover.py đo khung chữ trên cả nền tối lẫn nền sáng.
python3 -c 'import sys; t=open(sys.argv[1],encoding="utf-8").read(); open(sys.argv[2],"w",encoding="utf-8").write(t.replace("</head>","<style>.background{visibility:hidden!important}</style></head>",1))' \
  "$project_directory/cover.html" "$project_directory/cover-text-only.html"
"$chrome_binary" --headless=new --disable-gpu --hide-scrollbars --window-size=${frame_width},${frame_height} --virtual-time-budget=8000 \
  --screenshot="$project_directory/text-only-${frame_width}x${frame_height}.png" "file://$project_directory/cover-text-only.html" >/dev/null 2>&1
if [[ "$platform" == "zalo" ]]; then
  # Zalo nhận ảnh tối đa 1 MB: xuất thêm bản JPG chất lượng 88 (cần thư viện Pillow).
  python3 -c 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2], quality=88)' \
    "$project_directory/cover-1280x1400.png" "$project_directory/cover-1280x1400.jpg"
  echo "Đã xuất: $project_directory/cover-1280x1400.jpg ($(du -k "$project_directory/cover-1280x1400.jpg" | cut -f1) KB)"
fi
