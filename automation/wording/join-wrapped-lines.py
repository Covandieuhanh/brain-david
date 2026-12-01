#!/usr/bin/env python3
"""Nối dòng bị ngắt giữa câu trong tệp Markdown của bộ não, để mỗi dòng là trọn câu và đứng riêng vẫn hiểu được.

Luật nguồn: quy trình viết lời văn tự đủ nghĩa (mã A13), chuẩn người đọc trong automation/wording/README.md:
một câu không được ngắt sang dòng mới giữa chừng, vì dòng sau đứng riêng thành câu cụt.

Một dòng được coi là phần tiếp của câu ở dòng trên khi đủ cả ba điều:
  · dòng đó (thụt đầu dòng hay không) bắt đầu bằng chữ thường, dấu ngoặc mở, dấu ngoặc kép hoặc dấu nháy ngược,
    không phải mục danh sách mới;
  · dòng trên là văn bản (mục danh sách, mục đánh số hoặc câu thường), không kết thúc bằng dấu chấm, dấu hai chấm,
    dấu chấm phẩy, dấu chấm hỏi, dấu chấm than hoặc dấu ngoặc đóng;
  · cả hai dòng nằm ngoài khối mã, ngoài bảng và ngoài phần đầu tệp skill (YAML giữa hai dòng ---).
Markdown hiển thị hai dòng nối như một đoạn, nên nối lại không đổi cách hiển thị.
Bỏ qua: sổ quyết định (changelog), dự án trong projects/, tài liệu nguồn ngoài (references/ccl) và skill trang cuộn
(skills/scroll-page-design, mã và tài liệu của tác giả ngoài).

Cách dùng:
  python3 -I automation/wording/join-wrapped-lines.py           liệt kê số dòng bị ngắt giữa câu, mã thoát 1 khi còn
  python3 -I automation/wording/join-wrapped-lines.py --apply   nối các dòng đó
"""
import os
import re
import subprocess
import sys

REPOSITORY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIPPED_PREFIXES = ('projects/', 'references/ccl/', 'skills/scroll-page-design/')
CONTINUATION = re.compile(r'^\s*(?![-*+] |\d+\. )[a-zà-ỹđ(“"`]')
TEXT_LINE = re.compile(r'^\s*(?:[-*+] |\d+\. |[A-Za-zÀ-ỹĐđ*`"“(\[])')
SENTENCE_END = re.compile(r'[.:;!?)]\s*$')


def markdown_files():
    paths = subprocess.run(['git', '-C', REPOSITORY, 'ls-files', '*.md'], capture_output=True, text=True).stdout.split('\n')
    return [path for path in paths if path and not path.startswith(SKIPPED_PREFIXES) and 'changelog' not in path]


def join_lines(lines):
    result = []
    inside_code = False
    joined = 0
    inside_header = bool(lines) and lines[0] == '---'
    for number, line in enumerate(lines):
        if inside_header:
            # Phần đầu tệp skill (YAML giữa hai dòng ---) giữ nguyên từng khoá trên một dòng.
            result.append(line)
            if number > 0 and line == '---':
                inside_header = False
            continue
        if line.lstrip().startswith('```'):
            inside_code = not inside_code
            result.append(line)
            continue
        previous = result[-1] if result else ''
        if (not inside_code and result and CONTINUATION.match(line) and previous.strip()
                and TEXT_LINE.match(previous) and not previous.lstrip().startswith('|')
                and not SENTENCE_END.search(previous)):
            result[-1] = previous.rstrip() + ' ' + line.strip()
            joined += 1
            continue
        result.append(line)
    return result, joined


def main():
    apply = '--apply' in sys.argv
    total = 0
    for path in markdown_files():
        full_path = os.path.join(REPOSITORY, path)
        if not os.path.exists(full_path):
            continue
        lines = open(full_path, encoding='utf-8').read().split('\n')
        result, joined = join_lines(lines)
        if joined:
            total += joined
            print(f'   {path}: {joined} dòng bị ngắt giữa câu')
            if apply:
                open(full_path, 'w', encoding='utf-8').write('\n'.join(result))
    if not total:
        print('✓ Dòng trọn câu: không còn câu nào bị ngắt sang dòng mới giữa chừng')
        return 0
    print(f'{"Đã nối" if apply else "⛔ Còn"} {total} dòng bị ngắt giữa câu.' + ('' if apply else ' Chạy lại với --apply để nối.'))
    return 0 if apply else 1


if __name__ == '__main__':
    sys.exit(main())
