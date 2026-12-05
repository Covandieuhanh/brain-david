#!/usr/bin/env python3
"""LỜI VĂN TỰ ĐỦ NGHĨA (David 29/11/2026: "từng ý nhỏ trong đó đứng riêng thì cũng phải hiểu được vấn đề đang truyền tải").
Tìm và thay các cách gọi tắt chỉ hiểu được khi có ngữ cảnh: mã điểm duyệt (Đ1 tới Đ4), mã quy trình đứng một mình (A11, B13),
số luật của AGENTS.md (luật 5), số tầng của trục tri thức (tầng 2), số khối của tư duy gốc (khối 3), số việc của skill (Việc 1),
số khối dựng video (khối 02 thành "khối làm sạch (khối 02)"), số mục của một tệp (`shared-rules.md` mục 8 thêm tên mục trong ngoặc kép: mục 8 "Quy trình chung").
  python3 -I automation/wording/standalone-wording.py            kiểm tệp mới hoặc vừa sửa so với GitHub; mã thoát 1 khi còn chỗ cần sửa
  python3 -I automation/wording/standalone-wording.py --all      kiểm mọi tệp đã lưu
  python3 -I automation/wording/standalone-wording.py --all --apply   thay bằng tên đầy đủ (xem lại bằng git diff)
Mã máy đọc vẫn giữ, nhưng đứng sau tên đầy đủ trong ngoặc: "quy trình đặt tên và đổi tên (mã A11)".
Không can thiệp vào: sổ ghi lịch sử (nhật ký, lưu trữ, tài liệu tham khảo, nghiên cứu), đường dẫn, giá trị trong ngoặc kép của JSON, cột mã
của bảng, dòng có chữ keep-old-name.
"""
import os, re, subprocess, sys

REPOSITORY_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PROCESS_NAMES = {
    'A1': 'quy trình đồng bộ bộ não với GitHub', 'A2': 'quy trình cài bộ não lên thiết bị mới',
    'A3': 'quy trình tự học và nhìn lại tuần', 'A4': 'quy trình nâng cấp bộ não',
    'A5': 'quy trình học, sửa và lưu thông tin vào bộ não', 'A6': 'quy trình giao kết quả cho David',
    'A7': 'quy trình làm rõ yêu cầu và trình kế hoạch bốn phần', 'A8': 'quy trình nghiên cứu hình mẫu',
    'A9': 'quy trình lập bảng giao việc', 'A10': 'quy trình phiếu việc', 'A11': 'quy trình đặt tên và đổi tên',
    'A12': 'quy trình độc lập thiết bị và AI', 'A13': 'quy trình viết lời văn tự đủ nghĩa',
    'B1': 'quy trình xử lý tài nguyên mới', 'B2': 'quy trình nhận liên kết hoặc tệp', 'B3': 'quy trình lọc nội dung',
    'B4': 'quy trình cắt và tách video theo hướng nghề', 'B5': 'quy trình dựng đoạn xem trước',
    'B6': 'quy trình dựng video tự quay', 'B7': 'quy trình dựng podcast thành video đồ hoạ', 'B8': 'quy trình cắt đoạn nổi bật',
    'B9': 'quy trình học từ video mẫu', 'B10': 'quy trình viết gói phát hành', 'B11': 'quy trình ghi nhận đã đăng',
    'B12': 'quy trình đọc số liệu sau khi đăng', 'B13': 'quy trình sửa video theo góp ý',
    'B14': 'quy trình dựng đoạn mở đầu thương hiệu', 'B15': 'quy trình dựng bản xem kho hiệu ứng',
    'B16': 'quy trình gom video theo video gốc và dọn máy',
    'C1': 'quy trình làm trang cuộn', 'C2': 'quy trình điều khiển trình duyệt',
    'E1': 'quy trình tổng hợp tin nhắn', 'E2': 'quy trình gom và đóng gói sản phẩm', 'E3': 'quy trình vận hành bot và lịch tự chạy',
}
APPROVAL_POINTS = {'Đ1': 'điểm duyệt kế hoạch bốn phần', 'Đ2': 'điểm chặn gửi tin, tài khoản và xoá',
        'Đ3': 'điểm duyệt thông tin về David', 'Đ4': 'điểm xác nhận hai lần khi yêu cầu khác quy trình'}
