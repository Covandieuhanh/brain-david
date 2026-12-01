#!/usr/bin/env python3
"""ĐỀ XUẤT CẮT GIẢM (trục tri thức mục 4 "đi xuống cũng có luật"; continuous-learning Việc 4 (nâng cấp bộ não)): liệt kê thứ lâu không dùng để David quyết cất vào lưu trữ.
(1) ghi nhớ không file nào trỏ tới (ngoài MEMORY.md, index-catalog.md) và không sửa quá 30 ngày; (2) skill không có tín hiệu dùng 30 ngày (máy này);
(3) ý tưởng chờ quá 30 ngày chưa chốt. Chỉ đề xuất, không xoá. Dùng: python3 -I automation/continuous-learning/propose-reductions.py [số ngày]"""
import os, re, sys, glob, json, subprocess, datetime
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))); os.chdir(REPO)
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 30
today = datetime.date.today()
def last_changed(path):
    output = subprocess.run(['git', 'log', '-1', '--format=%ad', '--date=short', '--', path], capture_output=True, text=True).stdout.strip()
    return datetime.date.fromisoformat(output) if output else today
all_text = ''
for path in glob.glob('**/*.md', recursive=True):
    if 'node_modules' in path or path.endswith(('MEMORY.md', 'index-catalog.md')): continue
    all_text += open(path, encoding='utf-8', errors='ignore').read()
print(f'== Ghi nhớ không ai trỏ tới và không sửa quá {DAYS} ngày')
count = 0
for path in sorted(glob.glob('knowledge-base/memory/*.md')):
    name = os.path.basename(path)[:-3]
    if name == 'MEMORY': continue
    if name in all_text: continue
    age = (today - last_changed(path)).days
    if age > DAYS: print(f'  - {name} ({age} ngày)'); count += 1
print('  (không có)' if count == 0 else f'  → {count} ghi nhớ: đề xuất cất knowledge-base/memory/archive/, David duyệt')
print(f'== Skill không có tín hiệu dùng trong {DAYS} ngày (máy này)')
signals_file = os.path.expanduser('~/.claude/continuous-learning/signals.jsonl'); used = set()
if os.path.exists(signals_file):
    for line in open(signals_file, encoding='utf-8', errors='ignore'):
        try: record = json.loads(line)
        except Exception: continue
        try: recorded_day = datetime.datetime.strptime(record.get('time', '')[:10], '%Y-%m-%d').date()
        except ValueError: continue
        if (today - recorded_day).days <= DAYS: used |= set(record.get('skill', {}).keys())
    skills = [os.path.basename(os.path.dirname(path)) for path in glob.glob('skills/*/SKILL.md') + glob.glob('skills/video-production/*/SKILL.md')]
    for skill in sorted(set(skills) - used): print(f'  - {skill}')
else: print('  (chưa có sổ tín hiệu ở máy này)')
print(f'== Ý tưởng chờ quá {DAYS} ngày chưa chốt (projects/idea-list.md)')
count = 0
for line in open('projects/idea-list.md', encoding='utf-8').read().split('\n'):
    if not line.startswith('| ') or line.startswith('| #'): continue
    match = re.search(r'(\d\d)/(\d\d)/(20\d\d)', line)
    if not match or '✅' in line: continue
    age = (today - datetime.date(int(match.group(3)), int(match.group(2)), int(match.group(1)))).days
    if age > DAYS: print('  -', line.split('|')[2].strip()[:70], f'({age} ngày)'); count += 1
print('  (không có)' if count == 0 else f'  → hỏi David giữ hay bỏ')
