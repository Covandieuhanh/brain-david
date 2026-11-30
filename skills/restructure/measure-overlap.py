#!/usr/bin/env python3
"""CÔNG CỤ ĐO CHỒNG CHÉO — skill restructure.
  python3 -I skills/restructure/measure-overlap.py [bộ …] [--details]      (không ghi bộ = đo mọi bộ trong rule-sets.json: video, requirements-gathering, brain)
Đo các "bản luật" (file AI đọc khi làm việc) của từng bộ, xem luật đã chồng nhiều lớp tới đâu:
  date_stamps      dấu ngày / "chốt 08/11" nằm trong bản luật (ngày thuộc về sổ quyết định, không thuộc luật)
  overrides        câu kiểu "thay luật cũ", "ngoại lệ", "nới", "bổ sung 09/11", "chuyển nguyên văn từ SKILL.md cũ" — dấu luật vá lên luật
  duplicates       câu dài giống hệt nhau ở hai file (một luật hai nhà)
  abbreviations    chữ viết tắt thường ngày ngoài phần code ("vd.", "ko", "TB", "đc", "sl", "tg", "cty") — file phải viết đủ từ (AGENTS.md, luật ngôn ngữ chuẩn)
  arrows           mũi tên "→" trong câu văn (ngoài bảng, ngoài chuỗi bước nối lệnh / file) — câu văn viết "thì" / "thành" (AGENTS.md, luật ngôn ngữ chuẩn)
  near_duplicates  cặp dòng ở hai file khác nhau giống nhau quá nửa số chữ (một ý viết lại theo cách khác ở nhà thứ hai)
  edits            số lần bản luật bị sửa kể từ lần tái bản gần nhất (git, mốc ở history.md) — chỉ nhắc nhẹ
  lines            tổng số dòng bản luật — chỉ để biết độ lớn; bộ não lớn lên vì học thêm, dài không phải là rối
Chuông chỉ kêu vì trùng / rối: một bộ bất kỳ vượt một ngưỡng ở rule-sets.json "thresholds" (date_stamps, overrides, duplicates, near_duplicates,
abbreviations, arrows) → in một dòng "NÊN NÂNG CẤP" kèm lý do, mã thoát 1 (nâng cấp là cả bộ não một đợt: continuous-learning Việc 4 (nâng cấp bộ não),
dọn bằng restructure). "reminders" (edits) vượt chỉ in một dòng nhắc, không kêu. Không sửa file nào.
Phần "## Nhật ký" cuối file là sổ, không tính.
"""
import fnmatch, glob, json, os, re, subprocess, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
RULE_SETS = json.load(open(os.path.join(HERE, 'rule-sets.json'), encoding='utf-8'))
selected_sets = [argument for argument in sys.argv[1:] if not argument.startswith('--')]
DETAILS = '--details' in sys.argv

DATE_STAMP = re.compile(r"20\d\d-\d\d-\d\d|\b\d{1,2}/\d{1,2}/20\d\d\b|"
                        r"\b(?:chốt|sửa|duyệt|thêm|bổ sung|nới|đổi|cập nhật|học)\s+(?:ngày\s+)?\d{1,2}/\d{1,2}\b", re.I)
OVERRIDE = re.compile(r"thay luật|thay các|thay thế luật|thắng mọi|không còn áp|nới luật|nới\)|luật cũ|"
                      r"bổ sung 20\d\d|bổ sung \d{1,2}/\d{1,2}|chuyển nguyên văn từ SKILL\.md cũ|\(cũ[,)]|đã bỏ|bỏ từ \d|thay cho luật", re.I)   # "ngoại lệ" không tính: luật viết sạch vẫn có ngoại lệ thật

ABBREVIATION = re.compile(r"(?<!\w)(?:[Vv][Dd]\.|ko|TB|đc|sl|tg|cty)(?!\w)")
CODE = re.compile(r"```.*?```|`[^`\n]*`|\"[^\"\n]*\"|“[^”\n]*”", re.S)   # bỏ code và chữ trong ngoặc kép (ví dụ được trích, không phải viết tắt)
FILE_NEARBY = re.compile(r"(\.(md|js|jsx|mjs|py|sh|json|mp4|mov|wav|m4a|srt|jpg|png|txt)\b|`|\]\(|localhost)")

def count_arrow_lines(text):
    """Số dòng văn có đúng một "→" mà hai bên không phải lệnh / file (dòng bảng, khối code, chuỗi từ hai mũi tên trở lên, mũi tên cuối dòng nối sang dòng sau là đúng luật)."""
    count = 0; in_code = False
    for line in text.split('\n'):
        if line.lstrip().startswith('```'): in_code = not in_code; continue
        if in_code or line.lstrip().startswith('|'): continue
        bare = re.sub(r"`[^`]*`", "`C`", line); bare = re.sub(r'"[^"\n]*"|“[^”\n]*”', '""', bare)
        if bare.count('→') != 1: continue
        position = bare.index('→'); left, right = bare[:position].rstrip(), bare[position + 1:].lstrip()
        if not left.strip(' -*>#(') or not right.strip() or FILE_NEARBY.search(left[-25:]) or FILE_NEARBY.search(right[:25]) or re.match(r"[\w./-]+\.\w+", right): continue
        count += 1
    return count

