#!/usr/bin/env python3
"""DỰNG ẢNH THẺ BÀI HẰNG NGÀY cho trang Facebook (quy trình bài ảnh hằng ngày, skills/facebook-page/daily-image-posts.md).

Cách dùng: python3 -I render-card.py <thư mục bài> [--direction dark-copper|paper|split] [--output tên-tệp.png]
  Thư mục bài cần card.json gồm các khoá: industry_label, series_number, pain_title, solution_teaser
  (tuỳ chọn: pain_tag, solution_tag, contact_line, direction).
  Kết quả: image.png khổ 1080x1350 trong thư mục bài (hoặc tên tệp đặt bằng --output).
Chỉ dùng thư viện chuẩn của Python và Chrome (đặt biến CHROME_BINARY nếu Chrome nằm chỗ khác)."""
import html, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / 'card-template.html'
DIRECTIONS = ('dark-copper', 'paper', 'split')
DEFAULTS = {'pain_tag': 'Nỗi đau', 'solution_tag': 'Công nghệ và AI giải được', 'contact_line': 'Nhắn tin cho trang<br>để nhận cách làm chi tiết', 'direction': 'dark-copper'}


def keep_together(text):
    """Giữ số đi liền đơn vị ("22 giờ") và hai từ cuối câu trên cùng một dòng, để không có chữ mồ côi."""
    text = re.sub(r'(\d+) (?=\S)', '\\1\u00a0', text)
    return re.sub(r' (\S+)$', '\u00a0\\1', text.strip())


def find_chrome():
    candidates = [os.environ.get('CHROME_BINARY', ''), '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                  shutil.which('google-chrome') or '', shutil.which('chromium') or '', shutil.which('chrome') or '']
    for candidate in candidates:
        if candidate and os.access(candidate, os.X_OK):
            return candidate
    sys.exit('Không tìm thấy Chrome; đặt biến CHROME_BINARY.')


def main(arguments):
    if not arguments or arguments[0].startswith('-'):
        sys.exit(__doc__)
    post_folder = Path(arguments[0]).expanduser().resolve()
    content = {**DEFAULTS, **json.loads((post_folder / 'card.json').read_text(encoding='utf-8'))}
    output_name = 'image.png'
    if '--direction' in arguments:
        content['direction'] = arguments[arguments.index('--direction') + 1]
    if '--output' in arguments:
        output_name = arguments[arguments.index('--output') + 1]
    if content['direction'] not in DIRECTIONS:
        sys.exit(f'Hướng thiết kế phải là một trong: {", ".join(DIRECTIONS)}')
    missing = [key for key in ('industry_label', 'series_number', 'pain_title', 'solution_teaser') if not content.get(key)]
    if missing:
        sys.exit(f'card.json thiếu khoá: {", ".join(missing)}')
    keep_markup = {'contact_line'}
    page = TEMPLATE.read_text(encoding='utf-8').replace('{{DIRECTION}}', 'direction-' + content['direction'])
    for key in ('industry_label', 'series_number', 'pain_tag', 'pain_title', 'solution_tag', 'solution_teaser', 'contact_line'):
        value = str(content[key]) if key in keep_markup else html.escape(keep_together(str(content[key])))
        page = page.replace('{{' + key.upper() + '}}', value)
    with tempfile.TemporaryDirectory() as working_directory:
        page_file = Path(working_directory) / 'card.html'
        page_file.write_text(page, encoding='utf-8')
        output_file = post_folder / output_name
        command = [find_chrome(), '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                   '--window-size=1080,1350', '--virtual-time-budget=10000', f'--user-data-dir={working_directory}/profile',
                   f'--screenshot={output_file}', page_file.as_uri()]
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(f'Đã dựng {output_file}')


if __name__ == '__main__':
    main(sys.argv[1:])