RULES = {'1': 'luật ngôn ngữ chuẩn', '2': 'luật bốn bước làm việc', '3': 'luật video đúng lời David',
        '4': 'luật không tự động vào mạng xã hội và quyền riêng tư', '5': 'luật xác nhận hai lần trước khi đổi quy trình',
        '6': 'luật một GitHub công khai giữ toàn bộ bộ não'}
LAYERS = {'0': 'trục', '1': 'nguyên lý', '2': 'quy trình', '3': 'dữ liệu'}
BLOCKS = {'1': 'Bóc tách', '2': 'Hành động', '3': 'Học và thay đổi', '4': 'Nghiên cứu và phát triển'}
LEARNING_TASKS = {'1': 'nhìn lại tuần', '2': 'học từ hình mẫu', '3': 'học thành skill', '4': 'nâng cấp bộ não'}
COLLECTION_TASKS = {'1': 'phân loại mỗi đêm', '2': 'đóng gói sáng thứ 6'}
VIDEO_MODULES = {'00': 'lọc nội dung', '01': 'chép lời', '02': 'làm sạch', '03': 'phụ đề', '04': 'khung hình', '05': 'tránh che người',
        '06': 'mở đầu', '07': 'cảnh minh hoạ', '08': 'kết', '09': 'âm thanh', '10': 'bộ nhận diện', '11': 'ghép cảnh',
        '12': 'sân khấu podcast', '13': 'chọn khoảnh khắc nổi bật', '14': 'thumbnail', '15': 'phát hành', '16': 'số liệu sau đăng',
        '17': 'dựng và kiểm tra', '19': 'đăng bài', '20': 'hộp thư và số liệu'}

LOG_FILES = ('knowledge-base/root-evidence-log.md', 'knowledge-base/rename-table.md', 'knowledge-base/machine-vocabulary.md',
      'projects/standardize-names.md', 'automation/rename/migrate-tickets.py', 'automation/wording/standalone-wording.py')
LOG_DIRECTORIES = ('/archive/', 'references/', 'research/', 'projects/upgrades/', 'projects/packaged/', 'projects/content-log/',
              'projects/continuous-learning/', 'node_modules/', '/reference-sources/', '/trial-run/')
RULE_FILES = ('AGENTS.md', 'knowledge-base/global-instructions.md', 'knowledge-base/david.md', 'process-tree.md',
            'skills/working-standards.md', 'knowledge-base/knowledge-axis.md', 'skills/shared-operating-procedure.md')
PROCESS_CODE_PATTERN = re.compile(r'(?<![\w/.-])(?:quy trình|lá) ([A-H]\d{1,2})\b(?!\.)')
SOURCE_CODE_EXTENSIONS = ('.py', '.sh', '.mjs', '.js', '.swift')
CHECKED_EXTENSIONS = ('.md', '.json', '.py', '.sh', '.mjs', '.html', '.txt')
CODE_ALTERNATION = '|'.join(sorted(PROCESS_NAMES, key=len, reverse=True))
CODE_PATTERN = re.compile(r'(?<![\w/.<"\'-])(?<!mã )(?:(lá|quy trình) )?(' + CODE_ALTERNATION + r')(?![\w"\'-]|\.json|\.md)')
RULE_PATTERN = re.compile(r'(?:(`?AGENTS(?:\.md)?`?) )?(?:luật|quy tắc) ([1-6])\b(?! trạng thái)')
LAYER_PATTERN = re.compile(r'(?<!đến )tầng ([0-3])(?:\s*[–-]\s*([0-3]))?(?!\s*\(| đến|\s*[–-])')
BLOCK_PATTERN = re.compile(r'\b(khối|Khối) ([1-4])\b(?! \(| [A-ZĐ])')
TASK_PATTERN = re.compile(r'\bViệc ([1-4])\b(?! \(| —| [–-] )')
VIDEO_MODULE_PATTERN = re.compile(r'(?<![(\w/-])([Kk])hối (' + '|'.join(VIDEO_MODULES) + r')(?![\d\w)–-]| \(|\.\d)')
SECTION_PATTERN = re.compile(r'(?P<file>\[?`?(?:\.\./|[\w.-]+/)*(?P<base>[\w-]+)(?P<extension>\.md)?`?\]?(?:\([^)\s]*\))?,?) mục (?P<number>\d+[a-z]?)(?![\w.–-]| \(| "| “)')
BARE_SECTION_PATTERN = re.compile(r'(?<![\w`\]).])(?<!\.md )(?<!\.md` )([Mm])ục (\d+[a-z]?)(?![\w.–-]| \(| "| “)')
_markdown_index = {}
_heading_cache = {}


