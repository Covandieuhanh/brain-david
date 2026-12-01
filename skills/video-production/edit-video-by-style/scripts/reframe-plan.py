# Gốc ngang thành bản xuất dọc: reframe-plan.py <thư mục dự án> suggest|sheet|apply
#   suggest: faces.json và transcript thành plan.json (cảnh quay theo người nói), plan.md, subject-track.jpg, camera-shots.jpg
#   sheet:   vẽ lại camera-shots.jpg sau khi Claude sửa plan.json
#   apply:   cắt khung dọc theo plan.json thành media/source-video.mp4 (dọc 1080×1920), bản ngang giữ là source-video-horizontal.mp4
# Mỗi cảnh quay (shot): target = "A"/"B"… (người, A là người bên trái nhất) hoặc "wide" (cả khung ngang đặt giữa, nền mờ;
#   dùng cho cảnh không có người hoặc nhiều thứ cần thấy cùng lúc); center_x = tâm khung từ 0 tới 1 (tuỳ chọn, ghi đè);
#   follow = khung trượt theo người.
# Khoá trong faces.json (x, y, w, h, m) do face-recognition.swift định nghĩa nên giữ nguyên.
import glob, json, os, re, shutil, statistics, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import node_env, h264_encoder_arguments

PROJECT_DIR, MODE = os.path.expanduser(sys.argv[1]), sys.argv[2]
REFRAME_DIR, MEDIA_DIR = os.path.join(PROJECT_DIR, "checks", "reframe"), os.path.join(PROJECT_DIR, "media")
FRAMES_DIR = os.path.join(REFRAME_DIR, "frames")   # thư mục khung ảnh do analyze-reframe.sh tạo
ENVIRONMENT = node_env()
SAMPLE_RATE = 4                          # số khung dò mặt mỗi giây (analyze-reframe.sh)
COLORS = ["red", "lime", "cyan", "magenta", "yellow", "orange"]
MINIMUM_SHOT = 1.2                       # cảnh ngắn hơn (tiếng "ừ", chen ngang) gộp vào cảnh trước, tránh nhảy khung liên tục

def source_video():
    candidates = glob.glob(os.path.join(MEDIA_DIR, "source-video-horizontal.*")) or [os.path.join(MEDIA_DIR, "source-video.mp4")]
    return candidates[0]

def probe(video):
    # Tệp DJI in thêm dòng chương trình nên chỉ lấy dòng đầu
    width, height, frame_rate = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,r_frame_rate", "-of", "csv=p=0", video], env=ENVIRONMENT).decode().split()[0].split(",")[:3]
    duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                                             env=ENVIRONMENT).split()[0])
    return int(width), int(height), frame_rate, duration

def read_srt(path):
    entries = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        match = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\n(.*)", block, re.S)
        if match:
            parts = [int(value) for value in match.groups()[:8]]
            entries.append(dict(start=parts[0]*3600+parts[1]*60+parts[2]+parts[3]/1000,
                                end=parts[4]*3600+parts[5]*60+parts[6]+parts[7]/1000, text=match.group(9).strip()))
    return entries

def tracks_from(frames):
    """Gom mặt qua các khung thành từng người: khớp theo tâm ngang gần nhất (người ngồi hoặc đứng tương đối yên)."""
    tracks = []
    for index, faces in enumerate(frames):
        used = set()
        for face in sorted(faces, key=lambda face: -face["width"]):
            if face["width"] < 0.04: continue                          # mặt quá nhỏ (người qua đường, ảnh treo tường)
            center_x = face["x"] + face["width"] / 2
            best = min((track for track in tracks if id(track) not in used and index - track["last"] < 8 * SAMPLE_RATE
                        and abs(track["center_x"] - center_x) < 0.09),
                       key=lambda track: abs(track["center_x"] - center_x), default=None)
            if best is None:
                best = dict(center_x=center_x, last=index, points={}); tracks.append(best)
            best["center_x"] = 0.7 * best["center_x"] + 0.3 * center_x; best["last"] = index
            best["points"][index] = face | {"center_x": center_x}
            used.add(id(best))
    tracks = [track for track in tracks if len(track["points"]) >= max(8, 0.03 * len(frames))]
    merged = []                                                    # cùng một người bị mất dấu rồi gặp lại
    for track in sorted(tracks, key=lambda track: min(track["points"])):
        median_center = statistics.median(point["center_x"] for point in track["points"].values())
        for existing in merged:
            if abs(existing["median_center_x"] - median_center) < 0.07 and not (set(existing["points"]) & set(track["points"])):
                existing["points"].update(track["points"]); break
        else:
            merged.append(dict(points=dict(track["points"]), median_center_x=median_center))
    merged.sort(key=lambda track: track["median_center_x"])
    return {chr(65 + number): track["points"] for number, track in enumerate(merged[:6])}

