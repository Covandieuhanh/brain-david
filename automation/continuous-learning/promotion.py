#!/usr/bin/env python3
"""CÔNG CỤ THĂNG CẤP (trục tri thức mục 4): đếm chủ đề lặp lại trong các sổ tầng 3 (dữ liệu) rồi đề xuất thăng cấp; chỉ đề xuất, không tự sửa.
Nguồn đọc: mọi changelog.md, common-errors.md, projects/content-log/, knowledge-base/root-evidence-log.md, ghi nhớ knowledge-base/memory/,
và sổ tín hiệu ~/.claude/continuous-learning/signals.jsonl (lời David sửa, chỉ ở máy này).
Khoá gom nhóm: tham chiếu file trong dấu ` `, liên kết [[memory-note]], "khối N", và bốn chữ đầu của lời trích trong ngoặc kép.
Đề xuất: khoá xuất hiện ở ≥ 2 mục khác ngày → nên có cách làm ở tầng 2 (kiểm xem quy trình đã ghi chưa); ≥ 3 mục khác ngày → đủ điều kiện
lên tầng 1 (nguyên lý) nếu đã có câu kiểm: vòng tuần tự đưa lên, báo David sau. Dùng: python3 -I automation/continuous-learning/promotion.py [--details]"""
import os, re, sys, glob, json, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))); os.chdir(REPO)
SHOW_DETAILS = '--details' in sys.argv
DATE_PATTERN = re.compile(r'(20\d\d-\d\d-\d\d|\d\d/\d\d/20\d\d)')
QUOTE_PATTERN = re.compile(r'[“"]([^”"]{12,})[”"]')
REFERENCE_PATTERN = re.compile(r'`([a-z0-9_./-]+\.(?:md|py|sh|mjs|js|json))`|\[\[([a-z0-9-]+)\]\]|(khối [1-4])')
SKIPPED_PATHS = ('archive', 'node_modules', 'references', 'reference-sources', 'index-catalog.md', 'MEMORY.md')

def entries_from_file(path):
    """Tách một file sổ thành các mục: dòng gạch đầu dòng có ngày, hoặc đoạn dưới tiêu đề ##."""
    text = open(path, encoding='utf-8', errors='ignore').read()
    if os.path.basename(path).startswith(('work-log', 'evidence-log')):
        return [(line, path) for line in text.split('\n') if line.startswith(('- ', '| 20')) and DATE_PATTERN.search(line)]
    if 'common-errors' in path:
        return [(part.strip(), path) for part in re.split(r'\n## ', text)[1:]]
    if '/memory/' in path:   # ghi nhớ: cả file là một mục
        return [(text, path)]
    return [(line, path) for line in text.split('\n') if line.startswith('| ') and DATE_PATTERN.search(line)]

entries = []
for pattern in ['**/changelog.md', '**/common-errors.md', 'projects/content-log/*.md', 'knowledge-base/root-evidence-log.md', 'knowledge-base/memory/*.md']:
    for path in glob.glob(pattern, recursive=True):
        if any(skipped in path for skipped in SKIPPED_PATHS): continue
        entries += entries_from_file(path)
signals_file = os.path.expanduser('~/.claude/continuous-learning/signals.jsonl')
if os.path.exists(signals_file):
    for line in open(signals_file, encoding='utf-8', errors='ignore'):
        try: record = json.loads(line)
        except Exception: continue
        for correction in record.get('david_corrections', []): entries.append((f'"{correction}" ({record.get("time", "")[:10]})', 'tín hiệu phiên'))

def keys_of(text, is_memory=False):
    """Ghi nhớ trỏ chéo nhau ([[...]], tên file, dòng Gốc khối N) là liên kết, không phải lần lặp: với ghi nhớ chỉ lấy lời trích của David."""
    keys = set()
    for file_reference, memory_link, block_name in ([] if is_memory else REFERENCE_PATTERN.findall(text)):
        if file_reference: keys.add(os.path.basename(file_reference))
        if memory_link: keys.add('[[' + memory_link + ']]')
        if block_name: keys.add(block_name)
    for quote in QUOTE_PATTERN.findall(text):
        words = re.findall(r'\w+', quote.lower())
        if len(words) >= 4: keys.add('"' + ' '.join(words[:4]) + '…"')
    return keys

counts = {}
for text, source in entries:
    day = DATE_PATTERN.search(text); day = day.group(1) if day else '?'
    for key in keys_of(text, '/memory/' in source):
        counts.setdefault(key, {'occurrences': set(), 'sources': set(), 'example': text[:110]})
        counts[key]['occurrences'].add((day, source)); counts[key]['sources'].add(source)

# câu kiểm đã có?
quiz_answers = ''
for path in ['knowledge-base/quiz/answers.json', 'skills/video-production/layout-design/questions.json']:
    if os.path.exists(path): quiz_answers += open(path, encoding='utf-8', errors='ignore').read().lower()
