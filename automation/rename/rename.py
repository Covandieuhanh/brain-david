#!/usr/bin/env python3
"""RENAME (quy trình đặt tên và đổi tên, mã A11, tách hai lớp ngôn ngữ): đổi mọi tên máy đọc sang tiếng Anh theo một bảng duy nhất.
  rename.py <bảng .md> <thư mục> [<thư mục> …] [--apply] [--report <file>]
--names-only: chỉ đổi tên tệp và thư mục, không sửa nội dung (dữ liệu riêng của David, ví dụ sổ nhớ).
Không có --apply thì chỉ XEM TRƯỚC: in số tệp đổi tên, số tệp đổi nội dung, chỗ trùng tên (dừng nếu có), mẫu thay đổi.

Bảng (knowledge-base/rename-table.md): mỗi dòng `| tên cũ | tên mới | nghĩa tiếng Việt |`.
  · Tên có dấu gạch nối hoặc gạch dưới: thay ở MỌI chỗ là một "từ máy" trọn vẹn (tên file, thư mục, chuỗi trong mã, cờ dòng lệnh).
  · Tên một từ (không gạch nối): chỉ thay khi đứng trong đường dẫn (cạnh dấu /) hoặc trước đuôi file (.js, .py, …), để không can thiệp vào câu văn.
  · Tên tệp có hậu tố số (anh-bia-228.jpg): đổi phần trước hậu tố theo bảng; trong nội dung chỉ đổi khi hậu tố là ngày đủ (tong-hop-2026-11-14).
  · Dòng có dấu / ở cột tên cũ: đổi riêng một đường dẫn (ưu tiên hơn đổi theo từng phần).
  · Dòng có chữ keep-old-name: giữ nguyên (cố ý nói tới tên cũ, ví dụ lệnh chuyển máy cũ).
  · Tiền tố: tap- → episode-, xem-nhanh- → preview-, hl- → highlight-, buoi-tap- → session-; phần tên tập sau tiền tố cũng dịch
    theo bảng (kèm hậu tố ngày, số, mã clip -A);
    thiet-bi- → device- (ghi nhớ chỉ đúng cho một thiết bị).
Vùng được bảo vệ (không đổi): tên repo trên GitHub, nhãn lịch launchd (com.david.*), thư mục trạng thái của bot và của từng AI (~/.claude/…, ~/.local/share/…, channels/…).
Chỉ dùng thư viện chuẩn của Python.
"""
import os, re, sys
from pathlib import Path

EXTENSIONS_PATTERN = 'js|jsx|mjs|ts|tsx|py|sh|json|md|txt|html|css|png|jpg|jpeg|webp|svg|mp3|wav|m4a|mp4|mov|srt|vtt|swift|env|toml|yml|yaml|pdf|docx|pptx|tsv|csv|gif'
TEXT_EXTENSIONS = {'.md', '.py', '.sh', '.mjs', '.js', '.jsx', '.ts', '.tsx', '.json', '.txt', '.html', '.css', '.swift', '.env',
           '.toml', '.yml', '.yaml', '.plist', '.srt', '.vtt', '.tsv', '.csv', '.gitignore', ''}
SKIPPED_DIRECTORIES = {'.git', 'node_modules', '__pycache__', '.venv', 'DaVinci Resolve', 'TV', '.Trash', '.remotion', '.cache'}   # .remotion và .cache: bộ nhớ đệm của thư viện ngoài, tên do thư viện đặt
# Vùng không đổi: thư mục khoá bot (~/.claude/channels/…), thư mục riêng của Claude (projects, backups), nhãn lịch com.david.*,
# tên repo GitHub và địa chỉ web bên ngoài. Thư mục riêng của David (~/Documents/1-…, 2-…) đổi theo bảng như mọi nơi (David 29/11/2026).
PROTECTED_PATTERN = re.compile(r"com\.david\.[a-z0-9.-]+|channels/[a-z0-9-]+"
                    r"|\.(?:bo-nao|brain)-david/[^\s'\"`)]*|\.claude/(?:channels|projects|backups)[^\s'\"`)]*"
                    r"|bo-nao-\((?:david|veltrix)[^)]*\)|(?:bo-nao-david|brain-david)(?:-mac)?|Covandieuhanh/[A-Za-z0-9._-]+|https?://(?!github\.com/Covandieuhanh/(?:bo-nao|brain)-david)[^\s)\]>'\"`]+")
PREFIXES = [('xem-nhanh-', 'preview-'), ('tap-', 'episode-'), ('hl-', 'highlight-'), ('thiet-bi-', 'device-'), ('buoi-tap-', 'session-'), ('buoi-episode-', 'session-')]   # keep-old-name
# Tiền tố tên tập (đã là tiếng Anh): phần tên tập phía sau cũng dịch theo bảng (David 29/11/2026: mọi tên máy chạm tới đều tiếng Anh)
EPISODE_PREFIXES = ('episode-', 'preview-', 'highlight-', 'session-')
SKIPPED_PATH_PARTS = ('/automation/rename/', 'check-two-layer-language.py')   # tài liệu về chính việc đổi tên: nói tới tên cũ có chủ đích
SKIPPED_FILE_NAMES = ('rename-table.md', 'bang-doi-ten.md', 'rename.py', 'doi-ten.py')   # bảng và chính công cụ: giữ tên cũ
WORD_PATTERN = re.compile(r'(?<![A-Za-z0-9])[a-z0-9]+(?:[-_][a-z0-9]+)*(?![A-Za-z0-9])')


