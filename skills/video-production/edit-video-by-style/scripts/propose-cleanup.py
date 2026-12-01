# Đề xuất điểm cắt cho video gốc: propose-cleanup.py <thư mục dự án> <thời lượng giây> [natural]
# Đọc checks/cleanup/{word-timestamps.srt, transcript.srt, loudness.txt, threshold.txt, silences.txt, loudness-005s.txt}
# rồi ghi cut-points.json và cut-points.md.
#   apply=true : phần thừa đầu và cuối video (cắt chắc chắn).
#   apply=false: câu có thể là nói lại; Claude đọc word-timestamps.srt rồi xác nhận bằng cách đổi thành true.
#   Nhịp cắt (David chốt 04/11/2026): video từ 3 phút trở xuống cắt khoảng lặng từ 0,45 giây, rút còn 0,24 giây,
#   và cắt tiếng đệm "ờ/ừm/ơ" (cắt nhảy kiểu kênh lớn). Video dài hơn 3 phút chỉ cắt khoảng lặng từ 1,2 giây, rút còn
#   0,5 giây, giữ tiếng đệm (đề xuất học từ video dài Việt Nam đứng đầu, David duyệt).
#   Tham số thứ ba `natural` là kiểu cũ: chỉ liệt kê khoảng lặng từ 3 giây, không cắt.
#   Lời chào và vẫy tay cuối video vẫn giữ vì nằm sau chữ cuối cùng.
import difflib, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile   # tham số nằm ở video-production/brand-profiles
PROFILE = brand_profile.load('talking-video')

PROJECT_DIR, DURATION = sys.argv[1], float(sys.argv[2])
NATURAL = len(sys.argv) > 3 and sys.argv[3] == "natural"
CLEANUP_DIR = os.path.join(PROJECT_DIR, "checks", "cleanup")
HEAD_PADDING, TAIL_PADDING = 0.3, 0.5                  # chừa trước câu đầu và sau câu cuối
GAP_KEEP_BEFORE, GAP_KEEP_AFTER = 0.2, 0.25            # chừa sau từ trước và trước từ sau trong khoảng lặng
MINIMUM_CUT = 0.5                                      # đoạn cắt ngắn hơn thì bỏ qua để không có quá nhiều mối cắt vụn

def read_srt(path):
    entries = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        match = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\n(.*)", block, re.S)
        if not match: continue
        parts = [int(value) for value in match.groups()[:8]]
        entries.append(dict(start=parts[0]*3600+parts[1]*60+parts[2]+parts[3]/1000,
                            end=parts[4]*3600+parts[5]*60+parts[6]+parts[7]/1000, text=match.group(9).strip()))
    return entries

loudness = [int(line.split()[1]) for line in open(os.path.join(CLEANUP_DIR, "loudness.txt")) if line.strip()]
threshold = float(open(os.path.join(CLEANUP_DIR, "threshold.txt")).read())
def voiced(start, end):  # có tiếng thật trong khoảng [start, end]: chặn từ Whisper bịa ra lúc im lặng
    window = loudness[int(start / .5): int(end / .5) + 1]
    return bool(window) and max(window) > threshold

words = [word for word in read_srt(os.path.join(CLEANUP_DIR, "word-timestamps.srt"))
         if re.search(r"\w", word["text"]) and voiced(word["start"], word["end"])]
sentences = [sentence for sentence in read_srt(os.path.join(CLEANUP_DIR, "transcript.srt")) if voiced(sentence["start"], sentence["end"])]
if not words:
    sys.exit("Không thấy lời nói thật — kiểm tra lại video và âm thanh")

cuts = []
def add(start, end, why, apply, text=""):
    if end - start >= MINIMUM_CUT: cuts.append(dict(start=round(start, 2), end=round(end, 2), why=why, apply=apply, text=text))

first, last = words[0]["start"], words[-1]["end"]
add(0, first - HEAD_PADDING, "thừa đầu", True, "câu đầu: " + (sentences[0]["text"] if sentences else ""))
add(last + TAIL_PADDING, DURATION, "thừa cuối", True, "câu cuối: " + (sentences[-1]["text"] if sentences else ""))

if NATURAL:   # kiểu cũ: khoảng lặng rất dài chỉ liệt kê, mặc định giữ
    for line in open(os.path.join(CLEANUP_DIR, "silences.txt")):
        values = line.split()
        if not values: continue
        start, end = float(values[0]), float(values[1]) if len(values) > 1 else DURATION
        if start < first or end > last: continue
        if end - start >= 3: add(start + GAP_KEEP_BEFORE, end - GAP_KEEP_AFTER, f"lặng {end - start:.1f}s (giữ)", False)
