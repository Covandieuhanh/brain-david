# Xuất bản cuối MP4 (đăng được ngay): export-final.py <dự án>
# Video gốc + mọi cảnh motion (đè theo thứ tự trong scenes.js) + 5 giây nguồn ảnh (nếu có). Ra <dự án>/final-video.mp4
import hashlib, json, os, re, subprocess, sys, time, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, node_env

project_dir = os.path.expanduser(sys.argv[1])
loaded = load(project_dir); project, scenes, output = loaded["project"], loaded["scenes"], loaded["output_frame"]
media_dir = os.path.join(project_dir, "media")
# Render chưa xong (render-layers.mjs giữ khoá .rendering) hoặc thiếu lớp → dừng, không ghép thiếu (11/11/2026: mất màn kết YouTube)
lock_path = os.path.join(media_dir, ".rendering")
if os.path.exists(lock_path):
    lock_pid = open(lock_path).read().strip()
    try: os.kill(int(lock_pid), 0); sys.exit("render-layers.mjs đang chạy — chờ xong rồi ghép")
    except (OSError, ValueError): os.remove(lock_path)
# Lệnh xuất chính thức: soát cảnh ở chế độ chặn (thiếu kế hoạch, chẩn đoán, lập luận là P0). Render từng cảnh lẻ không qua cổng
# soát của render-layers.mjs, nên cổng đặt ở đây, trước khi ghép bản cuối (quy trình phiếu việc, mã A10). Mẫu podcast cũng đi qua.
# SKIP_SCENE_REVIEW=1 (chỉ khi David cho phép): vẫn xuất được để xem, nhưng dấu xuất ghi skip_scene_review nên bản này không qua cổng giao.
SKIP_SCENE_REVIEW = bool(os.environ.get("SKIP_SCENE_REVIEW"))
scene_review = subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "review-scenes.mjs"), project_dir, "--official"],
                              capture_output=True, text=True, env=node_env()) if not SKIP_SCENE_REVIEW else None
if scene_review and scene_review.returncode:
    print(scene_review.stdout[-2500:]); sys.exit("⛔ soát cảnh chưa đạt (checks/scene-review.md): sửa kế hoạch và cảnh rồi xuất lại")
missing_layers = [scene["id"] for scene in scenes if not os.path.exists(os.path.join(media_dir, scene["id"] + ".mov"))]
if missing_layers: sys.exit("thiếu lớp chưa render: " + ", ".join(missing_layers))
# Khung pillar: nền ngang ghép từ lớp hai bên và video gốc dọc. Nền chưa có hoặc cũ hơn lớp hai bên thì lệnh xuất tự dựng lại nền,
# để bước render của phiếu dựng chỉ cần render-layers.mjs rồi export-final.py (lần dựng 05/12/2026 dừng vì thiếu nền).
if output and output.get("base") == "background-horizontal.mp4":
    background_path, sides_path = os.path.join(media_dir, output["base"]), os.path.join(media_dir, "two-sides.mp4")
    if not os.path.exists(sides_path): sys.exit("⛔ khung pillar thiếu lớp hai bên: chạy node render-layers.mjs two-sides trong thư mục motion")
    if not os.path.exists(background_path) or os.path.getmtime(background_path) < os.path.getmtime(sides_path):
        subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "column-background.py"), project_dir], check=True)
