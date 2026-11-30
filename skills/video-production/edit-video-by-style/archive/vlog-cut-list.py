# Viết kịch bản dựng VLOG DÀI nhiều clip từ bảng giữ/bỏ: vlog-cut-list.py <dự án>
# Đầu vào <dự án>/plan.json (Claude viết sau khi xem lời + hình từng clip, multi-segment-video.md 2c):
# {
#   "show": {"name": "NÚI ÔNG KÉT", "tag": "HÀNH HƯƠNG"},                       # dòng góc trên (headsUpDisplay)
#   "teaser": {"clip": "c15", "from": 0.0, "to": 3.5, "text": "câu nói"},     # khoảnh khắc đắt nhất mở đầu (bỏ trống = không có)
#   "title": {"clip": "c12", "from": 0, "eyebrow": "…", "first_line": "…", "second_line": "…", "subtitle": "…"},
#   "fix": {"núi Kép": "núi Két", …},                                          # sửa chính tả phụ đề (regex, không phân biệt hoa thường)
#   "drop_subtitles": ["cụm chữ", …],                                          # dòng phụ đề chứa cụm này = nghe không rõ → bỏ
#   "segments": [{"clip": "c1", "from": 0.3, "to": 34.0, "drop": [[a, b]], "tone": "lively" | "calm",
#              "place": {"eyebrow": "…", "place": "…", "subtitle": "…"},     # thẻ địa điểm khi tới nơi mới (tuỳ chọn)
#              "mute_subtitles": [[a, b]], "fast": false, "skip": true, "volume": 0, "note": "…"}, …],
#              # mute_subtitles: bỏ phụ đề đoạn nghe không rõ · fast=false: không tua · volume: nhân âm lượng clip (0 = tắt — clip có nhạc sẵn, ví dụ flycam TikTok)
#              # skip: bỏ cả clip · note: lý do (vào báo cáo)
#   "intro": {"kind": 1 | 2, "shots": [{"clip": "c23", "at": 16.9, "duration": 1.2, "voice": "câu nguyên văn"}, …]},
#            # MỞ ĐẦU kiểu vlog gần đây của kênh mẫu (multi-segment-video.md 2d): đoạn GHÉP cảnh đắt nhất cả chuyến (số cảnh theo chất liệu —
#            # chỉ cảnh thật sự khác nhau, không cố định độ dài) trên nhạc
#            # sôi động, thẻ tiêu đề nằm ngay trên đoạn ghép. voice = giữ tiếng thật + phụ đề (1–2 cảnh, nguyên văn), còn lại câm.
#            # kind 1: ghép TRƯỚC rồi tới lời chào (mặc định, đoạn ghép đứng đầu video).
#            # kind 2: lời chào TRƯỚC — tách clip chào làm hai mục trong "segments" và đặt {"montage": true} giữa hai mục, ngay sau câu
#            #         chốt kiểu "Let's go / xin được bắt đầu".
#            # "music": "intro-lively" (mặc định) | "intro-calm" — Claude chọn theo nội dung chuyến. Cảnh câm không ghi duration = 2 phách
#            # của bài (khoảng 1,06 s) và nhạc được canh để mọi mối cắt cảnh câm rơi đúng phách.
#            # Có intro thì "teaser" bỏ qua (câu then chốt đặt thành cảnh voice đầu tiên) và "title" không còn đứng riêng.
#   "playlist": "<tên tuyến trong hồ sơ chung music.route>", "music": {"lively": "<bài>", "calm": "<bài>"},   # chọn nhạc theo tuyến hoặc chỉ định thủ công
#   "frame": "vertical" | "horizontal",                                        # chỉ khi David yêu cầu; mặc định theo khung clip nguồn
#   "effects": [                                                               # HIỆU ỨNG theo lời (mốc = giây trong clip gốc)
#     {"type": "pow", "clip": "c3", "at": 130.5, "duration": 2.4, "text": "CHỮ TRÍCH LỜI"},   # chữ to nhấn ý (tối đa 4 chữ, nguyên văn)
#     {"type": "chips", "clip": "c3", "items": [["SỐNG THỌ", 206.0], ["ÍT BỆNH", 207.5]], "duration": 4},   # danh sách hiện theo lời
#     {"type": "action", "clip": "c3", "at": 246.0, "duration": 4.5, "quote": "câu hành động **nhấn**", "done": 248.5},   # thẻ toàn cảnh
#     {"type": "diagram", "clip": "c3", "at": 60.0, "duration": 5, "mode": "layers|rings|timeline|columns|grid|from-to|photo", "label": "…", "items": [{"at": 60.5, "value": "108", "label": "LÃNH ĐẠO"}]},   # sơ đồ nói thay lời / ảnh khung bo góc (khối 07)
#     {"type": "illustration", "clip": "c3", "at": 82.0, "duration": 4, "mode": "flow", "items": [["footsteps", 82.5, "ĐI BỘ"], ["heart", 84.0, "SỐNG THỌ"]], "label": "HARUKU"},
#       # illustration = CẢNH MINH HOẠ toàn màn hình (khối 07, bố cục tự cân): toàn màn hình, phụ đề vẫn chạy, nhãn tối đa 3 chữ trích lời;
#       # mode single · flow · vs (item thứ 4 = true/false) · count ("number": {"to": 15, "at": 83, "unit": "PHÚT"}) · list
#     {"type": "scene", "clip": "c3", "at": 82.0, "duration": 6, "icons": [["fruit", 84.5], ["tree", 92.0]], "quote": "câu nguyên văn **nhấn**"}],   # (cũ — có câu trích dài)
#     # scene = cảnh minh hoạ VẼ toàn màn hình (biểu tượng icons.jsx vẽ dần đúng lúc nhắc + câu nguyên văn), 3–4 cảnh mỗi video
#   # Mật độ khoảng 1 hiệu ứng mỗi 15–20 s, chữ CHỈ trích nguyên văn, đặt đúng mốc nói (multi-segment-video.md 2d) — vlog chủ yếu nói chuyện
#   # mà không có hiệu ứng thì người xem chỉ thấy phụ đề suốt (người dùng chỉ ra 2026-11-04, vlog Haruku).
#   "call_to_action": {"text": "…", "kind": "comment"}, "youtube_end_seconds": 20, "schedule": "…"
# }
# Tự làm: cắt theo from/to trừ drop · đoạn KHÔNG LỜI từ 4 s trở lên (theo word-timestamps.srt) tua 1,8× tiếng nhỏ — giữ cảm giác hành trình mà vẫn có
# nhịp · phụ đề từ word-timestamps.srt (tối đa 9 chữ mỗi dòng, ngắt ở dấu câu/khoảng lặng), bỏ câu Whisper bịa đặt ("Hãy subscribe…") · thẻ địa điểm 3 s ·
# TONE + MUSIC.tracks theo tông từng clip (nhạc cố định của kênh) · tiếng whoosh ở chuyển chặng. Ghi <dự án>/motion/src/cut-list.js +
# <dự án>/checks/vlog-cuts.md (nguồn → video, đoạn bỏ, đoạn tua).
# Khoá trong cut-list.js (file, start, end, from, durationSeconds, leadLine, mainLine, subtext, play, youtubeEndSeconds…) theo lược đồ khuôn ghép (JavaScript đọc).
# SOÁT HÌNH (người dùng chỉ ra 2026-11-04: giữ 18 s cuối c13 vì có lời hỏi đường — hình vẫn trong túi rồi lật ngang/lộn ngược):
#   ⚠ in cảnh báo khi đoạn giữ chạm đoạn hỏng của speech-frame.py (checks/cN/speech-frame.txt) — hình hỏng thì BỎ kể cả có lời;
#   ghi checks/segments/<cN>_<k>.jpg = 1 khung/giây của từng đoạn giữ → Claude XEM HẾT trước khi render (bắt hình lật/xoay/quay loạn,
#   thứ không dò được bằng độ sáng), sửa plan.json rồi chạy lại.
import difflib, json, math, os, re, shutil, subprocess, sys

