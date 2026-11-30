#!/usr/bin/env python3
"""Ghép các đoạn đã chọn từ nhiều video gốc thành MỘT video gốc chung cho bản xem đủ kho hiệu ứng
(layout-design/README.md mục 4a, quy trình layout-design/effect-library-from-source-videos.md).

  python3 -I combine-effect-library-segments.py <segments.json> <thư mục ra> [--vertical] [--transcribe] [--scenes-js <scenes.js của dự án>]

segments.json: {"sources": {"A": "/đường/dẫn/a.mp4", ...},
            "segments": [{"id": "side-card", "source": "A", "source_start": 70.2, "source_end": 80.4, "effect": "side-card", "note": "..."}, ...]}
  Cảnh của từng đoạn nằm ở khoá "scenes" của đoạn đó, mốc theo video nguồn.
Kết quả:
     <thư mục ra>/source-video.mp4 (khung 1920x1080, hoặc 1080x1920 với --vertical, 30 khung mỗi giây, tiếng 48 kHz, nối liền theo thứ tự)
     <thư mục ra>/timestamp-table.json  — mỗi đoạn: mốc bắt đầu và kết thúc trong video ghép (montage_start, montage_end), độ lệch so với
       mốc gốc (offset), để đổi mốc lời gốc sang mốc ghép
     <thư mục ra>/timestamp-table.md    — bảng mốc đọc được (hiệu ứng · nguồn · mốc gốc · mốc trong video ghép)
     --transcribe: chép lời TỪNG ĐOẠN ngay sau khi cắt (whisper-cli), ghi <thư mục ra>/speech/word-timestamps.srt và transcript.srt theo
       mốc video ghép. Đoạn ngắn cho mốc từ đúng; chép một lượt cả video ghép dài làm mốc trôi tới hơn 1 giây (đo 28/11/2026).
       Mô hình: biến môi trường WHISPER_MODEL hoặc ~/whisper-models/ggml-large-v3-turbo.bin.
     --write-back-segments <scenes.js>: chỉ ghi ngược cảnh đã sửa thủ công trong scenes.js (mốc ghép) về segments.json (mốc gốc) theo
       <thư mục ra>/timestamp-table.json — dùng khi đã sửa thẳng scenes.js, để segments.json vẫn là nguồn duy nhất. Không cắt, không ghép lại.
     --scenes-js: thay SCENES và CHAPTERS (mỗi đoạn một chương, tên là effect) trong scenes.js bằng cảnh đã đổi mốc — segments.json là
       nguồn duy nhất của cảnh, sửa cảnh thì sửa ở segments.json rồi chạy lại.
Cắt từng đoạn bằng -ss trước -i (nhanh trên nguồn dài, khối làm sạch), mã hoá lại để điểm nối khớp khung; video xoay (điện thoại) được
ffmpeg tự xoay. Khung khác tỉ lệ được thu vừa và thêm viền tối, không cắt mất người.
"""
import json, os, re, subprocess, sys, tempfile

def run(command):
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"Lỗi ffmpeg: {' '.join(command[:6])}…\n{result.stderr[-1500:]}")
    return result.stdout

def source_label(source_path):
    """Tên tập chứa tệp (thư mục episode-…) kèm tên tệp, để bảng mốc chỉ đúng nguồn."""
    parts = source_path.split(os.sep)
    episode = next((part for part in reversed(parts[:-1]) if part.startswith('episode-')), '')
    return f"{episode}/{parts[-1]}" if episode else parts[-1]

def read_srt(path, offset):
    """Đọc tệp srt, cộng `offset` giây; trả về danh sách (bắt đầu, kết thúc, chữ)."""
    entries = []
    if not os.path.exists(path):
        return entries
    to_seconds = lambda match: int(match[0]) * 3600 + int(match[1]) * 60 + int(match[2]) + int(match[3]) / 1000
    for block in re.split(r'\n\s*\n', open(path, encoding='utf-8').read().strip()):
        lines = block.strip().split('\n')
        times = re.findall(r'(\d+):(\d+):(\d+)[,.](\d+)', lines[1]) if len(lines) >= 3 else []
        if len(times) == 2 and ' '.join(lines[2:]).strip():   # giữ dấu cách đầu: captions.py dùng nó để biết đâu là từ mới
            entries.append((to_seconds(times[0]) + offset, to_seconds(times[1]) + offset, ' '.join(lines[2:]).rstrip()))
    return entries

