#!/usr/bin/env python3
"""KIỂM HAI LỚP NGÔN NGỮ (quy trình đặt tên và đổi tên, mã A11, David duyệt 29/11/2026: "đã chuẩn là chuẩn giống nhau hết từ máy đến drive"):
python3 -I automation/check-two-layer-language.py [--all]      (chạy trong post-task-review.sh và sync.sh; mã thoát 1 khi có lỗi chặn)

Hai lớp:
  · Lớp máy đọc (tên file, thư mục, script, tên script tạo ra, tên trên Drive, tên skill, cờ dòng lệnh): tiếng Anh chuẩn, viết đủ chữ.
    Bảng tên cũ → tên mới: knowledge-base/rename-table.md.
  · Lớp người đọc (luật, skill, hồ sơ, báo cáo, chú thích): tiếng Việt có dấu, viết đủ chữ, không viết tắt (AGENTS.md, luật ngôn ngữ chuẩn).
Công cụ chặn ba kiểu lỗi, chỉ ở phần vừa đổi (so với commit gần nhất; --all thì kiểm tên của mọi tệp):
  1. Tên tệp, thư mục mới, hoặc cờ dòng lệnh mới trong mã (--<tên cờ>), có từ chưa nằm trong từ vựng tên máy đọc
     (knowledge-base/machine-vocabulary.md). Từ tiếng Việt không dấu (cột tên cũ của bảng đổi tên) báo riêng để đặt tên tiếng Anh.
     Tên ghi nhớ riêng một thiết bị (tiền tố device-) không lên repo nên không kiểm phần sau tiền tố.
  2. Dòng văn bản mới trong tệp .md viết tiếng Việt không dấu (từ bốn từ quen thuộc trở lên, không có chữ có dấu).
  3. Dòng văn bản mới trong tệp .md dùng chữ viết tắt thường ngày ("vd.", "ko", "TB", "đc", "ntn").
Không kiểm: bảng đổi tên và công cụ đổi tên; câu văn trong tài liệu tham khảo và nghiên cứu (trích nguồn bên ngoài; tên tệp vẫn kiểm);
dòng có chữ keep-old-name (cố ý giữ tên cũ). Chỉ dùng thư viện chuẩn của Python.
"""
import os, re, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
RENAME_TABLE = os.path.join(REPO, 'knowledge-base', 'rename-table.md')
VOCABULARY_FILE = os.path.join(REPO, 'knowledge-base', 'machine-vocabulary.md')
SKIPPED_SENTENCE_PATHS = ('references/', 'research/')   # chỉ khi kiểm câu văn: trích nguồn bên ngoài; tên tệp thì kiểm mọi nơi
SKIPPED_FILES = ('knowledge-base/rename-table.md', 'knowledge-base/machine-vocabulary.md', 'automation/rename/rename.py', 'automation/check-two-layer-language.py')
CONTENT_PREFIXES = ()   # mọi tên đều tiếng Anh, kể cả sau episode- và device- (29/11/2026)
# Từ tiếng Việt viết không dấu hay gặp trong câu văn (không trùng từ tiếng Anh thông dụng)
UNACCENTED_WORDS = set('khong duoc nhung cua mot nguoi viec lam voi trong nay khi thi cac nhieu phai nen dang bang chua cung '
                'nhu sau truoc hoac neu vao ra theo tung moi rieng chung dung xong giao duyet kiem tao sua them bot '
                'video ban dau cuoi gio ngay tuan thang nam minh chi'.split()) - {'video', 'ban', 'dung', 'them', 'bot'}
ENGLISH_WORDS = set('chat can cat day man may mod ten the them than tin van gap cap bat con lap nap sat illus ban bot dung hang '
                'long tong tan dan sang kho lam thu mau goal han'.split())   # trùng từ tiếng Anh hoặc tên riêng: không coi là tiếng Việt
ABBREVIATIONS = re.compile(r'(?<![\w/.-])(vd\.|ko|TB|đc|ntn|mn|k0)(?![\w/.-])')
ACCENTED_LETTER = re.compile(r'[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]', re.I)


def vietnamese_words():
    """Từ tiếng Việt không dấu: các mảnh của cột tên cũ mà không xuất hiện trong cột tên mới (tên mới là tiếng Anh)."""
    old_parts, new_parts = set(), set()
    for line in open(RENAME_TABLE, encoding='utf-8'):
        cells = [cell.strip().strip('`') for cell in line.strip().strip('|').split('|')]
        if len(cells) < 2 or cells[0] in ('Tên cũ', '---') or set(cells[0]) <= {'-'}:
            continue
        old_parts |= set(re.split(r'[-_/.]', cells[0])); new_parts |= set(re.split(r'[-_/.]', cells[1]))
    return {token for token in old_parts - new_parts - ENGLISH_WORDS if len(token) >= 3 and token.isalpha()}


def vocabulary():
    """Các từ trong khối ```text của từ vựng tên máy đọc."""
    text = open(VOCABULARY_FILE, encoding='utf-8').read()
    block = text.split('```text', 1)[1].split('```', 1)[0] if '```text' in text else ''
    return set(block.split())


def words_of(name):
    """Tách một tên thành từ; bỏ số, mã băm, ngày, cỡ khung (1080x1920)."""
    return [token for token in re.split(r'[-_.\s]+', name.lower())
            if token and not re.fullmatch(r'\d+[a-z]{0,2}|[0-9a-f]{8,}|\d+x\d+|v\d+', token)]


GIT = ['git', '-C', REPO]


