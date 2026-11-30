#!/usr/bin/env python3
# CÔNG CỤ KIỂM TRA CÂY QUY TRÌNH (process-tree.md mục 2, khung quy trình) — chạy mỗi lần đẩy GitHub (sync.sh), hoặc tay: python3 -I automation/check-process-tree.py
# Chặn khi: (1) quy trình trỏ tới file không có · (2) quy trình không ghi "Điểm duyệt" hoặc "Tiêu chí nghiệm thu" · (3) file quy trình riêng (references/) thiếu
# mục "Điểm duyệt" hoặc "Tiêu chí nghiệm thu" · (4) một SKILL.md dùng chung thiếu mục "Tiêu chí nghiệm thu" · (5) một SKILL.md dùng chung không có quy trình nào trong cây.
import os, re, sys
REPO = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
TREE_FILE = os.path.join(REPO, 'process-tree.md')
errors = []
if not os.path.exists(TREE_FILE):
    sys.exit('⛔ thiếu process-tree.md (cây quy trình)')
text = open(TREE_FILE, encoding='utf-8').read()
has_section = lambda path, title: bool(re.search(rf'^#+\s*{title}|^\*\*{title}', open(path, encoding='utf-8').read(), re.M | re.I))

files_in_tree, leaf_count = set(), 0
for line in text.splitlines():
    match = re.match(r'^\|\s*([A-Z]\d+)\s*\|(.*)\|\s*$', line)
    if not match:
        continue
    leaf_count += 1
    leaf, columns = match.group(1), [cell.strip() for cell in match.group(2).split('|')]
    if len(columns) < 4:
        errors.append(f'{leaf}: thiếu cột (Việc · Quy trình · Điểm duyệt · Tiêu chí nghiệm thu)')
        continue
    if not columns[-2]:
        errors.append(f'{leaf}: chưa ghi "Điểm duyệt" (điểm duyệt kế hoạch bốn phần / điểm duyệt gửi tin, tài khoản và xoá / điểm duyệt thông tin về David ở bước nào, hoặc "không có")')
    if not columns[-1]:
        errors.append(f'{leaf}: chưa ghi "Tiêu chí nghiệm thu"')
    for link in re.findall(r'\]\(([^)#\s]+)', line):
        path = os.path.normpath(os.path.join(REPO, link))
        if not os.path.exists(path):
            errors.append(f'{leaf}: trỏ tới file không có — {link}')
            continue
        files_in_tree.add(path)
        if '/references/' in link and link.endswith('.md'):
            for title in ('Điểm duyệt', 'Tiêu chí nghiệm thu'):
                if not has_section(path, title):
                    errors.append(f'{leaf}: file quy trình thiếu mục "{title}" — {link}')

for directory, _, files in os.walk(os.path.join(REPO, 'skills')):
    if 'node_modules' in directory or 'SKILL.md' not in files:
        continue
    path = os.path.join(directory, 'SKILL.md'); relative = os.path.relpath(path, REPO)
    if not has_section(path, 'Tiêu chí nghiệm thu'):
        errors.append(f'{relative}: thiếu mục "Tiêu chí nghiệm thu"')
    if os.path.normpath(path) not in files_in_tree:
        errors.append(f'{relative}: chưa có quy trình nào trong cây quy trình (process-tree.md mục 3)')

if errors:
    print('⛔ Cây quy trình chưa đạt (process-tree.md):')
    for error in errors:
        print('  -', error)
    sys.exit(1)
print(f'✓ Cây quy trình đạt: {leaf_count} quy trình, {len(files_in_tree)} file quy trình; mọi quy trình có điểm duyệt và "Tiêu chí nghiệm thu", mọi skill dùng chung có đường vào')
