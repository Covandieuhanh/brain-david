#!/usr/bin/env python3
"""Tạo bản mốc từng chữ theo trục thời gian của bản cuối từ phụ đề đã khớp tiếng (motion/src/captions.js).

Dùng khi dự án không có bản làm sạch (giữ trọn video, có mở đầu đại diện hoặc intro chèn trước nội dung chính),
nên chưa có `checks/cleanup/word-timestamps.srt` cho công cụ kiểm mốc chữ và bộ soát cảnh.
Không lấy mốc chữ của bản chép lời gốc (`checks/source/word-timestamps.srt`): bản đó có thể lệch vài giây so với tiếng,
còn phụ đề trong captions.js đã qua bước khớp tiếng.
Mỗi dòng phụ đề chia đều thời gian cho từng chữ theo độ dài chữ.

Cách dùng: python3 -I captions-to-word-timestamps.py <thư mục dự án 2-full-version>
"""
import os
import re
import sys


def format_time(seconds):
    milliseconds = round(seconds * 1000)
    hours, milliseconds = milliseconds // 3600000, milliseconds % 3600000
    minutes, milliseconds = milliseconds // 60000, milliseconds % 60000
    whole_seconds, milliseconds = milliseconds // 1000, milliseconds % 1000
    return f'{hours:02}:{minutes:02}:{whole_seconds:02},{milliseconds:03}'


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    project_directory = sys.argv[1]
    captions_path = os.path.join(project_directory, 'motion/src/captions.js')
    source_text = open(captions_path, encoding='utf-8').read()
    rows = re.findall(r'start:\s*([\d.]+),\s*end:\s*([\d.]+),\s*text:\s*"([^"]*)"', source_text)
    if not rows:
        sys.exit('Không đọc được dòng phụ đề nào trong ' + captions_path)
    words = []
    for start_text, end_text, line in rows:
        start, end = float(start_text), float(end_text)
        line_words = line.split()
        if not line_words:
            continue
        total_length = sum(len(word) + 1 for word in line_words)
        position = start
        for word in line_words:
            duration = (end - start) * (len(word) + 1) / total_length
            words.append((position, position + duration, word))
            position += duration
    output_directory = os.path.join(project_directory, 'checks/cleanup')
    os.makedirs(output_directory, exist_ok=True)
    output_path = os.path.join(output_directory, 'word-timestamps.srt')
    blocks = [f'{index + 1}\n{format_time(start)} --> {format_time(end)}\n{word}' for index, (start, end, word) in enumerate(words)]
    open(output_path, 'w', encoding='utf-8').write('\n\n'.join(blocks) + '\n')
    print(f'Đã ghi {len(words)} chữ từ {len(rows)} dòng phụ đề vào {output_path}')


if __name__ == '__main__':
    main()