def suggest():
    video = source_video(); width, height, _, duration = probe(video)
    frames = json.load(open(os.path.join(REFRAME_DIR, "faces.json")))
    tracks = tracks_from(frames)
    sentences = read_srt(os.path.join(PROJECT_DIR, "checks", "source", "transcript.srt"))
    shots, previous_target = [], None
    for sentence in sentences:
        first_frame, last_frame = int(sentence["start"] * SAMPLE_RATE), int(sentence["end"] * SAMPLE_RATE) + 1
        score = {}
        for name, points in tracks.items():
            mouth_values = [points[index]["mouthOpening"] for index in range(first_frame, last_frame) if index in points]
            if len(mouth_values) >= 3:   # miệng cử động nhân với thời gian thấy mặt
                score[name] = statistics.pstdev(mouth_values) * len(mouth_values) / max(1, last_frame - first_frame)
        ranking = sorted(score.items(), key=lambda item: -item[1])
        sure = bool(ranking) and ranking[0][1] > 0.004 and (len(ranking) == 1 or ranking[0][1] > 1.3 * ranking[1][1])
        if sure: target = ranking[0][0]
        elif previous_target: target = previous_target
        elif ranking: target = ranking[0][0]
        else: target = "wide" if not tracks else max(tracks, key=lambda name: len(tracks[name]))
        if not any(index in points for points in tracks.values() for index in range(first_frame, last_frame)):
            target, sure = "wide", True   # không có mặt nào
        shots.append(dict(start=round(sentence["start"], 2), end=round(sentence["end"], 2), target=target, sure=sure,
                          text=sentence["text"][:60]))
        previous_target = target
    if not shots:
        shots = [dict(start=0, end=duration, target=max(tracks, key=lambda name: len(tracks[name])) if tracks else "wide",
                      sure=False, text="")]
    # Phủ kín thời gian: cảnh kéo tới đầu câu sau; gộp cảnh liền nhau cùng người; gộp cảnh quá ngắn vào cảnh trước
    shots[0]["start"] = 0
    for current, following in zip(shots, shots[1:]): current["end"] = following["start"]
    shots[-1]["end"] = round(duration, 2)
    combined = []
    for shot in shots:
        if combined and (shot["target"] == combined[-1]["target"] or shot["end"] - shot["start"] < MINIMUM_SHOT):
            combined[-1]["end"] = shot["end"]
            combined[-1]["sure"] &= shot["sure"] or shot["target"] == combined[-1]["target"]
        else:
            combined.append(shot)
    for shot in combined:   # người di chuyển nhiều trong cảnh thì khung trượt theo
        points = tracks.get(shot["target"], {})
        centers_x = [points[index]["center_x"] for index in range(int(shot["start"] * SAMPLE_RATE), int(shot["end"] * SAMPLE_RATE))
                     if index in points]
        shot["follow"] = len(centers_x) > 4 and statistics.pstdev(centers_x) > 0.04
    track_summary = {name: dict(center_x=round(statistics.median(point["center_x"] for point in points.values()), 3),
                                frames=len(points), color=COLORS[number])
                     for number, (name, points) in enumerate(tracks.items())}
    json.dump(dict(width=width, height=height, tracks=track_summary, shots=combined),
              open(os.path.join(REFRAME_DIR, "plan.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({name: {str(index): point["center_x"] for index, point in points.items()} for name, points in tracks.items()},
              open(os.path.join(REFRAME_DIR, "subject-track.json"), "w"))
    # subject-track.jpg: khung có nhiều người nhất, ô màu cho từng người
    busiest = max(range(len(frames)), key=lambda index: sum(index in points for points in tracks.values()))
    image = sorted(glob.glob(os.path.join(FRAMES_DIR, "*.jpg")))[busiest]
    boxes = ",".join(f"drawbox=x=iw*{points[busiest]['x']:.3f}:y=ih*{points[busiest]['y']:.3f}:w=iw*{points[busiest]['width']:.3f}:"
                     f"h=ih*{points[busiest]['height']:.3f}:c={track_summary[name]['color']}:t=5"
                     for name, points in tracks.items() if busiest in points) or "null"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", image, "-vf", boxes, "-update", "1",
                    os.path.join(REFRAME_DIR, "subject-track.jpg")], check=True, env=ENVIRONMENT)
    minutes_seconds = lambda seconds: f"{int(seconds // 60)}:{seconds % 60:04.1f}"
    table = ["Người: " + ", ".join(f"{name} = ô {summary['color']} (tâm {summary['center_x']:.2f}, thấy {summary['frames'] / SAMPLE_RATE:.0f}s)"
                                   for name, summary in track_summary.items()),
             "", "| # | Từ | Đến | Khung | Chắc | Câu đầu |", "|---|---|---|---|---|---|"]
    for number, shot in enumerate(combined, 1):
        table.append(f"| {number} | {minutes_seconds(shot['start'])} | {minutes_seconds(shot['end'])} | "
                     f"{shot['target']}{' (trượt)' if shot['follow'] else ''} | {'✓' if shot['sure'] else '?'} | {shot['text']} |")
    open(os.path.join(REFRAME_DIR, "plan.md"), "w", encoding="utf-8").write("\n".join(table) + "\n")
    print(table[0]); print(f"{len(combined)} shot · {sum(not shot['sure'] for shot in combined)} cần xem lại → {REFRAME_DIR}/plan.md")
    sheet()

