#!/usr/bin/env python3
"""ĐỔI TÊN THEO BẢNG TÊN ĐẦY ĐỦ (quy trình đặt tên và đổi tên, mã A11): dùng cho thư mục riêng của David, Drive, bộ não công ty, nơi tên do người đặt
(có dấu cách, dấu, chữ hoa) nên không tách được thành từng mảnh như rename.py.
  python3 -I automation/rename/rename-by-map.py <bảng.json> <thư mục>… [--content] [--skip <tên>]… [--apply]
Bảng là JSON {"tên cũ": "tên mới"}, khớp nguyên tên (thư mục) hoặc phần trước đuôi tệp; đuôi tệp giữ nguyên.
Khoá "thư mục cha/tên" thắng khoá "tên" (cùng tên, nghĩa khác theo chỗ: "slide-ban-xem/anh" là thư mục ảnh).
Bảng có tên người, tên tài liệu riêng nên để ngoài repo (ví dụ ~/.local/share/rename-personal/map.json).
Đổi từ trong ra ngoài; tên mới đã có thì báo trùng, không ghi đè. Ghi chú Obsidian: liên kết [[tên cũ]] trong tệp .md đổi theo.
--content: sửa cả chỗ nhắc tên cũ trong tệp chữ (mã, ghi chú) cho những tên vừa đổi: tên có gạch nối thay ở mọi chỗ,
tên một từ chỉ thay khi nằm trong đường dẫn (cạnh dấu /) hoặc kèm đuôi tệp; dòng có chữ keep-old-name giữ nguyên;
thư mục khoá bot (.claude/channels/…), nhãn lịch com.david.*, địa chỉ github.com giữ nguyên.
--skip <tên>: không đi vào thư mục mang tên đó (ngoại lệ có chủ đích, ví dụ thư mục ứng dụng ngoài).
Không đi vào: .git, node_modules, __pycache__, .obsidian, .venv. Mặc định chỉ xem trước; --apply mới đổi.
"""
import json, os, re, sys, unicodedata

SKIPPED_DIRECTORIES = {'.git', 'node_modules', '__pycache__', '.obsidian', '.venv'}
TEXT_EXTENSIONS = {'.md', '.js', '.ts', '.html', '.css', '.json', '.sh', '.py', '.txt', '.yml', '.yaml', '.plist'}


PROTECTED_PATTERN = re.compile(r'\.claude/(channels|projects|backups)/[^\s`"\')]*|com\.david\.[a-z-]+|github\.com/[^\s`"\')]*')   # thư mục khoá bot, nhãn lịch, địa chỉ ngoài: giữ nguyên


def rename_in_line(line, pairs):
    protected = []
    def cut_out(match):
        protected.append(match.group(0)); return f'\0{len(protected) - 1}\0'
    line = PROTECTED_PATTERN.sub(cut_out, line)
    line = rename_each_name(line, pairs)
    return re.sub(r'\0(\d+)\0', lambda match: protected[int(match.group(1))], line)


def rename_each_name(line, pairs):
    for old in sorted(pairs, key=len, reverse=True):
        new_name = pairs[old]
        if '-' in old or '.' in old:     # tên có gạch nối hoặc kèm đuôi tệp: thay ở mọi chỗ
            line = re.sub(r'(?<![A-Za-z0-9_.-])' + re.escape(old) + r'(?![A-Za-z0-9_-])', new_name, line)
        else:                           # tên một từ: chỉ thay khi nằm trong đường dẫn
            line = re.sub(r'(?<=/)' + re.escape(old) + r'(?=[/"\'`)\s]|$)', new_name, line)
            line = re.sub(r'(?<![A-Za-z0-9_./-])' + re.escape(old) + r'(?=/)', new_name, line)
    return line


def new_name_for(name, table, parent=''):
    name, parent = unicodedata.normalize('NFC', name), unicodedata.normalize('NFC', parent)   # macOS và Drive lưu tên có dấu dạng tách (NFD)
    if f'{parent}/{name}' in table:                # khoá "thư mục cha/tên": cùng một tên, nghĩa khác theo chỗ
        return table[f'{parent}/{name}']
    if name in table:
        return table[name]
    stem, extension = os.path.splitext(name)
    if extension and f'{parent}/{stem}' in table:
        return table[f'{parent}/{stem}'] + extension
    if extension and stem in table:
        return table[stem] + extension
    return None