def read_table(table_file):
    words, paths, meanings = {}, {}, {}
    for line in open(table_file, encoding='utf-8'):
        cells = [cell.strip().strip('`') for cell in line.strip().strip('|').split('|')]
        if len(cells) < 2 or not cells[0] or cells[0] in ('Tên cũ', '---') or set(cells[0]) <= {'-'}:
            continue
        if 'keep-old-name' in line:
            continue
        old, new = cells[0], cells[1]
        target = paths if '/' in old else words
        if old in target and target[old] != new:
            sys.exit(f'⛔ bảng có hai tên mới cho "{old}": {target[old]} và {new}')
        target[old] = new
        meanings[old] = cells[2] if len(cells) > 2 else ''
    return words, paths


def make_replacers(words):
    def rename_word(word, is_file_name=False):
        if word in words:
            return words[word]
        # hậu tố: tên tệp đổi phần trước mọi hậu tố số (anh-bia-228 → thumbnail-228); nội dung chỉ đổi khi hậu tố là ngày đủ
        # (tong-hop-2026-11-14 → digest-2026-11-14), để không can thiệp vào tên thẻ git, ví dụ trong tài liệu
        match = re.fullmatch(r'(.+?)((?:-\d+)+)' if is_file_name else r'(.+?)(-\d{4}-\d{2}-\d{2})', word)
        if match and match.group(1) in words:
            return words[match.group(1)] + match.group(2)
        for old, new in PREFIXES:
            if word.startswith(old) and len(word) > len(old):
                return rename_word(new + word[len(old):], is_file_name)
        for episode_prefix in EPISODE_PREFIXES:
            if word.startswith(episode_prefix) and len(word) > len(episode_prefix):
                rest = word[len(episode_prefix):]
                if rest in words:
                    return episode_prefix + words[rest]
                match = re.fullmatch(r'(.+?)((?:-[0-9a-z]*\d[0-9a-z]*|-[A-Z])+)', rest)   # hậu tố ngày, số, mã clip (-2511, -2026-11-14, -v2, -A)
                if match and match.group(1) in words:
                    return episode_prefix + words[match.group(1)] + match.group(2)
        return word
    single_words = {key: value for key, value in words.items() if '-' not in key and '_' not in key}
    single_word_pattern = re.compile(r'(?<![A-Za-z0-9_.-])(' + '|'.join(sorted(map(re.escape, single_words), key=len, reverse=True)) +
                        r')(?=/|\.(?:' + EXTENSIONS_PATTERN + r')\b)|(?<=/)(' + '|'.join(sorted(map(re.escape, single_words), key=len, reverse=True)) +
                        r')(?![A-Za-z0-9_-])') if single_words else None
    bare_prefix_pattern = re.compile(r'(?<![A-Za-z0-9_-])(xem-nhanh|thiet-bi|tap|hl)-(?=[^a-z0-9]|$)')

    def replace_segment(text):
        text = WORD_PATTERN.sub(lambda match: rename_word(match.group(0)) if ('-' in match.group(0) or '_' in match.group(0)) else match.group(0), text)
        if single_word_pattern:
            def rename_single(match):
                separators = ' \t\n()[]<>`\'"'      # cụm = đoạn liền giữa các dấu ngăn; link Markdown [chữ có dấu](đường/dẫn) vẫn là đường dẫn
                start = max(text.rfind(separator, 0, match.start()) for separator in separators) + 1
                end = min([position for position in (text.find(separator, match.end()) for separator in separators) if position >= 0] or [len(text)])
                if any(ord(character) > 127 for character in text[start:end]):     # câu văn tiếng Việt ("đọc/ghi"): không phải đường dẫn
                    return match.group(0)
                return single_words[match.group(1) or match.group(2)]
            text = single_word_pattern.sub(rename_single, text)
            def rename_module(match):   # import ghi → import record as ghi (giữ tên biến trong mã); from ghi import → from record import
                new = single_words.get(match.group(3), match.group(3)).replace('-', '_')
                if new == match.group(3):
                    return match.group(0)
                return match.group(1) + new + ('' if match.group(2).strip() == 'from' else ' as ' + match.group(3))
            text = re.sub(r'(?m)^(\s*(from|import)\s+)([a-z0-9_]+)(?=\s*$|\s+import\b)', rename_module, text)
        text = bare_prefix_pattern.sub(lambda match: dict((old[:-1], new) for old, new in PREFIXES)[match.group(1)], text)
        return text

    def replace(text):
        if 'keep-old-name' in text:       # dòng có chữ keep-old-name: cố ý giữ tên cũ (bí danh lệnh cũ, thư mục riêng của David)
            return ''.join(line if 'keep-old-name' in line else replace(line) for line in text.splitlines(keepends=True))
        out, i = [], 0
        for match in PROTECTED_PATTERN.finditer(text):
            out.append(replace_segment(text[i:match.start()])); out.append(match.group(0)); i = match.end()
        out.append(replace_segment(text[i:]))
        return ''.join(out)

    def new_name(name):
        if name.startswith('.'):          # tệp, thư mục ẩn (.trang-thai): đổi phần sau dấu chấm như mọi tên khác
            return '.' + new_name(name[1:]) if len(name) > 1 else name
        if name.startswith('_') and len(name) > 1:   # thư mục đặt đầu danh sách (_session-…, _content-catalog): đổi phần sau dấu gạch dưới
            return '_' + new_name(name[1:])
        stem, _, extension = name.partition('.')
        new = stem if stem in ('',) else (words[stem] if stem in words else rename_word(stem, True) if ('-' in stem or '_' in stem) else words.get(stem, stem))
        return new + ('.' + extension if extension else '')
    return replace, new_name