project_dir = os.path.expanduser(sys.argv[1])
plan = json.load(open(os.path.join(project_dir, 'plan.json'), encoding='utf-8'))
FAST_GAP, FAST_RATE, FAST_VOLUME = 4.0, 1.8, 0.35
FPS = 30
snap_to_frame = lambda seconds: round(seconds * FPS) / FPS
FAKE_SPEECH = re.compile(r'subscribe|Ghiền Mì Gõ|La La School|bỏ lỡ những video|theo dõi và hẹn gặp lại', re.I)
SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))
SHARED_MUSIC_PROFILE = json.load(open(os.path.join(SCRIPT_DIR, '../../brand-profiles/shared.json'), encoding='utf-8'))['music']
GAIN = SHARED_MUSIC_PROFILE['level']   # mức cân từng bài: MỘT nguồn ở hồ sơ chung
# Bài cho đoạn ghép mở đầu (assets/music, chọn 2026-11-04 theo chất intro vlog kênh mẫu): (nhịp s, pha phách đầu s) đo bằng onset
#   intro-lively = Upbeat (alex-morgan) — chuyến vui, du lịch · intro-calm = Inspiring Documentary (AtlasAudio) — hành hương, từ thiện, ý nghĩa
BEAT = {'intro-lively': (0.530, 0.015), 'intro-calm': (0.530, 0.040)}
BRAND = json.load(open(os.path.join(SCRIPT_DIR, '../../asset-library/brand.json'), encoding='utf-8'))
SOUND_EFFECTS_DIR = os.path.join(SCRIPT_DIR, '../assets/sound-effects')
MUSIC_DIR = os.path.join(SCRIPT_DIR, '../../cut-highlights/assets/music')
intro_music = None
MUSIC_BY_TONE = {'lively': 'lively-1', 'calm': 'calm-1'}
# plan.json "playlist" (hồ sơ chung music.route, David chốt 08/11: chọn nhạc theo nội dung từ cả kho) → bài đầu của tuyến cho đoạn sôi động;
# "music": {"lively": "<bài>", "calm": "<bài>"} chỉ định thủ công
PLAYLISTS = SHARED_MUSIC_PROFILE['route']
if plan.get('playlist') in PLAYLISTS and PLAYLISTS[plan['playlist']]['tracks']:
    MUSIC_BY_TONE['lively'] = PLAYLISTS[plan['playlist']]['tracks'][0]
MUSIC_BY_TONE.update(plan.get('music') or {})

def parse_timestamp(text):
    hours, minutes, seconds = text.replace(',', '.').split(':'); return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
def read_srt(path):
    entries = []
    if not os.path.exists(path): return entries
    for block in open(path, encoding='utf-8').read().split('\n\n'):
        lines = block.strip().split('\n')
        if len(lines) >= 3 and lines[2].strip():
            start_text, end_text = lines[1].split(' --> '); entries.append((parse_timestamp(start_text), parse_timestamp(end_text), ' '.join(lines[2:]).strip()))
    return entries
def clip_duration(clip_id):
    for row in open(os.path.join(project_dir, 'clips.tsv'), encoding='utf-8'):
        fields = row.rstrip('\n').split('\t')
        if fields[0] == clip_id: return float(fields[3].rstrip('s'))
    raise SystemExit(f'không thấy {clip_id} trong clips.tsv')
def subtract_ranges(start, end, removed_ranges):
    parts = [(start, end)]
    for removed_start, removed_end in sorted(removed_ranges):
        parts = [kept for (part_start, part_end) in parts for kept in ((part_start, min(part_end, removed_start)), (max(part_start, removed_end), part_end)) if kept[1] - kept[0] > 0.25]
    return parts
def fix_text(text, capitalize=True):
    for pattern, replacement in plan.get('fix', {}).items(): text = re.sub(pattern, replacement, text, flags=re.I)
    return text[:1].upper() + text[1:] if text and capitalize else text
