#!/bin/zsh
# ẢNH THUMBNAIL YOUTUBE BẢN DỰNG BẰNG MÃ — DỰ PHÒNG (khối 14): bản chính do ChatGPT tạo từ khung hình thật của chính video;
# lệnh này dùng khi ChatGPT lỗi hoặc vẽ mặt khác đi. Cùng kiểu ảnh bìa video ngắn Sang Huỳnh.
#   thumbnail.sh <dự án> <nguồn> "<dòng dẫn>" "<DÒNG CHÍNH>" [số] [left|right] [vị trí] [phóng]
#   <nguồn>: giây trong media/source-video.mp4 (một video) · cN@giây (dự án ghép: motion/public/video-segments/cN.mp4) · đường dẫn ảnh .jpg/.png
#   CHỈ hình của CHÍNH dự án này (hoặc ảnh David gửi riêng cho video này).
#   dòng dẫn: nửa câu nguyên văn, chữ thường, màu chữ chính · DÒNG CHÍNH: tối đa năm chữ nguyên văn, in hoa, màu nhấn; không lặp tiêu đề.
#   left|right: phía đặt hộp (mặt nằm phía còn lại) · vị trí: gốc phóng của ảnh, mặc định "0% 30%" · phóng: mặc định 1.2
#   THUMB_TOP=<px> đặt hộp ngang tầm mắt, không đè mặt (mặc định 90, hộp nằm trong một phần ba phía trên) · THUMB_SIZE=<px> cỡ dòng chính (mặc định tự tính)
#   ẢNH BÌA PODCAST KHÔNG MẶT (mẫu riêng, giữ nguyên): <nguồn> = - · THUMB_HINH=list|<tên trong ICONS> · THUMB_TAG=PODCAST
#     THUMB_HINH=list THUMB_TAG=PODCAST zsh thumbnail.sh "$P" - "MÌNH GIỎI" "CÁI GÌ?" 1
# → <dự án>/publishing/thumbnail-<số>.jpg (1280×720, < 2 MB) + thumbnail-<số>@160.jpg (cỡ xem trên điện thoại — soát đọc được không)
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL=${0:A:h:h}
P=${1:?thiếu dự án}; SRC=${2:?thiếu nguồn}; L1=${3:-}; L2=${4:-}; N=${5:-1}; SIDE=${6:-left}; POS=${7:-0% 30%}; Z=${8:-1.2}
M="$P/motion"; T="$M/thumbnail"; O="$P/publishing"
[ -d "$M/node_modules" ] || { echo "Không thấy $M/node_modules — dự án chưa cài gói"; exit 1; }
mkdir -p "$T/public" "$O"
cp "$SKILL/assets/thumbnail-template/"*.jsx "$SKILL/assets/thumbnail-template/export-thumbnail.mjs" "$SKILL/../asset-library/brand.json" "$SKILL/../asset-library/icons.jsx" "$SKILL/../asset-library/design-tokens.js" "$T/"
BG="$T/public/background-$N.jpg"
if [ "$SRC" = "-" ]; then
  [ -n "${THUMB_HINH:-}" ] || { echo "Nguồn - cần THUMB_HINH"; exit 1; }
elif [ -f "$SRC" ]; then
  ffmpeg -v error -y -i "$SRC" -q:v 2 "$BG"
else
  if [[ "$SRC" == *@* ]]; then V="$M/public/video-segments/${SRC%@*}.mp4"; S=${SRC#*@}; else V="$P/media/source-video.mp4"; S=$SRC; fi
  ffmpeg -v error -y -ss "$S" -i "$V" -frames:v 1 -q:v 2 "$BG"
fi
if [ "$SRC" = "-" ]; then BW=1280; BH=720; else
read BW BH <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of default=nw=1:nk=1 "$BG" | tr '\n' ' ')
fi
PANEL=$([ "$BH" -gt "$BW" ] && echo 1 || echo 0)   # nguồn dọc → ảnh thành khung một bên
PROPS=$(python3 -c 'import json,sys; print(json.dumps(dict(bg=sys.argv[1], l1=sys.argv[2], l2=sys.argv[3], side=sys.argv[4], pos=sys.argv[5], zoom=float(sys.argv[6]), panel=sys.argv[7] == "1", top=int(sys.argv[8]), size=int(sys.argv[9]), hinh=sys.argv[10], tag=sys.argv[11]), ensure_ascii=False))' \
  "background-$N.jpg" "$L1" "$L2" "$SIDE" "$POS" "$Z" "$PANEL" "${THUMB_TOP:-90}" "${THUMB_SIZE:-0}" "${THUMB_HINH:-}" "${THUMB_TAG:-}")
cd "$M" && node thumbnail/export-thumbnail.mjs "$PROPS" "$O/thumbnail-$N.png" >/dev/null
ffmpeg -v error -y -i "$O/thumbnail-$N.png" -q:v 3 "$O/thumbnail-$N.jpg" && rm "$O/thumbnail-$N.png"
ffmpeg -v error -y -i "$O/thumbnail-$N.jpg" -vf scale=160:-2 "$O/thumbnail-$N@160.jpg"
echo "$O/thumbnail-$N.jpg"