def walk_directory(root):
    for directory, subdirectories, files in os.walk(root, topdown=True):
        subdirectories[:] = [subdirectory for subdirectory in subdirectories if subdirectory not in SKIPPED_DIRECTORIES]
        yield directory, subdirectories, files


def is_text_file(path):
    if path.suffix.lower() not in TEXT_EXTENSIONS and path.name not in ('.gitignore', 'Makefile'):
        return False
    try:
        return path.stat().st_size < 3_000_000 and not path.is_symlink()
    except OSError:
        return False


def main(arguments):
    apply = '--apply' in arguments
    names_only = '--names-only' in arguments
    report_path = arguments[arguments.index('--report') + 1] if '--report' in arguments else None
    positional = [argument for argument in arguments if not argument.startswith('--') and argument != report_path]
    if len(positional) < 2:
        sys.exit(__doc__)
    words, paths = read_table(positional[0])
    replace, new_name = make_replacers(words)
    renames, content_changes, samples, targets = [], [], [], {}
    for root in map(lambda argument: Path(os.path.expanduser(argument)).resolve(), positional[1:]):
        for directory, subdirectories, files in walk_directory(root):
            directory_path = Path(directory)
            for name in files + subdirectories:
                path = directory_path / name
                relative = str(path.relative_to(root))
                new = paths.get(relative) or new_name(name)
                if new != name:
                    renames.append((path, root / new if '/' in new else path.with_name(new)))
                if name in files and not names_only and name not in SKIPPED_FILE_NAMES and not any(part in str(path) for part in SKIPPED_PATH_PARTS) and is_text_file(path):
                    try:
                        text = path.read_text(encoding='utf-8')
                    except (UnicodeDecodeError, OSError):
                        continue
                    new_text = replace(text)
                    if new_text != text:
                        content_changes.append((path, new_text))
                        if len(samples) < 40:
                            for old_line, new_line in zip(text.splitlines(), new_text.splitlines()):
                                if old_line != new_line:
                                    samples.append(f'{path}: {old_line.strip()[:90]}  →  {new_line.strip()[:90]}'); break
    for old, new in renames:
        targets.setdefault(new, []).append(old)
    conflicts = {target: sources for target, sources in targets.items() if len(sources) > 1 or (target.exists() and target not in [old for old, _ in renames])}
    report_lines = [f'Đổi tên: {len(renames)} tệp và thư mục · đổi nội dung: {len(content_changes)} tệp · trùng tên: {len(conflicts)}']
    for target, sources in list(conflicts.items())[:30]:
        report_lines.append(f'  ⛔ trùng: {target} ← ' + ', '.join(map(str, sources)))
    report_lines.append('Mẫu thay đổi nội dung:'); report_lines += ['  ' + sample for sample in samples]
    report_lines.append('Mẫu đổi tên:'); report_lines += [f'  {old} → {new.name}' for old, new in renames[:40]]
    if report_path:
        Path(report_path).write_text('\n'.join(report_lines[:3]) + '\n' + '\n'.join(f'{old} → {new}' for old, new in renames) + '\n', encoding='utf-8')
    print('\n'.join(report_lines))
    if conflicts:
        sys.exit('⛔ có trùng tên: sửa bảng rồi chạy lại (không đổi gì)')
    if not apply:
        print('(xem trước: chưa đổi gì; thêm --apply để đổi)'); return
    for path, new_text in content_changes:              # nội dung trước, theo đường dẫn cũ
        path.write_text(new_text, encoding='utf-8')
    for old, new in sorted(renames, key=lambda pair: -len(pair[0].parts)):   # sâu trước, thư mục cha sau
        os.rename(old, new)
    print(f'✓ đã đổi {len(renames)} tên, {len(content_changes)} tệp nội dung')


if __name__ == '__main__':
    main(sys.argv[1:])