FPS = f'{project["fpsNumerator"]}/{project["fpsDenominator"]}'
to_frame = lambda seconds: round(seconds * project["fpsNumerator"] / project["fpsDenominator"])
credits_path = os.path.join(media_dir, "image-credits.png")
arguments = ["ffmpeg", "-y", "-v", "error", "-stats", "-i", os.path.join(media_dir, output["base"])]   # nền: video gốc, hoặc background-horizontal.mp4 (pillar)
input_count = lambda: len([argument for argument in arguments if argument == "-i"])
# Phụ đề (nếu có) đè trên cùng, chạy từ đầu video
layers = scenes + ([{"id": "captions", "start": 0}] if os.path.exists(os.path.join(media_dir, "captions.mov")) else [])
for layer in layers: arguments += ["-i", os.path.join(media_dir, layer["id"] + ".mov")]
filters, previous_label = ["[0:v:0]setpts=PTS-STARTPTS[layered0]"], "layered0"
# KHÔNG ZOOM (13/11/2026 — David: "bỏ hiệu ứng zoom ra zoom vào, không thẩm mỹ"): props.zoom của cảnh 'emphasis' bị bỏ qua, khối dưới không chạy. Trước đây: ZOOM DỒN (David chốt 2026-11-07): phóng video gốc vào mặt người nói (faces.js, emphasis-position.py),
# vào nhanh 0,22 s, ra 0,18 s. Khung zoom canh giữa mặt, kẹp trong khung hình (cùng công thức với emphasis.jsx `zoomed`). Không áp cho pillar.
zoom_scenes = []   # không zoom (13/11/2026)
if zoom_scenes and not output.get("layout"):
    faces_path = os.path.join(project_dir, "motion/src/faces.js")
    face_positions = json.loads(re.search(r"export default (\{.*\});", open(faces_path, encoding="utf-8").read(), re.S).group(1)) if os.path.exists(faces_path) else {}
    envelope = lambda scene: f"min(1,max(0,(it-{scene['start']:.3f})/0.22))*min(1,max(0,({scene['end']:.3f}-it)/0.18))"
    zoom_expression = "1+" + "+".join(f"{float(scene['props']['zoom']) - 1:.3f}*{envelope(scene)}" for scene in zoom_scenes)
    center_x_expression = "0.5+" + "+".join(f"{face_positions.get(scene['id'], {}).get('centerX', 0.5) - 0.5:.4f}*{envelope(scene)}" for scene in zoom_scenes)
    center_y_expression = "0.5+" + "+".join(f"{face_positions.get(scene['id'], {}).get('centerY', 0.42) - 0.5:.4f}*{envelope(scene)}" for scene in zoom_scenes)
    filters.append(f"[layered0]zoompan=z='{zoom_expression}':x='max(0,min(iw-iw/zoom,({center_x_expression})*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,({center_y_expression})*ih-ih/zoom/2))'"
                   f":d=1:s={output['width']}x{output['height']}:fps={FPS}[zoomed]")
    previous_label = "zoomed"
for i, layer in enumerate(layers):
    layer_start = to_frame(layer["start"]) * project["fpsDenominator"] / project["fpsNumerator"]
    filters.append(f"[{i + 1}:v]setpts=PTS-STARTPTS+{layer_start:.6f}/TB[layer{i}];[{previous_label}][layer{i}]overlay=eof_action=pass[layered{i + 1}]")
    previous_label = f"layered{i + 1}"
# Màn chốt (callToAction): tiếng "ting" đúng lúc dấu tick nhỏ bật lên (CALL_TO_ACTION_TICK giây sau đầu cảnh — call-to-action.js)
call_to_action_paths = [os.path.join(project_dir, "motion/src/library/call-to-action.js"), os.path.join(project_dir, "motion/src/call-to-action.js")]
existing_call_to_action = next((path for path in call_to_action_paths if os.path.exists(path)), None)
TICK = float(re.search(r"CALL_TO_ACTION_TICK = ([\d.]+)", open(existing_call_to_action).read()).group(1)) if existing_call_to_action else 1.6
SOUND_EFFECTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../assets/sound-effects")
sound_effects = [(scene["start"] + TICK, "ting.wav", 0.55) for scene in scenes if scene.get("type") == "callToAction"]
# Tiếng theo cảnh (học Sang Huỳnh 07/11: tiếng sáng ngắn lúc thẻ / chữ lớn hiện, tiếng lướt nhỏ ở chỗ nối cảnh): props.soundEffects =
# [{file: 'ting' | 'transition', at: giây, volume: 0–1}] trong scenes.js. Nhẹ, ít — chỉ ở chỗ hình thật sự đổi. (Khoá lược đồ cảnh, phía JavaScript quy định.)
sound_effects += [(effect["at"], effect["file"] + ".wav", effect.get("volume", 0.3)) for scene in scenes for effect in ((scene.get("props") or {}).get("soundEffects") or [])]
# NHẬN DIỆN chung (brand.json, người dùng chốt 2026-11-04): tiếng ký hiệu kênh đúng lúc hiện tiêu đề mở đầu (cảnh hook đầu tiên;
# podcast không có hook → đầu video)
BRAND = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../asset-library/brand.json"), encoding="utf-8"))
hook_scene = next((scene for scene in scenes if scene.get("type") == "hook"), None)
# project.sting = false: bỏ tiếng ký hiệu đầu video khi lời vào ngay giây đầu (David, 2026-11-06)
if "sting: false" not in open(os.path.join(project_dir, "motion/src/projects.js"), encoding="utf-8").read():
    sound_effects.append(((hook_scene["start"] if hook_scene else 0.0), BRAND["sting"], BRAND["stingVolume"]))