DROPPED_SUBTITLES = re.compile('|'.join(map(re.escape, plan.get('drop_subtitles', []))), re.I) if plan.get('drop_subtitles') else None
normalize = lambda word: re.sub(r'[^\w]', '', word.lower())
CONJUNCTIONS = {'thì', 'mà', 'để', 'nhưng', 'nên', 'hay', 'và', 'là', 'của', 'với', 'cho', 'từ', 'vì', 'khi', 'nếu', 'rồi', 'còn', 'cũng',
                'này', 'đây', 'đó', 'ở', 'mọi', 'các', 'chúng', 'bây', 'tức', 'ví', 'giống', 'như'}
BAD_LINE_ENDINGS = {'nhưng', 'và', 'thì', 'là', 'mà', 'của', 'trong', 'một', 'cái', 'rất', 'các', 'những', 'để', 'cho', 'với', 'từ', 'khi',
                    'nếu', 'vì', 'bởi', 'sẽ', 'đã', 'đang', 'được', 'như', 'hay', 'thật', 'tất', 'đúng', 'có', 'ví', 'tức', 'giống', 'nên'}

raw_segments, subtitle_entries, tones, overlays, sound_effects, report = [], [], [], [], [], []
timeline_cursor = 0.0
def add_segment(segment, tone):
    global timeline_cursor
    duration = segment.get('freeze') or (segment['to'] - segment['from']) / segment.get('rate', 1)
    segment['_start'] = timeline_cursor; raw_segments.append(segment); tones.append((timeline_cursor, timeline_cursor + snap_to_frame(duration), tone)); timeline_cursor += snap_to_frame(duration)
    return segment

INTRO = plan.get('intro')
teaser = None if INTRO else plan.get('teaser')
if teaser:
    add_segment({'id': 'teaser', 'clip': teaser['clip'], 'from': teaser['from'], 'to': teaser['to'], 'volume': 1}, 'lively')
    overlays.append(f"  {{type: 'teaserTag', start: 0, end: segmentEnd('teaser')}},")
    if teaser.get('text'):                                # câu nói trong đoạn mở đầu (nguyên văn) — phụ đề cả đoạn
        subtitle_entries.append(f"  ['teaser', {teaser['from']:.2f}, {teaser['to']:.2f}, {json.dumps(teaser['text'], ensure_ascii=False)}, []],")
title = plan.get('title')
def title_overlay(start_expression, end_expression, over=False):
    # Khoá leadLine, mainLine, subtext là lược đồ thẻ tiêu đề của khuôn ghép (JavaScript đọc); plan.json dùng first_line, second_line, subtitle.
    return (f"  {{type: 'title', {'over: true, ' if over else ''}start: {start_expression}, end: {end_expression}, eyebrow: {json.dumps(title.get('eyebrow', ''), ensure_ascii=False)}, "
            f"leadLine: {json.dumps(title['first_line'], ensure_ascii=False)}, mainLine: {json.dumps(title['second_line'], ensure_ascii=False)}, subtext: {json.dumps(title.get('subtitle', ''), ensure_ascii=False)}}},")
def emit_montage():
    # đoạn ghép mở đầu: cảnh câm chạy trên nhạc intro, cảnh `voice` giữ tiếng thật; tiêu đề nằm trên dải cảnh câm (không chồng phụ đề)
    global intro_music
    montage_start = timeline_cursor; quiet_ranges = []
    music_name = INTRO.get('music', 'intro-lively'); beat, phase = BEAT[music_name]
    for shot_index, shot in enumerate(INTRO['shots']):
        segment_id = f'm{shot_index + 1}'; shot_duration = shot.get('duration', 1.2 if shot.get('voice') else round(2 * beat, 3))
        if not shot.get('voice'):
            if quiet_ranges and abs(quiet_ranges[-1][1] - timeline_cursor) < 1e-6: quiet_ranges[-1][1] = timeline_cursor + snap_to_frame(shot_duration)
            else: quiet_ranges.append([timeline_cursor, timeline_cursor + snap_to_frame(shot_duration)])
        add_segment({'id': segment_id, 'clip': shot['clip'], 'from': shot['at'], 'to': round(shot['at'] + shot_duration, 3), 'volume': 1 if shot.get('voice') else 0}, 'intro')
        if shot.get('voice'):
            subtitle_entries.append(f"  [{json.dumps(segment_id)}, {shot['at']:.2f}, {shot['at'] + shot_duration:.2f}, {json.dumps(fix_text(shot['voice']), ensure_ascii=False)}, []],")
    # nhạc intro vào từ đầu đoạn ghép; điểm vào bài chọn sao cho một phách rơi đúng đầu dải cảnh câm đầu tiên → mọi mối cắt 2 phách khớp nhịp
    first_quiet_start = quiet_ranges[0][0] if quiet_ranges else montage_start
    music_offset = phase + beat * math.ceil((first_quiet_start - montage_start - phase) / beat) - (first_quiet_start - montage_start)
    intro_music = {'file': music_name, 'from': round(music_offset, 3), 'loud': [[round(range_start, 2), round(range_end, 2)] for range_start, range_end in quiet_ranges]}
    if title:
        longest_quiet = max(quiet_ranges, key=lambda quiet_range: quiet_range[1] - quiet_range[0]) if quiet_ranges else [montage_start, timeline_cursor]   # dải cảnh câm dài nhất
        overlays.append(title_overlay(f"{longest_quiet[0] + 0.1:.2f}", f"{min(longest_quiet[1], longest_quiet[0] + 3.3):.2f}", over=True))
        sound_effects.append(f"  {{file: '{BRAND['sting'][:-4]}', at: {longest_quiet[0]:.2f}, volume: {BRAND['stingVolume']}}},")   # tiếng ký hiệu kênh ở tiêu đề (cả 4 loại)
    return timeline_cursor
