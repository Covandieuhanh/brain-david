# Cắt + ghép các câu đã chọn thành clip highlight: cut-highlights.py <dự án> [mã phương án, mặc định tất cả]
# Đọc <dự án>/options.json:
#   {"options": [{"id": "A", "selection": {"context": "...", "complete_idea": "...", "takeaway": "...", "remainder": "..."}, "pieces": [{"start": 812.4, "end": 817.9, "role": "HOOK", "text": "...", "zoom": false}, ...]}, ...]}
# pieces theo THỨ TỰ PHÁT trong clip; start/end = mốc chữ đầu / chữ cuối trong video nguồn (lấy từ word-timestamps.srt). Script tự:
#   - lùi 0,15 s trước chữ đầu, thêm 0,25 s sau chữ cuối (không mất âm)
#   - thêm 1 s lặng sau câu CALL_TO_ACTION kết bằng "?" và sau câu cuối clip nếu là CALL_TO_ACTION (người xem kịp nghĩ) — lặng chèn vào
#     (giữ khung cuối + tiếng câm), không lấy tiếng nguồn phía sau vì câu kế tiếp có thể nói liền
#   - "zoom": true → khung dồn chậm 1,0 → 1,12× vào giữa suốt câu đó (cú chốt ở câu kêu gọi)
#   - gộp hai câu liền nhau trong nguồn khi khoảng giữa không quá 0,6 s (giữ nguyên nhịp nói); quá 0,6 s thì cắt bỏ khoảng lặng
#     (không gộp câu có zoom hoặc có 1 s lặng — chúng luôn là đoạn riêng)
#   - CẮT CỨNG ở mỗi mối nhảy (David chốt 2026-11-04: "sao chép chuẩn kênh lớn" — clip DOAC/Hormozi giấu mối cắt, không chip
#     tua). --jump-style bật lại kiểu cũ: chèn 0,4 s giữ khung + nhoè dọc ở mối nhảy (chip ⏩ + thanh tập gốc do bước dựng thêm).
#   - cắt khoảng lặng từ 0,45 s trở lên BÊN TRONG câu còn 0,24 s (silences.py) — trừ câu có zoom (cú chốt giữ nhịp)
#   - giảm dần âm 15/30 ms ở mỗi mối (chống tiếng "tách"), mọi nhánh tiếng về fltp 48 kHz stereo trước concat
#   - mã hoá phần cứng theo máy — h264_encoder_arguments() (libx264 chậm khoảng 10 lần)
# Ra cuts/<id>.mp4 (khung như nguồn) + cuts/<id>-map.json (mốc clip ↔ mốc nguồn) + bảng ở cuts/<id>.md.
# cuts/<id>-map.json: {"sourceDuration", "clipDuration", "segments": [{clipStart, clipEnd, sourceStart, sourceEnd, pad}],
#                      "jumps": [{at, duration, sourceFrom, sourceTo}]} — apply-highlights.py chép sang highlights.js (khuôn dựng đọc).
# Tự kiểm: chép lời lại bản cắt (whisper.cpp) → so với "text" đã chọn; chữ thừa (tràn từ câu bên cạnh) / chữ thiếu (bị cụt)
# in ra và ghi cuối cuts/<id>.md. Bỏ kiểm bằng --no-check.
import difflib, importlib.util, json, os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../edit-video-by-style/scripts'))
from _shared import h264_encoder_arguments   # bộ mã hoá theo máy (Mac / NVIDIA / CPU)

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile   # tham số: brand-profiles/highlights
HIGHLIGHT_PROFILE = brand_profile.load('highlights')
PRE_ROLL, POST_ROLL, ZOOM = 0.15, brand_profile.get(HIGHLIGHT_PROFILE, 'silence_cut.sentence_edge_seconds', 0.25), 0.12
JOIN_GAP, QUESTION_PAUSE = brand_profile.get(HIGHLIGHT_PROFILE, 'silence_cut.join_sentence_gap_seconds', 0.6), brand_profile.get(HIGHLIGHT_PROFILE, 'silence_cut.pause_after_question_seconds', 1.0)
HALF_TRANSITION = 0.2 if "--jump-style" in sys.argv else 0.0   # nửa khoảng chuyển cảnh kiểu cũ (0,4 s mỗi mối nhảy)
_specification = importlib.util.spec_from_file_location("silences", os.path.join(os.path.dirname(os.path.abspath(__file__)), "silences.py"))  # tệp tên có gạch nối nên nạp theo đường dẫn
silences = importlib.util.module_from_spec(_specification); _specification.loader.exec_module(silences)
arguments = [argument for argument in sys.argv[1:] if not argument.startswith("--")]
project_dir = os.path.expanduser(arguments[0]); only = arguments[1] if len(arguments) > 1 else None
CHECK = "--no-check" not in sys.argv
MODEL = os.path.expanduser("~/whisper-models/ggml-large-v3-turbo.bin")
SELECTION_KEYS = ("context", "complete_idea", "takeaway", "remainder")
normalize_words = lambda text: re.sub(r"[^\w\s]", " ", text.lower()).split()


