#!/bin/bash
# scene-cut.sh <thư mục source của video gốc> <scene-list.txt> <thư mục ra public/scenes>
# Cắt từng đoạn: tự xoay đúng chiều, chỉ lấy luồng hình đầu (file DJI có nhiều luồng), 1920×1080, 30 khung/giây,
# màu điện ảnh chung cho mọi đoạn (học từ intro diễn giả 23/11: tối, ấm, ít màu, viền tối nhẹ) để các cảnh liền một khối.
set -euo pipefail
SOURCE_DIR="$1"; SCENE_LIST="$2"; OUTPUT_DIR="$3"; mkdir -p "$OUTPUT_DIR"
COLOR_GRADE="fps=30,eq=contrast=1.12:saturation=0.86:brightness=-0.02:gamma=0.96,colorbalance=rs=-0.02:bs=0.04:rh=0.05:gh=0.01:bh=-0.05,vignette=angle=PI/5"
grep -v '^#' "$SCENE_LIST" | while read -r id source_pattern start_seconds length frame_option; do
  [ -z "${id:-}" ] && continue
  source_file=$(compgen -G "$SOURCE_DIR/$source_pattern" | head -1) || { echo "✗ không thấy $source_pattern"; exit 1; }
  case "${frame_option:-}" in
    remove-logo) video_filter="crop=1728:972:192:60,scale=1920:1080,$COLOR_GRADE" ;;
    right-part) video_filter="crop=1280:720:640:200,scale=1920:1080:flags=lanczos,$COLOR_GRADE" ;;
    vertical) video_filter="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,$COLOR_GRADE" ;;
    vertical-trim-top) video_filter="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,crop=1080:1536:0:384,$COLOR_GRADE" ;;
    horizontal-from-vertical:*) # video quay dọc: cắt một khung ngang 16:9 vừa chỗ David xuất hiện, TOP_RATIO là mép trên của khung tính theo tỉ lệ chiều cao
             TOP_RATIO=${frame_option#horizontal-from-vertical:}; video_filter="scale=1080:-2:flags=lanczos,crop=1080:608:0:'trunc(ih*$TOP_RATIO)',scale=1920:1080:flags=lanczos,unsharp=5:5:0.5,$COLOR_GRADE" ;;
    left-part) video_filter="scale=1920:1080,crop=1600:900:0:100,scale=1920:1080:flags=lanczos,$COLOR_GRADE" ;;
    *)       video_filter="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,$COLOR_GRADE" ;;
  esac
  ffmpeg -v error -y -ss "$start_seconds" -i "$source_file" -t "$length" -map 0:v:0 -an -vf "$video_filter" -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p "$OUTPUT_DIR/$id.mp4" </dev/null
  echo "✓ $id"
done