if INTRO and INTRO.get('kind', 1) == 1 and not any(segment_plan.get('montage') for segment_plan in plan['segments']):
    heads_up_display_start = emit_montage()
elif title and not INTRO:
    add_segment({'id': 'title', 'clip': title['clip'], 'from': title.get('from', 0), 'to': title.get('from', 0) + 2.8, 'volume': 0, 'grade': 'title'}, 'lively')
    overlays.append(title_overlay("segmentStart('title')", "segmentEnd('title')"))
    sound_effects += ["  {file: 'whoosh', at: segmentStart('title') - 0.25, volume: 0.8},", "  {file: 'boom', at: segmentStart('title'), volume: 0.9},",
                      "  {file: 'sting', at: segmentStart('title') + 0.05, volume: 0.55},"]
if not INTRO: heads_up_display_start = timeline_cursor

source_total = kept_total = 0.0
LOWERCASE_WORDS, PROPER_NAMES, WORD_PAIRS = set(), set(), {}   # từ thường · tên riêng (viết hoa ở GIỮA dòng: Nhật Bản, Haruku…)
for segment_plan in plan['segments']:
    if segment_plan.get('montage'): continue
    for _, _, text in read_srt(os.path.join(project_dir, 'checks', segment_plan['clip'], 'transcript.srt')):
        line_words = re.findall(r'\w+', text)
        LOWERCASE_WORDS |= {word for word in line_words if word.islower()}
        PROPER_NAMES |= {word for word in line_words[1:] if word[:1].isupper()}
        lower_words = [word.lower() for word in line_words]
        for index in range(len(lower_words) - 1): WORD_PAIRS[(lower_words[index], lower_words[index + 1])] = WORD_PAIRS.get((lower_words[index], lower_words[index + 1]), 0) + 1
# cặp chữ lặp từ 2 lần trở lên trong lời (bí mật, đi bộ, sức khỏe, sắp xếp…) gần như từ ghép → không ngắt dòng giữa hai chữ
COMPOUND_WORDS = {pair for pair, count in WORD_PAIRS.items() if count >= 2 and not (pair[0] in BAD_LINE_ENDINGS and pair[1] in CONJUNCTIONS)}
for replacement in plan.get('fix', {}).values():          # chữ đã sửa thủ công (phạm trù, bộ môn…) cũng là từ ghép
    replacement_words = [normalize(word) for word in replacement.split()]; COMPOUND_WORDS |= {(replacement_words[index], replacement_words[index + 1]) for index in range(len(replacement_words) - 1)}