def write_srt(path, entries):
    format_time = lambda seconds: (f"{int(seconds // 3600):02d}:{int(seconds % 3600 // 60):02d}:{int(seconds % 60):02d},"
                                   f"{int(round(seconds % 1 * 1000)) % 1000:03d}")
    with open(path, 'w', encoding='utf-8') as handle:
        for number, (start, end, text) in enumerate(entries, 1):
            handle.write(f"{number}\n{format_time(start)} --> {format_time(end)}\n{text}\n\n")

FABRICATED = re.compile(r"subscribe|đăng ký kênh|ghiền mì gõ|không bỏ lỡ những video", re.I)   # lời ảo của Whisper (hallucinated-transcript.py)

def _whisper(audio_path, output_prefix, extra_arguments):
    model = os.environ.get('WHISPER_MODEL', os.path.expanduser('~/whisper-models/ggml-large-v3-turbo.bin'))
    result = subprocess.run(['whisper-cli', '-m', model, '-l', 'vi', '-f', audio_path, '-mc', '0', *extra_arguments,
                             '-osrt', '-of', output_prefix, '-np'], capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"Lỗi whisper-cli: {result.stderr[-800:]}")
    return output_prefix + '.srt'

def transcribe_segment(segment_video, temporary_dir, montage_time, length, source_path=None, source_start=0.0):
    """Chép lời một đoạn đã cắt; trả về (dòng câu, dòng từ) theo mốc video ghép, bỏ phần lấn sang đoạn sau.
    Đoạn ngắn đôi khi ra lời ảo cả đoạn ("Hãy subscribe cho kênh…"): chép lại từ nguồn kèm 15 giây ngữ cảnh phía trước rồi lấy đúng khúc."""
    audio_path = os.path.join(temporary_dir, 'audio.wav')
    for attempt, context in enumerate((0.0, 15.0)):
        if attempt and not source_path:
            break
        lead = 0.0 if not attempt else min(context, source_start)
        if not attempt:
            run(['ffmpeg', '-v', 'error', '-y', '-i', segment_video, '-vn', '-ac', '1', '-ar', '16000', audio_path])
        else:
            run(['ffmpeg', '-v', 'error', '-y', '-ss', str(source_start - lead), '-t', str(length + lead + 2), '-i', source_path,
                 '-vn', '-ac', '1', '-ar', '16000', audio_path])
        offset = montage_time - lead
        results = []
        for name, extra_arguments in (('sentences', []), ('words', ['-ml', '1', '-sow'])):
            srt_path = _whisper(audio_path, os.path.join(temporary_dir, name), extra_arguments)
            results.append([(max(start, montage_time), min(end, montage_time + length), text)
                            for start, end, text in read_srt(srt_path, offset)
                            if montage_time - 0.05 <= start < montage_time + length - 0.05])
            os.remove(srt_path)
        if not any(FABRICATED.search(text) for _, _, text in results[0]) and results[1]:
            break
        print(f"  lời ảo ở đoạn bắt đầu {montage_time:.1f} s — chép lại kèm ngữ cảnh", file=sys.stderr)
    os.remove(audio_path)
    if any(FABRICATED.search(text) for _, _, text in results[0]):
        sys.exit(f"Đoạn bắt đầu {montage_time:.1f} s vẫn ra lời ảo sau khi chép lại — nghe và chép tay")
    return results

def minutes_seconds(seconds):
    return f"{int(seconds // 60):02d}:{seconds % 60:05.2f}"

# Khoá mốc thời gian của lược đồ cảnh (scenes.js); mọi khoá kết thúc bằng At cũng là khoá mốc
TIMESTAMP_KEYS = {'start', 'end', 'at', 'rightAt', 'from', 'strikeAt', 'litFrom', 'headingAt', 'eyebrowAt', 'titleAt'}

def is_timestamp_key(key):
    return key in TIMESTAMP_KEYS or key.endswith('At')

def shift_timestamps(value, offset, range_start, range_end):
    """Cộng `offset` vào mọi khoá mốc (start, end, at, from, strikeAt, …At); mốc phải nằm trong đoạn [range_start, range_end]."""
    if isinstance(value, list):
        return [shift_timestamps(item, offset, range_start, range_end) for item in value]
    if isinstance(value, dict):
        shifted = {}
        for key, item in value.items():
            if is_timestamp_key(key) and isinstance(item, (int, float)) and not isinstance(item, bool):
                if not (range_start - 0.01 <= item <= range_end + 0.01):
                    sys.exit(f"Mốc {key}={item} nằm ngoài đoạn {range_start}–{range_end} (cảnh {value.get('id', '')})")
                shifted[key] = round(item + offset, 3)
            else:
                shifted[key] = shift_timestamps(item, offset, range_start, range_end)
        return shifted
    return value

