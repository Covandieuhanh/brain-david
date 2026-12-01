#!/usr/bin/env python3
"""Khớp chữ trên hình với lời nói: chữ hiện ngay khi người nói bắt đầu nói ý đó, được sớm hơn lời tới 1 giây, không bao giờ hiện sau khi
đã nói được một lúc (David xác nhận hai lần 01/12/2026: "motion phải xuất hiện ngay hoặc thậm chí trước khi nói 1 giây để người xem dễ hiểu").

  python3 -I match-text-to-speech.py <scenes.js> <word-timestamps.srt> [--fix]

- Đọc SCENES trong scenes.js; mọi mục có chữ (text, label, name, value, headline) kèm `at`, và cặp `<khoá>` + `<khoá>At` (ví dụ label + labelAt).
- Tìm cụm chữ đầu của mục (tối đa 3 từ, bỏ dấu *) trong bản mốc từng từ quanh cảnh, lấy lần nói gần `at` nhất.
- In mục lệch (hiện sớm hơn lời quá 1 giây hoặc trễ hơn lời quá 0,2 giây) và mục không tìm thấy trong lời (chữ không nguyên văn theo
  luật video đúng lời David: chữ viết gọn phải khai câu nguồn sourceSpeech; hoặc lời chép sai).
- --fix: dời `at` về trước lúc nói 0,4 giây để chữ hiện xong đúng lúc người xem nghe (khoá cùng mục trùng giá trị `at` cũ như litFrom dời theo), ghi lại scenes.js. Mục đã khai
  `"matchesSpeech": false` thì giữ nguyên (mốc theo cử chỉ hoặc hình, không theo lời).
  Chữ phụ có mốc riêng (`subtext` với `subtextAt`) khai câu nguồn riêng bằng `subtextSourceSpeech`; mục nhắc lại phần đã nói
  trước đó làm bối cảnh (không phải lời đang nói) khai `"matchesSpeech": false`.
Luật video đúng lời David (AGENTS.md, David xác nhận hai lần ngày 01/12/2026): chữ đồ hoạ được viết gọn nhưng phải trọn ý và chỉ nói
điều David nói ở đúng đoạn đó, không ghép các chữ rời rạc. Vì vậy mỗi mục chữ được kiểm thêm:
- Mục chữ không khai `sourceSpeech`: cả cụm chữ (không chỉ ba từ đầu) phải là một đoạn liền mạch trong lời nói, khớp ít nhất 80% số từ
  trong một khung lời dài tối đa số từ của cụm cộng 2 (chừa lỗi chép lời). Cụm ghép từ các chữ rời rạc ("tập đoàn lớn / công nghệ và AI"
  lấy từ câu "tập đoàn lớn và công ty lớn họ cũng tập trung rất mạnh vào công nghệ và AI") bị báo lỗi.
- Mục chữ viết gọn (không nguyên văn) phải khai `"sourceSpeech": "<câu nguyên văn David nói ở đoạn đó>"`: câu nguồn phải liền mạch trong
  lời nói, mốc thời gian lấy theo câu nguồn, và cặp "chữ viết gọn ↔ câu nguồn" được in ra để người dựng soát trọn ý trước khi render.
Bản mốc từng từ phải là của CHÍNH video sẽ xuất. Video ghép nhiều đoạn: dùng bản chép từng đoạn (`combine-effect-library-segments.py --transcribe`).
"""
import json, math, re, subprocess, sys, unicodedata
from difflib import SequenceMatcher

TEXT_KEYS = ('text', 'name', 'headline', 'value', 'label')   # value đứng trước label: mốc thời gian, cột hiện lúc nói con số
EARLY_LIMIT, LATE_LIMIT, LEAD_TIME = 1.0, 0.2, 0.4   # sớm tối đa 1 giây, trễ tối đa 0,2 giây, sửa về trước lời 0,4 giây

def normalize(text):
    return re.sub(r'[^\w]', '', unicodedata.normalize('NFC', text.lower()))

