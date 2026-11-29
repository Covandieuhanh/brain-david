import json, sys, re, unicodedata
from pathlib import Path
from pptx import Presentation
from pptx.util import Emu

png = Path(sys.argv[1]); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
meta = json.loads((png / "meta.json").read_text())

# Tên tệp máy đọc là tiếng Anh đủ chữ (quy trình đặt tên và đổi tên, mã A11); tiêu đề tiếng Việt chỉ nằm trong tệp (core_properties.title)
TEN_TEP = {"1": "lesson-1-system-setup", "2": "lesson-2-assigning-work-correctly-to-ai", "3": "lesson-3-loading-and-understanding-materials",
           "4": "lesson-4-rough-cut-and-cleanup", "5": "lesson-5-captions-and-text", "6": "lesson-6-graphics-illustrations-and-music",
           "7": "lesson-7-export-frames-short-clips-and-covers", "8": "lesson-8-run-end-to-end-and-improve-the-sop"}

for n, m in meta.items():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)  # 16:9
    prs.core_properties.title = m["title"]
    prs.core_properties.author = "David Trần"
    blank = prs.slide_layouts[6]
    for i, s in enumerate(m["slides"], 1):
        sl = prs.slides.add_slide(blank)
        sl.shapes.add_picture(str(png / f"lesson-{n}-{i:02d}.png"), 0, 0, prs.slide_width, prs.slide_height)
        continue  # không ghi chú: Quick Look treo khi co notes
        if s["note"]: notes.append(s["note"])
        notes.append("Nội dung slide:\n" + s["text"])
        sl.notes_slide.notes_text_frame.text = "\n\n".join(notes)
    name = TEN_TEP.get(str(n), f"lesson-{n}")
    f = out / f"{name}.pptx"
    prs.save(f)
    print(f.name, len(m["slides"]), "slide")