warnings, review_sheets, seen_clips, segment_counter = [], [], set(), {}
for segment_plan in plan['segments']:
    if segment_plan.get('montage'):                       # kind 2: đoạn ghép chen sau câu chào
        heads_up_display_start = emit_montage(); continue
    clip_id, tone = segment_plan['clip'], segment_plan.get('tone', 'lively')
    source_duration = clip_duration(clip_id)
    if clip_id not in seen_clips: source_total += source_duration; seen_clips.add(clip_id)   # một clip tách làm hai mục (kind 2) chỉ tính nguồn một lần
    range_start, range_end = max(0.0, segment_plan.get('from', 0.3)), min(source_duration, segment_plan.get('to', source_duration - 0.3))
    kept_ranges = [] if segment_plan.get('skip') else subtract_ranges(range_start, range_end, segment_plan.get('drop', []))   # skip: bỏ cả clip (trùng / hỏng) — vẫn tính vào tổng nguồn
    words = [word for word in read_srt(os.path.join(project_dir, 'checks', clip_id, 'word-timestamps.srt'))]
    fake_ranges = [(start, end) for start, end, text in read_srt(os.path.join(project_dir, 'checks', clip_id, 'transcript.srt')) if FAKE_SPEECH.search(text)]
    muted_ranges = [tuple(muted) for muted in segment_plan.get('mute_subtitles', [])]
    words = [word for word in words if not any(start - 0.2 <= word[0] <= end + 0.2 for start, end in fake_ranges + muted_ranges)]
    transcript_lines = [(line_start, line_end, text) for line_start, line_end, text in read_srt(os.path.join(project_dir, 'checks', clip_id, 'transcript.srt'))
                        if not FAKE_SPEECH.search(text) and not any(line_start < end and line_end > start for start, end in muted_ranges)]
    # Whisper ngắt dòng giữa câu ("…bây giờ sẽ là quá / Trình hành hương…") → nối các dòng chưa có dấu kết câu thành một câu,
    # chữ đầu dòng nối hạ chữ thường nếu nó là từ thường (có xuất hiện viết thường ở đâu đó trong lời)
    sentences = []
    for line_start, line_end, text in transcript_lines:
        if sentences and not re.search(r'[.?!…]$', sentences[-1][2]) and line_start - sentences[-1][1] < 0.6:
            first_word, rest = (text.split(' ', 1) + [''])[:2]
            separator = ' '
            if re.sub(r'\W', '', first_word) in PROPER_NAMES: pass             # tên riêng giữa câu → giữ hoa
            elif first_word.lower() in LOWERCASE_WORDS: first_word = first_word.lower()   # từ thường bị Whisper viết hoa đầu dòng → hạ
            elif first_word[:1].isupper(): separator = '. '                      # hoa, không phải tên riêng → câu mới
            # (ví dụ "Chúc mừng một ngày tốt lành / Gần đây thì…" — trước 2026-11-04 bị nối thành "…tốt lành Gần đây")
            sentences[-1] = (sentences[-1][0], line_end, (sentences[-1][2] + separator + first_word + (' ' + rest if rest else '')).strip())
        else: sentences.append((line_start, line_end, text))
    try: broken_frame_ranges = [tuple(float(value) for value in row.split()[0].split('-')) + (row.split()[1],)
                                for row in open(os.path.join(project_dir, 'checks', clip_id, 'speech-frame.txt'), encoding='utf-8') if row.strip()]
    except FileNotFoundError: broken_frame_ranges = []
    for kept_start, kept_end in kept_ranges:
        for broken_start, broken_end, reason in broken_frame_ranges:
            if min(kept_end, broken_end) - max(kept_start, broken_start) >= 0.5:
                warnings.append(f"{clip_id} giữ {kept_start:.1f}–{kept_end:.1f} chạm đoạn hỏng {broken_start:.1f}–{broken_end:.1f} {reason}")
        review_sheets.append((clip_id, kept_start, kept_end))
    first_piece = True; counter = segment_counter.get(clip_id, 0)
    for kept_start, kept_end in kept_ranges:
        # đoạn không lời từ 4 s trở lên → tua (trừ khi fast=false)
        kept_words = [word for word in words if kept_start <= word[0] < kept_end]
        silent_ranges = []
        if segment_plan.get('fast', True):
            gaps, last_word_end = [], kept_start
            for word in kept_words:
                if word[0] - last_word_end >= FAST_GAP: gaps.append((last_word_end + 0.4, word[0] - 0.4))
                last_word_end = max(last_word_end, word[1])
            if kept_end - last_word_end >= FAST_GAP: gaps.append((last_word_end + 0.4, kept_end))
            silent_ranges = [(start, end) for start, end in gaps if end - start >= FAST_GAP - 0.8]
        cursor = kept_start
        pieces = []
        for start, end in silent_ranges:
            if start - cursor > 0.25: pieces.append((cursor, start, False))
            pieces.append((start, end, True)); cursor = end
        if kept_end - cursor > 0.25: pieces.append((cursor, kept_end, False))
        for piece_start, piece_end, fast in pieces:
            counter += 1; segment_counter[clip_id] = counter; segment_id = f'{clip_id}_{counter}'
            segment = {'id': segment_id, 'clip': clip_id, 'from': round(piece_start, 2), 'to': round(piece_end, 2), 'volume': round((FAST_VOLUME if fast else 1) * segment_plan.get('volume', 1), 3)}
            if fast: segment['rate'] = FAST_RATE
            if tone == 'calm' and not fast: segment['grade'] = 'calm'
            add_segment(segment, tone); kept_total += (piece_end - piece_start) / (FAST_RATE if fast else 1)
            if first_piece and segment_plan.get('place'):
                place = segment_plan['place']
                overlays.append(f"  {{type: 'location', start: segmentStart('{segment_id}') + 0.3, end: segmentStart('{segment_id}') + 3.3, eyebrow: {json.dumps(place.get('eyebrow', 'ĐIỂM TIẾP THEO'), ensure_ascii=False)}, "
                                f"place: {json.dumps(place['place'], ensure_ascii=False)}, subtext: {json.dumps(place.get('subtitle', ''), ensure_ascii=False)}}},")
                if tone == 'lively': sound_effects.append(f"  {{file: 'whoosh', at: segmentStart('{segment_id}') + 0.1, volume: 0.5}},")
            first_piece = False
            if fast: continue
            # phụ đề: theo CÂU của transcript.srt (có dấu câu), câu dài chia thành dòng tối đa 9 chữ cân nhau, ngắt sau dấu câu / trước
            # từ nối; mốc chia theo số ký tự trong câu (mốc từng chữ Whisper không có dấu câu → ngắt lủng củng "…này bây / Giờ sẽ…")
            for sentence_start, sentence_end, text in sentences:
                if sentence_end <= piece_start or sentence_start >= piece_end: continue
                tokens = fix_text(text, capitalize=False).split()   # sửa chính tả TRƯỚC khi chia (tên riêng không bị tách đôi)
                # mốc TỪNG CHỮ: khớp chữ của câu với word-timestamps.srt (difflib), chữ không khớp nội suy. Chữ rơi ngoài đoạn giữ thì bỏ —
                # trước 2026-11-04 cả câu được giữ theo tỉ lệ ký tự nên tràn chữ của đoạn đã cắt ("…tốt lành thật ra", "David xin chào…")
                nearby_words = [word for word in words if sentence_start - 0.6 <= word[0] <= sentence_end + 0.3]
                matcher = difflib.SequenceMatcher(None, [normalize(token) for token in tokens], [normalize(word[2]) for word in nearby_words], autojunk=False)
                token_starts = [None] * len(tokens); token_ends = [None] * len(tokens)
                for token_index, word_index, size in matcher.get_matching_blocks():
                    for step in range(size): token_starts[token_index + step], token_ends[token_index + step] = nearby_words[word_index + step][0], nearby_words[word_index + step][1]
                known_indexes = [index for index in range(len(tokens)) if token_starts[index] is not None]
                for index in range(len(tokens)):
                    if token_starts[index] is None:
                        previous_known = max((known for known in known_indexes if known < index), default=None); next_known = min((known for known in known_indexes if known > index), default=None)
                        time_before = token_starts[previous_known] if previous_known is not None else sentence_start; time_after = token_starts[next_known] if next_known is not None else sentence_end
                        index_before = previous_known if previous_known is not None else -1; index_after = next_known if next_known is not None else len(tokens)
                        token_starts[index] = time_before + (time_after - time_before) * (index - index_before) / max(1, index_after - index_before); token_ends[index] = token_starts[index] + 0.2
                kept_indexes = [index for index in range(len(tokens)) if piece_start - 0.05 <= token_starts[index] < piece_end - 0.05]
                if not kept_indexes: continue
                tokens = [tokens[index] for index in kept_indexes]; token_starts = [token_starts[index] for index in kept_indexes]; token_ends = [token_ends[index] for index in kept_indexes]
                line_count = max(1, -(-len(tokens) // 9)); line_size = len(tokens) / line_count   # line_count tách khỏi counter (số đếm đoạn → trùng id)
                def break_score(position, target):
                    # chỗ ngắt: khoảng ngừng giọng nói > sau dấu câu > trước từ nối; dòng KHÔNG kết bằng từ đệm/nối ("nhưng | mà",
                    # "rất | là", "trong | đó"); cấm tách tên riêng
                    score = -abs(position - target) * 0.6 + min(2.5, max(0.0, token_starts[position] - token_ends[position - 1]) * 6)
                    if re.search(r'[,.?!…]$', tokens[position - 1]): score += 3
                    if normalize(tokens[position]) in CONJUNCTIONS: score += 1.5
                    if normalize(tokens[position - 1]) in BAD_LINE_ENDINGS: score -= 3
                    if (normalize(tokens[position - 1]), normalize(tokens[position])) in COMPOUND_WORDS: score -= 4
                    if tokens[position - 1][:1].isupper() and tokens[position][:1].isupper(): score -= 6
                    return score
                line_breaks = []
                for line_number in range(1, line_count):
                    target = round(line_number * line_size)
                    candidates = [position for position in range(target - 4, target + 5) if 2 <= position <= len(tokens) - 2 and (not line_breaks or position > line_breaks[-1] + 1)]
                    line_breaks.append(max(candidates, key=lambda position: break_score(position, target)) if candidates else target)
                bounds = [0] + line_breaks + [len(tokens)]
                for line_number in range(len(bounds) - 1):
                    line_tokens = tokens[bounds[line_number]:bounds[line_number + 1]]
                    if not line_tokens: continue
                    line_start = token_starts[bounds[line_number]]
                    line_end = token_starts[bounds[line_number + 1]] if bounds[line_number + 1] < len(tokens) else min(piece_end, max(sentence_end, token_ends[-1]))
                    line_start, line_end = max(piece_start, line_start), min(piece_end, line_end)
                    if line_end - line_start < 0.3: continue
                    line_text = fix_text(' '.join(line_tokens).strip(' ,'), capitalize=(line_number == 0 or re.search(r'[.?!…]$', tokens[bounds[line_number] - 1] if bounds[line_number] else '')))
                    if DROPPED_SUBTITLES and DROPPED_SUBTITLES.search(line_text): continue   # câu nghe không rõ → bỏ phụ đề, không đoán (plan.drop_subtitles)
                    subtitle_entries.append(f"  [{json.dumps(segment_id)}, {line_start:.2f}, {line_end:.2f}, {json.dumps(line_text, ensure_ascii=False)}, []],")
    report.append(f"| {clip_id} | {source_duration:.1f} | {'BỎ CẢ CLIP' if segment_plan.get('skip') else f'{range_start:.1f}–{range_end:.1f}'} | {', '.join(f'{start:.0f}–{end:.0f}' for start, end in segment_plan.get('drop', [])) or '—'} | {tone} | {segment_plan.get('note', '')} |")

# ===== HIỆU ỨNG theo lời (plan.effects) — mốc giây trong clip gốc → đoạn chứa mốc đó (bỏ đoạn tua) =====
def segment_at(clip_id, source_seconds):
    for segment in raw_segments:
        if segment['clip'] == clip_id and not segment['id'].startswith('m') and segment['from'] - 0.01 <= source_seconds < segment['to'] and segment.get('rate', 1) == 1: return segment
    warnings.append(f"hiệu ứng: {clip_id} {source_seconds:.1f} không nằm trong đoạn giữ (hoặc nằm trong đoạn tua) → bỏ"); return None
for effect in plan.get('effects', []):
    effect_type, clip_id = effect['type'], effect['clip']
    if effect_type == 'zoom':   # không zoom vào / ra (13/11/2026 — David: không thẩm mỹ)
        continue
    anchor_seconds = effect['at'] if effect_type != 'chips' else effect['items'][0][1] - 0.3
    segment = segment_at(clip_id, anchor_seconds)
    if not segment: continue
    start_expression = f"timelineTime('{segment['id']}', {anchor_seconds:.2f})"; end_expression = f"{start_expression} + {effect.get('duration', 2.4)}"
    if effect_type == 'pow':
        overlays.append(f"  {{type: 'pow', start: {start_expression}, end: {end_expression}, text: {json.dumps(effect['text'], ensure_ascii=False)}}},")
        sound_effects.append(f"  {{file: 'pop', at: {start_expression}, volume: 0.5}},")
    elif effect_type == 'chips':
        items = ', '.join(f"[{json.dumps(text, ensure_ascii=False)}, timelineTime('{segment['id']}', {at:.2f})]" for text, at in effect['items'])
        overlays.append(f"  {{type: 'chips', start: {start_expression}, end: {start_expression} + {effect.get('duration', 4)}, items: [{items}]}},")
        sound_effects += [f"  {{file: 'ding{min(4, index + 1)}', at: timelineTime('{segment['id']}', {at:.2f}), volume: 0.4}}," for index, (text, at) in enumerate(effect['items'])]
    elif effect_type == 'scene':                          # cảnh minh hoạ vẽ: icons [[tên, giây clip]] + câu nguyên văn
        icons = ', '.join(f"[{json.dumps(icon_name)}, timelineTime('{segment['id']}', {at:.2f})]" for icon_name, at in effect['icons'])
        overlays.append(f"  {{type: 'scene', start: {start_expression}, end: {end_expression}, icons: [{icons}], quote: {json.dumps(effect['quote'], ensure_ascii=False)}, flow: {json.dumps(effect.get('flow', True))}}},")
        sound_effects.append(f"  {{file: 'whoosh', at: {start_expression}, volume: 0.45}},")
    elif effect_type == 'illustration':                          # CẢNH MINH HOẠ 2 TRẠNG THÁI (khối 07): items [[icon, giây clip, nhãn?, good?]] + label tối đa 3 chữ
        items = ', '.join('{' + f"icon: {json.dumps(item[0])}, at: timelineTime('{segment['id']}', {item[1]:.2f})" + (f", label: {json.dumps(item[2], ensure_ascii=False)}" if len(item) > 2 and item[2] else '')
                          + (f", good: {json.dumps(item[3])}" if len(item) > 3 else '') + '}' for item in effect['items'])
        number = effect.get('number'); number_text = (f", counter: {{to: {number['to']}, from: {number.get('from', 0)}, at: timelineTime('{segment['id']}', {number['at']:.2f}), unit: {json.dumps(number.get('unit', ''), ensure_ascii=False)}}}" if number else '')
        overlays.append(f"  {{type: 'illustration', start: {start_expression}, end: {end_expression}, mode: {json.dumps(effect.get('mode', 'single'))}, items: [{items}], label: {json.dumps(effect.get('label', ''), ensure_ascii=False)}{number_text}}},")
        sound_effects.append(f"  {{file: 'whoosh', at: {start_expression}, volume: 0.4}},")
    elif effect_type == 'diagram':                        # SƠ ĐỒ NÓI THAY LỜI (khối 07, 2026-11-05): items [{at: giây clip, value?, label, subtext?, fillTo?, photo?, credit?, icon?}]
        def diagram_item(item):
            pairs = [f"at: timelineTime('{segment['id']}', {item['at']:.2f})"] + [f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in item.items() if key != 'at']
            return '{' + ', '.join(pairs) + '}'
        items = ', '.join(diagram_item(item) for item in effect['items'])
        overlays.append(f"  {{type: 'diagram', start: {start_expression}, end: {end_expression}, mode: {json.dumps(effect.get('mode', 'layers'))}, items: [{items}], label: {json.dumps(effect.get('label', ''), ensure_ascii=False)}, total: {int(effect.get('total', 0))}}},")
        sound_effects.append(f"  {{file: 'whoosh', at: {start_expression}, volume: 0.4}},")
    elif effect_type == 'action':
        overlays.append(f"  {{type: 'action', start: {start_expression}, end: {end_expression}, quote: {json.dumps(effect['quote'], ensure_ascii=False)}, doneAt: timelineTime('{segment['id']}', {effect.get('done', effect['at'] + 2):.2f})}},")
        sound_effects.append(f"  {{file: 'whoosh', at: {start_expression}, volume: 0.5}},")

# gộp tông → nhạc
tone_ranges = []
for range_start, range_end, tone in tones:
    if tone_ranges and tone_ranges[-1][2] == tone: tone_ranges[-1][1] = range_end
    else: tone_ranges.append([range_start, range_end, tone])
call_to_action = plan.get('call_to_action', {'text': '', 'kind': 'comment'})
# MỨC NHẠC KHI CÓ LỜI theo độ to GIỌNG thật của video (người dùng chỉ ra 2026-11-04: vlog Haruku giọng −32 LUFS, mức cố định
# duck 0,08 → nhạc chỉ dưới giọng khoảng 5 dB, lấn lời). Bài đã cân gain về khoảng −15,5 LUFS → duck = nhạc thấp hơn giọng SPEECH_GAP LU.
SPEECH_GAP = BRAND['musicGapVlogLU']
def integrated_loudness(clip_id):
    log = subprocess.run(['ffmpeg', '-nostats', '-i', os.path.join(project_dir, 'motion/public/video-segments', clip_id + '.mp4'), '-af', 'ebur128', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    values = re.findall(r'I:\s+(-?[\d.]+) LUFS', log)
    return float(values[-1]) if values else -23.0
used_clips = [(segment_plan['clip'], segment_plan.get('to', clip_duration(segment_plan['clip'])) - segment_plan.get('from', 0)) for segment_plan in plan['segments'] if segment_plan.get('clip') and not segment_plan.get('skip')]
speech_loudness = 10 * math.log10(sum(duration * 10 ** (integrated_loudness(clip_id) / 10) for clip_id, duration in used_clips) / max(1e-6, sum(duration for _, duration in used_clips)))
duck = round(min(0.08, 10 ** ((speech_loudness - SPEECH_GAP + 15.5) / 20)), 3)
base = round(min(0.2, duck * 1.6), 3)                     # chỗ ngừng nói: nhạc nhích lên nhẹ (nhân 2,5 nghe dập dình)
tracks = []
for range_start, range_end, tone in tone_ranges:
    music_file = intro_music['file'] if tone == 'intro' else MUSIC_BY_TONE['calm'] if tone == 'calm' else MUSIC_BY_TONE['lively']
    tracks.append({'file': music_file, 'start': round(range_start, 2), 'end': round(range_end, 2), 'gain': GAIN[music_file], **({'from': intro_music['from']} if tone == 'intro' else {})})
last_segment = next((segment for segment in reversed(raw_segments) if not segment['id'].startswith('m')), raw_segments[-1])
end_card = {'title': plan.get('show', {}).get('name', ''), 'speaker': BRAND['name'], 'clip': last_segment['clip'], 'at': round(max(last_segment['from'], last_segment['to'] - 1.0), 2),
           'durationSeconds': BRAND['endCardDuration'] + (plan.get('youtube_end_seconds') or 0), 'play': False, 'youtubeEndSeconds': plan.get('youtube_end_seconds') or 0, 'schedule': plan.get('schedule', '')}   # youtube_end_seconds: màn kết YouTube 15–20 s
sting_destination = os.path.join(project_dir, 'motion/public/sound-effects', BRAND['sting'])
if not os.path.exists(sting_destination): shutil.copy(os.path.join(SOUND_EFFECTS_DIR, BRAND['sting']), sting_destination)
for music_file in {track['file'] for track in tracks}:       # chép bài cần dùng vào dự án (nhạc cố định của kênh)
    destination = os.path.join(project_dir, 'motion/public/sound-effects', music_file + '.mp3')
    if not os.path.exists(destination): shutil.copy(os.path.join(MUSIC_DIR, music_file + '.mp3'), destination)
template = open(os.path.join(project_dir, 'motion/src/cut-list.js'), encoding='utf-8').read()
head = template[:template.index('const RAW = [')]
# Khung theo video gốc (David 26/11/2026): đa số thời lượng clip nguồn quyết định; plan.json "frame": "vertical"|"horizontal" chỉ khi David yêu cầu
def clip_size(clip_id):
    return [int(value) for value in subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
        '-of', 'csv=p=0', os.path.join(project_dir, 'motion/public/video-segments', clip_id + '.mp4')], text=True).split()[0].split(',')[:2]]
is_horizontal = sum(duration for clip_id, duration in used_clips if clip_size(clip_id)[0] >= clip_size(clip_id)[1]) >= sum(duration for _, duration in used_clips) / 2
if plan.get('frame') in ('vertical', 'horizontal'): is_horizontal = plan['frame'] == 'horizontal'
output_width, output_height = (1920, 1080) if is_horizontal else (1080, 1920)
head = re.sub(r'export const WIDTH = \d+;', f'export const WIDTH = {output_width};', head)
head = re.sub(r'export const HEIGHT = \d+;', f'export const HEIGHT = {output_height};', head)
middle = template[template.index('let accumulatedSeconds = 0;'):template.index('// ===== Phụ đề')]
raw_source = ',\n'.join('  ' + json.dumps({key: value for key, value in segment.items() if not key.startswith('_')}, ensure_ascii=False) for segment in raw_segments)
show = plan.get('show', {})
output_source = f"""{head}// Viết bởi edit-video-by-style/archive/vlog-cut-list.py từ plan.json — sửa plan.json rồi chạy lại (không sửa thủ công file này).
const RAW = [
{raw_source}
];

{middle}// ===== Phụ đề (word-timestamps.srt, đã sửa chính tả theo plan.fix) =====
const RAW_SUBTITLES = [
{chr(10).join(subtitle_entries)}
];
export const SUBTITLES = RAW_SUBTITLES.map(([id, fromSeconds, toSeconds, text, highlights]) => ({{start: timelineTime(id, fromSeconds), end: timelineTime(id, toSeconds), text, highlights}}));

export const OVERLAYS = [
  {{type: 'headsUpDisplay', start: {heads_up_display_start:.2f}, end: TOTAL - 4, name: {json.dumps(show.get('name', ''), ensure_ascii=False)}, tag: {json.dumps(show.get('tag', ''), ensure_ascii=False)}}},
{chr(10).join(overlays)}
];

export const SOUND_EFFECTS = [
{chr(10).join(sound_effects)}
];

export const TONE = {json.dumps([[round(range_start, 2), round(range_end, 2), tone] for range_start, range_end, tone in tone_ranges])};
// giọng khoảng {speech_loudness:.1f} LUFS → nhạc dưới giọng khoảng {SPEECH_GAP} LU
export const MUSIC = {{base: {base}, duck: {duck}, loud: 0.3, loudRanges: {json.dumps(intro_music['loud'] if intro_music else [])},
  tracks: {json.dumps(tracks)}}};

export const CALL_TO_ACTION = {json.dumps(call_to_action, ensure_ascii=False)};
export const HIGHLIGHTS = null;

// Thẻ cuối nhận diện (cả 4 loại video): chủ đề + tên kênh, sau màn chốt CALL_TO_ACTION
export const END_CARD = {json.dumps(end_card, ensure_ascii=False)};
"""
open(os.path.join(project_dir, 'motion/src/cut-list.js'), 'w', encoding='utf-8').write(output_source)
report_lines = [f"# Cắt vlog — nguồn {source_total / 60:.1f} phút → video {timeline_cursor / 60:.1f} phút ({timeline_cursor / source_total:.0%})", "",
                "| Clip | Dài (s) | Giữ | Bỏ | Tông | Ghi chú |", "|---|---|---|---|---|---|"] + report
if warnings: report_lines += ["", "## ⚠ Đoạn giữ chạm hình hỏng (speech-frame.py) — bỏ, hoặc xem tờ soát và ghi lý do giữ vào note", ""] + [f"- {warning}" for warning in warnings]
open(os.path.join(project_dir, 'checks', 'vlog-cuts.md'), 'w', encoding='utf-8').write('\n'.join(report_lines) + '\n')
review_dir = os.path.join(project_dir, 'checks', 'segments'); os.makedirs(review_dir, exist_ok=True)
for file_name in os.listdir(review_dir): os.remove(os.path.join(review_dir, file_name))
for sheet_index, (clip_id, kept_start, kept_end) in enumerate(review_sheets):
    frame_count = max(1, int(kept_end - kept_start))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{kept_start:.2f}', '-to', f'{kept_end:.2f}', '-i', os.path.join(project_dir, 'motion/public/video-segments', clip_id + '.mp4'),
                    '-vf', f'fps=1,scale=120:-2,tile=10x{(frame_count + 9) // 10}', '-frames:v', '1', os.path.join(review_dir, f'{sheet_index:03d}_{clip_id}_{kept_start:.0f}-{kept_end:.0f}.jpg')])
for warning in warnings: print('⚠', warning)
# MỐC CHỤP SOÁT: cuối mỗi lớp chữ (lúc mọi mục đã hiện — danh sách dài nhất ở cuối, 2026-11-04 chụp đầu chips nên sót lỗi đè)
still_times = subprocess.run(['node', '-e', "import('./src/cut-list.js').then(m=>console.log(m.OVERLAYS.filter(o=>o.type!=='headsUpDisplay').map(o=>(o.end-0.25).toFixed(2)).join(' ')))"],
                             cwd=os.path.join(project_dir, 'motion'), capture_output=True, text=True).stdout.strip()
if still_times: print(f"chụp soát (BẮT BUỘC trước render, xem hết): cd {project_dir}/motion && node stills.mjs {still_times}")
print(f"nhạc: giọng {speech_loudness:.1f} LUFS → duck {duck} · base {base}")
print(f"cut-list.js: {len(raw_segments)} đoạn ({sum(1 for segment in raw_segments if segment.get('rate', 1) > 1)} đoạn tua), {len(subtitle_entries)} dòng phụ đề · nguồn {source_total:.0f} s → {timeline_cursor:.0f} s ({timeline_cursor / source_total:.0%}) · tông {len(tone_ranges)} khoảng")
