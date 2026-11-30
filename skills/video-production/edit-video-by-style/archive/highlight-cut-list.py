# Viết sẵn kịch bản dựng game show cho highlight NGƯỜI NÓI: highlight-cut-list.py <dự án highlight> <dự án montage> [mã phương án]
# Đầu vào: <dự án highlight>/options.json (câu nguyên văn + mốc nguồn đã soát bằng check-loudness.py), <dự án highlight>/checks/source/word-timestamps.srt (mốc từ),
# <dự án montage>/motion/public/video-segments/c1.mp4 = video gốc (create-montage.sh <tên> <dự án highlight>/source-media.*). Mỗi câu có thể có:
#   "tone": "calm" | "lively" (mặc định lively) · "zoom": true (dồn khung chậm suốt câu — cú chốt) · "call_to_action": true (câu dùng cho màn chốt)
# Ghi <dự án montage>/motion/src/cut-list.js: RAW = các câu CẮT CỨNG (David chốt 2026-11-04, chuẩn kênh lớn), khoảng lặng trong câu rút còn
# 0,24 s (silences.py), không phóng xen kẽ (alternating_zoom = 1.0); --jump-style = kiểu cũ có đoạn `jump` 0,4 s chip ⏩ + thanh tập gốc.
# SUBTITLES = phụ đề (giây timeline) theo đúng chữ
# của câu (chia dòng ≤ 7 chữ, ngắt ở dấu phẩy; mốc lấy từ word-timestamps.srt đã bù độ lệch Whisper), TONE + MUSIC.tracks theo tông,
# CALL_TO_ACTION = câu kêu gọi cuối (nguyên văn), HIGHLIGHTS = {sourceDuration}, END_CARD = thẻ cuối dẫn về bản đầy đủ khi options.json có
# "end_card": {"title": "<tên tập gốc>", "speaker": "<tên người nói gốc>"} (chữ của bản gốc). OVERLAYS để trống cho Claude thêm (pow, action…).
import difflib, json, os, re, subprocess, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile   # tham số: video-production/brand-profiles
HIGHLIGHT_PROFILE = brand_profile.load('highlights')
PUNCH_ZOOM = brand_profile.get(HIGHLIGHT_PROFILE, 'alternating_zoom', 1.0)   # 1.0 = không phóng xen kẽ ở mối cắt

positional_arguments = [argument for argument in sys.argv[1:] if not argument.startswith('--')]
highlight_dir, montage_dir = (os.path.expanduser(argument) for argument in positional_arguments[:2]); option_id = positional_arguments[2] if len(positional_arguments) > 2 else None
JUMP_DURATION, PRE_ROLL, POST_ROLL = 0.4, 0.04, 0.08
MUSIC_BY_TONE = {'lively': 'lively-1', 'calm': 'calm-1'}           # bài mặc định của kênh (assets/music của skill)
# cân mức các bài về cùng khoảng −15 LUFS (đo ebur128 60 s đầu: lively-1 −10,3 · lively-2 −9,1 · calm-1 −15,2 · calm-2 −19,7)
GAIN = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../brand-profiles/shared.json'), encoding='utf-8'))['music']['level']   # mức cân từng bài: MỘT nguồn ở hồ sơ chung



