---
description: "Cách xuất slide gói dựng video bằng AI ra PowerPoint (pptx)."
---

# Xuất slide ra PowerPoint (mở được bằng app Mở Tài Liệu, Keynote, PowerPoint)

Đầu ra: `~/Documents/1-career/training-package-ai-video-editing/slide-pptx/` (không lên GitHub).

| File ra | Từ đâu | Sửa chữ được |
|---|---|---|
| `lesson-1…8-*.pptx` | mã gốc `../lesson-N/` → bản xem `slide-preview/lesson-N.html` (`build-viewer.py`) → chụp (`screenshot.mjs`) → `export-pptx.py` | không (mỗi slide là ảnh) |
| `trainer-notes-8-lessons.docx` | ghi chú trainer của 8 bài (`export-docx.py`) | có |
| `lesson-0-package-overview.pptx` | `1-process.md`, `2-roadmap.md`, `4-survey-and-acceptance-form.md` (`build-additions.py`) | có |
| `form-set.pptx` | `form-set/01…04` (`build-additions.py`) | có |

**Cho người chưa biết gì về công nghệ** (David chốt 13/11/2026): mỗi bài có slide "Hiểu bằng chuyện đời thường" (chuyện quen thuộc nối sang việc trên máy) và "Từ mới của bài" (thuật ngữ + nghĩa một câu), ngay sau slide mục tiêu; bài 1 có thêm "Mở cửa sổ lệnh". Nội dung ở `add-slide.py`. Slide nào có lệnh máy thì mỗi dòng lệnh kèm dòng "→ nghĩa là" hoặc thay bằng lời AI báo lại, chữ tiếng Anh dịch nghĩa (`rewrite-for-clarity.py`, kiểu `.meaning`, `.say`, `.fact` trong `slide-interface.css`); bài 0 có hình tổng quan, 8 bước bằng hình, từ điển nhỏ (`build-additions.py`). Biểu tượng Lucide; trong pptx sửa được, biểu tượng là ảnh PNG do `icons.mjs` vẽ (`icon_picture()` trong `slide_library.py`). Các hàm dựng slide trong `slide_library.py`: `text_box()`, `eyebrow()`, `title()`, `footer()`, `box()`, `card()`, `tile()`, `glossary()`, `code_block()`, `data_table()`, `checklist()`, `numbered_steps()`; bảng màu `COLORS`.

**Luật để Quick Look của macOS mở được** (đã thử 13/11/2026):
- Không ghi chú (notes) trong pptx: Quick Look ngừng phản hồi. Ghi chú để ở file docx riêng.
- Không dùng hình vẽ (ô bo góc, chấm tròn) lặp giữa các slide: Quick Look hiện lẫn hình của slide trước. Ô nền dùng bảng 1 ô (`box()` trong `slide_library.py`).
- Chữ có dấu (ắ, ụ, ề…) phải khai cùng một font cho latin + ea + cs + sym, lang vi-VN (`set_vietnamese_fonts()` trong `slide_library.py`, tự chạy khi lưu). Thiếu thì Quick Look chuyển sang font Times, dấu lệch.
- Dãn dòng: chữ thường 1,3 + cách đoạn 0,35 cỡ chữ; tít 1,15; mã 1,35; ô bảng 1,2.

**Chạy lại** (cần Chrome, Node có `@playwright/cli`, Python):
```bash
python3 -m venv venv && venv/bin/pip install python-pptx python-docx pillow
```
```bash
python3 add-slide.py && python3 build-viewer.py ~/Documents/1-career/training-package-ai-video-editing/slide-preview
```
```bash
node screenshot.mjs ~/Documents/1-career/training-package-ai-video-editing/slide-preview png
```
```bash
venv/bin/python export-pptx.py png ~/Documents/1-career/training-package-ai-video-editing/slide-pptx
```
```bash
venv/bin/python export-docx.py png ~/Documents/1-career/training-package-ai-video-editing/slide-pptx
```
```bash
venv/bin/python build-additions.py ~/Documents/1-career/training-package-ai-video-editing/slide-pptx
```
`screenshot.mjs` ghi ảnh `lesson-N-NN.png` và `metadata.json` (tiêu đề, chữ, ghi chú trainer của từng slide) vào thư mục `png`; `export-pptx.py` và `export-docx.py` đọc `metadata.json` đó. Bản xem `lesson-N.html` đặt ghi chú trainer trong kiểu `.trainer-note`.
Kiểm hiển thị từng slide như Quick Look thấy: `bash checks.sh <file.pptx> <thư mục ra>` (ảnh từng trang `slide-NN.png`, ghép bằng `contact-sheet.py`) rồi xem `contact-sheet-*.png`.
Sửa slide 8 bài: sửa `../lesson-N/presentation-pages/*.html` (thứ tự ở `slide-deck.json`, kiểu ở `../slide-interface.css`), ảnh thật ánh xạ ở `blob-image.json`.
Khi sửa nội dung `1-process.md`, `2-roadmap.md`, phiếu hay biểu mẫu, người làm sửa cả `build-additions.py` cho khớp rồi xuất lại.
