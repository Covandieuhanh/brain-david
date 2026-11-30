#!/usr/bin/env python3
"""CHẨN ĐOÁN VIDEO (layout-design/selection-guide.md, David chốt 11/11/2026): diagnosis.py <dự án>
Đo những gì công cụ đo được để Claude tự chọn bố cục nền, lớp thông tin, kiểu cảnh — không hỏi David.
→ checks/diagnosis.md (số đo + gợi ý theo selection-guide.md) + checks/diagnosis.jpg (6 khung gốc để Claude xem: mặt, chủ thể, rác).
Lời lấy từ motion/src/captions.js, không có thì checks/source/transcript.srt / word-timestamps.srt."""
import glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, node_env

project_dir = os.path.expanduser(sys.argv[1]); media_dir = os.path.join(project_dir, "media")
captions = []
IS_MONTAGE = not os.path.exists(os.path.join(project_dir, "motion/src/projects.js")) and os.path.exists(os.path.join(project_dir, "motion/src/cut-list.js"))
if IS_MONTAGE:   # khuôn ghép (vlog, highlight, bản theo hướng — 19/11/2026: trước đây máy này chỉ đọc khuôn 1 video nên khuôn ghép bỏ qua chẩn đoán)
    code = ("import('./src/cut-list.js').then((cutList) => console.log(JSON.stringify({width: cutList.W, height: cutList.H, total: cutList.TOTAL, "
            "subtitles: (cutList.SUBS || []).map((subtitle) => [subtitle.start, subtitle.end, subtitle.text])})))")
    cut_list = json.loads(subprocess.check_output(["node", "-e", code], cwd=os.path.join(project_dir, "motion"), env=node_env(), stderr=subprocess.DEVNULL))
    width, height, duration = cut_list["width"], cut_list["height"], float(cut_list["total"] or 0); captions = [tuple(subtitle) for subtitle in cut_list["subtitles"]]
    media_dir = os.path.join(project_dir, "motion/public/video-segments"); project = {"source": "c1.mp4"}
else:
    project = load(project_dir)["project"]; width, height, duration = project["width"], project["height"], float(project.get("duration") or 0)

# 1. Lời: [(start, end, text)]
captions_path = os.path.join(project_dir, "motion/src/captions.js")
if not captions and os.path.exists(captions_path):
    captions_text = open(captions_path, encoding="utf-8").read()
    captions = [(float(start), float(end), text) for start, end, text in re.findall(r"start:\s*([\d.]+),\s*end:\s*([\d.]+),\s*text:\s*[\"'](.*?)[\"']\s*[,}]", captions_text)]
if not captions:
    srt_path = next((path for path in [os.path.join(project_dir, "checks/source/transcript.srt"), *glob.glob(os.path.join(project_dir, "checks/**/*.srt"), recursive=True)] if os.path.exists(path)), None)
    if srt_path:
        to_seconds = lambda stamp: sum(float(part) * multiplier for part, multiplier in zip(stamp.replace(",", ".").split(":"), (3600, 60, 1)))
        for block in open(srt_path, encoding="utf-8").read().split("\n\n"):
            lines = block.strip().split("\n")
            if len(lines) >= 3 and "-->" in lines[1]:
                start, end = lines[1].split("-->"); captions.append((to_seconds(start.strip()), to_seconds(end.strip()), " ".join(lines[2:])))