def centers(plan, frames_per_second, duration):
    """Tâm khung (từ 0 tới 1) cho từng khung hình đầu ra; None nghĩa là cảnh 'wide'."""
    track_centers = {name: {int(index): center_x for index, center_x in values.items()}
                     for name, values in json.load(open(os.path.join(REFRAME_DIR, "subject-track.json"))).items()}
    frame_count = int(round(duration * frames_per_second)); output = [None] * frame_count
    for shot in plan["shots"]:
        first_frame, last_frame = int(round(shot["start"] * frames_per_second)), min(frame_count, int(round(shot["end"] * frames_per_second)))
        if shot["target"] == "wide": continue
        points = track_centers.get(shot["target"], {})
        seen = [points[index] for index in range(int(shot["start"] * SAMPLE_RATE), int(shot["end"] * SAMPLE_RATE) + 1) if index in points]
        fixed = shot.get("center_x") or (statistics.median(seen) if seen else plan["tracks"].get(shot["target"], {}).get("center_x", 0.5))
        if not shot.get("follow") or shot.get("center_x"):
            for frame in range(first_frame, last_frame): output[frame] = fixed
            continue
        # Khung trượt: nội suy, lấy trung bình trượt 1,5 giây, giữ yên khi lệch dưới 2%
        raw_centers, last_center = [], fixed
        for frame in range(first_frame, last_frame):
            sample_index = int(frame / frames_per_second * SAMPLE_RATE)
            last_center = points.get(sample_index, last_center); raw_centers.append(last_center)
        window = max(1, int(0.75 * frames_per_second)); current = raw_centers[0]
        for position in range(len(raw_centers)):
            neighbours = raw_centers[max(0, position - window): position + window + 1]
            mean = sum(neighbours) / len(neighbours)
            if abs(mean - current) > 0.02: current += (mean - current) * 0.15
            output[first_frame + position] = current
    return output

def crop_width(width, height): return min(width, round(height * 9 / 16 / 2) * 2)

def sheet():
    plan = json.load(open(os.path.join(REFRAME_DIR, "plan.json")))
    images = sorted(glob.glob(os.path.join(FRAMES_DIR, "*.jpg")))
    width, height = plan["width"], plan["height"]; crop_ratio = crop_width(width, height) / width
    temporary_dir = os.path.join(REFRAME_DIR, "sheet-temporary"); shutil.rmtree(temporary_dir, ignore_errors=True); os.makedirs(temporary_dir)
    frame_centers = centers(plan, SAMPLE_RATE, len(images) / SAMPLE_RATE)
    for number, shot in enumerate(plan["shots"][:48]):
        index = min(len(images) - 1, int((shot["start"] + shot["end"]) / 2 * SAMPLE_RATE))
        center = frame_centers[index] if index < len(frame_centers) else None
        video_filter = ("scale=320:-2" if center is None else
                        f"drawbox=x=iw*{max(0, min(1 - crop_ratio, center - crop_ratio / 2)):.3f}:y=0:w=iw*{crop_ratio:.3f}:h=ih:c=yellow:t=6,"
                        f"scale=320:-2")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", images[index], "-vf", video_filter, "-update", "1",
                        os.path.join(temporary_dir, f"shot-{number:03d}.jpg")], check=True, env=ENVIRONMENT)
    tile_count = len(os.listdir(temporary_dir)); columns = min(tile_count, 6)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-pattern_type", "glob", "-i", os.path.join(temporary_dir, "shot-*.jpg"), "-vf",
                    f"tile={columns}x{(tile_count + columns - 1) // columns}:padding=4:color=white", "-update", "1",
                    os.path.join(REFRAME_DIR, "camera-shots.jpg")], check=True, env=ENVIRONMENT)
    print(os.path.join(REFRAME_DIR, "camera-shots.jpg"), f"({tile_count} shot, khung vàng = phần giữ lại; không có khung = wide)")

