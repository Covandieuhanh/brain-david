#!/bin/zsh
# Phân tích để làm sạch video gốc (chế độ 1 video): analyze-cleanup.sh <dự án> [natural]
# Ra checks/cleanup/: word-timestamps.srt (mốc từng từ), transcript.srt, loudness.txt (độ lớn mỗi 0,5 s),
#   orient.jpg (4 khung để nhận ra lộn ngược/nằm ngang/lật gương), head.jpg + tail.jpg (15 s đầu/cuối, mỗi 0,5 s),
#   rồi propose-cleanup.py → cut-points.json (đề xuất cắt) + cut-points.md (bảng để đọc).
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL_DIR=${0:A:h:h}
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"
OUTPUT_DIR="$PROJECT_DIR/checks/cleanup"; mkdir -p "$OUTPUT_DIR"
MODEL=~/whisper-models/ggml-large-v3-turbo.bin
# Luôn phân tích bản thô (lần chạy lại sau khi đã áp cắt vẫn đọc đúng file)
VIDEO=( "$PROJECT_DIR"/media/source-video-raw.*(N) "$PROJECT_DIR"/media/source-video.*(N) ); VIDEO=$VIDEO[1]
[ -z "$VIDEO" ] && { echo "Không thấy source-video trong media"; exit 1; }
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
ffmpeg -v error -y -i "$VIDEO" -vn -ac 1 -ar 16000 "$OUTPUT_DIR/audio.wav"
whisper-cli -m $MODEL -l vi -f "$OUTPUT_DIR/audio.wav" -osrt -of "$OUTPUT_DIR/transcript" -np >/dev/null 2>&1
whisper-cli -m $MODEL -l vi -f "$OUTPUT_DIR/audio.wav" -ml 1 -sow -osrt -of "$OUTPUT_DIR/word-timestamps" -np >/dev/null 2>&1
# Whisper "ảo" (cả bài lặp một câu kiểu "Hãy subscribe cho kênh…", hoặc rỗng) — gặp ở video cũ nhiều tiếng trầm (2026-11-08):
# chép lại với tiếng đã lọc (cắt trầm + cân âm động). Chỉ đổi file tiếng cho Whisper, không đổi tiếng video.
if python3 -I -c "import re,sys;lines=[line.strip() for line in open(sys.argv[1],encoding='utf-8') if line.strip() and '-->' not in line and not line.strip().isdigit()];sys.exit(0 if (not lines or max(lines.count(text) for text in set(lines))/len(lines)>0.3) else 1)" "$OUTPUT_DIR/transcript.srt"; then
  echo "Whisper chép ảo → chép lại với tiếng đã lọc"
  ffmpeg -v error -y -i "$VIDEO" -vn -af "highpass=f=120,dynaudnorm" -ac 1 -ar 16000 "$OUTPUT_DIR/audio-filtered.wav"
  whisper-cli -m $MODEL -l vi -f "$OUTPUT_DIR/audio-filtered.wav" -osrt -of "$OUTPUT_DIR/transcript" -np >/dev/null 2>&1
  whisper-cli -m $MODEL -l vi -f "$OUTPUT_DIR/audio-filtered.wav" -ml 1 -sow -osrt -of "$OUTPUT_DIR/word-timestamps" -np >/dev/null 2>&1
  rm -f "$OUTPUT_DIR/audio-filtered.wav"
fi
# Còn đoạn ảo lẻ (ví dụ 30 giây đầu) → chép lại riêng đoạn đó
python3 -I "$SKILL_DIR/scripts/hallucinated-transcript.py" fix "$OUTPUT_DIR/audio.wav" "$OUTPUT_DIR" vi || { rm -f "$OUTPUT_DIR/audio.wav"; echo "⛔ Bản lời vẫn ảo — xem $OUTPUT_DIR/transcript.srt"; exit 1; }
ffmpeg -v error -i "$OUTPUT_DIR/audio.wav" -af "asetnsamples=8000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - \
  | grep RMS | awk -F= '{printf "%.1fs %d dB\n", (NR-1)*0.5, $2}' > "$OUTPUT_DIR/loudness.txt"
# Khoảng lặng: ngưỡng = nền ồn (phân vị 10 của loudness.txt) + 12 dB, nhưng không quá điểm giữa nền ồn và lời nói
# (phân vị 90) — bản ghi ngoài trời/nhỏ tiếng có lời nói chỉ cao hơn nền khoảng 8–10 dB; lặng ít nhất 1 giây
THRESHOLD=$(awk '{print $2}' "$OUTPUT_DIR/loudness.txt" | sort -n | awk '{levels[NR]=$1} END{noise=levels[int(NR*0.1)+1]; speech=levels[int(NR*0.9)+1];
  threshold=noise+12; middle=(noise+speech)/2; if(threshold>middle)threshold=middle; if(threshold>-30)threshold=-30; print threshold}')
ffmpeg -v info -i "$OUTPUT_DIR/audio.wav" -af "silencedetect=n=${THRESHOLD}dB:d=1" -f null - 2>&1 \
  | grep -o 'silence_\(start\|end\): [0-9.]*' | awk '{printf "%s%s", $2, (NR%2?" ":"\n")}' > "$OUTPUT_DIR/silences.txt"
echo "$THRESHOLD" > "$OUTPUT_DIR/threshold.txt"
# Độ lớn mỗi 0,05 s — propose-cleanup.py dò khoảng lặng ngắn (ít nhất 0,45 giây) để cắt nhịp kiểu kênh lớn
ffmpeg -v error -i "$OUTPUT_DIR/audio.wav" -af "asetnsamples=800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - \
  | grep RMS | awk -F= '{printf "%.2f %s\n", (NR-1)*0.05, ($2 == "-inf" ? -99 : int($2))}' > "$OUTPUT_DIR/loudness-005s.txt"
rm -f "$OUTPUT_DIR/audio.wav"
# Chiều hình: 4 khung nguyên khung (ffmpeg đã áp metadata xoay) — nhìn mặt đất, chữ trên áo/biển để biết cần xoay/lật
ffmpeg -v error -y -i "$VIDEO" -vf "fps=4/$DURATION,scale=360:-2,tile=4x1:padding=6:color=white" -frames:v 1 "$OUTPUT_DIR/orient.jpg"
ffmpeg -v error -y -t 15 -i "$VIDEO" -vf "fps=2,scale=150:-2,tile=10x3:padding=2" -frames:v 1 "$OUTPUT_DIR/head.jpg"
ffmpeg -v error -y -sseof -15 -i "$VIDEO" -vf "fps=2,scale=150:-2,tile=10x3:padding=2" -frames:v 1 "$OUTPUT_DIR/tail.jpg"
python3 -I "$SKILL_DIR/scripts/propose-cleanup.py" "$PROJECT_DIR" "$DURATION" ${2:-}   # tham số 2 `natural` = không cắt lặng/tiếng đệm
