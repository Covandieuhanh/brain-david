#!/usr/bin/env python3
"""SOÁT PHỤ ĐỀ KHỚP TIẾNG (khối 03 + 17, 19/11/2026) — trước render, đo mỗi dòng phụ đề có hiện đúng lúc người nói nói câu đó không.
  check-caption-sync.py <video|tiếng> <captions.json|captions.js> [--from GIÂY] [--to GIÂY] [--fix <ra.json>] [--report <tệp .md>]
captions.json = [[vào, ra, chữ], …]; captions.js = tệp phụ đề của dự án (motion/src/captions.js, các dòng {start, end, text}), đọc thẳng, không cần chuyển tay.
Phụ đề phải cùng trục giây với file tiếng (bản đã làm sạch media/source-video.mp4, hoặc media/audio.wav của podcast).
Ghi bảng lệch vào --report (mặc định <captions>.sync-check.md) + mã thoát 1 nếu có dòng lệch > 3 s hoặc đo được dưới một nửa số dòng.
--fix: ghi bản mốc mới (giữ nguyên chữ) — chỉ thay dòng lệch > 3 s, còn lại giữ (mốc chép lời cũng sai ±1–2 s, không tốt hơn bản đã soát).

Vì sao: tập "Marketing là nỗi đau và nhu cầu" (18–19/11) — phụ đề đã soát chữ kỹ nhưng lệch tới 14 s ở chỗ lời người kia chen vào mà
không có phụ đề; soát chữ không bắt được, phải render lại bản 11 phút. Cách đo:
- Chép lời lại theo KHÚC 20 s (bước 15 s, hai lượt lệch nhau 7,5 s), không dùng ngữ cảnh → không bị vòng lặp ảo giác của bản dài.
- Thử bản gốc trước; dính câu ảo "Hãy subscribe cho kênh…" (whisper hay bịa ở chỗ quán ồn) thì thử bản lọc dải tiếng, rồi bản tăng âm.
  Lọc trước không tốt hơn: ở tập trên, bản lọc ảo giác nhiều hơn bản gốc.
- Mỗi mốc lấy từ khúc không ảo giác có tâm gần nhất; ghép chữ phụ đề với chữ chép lại (difflib) → lệch của từng dòng."""
import argparse, difflib, glob, json, os, re, shutil, statistics, subprocess, sys, tempfile, unicodedata

parser = argparse.ArgumentParser()
parser.add_argument('source'); parser.add_argument('captions')
parser.add_argument("--from", dest='from_time', type=float, default=None); parser.add_argument("--to", dest='to_time', type=float, default=None)
parser.add_argument("--fix", dest='fix_path', default=None); parser.add_argument('--report', dest='report_path', default=None); parser.add_argument('--model', default=os.path.expanduser('~/whisper-models/ggml-large-v3-turbo.bin'))
arguments = parser.parse_args()
normalize = lambda text: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', text.lower()))
def load_captions(path):
    # Đọc phụ đề dạng JSON [[vào, ra, chữ]] hoặc tệp captions.js của dự án ({start: …, end: …, text: "…"}).
    if path.endswith('.js'):
        pattern = re.compile(r'\{\s*start:\s*([0-9.]+)\s*,\s*end:\s*([0-9.]+)\s*,\s*text:\s*("(?:[^"\\]|\\.)*")')
        return [[float(start), float(end), json.loads(text)] for start, end, text in pattern.findall(open(path, encoding='utf-8').read())]
    return json.load(open(path, encoding='utf-8'))
captions = load_captions(arguments.captions)
whole_range = arguments.from_time is None and arguments.to_time is None
if not captions: sys.exit('phụ đề rỗng')
range_start = arguments.from_time if arguments.from_time is not None else max(0, captions[0][0] - 2)
range_end = arguments.to_time if arguments.to_time is not None else captions[-1][1] + 2
captions = [list(line) for line in captions if range_start - 0.05 <= line[0] < range_end]
temporary_dir = tempfile.mkdtemp(prefix='caption-sync-')
ffmpeg_path = shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg'; whisper_path = shutil.which('whisper-cli') or '/opt/homebrew/bin/whisper-cli'