def main():
    arguments = sys.argv[1:]
    skipped = set(SKIPPED_DIRECTORIES)
    while '--skip' in arguments:
        i = arguments.index('--skip'); skipped.add(unicodedata.normalize('NFC', arguments[i + 1])); del arguments[i:i + 2]
    positional = [argument for argument in arguments if not argument.startswith('--')]
    apply = '--apply' in sys.argv
    edit_content = '--content' in sys.argv
    if len(positional) < 2:
        print(__doc__); sys.exit(2)
    table = {unicodedata.normalize('NFC', key): value for key, value in json.load(open(positional[0], encoding='utf-8')).items() if key != value}
    renamed, conflicts, edited_file_count = [], [], 0
    for scan_root in positional[1:]:
        for directory, subdirectories, files in os.walk(scan_root, topdown=False):
            if any(unicodedata.normalize('NFC', part) in skipped for part in directory[len(scan_root):].split(os.sep)):
                continue
            for name in files + subdirectories:
                if unicodedata.normalize('NFC', name) in skipped:
                    continue
                new_name = new_name_for(name, table, os.path.basename(directory))
                if not new_name:
                    continue
                old_path, new_path = os.path.join(directory, name), os.path.join(directory, new_name)
                if os.path.exists(new_path) and not os.path.samefile(new_path, old_path):   # samefile: đổi chữ hoa thành thường trên ổ không phân biệt hoa thường
                    conflicts.append(f'{old_path} → {new_name}'); continue
                renamed.append((old_path, new_path))
                if apply:
                    os.rename(old_path, new_path)
        # cặp tên cũ → tên mới đã đổi trong lần quét này (dùng cho --content)
        pairs = {}
        for old_path, new_path in renamed:
            old_name, new_file_name = os.path.basename(old_path), os.path.basename(new_path)
            pairs[old_name] = new_file_name
            old_stem, old_extension = os.path.splitext(old_name)
            new_stem, new_extension = os.path.splitext(new_file_name)
            if old_extension and old_extension == new_extension:
                pairs.setdefault(old_stem, new_stem)
        # liên kết Obsidian [[tên ghi chú]]: chỉ đổi theo ghi chú .md đã đổi tên thật trong lần quét này (ghi chú bị trùng thì không)
        note_links = {os.path.splitext(os.path.basename(old_path))[0]: os.path.splitext(os.path.basename(new_path))[0]
                for old_path, new_path in renamed if old_path.endswith('.md')}
        # liên kết kiểu Obsidian trong ghi chú
        for directory, subdirectories, files in os.walk(scan_root):
            subdirectories[:] = [subdirectory for subdirectory in subdirectories if unicodedata.normalize('NFC', subdirectory) not in skipped]
            for name in files:
                is_markdown = name.endswith('.md')
                if not is_markdown and not (edit_content and os.path.splitext(name)[1] in TEXT_EXTENSIONS):
                    continue
                path = os.path.join(directory, name)
                try:
                    text = open(path, encoding='utf-8').read()
                except (OSError, UnicodeDecodeError):
                    continue
                new_text = re.sub(r'\[\[([^\]|#]+)', lambda match: '[[' + note_links.get(match.group(1).strip(), match.group(1)), text) if is_markdown else text
                if edit_content and pairs:
                    new_text = '\n'.join(line_text if 'keep-old-name' in line_text else rename_in_line(line_text, pairs) for line_text in new_text.split('\n'))
                if new_text != text:
                    edited_file_count += 1
                    if apply:
                        open(path, 'w', encoding='utf-8').write(new_text)
    for old_path, new_path in renamed[:40]:
        print(f'  {old_path} → {os.path.basename(new_path)}')
    print(f'Đổi tên: {len(renamed)} · sửa liên kết ghi chú: {edited_file_count} tệp · trùng tên: {len(conflicts)}')
    for conflict in conflicts[:20]:
        print('  TRÙNG ' + conflict)
    if not apply:
        print('(xem trước: chưa đổi gì; thêm --apply để đổi)')
    sys.exit(1 if conflicts else 0)


if __name__ == '__main__':
    main()
