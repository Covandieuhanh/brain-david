#!/usr/bin/env python3
"""DỰNG ẢNH THEO KHUÔN NHẬN DIỆN: thumbnail kiểu A, ảnh bìa dọc D1 và D2, ảnh bài hằng ngày kiểu chính và kiểu phụ.

Cách dùng:
  python3 -I render-identity-image.py <khuôn> <ảnh thật> "<câu>" <tệp xuất .png> [--photo-height N] [--photo-left N] [--photo-top N]
         [--box-top N] [--frame-top N] [--strip-top N] [--strip "Tài chính|Thị trường|Con người"]

Khuôn: thumbnail-face-question (1280×720) · cover-vertical-hook-box (D1, 1080×1920) · cover-vertical-top-box-strip (D2, 1080×1920)
       · daily-post-question (ảnh bài kiểu chính, 1080×1350) · daily-post-quote-card (ảnh bài kiểu phụ, 1080×1350).
Câu: dấu "|" là xuống dòng; phần trong [ngoặc vuông] là chữ then chốt màu cam (trên khối cam, chữ then chốt vẫn là đen than theo luật tương phản).
Vị trí ảnh (chiều cao, lề trái, lề trên, tính bằng điểm ảnh) chỉnh tới khi mặt đúng vùng của khuôn; số đo mặc định lấy từ bản mẫu.
Lệnh chép khuôn và ảnh vào một thư mục tạm, điền chữ và giá trị nhận diện (dấu nhận diện và màu lấy từ skills/brand-guide/brand-tokens.json),
xuất bằng Chrome chạy ẩn, rồi xoá thư mục tạm.
Tệp xuất đuôi .jpg thì lệnh đổi sang JPG bằng ffmpeg; mọi lần xuất kèm bản thu nhỏ <tên>@160 (rộng 160 điểm ảnh) để soát trên điện thoại. Không có chuyển sắc, lớp phủ mờ dần hay làm mờ nền trong mọi khuôn.
"""
import argparse, html, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

template_directory = Path(__file__).resolve().parent
brand_tokens_file = template_directory.parents[2] / 'skills' / 'brand-guide' / 'brand-tokens.json'

# Kích thước khung và số đo mặc định của từng khuôn, lấy từ bản mẫu đã đo ngày 06/12/2026.
template_settings = {
    'thumbnail-face-question': {'size': (1280, 720), 'PHOTO_HEIGHT': 820, 'PHOTO_LEFT': 360, 'PHOTO_TOP': -50},
    'cover-vertical-hook-box': {'size': (1080, 1920), 'PHOTO_HEIGHT': 2150, 'PHOTO_LEFT': -1363, 'PHOTO_TOP': -280, 'BOX_TOP': 1080},
    'cover-vertical-top-box-strip': {'size': (1080, 1920), 'PHOTO_HEIGHT': 1270, 'PHOTO_LEFT': -604, 'PHOTO_TOP': -241,
                                     'FRAME_TOP': 644, 'STRIP_TOP': 1184},
    'daily-post-question': {'size': (1080, 1350), 'PHOTO_HEIGHT': 1450, 'PHOTO_LEFT': -660, 'PHOTO_TOP': -110},
    'daily-post-quote-card': {'size': (1080, 1350), 'PHOTO_HEIGHT': 1150, 'PHOTO_LEFT': -430, 'PHOTO_TOP': -110},
}


def sentence_to_html(sentence):
    # Đổi câu thành HTML: thoát ký tự, "|" thành xuống dòng, [chữ] thành chữ then chốt.
    escaped = html.escape(sentence)
    escaped = re.sub(r'\[(.+?)\]', r'<span class="accent">\1</span>', escaped)
    return escaped.replace('|', '<br>')


def find_chrome():
    # Tìm Chrome theo biến CHROME_BINARY, rồi đường dẫn thường gặp trên Mac và Linux.
    candidates = [os.environ.get('CHROME_BINARY', ''), '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                  shutil.which('google-chrome') or '', shutil.which('chromium') or '']
    for candidate in candidates:
        if candidate and os.access(candidate, os.X_OK):
            return candidate
    sys.exit('Không tìm thấy Chrome; đặt biến CHROME_BINARY.')


def main():
    parser = argparse.ArgumentParser(description='Dựng ảnh theo khuôn nhận diện.')
    parser.add_argument('template', choices=sorted(template_settings))
    parser.add_argument('photo')
    parser.add_argument('sentence')
    parser.add_argument('output')
    for name in ('photo-height', 'photo-left', 'photo-top', 'box-top', 'frame-top', 'strip-top'):
        parser.add_argument(f'--{name}', type=int)
    parser.add_argument('--strip', default='Tài chính|Thị trường|Con người')
    arguments = parser.parse_args()

    settings = dict(template_settings[arguments.template])
    width, height = settings.pop('size')
    for name in ('photo_height', 'photo_left', 'photo_top', 'box_top', 'frame_top', 'strip_top'):
        value = getattr(arguments, name)
        if value is not None:
            settings[name.upper()] = value

    photo = Path(arguments.photo).resolve()
    if not photo.is_file():
        sys.exit(f'Không thấy ảnh thật: {photo}')
    brand_tokens = json.loads(brand_tokens_file.read_text(encoding='utf-8'))

    page = (template_directory / f'{arguments.template}.html').read_text(encoding='utf-8')
    strip_labels = ''.join(f'<div class="label"><b>{index}</b>{html.escape(label)}</div>'
                           for index, label in enumerate(arguments.strip.split('|'), start=1))
    replacements = {'PHOTO': 'photo' + photo.suffix.lower(), 'TEXT': sentence_to_html(arguments.sentence),
                    'STRIP_LABELS': strip_labels, 'BRAND_SIGNATURE': html.escape(brand_tokens['signature'])}
    replacements.update({key: str(value) for key, value in settings.items()})
    page = re.sub(r'\{\{([A-Z_]+)\}\}', lambda match: replacements.get(match.group(1), match.group(0)), page)
    # Màu lấy từ tệp giá trị nhận diện, gắn thành biến CSS ngay đầu trang để khuôn chỉ gọi tên màu.
    colors = brand_tokens['colors']
    color_variables = (f":root{{--accent:{colors['accent']};--charcoal:{colors['charcoal']};"
                       f"--ink:{colors['ink']};--light-text:{colors['light_text']}}}")
    page = page.replace('<head>', f'<head><style>{color_variables}</style>', 1)
    leftover = re.findall(r'\{\{[A-Z_]+\}\}', page)
    if leftover:
        sys.exit(f'Khuôn còn ô chưa điền: {", ".join(sorted(set(leftover)))}')

    output = Path(arguments.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as working_directory:
        working = Path(working_directory)
        shutil.copy(template_directory / 'base.css', working / 'base.css')
        shutil.copy(photo, working / replacements['PHOTO'])
        (working / 'page.html').write_text(page, encoding='utf-8')
        screenshot = working / 'screenshot.png'
        subprocess.run([find_chrome(), '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        f'--window-size={width},{height}', '--virtual-time-budget=5000', f'--screenshot={screenshot}',
                        (working / 'page.html').as_uri()], check=True, capture_output=True)
        if output.suffix.lower() in ('.jpg', '.jpeg'):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(screenshot), '-q:v', '2', str(output)], check=True)
        else:
            shutil.copy(screenshot, output)
    small = output.with_name(f'{output.stem}@160{output.suffix}')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(output), '-vf', 'scale=160:-2', str(small)], check=True)
    print(f'Đã xuất {output} ({width}×{height}) và bản thu nhỏ {small.name}.')


if __name__ == '__main__':
    main()