def verify(clip_path, expected):
    """Chép lời bản cắt, so từng từ với lời đã chọn → (độ khớp, chữ thừa, chữ thiếu)."""
    base = clip_path[:-4] + "-check"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip_path, "-vn", "-ac", "1", "-ar", "16000", base + ".wav"], check=True, env=env)
    subprocess.run(["whisper-cli", "-m", MODEL, "-l", "vi", "-f", base + ".wav", "-otxt", "-of", base, "-np"],
                   check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(base + ".wav")
    heard, wanted = normalize_words(open(base + ".txt", encoding="utf-8").read()), normalize_words(expected)
    matcher = difflib.SequenceMatcher(a=wanted, b=heard, autojunk=False)
    extra, missing = [], []
    for operation, wanted_start, wanted_end, heard_start, heard_end in matcher.get_opcodes():
        if operation in ("replace", "insert"): extra.append(" ".join(heard[heard_start:heard_end]))
        if operation in ("replace", "delete"): missing.append(" ".join(wanted[wanted_start:wanted_end]))
    return matcher.ratio(), extra, missing


plan = json.load(open(os.path.join(project_dir, "options.json"), encoding="utf-8"))
if plan.get("status") == "blocked" or not plan.get("options"):
    sys.exit("⛔ options.json chưa có clip để cắt" + (f": {plan['reason']}" if plan.get("reason") else "") + " — sửa đầu vào rồi chạy lại bước chọn ý.")
source_path = next(os.path.join(project_dir, file_name) for file_name in sorted(os.listdir(project_dir)) if file_name.startswith("source-media."))
env = dict(os.environ, PATH="/opt/homebrew/bin:" + os.environ.get("PATH", ""))
source_duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", source_path], env=env))
# khung hiển thị (ffmpeg tự áp metadata xoay khi giải mã) — để cắt lại đúng cỡ sau khi phóng
stream_info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
    "stream=width,height:stream_side_data=rotation", "-of", "json", source_path], env=env))["streams"][0]
VIDEO_WIDTH, VIDEO_HEIGHT = stream_info["width"], stream_info["height"]
if abs(int(next((side_data.get("rotation", 0) for side_data in stream_info.get("side_data_list", [])), 0))) in (90, 270): VIDEO_WIDTH, VIDEO_HEIGHT = VIDEO_HEIGHT, VIDEO_WIDTH
format_time = lambda seconds: f"{int(seconds // 60)}:{seconds % 60:05.2f}"