def music_levels(clip_path, pieces):
    """MỨC NHẠC THEO GIỌNG (khối 09, chuẩn chung: nhạc thấp hơn giọng khoảng 23 dB lúc nói, khoảng 14 LU lúc lặng). Trước 10/11/2026 ghi cứng
    duck 0.09 / base 0.2 → nhạc chỉ thấp hơn giọng 13–17 LU (AI bắt ở kiểm cuối highlight). Bài nhạc đã cân về khoảng −15 LUFS (nhac.muc)."""
    music_profile = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../brand-profiles/shared.json'), encoding='utf-8'))['music']
    below_voice = sum(music_profile.get('speech_ducking_target_LU', [22, 24])) / 2; quiet_gap = music_profile.get('ducking_gap_LU', 14)
    import math
    energy = weight_total = 0.0
    for piece in pieces:                               # năng lượng trung bình của giọng trên đúng các câu của clip
        log = subprocess.run(['ffmpeg', '-nostats', '-ss', str(piece['start']), '-t', str(max(0.3, piece['end'] - piece['start'])), '-i', clip_path,
                              '-vn', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        loudness_values = [float(value) for value in re.findall(r'I:\s+(-?[\d.]+) LUFS', log)]
        if loudness_values and loudness_values[-1] > -70:
            weight = piece['end'] - piece['start']; energy += weight * 10 ** (loudness_values[-1] / 10); weight_total += weight
    voice_loudness = 10 * math.log10(energy / weight_total) if weight_total else -20.0
    duck = 10 ** ((voice_loudness - below_voice + 15) / 20)   # bài ở −15 LUFS → nhân duck để còn (giọng − 23)
    return round(min(duck, 0.6), 3), round(min(duck * 10 ** ((below_voice - quiet_gap) / 20), 1.0), 3)

plan = json.load(open(os.path.join(highlight_dir, 'options.json'), encoding='utf-8'))
option = next(candidate for candidate in plan['options'] if option_id is None or candidate['id'] == option_id)
pieces = option['pieces']
clip_path = os.path.join(montage_dir, 'motion/public/video-segments/c1.mp4')
clip_duration = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', clip_path],
                                     capture_output=True, text=True).stdout)
MUSIC_DUCK, MUSIC_BASE = music_levels(clip_path, pieces)

def parse_timestamp(text):
    hours, minutes, seconds = text.replace(',', '.').split(':'); return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
words = []
for block in open(os.path.join(highlight_dir, 'checks/source/word-timestamps.srt'), encoding='utf-8').read().split('\n\n'):
    lines = block.strip().split('\n')
    if len(lines) >= 3 and lines[2].strip():
        start_text, end_text = lines[1].split(' --> '); words.append((parse_timestamp(start_text), parse_timestamp(end_text), lines[2].strip()))
normalize = lambda word: unicodedata.normalize('NFC', re.sub(r'[^\w]', '', word.lower()))

