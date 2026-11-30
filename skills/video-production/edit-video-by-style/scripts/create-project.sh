#!/bin/zsh
# Tạo thư mục dự án chuẩn: create-project.sh <video gốc> [video mẫu] [tên ngắn]
# In ra đường dẫn dự án ở dòng cuối.
set -e
[ -d /opt/homebrew/bin ] && export PATH=/opt/homebrew/bin:$PATH   # Mac: Homebrew; máy khác bỏ qua
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
SKILL=${0:A:h:h}
SRC=${1:?thiếu video gốc}; REF=${2:-}; NAME=${3:-$(date +%Y%m%d-%H%M)}
source "$SKILL/scripts/storage-location.sh"; P=$(noi_luu "$NAME" "$SRC") || exit 1   # ~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version (xem storage-location.sh)
source "${0:A:h}/../../../../automation/work-ticket/shared.sh"   # phiếu việc (quy trình phiếu việc, mã A10)
pv_trong "$P" || { echo "Đã có $P — chọn tên khác (làm lại từ gốc thì dùng tên mới; sửa bản cũ chỉ khi David nói \"sửa\")"; exit 1; }
mkdir -p "${P:h}"; [ -n "${SKIP_SOURCE:-}" ] || luu_goc "$SRC" "$NAME" "$P"   # SKIP_SOURCE=1: đầu vào là đoạn đã cắt từ video gốc (split-video.py), không đưa vào source/
mkdir -p "$P"/{references,checks,images,media}
mkdir -p "$P/added-images"; cp "$SKILL/assets/project-template/request.md" "$P/request.md"   # yêu cầu + ảnh của người dùng (layout-design/selection-guide.md bước 0b)
EXT=${SRC:e:l}   # đuôi chữ thường: Mac coi .MP4 = .mp4, Windows/WSL2 và Linux thì không (script sau đọc source-video.mp4)
cp "$SRC" "$P/media/source-video.$EXT"
[ -n "$REF" ] && cp "$REF" "$P/references/samples.${REF:e}"
cp -RL "$SKILL/assets/remotion-template" "$P/motion"   # -L: chép BẢN THẬT thư viện hình (src/lib)
case $NAME in highlight-*) LOAI=talking-video+highlights;; vlog-*) LOAI=talking-video+vlog-montage;; *) LOAI=talking-video;; esac   # khuôn duy nhất, chỉ khác lớp tham số
python3 -I "$SKILL/../modules/brand_profile.py" $LOAI "$P/motion/src/profile.json" >/dev/null   # hồ sơ tham số cho khung dựng
mkdir -p "$P/motion/public/images"
# Thông số video gốc (dùng kích thước hiển thị, tính cả xoay)
read W H FR ROT <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:stream_side_data=rotation -of default=nw=1:nk=1 "$SRC" | tr '\n' ' ')
case "${ROT:-0}" in 90|-90|270|-270) T=$W; W=$H; H=$T;; esac
FN=${FR%/*}; FD=${FR#*/}
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
cat > "$P/motion/src/projects.js" <<JS
// Thông số video gốc — tự điền bởi create-project.sh
export default {fpsNum: $FN, fpsDen: $FD, width: $W, height: $H, duration: $DUR, giuHinhGoc: true, source: 'source-video.$EXT'};
JS
( cd "$P/motion" && npm install --no-fund --no-audit >/dev/null 2>&1 && npm approve-scripts esbuild >/dev/null 2>&1 || true )
echo "Video gốc: ${W}x${H}, ${FN}/${FD} fps, ${DUR}s"
python3 -I "$SKILL/scripts/check-source.py" "$P" || echo "⚠ kiểm nguồn chưa đạt: xem checks/source-media.json trước khi làm tiếp"
pv_mo B6 "$P"   # quy trình dựng video tự quay (mã B6); dự án nào cũng có phiếu việc (quy trình phiếu việc, mã A10)
echo "$P"