if not duration and captions: duration = captions[-1][1]
words = sum(len(text.split()) for _, _, text in captions)
speech_seconds = sum(end - start for start, end, _ in captions)
words_per_minute = words / (duration / 60) if duration else 0
LIST_PATTERN = re.compile(r"\b(thứ nhất|thứ hai|thứ ba|thứ tư|một là|hai là|ba là|bước \w+|đầu tiên|tiếp theo|sau đó|cuối cùng|thứ \d)\b", re.I)
NUMBER_PATTERN = re.compile(r"\b\d+([.,]\d+)?\s*(%|phần trăm|triệu|nghìn|ngàn|tỷ|tuần|ngày|tháng|năm|phút|giờ|lần|người|bước)?\b", re.I)
COMPARISON_PATTERN = re.compile(r"\b(không phải|mà là|thay vì|so với|khác với|trước đây|bây giờ|còn)\b", re.I)
CAUSE_PATTERN = re.compile(r"\b(nếu mà|nếu|bởi vì|tại vì|cho nên|dẫn đến|vì thế)\b", re.I)
EMOTION_PATTERN = re.compile(r"\b(thương|sợ|khóc|buồn|vui|hạnh phúc|đau|mệt|áp lực|cô đơn|tự hào|biết ơn|yêu)\b", re.I)
comparisons = [start for start, _, text in captions if COMPARISON_PATTERN.search(text)]; causes = [start for start, _, text in captions if CAUSE_PATTERN.search(text)]; emotions = [start for start, _, text in captions if EMOTION_PATTERN.search(text)]
lists = [start for start, _, text in captions if LIST_PATTERN.search(text)]
numbers = [start for start, _, text in captions if NUMBER_PATTERN.search(text)]
questions = [start for start, _, text in captions if "?" in text]
format_time = lambda stamp: f"{int(stamp // 60)}:{stamp % 60:04.1f}"

# 2. Gợi ý theo selection-guide.md bước 3 (bước 2 cần mắt Claude trên diagnosis.jpg)
is_dense = duration >= 180 and (words_per_minute >= 140 or len(lists) + len(numbers) >= 6)
suggestions = []
if is_dense: suggestions.append(f"DÀY THÔNG TIN ({words_per_minute:.0f} chữ/phút, {len(lists)} chỗ liệt kê/bước, {len(numbers)} câu có con số) → bảng ghi chú chạy `NOTES`")
if duration > 360: suggestions.append(f"dài {format_time(duration)} → CHAPTERS + màn chương / thanh tiến trình ý")
if len(lists) >= 3: suggestions.append(f"{len(lists)} chỗ liệt kê/bước → illustration list / flow, side-card, contents (mốc: {', '.join(format_time(text) for text in lists[:8])})")
if len(numbers) >= 3: suggestions.append(f"{len(numbers)} câu có con số → illustration count / diagram columns / grid (mốc: {', '.join(format_time(text) for text in numbers[:8])})")
if len(comparisons) >= 3: suggestions.append(f"{len(comparisons)} câu so sánh / đổi ý → illustration versus, diagram from-to, side-card gạch chữ (mốc: {', '.join(format_time(text) for text in comparisons[:8])})")
if len(causes) >= 6: suggestions.append(f"{len(causes)} câu nhân quả / điều kiện → illustration flow, diagram handoff (mốc: {', '.join(format_time(text) for text in causes[:8])})")
if not suggestions: suggestions.append("ít ý, nhịp kể → người + phụ đề + điểm nhấn `emphasis`, vài cảnh minh hoạ ở ý chính")
# Khuôn dựng duy nhất có đủ kho (David duyệt 30/11/2026): gợi ý theo tín hiệu lời, đủ các kiểu đã học — không mặc định chữ sticker
ADVICE_PATTERN = re.compile(r"\b(đừng|thay vì|sai|không nên|hãy)\b", re.I)
advice = [start for start, _, text in captions if ADVICE_PATTERN.search(text)]
if len(questions) >= 2: suggestions.append(f"{len(questions)} câu hỏi → `layout question` (câu hỏi then chốt hiện trên hình, người dưới) (mốc: {', '.join(format_time(text) for text in questions[:8])})")
if len(advice) >= 2: suggestions.append(f"{len(advice)} câu nên / không nên → `layout right-or-wrong` (một cặp lẻ: `illustration versus`) (mốc: {', '.join(format_time(text) for text in advice[:8])})")
if len(lists) >= 3: suggestions.append("quy trình kể liền 3–6 bước → `diagram chain`; giải thích dài khung dọc → `layout person-box` + `personAtBottom`")
if len(emotions) >= 2: suggestions.append(f"{len(emotions)} câu cảm xúc → `emphasis` làm tối / chữ cạnh mặt, `side-card` chữ to (mốc: {', '.join(format_time(text) for text in emotions[:8])})")
suggestions.append("kho đầy đủ của khuôn duy nhất: layout (side-card, beside-person, person-box, chapter, contents, progress, right-or-wrong, "
             "top-bottom, circle-box, question) · emphasis · illustration · diagram (chain, layers, rings, timeline, columns, grid, from-to, handoff, photo) · drawing · "
             "lower · hook · action · callToAction · NOTES — chọn theo bảng tín hiệu selection-guide.md, ghi ứng viên khác")
