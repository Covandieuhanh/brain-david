#!/usr/bin/env python3
"""TỰ CHUYỂN TOÀN MÀN HÌNH cho chế độ GHÉP (vlog, highlight người nói) — David chốt 2026-11-04: lớp chữ/hiệu ứng (pow, chips,
location, nameCard, replay, pinTitle, title trên đoạn ghép) mà che MẶT + ĐẦU + VAI + NGỰC người trong khung → thành cảnh toàn màn
hình (nền tối + nội dung phóng ra giữa), dài tối đa 4 s để người vẫn hiện nhiều. protect-overlay.py <dự án ghép>
Đọc motion/src/cut-list.js (SEGS, OVERLAYS) + layer-lift.js + checks/faces/<clip>.json (lift-frame.py dò 2 khung/giây) → motion/src/protection.js +
checks/faces/guard.md. Chỉ dùng cho dự án ghép cũ (cut-list.js, khuôn đã lưu trữ); chạy SAU lift-frame.py và sau MỖI lần sửa cut-list.js. Lớp có `keep: true`
trong OVERLAYS thì bỏ qua (giữ lớp phủ)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile   # tham số: video-production/profile
project_dir = os.path.expanduser(sys.argv[1]); motion_dir = os.path.join(project_dir, "motion")
node_code = "Promise.all([import('./src/cut-list.js'), import('./src/layer-lift.js').catch(()=>({default:{}}))]).then(([cutList,layerLift])=>console.log(JSON.stringify({segments:cutList.SEGS,overlays:cutList.OVERLAYS,lifts:layerLift.default||{}})))"
data = json.loads(subprocess.run(["node", "--input-type=module", "-e", node_code], cwd=motion_dir, capture_output=True, text=True, check=True).stdout)
FRAME_WIDTH, FRAME_HEIGHT, LOW_Y = 1080, 1920, 1254
FULLSCREEN_MAX_SECONDS = brand_profile.get(brand_profile.load('vlog-montage'), 'full_screen_max_seconds') or float('inf')   # không trần cứng (2026-11-07)   # hồ sơ
faces = {}
def face_track(clip):
    if clip not in faces:
        face = os.path.join(project_dir, "checks/faces", clip + ".json")
        faces[clip] = json.load(open(face)) if os.path.exists(face) else None
    return faces[clip]
def band(overlay):
    overlay_type = overlay["type"]; text = overlay.get("text", "") or ""
    if overlay_type == "pow":
        height = (2 if len(text) > 14 else 1) * (124 if len(text) > 12 else 150) * 1.15
        return (overlay["y"], overlay["y"] + height) if overlay.get("y") is not None else (LOW_Y - height, LOW_Y)
    if overlay_type == "chips":
        height = len(overlay.get("items", [])) * 92 + 40
        return (overlay["top"], overlay["top"] + height) if overlay.get("top") is not None else (LOW_Y - height, LOW_Y)
    if overlay_type in ("location", "nameCard", "replay"): return (LOW_Y - 230, LOW_Y)
    if overlay_type == "pinTitle": return (284, 284 + (2 if len(text) > 30 else 1) * 70 + 24)
    if overlay_type == "title" and overlay.get("over"): return (LOW_Y - 140, LOW_Y)
    return None
def faces_at(time_value):
    segment = next((item for item in data["segments"] if item["start"] <= time_value < item["start"] + item["duration"]), None)
    if not segment or segment.get("cite") or segment.get("freeze"): return []
    face_frames = face_track(segment["clip"])
    if not face_frames: return []
    source_time = segment["from"] + (time_value - segment["start"]) * segment.get("rate", 1)
    i = int(round(source_time * 2))
    if i < 0 or i >= len(face_frames): return []
    lift = data["lifts"].get(segment["id"], {}) if isinstance(data["lifts"], dict) else {}
    lift_y, lift_scale = lift.get("y", 0), lift.get("scale", 1)
    boxes = []
    for face in face_frames[i] or []:
        y0 = ((face["y"] - 0.4 * face["height"]) * FRAME_HEIGHT) * lift_scale - lift_y; y1 = ((face["y"] + 2.0 * face["height"]) * FRAME_HEIGHT) * lift_scale - lift_y   # đầu → ngực
        x0 = (face["x"] - 0.9 * face["width"]) * FRAME_WIDTH; x1 = (face["x"] + 1.9 * face["width"]) * FRAME_WIDTH
        if face["width"] > 0.08: boxes.append((x0, y0, x1, y1))
    return boxes
result, rows = {}, []
for i, overlay in enumerate(data["overlays"]):
    band_range = band(overlay)
    if not band_range or overlay.get("keep"): continue
    sample_times = [overlay["start"] + step * 0.5 for step in range(max(1, int((overlay["end"] - overlay["start"]) / 0.5)))]
    hit_count = sum(1 for time_value in sample_times if any(min(band_range[1], box[3]) > max(band_range[0], box[1]) and min(900, box[2]) > max(70, box[0]) for box in faces_at(time_value)))
    if hit_count >= max(1, 0.3 * len(sample_times)) and overlay["type"] == "pinTitle":   # tít ghim chạy suốt clip: không thành toàn màn hình → ẩn
        result[str(i)] = {"off": True}
        rows.append(f"| {i} | pinTitle | {overlay['start']:.1f}–{overlay['end']:.1f} | {hit_count}/{len(sample_times)} | → ẩn (tít ghim sẽ che đầu người nói) |")
        continue
    if hit_count >= max(1, 0.3 * len(sample_times)):
        end_time = round(min(overlay["end"], overlay["start"] + FULLSCREEN_MAX_SECONDS), 2)
        result[str(i)] = {"full": True, "end": end_time, "offsetY": round(FRAME_HEIGHT * 0.44 - (band_range[0] + band_range[1]) / 2)}
        rows.append(f"| {i} | {overlay['type']} | {overlay['start']:.1f}–{overlay['end']:.1f} | {hit_count}/{len(sample_times)} | → toàn màn hình {overlay['start']:.1f}–{end_time:.1f} |")
open(os.path.join(motion_dir, "src/protection.js"), "w").write("// Lớp phủ tự chuyển toàn màn hình (che mặt / thân trên) — protect-overlay.py sinh; khoá = số thứ tự trong OVERLAYS\nexport default " + json.dumps(result, indent=1) + ";\n")
os.makedirs(os.path.join(project_dir, "checks/faces"), exist_ok=True)
open(os.path.join(project_dir, "checks/faces/guard.md"), "w").write("| # | Lớp | Giây | Khung che người | Kết quả |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
print("\n".join(rows) or "Không lớp nào che người — giữ nguyên"); print(f"{len(result)} lớp → toàn màn hình")