def read_words(path):
    words = []
    for block in re.split(r'\n\s*\n', open(path, encoding='utf-8').read().strip()):
        lines = block.strip().split('\n')
        match = re.match(r'(\d+):(\d+):(\d+)[,.](\d+)', lines[1]) if len(lines) >= 3 else None
        if not match:
            continue
        time = int(match[1]) * 3600 + int(match[2]) * 60 + int(match[3]) + int(match[4]) / 1000
        for token in ' '.join(lines[2:]).split():
            if normalize(token):
                words.append((time, normalize(token)))
    return words

def find_spoken_time(words, phrase, at):
    """Lần nói cụm `phrase` gần `at` nhất; khớp ít nhất 2 trên 3 từ đầu (1 trên 1 khi cụm một từ)."""
    required = len(phrase) if len(phrase) < 3 else 2
    candidates = []
    for index in range(len(words)):
        matched = sum(1 for offset, word in enumerate(phrase) if index + offset < len(words) and words[index + offset][1] == word)
        if words[index][1] == phrase[0] and matched >= required or matched >= max(required, len(phrase)):
            candidates.append(words[index][0])
    return min(candidates, key=lambda time: abs(time - at)) if candidates else None

def is_contiguous(words, phrase, minimum_ratio=0.8):
    """Cụm `phrase` có nằm liền mạch trong lời nói không: khớp ít nhất 80% số từ, theo đúng thứ tự, trong một khung lời
    dài tối đa len(phrase) + 2 từ (chừa lỗi chép lời như thiếu chữ "và")."""
    if not phrase:
        return True
    required = math.ceil(minimum_ratio * len(phrase))
    spoken = [word for _, word in words]
    for start in range(len(spoken)):
        for length in range(max(1, len(phrase) - 2), len(phrase) + 3):
            window = spoken[start:start + length]
            if len(window) < length:
                break
            matched = sum(block.size for block in SequenceMatcher(None, phrase, window, autojunk=False).get_matching_blocks())
            if matched >= required:
                return True
    return False

def collect_items(node, items):
    if isinstance(node, dict):
        if node.get('matchesSpeech') is not False:
            for key in TEXT_KEYS:
                if isinstance(node.get(key), str) and isinstance(node.get('at'), (int, float)):
                    items.append((node, key, 'at'))
                    break
            for key, value in node.items():
                if isinstance(value, str) and isinstance(node.get(key + 'At'), (int, float)):
                    items.append((node, key, key + 'At'))
        for value in node.values():
            collect_items(value, items)
    elif isinstance(node, list):
        for value in node:
            collect_items(value, items)

def read_scenes(javascript):
    """SCENES trong scenes.js: JSON (bản ghép tự sinh) hoặc object JavaScript viết tay (đọc qua node)."""
    match = re.search(r'export const SCENES = (\[.*?\n\]);', javascript, flags=re.S)
    try:
        return match, json.loads(match.group(1))
    except ValueError:
        result = subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + match.group(1) + '))'], capture_output=True, text=True)
        if result.returncode != 0:
            sys.exit('Không đọc được SCENES: ' + result.stderr[-600:])
        return match, json.loads(result.stdout)

