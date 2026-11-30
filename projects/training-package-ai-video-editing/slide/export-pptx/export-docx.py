import json, sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor

image_directory = Path(sys.argv[1]); output_directory = Path(sys.argv[2])
metadata = json.loads((image_directory / "metadata.json").read_text())
document = Document()
normal_style = document.styles["Normal"]; normal_style.font.name = "Arial"; normal_style.font.size = Pt(11)
document.add_heading("Ghi chú trainer · Dựng video bằng AI trên máy tính", 0)
document.add_paragraph("Đi kèm 8 file slide .pptx cùng thư mục. Mỗi mục: số slide · tiêu đề · ghi chú trainer.")
for lesson_number, lesson in metadata.items():
    document.add_heading(lesson["title"], 1)
    for slide_index, slide_data in enumerate(lesson["slides"], 1):
        text_lines = slide_data["text"].split("\n")
        heading = " · ".join(line for line in text_lines[:2] if line.strip())
        paragraph = document.add_paragraph()
        run = paragraph.add_run(f"Slide {slide_index} · {heading}"); run.bold = True; run.font.color.rgb = RGBColor(0xB0, 0x4A, 0x12)
        note = slide_data["note"].replace("Ghi chú trainer:", "").strip()
        document.add_paragraph(note if note else "(không có ghi chú)")
output_path = output_directory / "trainer-notes-8-lessons.docx"
document.save(output_path); print(output_path)
