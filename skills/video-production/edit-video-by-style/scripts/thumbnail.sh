#!/bin/zsh
# ẢNH THUMBNAIL YOUTUBE VÀ ẢNH BÌA DỌC (khối 14): ghép hộp tối và chữ bằng phông thật lên khung gốc của chính video, kiểu ảnh bìa video ngắn Sang Huỳnh; từ 06/12/2026 chỉ dùng cho ảnh bìa podcast không mặt, video có hình quay dùng khuôn nhận diện automation/image-tools/identity-template/.
# Giữ đúng người trong video, mặc định người thật từ khung gốc; cảnh nền do AI vẽ thì ghép người đã tách nền lên trước rồi đưa ảnh đã ghép làm <nguồn> (packaging-standard.md mục 5 "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video").
#   thumbnail.sh <dự án> <nguồn> "<dòng dẫn>" "<DÒNG CHÍNH>" [số] [left|right] [vị trí] [mức phóng]
#   <nguồn>: giây trong media/source-video.mp4 (một video) · cN@giây (dự án ghép: motion/public/video-segments/cN.mp4) · đường dẫn ảnh .jpg/.png
#   CHỈ hình của CHÍNH dự án này (hoặc ảnh David gửi riêng cho video này).
#   dòng dẫn: nửa câu gợi tò mò, chữ thường, màu chữ chính · DÒNG CHÍNH: tối đa năm chữ, in hoa, màu nhấn; không lặp tiêu đề.
#   left|right: phía đặt hộp (mặt nằm phía còn lại; khung dọc bỏ qua, hộp luôn căn giữa) · vị trí: gốc phóng của ảnh, mặc định "0% 30%" (khung dọc "50% 35%") · mức phóng: mặc định 1.2 (khung dọc 1)
#   THUMBNAIL_TOP=<px> đặt hộp ngang tầm mắt, không đè mặt (mặc định 90, hộp nằm trong một phần ba phía trên; khung dọc mặc định 300 và không nhỏ hơn 290) · THUMBNAIL_FONT_SIZE=<px> cỡ dòng chính (mặc định tự tính)
#   ẢNH BÌA DỌC 1080×1920 (mọi video xuất dọc): THUMBNAIL_FRAME=vertical → <dự án>/publishing/cover-vertical-<số>.jpg + cover-vertical-<số>@160.jpg
#     chữ và mặt nằm trong vùng an toàn của Reels: dưới khoảng 15 phần trăm phía trên (tên trang), trên khoảng 25 phần trăm phía dưới (chú thích, nút)
#     THUMBNAIL_FRAME=vertical zsh thumbnail.sh "$PROJECT_DIR" 12.5 "điều mà ít ai" "DÁM NÓI THẲNG" 1
#   ẢNH BÌA PODCAST KHÔNG MẶT (mẫu riêng, giữ nguyên): <nguồn> = - · THUMBNAIL_ICON=list|<tên trong ICONS> · THUMBNAIL_TAG=PODCAST
#     THUMBNAIL_ICON=list THUMBNAIL_TAG=PODCAST zsh thumbnail.sh "$PROJECT_DIR" - "MÌNH GIỎI" "CÁI GÌ?" 1   (thêm THUMBNAIL_FRAME=vertical cho podcast dọc)
# → <dự án>/publishing/thumbnail-<số>.jpg (1280×720, < 2 MB) + thumbnail-<số>@160.jpg (cỡ xem trên điện thoại — soát đọc được không); khung dọc ra cover-vertical-<số>.jpg (1080×1920)
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL_DIR=${0:A:h:h}
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"; SOURCE="${2:?Thiếu tệp nguồn làm nền.}"; LEAD_LINE=${3:-}; MAIN_LINE=${4:-}; NUMBER=${5:-1}; SIDE=${6:-left}; POSITION=${7:-}; ZOOM=${8:-}
FRAME=${THUMBNAIL_FRAME:-horizontal}
case "$FRAME" in horizontal) OUTPUT_NAME=thumbnail;; vertical) OUTPUT_NAME=cover-vertical;; *) echo "THUMBNAIL_FRAME chỉ nhận horizontal hoặc vertical"; exit 1;; esac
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
PANEL=$([ "$FRAME" = horizontal ] && [ "$BACKGROUND_HEIGHT" -gt "$BACKGROUND_WIDTH" ] && echo 1 || echo 0)   # thumbnail ngang từ nguồn dọc → ảnh thành khung một bên
PROPS=$(python3 -c 'import json,sys; print(json.dumps(dict(background=sys.argv[1], leadLine=sys.argv[2], mainLine=sys.argv[3], side=sys.argv[4], position=sys.argv[5], zoom=float(sys.argv[6] or 0), panel=sys.argv[7] == "1", top=int(sys.argv[8]) if sys.argv[8] else None, size=int(sys.argv[9]), image=sys.argv[10], tag=sys.argv[11], vertical=sys.argv[12] == "vertical"), ensure_ascii=False))' \
  "background-$NUMBER.jpg" "$LEAD_LINE" "$MAIN_LINE" "$SIDE" "$POSITION" "$ZOOM" "$PANEL" "${THUMBNAIL_TOP:-}" "${THUMBNAIL_FONT_SIZE:-0}" "${THUMBNAIL_ICON:-}" "${THUMBNAIL_TAG:-}" "$FRAME")
OUTPUT="$OUTPUT_DIR/$OUTPUT_NAME-$NUMBER"
cd "$MOTION_DIR" && node thumbnail/export-thumbnail.mjs "$PROPS" "$OUTPUT.png" >/dev/null
ffmpeg -v error -y -i "$OUTPUT.png" -q:v 3 "$OUTPUT.jpg" && rm "$OUTPUT.png"
ffmpeg -v error -y -i "$OUTPUT.jpg" -vf scale=160:-2 "$OUTPUT@160.jpg"
echo "$OUTPUT.jpg"
