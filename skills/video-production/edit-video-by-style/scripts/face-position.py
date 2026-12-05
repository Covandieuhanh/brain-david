#!/usr/bin/env python3
"""Đặt lớp phủ (hook, tên, chữ to, thẻ) tránh mặt người nói: face-position.py <dự án>
Đọc checks/faces/faces.json (face-position.sh) + motion/src/scenes.js → motion/src/position.js + checks/faces/placement.md.
Mỗi cảnh không toàn màn hình: lấy vùng mặt người nói trong suốt cảnh (đầu + cổ = vùng CẤM che; thân = vùng nên tránh),
thử mọi vị trí dọc của dải lớp phủ trong vùng an toàn (trên dải phụ đề), cỡ 78% → 68% → 60% → 55%; chọn vị trí không chạm vùng cấm,
ít che thân nhất, gần chỗ mặc định (đáy) nhất.
TỰ CHUYỂN TOÀN MÀN HÌNH (David chốt 2026-11-04): không vị trí/cỡ nào tránh được MẶT + ĐẦU + VAI + NGỰC (thân trên) → cảnh thành
toàn màn hình (`full: true` trong position.js, Place vẽ nền + phóng nội dung ra giữa), dài tối đa FULL_MAX s (`end`) để mặt
tỷ lệ người / đồ hoạ tự cân theo nội dung (07/11/2026). Đặt tay `place: {full: false}` trong cảnh để giữ lớp phủ.
Cảnh có `place` trong scenes.js (đặt tay) thì giữ nguyên, script không ghi đè."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile   # tham số: video-production/profile

project_dir = os.path.expanduser(sys.argv[1])
SOURCE_DIR = os.path.join(project_dir, "motion/src")
read_source = lambda file_name: open(os.path.join(SOURCE_DIR, file_name)).read()

projects_text = read_source("projects.js")
FRAME_WIDTH = int(re.search(r"width: (\d+)", projects_text).group(1)); FRAME_HEIGHT = int(re.search(r"height: (\d+)", projects_text).group(1))
FPS = int(re.search(r"fpsNumerator: (\d+)", projects_text).group(1)) / int(re.search(r"fpsDenominator: (\d+)", projects_text).group(1))
if FRAME_WIDTH > FRAME_HEIGHT:
    print("Khung ngang: lớp phủ đã đặt theo vùng an toàn ngang — script này cho khung dọc")
    sys.exit(0)
output_match = re.search(r"^export default \{layout: '(\w+)'", read_source("output.js"), re.M) if os.path.exists(os.path.join(SOURCE_DIR, "output.js")) else None
if output_match and output_match.group(1) == "pillar":
    print("Khung ngang pillar: lớp phủ nằm ở cột trái, không đè lên video — không cần đặt tránh mặt")
    sys.exit(0)

theme_text = read_source("theme.js")
overlay_top = int(re.search(r"overlayTop: (\d+)\}", theme_text).group(1))
SAFE_LEFT, SAFE_RIGHT, SAFE_TOP, SAFE_BOTTOM = 70, 180, 210, FRAME_HEIGHT - 500          # = SAFE trong theme.js (khung dọc)
# Lớp phủ không lên trên dấu góc ● DAVID (khung dọc 228–292 px, brand-identity.js brand) — lỗi 27/11/2026: chữ động đè dấu góc
OVERLAY_MIN_TOP = 228 + 64 + 16
layout_text = read_source("layout.js")
OVERLAY_SCALE = float(re.search(r"OVERLAY_SCALE = ([\d.]+)", layout_text).group(1))
FULLSCREEN_TYPES = set(re.findall(r"'(\w+)'", re.search(r"export const FULL = .*", layout_text).group(0)))   # cả nhánh điều kiện ('card' = thẻ toàn cảnh)
if re.search(r"podcast: true", projects_text): FULLSCREEN_TYPES.discard('card'); FULLSCREEN_TYPES.discard('callToAction')
HAS_HIGHLIGHT_BAR = os.path.exists(os.path.join(project_dir, "motion/src/highlights.js")) and not re.search(r"export default null", read_source("highlights.js")) \
     and not re.search(r'"bar": false', read_source("highlights.js"))   # thanh tập gốc tắt (mặc định 2026-11-04) → không đẩy phụ đề
CAPTION_HEIGHT = (140 + (40 if HAS_HIGHLIGHT_BAR and not re.search(r"podcast: true", projects_text) else 0)) if re.search(r"start:", read_source("captions.js")) else 0   # = layout.js
BAND_HEIGHT, SAFE_WIDTH = SAFE_BOTTOM - overlay_top, FRAME_WIDTH - SAFE_LEFT - SAFE_RIGHT
OVERLAY_BOTTOM = SAFE_BOTTOM - CAPTION_HEIGHT

frames = json.load(open(os.path.join(project_dir, "checks/faces/faces.json")))
STEP = 0.5                                                             # face-position.sh dò 2 khung/giây
FULLSCREEN_MAX_SECONDS = brand_profile.get(brand_profile.load('talking-video'), 'full_screen_max_seconds') or float('inf')   # không trần cứng (2026-11-07)    # cảnh tự chuyển toàn màn hình dài tối đa (giây) — hồ sơ

def percentile(values, quantile):
    values = sorted(values); return values[min(len(values) - 1, max(0, int(round(quantile * (len(values) - 1)))))]

def zones(start, end):
    """Vùng cấm (đầu + cổ) và vùng nên tránh (thân) trong [start, end] giây, toạ độ px khung xuất."""
    boxes, frame_count = [], 0
    for i in range(int(start / STEP), min(len(frames), int(end / STEP) + 1)):
        frame_count += 1
        frame_faces = frames[i]
        if not frame_faces: continue
        largest = max(face["width"] for face in frame_faces)
        boxes += [face for face in frame_faces if face["width"] >= 0.5 * largest]
    if not frame_count or len(boxes) < 0.2 * frame_count: return None, None
    hard = (percentile([(face["x"] - 0.25 * face["width"]) * FRAME_WIDTH for face in boxes], .05), percentile([(face["y"] - 0.4 * face["height"]) * FRAME_HEIGHT for face in boxes], .05),
            percentile([(face["x"] + 1.25 * face["width"]) * FRAME_WIDTH for face in boxes], .95), percentile([(face["y"] + 1.06 * face["height"]) * FRAME_HEIGHT for face in boxes], .93))
    # Đáy khung mặt của Vision ≈ cằm → chừa 0,06 mặt; phân vị 93% (selfie vừa đi vừa quay: đầu nhún lên xuống liên tục)
    soft = (percentile([(face["x"] - 0.9 * face["width"]) * FRAME_WIDTH for face in boxes], .05), hard[3],
            percentile([(face["x"] + 1.9 * face["width"]) * FRAME_WIDTH for face in boxes], .95), min(FRAME_HEIGHT, percentile([(face["y"] + 4 * face["height"]) * FRAME_HEIGHT for face in boxes], .95)))
    # THÂN TRÊN (vai + ngực): bề ngang vai ≈ 2,8 mặt, xuống tới cằm + 1 mặt — cùng đầu/cổ là vùng CẤM che (David chốt 2026-11-04)
    upper = (soft[0], hard[1], soft[2], min(FRAME_HEIGHT, percentile([(face["y"] + 2.0 * face["height"]) * FRAME_HEIGHT for face in boxes], .93)))
    return upper, soft

def overlap(rectangle, zone):
    if not zone: return 0
    return max(0, min(rectangle[2], zone[2]) - max(rectangle[0], zone[0])) * max(0, min(rectangle[3], zone[3]) - max(rectangle[1], zone[1]))

def choose(hard, soft):
    """Ưu tiên 2 điểm neo cố định (đáy = ngay trên phụ đề, đỉnh = mép trên vùng an toàn) để các cảnh đứng cùng chỗ;
    cả hai chạm vùng cấm → dò khoảng giữa; vẫn không được → thu nhỏ (78% → 68% → 60%)."""
    for scale in (OVERLAY_SCALE, 0.68, 0.6, 0.55):
        height = BAND_HEIGHT * scale
        rectangle_at = lambda top: (SAFE_LEFT, top, SAFE_LEFT + SAFE_WIDTH * scale, top + height)
        default = round(OVERLAY_BOTTOM - height)
        anchors = [top for top in (default, OVERLAY_MIN_TOP) if not overlap(rectangle_at(top), hard)]
        if anchors:   # đáy thắng khi che thân ngang nhau
            return min(anchors, key=lambda top: (round(overlap(rectangle_at(top), soft) / (SAFE_WIDTH * scale * height), 2), top != default)), scale, ""
        free = [top for top in range(OVERLAY_MIN_TOP, default + 1, 10) if not overlap(rectangle_at(top), hard)]
        if free:
            return min(free, key=lambda top: (overlap(rectangle_at(top), soft), -top)), scale, ""
    return None, None, "→ TOÀN MÀN HÌNH (lớp phủ sẽ che mặt / thân trên)"

scenes = read_source("scenes.js")
body = scenes[scenes.index("export const SCENES"):]
result, rows = {}, []
for match in re.finditer(r"\{id: '([^']+)', type: '(\w+)', start: ([\d.]+), end: ([\d.]+)(.*?)(?=\n  \{id: |\n\];)", body, re.S):
    scene_id, scene_type, start, end, rest = match.group(1), match.group(2), float(match.group(3)), float(match.group(4)), match.group(5)
    if scene_type in FULLSCREEN_TYPES or scene_type in ('emphasis', 'layout', 'drawing'): continue   # 'emphasis' tự tránh mặt (emphasis.jsx + faces.js)
    hard, soft = zones(start, end)
    manual = re.search(r"\bplace: \{", rest) is not None
    if hard is None:
        top, scale, note = round(OVERLAY_BOTTOM - BAND_HEIGHT * OVERLAY_SCALE), OVERLAY_SCALE, "không thấy mặt → mặc định"
    else:
        top, scale, note = choose(hard, soft)
    if manual: note = "đặt tay trong scenes.js (giữ)"
    if top is None:
        end_time = round(min(end, start + FULLSCREEN_MAX_SECONDS), 2)
        result[scene_id] = {"full": True, "end": end_time}
        rows.append(f"| {scene_id} | {start:.1f}–{end:.1f} | {round(hard[1])}–{round(hard[3])} | toàn màn hình {start:.1f}–{end_time:.1f} | — | {note} |")
        continue
    result[scene_id] = {"top": top, "scale": scale}
    where = "đáy" if top >= OVERLAY_BOTTOM - BAND_HEIGHT * scale - 5 else ("đỉnh" if top <= OVERLAY_MIN_TOP + 5 else f"y {top}")
    face = f"{round(hard[1])}–{round(hard[3])}" if hard else "—"
    rows.append(f"| {scene_id} | {start:.1f}–{end:.1f} | {face} | {where} ({top}–{round(top + BAND_HEIGHT * scale)}) | {round(scale * 100)}% | {note} |")

open(os.path.join(SOURCE_DIR, "position.js"), "w").write(
    "// Vị trí lớp phủ từng cảnh (tránh mặt người nói) — tự sinh bởi scripts/face-position.py; đặt tay: thêm `place: {top, scale}` vào cảnh\n"
    "export default " + json.dumps(result, ensure_ascii=False, indent=1) + ";\n")
total_duration = float(re.search(r"duration: ([\d.]+)", projects_text).group(1))
fullscreen_seconds = sum(value["end"] - float(re.search(rf"id: '{key}', type: '\w+', start: ([\d.]+)", body).group(1)) for key, value in result.items() if value.get("full"))
rows.append(f"\nTự chuyển toàn màn hình: {sum(1 for value in result.values() if value.get('full'))} cảnh, {fullscreen_seconds:.1f} s"
            + (f" — cộng cảnh toàn màn hình sẵn có, tự cân tỷ lệ mặt / đồ hoạ theo nội dung ({total_duration:.0f} s)" if total_duration else ""))
placement_path = os.path.join(project_dir, "checks/faces/placement.md")
open(placement_path, "w").write("| Cảnh | Giây | Mặt (y px, cấm che) | Lớp phủ | Cỡ | Ghi chú |\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
print("\n".join(rows)); print(os.path.join(SOURCE_DIR, "position.js"))