def replace_timestamp(block, text, timestamp_key, old_value, new_value):
    """Đổi `timestamp_key: old_value` gần chuỗi `text` nhất ngay trong tệp (giữ chú thích và cách viết của tệp);
    trả về khối mới hoặc None."""
    quoted = json.dumps(text, ensure_ascii=False)[1:-1]
    number_pattern = (re.escape(f'{old_value:g}') + (r'(?:\.0+)?' if float(old_value).is_integer() else '')
                      + r'(?![\d.])')   # 220 viết trong tệp có thể là 220.0
    key_pattern = re.compile(r'(["\']?\b' + re.escape(timestamp_key) + r'\b["\']?\s*:\s*)' + number_pattern)
    text_positions = [found.start() for found in re.finditer(re.escape(quoted), block)]
    best = None
    for position in text_positions:
        for found in key_pattern.finditer(block, max(0, position - 400), position + 400 + len(quoted)):
            distance = abs(found.start() - position)
            if best is None or distance < best[0]:
                best = (distance, found)
    if not best:
        return None
    found = best[1]
    return block[:found.start()] + found.group(1) + f'{new_value:g}' + block[found.end():]

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    scenes_js_path, fix = sys.argv[1], '--fix' in sys.argv
    ALL_WORDS = read_words(sys.argv[2])
    javascript = open(scenes_js_path, encoding='utf-8').read()
    match, scenes = read_scenes(javascript)
    block = match.group(1)
    mismatched = not_found = fixed = not_contiguous = 0
    rewritten_pairs = []
    for scene in scenes:
        nearby_words = [word for word in ALL_WORDS if scene['start'] - 2 <= word[0] <= scene['end'] + 1]
        items = []
        collect_items(scene.get('props', {}), items)
        for node, text_key, timestamp_key in items:
            # chữ phụ có mốc riêng (ví dụ subtext với subtextAt) khai câu nguồn riêng bằng subtextSourceSpeech
            own_source = node.get(text_key + 'SourceSpeech') if timestamp_key != 'at' else None
            source_speech = own_source if isinstance(own_source, str) else (node.get('sourceSpeech') if isinstance(node.get('sourceSpeech'), str) else None)
            checked_text = source_speech or node[text_key]
            full_phrase = [normalize(token) for token in checked_text.replace('*', '').split() if normalize(token)]
            phrase = full_phrase[:3]
            if not phrase:
                continue
            if not is_contiguous(nearby_words, full_phrase):
                not_contiguous += 1
                label = 'câu nguồn sourceSpeech' if source_speech else 'chữ'
                print(f'✗  {scene["id"]:22} {label} "{checked_text}": không liền mạch trong lời nói — chữ ghép từ các chữ rời rạc dễ thiếu ý;'
                      ' viết lại thành cụm trọn ý và khai sourceSpeech là câu nguyên văn, hoặc lấy cụm nguyên văn liền mạch')
                continue
            if source_speech:
                rewritten_pairs.append((scene['id'], node[text_key], source_speech))
            at = node[timestamp_key]
            spoken = find_spoken_time(nearby_words, phrase, at)
            if spoken is None:
                not_found += 1
                print(f'?  {scene["id"]:22} "{node[text_key]}" ({timestamp_key} {at}): không thấy trong lời — chữ viết gọn phải khai sourceSpeech là câu nguyên văn, hoặc lời chép sai')
                continue
            difference = at - spoken
            if difference < -EARLY_LIMIT or difference > LATE_LIMIT:
                mismatched += 1
                new_time = round(spoken - LEAD_TIME, 2)
                print(f'!  {scene["id"]:22} "{node[text_key]}" {timestamp_key} {at} — lời {spoken:.2f} (lệch {difference:+.1f})'
                      + (f' → {new_time}' if fix else ''))
                if fix:
                    for key, value in list(node.items()):
                        if isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value - at) < 1e-6:
                            new_block = replace_timestamp(block, node[text_key], key, value, new_time)
                            if new_block is None:
                                print(f'   ↳ không tìm được chỗ ghi {key} trong tệp — sửa thủ công')
                                continue
                            block = new_block
                            node[key] = new_time
                    fixed += 1
                    if new_time < scene['start'] + 0.1:
                        print(f'   ↳ mốc mới trước lúc cảnh bắt đầu ({scene["start"]}): dời start của cảnh hoặc chọn đoạn rộng hơn')
    if rewritten_pairs:
        print('Chữ viết gọn cần soát trọn ý (đọc riêng vẫn hiểu, không thêm ý, không đổi nghĩa so với câu nguồn):')
        for scene_id, text, source_speech in rewritten_pairs:
            print(f'   {scene_id:22} "{text}" ↔ "{source_speech}"')
    print(f'Mục lệch: {mismatched} · không thấy trong lời: {not_found} · không liền mạch: {not_contiguous}' + (f' · đã sửa {fixed}' if fix else ''))
    if fix and fixed:
        javascript = javascript[:match.start(1)] + block + javascript[match.end(1):]
        open(scenes_js_path, 'w', encoding='utf-8').write(javascript)
    sys.exit(1 if (mismatched and not fix) or not_found or not_contiguous else 0)

if __name__ == '__main__':
    main()