def subtitle_lines(piece):
    tokens = piece['text'].split()
    nearby_words = [word for word in words if piece['start'] - 1.5 <= word[0] <= piece['end'] + 0.5]
    matcher = difflib.SequenceMatcher(None, [normalize(token) for token in tokens], [normalize(word[2]) for word in nearby_words], autojunk=False)
    times = [None] * len(tokens)
    for token_index, word_index, size in matcher.get_matching_blocks():
        for step in range(size): times[token_index + step] = nearby_words[word_index + step][0]
    known = [(index, time) for index, time in enumerate(times) if time is not None]
    if not known: known = [(0, piece['start'])]
    offset = piece['start'] - known[0][1]              # Whisper kéo chữ đầu sớm/muộn → bù cả câu theo mốc đã soát
    for index in range(len(tokens)):                   # chữ không khớp: nội suy theo vị trí
        if times[index] is None:
            previous_known = max((item for item in known if item[0] < index), default=(0, known[0][1] - 0.0), key=lambda item: item[0])
            next_known = min((item for item in known if item[0] > index), default=(len(tokens), piece['end'] - offset), key=lambda item: item[0])
            times[index] = previous_known[1] + (next_known[1] - previous_known[1]) * (index - previous_known[0]) / max(1, next_known[0] - previous_known[0])
    times = [min(piece['end'] - 0.3, max(piece['start'], time + offset)) for time in times]
    # chia dòng theo cụm nghĩa (David chốt 2026-11-08: cụm trọn ý khoảng 5–8 chữ, không nhịp 3 chữ). Quy hoạch động: mỗi dòng 3–10 chữ
    # (gần 6–7 chữ là đẹp), chỗ ngắt tốt nhất là hết câu / sau dấu phẩy, kế đó là trước từ nối; ngắt giữa cụm khác bị phạt nặng.
    # Không ngắt giữa cụm cố định ("rất là"). Dòng dài hơn 8 chữ thì ShortLine chia đều 2 cụm.
    CONJUNCTIONS = {'thì', 'mà', 'để', 'nhưng', 'nên', 'hay', 'từ', 'và', 'là', 'không', 'các', 'sẽ', 'trong', 'của', 'với', 'đó', 'khi', 'nếu'}
    BINDING_WORDS = {'rất', 'cũng', 'chính', 'đó', 'là', 'của', 'các', 'những', 'một', 'cái', 'được', 'bị', 'tự', 'đối', 'câu', 'về', 'mặt'}   # không ngắt NGAY SAU các chữ này
    token_count = len(tokens)
    def break_cost(index):   # giá ngắt SAU chữ thứ index
        if index == token_count - 1: return 0
        word, next_word = tokens[index], tokens[index + 1]
        if word[-1] in '.?!' or (len(next_word) > 1 and next_word[0].isupper()): return 0
        if word[-1] in ',;:': return 0.5
        if normalize(word) in BINDING_WORDS: return 9
        if normalize(next_word) in CONJUNCTIONS: return 1.5
        return 8
    best_cost = [0.0] + [float('inf')] * token_count; previous_break = [0] * (token_count + 1)
    for end in range(1, token_count + 1):
        for start in range(max(0, end - 10), end):
            length = end - start
            cost = best_cost[start] + break_cost(end - 1) + 0.12 * (length - 6.5) ** 2 + (8 if length < 3 and end < token_count else 0)
            if cost < best_cost[end]: best_cost[end], previous_break[end] = cost, start
    line_groups, end = [], token_count
    while end > 0: line_groups.insert(0, list(range(previous_break[end], end))); end = previous_break[end]
    result = []
    for line_index, group in enumerate(line_groups):
        line_start = times[group[0]]; line_end = times[line_groups[line_index + 1][0]] if line_index + 1 < len(line_groups) else piece['end']
        result.append((line_start, max(line_start + 0.4, line_end), ' '.join(tokens[token_index] for token_index in group).rstrip(',')))
    return result