def markdown_index():
    """Bảng tên gốc của tệp (không đuôi .md) thành đường dẫn, bỏ sổ ghi lịch sử; tên trùng nhau thì không dùng."""
    if not _markdown_index:
        paths = subprocess.run(['git', '-C', REPOSITORY_ROOT, 'ls-files', '*.md'], capture_output=True, text=True).stdout.split()
        for path in paths:
            if is_log_file(path):
                continue
            base = os.path.basename(path)[:-3]
            _markdown_index[base] = None if base in _markdown_index else path
    return _markdown_index


def section_heading(path, number):
    """Tên của mục có số thứ tự đó trong tệp (tiêu đề "## 8. Quy trình chung" thành "Quy trình chung"); không có thì trả None."""
    if path not in _heading_cache:
        headings = {}
        try:
            for line in open(os.path.join(REPOSITORY_ROOT, path), encoding='utf-8'):
                match = re.match(r'#{2,4} (\d+[a-z]?)[.:]? (.+)', line)
                if match and match.group(1) not in headings:
                    title = re.split(r' \(|`| — |: ', match.group(2).strip())[0].strip(' :—-*')
                    headings[match.group(1)] = title if len(title) <= 70 else title[:70].rsplit(' ', 1)[0]
        except OSError:
            pass
        _heading_cache[path] = headings
    return _heading_cache[path].get(number)


def module_section(module, number):
    """Tên mục trong README của một khối dựng video."""
    for directory in os.listdir(os.path.join(REPOSITORY_ROOT, 'skills', 'video-production', 'modules')):
        if directory.startswith(module + '-'):
            return section_heading(f'skills/video-production/modules/{directory}/README.md', number)
    return None


def name_sections(text, path):
    """Thêm tên mục sau "mục N": "`shared-rules.md` mục 8" thành "`shared-rules.md` mục 8 (Quy trình chung)"."""
    index = markdown_index()

    def named(match):
        target = index.get(match.group('base'))
        heading = section_heading(target, match.group('number')) if target else None
        return f'{match.group(0)} "{heading}"' if heading else match.group(0)
    text = SECTION_PATTERN.sub(named, text)
    if not re.search(r'\.md\b|`[\w-]+`', text):   # "mục N" đứng một mình: chỉ trỏ vào chính tệp khi dòng không nhắc tệp nào khác
        text = BARE_SECTION_PATTERN.sub(lambda match: f'{match.group(0)} "{section_heading(path, match.group(2))}"'
                                        if section_heading(path, match.group(2)) else match.group(0), text)
    return text


def is_log_file(path):
    return path in LOG_FILES or any(directory in '/' + path for directory in LOG_DIRECTORIES) or path.endswith('changelog.md')