UPPERCASE_REPLACE = re.compile(r"\bTHAY\b")   # chỉ chữ in hoa kiểu "THAY các ngoại lệ"; chữ "thay" thường không phải dấu ghi đè

def matches(path, patterns):
    return any(fnmatch.fnmatch(path, pattern) for pattern in patterns)

def layer_of(root, file, _cache={}):
    """Tầng của file theo knowledge-base/layers.json (trục tri thức mục 2); không có bảng thì None."""
    if 'rules' not in _cache:
        layers_path = os.path.join(root, "knowledge-base", "layers.json")
        _cache['rules'] = json.load(open(layers_path, encoding="utf-8"))["rules"] if os.path.exists(layers_path) else []
    for pattern, layer in _cache['rules']:
        if fnmatch.fnmatch(file, pattern) or (pattern.endswith("/**") and file.startswith(pattern[:-2])) or (pattern.startswith("**/") and fnmatch.fnmatch(os.path.basename(file), pattern[3:])):
            return layer
    return None

def rule_files(rule_set):
    settings = RULE_SETS[rule_set]; found = set()
    for pattern in settings['rule_files']:
        for path in glob.glob(os.path.join(REPO, pattern), recursive=True):
            relative = os.path.relpath(path, REPO)
            if os.path.isfile(path) and not matches(relative, settings.get('skipped', [])) and layer_of(REPO, relative) != 3: found.add(relative)   # tầng 3 (dữ liệu) là dữ liệu, không đo
    return sorted(found)

def read_rules(relative):
    text = open(os.path.join(REPO, relative), encoding='utf-8', errors='replace').read()
    match = re.search(r"^##\s+Nhật ký\b", text, re.M)
    return text[:match.start()] if match else text

def sentences(text):
    for piece in re.split(r"(?<=[.!?:])\s+|\n", text):
        sentence = re.sub(r"[`*_>#|\-\[\]()]", " ", piece.lower()); sentence = re.sub(r"\s+", " ", sentence).strip()
        if len(sentence) >= 70: yield sentence

NEAR_MIN_WORDS, NEAR_THRESHOLD = 12, 0.5   # dòng có ít nhất 12 chữ; hai dòng chung > 50 % số chữ (Jaccard) là gần trùng

def words_of_line(line):
    """Chỉ phần chữ của dòng: bỏ tiêu đề (mục lục lặp tên khối là đúng thiết kế), bỏ `code`/đường dẫn và địa chỉ link."""
    if line.lstrip().startswith('#'): return set()
    line = re.sub(r"`[^`]*`", " ", line); line = re.sub(r"\]\([^)]*\)", "] ", line)
    return set(re.findall(r"\w+", line.lower()))

def text_lines(text):
    """Các dòng văn của file: bỏ phần mô tả đầu file (--- … ---, chỉ mục lặp lại là đúng thiết kế) và khối ``` lệnh / cây thư mục."""
    lines = text.splitlines(); start = 0; in_code = False
    if lines and lines[0].strip() == '---':
        start = next((index for index in range(1, len(lines)) if lines[index].strip() == '---'), 0) + 1
    for index in range(start, len(lines)):
        if lines[index].lstrip().startswith('```'): in_code = not in_code; continue
        if not in_code: yield index + 1, lines[index]

def near_duplicates(texts):
    """texts: {file: nội dung}. Trả về {(file a, file b): [(dòng a, dòng b), …]} các cặp dòng gần trùng ở hai file khác nhau."""
    entries = [(file, number, words) for file, text in texts.items() for number, line in text_lines(text) if len(words := words_of_line(line)) >= NEAR_MIN_WORDS]
    index_by_word = defaultdict(list)
    for position, (file, number, words) in enumerate(entries):
        for word in words: index_by_word[word].append(position)
    frequency = {word: len(positions) for word, positions in index_by_word.items()}
    found = defaultdict(list)
    for position, (file, number, words) in enumerate(entries):
        rare_words = sorted(words, key=lambda word: frequency[word])[:4]          # ứng viên: dòng chung ít nhất một chữ hiếm
        candidates = {other for word in rare_words for other in index_by_word[word] if other > position}
        for other in candidates:
            other_file, other_number, other_words = entries[other]
            if other_file != file and len(words & other_words) / len(words | other_words) > NEAR_THRESHOLD:
                pair = sorted([(file, number), (other_file, other_number)])
                found[pair[0][0], pair[1][0]].append((number, other_number))
    return found

def latest_milestone(rule_set):
    """Mốc gần nhất của bộ: tag chung upgrades-<n> (hoặc republish-<n> / republish-<bộ>-<n> của các đợt cũ), lấy tag mới nhất có thật trong git."""
    history_path = os.path.join(HERE, 'history.md')
    if not os.path.exists(history_path): return None
    tags = set(re.findall(rf"`((?:republish|upgrades)-(?:{rule_set}-)?\d+)`", open(history_path, encoding='utf-8').read()))
    try:
        git_tags = subprocess.run(['git', '-C', REPO, 'for-each-ref', '--sort=creatordate', '--format=%(refname:short)', 'refs/tags/republish-*', 'refs/tags/upgrades-*'],
                                  capture_output=True, text=True, check=True).stdout.split()
    except Exception:
        git_tags = []
    existing = [tag for tag in git_tags if tag in tags]
    return existing[-1] if existing else None

