# Áp điểm cắt và sửa chiều hình: apply-cleanup.py <thư mục dự án>
# Đọc checks/cleanup/cut-points.json (chỉ các điểm cắt có apply=true) rồi ghi media/source-video.mp4 (bản sạch), giữ bản thô là
# source-video-raw.<đuôi tệp>, cập nhật motion/src/projects.js, ghi segments.json (mốc thô ↔ mốc sạch) và bảng vào cut-points.md.
#   orientation: danh sách gồm "180" (xoay nửa vòng), "clockwise" (xoay phải 90 độ), "counterclockwise" (xoay trái 90 độ), "mirror" (lật gương)
#   zoom: "none" (mặc định) là không phóng; "alternate" là đoạn xen kẽ phóng 1,08 lần ở mối cắt (chỉ khi David yêu cầu)
import glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import node_env, h264_encoder_arguments

PROJECT_DIR = os.path.expanduser(sys.argv[1])
MEDIA_DIR, CLEANUP_DIR = os.path.join(PROJECT_DIR, "media"), os.path.join(PROJECT_DIR, "checks", "cleanup")
ENVIRONMENT = node_env()
config = json.load(open(os.path.join(CLEANUP_DIR, "cut-points.json"), encoding="utf-8"))

raw_video = glob.glob(os.path.join(MEDIA_DIR, "source-video-raw.*"))
if raw_video:
    raw_video = raw_video[0]
else:   # lần đầu: đổi tên bản thô (macOS không phân biệt chữ hoa và chữ thường: .MP4 và .mp4 là MỘT tệp)
    source_video = glob.glob(os.path.join(MEDIA_DIR, "source-video.*"))[0]
    raw_video = os.path.join(MEDIA_DIR, "source-video-raw" + os.path.splitext(source_video)[1])
    os.rename(source_video, raw_video)