def git(*arguments):
    result = subprocess.run([*GIT, *arguments], capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else ''


def untracked(*patterns):
    return git('ls-files', '--others', '--exclude-standard', '--', *patterns).splitlines()


def skip_name(path):
    return path in SKIPPED_FILES or '/node_modules/' in path


def skip_sentence(path):
    return skip_name(path) or any(path.startswith(prefix) or ('/' + prefix) in path for prefix in SKIPPED_SENTENCE_PATHS)


def comparison_base():
    """Mốc so sánh: điểm chung với nhánh trên GitHub (gồm cả commit đã tạo mà chưa đẩy); không có nhánh trên thì HEAD."""
    base = git('merge-base', 'HEAD', '@{upstream}').strip()
    return base or 'HEAD'


def changed_files(all_files):
    if all_files:
        return [line for line in git('ls-files').splitlines() if os.path.exists(os.path.join(REPO, line))]
    changed = git('diff', '--name-only', '--diff-filter=AR', comparison_base()).splitlines()
    return changed + untracked()


def new_lines(patterns=('*.md',)):
    """{tệp .md: [(số dòng, nội dung)]} các dòng thêm mới so với HEAD (cả tệp chưa theo dõi)."""
    result, file, line_number = {}, None, 0
    for line in git('diff', '-U0', comparison_base(), '--', *patterns).splitlines():
        if line.startswith('+++ '):
            file = line[6:] if line.startswith('+++ b/') else None
        elif line.startswith('@@'):
            line_number = int(re.search(r'\+(\d+)', line).group(1)) - 1
        elif line.startswith('+') and file:
            line_number += 1; result.setdefault(file, []).append((line_number, line[1:]))
    for path in untracked(*patterns):
        try:
            result[path] = list(enumerate(open(os.path.join(REPO, path), encoding='utf-8').read().splitlines(), 1))
        except (OSError, UnicodeDecodeError):
            pass
    return result


def strip_code(line):
    """Bỏ mã nội dòng, link, đường dẫn: chỉ giữ câu văn."""
    line = re.sub(r'`[^`]*`', ' ', line)
    line = re.sub(r'\]\([^)]*\)', ']', line)
    return re.sub(r'\S*[/\\]\S*|https?://\S+', ' ', line)


def main():
    all_files = '--all' in sys.argv
    vietnamese = vietnamese_words()
    errors = []
    vocabulary_words = vocabulary()
    check(all_files, vietnamese, vocabulary_words, errors)
    if errors:
        print(f'⛔ Hai lớp ngôn ngữ: {len(errors)} chỗ chưa đúng:')
        print('\n'.join('  ' + error for error in errors[:60]))
        sys.exit(1)
    print('✓ Hai lớp ngôn ngữ: tên máy đọc bằng tiếng Anh, văn bản người đọc tiếng Việt có dấu, không viết tắt')


def check(all_files, vietnamese, vocabulary_words, errors):
    for path in changed_files(all_files):
        if skip_name(path):
            continue
        for part in path.split('/'):
            if part.lstrip('._').startswith(CONTENT_PREFIXES):
                break                                  # tên tập: nội dung của David, giữ nguyên phía sau
            unknown = [token for token in words_of(part) if token not in vocabulary_words]
            if unknown:
                vietnamese_found = [token for token in unknown if token in vietnamese]
                errors.append(f'{path}: tên "{part}" có từ ' + (f'tiếng Việt không dấu ({", ".join(vietnamese_found)}): đặt tên tiếng Anh đủ chữ, thêm dòng vào knowledge-base/rename-table.md'
                           if vietnamese_found else f'chưa có trong từ vựng ({", ".join(unknown)}): nếu là từ tiếng Anh đủ chữ thì thêm vào knowledge-base/machine-vocabulary.md, không thì đổi tên'))
                break
    for path, lines in new_lines(('*.py', '*.sh', '*.mjs', '*.js')).items():     # cờ dòng lệnh mới trong mã
        if skip_sentence(path):
            continue
        for line_number, line in lines:
            if 'keep-old-name' in line or re.search(r'#\s*external-tool\s*$', line):   # cờ của công cụ bên ngoài (chú thích cuối dòng): không đổi được
                continue
            for match in re.finditer(r'(?<![\w:(-])--([a-z][a-z0-9]*(?:-[a-z0-9]+)*)(?![a-z0-9-])(?!\s*:)', line):   # bỏ biến CSS (--bg: …, var(--bg))
                unknown = [token for token in words_of(match.group(1)) if token not in vocabulary_words]
                if unknown:
                    errors.append(f'{path}:{line_number}: cờ "--{match.group(1)}" có từ chưa có trong từ vựng ({", ".join(unknown)}): dùng từ tiếng Anh đủ chữ, thêm vào knowledge-base/machine-vocabulary.md nếu cần')
    for path, lines in new_lines().items():
        if skip_sentence(path):
            continue
        in_code_block = False
        for line_number, line in lines:
            if line.lstrip().startswith('```'):
                in_code_block = not in_code_block; continue
            if in_code_block or 'keep-old-name' in line:
                continue
            sentence = strip_code(line)
            words = re.findall(r'[a-zà-ỹđ]+', sentence.lower())
            if not ACCENTED_LETTER.search(sentence) and sum(token in UNACCENTED_WORDS for token in words) >= 4:
                errors.append(f'{path}:{line_number}: câu tiếng Việt viết không dấu → viết có dấu đủ chữ · {line.strip()[:100]}')
            match = ABBREVIATIONS.search(sentence)
            if match:
                errors.append(f'{path}:{line_number}: chữ viết tắt "{match.group(1)}" → viết đủ chữ (AGENTS.md, luật ngôn ngữ chuẩn) · {line.strip()[:100]}')


if __name__ == '__main__':
    main()
