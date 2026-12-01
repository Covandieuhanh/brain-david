#!/bin/zsh
# ẢNH THUMBNAIL YOUTUBE BẢN DỰNG BẰNG MÃ — DỰ PHÒNG (khối 14): bản chính do ChatGPT tạo từ khung hình thật của chính video;
# lệnh này dùng khi ChatGPT lỗi hoặc vẽ mặt khác đi. Cùng kiểu ảnh bìa video ngắn Sang Huỳnh.
#   thumbnail.sh <dự án> <nguồn> "<dòng dẫn>" "<DÒNG CHÍNH>" [số] [left|right] [vị trí] [mức phóng]
#   <nguồn>: giây trong media/source-video.mp4 (một video) · cN@giây (dự án ghép: motion/public/video-segments/cN.mp4) · đường dẫn ảnh .jpg/.png
#   CHỈ hình của CHÍNH dự án này (hoặc ảnh David gửi riêng cho video này).
#   dòng dẫn: nửa câu nguyên văn, chữ thường, màu chữ chính · DÒNG CHÍNH: tối đa năm chữ nguyên văn, in hoa, màu nhấn; không lặp tiêu đề.
#   left|right: phía đặt hộp (mặt nằm phía còn lại) · vị trí: gốc phóng của ảnh, mặc định "0% 30%" · mức phóng: mặc định 1.2
#   THUMBNAIL_TOP=<px> đặt hộp ngang tầm mắt, không đè mặt (mặc định 90, hộp nằm trong một phần ba phía trên) · THUMBNAIL_FONT_SIZE=<px> cỡ dòng chính (mặc định tự tính)
#   ẢNH BÌA PODCAST KHÔNG MẶT (mẫu riêng, giữ nguyên): <nguồn> = - · THUMBNAIL_ICON=list|<tên trong ICONS> · THUMBNAIL_TAG=PODCAST
#     THUMBNAIL_ICON=list THUMBNAIL_TAG=PODCAST zsh thumbnail.sh "$PROJECT_DIR" - "MÌNH GIỎI" "CÁI GÌ?" 1
# → <dự án>/publishing/thumbnail-<số>.jpg (1280×720, < 2 MB) + thumbnail-<số>@160.jpg (cỡ xem trên điện thoại — soát đọc được không)
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL_DIR=${0:A:h:h}
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"; SOURCE="${2:?Thiếu tệp nguồn làm nền.}"; LEAD_LINE=${3:-}; MAIN_LINE=${4:-}; NUMBER=${5:-1}; SIDE=${6:-left}; POSITION=${7:-0% 30%}; ZOOM=${8:-1.2}
MOTION_DIR="$PROJECT_DIR/motion"; THUMBNAIL_DIR="$MOTION_DIR/thumbnail"; OUTPUT_DIR="$PROJECT_DIR/publishing"
[ -d "$MOTION_DIR/node_modules" ] || { echo "Không thấy $MOTION_DIR/node_modules — dự án chưa cài gói"; exit 1; }
mkdir -p "$THUMBNAIL_DIR/public" "$OUTPUT_DIR"
cp "$SKILL_DIR/assets/thumbnail-template/"*.jsx "$SKILL_DIR/assets/thumbnail-template/export-thumbnail.mjs" "$SKILL_DIR/../asset-library/brand.json" "$SKILL_DIR/../asset-library/icons.jsx" "$SKILL_DIR/../asset-library/design-tokens.js" "$THUMBNAIL_DIR/"
BACKGROUND="$THUMBNAIL_DIR/public/background-$NUMBER.jpg"
if [ "$SOURCE" = "-" ]; then
  [ -n "${THUMBNAIL_ICON:-}" ] || { echo "Nguồn - cần THUMBNAIL_ICON"; exit 1; }
elif [ -f "$SOURCE" ]; then
  ffmpeg -v error -y -i "$SOURCE" -q:v 2 "$BACKGROUND"
else
  if [[ "$SOURCE" == *@* ]]; then VIDEO="$MOTION_DIR/public/video-segments/${SOURCE%@*}.mp4"; SECONDS_IN_VIDEO=${SOURCE#*@}; else VIDEO="$PROJECT_DIR/media/source-video.mp4"; SECONDS_IN_VIDEO=$SOURCE; fi
  ffmpeg -v error -y -ss "$SECONDS_IN_VIDEO" -i "$VIDEO" -frames:v 1 -q:v 2 "$BACKGROUND"
fi
if [ "$SOURCE" = "-" ]; then BACKGROUND_WIDTH=1280; BACKGROUND_HEIGHT=720; else
read BACKGROUND_WIDTH BACKGROUND_HEIGHT <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of default=nw=1:nk=1 "$BACKGROUND" | tr '\n' ' ')
fi
PANEL=$([ "$BACKGROUND_HEIGHT" -gt "$BACKGROUND_WIDTH" ] && echo 1 || echo 0)   # nguồn dọc → ảnh thành khung một bên
PROPS=$(python3 -c 'import json,sys; print(json.dumps(dict(background=sys.argv[1], leadLine=sys.argv[2], mainLine=sys.argv[3], side=sys.argv[4], position=sys.argv[5], zoom=float(sys.argv[6]), panel=sys.argv[7] == "1", top=int(sys.argv[8]), size=int(sys.argv[9]), image=sys.argv[10], tag=sys.argv[11]), ensure_ascii=False))' \
  "background-$NUMBER.jpg" "$LEAD_LINE" "$MAIN_LINE" "$SIDE" "$POSITION" "$ZOOM" "$PANEL" "${THUMBNAIL_TOP:-90}" "${THUMBNAIL_FONT_SIZE:-0}" "${THUMBNAIL_ICON:-}" "${THUMBNAIL_TAG:-}")
cd "$MOTION_DIR" && node thumbnail/export-thumbnail.mjs "$PROPS" "$OUTPUT_DIR/thumbnail-$NUMBER.png" >/dev/null
ffmpeg -v error -y -i "$OUTPUT_DIR/thumbnail-$NUMBER.png" -q:v 3 "$OUTPUT_DIR/thumbnail-$NUMBER.jpg" && rm "$OUTPUT_DIR/thumbnail-$NUMBER.png"
ffmpeg -v error -y -i "$OUTPUT_DIR/thumbnail-$NUMBER.jpg" -vf scale=160:-2 "$OUTPUT_DIR/thumbnail-$NUMBER@160.jpg"
echo "$OUTPUT_DIR/thumbnail-$NUMBER.jpg"