for option in plan["options"]:
    if only and option["id"] != only: continue
    # BỐN CÂU CHỌN Ý (David chốt 2026-11-07): thiếu một câu thì không cắt, chọn lại ý.
    selection = option.get("selection") or {}
    missing_answers = [key for key in SELECTION_KEYS if not str(selection.get(key, "")).strip()]
    if missing_answers: sys.exit(f"⛔ Clip {option['id']} thiếu selection: {', '.join(missing_answers)} — đọc bốn câu chọn ý trong SKILL.md, chọn lại ý.")
    pieces = option["pieces"]
    segments = []
    for i, piece in enumerate(pieces):
        add_pause = piece.get("role") == "CALL_TO_ACTION" and (i == len(pieces) - 1 or piece.get("text", "").rstrip().endswith("?"))
        zoom = bool(piece.get("zoom"))
        start = max(0.0, piece["start"] - PRE_ROLL)
        end = min(source_duration, piece["end"] + POST_ROLL)
        pad = QUESTION_PAUSE if add_pause else 0.0
        if segments and not segments[-1]["locked"] and not zoom and 0 <= piece["start"] - segments[-1]["last_word_end"] <= JOIN_GAP:
            segments[-1].update(end=end, last_word_end=piece["end"], locked=add_pause, pad=pad); segments[-1]["pieces"].append(i)   # liền nhau trong nguồn → một đoạn
        else:
            segments.append(dict(start=start, end=end, last_word_end=piece["end"], pieces=[i], zoom=zoom, locked=add_pause or zoom, pad=pad))
    # tách khoảng lặng trong câu: mỗi đoạn → nhiều đoạn con nối cứng (chuyển cảnh kiểu cũ chỉ ở ranh giới đoạn gốc)
    physical_segments = []
    for segment in segments:
        parts = [(segment["start"], segment["end"])] if segment["zoom"] else silences.split(project_dir, segment["start"], segment["end"])
        for part_index, (part_start, part_end) in enumerate(parts):
            physical_segments.append(dict(start=part_start, end=part_end, zoom=segment["zoom"], pad=segment["pad"] if part_index == len(parts) - 1 else 0.0,
                                          pieces=segment["pieces"] if part_index == 0 else [], first=part_index == 0, last=part_index == len(parts) - 1))
    for i, segment in enumerate(physical_segments):
        segment["transition_before"] = HALF_TRANSITION if i > 0 and segment["first"] else 0.0
        segment["transition_after"] = HALF_TRANSITION if i < len(physical_segments) - 1 and segment["last"] else 0.0
    segments = physical_segments
    ffmpeg_arguments, filter_parts = ["ffmpeg", "-v", "error", "-y"], []
    for i, segment in enumerate(segments):
        length = segment["end"] - segment["start"]
        ffmpeg_arguments += ["-ss", f"{segment['start']:.3f}", "-t", f"{length:.3f}", "-i", source_path]   # tua trước -i: nhanh với video dài, vẫn chính xác khi mã hoá lại
        zoom_filter = ""   # không phóng (13/11/2026 — David: không thẩm mỹ)
        before, after = segment["transition_before"], segment["transition_after"]
        tail = segment["pad"] + after
        video_pad = (f",tpad=start_mode=clone:start_duration={before}" if before else "") + (f",tpad=stop_mode=clone:stop_duration={tail}" if tail else "")
        blur = f",gblur=sigma=0.5:sigmaV=42:enable='lt(t,{before})+gte(t,{before + length + segment['pad']:.3f})'" if before or after else ""   # nhoè dọc kiểu tua
        audio_pad = (f",adelay={round(before * 1000)}:all=1" if before else "") + (f",apad=pad_dur={tail}" if tail else "")
        filter_parts.append(f"[{i}:v:0]setpts=PTS-STARTPTS,{zoom_filter}format=yuv420p{video_pad}{blur}[v{i}]")
        filter_parts.append(f"[{i}:a:0]asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                            f"afade=t=in:d=0.015,afade=t=out:st={max(0, length - 0.03):.4f}:d=0.03{audio_pad}[a{i}]")
    filter_parts.append("".join(f"[v{i}][a{i}]" for i in range(len(segments))) + f"concat=n={len(segments)}:v=1:a=1[v][a]")
    output_path = os.path.join(project_dir, "cuts", f"{option['id']}.mp4"); os.makedirs(os.path.dirname(output_path), exist_ok=True)
    ffmpeg_arguments += ["-filter_complex", ";".join(filter_parts), "-map", "[v]", "-map", "[a]",
                         *h264_encoder_arguments('20M'), "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", output_path]
    subprocess.run(ffmpeg_arguments, check=True, env=env)
    clip_time, rows, segment_map, jumps = 0.0, [], [], []
    for j, segment in enumerate(segments):
        length = segment["end"] - segment["start"]; clip_time += segment["transition_before"]   # clipStart..clipEnd = phần có lời của đoạn (không gồm khoảng chuyển)
        segment_map.append(dict(clipStart=round(clip_time, 3), clipEnd=round(clip_time + length, 3), sourceStart=round(segment["start"], 3),
                                sourceEnd=round(segment["end"], 3), pad=segment["pad"]))
        for piece_index in segment["pieces"]:
            piece = pieces[piece_index]
            rows.append(f"| {piece_index + 1} | {format_time(clip_time + max(0, piece['start'] - segment['start']))} | {format_time(piece['start'])}–{format_time(piece['end'])} | {piece.get('role', '')} | {piece.get('text', '')} |")
        clip_time += length + segment["pad"]
        if segment["transition_after"]:
            jumps.append(dict(at=round(clip_time, 3), duration=round(segment["transition_after"] + HALF_TRANSITION, 3), sourceFrom=round(segment["end"], 3),
                              sourceTo=round(segments[j + 1]["start"] + PRE_ROLL, 3)))
        clip_time += segment["transition_after"]
    json.dump(dict(sourceDuration=round(source_duration, 3), clipDuration=round(clip_time, 3), segments=segment_map, jumps=jumps),
              open(os.path.join(project_dir, "cuts", f"{option['id']}-map.json"), "w"), indent=1)
    warning = ""   # độ dài theo ý, không có số cố định (David chốt 2026-11-07)
    distant_joins = [f"{format_time(previous['end'])} → {format_time(following['start'])}" for previous, following in zip(pieces, pieces[1:])
                     if following["start"] - previous["end"] > 30 or following["start"] < previous["end"]]
    selection_report = ["## Bốn câu chọn ý", *[f"- **{key}:** {selection[key]}" for key in SELECTION_KEYS], "",
                        "## Lời đọc nối", " ".join(piece.get("text", "") for piece in pieces), ""] + (["## Đoạn ghép xa nhau (báo David)", *[f"- {join}" for join in distant_joins], ""] if distant_joins else [])
    report = [f"# Clip {option['id']} — {clip_time:.1f} s{warning}", "", f"{len(segments)} đoạn cắt từ nguồn (gồm khoảng lặng trong câu đã rút)", "", *selection_report,
              "| # | Mốc clip | Mốc nguồn | Vai | Lời |", "|---|---|---|---|---|", *rows]
    print(f"{output_path}  {clip_time:.1f}s  {len(segments)} đoạn{warning}")
    if CHECK:
        ratio, extra, missing = verify(output_path, " ".join(piece.get("text", "") for piece in pieces))
        passed = ratio >= 0.9 and not extra and not missing
        report += ["", f"## Kiểm lời (chép lại bản cắt) — khớp {ratio:.0%}{'' if passed else ' ⚠'}",
                   f"- Chữ thừa (lọt từ câu bên cạnh / Whisper nghe khác): {', '.join(extra) or 'không'}",
                   f"- Chữ thiếu (bị cụt / Whisper nghe khác): {', '.join(missing) or 'không'}",
                   f"- Lời chép lại: cuts/{option['id']}-check.txt"]
        print(f"   kiểm lời: khớp {ratio:.0%} · thừa: {extra or '—'} · thiếu: {missing or '—'}")
    open(os.path.join(project_dir, "cuts", f"{option['id']}.md"), "w", encoding="utf-8").write("\n".join(report) + "\n")
