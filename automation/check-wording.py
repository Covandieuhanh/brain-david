#!/usr/bin/env python3
"""Công cụ kiểm tra ngôn từ (knowledge-base/glossary.md mục "Thuật ngữ trong văn bản"), bảng thay ở automation/wording.py.
  python3 -I automation/check-wording.py          quét cả bộ não, báo từ khẩu ngữ còn sót (cảnh báo, mã 0)
  python3 -I automation/check-wording.py --fix    thay từ cũ bằng thuật ngữ chuẩn trong mọi file (trừ lời trích, dòng trích dẫn, tài liệu nguồn)
Quét: .md .txt .json (mọi chuỗi) · .py .sh .mjs .js (chỉ chú thích và thông báo). Bỏ: .git, node_modules, references, reference-sources, bảng thuật ngữ, file này."""
import os, sys, unicodedata
REPO = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'automation')); import wording
SKIPPED_DIRECTORIES = ('.git', 'node_modules', 'references', 'reference-sources', 'out', 'dist')
SKIPPED_FILES = ('glossary.md', 'check-wording.py', 'wording.py')
KIND_BY_EXTENSION = {'.md': 'md', '.txt': 'md', '.json': 'json', '.py': 'code', '.sh': 'code', '.mjs': 'code', '.js': 'code'}
fix = '--fix' in sys.argv
findings, fixed_count = {}, 0
for directory, subdirectories, file_names in os.walk(REPO):
    subdirectories[:] = [name for name in subdirectories if name not in SKIPPED_DIRECTORIES]
    for file_name in file_names:
        extension = os.path.splitext(file_name)[1]
        if extension not in KIND_BY_EXTENSION or file_name in SKIPPED_FILES: continue
        path = os.path.join(directory, file_name); relative = os.path.relpath(path, REPO).replace(os.sep, '/')
        try: text = unicodedata.normalize('NFC', open(path, encoding='utf-8').read())
        except (UnicodeDecodeError, OSError): continue
        if fix:
            replaced = wording.replace_text(text, KIND_BY_EXTENSION[extension])
            if replaced != text: open(path, 'w', encoding='utf-8').write(replaced); fixed_count += 1; text = replaced
        # quét phần ngoài lời trích
        outside_quotes = '\n'.join(('' if line.lstrip().startswith('>') else ''.join(x for i, x in enumerate(wording._QUOTE_PATTERN.split(line)) if i % 2 == 0)) for line in text.split('\n')).lower()
        for phrase in wording.PROTECTED_PHRASES: outside_quotes = outside_quotes.replace(phrase.lower(), ' ')   # cụm giữ nguyên (nghề, tên riêng, từ ghép) không tính là từ cũ
        counts = {phrase_word: outside_quotes.count(phrase_word) for phrase_word in wording.OLD_PHRASES if phrase_word in outside_quotes}
        if counts: findings[relative] = counts
if fix: print(f'Đã thay trong {fixed_count} file.')
if not findings: print('✓ Ngôn từ: không còn từ khẩu ngữ ngoài lời trích.'); sys.exit(0)
total = sum(sum(value.values()) for value in findings.values())
print(f'⚠ Ngôn từ: {total} chỗ còn từ cũ trong {len(findings)} file (glossary.md mục văn bản; thay bằng --fix hoặc sửa tay nếu nghĩa khác):')
for path, counts in sorted(findings.items(), key=lambda x: -sum(x[1].values()))[:25]:
    print('  ', path, ' · '.join(f'{key} ×{value}' for key, value in counts.items()))
