# CHƯƠNG YOUTUBE cho mô tả video (David duyệt 2026-11-04 — học VOV, Trí Tuệ Sáng Suốt, Trinh Pham): chapters.py <dự án>
# Nguồn (theo thứ tự): motion/src/scenes.js CHAPTERS → TOPICS (podcast) → cảnh `card`/`listItem` có eyebrow/text (1 video)
# → cut-list.js OVERLAYS `location`/`round` (vlog ghép). Cộng độ dài teaser nếu có (publishing/teaser.json do teaser.py ghi).
# Luật YouTube: chương đầu 0:00, ≥ 3 chương, mỗi chương ≥ 10 s. Tên chương = trích lời / tên nơi thật (không bịa đặt).
# Ra publishing/chapters.txt (dán vào mô tả) + in ra màn hình.
import json, os, subprocess, sys
project_dir = os.path.expanduser(sys.argv[1]); motion_dir = os.path.join(project_dir, "motion")
is_montage = os.path.exists(os.path.join(motion_dir, "src/cut-list.js")) and not os.path.exists(os.path.join(motion_dir, "src/scenes.js"))
node_code = ("import('./src/cut-list.js').then(module=>console.log(JSON.stringify({overlays:module.OVERLAYS||[],total:module.TOTAL})))" if is_montage else
      "import('./src/scenes.js').then(module=>console.log(JSON.stringify({chapters:module.CHAPTERS||[],topics:module.TOPICS||[],scenes:module.SCENES||[]})))")
data = json.loads(subprocess.run(["node", "--input-type=module", "-e", node_code], cwd=motion_dir, capture_output=True, text=True, check=True).stdout)
chapters = []
if is_montage:
    for overlay in data["overlays"]:
        if overlay.get("type") in ("location", "round"):
            chapters.append((overlay["start"], overlay.get("place") or overlay.get("text") or ""))
else:
    chapters = [(chapter["at"], chapter["text"]) for chapter in data["chapters"]] or [(topic["at"], topic["text"].replace("\n", " ")) for topic in data["topics"]]
    if not chapters:
        for scene in data["scenes"]:
            props = scene.get("props") or {}
            if scene.get("type") in ("card", "listItem") and (props.get("eyebrow") or props.get("text")):
                chapters.append((scene["start"], props.get("eyebrow") or props.get("text")))
offset = 0.0
teaser_path = os.path.join(project_dir, "publishing/teaser.json")
if os.path.exists(teaser_path): offset = json.load(open(teaser_path))["duration"]
title_case = lambda title: " ".join(word[:1] + word[1:].lower() for word in title.split()) if title.isupper() else title[:1].upper() + title[1:]   # IN HOA → Hoa Đầu Từ (giữ tên riêng)
chapters = sorted((time_value + offset, title_case(title.strip())) for time_value, title in chapters if title)
chapter_list = [(0.0, "Mở đầu")] if not chapters or chapters[0][0] > 1 else []
for time_value, title in chapters:
    if chapter_list and time_value - chapter_list[-1][0] < 10: continue          # chương < 10 s → gộp vào chương trước
    chapter_list.append((0.0 if not chapter_list else time_value, title))
format_timestamp = lambda seconds: f"{int(seconds // 3600)}:{int(seconds % 3600 // 60):02d}:{int(seconds % 60):02d}" if seconds >= 3600 else f"{int(seconds // 60)}:{int(seconds % 60):02d}"
text = "\n".join(f"{format_timestamp(time_value)} {title}" for time_value, title in chapter_list)
os.makedirs(os.path.join(project_dir, "publishing"), exist_ok=True)
open(os.path.join(project_dir, "publishing/chapters.txt"), "w", encoding="utf-8").write(text + "\n")
print(text if len(chapter_list) >= 3 else text + "\n⚠ dưới 3 chương — YouTube không hiện chương; thêm CHAPTERS trong scenes.js nếu video đủ dài")
