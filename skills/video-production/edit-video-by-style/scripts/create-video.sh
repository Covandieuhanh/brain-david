#!/bin/zsh
# LỆNH TẠO DỰ ÁN CHUNG cho mọi loại video (khuôn dựng duy nhất, David duyệt 30/11/2026):
#   create-video.sh <tên ngắn> <nguồn> [audio]
# Mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất (assets/remotion-template)
# có đủ kho hiệu ứng. Mọi loại video do bộ não dựng chỉ khác nhau ở tham số:
#   - nguồn có hình người nói hay chỉ có tiếng: tệp không có hình, hoặc tham số thứ ba là "audio" → sân khấu podcast (create-podcast.sh)
#   - số đoạn ghép nhiều hay ít: <nguồn> là MỘT tệp video, hoặc tệp danh sách đoạn .tsv (mỗi dòng: <tệp>\t<giây vào>\t<giây ra>[\tmute][\tx<tốc độ>])
#     → các đoạn được chuẩn về cùng khung, 30 hình/giây, tiếng 48 kHz, mờ tiếng 15/30 ms ở mỗi mối, rồi nối thành media/source-video.mp4
#     (mute: giữ hình, tắt tiếng — cảnh câm của đoạn mở đầu vlog; x1.6: tua đoạn đi đường; x0.4 kèm mute: phát chậm khoảnh khắc cảm xúc)
#   - khung dọc hay ngang: khung theo nguồn; đổi khung bằng bước đổi khung của quy trình (analyze-reframe.sh, reframe-plan.py)
#   - thời lượng dài hay ngắn: hồ sơ tham số tự đọc từ thời lượng (progress-bar.js: SHORT, SHORT_VERTICAL)
# Tên ngắn quyết định chỗ lưu (storage-location.sh): "highlight-<tập>-<mã>" thành clip nổi bật, "vlog-<tên>" thành vlog, tên khác thành bản dài.
# Clip nổi bật: <nguồn> là cuts/<mã>.mp4 do cut-highlights.py cắt (đã cắt cứng, rút lặng); sau đó chạy apply-highlights.py để có nhạc theo tông.
set -e
[ -d /opt/homebrew/bin ] && export PATH=/opt/homebrew/bin:$PATH
SCRIPT_DIR=${0:A:h}
NAME="${1:?Thiếu tên ngắn của dự án.}"; SOURCE="${2:?Thiếu nguồn (tệp video, tệp âm thanh hoặc danh sách đoạn .tsv).}"; SOURCE_KIND=${3:-}
SOURCE=${SOURCE:A}

if [[ ${SOURCE:e:l} == tsv ]]; then
  TEMPORARY_DIR=$(mktemp -d "${TMPDIR:-/tmp}/create-video.XXXXXX"); trap 'rm -rf "$TEMPORARY_DIR"' EXIT
  python3 -I - "$SOURCE" "$TEMPORARY_DIR" <<'PY'
import os, subprocess, sys
segment_list, temporary_dir = sys.argv[1], sys.argv[2]
rows = [line.rstrip("\n").split("\t") for line in open(segment_list, encoding="utf-8") if line.strip() and not line.startswith("#")]
list_dir = os.path.dirname(segment_list)
def probe_frame_size(video_path):
    values = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height:stream_side_data=rotation", "-of", "default=nw=1:nk=1", video_path], text=True).split()
    width, height = int(values[0]), int(values[1])
    return (height, width) if len(values) > 2 and values[2].lstrip("-") in ("90", "270") else (width, height)
FRAME_WIDTH, FRAME_HEIGHT = probe_frame_size(os.path.join(list_dir, rows[0][0]))   # khung theo đoạn đầu; đoạn khác khung thì thu vào giữa, viền đen
segments = []
for i, row in enumerate(rows):
    video_path = os.path.join(list_dir, row[0]); start, end = float(row[1]), float(row[2]); options = [option.strip() for option in row[3:]]
    mute = "mute" in options
    speed = next((float(option[1:]) for option in options if option.startswith("x")), 1.0)
    duration = end - start; output_duration = duration / speed; output_path = os.path.join(temporary_dir, f"segment-{i:03d}.mp4")
    tempo_filters, remaining_speed = [], speed
    while remaining_speed > 2.0: tempo_filters.append("atempo=2.0"); remaining_speed /= 2.0
    while remaining_speed < 0.5: tempo_filters.append("atempo=0.5"); remaining_speed /= 0.5
    if abs(remaining_speed - 1.0) > 1e-6: tempo_filters.append(f"atempo={remaining_speed:.4f}")
    audio_filter = ",".join(tempo_filters + [f"afade=t=in:d=0.015,afade=t=out:st={max(0, output_duration - 0.03):.3f}:d=0.03,aresample=48000,aformat=channel_layouts=stereo"])
    command = ["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-t", f"{duration:.3f}", "-i", video_path]
    if mute: command += ["-f", "lavfi", "-t", f"{output_duration:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
    command += ["-vf", f"setpts=PTS/{speed},scale={FRAME_WIDTH}:{FRAME_HEIGHT}:force_original_aspect_ratio=decrease,pad={FRAME_WIDTH}:{FRAME_HEIGHT}:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1",
            "-map", "0:v:0", "-map", "1:a:0" if mute else "0:a:0?"]
    if not mute: command += ["-af", audio_filter]
    command += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", output_path]
    subprocess.run(command, check=True); segments.append(output_path)
open(os.path.join(temporary_dir, "list.txt"), "w").write("".join(f"file '{segment}'\n" for segment in segments))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(temporary_dir, "list.txt"), "-c", "copy",
                os.path.join(temporary_dir, "source-video.mp4")], check=True)
print(f"Đã nối {len(segments)} đoạn thành một nguồn {FRAME_WIDTH}x{FRAME_HEIGHT}")
PY
  SOURCE=$TEMPORARY_DIR/source-video.mp4; export SKIP_SOURCE=1
fi

HAS_VIDEO=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_type -of csv=p=0 "$SOURCE" | head -1)
if [[ $SOURCE_KIND == audio || -z $HAS_VIDEO ]]; then
  exec zsh "$SCRIPT_DIR/../../edit-podcast/scripts/create-podcast.sh" "$SOURCE" "$NAME"
fi
[[ $NAME == highlight-* ]] && export SKIP_SOURCE=1   # clip nổi bật: nguồn là đoạn đã cắt, video gốc đã nằm ở source/ của tập
zsh "$SCRIPT_DIR/create-project.sh" "$SOURCE" "" "$NAME"   # không exec: còn xoá thư mục tạm của các đoạn nối
