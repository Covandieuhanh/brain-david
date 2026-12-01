#!/bin/zsh
# Dự án GHÉP NHIỀU CLIP: create-montage.sh <tên-ngắn> <clip1> <clip2> ... [--ref <video mẫu>] [--style-from <dự án cũ>]
# - Chuẩn hoá mỗi clip → motion/public/video-segments/c1.mp4, c2.mp4… (áp xoay iPhone, 30 fps CFR, AAC 48 kHz stereo; clip câm thì thêm tiếng lặng)
# - Phân tích từng clip vào checks/cN/: transcript.srt, word-timestamps.srt (mốc từng từ), loudness.txt (độ lớn mỗi 0,5 s),
#   frame-sheet.jpg, half.jpg (lưới khung mỗi 0,5 s, 13 khung/hàng)
# - Chép template Remotion dựng cả video, tạo hiệu ứng âm thanh + nhạc nền, cài npm
# Dòng cuối in đường dẫn dự án.
set -e
export PATH=/opt/homebrew/bin:$PATH
export NVM_DIR="$HOME/.nvm"; [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
SKILL_DIR=${0:A:h:h}
MODEL=~/whisper-models/ggml-large-v3-turbo.bin
NAME="${1:?Thiếu tên ngắn của dự án.}"; shift
CLIPS=(); REFERENCE=""; STYLE_FROM=""
while (( $# )); do
  case "$1" in
    --ref) REFERENCE=$2; shift 2;;
    --style-from) STYLE_FROM=$2; shift 2;;
    *) CLIPS+=("$1"); shift;;
  esac