rules_text = ''
for path in glob.glob('skills/**/*.md', recursive=True) + ['process-tree.md', 'AGENTS.md']:
    if any(skipped in path for skipped in SKIPPED_PATHS) or 'references/' in path: continue
    rules_text += open(path, encoding='utf-8', errors='ignore').read().lower()

# Lọc báo nhầm (26/11/2026): khoá đã nằm ở tầng 0 đến tầng 1 (trục, nguyên lý) thì không cần thăng cấp; tên file được nhắc nhiều là do file hay bị sửa, không phải một luật lặp.
import fnmatch
LAYER_RULES = json.load(open('knowledge-base/layers.json', encoding='utf-8'))['rules']
def layer_of(path):
    for pattern, layer in LAYER_RULES:
        if fnmatch.fnmatch(path, pattern): return layer
    return 2
def paths_of(name):
    return [path.replace(os.sep, '/') for path in glob.glob('**/' + name, recursive=True) if not any(skipped in path for skipped in SKIPPED_PATHS)]
def memory_source_layer(name):
    """Ghi nhớ ghi 'Nguồn của luật: `x`' (hoặc trỏ tới file) → tầng thấp nhất của các file nguồn đó."""
    path = f'knowledge-base/memory/{name}.md'
    if not os.path.exists(path): return None
    text = open(path, encoding='utf-8', errors='ignore').read()
    lines = [line for line in text.split('\n') if 'guồn của luật' in line or 'Luật nằm' in line] or [text]
    layers = []
    for line in lines:
        for file in re.findall(r'`([A-Za-z0-9_./-]+\.md)`', line) + re.findall(r'\b(AGENTS\.md|CLAUDE\.md|david\.md)\b', line):
            for quote in (paths_of(os.path.basename(file)) or [file]): layers.append(layer_of(quote))
    return min(layers) if layers else None
skipped = {'khối tư duy gốc (tầng 0 (trục))': 0, 'file đã ở tầng 0 đến tầng 1 (trục, nguyên lý)': 0, 'file tầng 2 đến tầng 3 (quy trình, dữ liệu) hay bị sửa': 0, 'ghi nhớ đã có nguồn luật ở tầng 0 đến tầng 1 (trục, nguyên lý)': 0}

proposals = []
for key, value in counts.items():
    distinct_days = len({day for day, _ in value['occurrences']})
    if distinct_days < 2: continue
    if key.startswith('khối '): skipped['khối tư duy gốc (tầng 0 (trục))'] += 1; continue
    if not key.startswith(('[[', '"')):
        paths = paths_of(key)
        if paths and min(layer_of(path) for path in paths) <= 1: skipped['file đã ở tầng 0 đến tầng 1 (trục, nguyên lý)'] += 1
        else: skipped['file tầng 2 đến tầng 3 (quy trình, dữ liệu) hay bị sửa'] += 1
        continue
    if key.startswith('[['):
        source_layer = memory_source_layer(key.strip('[]'))
        if source_layer is not None and source_layer <= 1: skipped['ghi nhớ đã có nguồn luật ở tầng 0 đến tầng 1 (trục, nguyên lý)'] += 1; continue
    core = key.strip('`"[]…').lower()
    has_quiz = core[:25] in quiz_answers
    in_rules = core[:25] in rules_text
    if distinct_days >= 3: target = 'tầng 1 (đủ 3 lần)' + ('' if has_quiz else ', thiếu câu kiểm') + (' — vòng tuần tự đưa lên' if has_quiz else ' — thêm câu kiểm rồi đưa lên')
    else: target = 'tầng 2 (cách làm)' + (' — đã có trong quy trình' if in_rules else ' — chưa thấy trong quy trình')
    proposals.append((distinct_days, key, target, sorted(value['sources'])[:3], value['example']))
proposals.sort(key=lambda proposal: -proposal[0])
print(f'Đọc {len(entries)} mục sổ · {len(counts)} khoá · {len(proposals)} khoá lặp ≥ 2 lần khác ngày cần xem')
print('Bỏ qua (đã ở đúng tầng): ' + ' · '.join(f'{reason} {count}' for reason, count in skipped.items() if count))
if not proposals: print('Chưa có chủ đề nào lặp đủ để đề xuất thăng cấp.'); sys.exit(0)
print('Đề xuất (vòng tuần tự làm theo luật thăng cấp của trục):')
for day_count, key, target, sources, example in proposals[:15 if not SHOW_DETAILS else 60]:
    print(f'  {day_count}× {key} → {target}')
    if SHOW_DETAILS: print('     nguồn:', ', '.join(os.path.basename(source) for source in sources), '· ví dụ:', example)