def apply():
    plan = json.load(open(os.path.join(REFRAME_DIR, "plan.json")))
    video = source_video()
    if video.endswith("source-video.mp4"):                              # lần đầu: giữ bản ngang
        horizontal_video = os.path.join(MEDIA_DIR, "source-video-horizontal.mp4"); os.rename(video, horizontal_video); video = horizontal_video
    width, height, frame_rate, duration = probe(video)
    frame_rate_numerator, frame_rate_denominator = (int(value) for value in frame_rate.split("/"))
    frames_per_second = frame_rate_numerator / frame_rate_denominator
    cropped_width = crop_width(width, height)
    frame_centers = centers(plan, frames_per_second, duration)
    crop_left = lambda center: max(0, min(width - cropped_width, round(center * width - cropped_width / 2)))
    first_center = next((center for center in frame_centers if center is not None), 0.5)
    commands, last_left = [], None
    for frame, center in enumerate(frame_centers):
        if center is None: continue
        left = crop_left(center)
        if left != last_left: commands.append(f"{frame / frames_per_second:.4f} crop@reframe x {left};"); last_left = left
    open(os.path.join(REFRAME_DIR, "crop-commands.txt"), "w").write("\n".join(commands) + "\n")
    wide_ranges = [(shot["start"], shot["end"]) for shot in plan["shots"] if shot["target"] == "wide"]
    reframe_filter = (f"sendcmd=f={os.path.join(REFRAME_DIR, 'crop-commands.txt')},"
                      f"crop@reframe=w={cropped_width}:h={height}:x={crop_left(first_center)}:y=0,scale=1080:1920:flags=lanczos,setsar=1")
    if wide_ranges:
        enable_expression = "+".join(f"between(t,{start:.3f},{end:.3f})" for start, end in wide_ranges)
        filter_graph = (f"[0:v]split=3[reframe_source][background_source][foreground_source];[reframe_source]{reframe_filter}[reframed];"
                        f"[background_source]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=30,eq=brightness=-0.2[background];"
                        f"[foreground_source]scale=1080:-2:flags=lanczos[foreground];[background][foreground]overlay=0:(H-h)/2,setsar=1[wide];"
                        f"[wide][reframed]overlay=0:0:enable='not({enable_expression})'[v]")
    else:
        filter_graph = f"[0:v]{reframe_filter}[v]"
    filter_script = os.path.join(REFRAME_DIR, "filter.txt"); open(filter_script, "w").write(filter_graph)
    output_path = os.path.join(MEDIA_DIR, "source-video.mp4")
    # Bản sạch mới: bỏ bản trước khi nâng khung cũ, để lift-frame.py tính và nung lại từ bản mới (quy trình phiếu việc, mã A10)
    before_lift_path = os.path.join(MEDIA_DIR, "source-video-before-lift.mp4")
    if os.path.exists(before_lift_path): os.remove(before_lift_path)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-stats", "-i", video, "-/filter_complex", filter_script, "-map", "[v]", "-map", "0:a",
                    "-r", frame_rate, *h264_encoder_arguments('20M'), "-pix_fmt", "yuv420p", "-c:a", "copy",
                    "-movflags", "+faststart", output_path], check=True, env=ENVIRONMENT)
    open(os.path.join(PROJECT_DIR, "motion", "src", "projects.js"), "w").write(
        "// Thông số video gốc (đã cắt dọc từ bản ngang) — reframe-plan.py apply tự điền\n"
        f"export default {{fpsNumerator: {frame_rate_numerator}, fpsDenominator: {frame_rate_denominator}, width: 1080, height: 1920, "
        f"duration: {duration:.3f}, source: 'source-video.mp4'}};\n")
    print(f"{len(plan['shots'])} shot ({len(wide_ranges)} wide) · khung cắt {cropped_width}×{height} → 1080×1920 · {output_path}")

{"suggest": suggest, "sheet": sheet, "apply": apply}[MODE]()
