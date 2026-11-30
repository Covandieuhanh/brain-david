#!/usr/bin/env python3
"""BỘ KIỂM PHỦ LUẬT (trục tri thức mục 4: lỗi nào cũng thành câu kiểm; mục tiêu mọi luật tầng 1 (nguyên lý) có câu kiểm).
Đọc các file tầng 0–1 (knowledge-base/layers.json), tách "luật" = dòng có cụm in đậm **…** ở đầu, gom theo mục ##; so với hai bộ đáp án
(knowledge-base/quiz/answers.json, skills/video-production/layout-design/questions.json): một luật được coi là có câu kiểm khi một đáp án nhắc
tên file đó và (số mục hoặc ba chữ đầu của luật). In tỉ lệ phủ và luật chưa có câu kiểm. Dùng: python3 -I automation/continuous-learning/check-coverage.py [--all-rules]"""
import os, re, sys, json, fnmatch
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))); os.chdir(REPO)
SHOW_ALL_RULES = '--all-rules' in sys.argv
layers = json.load(open('knowledge-base/layers.json', encoding='utf-8'))
files = [pattern for pattern, layer in layers['rules'] if layer in (0, 1) and '*' not in pattern and pattern.endswith('.md') and os.path.exists(pattern)]
answers = ''
for path in ['knowledge-base/quiz/answers.json', 'skills/video-production/layout-design/questions.json']:
    if os.path.exists(path): answers += open(path, encoding='utf-8').read().lower()
RULE_PATTERN = re.compile(r'^\s*(?:[-*]|\d+\.)?\s*\*\*([^*\n]{6,}?)\*\*', re.M)
total = covered = 0; missing = {}
for file in files:
    text = open(file, encoding='utf-8').read(); name = os.path.basename(file).lower(); file_mentioned = name in answers
    section = '0'
    for line in text.split('\n'):
        heading = re.match(r'^##\s*(\d+)', line)
        if heading: section = heading.group(1); continue
        match = RULE_PATTERN.match(line)
        if not match: continue
        rule = match.group(1).strip(' :')
        words = re.findall(r'\w+', rule.lower())[:3]
        has_check = file_mentioned and (f'mục {section}' in answers and f'{name} mục {section}' in answers or (len(words) >= 2 and ' '.join(words) in answers))
        total += 1; covered += bool(has_check)
        if not has_check: missing.setdefault(file, []).append(f'mục {section}: {rule[:70]}')
print(f'Bộ kiểm phủ luật tầng 0 đến tầng 1 (trục, nguyên lý): {covered}/{total} luật có câu kiểm ({100 * covered // max(total, 1)} %)')
for file, rules in missing.items():
    print(f'  {file}: thiếu {len(rules)}')
    for line in rules[: (len(rules) if SHOW_ALL_RULES else 4)]: print('    -', line)