def transcribe_chunk(chunk_start):
    base_path = os.path.join(temporary_dir, f'{chunk_start:.2f}')
    for audio_filter in ('anull', 'highpass=f=150,lowpass=f=3900', 'volume=2,highpass=f=100'):
        subprocess.run([ffmpeg_path, '-v', 'error', '-y', '-ss', f'{chunk_start:.2f}', '-t', '20', '-i', arguments.source, '-ac', '1', '-ar', '16000', '-af', audio_filter, base_path + '.wav'])
        subprocess.run([whisper_path, '-m', arguments.model, '-l', 'vi', '-np', '-mc', '0', '-ml', '1', '-sow', '-ojf', '-of', base_path, '-f', base_path + '.wav'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try: data = json.load(open(base_path + '.json'))
        except Exception: continue
        if not any('subscribe' in token['text'].lower() for token in data['transcription']):
            return [(chunk_start + token['offsets']['from'] / 1000, chunk_start + token['offsets']['to'] / 1000, normalize(token['text']))
                    for token in data['transcription'] if normalize(token['text'])]
    return None   # cả ba bản đều ảo giác → bỏ khúc

chunks = {}
for base in (range_start, range_start + 7.5):
    chunk_start = base
    while chunk_start < range_end:
        result = transcribe_chunk(chunk_start)
        if result is not None: chunks[chunk_start] = result
        chunk_start += 15
shutil.rmtree(temporary_dir, ignore_errors=True)
best_chunk = lambda seconds: min((start for start in chunks if start <= seconds < start + 20), key=lambda start: abs(seconds - (start + 10)), default=None)
heard_words = sorted(word for start, words in chunks.items() for word in words if best_chunk(word[0]) == start)

caption_words, owner_lines = [], []
for line_index, (_, _, text) in enumerate(captions):
    for word in text.split():
        if normalize(word): caption_words.append(normalize(word)); owner_lines.append(line_index)
matcher = difflib.SequenceMatcher(None, caption_words, [word[2] for word in heard_words], autojunk=False); hits = {}
for block in matcher.get_matching_blocks():
    for j in range(block.size): hits[block.a + j] = heard_words[block.b + j]
rows, offsets = [], []
for line_index, (start, end, text) in enumerate(captions):
    word_indexes = [i for i, owner in enumerate(owner_lines) if owner == line_index]; matched = [i for i in word_indexes if i in hits]
    if len(matched) < max(1, 0.6 * len(word_indexes)): continue
    heard_start = hits[matched[0]][0] - 0.22 * (matched[0] - word_indexes[0]); offset = heard_start - start
    rows.append((line_index, start, heard_start, offset, text))
    if abs(offset) > 3: offsets.append((line_index, start, heard_start, offset, text))
report = [f'# Phụ đề khớp tiếng — {os.path.basename(arguments.captions)} ({range_start:.0f}–{range_end:.0f} s)',
          f'{len(captions)} dòng · đo được {len(rows)} · lệch trung vị {statistics.median([row[3] for row in rows]) if rows else 0:+.2f} s · '
          f'lệch 1,5–3 s: {sum(1 for row in rows if 1.5 < abs(row[3]) <= 3)} (sai số chép lời, nghe lại nếu dồn một chỗ) · **lệch > 3 s: {len(offsets)}**', '',
          f'phạm vi: {"toàn bộ" if whole_range else "một đoạn"} · đo được ít nhất một nửa số dòng: {"có" if len(rows) * 2 >= len(captions) else "không"}', '',
          '| giây phụ đề | giây nghe được | lệch | chữ |', '|---|---|---|---|']
report += [f'| {start:.2f} | {heard_start:.2f} | {offset:+.2f} | {text} |' for _, start, heard_start, offset, text in rows if abs(offset) > 1.5]
out = arguments.report_path or os.path.splitext(arguments.captions)[0] + '.sync-check.md'
open(out, 'w', encoding='utf-8').write('\n'.join(report) + '\n'); print('\n'.join(report[:3])); print(out)
if arguments.fix_path:
    fixed = [list(line) for line in captions]
    for line_index, start, heard_start, offset, text in offsets:
        duration = fixed[line_index][1] - fixed[line_index][0]; fixed[line_index][0] = round(heard_start, 2); fixed[line_index][1] = round(heard_start + duration, 2)
    fixed.sort(key=lambda line: line[0])
    for i in range(len(fixed) - 1): fixed[i][1] = round(min(max(fixed[i][1], fixed[i][0] + 0.7), fixed[i + 1][0]), 2)
    json.dump(fixed, open(arguments.fix_path, 'w'), ensure_ascii=False, indent=0); print('→', arguments.fix_path, f'(thay {len(offsets)} dòng)')
sys.exit(1 if offsets or len(rows) * 2 < len(captions) else 0)
