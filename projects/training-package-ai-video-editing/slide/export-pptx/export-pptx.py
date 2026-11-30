import json, sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Emu

image_directory = Path(sys.argv[1]); output_directory = Path(sys.argv[2]); output_directory.mkdir(parents=True, exist_ok=True)
metadata = json.loads((image_directory / "metadata.json").read_text())

# Tên tệp máy đọc là tiếng Anh đủ chữ (quy trình đặt tên và đổi tên, mã A11); tiêu đề tiếng Việt chỉ nằm trong tệp (core_properties.title).
FILE_NAMES = {"1": "lesson-1-system-setup", "2": "lesson-2-assigning-work-correctly-to-ai", "3": "lesson-3-loading-and-understanding-materials",
              "4": "lesson-4-rough-cut-and-cleanup", "5": "lesson-5-captions-and-text", "6": "lesson-6-graphics-illustrations-and-music",
              "7": "lesson-7-export-frames-short-clips-and-covers", "8": "lesson-8-run-end-to-end-and-improve-the-sop"}

for lesson_number, lesson in metadata.items():
    presentation = Presentation()
    presentation.slide_width, presentation.slide_height = Emu(12192000), Emu(6858000)  # Khung 16:9.
    presentation.core_properties.title = lesson["title"]
    presentation.core_properties.author = "David Trần"
    blank_layout = presentation.slide_layouts[6]
    # Không ghi chú trainer vào pptx vì Quick Look ngừng phản hồi khi tệp có ghi chú; ghi chú nằm ở tệp docx riêng (export-docx.py).
    for slide_index, _slide_data in enumerate(lesson["slides"], 1):
        slide = presentation.slides.add_slide(blank_layout)
        slide.shapes.add_picture(str(image_directory / f"lesson-{lesson_number}-{slide_index:02d}.png"), 0, 0, presentation.slide_width, presentation.slide_height)
    file_name = FILE_NAMES.get(str(lesson_number), f"lesson-{lesson_number}")
    output_path = output_directory / f"{file_name}.pptx"
    presentation.save(output_path)
    print(output_path.name, len(lesson["slides"]), "slide")
