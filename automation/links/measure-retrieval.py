#!/usr/bin/env python3
"""Đo chi phí tra cứu của Claude bằng 10 câu hỏi thử (test-questions.json).

Mô phỏng cách Claude tra: tìm từ khoá, mở các file khớp nhiều từ nhất (tối đa 3, file nhỏ trước).
  - cách cũ  : tìm trong toàn văn mọi file .md
  - chỉ mục  : tìm trong knowledge-base/index-catalog.md (mỗi file một dòng), rồi mở 3 file đầu
Chi phí = số byte phải đọc tới khi mở được file đúng (≈ token × 3–4 với tiếng Việt). Trúng = file đúng nằm trong 3 file mở đầu.
Dùng: python3 automation/links/measure-retrieval.py
"""
import json, os, re, glob
BRAIN = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
QUESTIONS = json.load(open(os.path.join(os.path.dirname(__file__), "test-questions.json"), encoding="utf-8"))
# Trang điều hướng (chỉ mục, bản đồ) không tính là nội dung: cách cũ không có chúng, cách mới chỉ dùng để tìm.
NAVIGATION_PAGES = ("knowledge-base/index-catalog.md", "maps/")
files = [os.path.relpath(file, BRAIN) for file in glob.glob(f"{BRAIN}/**/*.md", recursive=True)
         if "/.git/" not in file and "/assets/" not in file and not os.path.islink(file)]
files = [file for file in files if not file.startswith(NAVIGATION_PAGES)]
text = {file: open(os.path.join(BRAIN, file), encoding="utf-8", errors="ignore").read() for file in files}
size = {file: len(text[file].encode()) for file in files}

def bytes_until_hit(candidates, expected):
    """Mở lần lượt theo thứ tự (khớp nhiều từ trước, file nhỏ trước) tới khi gặp file đúng.
    Trả về (byte đã đọc, trúng trong 3 file đầu)."""
    order = [file for file, score in sorted(candidates.items(), key=lambda x: (-x[1], size_of(x[0])))]
    bytes_read = 0
    for i, file in enumerate(order):
        bytes_read += size_of(file)
        if file in expected:
            return bytes_read, i < 3
    return bytes_read, False

def size_of(file):
    return size.get(file, 0)

def full_text_search(question):
    scores = {file: sum(keyword.lower() in text[file].lower() for keyword in question["keywords"]) for file in files}
    scores = {file: score for file, score in scores.items() if score}
    bytes_read, hit = bytes_until_hit(scores, question["expected_files"])
    return bytes_read + 60 * len(scores), hit

def index_search(question):
    index_path = os.path.join(BRAIN, "knowledge-base", "index-catalog.md")
    if not os.path.exists(index_path): return None, None
    index_lines = {}
    for line in open(index_path, encoding="utf-8"):
        match = re.search(r"\]\(([^)]+\.md)\)", line)
        if match:
            file = os.path.normpath(os.path.join("knowledge-base", match.group(1)))
            if not file.startswith(NAVIGATION_PAGES): index_lines[file] = line
    scores = {file: sum(keyword.lower() in line.lower() for keyword in question["keywords"]) for file, line in index_lines.items()}
    scores = {file: score for file, score in scores.items() if score}
    bytes_read, hit = bytes_until_hit(scores, question["expected_files"])
    return sum(len(index_lines[file].encode()) for file in scores) + bytes_read, hit

total_full_text = total_index = 0; hits_full_text = hits_index = 0
print(f"{'câu':4} {'cũ byte':>9} {'trúng':>5} | {'chỉ mục':>9} {'trúng':>5}")
for i, question in enumerate(QUESTIONS, 1):
    bytes_full_text, hit_full_text = full_text_search(question); bytes_index, hit_index = index_search(question)
    total_full_text += bytes_full_text; hits_full_text += hit_full_text
    if bytes_index is not None: total_index += bytes_index; hits_index += hit_index
    print(f"{i:<4} {bytes_full_text:>9} {'✓' if hit_full_text else '✗':>5} | {bytes_index if bytes_index is not None else '-':>9} {('✓' if hit_index else '✗') if bytes_index is not None else '-':>5}")
print(f"Tổng cũ: {total_full_text} byte, trúng {hits_full_text}/10")
if total_index: print(f"Tổng chỉ mục: {total_index} byte, trúng {hits_index}/10, giảm {100 - 100 * total_index // total_full_text}%")
