#!/usr/bin/env python3
"""Bộ kiểm tên trong mã: chặn tên viết tắt hoặc tên tiếng Việt không dấu trong mã của bộ não.

Luật nguồn: quy trình đặt tên và đổi tên (mã A11), mục "Tên trong mã" trong automation/rename/README.md.
Mọi tên trong mã (tên biến, tên hàm, tên khoá, tên thuộc tính, tên lớp giao diện, tên biến giao diện) phải ghép từ
từ tiếng Anh đầy đủ. Bộ kiểm tách từng tên thành các từ (theo chữ hoa, gạch dưới, gạch nối) rồi tra mỗi từ trong:
  · từ điển tiếng Anh của hệ điều hành (/usr/share/dict/words, có thì dùng),
  · từ vựng tên máy đọc (knowledge-base/machine-vocabulary.md),
  · danh sách tên ngoài được giữ (automation/wording/code-name-allowlist.txt: từ khoá ngôn ngữ, thư viện, lệnh hệ thống).
Chuỗi văn bản và chú thích không bị kiểm (chú thích viết tiếng Việt có dấu theo luật ngôn ngữ chuẩn).
Skill trang cuộn (skills/scroll-page-design) là mã của tác giả ngoài có giấy phép riêng nên được bỏ qua.

Cách dùng:
  python3 -I automation/wording/check-code-names.py            kiểm tệp mã đã đổi so với bản trên GitHub
  python3 -I automation/wording/check-code-names.py --all      kiểm mọi tệp mã trong bộ não
  python3 -I automation/wording/check-code-names.py --all --details   in từng tệp và dòng có từ chưa đạt
Mã thoát 0 khi đạt, 1 khi còn từ chưa đạt.
"""
import collections
import os
import re
import subprocess
import sys

REPOSITORY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CODE_EXTENSIONS = ('.py', '.js', '.jsx', '.mjs', '.sh', '.css', '.html', '.swift')
SKIPPED_PATHS = ('skills/scroll-page-design/',)
IDENTIFIER = re.compile(r'[A-Za-z_$][A-Za-z0-9_$-]*')
SUFFIXES = (('ies', 'y'), ('es', ''), ('s', ''), ('ed', ''), ('ed', 'e'), ('ing', ''), ('ing', 'e'),
            ('er', ''), ('er', 'e'), ('ers', ''), ('est', ''), ('ly', ''), ('able', ''), ('ness', ''))


def git(*arguments):
    return subprocess.run(['git', '-C', REPOSITORY, *arguments], capture_output=True, text=True).stdout


def known_words():
    words = set()
    if os.path.exists('/usr/share/dict/words'):
        words |= {line.strip().lower() for line in open('/usr/share/dict/words', encoding='utf-8', errors='ignore')}
    vocabulary_path = os.path.join(REPOSITORY, 'knowledge-base', 'machine-vocabulary.md')
    words |= set(re.findall(r'[a-z]+', open(vocabulary_path, encoding='utf-8').read().lower()))
    allowlist_path = os.path.join(REPOSITORY, 'automation', 'wording', 'code-name-allowlist.txt')
    for line in open(allowlist_path, encoding='utf-8'):
        if not line.startswith('#'):
            words |= set(line.lower().split())
    return words


def is_known(word, words):
    if word in words:
        return True
    return any(word.endswith(suffix) and word[:-len(suffix)] + replacement in words for suffix, replacement in SUFFIXES)