# Highlight (skill cut-highlights, motion/src/highlights.js): tiếng "vút tua" ở mỗi mối nhảy đoạn — đặt giữa khoảng chuyển
# (khoảng chuyển là lặng do cut-highlights.py chèn, nên không đè lời nói)
highlights = None
highlights_path = os.path.join(project_dir, "motion/src/highlights.js")
if os.path.exists(highlights_path):
    highlights_text = open(highlights_path, encoding="utf-8").read().split("export default", 1)[1].strip().rstrip(";")
    if highlights_text != "null":
        highlights = json.loads(highlights_text)
        sound_effects += [(max(0, jump["at"] + jump["duration"] / 2 - 0.21), "transition.wav", 0.32) for jump in highlights["jumps"] if jump.get("tone") != "calm"]
        # Clip ngắn vào lời ngay giây 0 → bỏ tiếng ký hiệu, không đè những từ đầu (David chốt 2026-11-06)
        if highlights.get("music"): sound_effects = [effect for effect in sound_effects if effect[1] != BRAND["sting"]]
highlights = highlights or {}
audio_chain = "[0:a]asetpts=PTS-STARTPTS"
# Nhạc nền highlight (highlights.js → music: [{file, start, end, gain}], bài cố định của kênh ở cut-highlights/assets/music):
# mỗi bài một khoảng, chồng mờ 0,8 s ở mối, tự hạ khi có lời (sidechaincompress theo tiếng nói) — mức nền khoảng −24 dB dưới lời
MUSIC_DIR = os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../cut-highlights/assets/music")   # cùng bộ video-production
music_tracks = [track for track in highlights.get("music", []) if os.path.exists(os.path.join(MUSIC_DIR, track["file"] + ".mp3"))]
music_volume = None; compressor_threshold = None
# NHẠC THEO TUYẾN NỘI DUNG (David chốt 2026-11-05 — khối âm thanh (khối 09), hồ sơ chung `music`): project.route = joyful | heartfelt | loss | meaningful |
# knowledge → bài trong bảng. Không ghi tuyến nội dung (và không ghi project.music) → DỪNG: không còn mặc định "Upbeat Vlog" cho mọi video
# (podcast tâm sự 2026-11-05 bị gắn nhạc sôi động). project.music = '<bài>' chỉ định thủ công · '' / null = tắt nhạc.
# Mỗi tuyến có khoá tracks (danh sách bài), when (khi nào dùng) và fallback (bài tạm khi tuyến chưa có bài riêng).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile
MUSIC_PROFILE = brand_profile.load("shared").get("music", {})


