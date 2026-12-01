#!/bin/zsh
# Tạo dự án podcast: create-podcast.sh <file tiếng hoặc video> <tên-ngắn> [vertical|horizontal] [trim-excess]  → in đường dẫn dự án ở dòng cuối
# Lấy TIẾNG (bỏ hình), GIỮ NGUYÊN toàn bộ (David chốt 2026-11-05: video dài không cắt gì); `trim-excess` = cắt lặng đầu/cuối, chỉ cho clip
# highlight. Chép template Remotion của edit-video-by-style (có Stage),
# 30 fps. Khung theo nguồn: video ngang → NGANG 1920×1080 (thiết kế toàn khung, không chia cột); video dọc / chỉ tiếng → dọc
# 1080×1920. Tham số 3 (vertical hoặc horizontal) là khung người dùng yêu cầu khác với nguồn.
set -e
export PATH=/opt/homebrew/bin:$PATH
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
SKILL_DIR=${0:A:h:h:h}/edit-video-by-style   # cùng bộ video-production
SOURCE="${1:?Thiếu tệp nguồn.}"; NAME=${2:-$(date +%Y%m%d-%H%M)}
source "$SKILL_DIR/scripts/storage-location.sh"; PROJECT_DIR=$(storage_path "$NAME" "$SOURCE") || exit 1   # videos/<mã video gốc>/<ngày>-<tên>/2-full-version · highlight-<tên>-<id> → <tập>/3-highlights/clip-<id>
source "${0:A:h}/../../../../automation/work-ticket/shared.sh"   # phiếu việc (quy trình phiếu việc, mã A10)
project_directory_is_empty "$PROJECT_DIR" || { echo "Đã có $PROJECT_DIR — chọn tên khác (làm lại từ gốc thì dùng tên mới; sửa bản cũ chỉ khi David nói \"sửa\")"; exit 1; }
mkdir -p "${PROJECT_DIR:h}"; store_source_video "$SOURCE" "$NAME" "$PROJECT_DIR"
mkdir -p "$PROJECT_DIR"/{references,checks/source,images,media}
MEDIA_DIR="$PROJECT_DIR/media"
cp "$SOURCE" "$MEDIA_DIR/source-media.${SOURCE:e:l}"
# Chiều khung của nguồn (video có xoay thì tính theo khung hiển thị); chỉ có tiếng → dọc
read SOURCE_WIDTH SOURCE_HEIGHT ROTATION <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height:stream_side_data=rotation -of default=nw=1:nk=1 "$SOURCE" 2>/dev/null | tr '\n' ' ')
case "${ROTATION:-0}" in 90|-90|270|-270) SWAP=$SOURCE_WIDTH; SOURCE_WIDTH=$SOURCE_HEIGHT; SOURCE_HEIGHT=$SWAP;; esac
HORIZONTAL=0; [ -n "$SOURCE_WIDTH" ] && [ -n "$SOURCE_HEIGHT" ] && [ "$SOURCE_WIDTH" -gt "$SOURCE_HEIGHT" ] && HORIZONTAL=1
case "${3:-}" in horizontal) HORIZONTAL=1;; vertical) HORIZONTAL=0;; esac
FRAME_WIDTH=1080; FRAME_HEIGHT=1920; [ $HORIZONTAL = 1 ] && { FRAME_WIDTH=1920; FRAME_HEIGHT=1080; }
# Khoảng lặng thừa đầu/cuối (ngưỡng = nền ồn + 12 dB, giống bước làm sạch của skill gốc) — giữa bài giữ nguyên
ffmpeg -v error -y -i "$SOURCE" -vn -ac 2 -ar 48000 -c:a pcm_s16le "$MEDIA_DIR/full-audio.wav"
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MEDIA_DIR/full-audio.wav")
NOISE_LEVEL=$(ffmpeg -i "$MEDIA_DIR/full-audio.wav" -af "astats=metadata=1:reset=48000,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null - 2>&1 \
  | grep -o "RMS_level=-\?[0-9.]*" | cut -d= -f2 | grep -v inf | sort -n | awk '{levels[NR]=$1} END {print levels[int(NR*0.1)+1]}')
THRESHOLD=$(python3 -c "print(round(max(-60, min(-25, ${NOISE_LEVEL:--50} + 12))))")
ffmpeg -i "$MEDIA_DIR/full-audio.wav" -af "silencedetect=n=${THRESHOLD}dB:d=0.6" -f null - 2> "$PROJECT_DIR/checks/silences.txt" || true
read TRIM_START TRIM_END <<< $(python3 - "$PROJECT_DIR/checks/silences.txt" "$DURATION" <<'PY'
import re, sys
log_text = open(sys.argv[1]).read(); duration = float(sys.argv[2])
silence_starts = [float(value) for value in re.findall(r"silence_start: ([\d.]+)", log_text)]
silence_ends = [float(value) for value in re.findall(r"silence_end: ([\d.]+)", log_text)]
trim_start = max(0.0, silence_ends[0] - 0.4) if silence_starts and silence_starts[0] <= 0.05 and silence_ends else 0.0
trim_end = min(duration, silence_starts[-1] + 0.4) if silence_starts and (len(silence_ends) < len(silence_starts) or silence_ends[-1] >= duration - 0.05) else duration
print(round(trim_start, 3), round(trim_end, 3))
PY
)
if [ "${4:-}" = trim-excess ]; then
  ffmpeg -v error -y -ss $TRIM_START -to $TRIM_END -i "$MEDIA_DIR/full-audio.wav" -af "afade=t=in:d=0.03,areverse,afade=t=in:d=0.08,areverse" -c:a pcm_s16le "$MEDIA_DIR/audio.wav"
  rm -f "$MEDIA_DIR/full-audio.wav"
else
  TRIM_START=0; TRIM_END=$DURATION; mv "$MEDIA_DIR/full-audio.wav" "$MEDIA_DIR/audio.wav"
fi
ffmpeg -v error -y -i "$MEDIA_DIR/audio.wav" -c:a aac -b:a 256k "$MEDIA_DIR/audio.m4a"
AUDIO_DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MEDIA_DIR/audio.wav")
echo "Cắt thừa: đầu ${TRIM_START}s, cuối từ ${TRIM_END}s / ${DURATION}s (ngưỡng ${THRESHOLD} dB)" > "$PROJECT_DIR/checks/source-trim.txt"
cp -RL "$SKILL_DIR/assets/remotion-template" "$PROJECT_DIR/motion"   # -L: bản thật thư viện hình
python3 -I "$SKILL_DIR/../modules/brand_profile.py" podcast "$PROJECT_DIR/motion/src/profile.json" >/dev/null
mkdir -p "$PROJECT_DIR/motion/public/images"
cat > "$PROJECT_DIR/motion/src/projects.js" <<JS
// Dự án PODCAST — tự điền bởi edit-podcast/scripts/create-podcast.sh. source = sân khấu nền + tiếng (podcast-background.py)
export default {fpsNumerator: 30, fpsDenominator: 1, width: $FRAME_WIDTH, height: $FRAME_HEIGHT, duration: $AUDIO_DURATION, source: 'source-video.mp4', podcast: true};
JS
( cd "$PROJECT_DIR/motion" && npm install --no-fund --no-audit >/dev/null 2>&1 && npm approve-scripts esbuild >/dev/null 2>&1 || true )
echo "$(cat "$PROJECT_DIR/checks/source-trim.txt") · nguồn ${SOURCE_WIDTH:-chỉ tiếng}${SOURCE_HEIGHT:+×$SOURCE_HEIGHT} → xuất $([ $HORIZONTAL = 1 ] && echo 'ngang 1920×1080' || echo 'dọc 1080×1920')"
open_work_ticket B7 "$PROJECT_DIR"   # quy trình dựng podcast thành video đồ hoạ (mã B7)
echo "$PROJECT_DIR"