def remove_strings_and_comments(text, extension):
    """Giữ lại phần mã, bỏ chuỗi văn bản và chú thích; với HTML chỉ giữ tên lớp, mã định danh, khối style và script."""
    if extension == '.html':
        names = ' '.join(re.findall(r'(?:class|id)="([^"]*)"', text))
        styles = '\n'.join(re.findall(r'(?s)<style[^>]*>(.*?)</style>', text))
        scripts = '\n'.join(re.findall(r'(?s)<script[^>]*>(.*?)</script>', text))
        return names + '\n' + remove_strings_and_comments(styles, '.css') + '\n' + remove_strings_and_comments(scripts, '.js')
    if extension == '.css':
        text = re.sub(r'(?s)/\*.*?\*/', '', text)
        selectors = re.findall(r'[.#]([A-Za-z][\w-]*)', re.sub(r'(?s)\{.*?\}', '{}', text))
        return ' '.join(selectors) + ' ' + ' '.join(re.findall(r'--([\w-]+)', text))
    if extension == '.sh':
        # Thân heredoc là văn bản cho người đọc (lời nhắn, chú thích), không phải tên trong mã.
        text = re.sub(r"(?ms)<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n.*?^\s*\1\s*$", '', text)
        # Thông báo lỗi trong ${tên:?thông báo} là lời cho người đọc.
        text = re.sub(r'(\$\{\w+):\?[^}]*\}', r'\1}', text)
    if extension in ('.py', '.sh'):
        text = re.sub(r'(?s)""".*?"""|\'\'\'.*?\'\'\'', '""', text)
        # Bỏ chuỗi trước rồi mới bỏ chú thích, để dấu # nằm trong chuỗi không bị hiểu là chú thích.
        multiline = extension == '.sh'
        string_pattern = r'"(?:\\.|[^"\\])*"|\'[^\']*\'' if multiline else r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\''
        text = re.sub(string_pattern, '""', text)
        return re.sub(r'(?m)(^|\s)#.*$', r'\1', text)
    text = re.sub(r'(?s)/\*.*?\*/', '', text)
    text = re.sub(r'(?m)(?<![:\'"])//.*$', '', text)
    text = re.sub(r'`[^`]*`', '""', text)
    return re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', '""', text)


def words_of(identifier):
    spaced = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', identifier)
    spaced = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1 \2', spaced)
    for part in re.split(r'[_$\-\s]+', spaced):
        word = re.sub(r'\d+', '', part).lower()
        if len(word) >= 2:
            yield word


def files_to_check(check_all):
    if check_all:
        paths = git('ls-files').split('\n')
    else:
        base = git('merge-base', 'HEAD', '@{upstream}').strip() or 'HEAD'
        paths = git('diff', '--name-only', base).split('\n') + git('ls-files', '--others', '--exclude-standard').split('\n')
    return sorted({path for path in paths if path.endswith(CODE_EXTENSIONS) and not path.startswith(SKIPPED_PATHS)
                   and os.path.exists(os.path.join(REPOSITORY, path))})


def main():
    check_all = '--all' in sys.argv
    show_details = '--details' in sys.argv
    words = known_words()
    unknown = collections.defaultdict(lambda: collections.defaultdict(set))
    for path in files_to_check(check_all):
        try:
            text = open(os.path.join(REPOSITORY, path), encoding='utf-8').read()
        except (UnicodeDecodeError, OSError):
            continue
        code = remove_strings_and_comments(text, os.path.splitext(path)[1])
        for identifier in IDENTIFIER.findall(code):
            for word in words_of(identifier):
                if not is_known(word, words):
                    unknown[word][path].add(identifier)
    if not unknown:
        print('✓ Tên trong mã: mọi tên ghép từ từ tiếng Anh đầy đủ hoặc tên ngoài được giữ')
        return 0
    total = sum(len(paths) for paths in unknown.values())
    print(f'⛔ Tên trong mã: {len(unknown)} từ chưa phải từ tiếng Anh đầy đủ, xuất hiện ở {total} chỗ (tệp và từ).')
    print('   Đổi sang từ tiếng Anh đủ chữ; tên do thư viện hoặc lệnh ngoài quy định thì thêm vào automation/wording/code-name-allowlist.txt.')
    for word, paths in sorted(unknown.items(), key=lambda item: -len(item[1])):
        examples = sorted({identifier for identifiers in paths.values() for identifier in identifiers})[:4]
        print(f'   "{word}" trong {len(paths)} tệp, ví dụ tên: {", ".join(examples)}')
        if show_details:
            for path in sorted(paths):
                print(f'      {path}: {", ".join(sorted(paths[path]))}')
    return 1


if __name__ == '__main__':
    sys.exit(main())
