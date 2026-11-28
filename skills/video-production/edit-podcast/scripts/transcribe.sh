#!/bin/zsh
# Lời nói podcast: transcribe.sh <dự án> → checks/source/transcript.srt (theo câu) + word-timestamps.srt (từng từ) + audio-16k.wav (cho split-speaker-turns.py)
# Hai lần chạy Whisper khác nhau → dùng để đối chiếu khi sửa phụ đề (câu bịa đặt kiểu "Hãy subscribe…").
set -e
export PATH=/opt/homebrew/bin:$PATH
P=${1:?thiếu dự án}; O="$P/checks/source"; mkdir -p "$O"
MODEL=~/whisper-models/ggml-large-v3-turbo.bin
ffmpeg -v error -y -i "$P/media/audio.wav" -ac 1 -ar 16000 "$O/audio-16k.wav"
whisper-cli -m $MODEL -l ${2:-vi} -f "$O/audio-16k.wav" -osrt -of "$O/transcript" -np >/dev/null 2>&1
whisper-cli -m $MODEL -l ${2:-vi} -f "$O/audio-16k.wav" -ml 1 -sow -osrt -of "$O/word-timestamps" -np >/dev/null 2>&1
echo "transcript: $(grep -c -- '-->' "$O/transcript.srt") đoạn · words: $(grep -c -- '-->' "$O/word-timestamps.srt") từ"
