#!/bin/zsh
# Lời nói podcast: transcribe.sh <dự án> → checks/source/transcript.srt (theo câu) + word-timestamps.srt (từng từ) + audio-16k.wav (cho split-speaker-turns.py)
# Hai lần chạy Whisper khác nhau → dùng để đối chiếu khi sửa phụ đề (câu bịa đặt kiểu "Hãy subscribe…").
set -e
export PATH=/opt/homebrew/bin:$PATH
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"; SOURCE_DIR="$PROJECT_DIR/checks/source"; mkdir -p "$SOURCE_DIR"
MODEL=~/whisper-models/ggml-large-v3-turbo.bin
ffmpeg -v error -y -i "$PROJECT_DIR/media/audio.wav" -ac 1 -ar 16000 "$SOURCE_DIR/audio-16k.wav"
whisper-cli -m $MODEL -l ${2:-vi} -f "$SOURCE_DIR/audio-16k.wav" -osrt -of "$SOURCE_DIR/transcript" -np >/dev/null 2>&1
whisper-cli -m $MODEL -l ${2:-vi} -f "$SOURCE_DIR/audio-16k.wav" -ml 1 -sow -osrt -of "$SOURCE_DIR/word-timestamps" -np >/dev/null 2>&1
echo "transcript: $(grep -c -- '-->' "$SOURCE_DIR/transcript.srt") đoạn · words: $(grep -c -- '-->' "$SOURCE_DIR/word-timestamps.srt") từ"