done
(( ${#CLIPS} >= 1 )) || { echo "Cần ít nhất 1 clip"; exit 1; }
source "$SKILL_DIR/scripts/storage-location.sh"
# Ghép từ nhiều video gốc khác mã (không phải clip, không phải vlog): thư mục theo tên sản phẩm, ghi sources.md (shared-rules.md mục 8)
MULTIPLE_SOURCES=0
if [[ $NAME != highlight-* && $NAME != vlog-* && -z ${SOURCE_VIDEO_ID:-} ]]; then
  typeset -U SOURCE_IDS; SOURCE_IDS=(); for clip_file in "${CLIPS[@]}"; do SOURCE_IDS+=$(source_video_id "$clip_file"); done
  (( ${#SOURCE_IDS} > 1 )) && { export SOURCE_VIDEO_ID=${NAME#episode-}; MULTIPLE_SOURCES=1; }
fi
PROJECT_DIR=$(storage_path "$NAME" "${CLIPS[1]}") || exit 1   # highlight-<tên>-<id> → <tập>/3-highlights/clip-<id>; vlog-<tên> → videos/vlog/<tên>; một video gốc → videos/<mã>/<ngày>-<tên>/2-full-version
source "${0:A:h}/../../../../automation/work-ticket/shared.sh"   # phiếu việc (quy trình phiếu việc, mã A10)
project_directory_is_empty "$PROJECT_DIR" || { echo "Đã có $PROJECT_DIR — chọn tên khác (làm lại từ gốc thì dùng tên mới; sửa bản cũ chỉ khi David nói \"sửa\")"; exit 1; }
mkdir -p "${PROJECT_DIR:h}"
mkdir -p "$PROJECT_DIR"/{src,checks,references}
if (( MULTIPLE_SOURCES )); then { echo "# Video gốc của $NAME"; echo; for clip_file in "${CLIPS[@]}"; do echo "- \`$(source_video_id "$clip_file")\` · ${clip_file:t}"; done; } > "${PROJECT_DIR:h:h}/sources.md"; fi
mkdir -p "$PROJECT_DIR/added-images"; cp "$SKILL_DIR/assets/project-template/request.md" "$PROJECT_DIR/request.md"   # yêu cầu + ảnh của người dùng (layout-design/selection-guide.md bước 0b)
cp -RL "$SKILL_DIR/archive/montage-template" "$PROJECT_DIR/motion"   # -L: chép BẢN THẬT thư viện hình (src/lib — phụ đề, nhận diện, màn chốt, biểu tượng, màn kết, minh hoạ)
python3 -I "$SKILL_DIR/../modules/brand_profile.py" vlog-montage "$PROJECT_DIR/motion/src/profile.json" >/dev/null   # hồ sơ tham số (highlight: highlight-cut-list.py ghi đè)
echo 'export default {};' > "$PROJECT_DIR/motion/src/protection.js"   # lớp phủ tự chuyển toàn màn hình — protect-overlay.py ghi đè
mkdir -p "$PROJECT_DIR/motion/public/sound-effects"; cp "$SKILL_DIR/assets/sound-effects/ting.wav" "$SKILL_DIR/assets/sound-effects/transition.wav" "$PROJECT_DIR/motion/public/sound-effects/"   # ting màn chốt · vút chuyển cảnh highlight
SEGMENT_DIR="$PROJECT_DIR/motion/public/video-segments"; mkdir -p "$SEGMENT_DIR" "$PROJECT_DIR/motion/public/sound-effects"
[ -n "$REFERENCE" ] && cp "$REFERENCE" "$PROJECT_DIR/references/samples.${REFERENCE:e}"
[ -n "$STYLE_FROM" ] && echo "$STYLE_FROM" > "$PROJECT_DIR/references/style-from.txt"

: > "$PROJECT_DIR/clips.tsv"
clip_number=0
for clip_file in "${CLIPS[@]}"; do
  clip_number=$((clip_number+1)); clip_id=c$clip_number; CHECK_DIR="$PROJECT_DIR/checks/$clip_id"; mkdir -p "$CHECK_DIR"
  cp "$clip_file" "$PROJECT_DIR/src/"
  ENCODER_ARGUMENTS=(-c:v libx264 -preset fast -crf 17 -g 10 -pix_fmt yuv420p -r 30 -movflags +faststart)
  if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$clip_file" | grep -q .; then
    # Cân GIỌNG từng clip về −20 LUFS (người dùng chỉ ra 2026-11-04: vlog Haruku 3 clip −17 / −34 / −23 LUFS → nhạc lấn lời ở clip
    # nhỏ, người xem phải chỉnh âm lượng giữa các phần). Gain tuyến tính (không nén), chặn đỉnh bằng alimiter; tối đa +18 dB.
    GAIN=$(ffmpeg -nostats -i "$clip_file" -af ebur128 -f null - 2>&1 | awk '/ I: /{v=$2} END{g=-20-v; if(g>18)g=18; if(g<-10)g=-10; printf "%.1f", g}')
    ffmpeg -v error -y -i "$clip_file" -map 0:v:0 -map 0:a:0 $ENCODER_ARGUMENTS -af "volume=${GAIN}dB,alimiter=limit=0.95:level=disabled" -c:a aac -b:a 192k -ar 48000 -ac 2 "$SEGMENT_DIR/$clip_id.mp4"
  else
    ffmpeg -v error -y -i "$clip_file" -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v:0 -map 1:a -shortest $ENCODER_ARGUMENTS -c:a aac -b:a 192k "$SEGMENT_DIR/$clip_id.mp4"
  fi
  SIZE=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$SEGMENT_DIR/$clip_id.mp4")
  DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SEGMENT_DIR/$clip_id.mp4")
  printf "%s\t%s\t%s\t%.2fs\n" $clip_id "${clip_file:t}" $SIZE $DURATION >> "$PROJECT_DIR/clips.tsv"
  # Lời nói: đoạn câu + mốc từng từ. Whisper hay BỊA câu ("Hãy subscribe cho kênh…") khi không có lời → đối chiếu loudness.txt
  ffmpeg -v error -y -i "$SEGMENT_DIR/$clip_id.mp4" -vn -ac 1 -ar 16000 "$CHECK_DIR/audio.wav"
  # Quay ngoài trời (gió, bước chân, đám đông) → Whisper bịa đặt "Hãy subscribe…" cả clip. Lọc ồn + cân tiếng RIÊNG cho bản chép lời
  # (audio.wav giữ nguyên cho loudness.txt) và -mc 0 (không mang ngữ cảnh câu bịa đặt sang đoạn sau) — vlog leo núi 2026-11-03: 10/48 clip hết bịa đặt.
  ffmpeg -v error -y -i "$CHECK_DIR/audio.wav" -af "highpass=f=120,lowpass=f=6000,afftdn=nf=-25,dynaudnorm" "$CHECK_DIR/whisper-input.wav"
  # EXISTING_TRANSCRIPT_DIR=<thư mục có word-timestamps.srt + transcript.srt CỦA CHÍNH FILE NÀY> (highlight: clip c1 = video nguồn đã chép lời ở checks/source)
  # → dùng lại, không cho Whisper chép lại cả video dài cho từng clip (10/11/2026: tập 14 phút mất ~30 phút mỗi clip).
  if [[ -n "$EXISTING_TRANSCRIPT_DIR" && "$clip_id" == c1 && -s "$EXISTING_TRANSCRIPT_DIR/word-timestamps.srt" && -s "$EXISTING_TRANSCRIPT_DIR/transcript.srt" ]]; then
    cp "$EXISTING_TRANSCRIPT_DIR/word-timestamps.srt" "$CHECK_DIR/word-timestamps.srt"; cp "$EXISTING_TRANSCRIPT_DIR/transcript.srt" "$CHECK_DIR/transcript.srt"
  else
  whisper-cli -m $MODEL -l vi -f "$CHECK_DIR/whisper-input.wav" -mc 0 -osrt -of "$CHECK_DIR/transcript" -np >/dev/null 2>&1 || true
  whisper-cli -m $MODEL -l vi -f "$CHECK_DIR/whisper-input.wav" -mc 0 -ml 1 -sow -osrt -of "$CHECK_DIR/word-timestamps" -np >/dev/null 2>&1 || true
  fi
  rm -f "$CHECK_DIR/whisper-input.wav"
  ffmpeg -v error -i "$CHECK_DIR/audio.wav" -af "asetnsamples=8000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - \
    | grep RMS | awk -F= '{printf "%.1fs %d dB\n", (NR-1)*0.5, $2}' > "$CHECK_DIR/loudness.txt"
  rm -f "$CHECK_DIR/audio.wav"
  # Hình: 24 khung trải đều + lưới mỗi 0,5 s (mỗi ảnh tối đa 26 khung = 13 s)
  SHEET_STEP=$(python3 -c "print(max(0.5, $DURATION / 24))")
  ffmpeg -v error -y -i "$SEGMENT_DIR/$clip_id.mp4" -vf "fps=1/$SHEET_STEP,scale=270:-2,tile=6x4:padding=4:color=white" -frames:v 1 "$CHECK_DIR/frame-sheet.jpg"
  sheet_index=0; sheet_start=0
  while python3 -c "exit(0 if $sheet_start < $DURATION - 0.6 or $sheet_start == 0 else 1)"; do   # phần dư < 0,6 s không ra khung nào → ffmpeg lỗi, bỏ
    ffmpeg -v error -y -ss $sheet_start -t 13 -i "$SEGMENT_DIR/$clip_id.mp4" -vf "fps=2,scale=180:-2,tile=13x2:padding=2" -frames:v 1 "$CHECK_DIR/half_$(printf %02d $sheet_index).jpg"
    sheet_index=$((sheet_index+1)); sheet_start=$((sheet_start+13))
  done
done

( cd "$PROJECT_DIR/motion" && npm install --no-fund --no-audit >/dev/null 2>&1 && npm approve-scripts esbuild >/dev/null 2>&1 || true
  node build-audio.mjs >/dev/null )
echo "Clip (id · file gốc · kích thước · thời lượng):"; cat "$PROJECT_DIR/clips.tsv"
open_work_ticket MONTAGE "$PROJECT_DIR"
echo "$PROJECT_DIR"
