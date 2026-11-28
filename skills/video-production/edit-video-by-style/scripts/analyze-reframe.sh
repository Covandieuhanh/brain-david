#!/bin/zsh
# Gốc ngang → xuất dọc, bước 1: analyze-reframe.sh <dự án>
# Dò mặt (detect-faces.sh: Vision trên Mac) 4 khung/giây trên bản sạch source-video.mp4, gom thành từng người (A, B… từ trái sang),
# đoán người đang nói theo từng câu (miệng cử động nhiều nhất) → checks/reframe/plan.json + plan.md,
# subject-track.jpg (khung có ô màu từng người), camera-shots.jpg (khung dọc dự kiến của từng shot).
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL=${0:A:h:h}
P=${1:?thiếu thư mục dự án}
O="$P/checks/reframe"; rm -rf "${O:?}/f"; mkdir -p "$O/f"
V=( "$P"/media/source-video-horizontal.*(N) "$P"/media/source-video.mp4(N) ); V=$V[1]
# Bộ dò mặt: biên dịch một lần (~2 phút lần đầu), dùng lại cho mọi dự án
BIN="$SKILL/scripts/detect-faces.sh"   # Vision trên Mac, YuNet + MediaPipe ở máy khác (cùng định dạng)
ffmpeg -v error -y -i "$V" -vf "fps=4,scale=640:-2" -q:v 4 "$O/f/f_%05d.jpg"
zsh "$BIN" "$O/f" "$O/faces.json"
# Lời nói theo câu (mốc của bản sạch) để gán người nói
[ -f "$P/checks/source/transcript.srt" ] && [ "$P/checks/source/transcript.srt" -nt "$V" ] || zsh "$SKILL/scripts/analyze-video.sh" "$V" "$P/checks/source"
python3 -I "$SKILL/scripts/reframe-plan.py" "$P" suggest
