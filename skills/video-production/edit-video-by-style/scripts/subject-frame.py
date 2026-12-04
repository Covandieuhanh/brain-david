#!/usr/bin/env python3
"""KHUNG CHỦ THỂ (khối 04, David chốt 11/11/2026): tách đúng phần cần xem của video gốc (màn hình điện thoại, laptop, bảng, sản phẩm…)
thành một khung bo góc đặt trên nền kênh — mọi rác xung quanh (bàn, tường, sổ…) biến mất; phần khung còn lại dành cho bảng ghi chú
chạy (captions.jsx `NOTES`), phụ đề và cảnh minh hoạ. Khác "cắt khung rồi phóng" (vẫn còn rác quanh chủ thể).

  subject-frame.py <dự án> grid [giây …]   → checks/frames/grid.jpg: khung gốc có lưới 10 % (vạch dày ở 50 %) để đọc toạ độ chủ thể
  subject-frame.py <dự án> apply --dry-run <giây> → chỉ một khung checks/frames/test-frame.jpg (soát trước khi dựng ~10 phút)
  subject-frame.py <dự án> apply           → đọc checks/frames.json, dựng lại media/source-video.mp4 (bản trước: source-video-before-reframe.mp4,
                                              mỗi lần apply luôn dựng từ bản này) + ghi motion/src/frames.js (vị trí khung trên hình xuất)

checks/frames.json — toạ độ theo PIXEL video gốc; máy quay dịch thì thêm vùng theo mốc giây (mọi vùng cùng width, height):
  {"side": "left", "regions": [{"from": 0, "to": 271.8, "x": 410, "y": 60, "width": 520, "height": 960}, {"from": 271.8, "x": 380, "y": 40}]}
  side: "left" | "right" — khung chủ thể nằm phía nào (bên kia là bảng ghi chú, phụ đề, cảnh).
Chạy SAU làm sạch (bản sạch), TRƯỚC chép lại phụ đề / face-position.sh. face-position.sh đọc frames.js: "người" = khung chủ thể (không dò mặt).
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, node_env, h264_encoder_arguments

project_dir = os.path.expanduser(sys.argv[1]); MODE = sys.argv[2] if len(sys.argv) > 2 else "grid"
media_dir = os.path.join(project_dir, "media"); FRAMES_DIR = os.path.join(project_dir, "checks/frames"); os.makedirs(FRAMES_DIR, exist_ok=True)
project = load(project_dir)["project"]; FRAME_WIDTH, FRAME_HEIGHT = project["width"], project["height"]; FPS = f'{project["fpsNumerator"]}/{project["fpsDenominator"]}'
original_path = os.path.join(media_dir, "source-video-before-reframe.mp4")
source_path = original_path if os.path.exists(original_path) else os.path.join(media_dir, project["source"])
run = lambda arguments: subprocess.run(arguments, check=True, env=node_env())
duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", source_path],
                           capture_output=True, text=True, env=node_env()).stdout)

if MODE == "grid":
    stamps = [float(value) for value in sys.argv[3:]] or [duration * (i + 0.5) / 6 for i in range(6)]
    for i, stamp in enumerate(stamps):
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{stamp:.2f}", "-i", source_path, "-frames:v", "1", "-vf",
             f"drawgrid=w=iw/10:h=ih/10:t=2:c=white@0.5,drawgrid=w=iw/2:h=ih/2:t=5:c=orange@0.9,scale=640:-2", f"{FRAMES_DIR}/grid-{i}.jpg"])
    count = len(stamps); columns = min(3, count)
    inputs = sum([["-i", f"{FRAMES_DIR}/grid-{i}.jpg"] for i in range(count)], [])
    layout = "|".join(f"{'+'.join(['w0'] * (i % columns)) or '0'}_{'+'.join(['h0'] * (i // columns)) or '0'}" for i in range(count))
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", f"xstack=inputs={count}:layout={layout}:fill=black" if count > 1 else "null",
         f"{FRAMES_DIR}/grid.jpg"])
    print(f"{FRAMES_DIR}/grid.jpg  (lưới 10 %, vạch cam = giữa khung; khung gốc {FRAME_WIDTH}×{FRAME_HEIGHT}; mốc: {', '.join(f'{stamp:.1f}' for stamp in stamps)})")
    sys.exit(0)

config = json.load(open(os.path.join(project_dir, "checks/frames.json"), encoding="utf-8"))
regions = sorted(config["regions"], key=lambda region: region.get("from", 0)); crop_width, crop_height = regions[0]["width"], regions[0]["height"]
for region in regions:   # mọi vùng cùng cỡ (crop không đổi cỡ theo thời gian) — vùng khác cỡ thì giữ tâm, lấy cỡ vùng đầu
    if (region.get("width", crop_width), region.get("height", crop_height)) != (crop_width, crop_height):
        region["x"] += (region["width"] - crop_width) / 2; region["y"] += (region["height"] - crop_height) / 2
    region["x"] = max(0, min(FRAME_WIDTH - crop_width, round(region["x"]))); region["y"] = max(0, min(FRAME_HEIGHT - crop_height, round(region["y"])))
piecewise_expression = lambda key: "".join(f"if(lt(t,{next_region['from']:.3f}),{current_region[key]}," for current_region, next_region in zip(regions, regions[1:])) + str(regions[-1][key]) + ")" * (len(regions) - 1)

# Vị trí khung trên hình xuất: dưới dấu góc, trên thanh thời gian; lề trái/phải = lề an toàn 5 %
PANEL_TOP, PANEL_BOTTOM, MARGIN = round(FRAME_HEIGHT * 0.12), round(FRAME_HEIGHT * 0.95) - 44, round(FRAME_WIDTH * 0.05)   # dưới dấu góc; đáy ngay trên thanh thời gian (brand-identity.js: thanh 92–95 % H)
PANEL_HEIGHT = PANEL_BOTTOM - PANEL_TOP; PANEL_WIDTH = round(PANEL_HEIGHT * crop_width / crop_height / 2) * 2
if PANEL_WIDTH > FRAME_WIDTH * 0.56: PANEL_WIDTH = round(FRAME_WIDTH * 0.56 / 2) * 2; PANEL_HEIGHT = round(PANEL_WIDTH * crop_height / crop_width / 2) * 2   # chủ thể bè ngang (laptop, bảng)
PANEL_Y = PANEL_TOP + (PANEL_BOTTOM - PANEL_TOP - PANEL_HEIGHT) // 2
PANEL_X = MARGIN if config.get("side", "left") == "left" else FRAME_WIDTH - MARGIN - PANEL_WIDTH
CORNER_RADIUS, BORDER = 28, 4   # bo góc, viền cam

# Nền kênh: nền tối C.bg + quầng cam rất nhẹ sau khung + viền cam mảnh quanh khung (một ảnh tĩnh, nhanh)
glow_x, glow_y, glow_sigma = PANEL_X + PANEL_WIDTH / 2, PANEL_Y + PANEL_HEIGHT / 2, FRAME_WIDTH * 0.32
background_path, mask_path = f"{FRAMES_DIR}/background.png", f"{FRAMES_DIR}/mask.png"
rounded_mask = lambda width, height, radius: f"lte(hypot(max(0,abs(X-{width}/2)-({width}/2-{radius})),max(0,abs(Y-{height}/2)-({height}/2-{radius}))),{radius})"
glow = f"exp(-((X-{glow_x})*(X-{glow_x})+(Y-{glow_y})*(Y-{glow_y}))/(2*{glow_sigma}*{glow_sigma}))"
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s={FRAME_WIDTH}x{FRAME_HEIGHT}:d=1",
     "-f", "lavfi", "-i", f"color=0xD97757:s={PANEL_WIDTH + 2 * BORDER}x{PANEL_HEIGHT + 2 * BORDER}:d=1", "-filter_complex",
     f"[0:v]format=rgb24,geq=r='13+255*0.10*{glow}':g='13+122*0.10*{glow}':b='16+69*0.10*{glow}'[tinted_background];"
     f"[1:v]format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='150*{rounded_mask(PANEL_WIDTH + 2 * BORDER, PANEL_HEIGHT + 2 * BORDER, CORNER_RADIUS + BORDER)}'[v];"
     f"[tinted_background][v]overlay={PANEL_X - BORDER}:{PANEL_Y - BORDER},format=rgb24", "-frames:v", "1", background_path])
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s={PANEL_WIDTH}x{PANEL_HEIGHT}:d=1", "-vf",
     f"format=gray,geq=lum='255*{rounded_mask(PANEL_WIDTH, PANEL_HEIGHT, CORNER_RADIUS)}'", "-frames:v", "1", mask_path])

DRY_RUN = "--dry-run" in sys.argv   # --dry-run <giây>: chỉ ra checks/frames/test-frame.jpg một khung để soát vị trí (vài giây), không dựng video
if DRY_RUN:
    test_time = float(sys.argv[sys.argv.index("--dry-run") + 1]); test_region = [region for region in regions if region.get("from", 0) <= test_time][-1]
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{test_time:.2f}", "-i", source_path, "-frames:v", "1", f"{FRAMES_DIR}/source-test.png"])   # tách khung trước: ảnh tĩnh ghép ảnh tĩnh
    run(["ffmpeg", "-v", "error", "-y", "-i", background_path, "-i", mask_path, "-i", f"{FRAMES_DIR}/source-test.png", "-filter_complex",
         f"[2:v]crop={crop_width}:{crop_height}:{test_region['x']}:{test_region['y']},scale={PANEL_WIDTH}:{PANEL_HEIGHT}:flags=lanczos,format=yuva420p[cropped_subject];[1:v]format=gray[mask];[cropped_subject][mask]alphamerge[masked_subject];"
         f"[0:v][masked_subject]overlay={PANEL_X}:{PANEL_Y}", "-frames:v", "1", f"{FRAMES_DIR}/test-frame.jpg"])
    print(f"{FRAMES_DIR}/test-frame.jpg"); sys.exit(0)
if not os.path.exists(original_path): os.rename(os.path.join(media_dir, project["source"]), original_path); source_path = original_path
output_path = os.path.join(media_dir, project["source"])
if os.path.exists(output_path) and os.path.samefile(output_path, source_path): os.remove(output_path)   # cùng một file (liên kết cứng) → ffmpeg ghi đè chính nguồn (11/11/2026 mất bản sạch)
run(["ffmpeg", "-y", "-v", "error", "-stats", "-loop", "1", "-framerate", FPS, "-i", background_path, "-loop", "1", "-framerate", FPS, "-i", mask_path,
     "-i", source_path, "-filter_complex",
     f"[2:v]crop={crop_width}:{crop_height}:'{piecewise_expression('x')}':'{piecewise_expression('y')}',scale={PANEL_WIDTH}:{PANEL_HEIGHT}:flags=lanczos,format=yuva420p[cropped_subject];"
     f"[1:v]format=gray[mask];[cropped_subject][mask]alphamerge[masked_subject];[0:v][masked_subject]overlay={PANEL_X}:{PANEL_Y}:shortest=1,format=yuv420p,setsar=1[v]",
     "-map", "[v]", "-map", "2:a", "-t", f"{duration:.3f}", "-r", FPS,   # -t bắt buộc: nền + mặt nạ lặp vô hạn → không có -t thì chạy mãi (11/11/2026 ra 7 GB)
     *h264_encoder_arguments('16M'), "-c:a", "copy",
     "-movflags", "+faststart", output_path])
frame_position = {"x": PANEL_X / FRAME_WIDTH, "y": PANEL_Y / FRAME_HEIGHT, "width": PANEL_WIDTH / FRAME_WIDTH, "height": PANEL_HEIGHT / FRAME_HEIGHT, "side": config.get("side", "left")}
open(os.path.join(project_dir, "motion/src/frames.js"), "w", encoding="utf-8").write(
    "// Khung chủ thể trên hình xuất (0–1) — scripts/subject-frame.py tự ghi; null = không dùng bố cục khung chủ thể\n"
    "export default " + json.dumps(frame_position) + ";\n")
print(output_path, "· khung", frame_position)
