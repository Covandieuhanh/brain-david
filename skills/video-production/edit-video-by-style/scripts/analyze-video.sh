#!/bin/zsh
# Phân tích một video: analyze-video.sh <video> <thư mục ra> [ngôn ngữ, mặc định vi]
# Ra: transcript.srt (lời nói có mốc thời gian), word-timestamps.srt (mốc từng từ), frame-sheet.jpg (24 khung trải đều), frame-0X.jpg (8 khung lớn)
set -e
export PATH=/opt/homebrew/bin:$PATH
VIDEO="${1:?Thiếu đường dẫn video.}"; OUTPUT_DIR="${2:?Thiếu thư mục đầu ra.}"; TRANSCRIPT_LANGUAGE=${3:-vi}
MODEL=~/whisper-models/ggml-large-v3-turbo.bin
mkdir -p "$OUTPUT_DIR"
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
ffmpeg -v error -y -i "$VIDEO" -vn -ac 1 -ar 16000 "$OUTPUT_DIR/audio-16k.wav"
whisper-cli -m $MODEL -l $TRANSCRIPT_LANGUAGE -f "$OUTPUT_DIR/audio-16k.wav" -mc 0 -osrt -of "$OUTPUT_DIR/transcript" -np >/dev/null 2>&1
whisper-cli -m $MODEL -l $TRANSCRIPT_LANGUAGE -f "$OUTPUT_DIR/audio-16k.wav" -mc 0 -ml 1 -sow -osrt -of "$OUTPUT_DIR/word-timestamps" -np >/dev/null 2>&1   # mốc từng từ (phụ đề)
# Whisper lặp vô hạn ("Hãy subscribe cho kênh…" lặp cả bài): chép lại riêng đoạn ảo; còn ảo thì dừng, không chạy tiếp với lời sai
python3 -I ${0:A:h}/hallucinated-transcript.py fix "$OUTPUT_DIR/audio-16k.wav" "$OUTPUT_DIR" $TRANSCRIPT_LANGUAGE || { rm -f "$OUTPUT_DIR/audio-16k.wav"; echo "⛔ Bản lời vẫn ảo sau khi chép lại — xem $OUTPUT_DIR/transcript.srt"; exit 1; }
SAMPLE_STEP=$(python3 -c "print(max(0.5, $DURATION / 24))")
ffmpeg -v error -y -i "$VIDEO" -map 0:v:0 -vf "fps=1/$SAMPLE_STEP,scale=270:-2,tile=6x4:padding=4:color=white" -frames:v 1 "$OUTPUT_DIR/frame-sheet.jpg"
for i in 1 2 3 4 5 6 7 8; do
  frame_time=$(python3 -c "print($DURATION * ($i - 0.5) / 8)")
  ffmpeg -v error -y -ss $frame_time -i "$VIDEO" -map 0:v:0 -frames:v 1 -vf "scale='min(1080,iw)':-2" "$OUTPUT_DIR/frame-0$i.jpg"
done
rm -f "$OUTPUT_DIR/audio-16k.wav"
echo "Thời lượng ${DURATION}s · transcript: $(grep -c -- '-->' "$OUTPUT_DIR/transcript.srt") đoạn · $OUTPUT_DIR"
