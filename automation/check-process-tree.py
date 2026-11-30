#!/usr/bin/env python3
# CÔNG CỤ KIỂM TRA CÂY QUY TRÌNH (process-tree.md mục 2, khung quy trình) — chạy mỗi lần đẩy GitHub (sync.sh), hoặc tay: python3 -I automation/check-process-tree.py
# Chặn khi: (1) quy trình trỏ tới file không có · (2) quy trình không ghi "Điểm duyệt" hoặc "Tiêu chí nghiệm thu" · (3) file quy trình riêng (references/) thiếu
# mục "Điểm duyệt" hoặc "Tiêu chí nghiệm thu" · (4) một SKILL.md dùng chung thiếu mục "Tiêu chí nghiệm thu" · (5) một SKILL.md dùng chung không có quy trình nào trong cây.
import os, re, sys
R = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
CAY = os.path.join(R, 'process-tree.md')
loi = []
if not os.path.exists(CAY):
    sys.exit('⛔ thiếu process-tree.md (cây quy trình)')
s = open(CAY, encoding='utf-8').read()
co_muc = lambda p, ten: bool(re.search(rf'^#+\s*{ten}|^\*\*{ten}', open(p, encoding='utf-8').read(), re.M | re.I))

trong_cay, so_la = set(), 0
for dong in s.splitlines():
    m = re.match(r'^\|\s*([A-Z]\d+)\s*\|(.*)\|\s*$', dong)
    if not m:
        continue
    so_la += 1
    la, cot = m.group(1), [c.strip() for c in m.group(2).split('|')]
    if len(cot) < 4:
        loi.append(f'{la}: thiếu cột (Việc · Quy trình · Điểm duyệt · Tiêu chí nghiệm thu)')
        continue
    if not cot[-2]:
        loi.append(f'{la}: chưa ghi "Điểm duyệt" (điểm duyệt kế hoạch bốn phần / điểm duyệt gửi tin, tài khoản và xoá / điểm duyệt thông tin về David ở bước nào, hoặc "không có")')
    if not cot[-1]:
        loi.append(f'{la}: chưa ghi "Tiêu chí nghiệm thu"')
    for link in re.findall(r'\]\(([^)#\s]+)', dong):
        p = os.path.normpath(os.path.join(R, link))
        if not os.path.exists(p):
            loi.append(f'{la}: trỏ tới file không có — {link}')
            continue
        trong_cay.add(p)
        if '/references/' in link and link.endswith('.md'):
            for ten in ('Điểm duyệt', 'Tiêu chí nghiệm thu'):
                if not co_muc(p, ten):
                    loi.append(f'{la}: file quy trình thiếu mục "{ten}" — {link}')

for goc, _, files in os.walk(os.path.join(R, 'skills')):
    if 'node_modules' in goc or 'SKILL.md' not in files:
        continue
    p = os.path.join(goc, 'SKILL.md'); rel = os.path.relpath(p, R)
    if not co_muc(p, 'Tiêu chí nghiệm thu'):
        loi.append(f'{rel}: thiếu mục "Tiêu chí nghiệm thu"')
    if os.path.normpath(p) not in trong_cay:
        loi.append(f'{rel}: chưa có quy trình nào trong cây quy trình (process-tree.md mục 3)')

if loi:
    print('⛔ Cây quy trình chưa đạt (process-tree.md):')
    for l in loi:
        print('  -', l)
    sys.exit(1)
print(f'✓ Cây quy trình đạt: {so_la} quy trình, {len(trong_cay)} file quy trình; mọi quy trình có điểm duyệt và "Tiêu chí nghiệm thu", mọi skill dùng chung có đường vào')