JUMP_STYLE = '--jump-style' in sys.argv                     # kiểu cũ: đoạn jump 0,4 s có chip ⏩ + thanh tập gốc
import importlib.util
_silences_spec = importlib.util.spec_from_file_location("silences", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../cut-highlights/scripts/silences.py"))  # file tên có gạch nối (chuẩn hoá tên 14/11) nên nạp theo đường dẫn
silences = importlib.util.module_from_spec(_silences_spec); _silences_spec.loader.exec_module(silences)
raw_lines, subtitle_entries, tones, timeline_cursor, segment_count = [], [], [], 0.0, 0
snap_to_frame = lambda seconds: round(seconds * 30) / 30
for piece_index, piece in enumerate(pieces):
    piece_start, piece_end = max(0, piece['start'] - PRE_ROLL), min(clip_duration, piece['end'] + POST_ROLL)
    piece_tone = piece.get('tone', 'lively')
    if piece_index and JUMP_STYLE:
        previous_piece = pieces[piece_index - 1]
        raw_lines.append(f"  {{id: 'j{piece_index}', clip: 'c1', from: {min(clip_duration, previous_piece['end'] + POST_ROLL) - 0.04:.2f}, freeze: {JUMP_DURATION}, volume: 0, jump: {{from: {previous_piece['end']:.2f}, to: {piece['start']:.2f}}}}},")
        tones.append((timeline_cursor, timeline_cursor + JUMP_DURATION, piece_tone)); timeline_cursor += snap_to_frame(JUMP_DURATION)
    # cắt cứng + cắt khoảng lặng trong câu (David chốt 2026-11-04, chuẩn kênh lớn); mặc định không phóng xen kẽ đoạn con
    # (alternating_zoom = 1.0; lớn hơn 1 chỉ khi David yêu cầu). Câu `zoom` (cú chốt) giữ nguyên một đoạn, dồn chậm 1 → 1,12.
    parts = [(piece_start, piece_end)] if piece.get('zoom') else silences.split(highlight_dir, piece_start, piece_end)
    # CẢNH PHẢN ỨNG (David duyệt 2026-11-04, HL-3): "reaction": {"at": <giây nguồn ngay sau cụm đắt>, "from": <giây nguồn có mặt người
    # nghe/khán giả>, "duration": 0.8–1.5} → hình người nghe đè lên, TIẾNG người nói vẫn chạy (audio của đoạn chính)
    reaction = piece.get('reaction')
    if reaction:
        reaction_duration = float(reaction.get('duration', 1.2)); new_parts = []
        for part_start, part_end in parts:
            if part_start < reaction['at'] < part_end - 0.2:
                new_parts += [(part_start, reaction['at']), ('REACTION', reaction['at'], min(part_end, reaction['at'] + reaction_duration)), (min(part_end, reaction['at'] + reaction_duration), part_end)]
            else: new_parts.append((part_start, part_end))
        parts = [part for part in new_parts if part[0] == 'REACTION' or part[1] - part[0] > 0.1]
    segment_map = []
    for part_index, part in enumerate(parts):
        if part[0] == 'REACTION':                         # đoạn phản ứng: hình nguồn khác, tiếng của câu đang nói
            _, reaction_at, reaction_end = part; segment_id = f"p{piece_index + 1}r"
            raw_lines.append(f"  {{id: '{segment_id}', clip: 'c1', from: {reaction['from']:.2f}, to: {reaction['from'] + reaction_end - reaction_at:.2f}, volume: 0, audio: {{clip: 'c1', from: {reaction_at:.2f}, volume: 1}}}},   // phản ứng")
            segment_map.append((reaction_at, reaction_end, timeline_cursor)); tones.append((timeline_cursor, timeline_cursor + snap_to_frame(reaction_end - reaction_at), piece_tone)); timeline_cursor += snap_to_frame(reaction_end - reaction_at)
            continue
        part_start, part_end = part
        segment_id = f"p{piece_index + 1}" + ('' if part_index == 0 else 'bcdefghijklmnopqrstuvwxyz'[part_index - 1])
        if piece.get('zoom'): zoom_text = ''   # không zoom vào / ra (13/11/2026); 'zoom' chỉ còn nghĩa giữ nguyên câu không tách lặng
        else: zoom_text = f", zoomIn: [{PUNCH_ZOOM}, {PUNCH_ZOOM}, 0.5, 0.38]" if PUNCH_ZOOM > 1 and segment_count % 2 else ''
        segment_count += 1
        extra = (", grade: 'calm'" if piece_tone == 'calm' else '') + zoom_text
        note = f"   // {piece.get('role', '')} {int(piece['start'] // 60)}:{piece['start'] % 60:05.2f} «{piece['text'][:50]}…»" if part_index == 0 else ''
        raw_lines.append(f"  {{id: '{segment_id}', clip: 'c1', from: {part_start:.2f}, to: {part_end:.2f}, volume: 1{extra}}},{note}")
        segment_map.append((part_start, part_end, timeline_cursor)); tones.append((timeline_cursor, timeline_cursor + snap_to_frame(part_end - part_start), piece_tone)); timeline_cursor += snap_to_frame(part_end - part_start)
    def to_timeline(source_seconds):                     # giây nguồn → giây timeline (rơi vào khoảng đã cắt → đầu đoạn kế)
        for part_start, part_end, timeline_start in segment_map:
            if source_seconds <= part_end: return timeline_start + max(0.0, source_seconds - part_start)
        part_start, part_end, timeline_start = segment_map[-1]; return timeline_start + (part_end - part_start)
    piece['_timeline_start'] = to_timeline(piece['start'])   # giây timeline của câu (gợi ý kiểu cuối file)
    for line_start, line_end, line_text in subtitle_lines(piece):
        subtitle_start, subtitle_end = to_timeline(line_start), to_timeline(line_end)
        subtitle_entries.append(f"  {{start: {subtitle_start:.2f}, end: {max(subtitle_start + 0.4, subtitle_end):.2f}, text: {json.dumps(line_text, ensure_ascii=False)}, highlights: []}},")
# gộp tông liền nhau
tone_ranges = []
for range_start, range_end, tone in tones:
    if tone_ranges and tone_ranges[-1][2] == tone: tone_ranges[-1][1] = range_end
    else: tone_ranges.append([range_start, range_end, tone])
# Luật 4 (David chốt 08/11): màn chốt CHỈ khi có câu kêu gọi / giao việc nguyên văn (call_to_action hoặc vai CALL_TO_ACTION); không có → kết ở câu chốt ý,
# lặng 1 s rồi thẻ cuối — trước đây luôn lấy câu cuối làm màn chốt (lỗi 09/11/2026, app dựng video)
call_to_action = next((piece for piece in reversed(pieces) if piece.get('call_to_action')), next((piece for piece in reversed(pieces) if piece.get('role') == 'CALL_TO_ACTION'), None))
final_anchor = call_to_action or pieces[-1]
call_to_action_text = (call_to_action.get('call_to_action_text') or call_to_action['text']) if call_to_action else ''
if call_to_action and len(call_to_action_text) > 55:   # màn chốt tối đa 55 ký tự (SKILL.md) — câu dài tràn đè phụ đề (lỗi 08/11/2026)
    print(f"⚠ câu màn chốt {len(call_to_action['text'])} ký tự, quá 55: ghi \"call_to_action_text\" (vế trọn ý, nguyên văn) vào câu đó trong options.json")

end_card_settings = plan.get('end_card') or {}
end_card = 'null' if not end_card_settings.get('title') else json.dumps({'title': end_card_settings['title'], 'speaker': end_card_settings.get('speaker', ''), 'schedule': end_card_settings.get('schedule', ''), 'clip': 'c1',
    'at': round(min(clip_duration - 0.1, final_anchor['start'] + 0.5), 2), 'durationSeconds': 1.8}, ensure_ascii=False)
# Thẻ tiêu đề mở đầu (luật 7) + TIÊU ĐỀ GHIM suốt clip (HL-1): options.json option "title": "<tiêu đề tối đa 8 chữ>", "pin": false để tắt ghim
title_text = option.get('title', '')
title_overlay_lines = ''
if title_text:
    title_overlay_lines = (f"  {{type: 'pow', start: 0, end: 2.5, text: {json.dumps(title_text.upper(), ensure_ascii=False)}, keep: true}},   // thẻ tiêu đề mở, neo vùng ngực ngay trên phụ đề để không che mặt (08/11/2026) · khung 0,3 s = ảnh bìa đề xuất\n"
                           + (f"  {{type: 'pinTitle', start: 2.5, end: TOTAL - 4, text: {json.dumps(title_text, ensure_ascii=False)}}},   // tiêu đề ghim\n" if option.get('pin', brand_profile.get(HIGHLIGHT_PROFILE, 'pinned_title', False)) else ''))
brand_profile.dump('highlights', os.path.join(montage_dir, 'motion/src/profile.json'))   # khung dựng đọc hồ sơ highlight (cỡ phụ đề nhịp chữ…)
template = open(os.path.join(montage_dir, 'motion/src/cut-list.js'), encoding='utf-8').read()
head = template[:template.index('const RAW = [')]
# Khung bằng khung video gốc (David 26/11/2026: không tự làm khung dọc) — đọc từ c1
source_size = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0',
                                       os.path.join(montage_dir, 'motion', 'public', 'video-segments', 'c1.mp4')], text=True).split()[0].split(',')