probe = lambda *arguments: subprocess.check_output(["ffprobe", "-v", "error", *arguments, raw_video], env=ENVIRONMENT).decode().strip()
DURATION = float(probe("-show_entries", "format=duration", "-of", "csv=p=0"))
# Tệp DJI có thêm dòng trống hoặc luồng phụ nên chỉ lấy dòng đầu
WIDTH, HEIGHT, FRAME_RATE = probe("-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                                  "-of", "csv=p=0").splitlines()[0].split(",")[:3]
WIDTH, HEIGHT = int(WIDTH), int(HEIGHT)
rotation = probe("-select_streams", "v:0", "-show_entries", "stream_side_data=rotation", "-of", "csv=p=0")
if re.search(r"-?(90|270)\b", rotation): WIDTH, HEIGHT = HEIGHT, WIDTH
frame_rate_numerator, frame_rate_denominator = (int(value) for value in FRAME_RATE.split("/"))
frames_per_second = frame_rate_numerator / frame_rate_denominator
snap_to_frame = lambda time: round(time * frames_per_second) / frames_per_second

# Đoạn giữ là toàn bộ video trừ các điểm cắt có apply=true (gộp chỗ chồng lấn), làm tròn về khung hình
cuts = sorted((max(0, cut["start"]), min(DURATION, cut["end"])) for cut in config["cuts"] if cut.get("apply"))
kept_segments, cursor = [], 0.0
for start, end in cuts:
    if start > cursor: kept_segments.append([cursor, start])
    cursor = max(cursor, end)
if cursor < DURATION: kept_segments.append([cursor, DURATION])
kept_segments = [[snap_to_frame(start), snap_to_frame(end)] for start, end in kept_segments if end - start >= 0.2]

ORIENTATION_FILTERS = {"180": "hflip,vflip", "clockwise": "transpose=1", "counterclockwise": "transpose=2", "mirror": "hflip"}
video_filters = [ORIENTATION_FILTERS[orientation] for orientation in config.get("orientation", [])]
if any(orientation in ("clockwise", "counterclockwise") for orientation in config.get("orientation", [])): WIDTH, HEIGHT = HEIGHT, WIDTH
# Chuẩn hoá cỡ khung: thành phần giao diện thiết kế trên 1080×1920 (dọc) hoặc 1920×1080 (ngang). Video iPhone đã cắt
# (ví dụ 770×1368) hay 720p thì phóng về khung chuẩn; tỉ lệ lệch 9:16 quá 2% thì giữ tỉ lệ, cạnh ngắn bằng 1080.
short_side, long_side = sorted((WIDTH, HEIGHT))
OUTPUT_SHORT, OUTPUT_LONG = ((1080, 1920) if abs(long_side / short_side - 16 / 9) < 0.04
                             else (1080, round(1080 * long_side / short_side / 2) * 2))
OUTPUT_WIDTH, OUTPUT_HEIGHT = (OUTPUT_SHORT, OUTPUT_LONG) if HEIGHT > WIDTH else (OUTPUT_LONG, OUTPUT_SHORT)
fit_filter = f"scale={OUTPUT_WIDTH}:{OUTPUT_HEIGHT}:flags=lanczos,setsar=1"
ZOOM_FACTOR = 1.08
zoom_filter = f"crop=trunc(iw/{ZOOM_FACTOR}/2)*2:trunc(ih/{ZOOM_FACTOR}/2)*2:(iw-ow)/2:(ih-oh)*0.35"   # neo cao để giữ mặt

filter_graph, concat_inputs = [], ""
for index, (start, end) in enumerate(kept_segments):
    segment_filters = [f"trim=start={start:.4f}:end={end:.4f}", "setpts=PTS-STARTPTS", *video_filters]
    if config.get("zoom", "none") == "alternate" and index % 2: segment_filters.append(zoom_filter)
    segment_filters.append(fit_filter)
    length = end - start
    filter_graph.append(f"[0:v]{','.join(segment_filters)}[v{index}]")
    filter_graph.append(f"[0:a]atrim=start={start:.4f}:end={end:.4f},asetpts=PTS-STARTPTS,aresample=48000,"
                        f"aformat=sample_fmts=fltp:channel_layouts=stereo,"
                        f"afade=t=in:d=0.015,afade=t=out:st={max(0, length - 0.03):.4f}:d=0.03[a{index}]")   # chống tiếng "tách" ở điểm nối
    concat_inputs += f"[v{index}][a{index}]"
filter_graph.append(f"{concat_inputs}concat=n={len(kept_segments)}:v=1:a=1[v][a]")

output_path = os.path.join(MEDIA_DIR, "source-video.mp4")
# Bản sạch mới: bỏ bản trước khi nâng khung cũ, để lift-frame.py tính và nung lại từ bản mới (quy trình phiếu việc, mã A10)
before_lift_path = os.path.join(MEDIA_DIR, "source-video-before-lift.mp4")
if os.path.exists(before_lift_path): os.remove(before_lift_path)
filter_script = os.path.join(CLEANUP_DIR, "filter.txt")
open(filter_script, "w").write(";\n".join(filter_graph))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-stats", "-i", raw_video, "-/filter_complex", filter_script,
                "-map", "[v]", "-map", "[a]", "-r", FRAME_RATE, "-fps_mode", "cfr",
                *h264_encoder_arguments('20M'), "-pix_fmt", "yuv420p",   # mã hoá phần cứng: libx264 chậm khoảng 10 lần
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", output_path], check=True, env=ENVIRONMENT)

new_duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                              output_path], env=ENVIRONMENT))
# Khoá keepOriginalFrame thuộc lược đồ dự án (review-scenes.mjs đọc, create-project.sh cùng ghi)
open(os.path.join(PROJECT_DIR, "motion", "src", "projects.js"), "w").write(
    "// Thông số video gốc (bản đã làm sạch) — apply-cleanup.py tự điền\n"
    f"export default {{fpsNumerator: {frame_rate_numerator}, fpsDenominator: {frame_rate_denominator}, width: {OUTPUT_WIDTH}, height: {OUTPUT_HEIGHT}, "
    f"duration: {new_duration:.3f}, keepOriginalFrame: true, source: 'source-video.mp4'}};\n")

# Bảng quy đổi mốc thô sang mốc sạch (dùng khi đổi điểm cắt sau khi đã có scenes.js)
segments, clean_cursor = [], 0.0
for start, end in kept_segments:
    segments.append(dict(raw_start=start, raw_end=end, clean_start=round(clean_cursor, 3))); clean_cursor += end - start
json.dump(segments, open(os.path.join(CLEANUP_DIR, "segments.json"), "w"), indent=1)
minutes_seconds = lambda seconds: f"{int(seconds // 60)}:{seconds % 60:04.1f}"
with open(os.path.join(CLEANUP_DIR, "cut-points.md"), "a", encoding="utf-8") as report:
    report.write(f"\n## Đã áp ({len(cuts)} cắt, xoay/lật: {config.get('orientation') or 'không'}, zoom: {config.get('zoom', 'none')})\n"
                 f"Thô {DURATION:.1f}s → sạch {new_duration:.1f}s (−{DURATION - new_duration:.1f}s). Mối nối trong bản sạch: "
                 + ", ".join(minutes_seconds(segment["clean_start"]) for segment in segments[1:]) + "\n")
print(f"{len(kept_segments)} đoạn · {DURATION:.1f}s → {new_duration:.1f}s · {OUTPUT_WIDTH}x{OUTPUT_HEIGHT} → {output_path}")