def replace_line(text, path):
    if 'keep-old-name' in text:
        return text
    table_match = re.match(r'(\s*\| (?:' + CODE_ALTERNATION + r') \|)(.*)', text)   # cột mã đầu bảng: giữ ô mã, các ô sau vẫn gọi đủ tên
    if table_match:
        return table_match.group(1) + replace_line(table_match.group(2), path)
    if path.endswith('.md'):
        text = name_sections(text, path)
    if path.endswith(SOURCE_CODE_EXTENSIONS):   # script: chỉ sửa chú thích và chuỗi chữ, không bao giờ can thiệp vào lệnh (bài học: "pv_mo B6" bị thay thành tên dài, 29/11/2026)
        parts = re.split(r'(#.*$|//.*$|"[^"\n]*"|\'[^\'\n]*\')', text)
        return ''.join(replace_segment(part, path) if part[:1] in '#/"\'' else part for part in parts)
    pattern = r'(`[^`]*`|"[^"]*")' if path.endswith('.json') else r'(`[^`]*`)'   # JSON: giữ giá trị trong ngoặc kép
    parts = re.split(pattern, text)
    return ''.join(part if part[:1] in '`"' and part[-1:] == part[:1] and len(part) > 1 else replace_segment(part, path) for part in parts)


def replace_segment(text, path):
    for code, name in APPROVAL_POINTS.items():   # "Điểm Đ1" → "Điểm duyệt …", không thành "Điểm điểm duyệt …"; không can thiệp vào đích liên kết (…Đ1…)
        text = re.sub(r'(?<![\w#/(-])(?:([Đđ])iểm )?' + code + r'(?![\w)-])',
                   lambda match: (name[0].upper() + name[1:]) if match.group(1) == 'Đ' else name, text)
    if True:
        text = CODE_PATTERN.sub(lambda match: f'{PROCESS_NAMES[match.group(2)]} (mã {match.group(2)})', text)
        text = re.sub(r'\((quy trình (?:(?!, mã)[^()])+) \(mã (\w+)\)', r'(\1, mã \2', text)   # "(lá A11, …)" → "(quy trình …, mã A11, …)"
    if path in RULE_FILES or 'AGENTS' in text:   # chỉ số luật của AGENTS.md; "luật 2 của trò chơi" ở tệp khác giữ nguyên
        text = RULE_PATTERN.sub(lambda match: (f'{match.group(1)}, ' if match.group(1) else '') + RULES[match.group(2)], text)
    text = LAYER_PATTERN.sub(lambda match: (f'tầng {match.group(1)} đến tầng {match.group(2)} ({", ".join(LAYERS[str(i)] for i in range(int(match.group(1)), int(match.group(2)) + 1))})'
                               if match.group(2) else f'tầng {match.group(1)} ({LAYERS[match.group(1)]})'), text)
    if 'root-thinking' in path or 'tư duy gốc' in text or 'root-thinking' in text or 'bốn khối' in text:
        text = BLOCK_PATTERN.sub(lambda match: f'{match.group(1)} {match.group(2)} ({BLOCKS[match.group(2)]})', text)
    text = VIDEO_MODULE_PATTERN.sub(lambda match: f'{match.group(1)}hối {VIDEO_MODULES[match.group(2)]} (khối {match.group(2)})'
                                    if not text[match.end():].lstrip().lower().startswith(VIDEO_MODULES[match.group(2)].split()[0]) else match.group(0), text)
    previous = None
    while previous != text:   # "khối 10, 14, 15": mọi khối trong danh sách đều gọi đủ tên
        previous = text
        text = re.sub(r'\(khối (\d\d)\)((?:, | và | hoặc )+)(' + '|'.join(VIDEO_MODULES) + r')(?![\d\w)–-])',
                      lambda match: f'(khối {match.group(1)}){match.group(2)}khối {VIDEO_MODULES[match.group(3)]} (khối {match.group(3)})', text)
    text = re.sub(r'\(khối (\d\d)\) mục (\d+[a-z]?)(?![\w.–-]| \(| "| “)', lambda match: match.group(0) + (   # "khối 00 mục 0b": tên mục lấy trong README của khối
        f' "{module_section(match.group(1), match.group(2))}"' if module_section(match.group(1), match.group(2)) else ''), text)
    task_names = COLLECTION_TASKS if ('productize' in path or 'productize' in text) else LEARNING_TASKS if ('continuous-learning' in path or 'continuous-learning' in text or 'restructure' in path) else None
    if task_names:
        text = TASK_PATTERN.sub(lambda match: f'Việc {match.group(1)} ({task_names[match.group(1)]})' if match.group(1) in task_names else match.group(0), text)
    # "lá" (một quy trình cụ thể trong cây quy trình): gọi đủ là "quy trình"
    text = text.replace('lá ROOT', 'quy trình gốc (mã ROOT)').replace('lá MONTAGE', 'quy trình ghép nhiều video (mã MONTAGE)')
    text = text.replace('bỏ lá héo', 'cắt bỏ phần không còn dùng').replace('nhánh, rồi lá', 'nhánh, rồi quy trình cụ thể')
    text = re.sub(r'(?<![\w/<])(?<!thuốc )([Ll])á(?![\w>])', lambda match: 'Quy trình' if match.group(1) == 'L' else 'quy trình', text)
    text = re.sub(r'mã quy trình (?=một|của|trong|ở)', 'mã quy trình ', text)
    text = text.replace('điểm duyệt điểm duyệt', 'điểm duyệt').replace('Điểm duyệt điểm duyệt', 'Điểm duyệt')   # "điểm Đ1" đã có chữ "điểm"
    return text.replace('quy trình quy trình', 'quy trình').replace('Quy trình quy trình', 'Quy trình')