def pick_music():
    if "nhac" in project:   # khoá cũ trước lượt đổi tên 01/12/2026: báo rõ thay vì bỏ qua im lặng (25/11/2026 cả 3 video nhận cùng một bài vì khoá sai)
        sys.exit("⛔ projects.js dùng khoá cũ 'nhac' — khoá ép nhạc nay là 'music' (khối 09). Đổi tên khoá rồi chạy lại.")
    if "music" in project: return project["music"] or None
    content_line = project.get("route")
    if not content_line:
        sys.exit("⛔ Thiếu project.route (tuyến nội dung → nhạc nền). Ghi vào motion/src/projects.js một trong: "
                 + ", ".join(f"{key} ({value['when']})" for key, value in MUSIC_PROFILE.get("route", {}).items()) + " — khối âm thanh (khối 09).")
    row = MUSIC_PROFILE["route"].get(content_line) or sys.exit(f"⛔ project.route = '{content_line}' không có trong bảng hồ sơ chung music.route")
    if row["tracks"]:
        # Xoay vòng bài trong tuyến (David 30/11/2026: "trước giờ tôi thấy toàn dùng có mỗi một loại nhạc nền"): mỗi dự án nhận một bài
        # cố định theo hai cấp thư mục cuối của dự án (tập/bản, ví dụ "2026-11-30-big-groups-ai/2-full-version": render lại và máy khác vẫn
        # cùng bài), các dự án khác nhau rải đều trên mọi bài của tuyến.
        available = [track for track in row["tracks"] if os.path.exists(os.path.join(MUSIC_DIR, track + ".mp3"))] or row["tracks"]
        # Ưu tiên bài dài hơn video để nhạc không lặp lại giữa chừng (bài ngắn chỉ dùng khi cả tuyến không có bài đủ dài).
        video_duration = float(project.get("duration") or 0)
        def track_duration(track):
            try: return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                              os.path.join(MUSIC_DIR, track + ".mp3")], capture_output=True, text=True).stdout)
            except ValueError: return 0
        available = [track for track in available if track_duration(track) >= video_duration + 3] or available
        project_key = "/".join(os.path.normpath(project_dir).split(os.sep)[-2:])
        return available[zlib.crc32(project_key.encode()) % len(available)]
    print(f"⚠ tuyến '{content_line}' chưa có bài riêng — tạm dùng {row['fallback']} (chờ David tải bài)"); return row["fallback"]


def measure_voice_loudness():
    loudness_log = subprocess.run(["ffmpeg", "-nostats", "-i", os.path.join(media_dir, output["base"]), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    integrated = [float(value) for value in re.findall(r"I:\s+(-?[\d.]+) LUFS", loudness_log)]
    return integrated[-1] if integrated else -20.0


background_track = None if music_tracks else pick_music()
if music_tracks:
    # Highlight: nhạc + tiếng hiệu ứng tính THEO GIỌNG như video dài (David chốt 2026-11-06). Mức cố định cũ giả định giọng −20 LUFS;
    # tệp thu nhỏ (−35 LUFS) thì nhạc ngang giọng, che lời.
    voice_loudness = measure_voice_loudness()
    music_settings = highlights.get("musicSettings") or {}   # thông số nén nhạc (apply-highlights.py, khoá theo hồ sơ main_speaker_music); "music" là danh sách bài
    music_volume = 10 ** ((voice_loudness - music_settings.get("ducking_gap_LU", MUSIC_PROFILE.get("ducking_gap_LU", BRAND["musicGapLU"])) + 15.5) / 20)
    compressor_threshold = 10 ** ((voice_loudness - MUSIC_PROFILE.get("ducking_threshold_dB", 14)) / 20)
    compressor_ratio, compressor_release = music_settings.get("ratio", MUSIC_PROFILE.get("ducking_ratio", 20)), music_settings.get("release_ms", MUSIC_PROFILE.get("ducking_release_ms", 1500))
    effect_gain = min(1.0, 10 ** ((voice_loudness + 20) / 20))
    sound_effects = [(effect_time, effect_name, effect_volume * effect_gain) for effect_time, effect_name, effect_volume in sound_effects]
if not music_tracks and background_track:
    # Video 1 người nói / podcast: nhạc kênh RẤT NHỎ — khoảng trống/mở/kết thấp hơn giọng `ducking_gap_LU`; khi đang
    # nói nén theo giọng (ngưỡng = giọng − `ducking_threshold_dB`, tỉ lệ `ducking_ratio`, nhả `ducking_release_ms`) → khoảng 30–33 LU dưới giọng (đo 2026-11-05)
    print(f"nhạc nền: {background_track} (tuyến {project.get('route', '—')})")
    track_gains = MUSIC_PROFILE.get("level", {})   # mức cân từng bài: MỘT nguồn ở hồ sơ chung music.level
    voice_loudness = measure_voice_loudness()
    music_volume = 10 ** ((voice_loudness - MUSIC_PROFILE.get("ducking_gap_LU", BRAND["musicGapLU"]) + 15.5) / 20)
    compressor_threshold = 10 ** ((voice_loudness - MUSIC_PROFILE.get("ducking_threshold_dB", 14)) / 20)
    base_duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(media_dir, output["base"])],
                                         capture_output=True, text=True).stdout)
    music_tracks = [{"file": background_track, "start": 0.0, "end": base_duration, "gain": track_gains.get(background_track, 1.0)}]
    compressor_ratio, compressor_release = MUSIC_PROFILE.get("ducking_ratio", 20), MUSIC_PROFILE.get("ducking_release_ms", 1500)
    if voice_loudness < -50:
        # Vlog ghép cảnh câm (không có lời nói): nhạc là tiếng chính, giữ mức cân của bài (khoảng −15 LUFS), không nén theo giọng
        print("nguồn không có lời nói → nhạc nền là tiếng chính, không nén theo giọng")
        music_volume, compressor_threshold = 1.0, 1.0