def edit_count(rule_set, files):
    milestone = latest_milestone(rule_set)
    revision_range = [f'{milestone}..HEAD'] if milestone else []
    try:
        output = subprocess.run(['git', '-C', REPO, 'rev-list', '--count', *revision_range, 'HEAD', '--', *files] if not milestone else
                                ['git', '-C', REPO, 'rev-list', '--count', *revision_range, '--', *files], capture_output=True, text=True, check=True).stdout
        return int(output.strip()), milestone
    except Exception:
        return 0, milestone

exit_code = 0; sets_over_threshold = []
for rule_set in (selected_sets or [name for name in RULE_SETS if not name.startswith('_')]):
    if rule_set not in RULE_SETS: print(f'không có bộ "{rule_set}" trong rule-sets.json'); continue
    files = rule_files(rule_set)
    per_file = {}; files_of_sentence = defaultdict(set); totals = defaultdict(int); texts = {}
    for relative in files:
        text = read_rules(relative); texts[relative] = text
        metrics = {'date_stamps': len(DATE_STAMP.findall(text)), 'overrides': len(OVERRIDE.findall(text)) + len(UPPERCASE_REPLACE.findall(text)), 'lines': text.count('\n') + 1,
                   'abbreviations': len(ABBREVIATION.findall(CODE.sub(' ', text))), 'arrows': count_arrow_lines(text)}
        per_file[relative] = metrics
        for name, value in metrics.items(): totals[name] += value
        for sentence in set(sentences(text)): files_of_sentence[sentence].add(relative)
    duplicates = {sentence: sentence_files for sentence, sentence_files in files_of_sentence.items() if len(sentence_files) > 1}
    totals['duplicates'] = len(duplicates)
    near_pairs = near_duplicates(texts); totals['near_duplicates'] = sum(len(pairs) for pairs in near_pairs.values())
    totals['edits'], milestone = edit_count(rule_set, files)
    thresholds = RULE_SETS[rule_set]['thresholds']; reminders = RULE_SETS[rule_set].get('reminders', {})
    exceeded = [f"{name} {totals[name]} > {thresholds[name]}" for name in thresholds if totals[name] > thresholds[name]]
    print(f"\n## Bộ {rule_set} — {len(files)} file bản luật · mốc nâng cấp gần nhất: {milestone or 'chưa có'}")
    print('  ' + ' · '.join(f"{name} {totals[name]}/{thresholds[name]}" for name in thresholds) + f"  (độ lớn: {totals['lines']} dòng · sửa {totals['edits']} lần)")
    for name in reminders:
        if totals[name] > reminders[name]: print(f"  · nhắc: {name} {totals[name]} > {reminders[name]} — xem có ý trùng mới không (không kêu tái bản)")
    top = sorted(per_file.items(), key=lambda item: -(item[1]['date_stamps'] + 3 * item[1]['overrides']))[: (len(per_file) if DETAILS else 6)]
    print('  File chồng nhiều nhất:')
    for relative, metrics in top:
        if metrics['date_stamps'] + metrics['overrides']: print(f"   - {relative}: {metrics['date_stamps']} dấu ngày · {metrics['overrides']} câu ghi đè · {metrics['lines']} dòng")
    if duplicates:
        print(f'  Câu trùng ở nhiều file ({len(duplicates)}):' + ('' if DETAILS else ' (3 câu đầu, --details để xem hết)'))
        for sentence, sentence_files in list(duplicates.items())[: (len(duplicates) if DETAILS else 3)]:
            print(f"   - \"{sentence[:90]}…\" ở {', '.join(sorted(sentence_files))}")
    if near_pairs:
        print(f'  Cặp file có dòng gần trùng ({len(near_pairs)}):' + ('' if DETAILS else ' (6 cặp nhiều nhất, --details để xem hết)'))
        for (first_file, second_file), pairs in sorted(near_pairs.items(), key=lambda item: -len(item[1]))[: (len(near_pairs) if DETAILS else 6)]:
            print(f"   - {len(pairs)} · {first_file} ↔ {second_file} (dòng {', '.join(f'{first}↔{second}' for first, second in pairs[:4])})")
    if exceeded:
        exit_code = 1; sets_over_threshold.append(f"{rule_set} ({'; '.join(exceeded)})"); print(f"  ⇒ bộ {rule_set} vượt ngưỡng: " + '; '.join(exceeded))
    else:
        print(f"  ⇒ bộ {rule_set} dưới ngưỡng.")
print('\n' + (f"⇒ NÊN NÂNG CẤP (continuous-learning Việc 4 (nâng cấp bộ não), dọn bằng restructure): vượt ngưỡng ở {', '.join(sets_over_threshold)}" if sets_over_threshold else "⇒ Chưa cần nâng cấp."))
sys.exit(exit_code)
