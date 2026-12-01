#!/bin/zsh
# Gốc ngang → xuất dọc, bước 1: analyze-reframe.sh <dự án>
# Dò mặt (detect-faces.sh: Vision trên Mac) 4 khung/giây trên bản sạch source-video.mp4, gom thành từng người (A, B… từ trái sang),
# đoán người đang nói theo từng câu (miệng cử động nhiều nhất) → checks/reframe/plan.json + plan.md,
# subject-track.jpg (khung có ô màu từng người), camera-shots.jpg (khung dọc dự kiến của từng shot).
set -e
export PATH=/opt/homebrew/bin:$PATH
SKILL_DIR=${0:A:h:h}
PROJECT_DIR="${1:?Thiếu thư mục dự án.}"
REFRAME_DIR="$PROJECT_DIR/checks/reframe"; rm -rf "${REFRAME_DIR:?}/frames"; mkdir -p "$REFRAME_DIR/frames"
VIDEO=( "$PROJECT_DIR"/media/source-video-horizontal.*(N) "$PROJECT_DIR"/media/source-video.mp4(N) ); VIDEO=$VIDEO[1]
# Bộ dò mặt: biên dịch một lần (~2 phút lần đầu), dùng lại cho mọi dự án
FACE_DETECTOR="$SKILL_DIR/scripts/detect-faces.sh"   # Vision trên Mac, YuNet + MediaPipe ở máy khác (cùng định dạng)
ffmpeg -v error -y -i "$VIDEO" -vf "fps=4,scale=640:-2" -q:v 4 "$REFRAME_DIR/frames/frame-%05d.jpg"
zsh "$FACE_DETECTOR" "$REFRAME_DIR/frames" "$REFRAME_DIR/faces.json"
# Lời nói theo câu (mốc của bản sạch) để gán người nói
[ -f "$PROJECT_DIR/checks/source/transcript.srt" ] && [ "$PROJECT_DIR/checks/source/transcript.srt" -nt "$VIDEO" ] || zsh "$SKILL_DIR/scripts/analyze-video.sh" "$VIDEO" "$PROJECT_DIR/checks/source"
python3 -I "$SKILL_DIR/scripts/reframe-plan.py" "$PROJECT_DIR" suggest