source_width, source_height = int(source_size[0]), int(source_size[1]); scale = 1080 / min(source_width, source_height)
output_width, output_height = round(source_width * scale / 2) * 2, round(source_height * scale / 2) * 2
head = re.sub(r'export const WIDTH = \d+;', f'export const WIDTH = {output_width};', head)
head = re.sub(r'export const HEIGHT = \d+;', f'export const HEIGHT = {output_height};', head)
if output_width >= output_height and 'export const END_CARD_ON' not in template: head += 'export const END_CARD_ON = false;   // clip ngang kết ở màn chốt\n'
middle_end = template.index('// sourceToTimeline(sourceSeconds)') if '// sourceToTimeline(sourceSeconds)' in template else template.index('// ===== Phụ đề')   # chạy lại nhiều lần không nhân đôi khối sourceToTimeline
middle = template[template.index('let accumulatedSeconds = 0;'):middle_end]
output_source = f"""{head}// Viết bởi edit-video-by-style/archive/highlight-cut-list.py từ {highlight_dir}/options.json (phương án {option['id']}) — Claude chỉnh tiếp.
const RAW = [
{chr(10).join(raw_lines)}
];

{middle}// sourceToTimeline(sourceSeconds): giây trong video gốc → giây timeline (lớp phủ đặt theo lời: sourceToTimeline(<mốc từ trong word-timestamps.srt>)) — rơi vào khoảng lặng đã cắt → đầu đoạn kế
const PIECES = SEGMENTS.filter((segment) => !segment.freeze);
export const sourceToTimeline = (sourceSeconds) => {{   // câu có thể không theo thứ tự nguồn → tìm đúng đoạn chứa mốc, không có thì đoạn gần nhất
  const distance = (piece) => Math.min(Math.abs(sourceSeconds - piece.from), Math.abs(sourceSeconds - piece.to));
  const segment = PIECES.find((piece) => sourceSeconds >= piece.from - 0.05 && sourceSeconds <= piece.to + 0.05)
    || PIECES.reduce((nearest, piece) => (distance(piece) < distance(nearest) ? piece : nearest));
  return segment.start + Math.min(segment.duration, Math.max(0, sourceSeconds - segment.from));
}};

// ===== Phụ đề (giây timeline) — chữ đúng câu nguyên văn trong options.json; highlights = từ khoá tô cam =====
export const SUBTITLES = [
{chr(10).join(subtitle_entries)}
];
// Video ngắn: phụ đề cụm 5–8 chữ, cỡ bằng chữ thẻ (caption-styles.js ShortLine, David chốt 2026-11-08)
export const SHORT = true;

// ===== Lớp đồ hoạ — Claude chọn theo checks/style-suggestions.md + layout-design/selection-guide.md bước 4 (illustration, diagram, chips, callout, action, pow…;
// pow KHÔNG phải mặc định). Chữ CHỈ lấy nguyên văn từ lời nói =====
export const OVERLAYS = [
  {{type: 'headsUpDisplay', start: 0, end: TOTAL - 4, name: {json.dumps((option.get('topic') or plan.get('topic') or end_card_settings.get('title') or '').upper(), ensure_ascii=False)}}},   // dấu kênh ● DAVID │ chủ đề (nhận diện chung)
{title_overlay_lines}];

export const SOUND_EFFECTS = [
  // không tiếng ký hiệu đầu clip: highlight vào lời ngay giây 0 (David chốt 06/11/2026)
];

export const TONE = {json.dumps([[round(range_start, 2), round(range_end, 2), tone] for range_start, range_end, tone in tone_ranges])};
export const MUSIC = {{base: {MUSIC_BASE}, duck: {MUSIC_DUCK}, loud: 0.3, loudRanges: [],   // tính theo giọng đo được của clip (khối 09)
  tracks: TONE.map(([start, end, tone]) => ({{file: tone === 'calm' ? '{MUSIC_BY_TONE['calm']}' : '{MUSIC_BY_TONE['lively']}', start, end, gain: tone === 'calm' ? {GAIN[MUSIC_BY_TONE['calm']]} : {GAIN[MUSIC_BY_TONE['lively']]}}}))}};

// Màn chốt: câu kêu gọi NGUYÊN VĂN của người nói (luật highlight). kind: 'comment' | 'save' | 'follow' | 'share'
export const CALL_TO_ACTION = {('{text: ' + json.dumps(call_to_action_text, ensure_ascii=False) + ", kind: 'save'}") if call_to_action else 'null'};

export const HIGHLIGHTS = {{sourceDuration: {clip_duration:.2f}, bar: {'true' if JUMP_STYLE else 'false'}}};   // bar: thanh của cả tập gốc (chỉ kiểu --jump-style)

// Thẻ cuối khoảng 1,8 s sau màn chốt: "Bản đầy đủ trên kênh …" + tên tập gốc + người nói gốc — không nút phát, không chữ tự viết
export const END_CARD = {end_card};
"""
open(os.path.join(montage_dir, 'motion/src/cut-list.js'), 'w', encoding='utf-8').write(output_source)
# GỢI Ý KIỂU THEO DẠNG CÂU (19/11/2026: clip ngắn trước đây chỉ có pow vì máy chỉ viết sẵn pow) → checks/style-suggestions.md.
# Máy dò dạng câu, Claude chọn kiểu cuối cùng và ghi vào scene-plan.md mục "## Chẩn đoán" (render bị chặn tới khi có mục đó).
SENTENCE_PATTERNS = [(r"\b(thứ nhất|thứ hai|một là|hai là|ba là|bước \w+|đầu tiên|tiếp theo|cuối cùng)\b", 'liệt kê / các bước', "illus list · chips · diagram tang (tầng sau cần tầng trước)"),
        (r"\b(không phải|mà là|thay vì|so với|khác với|trước đây)\b", 'so sánh / đổi ý', "illus vs · diagram from-to"),
        (r"\b\d+([.,]\d+)?\s*(%|phần trăm|triệu|nghìn|tỷ|ngày|tháng|năm|phút|lần|người|khách|sao)?\b", 'con số', "illus count (đúng số người nói) · diagram cot"),
        (r"\b(nếu mà|nếu|bởi vì|tại vì|cho nên|dẫn đến|vì thế)\b", 'nhân quả / điều kiện', "illus flow · diagram handoff"),
        (r"\?", 'câu hỏi', "callout · pow (câu hỏi đắt)"),
        (r"\b(phải|hãy|nên|cần)\b.*\b(làm|viết|đo|ghi|thử|bắt đầu)\b", 'giao việc', "action (quote nguyên văn)")]
