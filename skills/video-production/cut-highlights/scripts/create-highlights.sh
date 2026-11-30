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
BASE=${0:A:h:h:h}/edit-video-by-style   # cùng bộ video-production
SRC=${1:?thiếu video dài hoặc dự án gốc}; NAME=${2:?thiếu tên ngắn}; SUB=${3:-}
source "$BASE/scripts/storage-location.sh"
if [ -d "$SRC" ] && [[ ${SRC:A} == $VIDEOS/*/*/2-full-version ]]; then T=${SRC:A:h}   # dự án gốc nằm trong một tập: clip vào cùng tập
  N2=${T:t}; N2=${N2#<->-<->-<->-}; [ "$N2" = "$NAME" ] || { echo "Tên tập lấy theo dự án gốc: $N2 (clip đặt tên highlight-$N2-<id>)"; NAME=$N2; }
else m=0; T=$(tim_tap "$NAME" "$(ma_video_goc "$SRC")") || m=$?   # "|| m=$?": tập mới (mã 1) không làm set -e dừng lệnh im lặng
  (( m == 2 )) && exit 1; (( m == 1 )) && T=$(tap_moi "$SRC" "$NAME"); fi
P=$T/3-highlights   # cùng thư mục tập với bản dài; clip sau đó đặt tên highlight-<tên tập không có ngày>-<id>
source "${0:A:h}/../../../../automation/work-ticket/shared.sh"   # phiếu việc (quy trình phiếu việc, mã A10)
# TIEP=1: chạy tiếp lần tạo bị dừng giữa chừng (chưa mở phiếu): dùng lại video đã chép và lời đã chép, không chép lại
[ -n "${TIEP:-}" ] && [ ! -f "$P/checks/work-ticket.json" ] || pv_trong "$P" || { echo "Đã có $P — chọn tên khác (làm lại từ gốc thì dùng tên mới; sửa bản cũ chỉ khi David nói \"sửa\")"; exit 1; }
mkdir -p "$P"/{checks/source,cat}
if [ -d "$SRC" ]; then
  G=${SRC:A}
  [ -f "$G/motion/src/captions.js" ] && [ -f "$G/media/source-video.mp4" ] || { echo "Không phải dự án dựng (thiếu motion/src/captions.js hoặc media/source-video.mp4)"; exit 1; }
  # Bản dài kiểu "khung chủ thể": source-video.mp4 đã có khung bo góc trên nền tối → cắt dọc lệch mặt. Có hình quay gốc
  # (media/source-video-raw.*) cùng độ dài thì lấy HÌNH từ bản thô + TIẾNG đã cân của source-video.mp4; lệch > 0,5 s (đã làm sạch/cắt) thì giữ source-video.mp4.
  THO=( "$G"/media/source-video-raw.*(N) )
  dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1" }
  if (( $#THO )) && (( $(echo "d=$(dur "$THO[1]")-$(dur "$G/media/source-video.mp4"); if (d<0) d=-d; d <= 0.5" | bc) )); then
    ffmpeg -v error -y -i "$THO[1]" -i "$G/media/source-video.mp4" -map 0:v:0 -map 1:a:0 -c copy -shortest "$P/source-media.mp4"
    echo "Hình: ${THO[1]:t} (bản thô) · tiếng: source-video.mp4"
  else
    (( $#THO )) && echo "⚠ ${THO[1]:t} lệch độ dài với source-video.mp4 (đã cắt) → dùng source-video.mp4"
    cp "$G/media/source-video.mp4" "$P/source-media.mp4"
  fi
  cp "$G/checks/source/transcript.srt" "$G/checks/source/word-timestamps.srt" "$P/checks/source/" 2>/dev/null || true
  cp "$G/motion/src/captions.js" "$P/checks/source/captions-source.js"
  cp "$G/motion/src/scenes.js" "$P/checks/source/scenes-source.js"
  grep -q "podcast: true" "$G/motion/src/projects.js" && echo podcast > "$P/type.txt" || echo self-filmed > "$P/type.txt"
  echo "$G" > "$P/checks/source/source-project.txt"
  # lời chép sẵn của dự án gốc có thể bị Whisper "ảo" → kiểm, ảo thì chép lại
  { [ -f "$P/checks/source/word-timestamps.srt" ] && python3 -I $BASE/scripts/hallucinated-transcript.py kiem "$P/checks/source/transcript.srt" >/dev/null; } \
    || zsh $BASE/scripts/analyze-video.sh "$P/source-media.mp4" "$P/checks/source"
else
  V0="$P/source-media.${SRC:e:l}"
  [ -n "${TIEP:-}" ] && [ -f "$V0" ] && [ $(wc -c < "$V0") = $(wc -c < "$SRC") ] || cp "$SRC" "$V0"
  echo unclear > "$P/type.txt"
  if [ -n "${TIEP:-}" ] && [ -s "$P/checks/source/word-timestamps.srt" ]; then echo "Dùng lại lời đã chép ở lần trước"
  else
    # Lời còn vài khoảng ảo sau khi chép lại: đoạn nổi bật chỉ chọn câu nên vẫn làm tiếp, ghi các khoảng ảo ra tệp để không chọn câu trong đó
    zsh $BASE/scripts/analyze-video.sh "$V0" "$P/checks/source" || { [ -s "$P/checks/source/word-timestamps.srt" ] || exit 1; }
  fi
  python3 -I $BASE/scripts/hallucinated-transcript.py kiem "$P/checks/source/transcript.srt" > "$P/checks/source/hallucinated-ranges.txt" 2>&1 \
    && rm -f "$P/checks/source/hallucinated-ranges.txt" \
    || echo "⚠ Lời còn khoảng ảo (không chọn câu trong các khoảng này): $P/checks/source/hallucinated-ranges.txt"
fi
if [ -n "$SUB" ]; then
  case "${SUB:e:l}" in
    vtt) ffmpeg -v error -y -i "$SUB" "$P/checks/source/youtube-captions.srt" ;;
    *) cp "$SUB" "$P/checks/source/youtube-captions.srt" ;;
  esac
fi
V=( "$P"/source-media.* ); V=$V[1]
[ -f "$P/checks/source/frame-sheet.jpg" ] || { D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
  ffmpeg -v error -y -i "$V" -map 0:v:0 -vf "fps=24/$D,scale=270:-2,tile=6x4:padding=4:color=white" -frames:v 1 "$P/checks/source/frame-sheet.jpg"; }
ffmpeg -v error -y -i "$V" -vn -ac 1 -ar 16000 "$P/checks/source/a16.wav"
ffmpeg -v error -i "$P/checks/source/a16.wav" -af "asetnsamples=800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - \
  | grep RMS | awk -F= '{printf "%.2f %s\n", (NR-1)*0.05, ($2 == "-inf" ? -99 : int($2))}' > "$P/checks/source/loudness-005s.txt"
rm -f "$P/checks/source/a16.wav"
read W H <<< $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of default=nw=1:nk=1 "$V" | tr '\n' ' ')
echo "Khung nguồn: ${W}x${H} · loại: $(cat "$P/type.txt")"
pv_mo B8 "$P"   # quy trình cắt đoạn nổi bật (mã B8)
echo "$P"
