# Đưa mốc nhảy đoạn + thanh tập gốc vào dự án dựng: apply-highlights.py <dự án highlight> <mã phương án> <dự án dựng>
# Đọc $P/cuts/<id>-map.json (cut-highlights.py) → ghi $E/motion/src/highlights.js: hiệu ứng tua (transition.jsx) ở mỗi mối nhảy, thanh
# thời gian của CẢ tập gốc (timeline.jsx), tiếng "vút tua" (export-final.py). Chạy sau bước làm sạch / create-podcast.sh vì mốc
# của $E có thể lệch so với clip cắt:
#   - podcast ($E/checks/source-trim.txt "Cắt thừa: đầu Xs") → trừ X
#   - người nói ($E/checks/cleanup/segments.json của apply-cleanup.py) → quy đổi mốc thô → mốc sạch
# Chạy lại mỗi khi làm sạch lại. In bảng mốc nhảy để đặt cảnh không đè khoảng chuyển.
# highlights.js (khuôn dựng đọc): {sourceDuration, segments: [{clipStart, clipEnd, sourceStart, sourceEnd, pad, tone}],
#   jumps: [{at, duration, sourceFrom, sourceTo, tone}], bar, speechAsGraphic, musicSettings, music: [{file, start, end, gain}],
#   endCard?: {title?, speaker?, schedule?, duration, channel}}; tone = "lively" | "calm".
import json, os, re, sys

project_dir, option_id, edit_dir = (os.path.expanduser(argument) for argument in sys.argv[1:4])
cut_map = json.load(open(os.path.join(project_dir, "cuts", f"{option_id}-map.json")))
trim_path = os.path.join(edit_dir, "checks/source-trim.txt")
segments_path = os.path.join(edit_dir, "checks/cleanup/segments.json")
if os.path.exists(segments_path):
    clean_segments = json.load(open(segments_path))
    def convert(seconds):
        for segment in clean_segments:
            if segment["raw_start"] <= seconds <= segment["raw_end"]: return segment["clean_start"] + seconds - segment["raw_start"]
        following = [segment for segment in clean_segments if segment["raw_start"] > seconds]           # rơi vào đoạn bị cắt → mép đoạn giữ kế tiếp
        return following[0]["clean_start"] if following else clean_segments[-1]["clean_start"] + clean_segments[-1]["raw_end"] - clean_segments[-1]["raw_start"]
else:
    offset = float(re.search(r"đầu ([\d.]+)s", open(trim_path, encoding="utf-8").read()).group(1)) if os.path.exists(trim_path) else 0.0
    convert = lambda seconds: max(0.0, seconds - offset)
round3 = lambda value: round(value, 3)
highlights = dict(sourceDuration=cut_map["sourceDuration"],
                  segments=[dict(segment, clipStart=round3(convert(segment["clipStart"])), clipEnd=round3(convert(segment["clipEnd"]))) for segment in cut_map["segments"]],
                  jumps=[dict(jump, at=round3(convert(jump["at"]))) for jump in cut_map["jumps"]])
# Thanh của cả tập gốc chỉ khi cắt kiểu cũ có chuyển cảnh tua (--jump-style); mặc định (2026-11-04) cắt cứng → thanh thường của clip
highlights["bar"] = bool(cut_map["jumps"])
# Podcast đồ hoạ dọc: chữ đang nói LÀ đồ hoạ, không dải phụ đề, không dòng chủ đề (David chốt 2026-11-06)
projects_path = os.path.join(edit_dir, "motion/src/projects.js")
highlights["speechAsGraphic"] = os.path.exists(projects_path) and "podcast: true" in open(projects_path, encoding="utf-8").read()   # chỉ podcast; clip người nói giữ dải phụ đề (khuôn dựng duy nhất 30/11/2026)
highlight_profile = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../brand-profiles/highlights.json"), encoding="utf-8"))
highlights["musicSettings"] = {key: value for key, value in highlight_profile["main_speaker_music"].items() if key != "_"}   # thông số nén nhạc; "music" (dưới) là danh sách bài
# Tông từng đoạn (options.json "tone": calm | lively, mặc định lively) → chuyển cảnh lắng không vệt quét/tiếng vút + nhạc nền đổi theo tông
plan = json.load(open(os.path.join(project_dir, "options.json"), encoding="utf-8"))
pieces = next(option for option in plan["options"] if option["id"] == option_id)["pieces"]
tone_of = lambda source_seconds: next((piece.get("tone", "lively") for piece in pieces if piece["start"] - 0.5 <= source_seconds <= piece["end"] + 0.5), "lively")
for segment in highlights["segments"]: segment["tone"] = tone_of(segment["sourceStart"])
for jump in highlights["jumps"]: jump["tone"] = tone_of(jump["sourceTo"])
MUSIC_BY_TONE = {"lively": "lively-1", "calm": "calm-1"}
music_ranges = []
for segment in highlights["segments"]:
    if music_ranges and music_ranges[-1]["tone"] == segment["tone"]: music_ranges[-1]["end"] = segment["clipEnd"]
    else: music_ranges.append(dict(tone=segment["tone"], start=0.0 if not music_ranges else music_ranges[-1]["end"], end=segment["clipEnd"]))
GAIN = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../brand-profiles/shared.json'), encoding='utf-8'))['music']['level']   # mức cân từng bài: MỘT nguồn ở hồ sơ chung
highlights["music"] = [dict(file=MUSIC_BY_TONE[music_range["tone"]], start=music_range["start"], end=music_range["end"], gain=GAIN[MUSIC_BY_TONE[music_range["tone"]]])
                       for music_range in music_ranges]
# Thẻ cuối dẫn về bản đầy đủ (luật 13): options.json "end_card": {"title"?, "speaker"?} — trống thì end-screen.jsx lấy STAGE
# (tên tập + người nói gốc). Không có khoá "end_card" (ví dụ kiểu vòng lặp) → không thẻ cuối.
if isinstance(plan.get("end_card"), dict):
    highlights["endCard"] = dict({key: value for key, value in plan["end_card"].items() if key in ("title", "speaker", "schedule") and value}, duration=1.8)
    highlights["endCard"]["channel"] = highlight_profile.get("channel_end_screen", "")   # "Bản đầy đủ trên kênh …" (luật 11, 08/11) — đã bỏ câu gợi tò mò `tease`
output_path = os.path.join(edit_dir, "motion/src/highlights.js")
head = open(output_path, encoding="utf-8").read().split("export default", 1)[0] if os.path.exists(output_path) else ""
open(output_path, "w", encoding="utf-8").write(head + "export default " + json.dumps(highlights, ensure_ascii=False) + ";\n")
format_time = lambda seconds: f"{int(seconds // 60)}:{seconds % 60:04.1f}"
print(f"{output_path} · tập gốc {format_time(highlights['sourceDuration'])} · {len(highlights['jumps'])} mối nhảy (đặt cảnh tránh các khoảng này):")
for jump in highlights["jumps"]: print(f"  {jump['at']:6.2f}–{jump['at'] + jump['duration']:.2f} s → tới {format_time(jump['sourceTo'])} tập gốc")