def files_to_check(all_files):
    if all_files:
        paths = subprocess.run(['git', '-C', REPOSITORY_ROOT, 'ls-files'], capture_output=True, text=True).stdout.split()
    else:
        paths = subprocess.run(['git', '-C', REPOSITORY_ROOT, 'diff', '--name-only', 'origin/main'], capture_output=True, text=True).stdout.split()
        paths += subprocess.run(['git', '-C', REPOSITORY_ROOT, 'ls-files', '--others', '--exclude-standard'], capture_output=True, text=True).stdout.split()
    return sorted({path for path in paths if path.endswith(CHECKED_EXTENSIONS) and not is_log_file(path) and os.path.exists(os.path.join(REPOSITORY_ROOT, path))})


def main():
    all_files, apply = '--all' in sys.argv, '--apply' in sys.argv
    findings, changed_files = [], 0
    for path in files_to_check(all_files):
        full_path = os.path.join(REPOSITORY_ROOT, path)
        try:
            content = open(full_path, encoding='utf-8').read()
        except (OSError, UnicodeDecodeError):
            continue
        lines = content.split('\n'); new_lines, in_fence = [], False
        for line in lines:   # khối mã ``` … ```: giữ nguyên
            if line.lstrip().startswith('```'):
                in_fence = not in_fence; new_lines.append(line); continue
            new_lines.append(line if in_fence else replace_line(line, path))
        for i, (old_line, new_line) in enumerate(zip(lines, new_lines), 1):
            if old_line != new_line:
                findings.append(f'{path}:{i}: {old_line.strip()[:110]}')
            elif 'keep-old-name' not in old_line:   # mã quy trình chưa có trong bảng tên: người soát đặt tên rồi thêm vào PROCESS_NAMES
                for match in PROCESS_CODE_PATTERN.finditer(old_line):
                    if match.group(1) not in PROCESS_NAMES:
                        findings.append(f'{path}:{i}: mã {match.group(1)} chưa có tên đầy đủ trong bảng PROCESS_NAMES của công cụ')
        if apply and new_lines != lines:
            open(full_path, 'w', encoding='utf-8').write('\n'.join(new_lines)); changed_files += 1
    if apply:
        print(f'Đã thay {len(findings)} dòng trong {changed_files} tệp. Xem lại bằng git diff.')
        sys.exit(0)
    if findings:
        print(f'⛔ Lời văn tự đủ nghĩa: {len(findings)} dòng còn mã hoặc số cần gọi đủ tên (chạy --apply rồi đọc lại):')
        for finding in findings[:40]:
            print('  ' + finding)
        sys.exit(1)
    print('✓ Lời văn tự đủ nghĩa: không còn mã điểm duyệt, mã quy trình, số luật, số tầng, số khối dựng video, số mục đứng một mình')


if __name__ == '__main__':
    main()