def write_back_segments(config, table, scenes_js_path, segments_path):
    """Ghi cảnh của scenes.js (mốc video ghép) ngược về từng đoạn của segments.json (mốc gốc)."""
    javascript = open(scenes_js_path, encoding='utf-8').read()
    scenes_block = re.search(r'export const SCENES = (\[.*?\n\]);', javascript, flags=re.S).group(1)
    try:
        scenes = json.loads(scenes_block)
    except ValueError:
        scenes = json.loads(subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + scenes_block + '))'],
                                           capture_output=True, text=True).stdout)
    scenes_by_segment = {segment['id']: [] for segment in config['segments']}
    for scene in scenes:
        row = next((row for row in table if row['montage_start'] - 0.05 <= scene['start'] < row['montage_end']), None)
        if row is None:
            sys.exit(f"Cảnh {scene['id']} bắt đầu {scene['start']} s không nằm trong đoạn nào của timestamp-table.json")
        scenes_by_segment[row['id']].append(shift_timestamps(scene, -row['offset'], -1e9, 1e9))
    for segment in config['segments']:
        segment['scenes'] = scenes_by_segment[segment['id']]
        if not segment['scenes']:
            del segment['scenes']
    json.dump(config, open(segments_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"Đã ghi {len(scenes)} cảnh từ {scenes_js_path} về {segments_path}")

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    config = json.load(open(sys.argv[1], encoding='utf-8'))
    if '--write-back-segments' in sys.argv:
        table = json.load(open(os.path.join(sys.argv[2], 'timestamp-table.json'), encoding='utf-8'))
        write_back_segments(config, table, sys.argv[sys.argv.index('--write-back-segments') + 1], sys.argv[1])
        return
    # Quy trình dựng bản xem kho hiệu ứng (mã B15) bước 4: đoạn dùng lại cho hiệu ứng khác chỉ khi nội dung thật sự hợp —
    # cảnh báo để người dựng xem lại, không chặn
    segments = config['segments']
    overlaps = [f"{first['id']} và {second['id']} (nguồn {first['source']}, chồng "
                f"{min(first['source_end'], second['source_end']) - max(first['source_start'], second['source_start']):.1f} giây)"
                for index, first in enumerate(segments) for second in segments[index + 1:]
                if first['source'] == second['source']
                and min(first['source_end'], second['source_end']) - max(first['source_start'], second['source_start']) > 0.5]
    if overlaps:
        print('Cảnh báo — đoạn dùng chung lời, kiểm lại nội dung có hợp với từng hiệu ứng không:\n  ' + '\n  '.join(overlaps), file=sys.stderr)
    output_dir = sys.argv[2]
    vertical = '--vertical' in sys.argv
    WIDTH, HEIGHT = (1080, 1920) if vertical else (1920, 1080)
    os.makedirs(output_dir, exist_ok=True)
    temporary_dir = tempfile.mkdtemp(prefix='combine-effect-library-')
    video_filter = (f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=0x101010,"
                    f"fps=30,format=yuv420p,setsar=1")
    transcribe = '--transcribe' in sys.argv
    sentence_entries, word_entries = [], []
    segment_videos, table, montage_time = [], [], 0.0
    for index, segment in enumerate(config['segments']):
        source_path = config['sources'][segment['source']]
        length = round(segment['source_end'] - segment['source_start'], 3)
        if length <= 0:
            sys.exit(f"Đoạn {segment['id']}: 'source_end' phải lớn hơn 'source_start'")
        segment_video = os.path.join(temporary_dir, f"{index:03d}.mp4")
        run(['ffmpeg', '-v', 'error', '-y', '-ss', str(segment['source_start']), '-i', source_path, '-t', str(length), '-vf', video_filter,
             '-af', 'aresample=48000,aformat=channel_layouts=stereo', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
             '-c:a', 'aac', '-b:a', '192k', '-shortest', segment_video])
        actual_length = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', segment_video]).strip())
        segment_videos.append(segment_video)
        if transcribe:
            sentences, words = transcribe_segment(segment_video, temporary_dir, montage_time, actual_length, source_path, segment['source_start'])
            sentence_entries += sentences; word_entries += words
        table.append({**segment, 'file': source_label(source_path), 'montage_start': round(montage_time, 3),
                      'montage_end': round(montage_time + actual_length, 3), 'offset': round(montage_time - segment['source_start'], 3)})
        montage_time += actual_length
    concat_list = os.path.join(temporary_dir, 'concat.txt')
    with open(concat_list, 'w') as handle:
        handle.writelines(f"file '{path}'\n" for path in segment_videos)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', concat_list, '-c', 'copy', '-movflags', '+faststart',
         os.path.join(output_dir, 'source-video.mp4')])
    json.dump(table, open(os.path.join(output_dir, 'timestamp-table.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(output_dir, 'timestamp-table.md'), 'w', encoding='utf-8') as handle:
        handle.write('| # | Hiệu ứng | Nguồn | Mốc gốc | Mốc trong bản xem | Ghi chú |\n|---|---|---|---|---|---|\n')
        for number, row in enumerate(table, 1):
            handle.write(f"| {number} | {row.get('effect', row['id'])} | {row['file']} | "
                         f"{minutes_seconds(row['source_start'])}–{minutes_seconds(row['source_end'])} | "
                         f"{minutes_seconds(row['montage_start'])}–{minutes_seconds(row['montage_end'])} | {row.get('note', '')} |\n")
    # Cảnh viết theo MỐC GỐC trong từng đoạn ("scenes": [{id, type, start, end, props}]) thì đổi sang mốc video ghép, ghi montage-scenes.js
    scenes = []
    for row in table:
        for scene in row.get('scenes', []):
            scenes.append(shift_timestamps(scene, row['offset'], row['source_start'], row['source_end']))
    if scenes:
        with open(os.path.join(output_dir, 'montage-scenes.js'), 'w', encoding='utf-8') as handle:
            handle.write('// combine-effect-library-segments.py tự sinh — mốc đã đổi sang video ghép. Chép vào SCENES của scenes.js\n')
            handle.write('export const MONTAGE_SCENES = ' + json.dumps(scenes, ensure_ascii=False, indent=1) + ';\n')
    if transcribe:
        os.makedirs(os.path.join(output_dir, 'speech'), exist_ok=True)
        write_srt(os.path.join(output_dir, 'speech', 'transcript.srt'), sentence_entries)
        write_srt(os.path.join(output_dir, 'speech', 'word-timestamps.srt'), word_entries)
        print(f"Lời từng đoạn: {len(sentence_entries)} câu, {len(word_entries)} từ → {output_dir}/speech/")
    if '--scenes-js' in sys.argv:
        scenes_js_path = sys.argv[sys.argv.index('--scenes-js') + 1]
        javascript = open(scenes_js_path, encoding='utf-8').read()
        chapters = [{'at': row['montage_start'], 'text': row.get('effect', row['id'])} for row in table]
        javascript = re.sub(r'export const SCENES = \[.*?\n\];',
                            lambda match: 'export const SCENES = ' + json.dumps(scenes, ensure_ascii=False, indent=1) + ';',
                            javascript, count=1, flags=re.S)
        javascript = re.sub(r'export const CHAPTERS = \[.*?\];',
                            lambda match: 'export const CHAPTERS = ' + json.dumps(chapters, ensure_ascii=False) + ';',
                            javascript, count=1, flags=re.S)
        open(scenes_js_path, 'w', encoding='utf-8').write(javascript)
        print(f"Đã ghi {len(scenes)} cảnh, {len(chapters)} chương vào {scenes_js_path}")
        if transcribe:
            # Chữ trên hình về đúng lúc nói (match-text-to-speech.py), rồi ghi mốc đã khớp ngược về segments.json
            # để segments.json vẫn là nguồn duy nhất
            subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'match-text-to-speech.py'),
                            scenes_js_path, os.path.join(output_dir, 'speech', 'word-timestamps.srt'), '--fix'])
            write_back_segments(config, table, scenes_js_path, sys.argv[1])
    for path in segment_videos + [concat_list]:
        os.remove(path)
    os.rmdir(temporary_dir)
    print(f"Đã ghép {len(table)} đoạn, dài {montage_time:.1f} s → {output_dir}/source-video.mp4")

if __name__ == '__main__':
    main()
