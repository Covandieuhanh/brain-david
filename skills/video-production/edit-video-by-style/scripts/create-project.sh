#!/bin/zsh
# Tạo thư mục dự án chuẩn: create-project.sh <video gốc> [video mẫu] [tên ngắn]
# In ra đường dẫn dự án ở dòng cuối.
set -e
[ -d /opt/homebrew/bin ] && export PATH=/opt/homebrew/bin:$PATH   # Mac: Homebrew; máy khác bỏ qua
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
SKILL_DIR=${0:A:h:h}
SOURCE="${1:?Thiếu video gốc.}"; REFERENCE=${2:-}; NAME=${3:-$(date +%Y%m%d-%H%M)}
source "$SKILL_DIR/scripts/storage-location.sh"; PROJECT_DIR=$(storage_path "$NAME" "$SOURCE") || exit 1   # ~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version (xem storage-location.sh)
source "${0:A:h}/../../../../automation/work-ticket/shared.sh"   # phiếu việc (quy trình phiếu việc, mã A10)
project_directory_is_empty "$PROJECT_DIR" || { echo "Đã có $PROJECT_DIR — chọn tên khác (làm lại từ gốc thì dùng tên mới; sửa bản cũ chỉ khi David nói \"sửa\")"; exit 1; }
mkdir -p "${PROJECT_DIR:h}"; [ -n "${SKIP_SOURCE:-}" ] || store_source_video "$SOURCE" "$NAME" "$PROJECT_DIR"   # SKIP_SOURCE=1: đầu vào là đoạn đã cắt từ video gốc (split-video.py), không đưa vào source/
mkdir -p "$PROJECT_DIR"/{references,checks,images,media}
mkdir -p "$PROJECT_DIR/added-images"; cp "$SKILL_DIR/assets/project-template/request.md" "$PROJECT_DIR/request.md"   # yêu cầu + ảnh của người dùng (layout-design/selection-guide.md bước 0b)
EXTENSION=${SOURCE:e:l}   # đuôi chữ thường: Mac coi .MP4 = .mp4, Windows/WSL2 và Linux thì không (script sau đọc source-video.mp4)
cp "$SOURCE" "$PROJECT_DIR/media/source-video.$EXTENSION"
[ -n "$REFERENCE" ] && cp "$REFERENCE" "$PROJECT_DIR/references/samples.${REFERENCE:e}"
cp -RL "$SKILL_DIR/assets/remotion-template" "$PROJECT_DIR/motion"   # -L: chép BẢN THẬT thư viện hình (src/lib)
case $NAME in highlight-*) PROFILE_TYPE=talking-video+highlights;; vlog-*) PROFILE_TYPE=talking-video+vlog-montage;; *) PROFILE_TYPE=talking-video;; esac   # khuôn duy nhất, chỉ khác lớp tham số
python3 -I "$SKILL_DIR/../modules/brand_profile.py" $PROFILE_TYPE "$PROJECT_DIR/motion/src/profile.json" >/dev/null   # hồ sơ tham số cho khung dựng
mkdir -p "$PROJECT_DIR/motion/public/images"
# Thông số video gốc (dùng kích thước hiển thị, tính cả xoay)
read WIDTH HEIGHT FRAME_RATE ROTATION <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:stream_side_data=rotation -of default=nw=1:nk=1 "$SOURCE" | tr '\n' ' ')
case "${ROTATION:-0}" in 90|-90|270|-270) SWAP=$WIDTH; WIDTH=$HEIGHT; HEIGHT=$SWAP;; esac
FPS_NUMERATOR=${FRAME_RATE%/*}; FPS_DENOMINATOR=${FRAME_RATE#*/}
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SOURCE")
cat > "$PROJECT_DIR/motion/src/projects.js" <<JS
// Thông số video gốc — tự điền bởi create-project.sh
export default {fpsNumerator: $FPS_NUMERATOR, fpsDenominator: $FPS_DENOMINATOR, width: $WIDTH, height: $HEIGHT, duration: $DURATION, keepOriginalFrame: true, source: 'source-video.$EXTENSION'};
JS
( cd "$PROJECT_DIR/motion" && npm install --no-fund --no-audit >/dev/null 2>&1 && npm approve-scripts esbuild >/dev/null 2>&1 || true )
echo "Video gốc: ${WIDTH}x${HEIGHT}, ${FPS_NUMERATOR}/${FPS_DENOMINATOR} fps, ${DURATION}s"
python3 -I "$SKILL_DIR/scripts/check-source.py" "$PROJECT_DIR" || echo "⚠ kiểm nguồn chưa đạt: xem checks/source-media.json trước khi làm tiếp"
open_work_ticket B6 "$PROJECT_DIR"   # quy trình dựng video tự quay (mã B6); dự án nào cũng có phiếu việc (quy trình phiếu việc, mã A10)
echo "$PROJECT_DIR"