def intro_boost():
    # Intro riêng của video (khối 06): project.intro = {start, end} giây trên video đã ghép → nhạc tăng khoảng 10 dB trong cửa sổ, vào ra mềm.
    intro = project.get("intro") or {}
    if not intro: return "anull"
    intro_start, intro_end = float(intro["start"]), float(intro["end"]); boost = 10 ** (MUSIC_PROFILE.get("intro_boost_dB", 10) / 20) - 1
    print(f"intro riêng: {intro_start:.2f}–{intro_end:.2f} s, nhạc +{MUSIC_PROFILE.get('intro_boost_dB', 10)} dB")
    return f"volume=eval=frame:volume='1+{boost:.4f}*max(0,min(1,min((t-{intro_start - 0.3:.3f})/0.3,({intro_end + 0.5:.3f}-t)/0.5)))'"


music_runs_to_end = False
if music_tracks:
    CROSSFADE = 0.8
    # Chữ chính: nhạc chạy liền qua khoảng lặng cuối và màn hình cuối, không tắt dần ở cuối phần lời
    music_runs_to_end = bool(highlights.get("speechAsGraphic") and highlights.get("music"))
    if music_runs_to_end:
        music_tracks[-1]["end"] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(media_dir, output["base"])],
                                                       capture_output=True, text=True).stdout)
    for j, track in enumerate(music_tracks):
        input_index = input_count()
        arguments += ["-stream_loop", "-1", "-i", os.path.join(MUSIC_DIR, track["file"] + ".mp3")]
        track_start = max(0.0, track["start"] - CROSSFADE); track_length = track["end"] + CROSSFADE - track_start; delay_ms = round(track_start * 1000)
        fade_in = f",afade=t=in:d={2 * CROSSFADE if track['start'] > 0 else 0.6}"; fade_out = "" if music_runs_to_end else f",afade=t=out:st={track_length - 2 * CROSSFADE:.3f}:d={2 * CROSSFADE}"
        filters.append(f"[{input_index}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,atrim=0:{track_length:.3f},asetpts=PTS-STARTPTS"
                       f"{fade_in}{fade_out},volume={(music_volume if music_volume is not None else 0.16) * track.get('gain', 1):.4f},adelay={delay_ms}|{delay_ms}[music{j}]")
    music_labels = "".join(f"[music{j}]" for j in range(len(music_tracks)))
    sidechain = (f"sidechaincompress=threshold={compressor_threshold:.5f}:ratio={compressor_ratio}:attack=20:release={compressor_release}" if compressor_threshold
                 else "sidechaincompress=threshold=0.03:ratio=6:attack=30:release=450")
    filters.append(f"{audio_chain},aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,asplit=2[speech_main][speech_key];"
                   f"{music_labels}amix=inputs={len(music_tracks)}:duration=longest:normalize=0[music_mixed];"
                   f"[music_mixed][speech_key]{sidechain}[music_ducked_raw];[music_ducked_raw]{intro_boost()}[music_ducked];"
                   f"[speech_main][music_ducked]amix=inputs=2:duration=first:normalize=0[speech_with_music]")
    audio_chain = "[speech_with_music]anull"
if sound_effects:
    for j, (effect_time, effect_name, effect_volume) in enumerate(sound_effects):
        input_index = input_count()
        arguments += ["-i", os.path.join(SOUND_EFFECTS_DIR, effect_name)]
        delay_ms = round(effect_time * 1000)
        filters.append(f"[{input_index}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,adelay={delay_ms}|{delay_ms},volume={effect_volume}[effect{j}]")
    effect_labels = "".join(f"[effect{j}]" for j in range(len(sound_effects)))
    filters.append(f"{audio_chain}[audio_before_effects];[audio_before_effects]{effect_labels}amix=inputs={len(sound_effects) + 1}:duration=first:normalize=0[audio_with_effects]")
    audio_chain = "[audio_with_effects]anull"