# Tín hiệu thẩm mỹ (selection-guide.md bước 2b) — công cụ đo, Claude chọn
tone = ("lắng, cảm xúc" if len(emotions) >= 3 and words_per_minute < 150 else "kiến thức, nhịp đều" if is_dense or len(lists) + len(numbers) >= 4 else "kể chuyện / trò chuyện")
aesthetics = [f"giọng: {tone} ({len(emotions)} câu cảm xúc, {words_per_minute:.0f} chữ/phút, {len(questions)} câu hỏi)",
           f"khung {'dọc' if height > width else 'ngang'}, dài {format_time(duration)} → {'mỗi lúc một điểm nhìn, chữ to' if height > width else 'có chỗ cho người + ý cùng lúc'}"]

# 3. Tờ 6 khung gốc (bản chưa khung chủ thể nếu có)
source_path = next((os.path.join(media_dir, path) for path in ("source-video-before-reframe.mp4", project["source"]) if os.path.exists(os.path.join(media_dir, path))), None)
sheet_path = os.path.join(project_dir, "checks/diagnosis.jpg")
if source_path and duration:
    temporary_dir = os.path.join(project_dir, "checks/diagnosis-temporary"); os.makedirs(temporary_dir, exist_ok=True)
    for i in range(6):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{duration * (i + 0.5) / 6:.2f}", "-i", source_path, "-frames:v", "1", "-vf", "scale=480:-2",
                        f"{temporary_dir}/{i}.jpg"], env=node_env())
    subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", f"{temporary_dir}/{i}.jpg"] for i in range(6)], []), "-filter_complex",
                    "xstack=inputs=6:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0", sheet_path], env=node_env())
    for path in glob.glob(f"{temporary_dir}/*.jpg"): os.remove(path)
    os.rmdir(temporary_dir)

report = [f"# Chẩn đoán — {os.path.basename(os.path.dirname(project_dir)) or project_dir}",
       f"Khung {width}×{height} · dài {format_time(duration)} · lời {words} chữ, {words_per_minute:.0f} chữ/phút · có lời {speech_seconds / duration * 100 if duration else 0:.0f} % thời lượng · {len(questions)} câu hỏi",
       "", "## Gợi ý lớp thông tin (selection-guide.md bước 3)", *[f"- {line}" for line in suggestions],
       "", "## Tín hiệu thẩm mỹ (selection-guide.md bước 2b)", *[f"- {line}" for line in aesthetics],
       "", "## Claude xem checks/diagnosis.jpg rồi ghi (selection-guide.md bước 1–2)",
       "1. Mặt người nói: rõ / nhỏ / không thấy · 2. Chủ thể: … · 3. Rác quanh chủ thể: có / không · 4. Máy quay: đứng yên / dịch",
       "→ bố cục nền: giữ khung gốc / khung chủ thể (subject-frame.py) / pillar …",
       "Thẩm mỹ: biến thể theo MAU_CUA · chuyển cảnh … · nhạc … vì …  (bắt buộc, review-scenes báo nếu thiếu)",
       "Đối chiếu thẩm mỹ: <hướng còn lại> · Chọn: <hướng thực hiện> · Vì: <dấu hiệu trong nguồn và tác dụng>",
       "Mỗi cảnh nội dung: - <id> · Lựa chọn: <mã> · Ứng viên khác: <cách khác> · Vì sao chọn: <lý do>",
       "⚠️ Người chiếm < ~50 % khung (ngồi xa, hai bên tường trống) + nội dung kiến thức / DÀY THÔNG TIN → KHUNG CHỦ THỂ quanh người + bảng `NOTES`, không giữ khung gốc"]
open(os.path.join(project_dir, "checks/diagnosis.md"), "w", encoding="utf-8").write("\n".join(report) + "\n")
print("\n".join(report)); print(sheet_path)