else:
    # Khoảng lặng ngắn đo theo độ lớn từng 0,05 giây (cùng ngưỡng với check-loudness.py của đoạn nổi bật).
    # Video ngắn (từ 3 phút trở xuống): lặng từ 0,45 giây thì rút ngắn. Video dài (hơn 3 phút; 7 trên 10 video dài
    # nói trước camera của kênh Việt Nam đứng đầu gần như không cắt nhảy): chỉ lặng từ 1,2 giây thì rút còn 0,5 giây,
    # không cắt tiếng đệm, giữ nhịp trò chuyện tự nhiên. Ngưỡng nằm trong hồ sơ talking-video.
    IS_LONG = DURATION > brand_profile.get(PROFILE, 'silence_cut.long_threshold_seconds', 180)
    silence_settings = brand_profile.get(PROFILE, 'silence_cut.long' if IS_LONG else 'silence_cut.short', {})
    GAP_MINIMUM, GAP_KEEP = silence_settings.get('min_seconds', 0.45), silence_settings.get('keep_seconds', 0.12)
    CUT_FILLERS = silence_settings.get('cut_filler_words', not IS_LONG)
    fine_loudness = [tuple(map(float, line.split())) for line in open(os.path.join(CLEANUP_DIR, "loudness-005s.txt")) if line.strip()]
    levels = sorted(value for _, value in fine_loudness)
    percentile_10, percentile_50 = levels[len(levels) // 10], levels[len(levels) // 2]
    fine_threshold = percentile_10 + 0.35 * (percentile_50 - percentile_10)
    quiet_start = None
    for time, value in fine_loudness + [(DURATION, 99)]:
        if value < fine_threshold and first + 0.2 < time < last - 0.2:
            quiet_start = time if quiet_start is None else quiet_start; continue
        if quiet_start is not None and time - quiet_start >= GAP_MINIMUM:
            cuts.append(dict(start=round(quiet_start + GAP_KEEP, 2), end=round(time - GAP_KEEP, 2),
                             why=f"lặng {time - quiet_start:.1f}s", apply=True, text=""))
        quiet_start = None
    # Tiếng đệm đứng riêng mà Whisper chép được: cắt cả từ, chừa 0,05 giây hai bên
    FILLERS = {"ờ", "ơ", "ừm", "ừ m", "ưm", "ầm", "ậm", "hmm", "um", "uh", "ờm"}
    for word in (words if CUT_FILLERS else []):   # hồ sơ: cut_filler_words
        if re.sub(r"[^\w ]", "", word["text"].lower()).strip() in FILLERS and word["end"] - word["start"] >= 0.15:
            cuts.append(dict(start=round(word["start"] - 0.05, 2), end=round(word["end"] + 0.05, 2), why="tiếng đệm", apply=True, text=word["text"]))

# Nói lại: hai câu liền nhau (cách nhau trong 25 giây) giống nhau, hoặc câu ngắn bỏ dở là phần đầu của câu sau
normalize = lambda text: re.sub(r"[^\w\s]", " ", text.lower()).split()
for index, previous in enumerate(sentences):
    for following in sentences[index + 1: index + 3]:
        if following["start"] - previous["start"] > 25: break
        previous_words, following_words = normalize(previous["text"]), normalize(following["text"])
        if not previous_words or not following_words: continue
        ratio = difflib.SequenceMatcher(None, previous_words, following_words).ratio()
        if (ratio >= .6 or (len(previous_words) >= 2 and following_words[:min(len(previous_words), 4)] == previous_words[:4])
                or (len(previous_words) >= 3 and previous_words[:3] == following_words[:3])):
            add(previous["start"] - 0.1, following["start"] - 0.15, f"có thể nói lại ({ratio:.0%} giống)", False,
                f"«{previous['text']}» → «{following['text']}»")
            break

# Video dài không cắt gì (David chốt 05/11/2026, luật chung dựng video mục 2): chỉ liệt kê, mặc định giữ hết
if DURATION > brand_profile.get(PROFILE, 'silence_cut.long_threshold_seconds', 180):
    for cut in cuts: cut["apply"] = False

cuts.sort(key=lambda cut: cut["start"])
data = dict(orientation=[], zoom="none", cuts=cuts)
destination = os.path.join(CLEANUP_DIR, "cut-points.json")
if os.path.exists(destination):   # đã có bản Claude chỉnh tay thì không ghi đè
    destination = os.path.join(CLEANUP_DIR, "cut-points-new.json")
json.dump(data, open(destination, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

minutes_seconds = lambda seconds: f"{int(seconds // 60)}:{seconds % 60:04.1f}"
table = ["| # | Từ | Đến | Dài | Lý do | Áp | Nội dung |", "|---|---|---|---|---|---|---|"]
for number, cut in enumerate(cuts, 1):
    table.append(f"| {number} | {minutes_seconds(cut['start'])} | {minutes_seconds(cut['end'])} | {cut['end'] - cut['start']:.1f}s | {cut['why']} | "
                 f"{'✓' if cut['apply'] else '?'} | {cut['text']} |")
certain = sum(cut["end"] - cut["start"] for cut in cuts if cut["apply"])
uncertain = sum(cut["end"] - cut["start"] for cut in cuts if not cut["apply"])
table.append(f"\nChắc chắn: −{certain:.1f}s · cần xác nhận: −{uncertain:.1f}s · gốc {DURATION:.1f}s")
open(os.path.join(CLEANUP_DIR, "cut-points.md"), "w", encoding="utf-8").write("\n".join(table) + "\n")
print("\n".join(table[-1:]), "→", destination)