AUDIO_FORMAT = "aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo"
if os.path.exists(credits_path):
    credits_index = input_count()   # sau các tiếng hiệu ứng — không cố định n + 1
    arguments += ["-loop", "1", "-framerate", FPS, "-t", "5", "-i", credits_path, "-f", "lavfi", "-t", "5", "-i", "anullsrc=r=48000:cl=stereo"]
    filters.append(f"[{previous_label}]format=yuv420p,setsar=1[main_video];[{credits_index}:v]format=yuv420p,setsar=1,fade=in:st=0:d=0.5[credits_video]")
    # anullsrc mặc định là u8 (8-bit) → concat hạ CẢ tiếng gốc xuống 8-bit, thêm tiếng rè/xì suốt video. Ép float trước khi nối.
    filters.append(f"{audio_chain},aresample=48000,{AUDIO_FORMAT}[main_audio];[{credits_index + 1}:a]{AUDIO_FORMAT}[credits_audio];[main_video][main_audio][credits_video][credits_audio]concat=n=2:v=1:a=1[video][audio]")
else:
    filters.append(f"[{previous_label}]format=yuv420p,setsar=1[video];{audio_chain}[audio]")
# Màn kết YouTube (end-card.mp4, khoảng 15–20 giây, chỉ video dài đăng YouTube) ghép SAU video; không còn thẻ cuối (David xác nhận hai lần 01/12/2026).
end_card_path = os.path.join(media_dir, "end-card.mp4")
if os.path.exists(end_card_path):
    input_index = input_count()
    end_card_length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", end_card_path],
                                           capture_output=True, text=True).stdout)
    end_music_path = os.path.join(MUSIC_DIR, (background_track or "calm-1") + ".mp3")
    if music_runs_to_end and music_tracks:   # màn hình cuối clip ngắn: nhạc chạy tiếp đúng vị trí, tắt dần ở cuối
        arguments += ["-i", end_card_path, "-ss", f"{music_tracks[-1]['end'] + 0:.3f}", "-t", f"{end_card_length:.3f}", "-stream_loop", "-1", "-i", os.path.join(MUSIC_DIR, music_tracks[-1]["file"] + ".mp3")]
        end_audio_filter = f",volume={music_volume * music_tracks[-1].get('gain', 1):.4f},afade=t=out:st={max(0, end_card_length - 1.4):.2f}:d=1.4"
    elif end_card_length > 5 and os.path.exists(end_music_path):   # màn kết YouTube 15–20 s: nhạc kênh nhỏ, vào/ra mềm (không để 20 s im lặng)
        arguments += ["-i", end_card_path, "-t", f"{end_card_length:.3f}", "-i", end_music_path]
        end_audio_filter = f",volume={music_volume * (music_tracks[-1].get('gain', 1) if music_tracks else 1):.4f},afade=t=in:d=0.8,afade=t=out:st={max(0, end_card_length - 1.5):.2f}:d=1.5"
    else:
        arguments += ["-i", end_card_path, "-f", "lavfi", "-t", f"{end_card_length:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        end_audio_filter = ""
    filters[-1] = filters[-1].replace("[video]", "[video_before_end_card]").replace("[audio]", "[audio_before_end_card]")
    filters.append(f"[video_before_end_card]format=yuv420p,setsar=1[main_part_video];[{input_index}:v]format=yuv420p,setsar=1,fps={FPS}[end_card_video];[audio_before_end_card]{AUDIO_FORMAT}[main_part_audio];[{input_index + 1}:a]{AUDIO_FORMAT}{end_audio_filter}[end_card_audio];"
                   f"[main_part_video][main_part_audio][end_card_video][end_card_audio]concat=n=2:v=1:a=1[video][audio]")
# Màn hình bìa (COVER, khoảng 1 s) ghép TRƯỚC video để mạng xã hội lấy làm ảnh bìa: khung đầu = bìa sạch, không phụ đề.
# Tiếng câm ép float 48 kHz (anullsrc mặc định u8 → cả bài bị hạ 8-bit, xem gotchas).
cover_path = os.path.join(media_dir, "cover.mp4")
if os.path.exists(cover_path):
    input_index = input_count()
    arguments += ["-i", cover_path, "-f", "lavfi", "-t", "1", "-i", "anullsrc=r=48000:cl=stereo"]
    filters[-1] = filters[-1].replace("[video]", "[video_after_cover]").replace("[audio]", "[audio_after_cover]")
    filters.append(f"[{input_index}:v]format=yuv420p,setsar=1,fps={FPS}[cover_video];[{input_index + 1}:a]{AUDIO_FORMAT}[cover_audio];[audio_after_cover]{AUDIO_FORMAT}[main_audio_formatted];"
                   f"[cover_video][cover_audio][video_after_cover][main_audio_formatted]concat=n=2:v=1:a=1[video][audio]")
final_path = os.path.join(project_dir, "final-video.mp4")
temporary_path = os.path.join(project_dir, "final-video.temporary.mp4")   # ghi ra tệp tạm; chỉ thay bản cuối sau khi giải mã và đo đạt
# Độ to đăng mạng xã hội chung cho cả 4 loại: −14 LUFS, đỉnh −1,5 dB (như export-show.mjs của chế độ ghép)
filters.append("[audio]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[audio_output]")
arguments += ["-filter_complex", ";".join(filters), "-map", "[video]", "-map", "[audio_output]", "-r", FPS, "-c:v", "libx264", "-preset", "medium",
              "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", temporary_path]
subprocess.run(arguments, check=True, env=node_env())
# Chuẩn âm lượng chung: lệch mục tiêu thì chỉnh cả bài, giữ tương quan giọng và nhạc (khối 09)
subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "normalize-loudness.py"), temporary_path], check=True)
for leftover_path in (temporary_path + ".before-adjust.mp4", temporary_path + ".loudness-adjust.mp4"):
    if os.path.exists(leftover_path): os.remove(leftover_path)
