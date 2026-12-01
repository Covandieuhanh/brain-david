#!/bin/zsh
# Tạo dự án cắt highlight: create-highlights.sh <video dài | thư mục dự án gốc> <tên ngắn> [phụ đề .srt/.vtt]
# → <tập>/3-highlights/ (tập tìm theo tên trong ~/Movies/videos, xem storage-location.sh; chưa có thì tạo theo mã video gốc) : source-media.mp4 + checks/source/ (transcript.srt, word-timestamps.srt, frame-sheet.jpg, frame-0X.jpg) + type.txt
#   - Tham số 1 là THƯ MỤC dự án gốc (edit-podcast / edit-video-by-style, có motion/src/captions.js):
#     lấy media/source-video.mp4 (bản không bìa — mốc khớp phụ đề; có source-video-raw.* cùng độ dài thì hình từ bản thô, tiếng bản cân), chép checks/source/{transcript,words}.srt và
#     captions.js đã sửa chính tả (checks/source/captions-source.js), scenes.js (checks/source/scenes-source.js) — không chép lời lại.
#     type.txt = podcast | self-filmed theo projects.js của dự án gốc.
#   - Tham số 1 là FILE video: chép lời bằng whisper.cpp (analyze-video.sh của skill gốc); type.txt = unclear (Claude xem
#     frame-sheet.jpg để quyết). Phụ đề YouTube (tham số 3) → checks/source/youtube-captions.srt để đối chiếu chính tả.
# Ghi thêm checks/source/loudness-005s.txt (độ lớn tiếng mỗi 0,05 s) cho check-loudness.py. Dòng cuối = đường dẫn dự án.
# Video 30–60 phút: chép lời ~6–12 phút → chạy nền.
set -e
export PATH=/opt/homebrew/bin:$PATH
STYLE_DIR=${0:A:h:h:h}/edit-video-by-style   # cùng bộ video-production
SOURCE="${1:?Thiếu video dài hoặc thư mục dự án gốc.}"; EPISODE_NAME="${2:?Thiếu tên ngắn của dự án.}"; SUBTITLE_FILE=${3:-}
source "$STYLE_DIR/scripts/storage-location.sh"
if [ -d "$SOURCE" ] && [[ ${SOURCE:A} == $VIDEOS/*/*/2-full-version ]]; then EPISODE_DIR=${SOURCE:A:h}   # dự án gốc nằm trong một tập: clip vào cùng tập
  PARENT_NAME=${EPISODE_DIR:t}; PARENT_NAME=${PARENT_NAME#<->-<->-<->-}; [ "$PARENT_NAME" = "$EPISODE_NAME" ] || { echo "Tên tập lấy theo dự án gốc: $PARENT_NAME (clip đặt tên highlight-$PARENT_NAME-<id>)"; EPISODE_NAME=$PARENT_NAME; }
else find_status=0; EPISODE_DIR=$(find_episode "$EPISODE_NAME" "$(source_video_id "$SOURCE")") || find_status=$?   # "|| find_status=$?": tập mới (mã 1) không làm set -e dừng lệnh im lặng
  (( find_status == 2 )) && exit 1; (( find_status == 1 )) && EPISODE_DIR=$(new_episode_path "$SOURCE" "$EPISODE_NAME"); fi
HIGHLIGHT_DIR=$EPISODE_DIR/3-highlights   # cùng thư mục tập với bản dài; clip sau đó đặt tên highlight-<tên tập không có ngày>-<id>
source "${0:A:h}/../../../../automation/work-ticket/shared.sh"   # phiếu việc (quy trình phiếu việc, mã A10)
# RESUME=1: chạy tiếp lần tạo bị dừng giữa chừng (chưa mở phiếu): dùng lại video đã chép và lời đã chép, không chép lại
[ -n "${RESUME:-}" ] && [ ! -f "$HIGHLIGHT_DIR/checks/work-ticket.json" ] || project_directory_is_empty "$HIGHLIGHT_DIR" || { echo "Đã có $HIGHLIGHT_DIR — chọn tên khác (làm lại từ gốc thì dùng tên mới; sửa bản cũ chỉ khi David nói \"sửa\")"; exit 1; }
mkdir -p "$HIGHLIGHT_DIR"/{checks/source,cuts}
if [ -d "$SOURCE" ]; then
  SOURCE_PROJECT=${SOURCE:A}
  [ -f "$SOURCE_PROJECT/motion/src/captions.js" ] && [ -f "$SOURCE_PROJECT/media/source-video.mp4" ] || { echo "Không phải dự án dựng (thiếu motion/src/captions.js hoặc media/source-video.mp4)"; exit 1; }
  # Bản dài kiểu "khung chủ thể": source-video.mp4 đã có khung bo góc trên nền tối → cắt dọc lệch mặt. Có hình quay gốc
  # (media/source-video-raw.*) cùng độ dài thì lấy HÌNH từ bản thô + TIẾNG đã cân của source-video.mp4; lệch > 0,5 s (đã làm sạch/cắt) thì giữ source-video.mp4.
  RAW_VIDEOS=( "$SOURCE_PROJECT"/media/source-video-raw.*(N) )
  duration_of() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1" }
  if (( $#RAW_VIDEOS )) && (( $(echo "difference=$(duration_of "$RAW_VIDEOS[1]")-$(duration_of "$SOURCE_PROJECT/media/source-video.mp4"); if (difference<0) difference=-difference; difference <= 0.5" | bc) )); then
    ffmpeg -v error -y -i "$RAW_VIDEOS[1]" -i "$SOURCE_PROJECT/media/source-video.mp4" -map 0:v:0 -map 1:a:0 -c copy -shortest "$HIGHLIGHT_DIR/source-media.mp4"
    echo "Hình: ${RAW_VIDEOS[1]:t} (bản thô) · tiếng: source-video.mp4"
  else
    (( $#RAW_VIDEOS )) && echo "⚠ ${RAW_VIDEOS[1]:t} lệch độ dài với source-video.mp4 (đã cắt) → dùng source-video.mp4"
    cp "$SOURCE_PROJECT/media/source-video.mp4" "$HIGHLIGHT_DIR/source-media.mp4"
  fi
  cp "$SOURCE_PROJECT/checks/source/transcript.srt" "$SOURCE_PROJECT/checks/source/word-timestamps.srt" "$HIGHLIGHT_DIR/checks/source/" 2>/dev/null || true
  cp "$SOURCE_PROJECT/motion/src/captions.js" "$HIGHLIGHT_DIR/checks/source/captions-source.js"
  cp "$SOURCE_PROJECT/motion/src/scenes.js" "$HIGHLIGHT_DIR/checks/source/scenes-source.js"
  grep -q "podcast: true" "$SOURCE_PROJECT/motion/src/projects.js" && echo podcast > "$HIGHLIGHT_DIR/type.txt" || echo self-filmed > "$HIGHLIGHT_DIR/type.txt"
  echo "$SOURCE_PROJECT" > "$HIGHLIGHT_DIR/checks/source/source-project.txt"
  # lời chép sẵn của dự án gốc có thể bị Whisper "ảo" → kiểm, ảo thì chép lại
  { [ -f "$HIGHLIGHT_DIR/checks/source/word-timestamps.srt" ] && python3 -I $STYLE_DIR/scripts/hallucinated-transcript.py check "$HIGHLIGHT_DIR/checks/source/transcript.srt" >/dev/null; } \
    || zsh $STYLE_DIR/scripts/analyze-video.sh "$HIGHLIGHT_DIR/source-media.mp4" "$HIGHLIGHT_DIR/checks/source"
else
  SOURCE_COPY="$HIGHLIGHT_DIR/source-media.${SOURCE:e:l}"
  [ -n "${RESUME:-}" ] && [ -f "$SOURCE_COPY" ] && [ $(wc -c < "$SOURCE_COPY") = $(wc -c < "$SOURCE") ] || cp "$SOURCE" "$SOURCE_COPY"
  echo unclear > "$HIGHLIGHT_DIR/type.txt"
  if [ -n "${RESUME:-}" ] && [ -s "$HIGHLIGHT_DIR/checks/source/word-timestamps.srt" ]; then echo "Dùng lại lời đã chép ở lần trước"
  else
    # Lời còn vài khoảng ảo sau khi chép lại: đoạn nổi bật chỉ chọn câu nên vẫn làm tiếp, ghi các khoảng ảo ra tệp để không chọn câu trong đó
    zsh $STYLE_DIR/scripts/analyze-video.sh "$SOURCE_COPY" "$HIGHLIGHT_DIR/checks/source" || { [ -s "$HIGHLIGHT_DIR/checks/source/word-timestamps.srt" ] || exit 1; }
  fi
  python3 -I $STYLE_DIR/scripts/hallucinated-transcript.py check "$HIGHLIGHT_DIR/checks/source/transcript.srt" > "$HIGHLIGHT_DIR/checks/source/hallucinated-ranges.txt" 2>&1 \
    && rm -f "$HIGHLIGHT_DIR/checks/source/hallucinated-ranges.txt" \
    || echo "⚠ Lời còn khoảng ảo (không chọn câu trong các khoảng này): $HIGHLIGHT_DIR/checks/source/hallucinated-ranges.txt"
fi
if [ -n "$SUBTITLE_FILE" ]; then
  case "${SUBTITLE_FILE:e:l}" in
    vtt) ffmpeg -v error -y -i "$SUBTITLE_FILE" "$HIGHLIGHT_DIR/checks/source/youtube-captions.srt" ;;
    *) cp "$SUBTITLE_FILE" "$HIGHLIGHT_DIR/checks/source/youtube-captions.srt" ;;
  esac
fi
SOURCE_MEDIA=( "$HIGHLIGHT_DIR"/source-media.* ); SOURCE_MEDIA=$SOURCE_MEDIA[1]
[ -f "$HIGHLIGHT_DIR/checks/source/frame-sheet.jpg" ] || { DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SOURCE_MEDIA")
  ffmpeg -v error -y -i "$SOURCE_MEDIA" -map 0:v:0 -vf "fps=24/$DURATION,scale=270:-2,tile=6x4:padding=4:color=white" -frames:v 1 "$HIGHLIGHT_DIR/checks/source/frame-sheet.jpg"; }
ffmpeg -v error -y -i "$SOURCE_MEDIA" -vn -ac 1 -ar 16000 "$HIGHLIGHT_DIR/checks/source/audio-16k.wav"
ffmpeg -v error -i "$HIGHLIGHT_DIR/checks/source/audio-16k.wav" -af "asetnsamples=800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - \
  | grep RMS | awk -F= '{printf "%.2f %s\n", (NR-1)*0.05, ($2 == "-inf" ? -99 : int($2))}' > "$HIGHLIGHT_DIR/checks/source/loudness-005s.txt"
rm -f "$HIGHLIGHT_DIR/checks/source/audio-16k.wav"
read WIDTH HEIGHT <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of default=nw=1:nk=1 "$SOURCE_MEDIA" | tr '\n' ' ')
echo "Khung nguồn: ${WIDTH}x${HEIGHT} · loại: $(cat "$HIGHLIGHT_DIR/type.txt")"
open_work_ticket B8 "$HIGHLIGHT_DIR"   # quy trình cắt đoạn nổi bật (mã B8)
echo "$HIGHLIGHT_DIR"
