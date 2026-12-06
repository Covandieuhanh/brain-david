#!/usr/bin/env python3
"""Đo tỷ lệ tương phản giữa hai màu theo chuẩn tiếp cận nội dung web.

Cách dùng:
    python3 -I measure-color.py [--minimum 4.5] "#666D80" "#F6F5F1" ["#MÀU_TRÊN" "#MÀU_NỀN" ...]

Mỗi cặp in một dòng kèm tỷ lệ. Lệnh trả mã thoát 1 khi có cặp thấp hơn ngưỡng `--minimum`.
Ngưỡng mặc định 4.5 dành cho chữ thường. Dùng `--minimum 3` cho chữ lớn (từ 24 điểm ảnh, hoặc từ 18,67 điểm ảnh khi chữ đậm),
biểu tượng, viền ô nhập và dấu tiêu điểm. Chỉ nhận màu đặc dạng #RRGGBB hoặc #RGB; màu có độ trong phải được trộn với nền trước khi đo."""
import argparse
import re
import sys

COLOR_PATTERN = re.compile(r'#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})')


def read_color(color_code):
    match = COLOR_PATTERN.fullmatch(color_code)
    if not match:
        sys.exit(f'Màu "{color_code}" không đúng dạng #RRGGBB hoặc #RGB. Màu có độ trong phải được trộn với nền trước khi đo.')
    digits = match.group(1)
    if len(digits) == 3:
        digits = ''.join(digit * 2 for digit in digits)
    return [int(digits[index:index + 2], 16) / 255 for index in (0, 2, 4)]


def relative_luminance(color_code):
    linear = [channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4 for channel in read_color(color_code)]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(first_color, second_color):
    lighter, darker = sorted((relative_luminance(first_color), relative_luminance(second_color)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def main():
    parser = argparse.ArgumentParser(description='Đo tỷ lệ tương phản giữa từng cặp màu.')
    parser.add_argument('--minimum', type=float, default=4.5, help='ngưỡng phải đạt: 4.5 cho chữ thường, 3 cho chữ lớn và phần không phải chữ')
    parser.add_argument('colors', nargs='+', help='từng cặp màu: màu chữ hoặc màu hình, rồi màu nền liền kề')
    arguments = parser.parse_intermixed_args()
    if not 1 <= arguments.minimum <= 21:
        sys.exit('Ngưỡng --minimum phải nằm trong khoảng từ 1 tới 21, vì tỷ lệ tương phản chỉ có trong khoảng đó.')
    if len(arguments.colors) % 2:
        sys.exit('Cần truyền đủ từng cặp màu: màu chữ hoặc màu hình, rồi màu nền liền kề.')
    failed = False
    for first_color, second_color in zip(arguments.colors[0::2], arguments.colors[1::2]):
        ratio = contrast_ratio(first_color, second_color)
        passed = ratio >= arguments.minimum
        failed = failed or not passed
        print(f'{first_color} trên {second_color}: {ratio:.3f} trên 1, {"đạt" if passed else "CHƯA ĐẠT"} ngưỡng {arguments.minimum:g} trên 1')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