decode_check = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", temporary_path, "-f", "null", "-"], capture_output=True, text=True, env=node_env())
if decode_check.returncode:
    sys.exit("⛔ bản xuất không giải mã trọn được, giữ nguyên bản cuối cũ: " + decode_check.stderr.strip()[:300])
os.replace(temporary_path, final_path)
previous_without_teaser = os.path.join(project_dir, "final-video-without-teaser.mp4")   # bản không teaser của lần xuất trước: bỏ, để teaser ghép từ bản mới
if os.path.exists(previous_without_teaser): os.remove(previous_without_teaser)
# DẤU XUẤT CHÍNH THỨC (quy trình phiếu việc, mã A10): chứng minh bản cuối do lệnh xuất của repo làm ra, từ đúng các lớp cảnh hiện có.
# check-final.py và phiếu việc từ chối bản cuối không có dấu này hoặc đã bị sửa sau khi xuất (vân tay lệch).
file_hash = hashlib.sha256()
with open(final_path, "rb") as final_file:
    for block in iter(lambda: final_file.read(1 << 20), b""): file_hash.update(block)
probe_duration = lambda path: round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                                                   "csv=p=0", path], env=node_env()).decode().strip()), 2)
export_stamp = {"file": "final-video.mp4", "sha256": file_hash.hexdigest(), "timestamp": time.time(), "command": "export-final.py",
                "width": output["width"], "height": output["height"], "fps": FPS, "base": output["base"],
                "scenes": [scene["id"] for scene in scenes], "layers": [layer["id"] for layer in layers],
                "skip_scene_review": SKIP_SCENE_REVIEW,
                # nền (video gốc đã làm sạch): bản cuối không được ngắn hơn nền (mất đoạn mở đầu, cụt cuối); thẻ cuối, bìa, nguồn ảnh cộng thêm
                "base_seconds": probe_duration(os.path.join(media_dir, output["base"])),
                "exported_seconds": probe_duration(final_path)}
os.makedirs(os.path.join(project_dir, "checks"), exist_ok=True)
json.dump(export_stamp, open(os.path.join(project_dir, "checks/export-stamp.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done", final_path)