rows = []
for piece in pieces:
    found = [(sentence_type, suggestion) for pattern, sentence_type, suggestion in SENTENCE_PATTERNS if re.search(pattern, piece['text'], re.I)]
    rows.append(f"| {piece['_timeline_start']:.1f} | {piece['text'][:90]} | {', '.join(sentence_type for sentence_type, _ in found) or 'câu thường / câu đắt'} | {' / '.join(suggestion for _, suggestion in found) or 'pow nếu là cú chốt, không thì để người + phụ đề'} |")
os.makedirs(os.path.join(montage_dir, 'checks'), exist_ok=True)
open(os.path.join(montage_dir, 'checks/style-suggestions.md'), 'w', encoding='utf-8').write(
    "# Gợi ý kiểu theo dạng câu (máy dò — Claude chọn)\n\n| giây | câu | dạng | kiểu gợi ý |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
print(f"→ {montage_dir}/checks/style-suggestions.md · chạy diagnosis.py \"{montage_dir}\" rồi ghi scene-plan.md mục ## Chẩn đoán trước khi render (review-scenes chặn)")
print(f"cut-list.js: {len(pieces)} câu → {segment_count} đoạn (cắt cứng{' + tua' if JUMP_STYLE else ''}), khoảng {timeline_cursor:.1f} s · tông {tone_ranges}"
      + (" · thẻ cuối +1,8 s" if end_card_settings.get('title') else " · ⚠ chưa có thẻ cuối: thêm \"end_card\": {\"title\": <tên tập gốc>} vào options.json"))
