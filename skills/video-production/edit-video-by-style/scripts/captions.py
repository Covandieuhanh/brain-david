# Phụ đề đầy đủ (chế độ 1 video): captions.py <dự án>
# checks/source/word-timestamps.srt (mốc từng từ của bản sạch) → motion/src/captions.js: [{start, end, text}], mỗi dòng phụ đề ≤ ~40 ký tự,
# không vắt dòng qua hai câu. Đây là BẢN NHÁP: Claude đọc lại từng dòng, sửa chính tả lỗi Whisper (tên riêng,
# từ nghe nhầm) nhưng giữ nguyên lời người nói — không rút gọn, không diễn đạt lại.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

project_dir = os.path.expanduser(sys.argv[1])
MAX_CHARACTERS, GAP = 34, 0.45   # ~37 ký tự/dòng ở cỡ 42 px trong vùng an toàn

def read_srt(path):
    entries = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        match = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\n(.*)", block, re.S)
        if match:
            numbers = [int(value) for value in match.groups()[:8]]
            entries.append(dict(start=numbers[0]*3600+numbers[1]*60+numbers[2]+numbers[3]/1000, end=numbers[4]*3600+numbers[5]*60+numbers[6]+numbers[7]/1000, text=match.group(9)))
    return entries

# Khung là từng CÂU của transcript.srt (không vắt dòng qua hai câu, và lần chạy theo câu ít bịa đặt hơn lần theo từ);
# mốc trong câu lấy từ word-timestamps.srt. Bỏ câu Whisper hay bịa đặt khi im lặng.
BREAK = {"thì", "là", "và", "nhưng", "mà", "để", "nên", "khi", "cho", "với", "về", "rồi", "hay", "hoặc", "vì", "nếu",
         "còn", "tức", "thế", "kiểu", "gọi", "rằng", "của", "trong"}
FAKE = re.compile(r"subscribe|đăng ký kênh|Ghiền Mì Gõ|bỏ lỡ những video|cảm ơn các bạn đã (xem|theo dõi)", re.I)
tokens = []
for entry in read_srt(os.path.join(project_dir, "checks", "source", "word-timestamps.srt")):
    if not entry["text"].strip(): continue
    if tokens and not entry["text"].startswith(" "):        # token không có dấu cách đầu = phần sau của từ trước
        tokens[-1]["end"] = entry["end"]
    else:
        tokens.append(dict(start=entry["start"], end=entry["end"]))

caption_lines = []
for segment in read_srt(os.path.join(project_dir, "checks", "source", "transcript.srt")):
    text = segment["text"].strip()
    if not text or FAKE.search(text): continue
    words = text.split()
    inside = [word for word in tokens if segment["start"] - 0.05 <= word["start"] < segment["end"]]
    if len(inside) == len(words):                    # khớp số từ → dùng mốc từng từ
        times = [(word["start"], word["end"]) for word in inside]
    else:                                         # không khớp → chia mốc theo số ký tự
        total_length = sum(len(word) + 1 for word in words); accumulated = 0; times = []
        for word in words:
            word_start = segment["start"] + (segment["end"] - segment["start"]) * accumulated / total_length; accumulated += len(word) + 1
            times.append((word_start, segment["start"] + (segment["end"] - segment["start"]) * accumulated / total_length))
    # Chia câu thành dòng ≤ MAXC ký tự, dài gần bằng nhau; ưu tiên ngắt sau dấu phẩy hoặc trước từ nối, không tách
    # đôi một từ ghép ("chia | sẻ", "bí | mật" là xấu — tiếng Việt viết rời âm tiết nên phải chọn chỗ ngắt có nghĩa)
    line_count = max(1, -(-len(text) // MAX_CHARACTERS))
    cuts, start = [], 0
    for part in range(1, line_count):
        ideal = len(text) * part / line_count
        best, best_score = None, None
        for i in range(start + 1, len(words)):
            position = len(" ".join(words[:i]))
            if abs(position - ideal) > len(text) / line_count * 0.4: continue
            score = -abs(position - ideal) / 4
            if words[i - 1].endswith((",", ".", "?", "!")): score += 6
            if words[i].lower() in BREAK: score += 4
            if best_score is None or score > best_score: best, best_score = i, score
        if best: cuts.append(best); start = best
    bounds = [0] + cuts + [len(words)]
    for first_index, last_index in zip(bounds, bounds[1:]):
        caption_lines.append(dict(start=round(times[first_index][0], 2), end=round(times[last_index - 1][1], 2), text=" ".join(words[first_index:last_index]),
                         first=first_index == 0))
# Giữ dòng trên màn hình tới dòng kế (tối đa thêm 0,6 s) để đỡ nháy
for current, following in zip(caption_lines, caption_lines[1:]):
    current["end"] = round(min(following["start"], current["end"] + 0.6), 2)
if caption_lines: caption_lines[-1]["end"] = round(caption_lines[-1]["end"] + 0.6, 2)
for caption in caption_lines:   # viết hoa chữ đầu CÂU (dòng nối tiếp giữ chữ thường)
    if caption.pop("first"): caption["text"] = caption["text"][:1].upper() + caption["text"][1:]
destination = os.path.join(project_dir, "motion", "src", "captions.js")
body = ",\n".join(f"  {{start: {caption['start']}, end: {caption['end']}, text: {json.dumps(caption['text'], ensure_ascii=False)}}}" for caption in caption_lines)
open(destination, "w", encoding="utf-8").write(
    "// Phụ đề đầy đủ lời nói (mốc bản sạch) — nháp từ scripts/captions.py, Claude sửa chính tả, giữ nguyên lời.\n"
    f"export default [\n{body}\n];\n")
print(destination, len(caption_lines), "dòng")
