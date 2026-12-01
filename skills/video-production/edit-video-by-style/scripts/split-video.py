# TÁCH MỘT BUỔI NÓI DÀI THÀNH NHIỀU VIDEO THEO HƯỚNG (references/split-by-direction.md):  python3 -I split-video.py <split-plan.json>
# Đầu vào: dự án gốc đã làm sạch + chép lời đã soát (media/source-video.mp4 + motion/src/captions.js) và tệp kế hoạch:
#   {"source": "~/Movies/videos/<mã video gốc>/<ngày>-<tập phân hướng>/2-full-version", "padding": 0.12,
#    "videos": {"<tên>": {"segments": [[giây_đầu, giây_cuối], …], "topic": "MAY ĐO", "route": "knowledge", "youtube_end_seconds": 20}, …}}
#   Mốc lấy đúng đầu / cuối câu trong phụ đề dự án gốc (cắt giữa hai câu, không cắt giữa từ).
# Mỗi video: cắt + nối các đoạn (đệm `padding` giây, fade âm 50 ms ở điểm nối) → create-project.sh <tên> → ghi projects.js (topic, route, youtubeEndSeconds),
# captions.js (lấy từ phụ đề gốc, dời mốc theo đoạn cắt — không chép lời lại), scenes.js khung sẵn hàm cutTime() (viết mốc theo video GỐC, cutTime() đổi
# sang mốc video đã cắt), scene-plan.md khung, checks/split-video.json (lưu lại đúng kế hoạch đã dùng).
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _shared import h264_encoder_arguments, node_env

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
PLAN = json.load(open(sys.argv[1], encoding='utf-8'))
SOURCE_PROJECT = os.path.expanduser(PLAN['source'])
SOURCE_VIDEO = os.path.join(SOURCE_PROJECT, 'media', 'source-video.mp4')
PADDING = float(PLAN.get('padding', 0.12))
TEMPORARY_DIR = os.path.expanduser('~/Movies/downloads/split-' + os.path.basename(os.path.dirname(SOURCE_PROJECT.rstrip('/'))))
os.makedirs(TEMPORARY_DIR, exist_ok=True)

captions_text = open(os.path.join(SOURCE_PROJECT, 'motion/src/captions.js'), encoding='utf-8').read()
captions_text = captions_text[captions_text.index('export default') + len('export default'):].strip().rstrip(';')
SUBTITLES = json.loads(re.sub(r'(\b(?:start|end|text)\b)\s*:', r'"\1":', captions_text))

SCENES_TEMPLATE = '''// Kịch bản cảnh — episode-{name}: tách từ {source} (split-video.py, checks/split-video.json).
// Mốc viết theo VIDEO GỐC (dễ đối chiếu phụ đề gốc); cutTime() đổi sang mốc video đã cắt. Mỗi cảnh ghi nguồn kho (selection-guide.md bước 4d).
import project from './projects.js';

export const FPS = project.fpsNumerator / project.fpsDenominator;
export const W = project.width;
export const H = project.height;
export const fr = (sec) => Math.round(sec * FPS);

const SEGMENTS = {segments}.map(([start, end]) => [start - {padding}, end + {padding}]);
const cutTime = (time) => {{
  let offset = 0;
  for (const [start, end] of SEGMENTS) {{ if (time <= end) return +(offset + Math.max(0, time - start)).toFixed(3); offset += end - start; }}
  return +offset.toFixed(3);
}};
// Cảnh tự vẽ trong chỗ trống thật (custom/stitch-line.jsx): drawing('id', giây_gốc_đầu, giây_gốc_cuối, {{variant, …, at: cutTime(giây_gốc)}})
const OPEN_AREA = {{x: 0.305, y: 0.062, w: 0.41, h: 0.168}};   // đo lại chỗ trống của video này (khung đầu / giữa / cuối)
const drawing = (id, start, end, props) => ({{id, type: 'drawing', start: cutTime(start), end: cutTime(end), props: {{drawing: 'StitchLine', o: OPEN_AREA, keepCaptions: true, ...props}}}});
const sound = (f, at, v) => ({{f, at: cutTime(at), v}});

export const SCENES = [
];

export const COVER = null;
export const STAGE = null;
export const TOPICS = [];
export const CHAPTERS = [];
export const NOTES = [];
export const NOTES_BOX = null;
export const SIDES = null;
'''

for name, video in PLAN['videos'].items():
    segments = [tuple(segment) for segment in video['segments']]
    parts = [(max(0.0, start - PADDING), end + PADDING) for start, end in segments]
    subtitles, elapsed = [], 0.0
    for (start, end), (part_start, part_end) in zip(segments, parts):
        for subtitle in SUBTITLES:
            if subtitle['end'] > start + 0.05 and subtitle['start'] < end - 0.05:
                subtitles.append({'start': round(max(part_start, subtitle['start']) - part_start + elapsed, 2),
                                  'end': round(min(part_end, subtitle['end']) - part_start + elapsed, 2), 'text': subtitle['text']})
        elapsed += part_end - part_start
    filters, concat_inputs = [], ''
    for i, (start, end) in enumerate(parts):
        filters.append(f'[0:v]trim={start:.3f}:{end:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={start:.3f}:{end:.3f},asetpts=PTS-STARTPTS,'
                       f'afade=t=in:d=0.05,afade=t=out:st={end - start - 0.06:.3f}:d=0.06[a{i}]')
        concat_inputs += f'[v{i}][a{i}]'
    filters.append(f'{concat_inputs}concat=n={len(parts)}:v=1:a=1[v][a]')
    cut_video = os.path.join(TEMPORARY_DIR, name + '.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', SOURCE_VIDEO, '-filter_complex', ';'.join(filters), '-map', '[v]', '-map', '[a]',
                    *h264_encoder_arguments('20M'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', cut_video], check=True, env=node_env())
    # gom theo video gốc: tập mới nằm cùng thư mục video gốc với tập phân hướng (storage-location.sh)
    videos_root = os.environ.get('VIDEOS_ROOT') or os.path.expanduser('~/Movies/videos')
    source_video_id = os.environ.get('SOURCE_VIDEO_ID') or os.path.basename(os.path.dirname(os.path.dirname(os.path.realpath(SOURCE_PROJECT))))   # …/videos/<mã>/<tập>/2-full-version
    video_id_dir = os.path.join(videos_root, source_video_id)
    if [entry for entry in (os.listdir(video_id_dir) if os.path.isdir(video_id_dir) else []) if re.fullmatch(r'\d{4}-\d{2}-\d{2}-' + re.escape(name), entry)]:
        sys.exit(f'{videos_root}/{source_video_id} đã có tập "{name}" — đổi tên video hoặc tự xoá dự án cũ trước (không tự xoá dự án của David)')
    created = subprocess.run(['zsh', os.path.join(SKILL_DIR, 'scripts/create-project.sh'), cut_video, '', name], check=True,
                             env={**node_env(), 'SOURCE_VIDEO_ID': source_video_id, 'SKIP_SOURCE': '1'}, capture_output=True, text=True)
    project_dir = created.stdout.strip().splitlines()[-1]   # đường dẫn dự án do create-project.sh in ở dòng cuối (một nguồn đường dẫn: storage-location.sh)
    source_dir = os.path.join(project_dir, 'motion/src')
    duration = re.search(r'duration: ([\d.]+)', open(os.path.join(source_dir, 'projects.js'), encoding='utf-8').read()).group(1)
    projects_keys = {'topic': 'topic', 'route': 'route', 'youtube_end_seconds': 'youtubeEndSeconds'}   # khoá split-video.json (Python) → khoá projects.js (JavaScript)
    extra = ''.join(f", {projects_key}: {json.dumps(video[key], ensure_ascii=False)}" for key, projects_key in projects_keys.items() if key in video)
    open(os.path.join(source_dir, 'projects.js'), 'w', encoding='utf-8').write(
        f"// Thông số video gốc (tách từ {SOURCE_PROJECT} — split-video.py); topic/route/youtubeEndSeconds lấy từ checks/split-video.json\n"
        f"export default {{fpsNumerator: 60000, fpsDenominator: 1001, width: 1920, height: 1080, duration: {duration}, source: 'source-video.mp4'{extra}}};\n")
    # fps và kích thước khung hình lấy đúng từ dự án gốc
    source_projects = open(os.path.join(SOURCE_PROJECT, 'motion/src/projects.js'), encoding='utf-8').read()
    for key in ('fpsNumerator', 'fpsDenominator', 'width', 'height'):
        match = re.search(rf'{key}: (\d+)', source_projects)
        if match:
            projects_path = os.path.join(source_dir, 'projects.js'); content = open(projects_path, encoding='utf-8').read()
            open(projects_path, 'w', encoding='utf-8').write(re.sub(rf'{key}: \d+', f'{key}: {match.group(1)}', content, count=1))
    open(os.path.join(source_dir, 'captions.js'), 'w', encoding='utf-8').write(
        f'// Phụ đề lấy từ {SOURCE_PROJECT} (đã soát chữ, khớp tiếng), dời mốc theo các đoạn cắt (split-video.py)\nexport default '
        + re.sub(r'"(start|end|text)":', r'\1:', json.dumps(subtitles, ensure_ascii=False, indent=1)) + ';\n')
    open(os.path.join(source_dir, 'scenes.js'), 'w', encoding='utf-8').write(
        SCENES_TEMPLATE.format(name=name, source=SOURCE_PROJECT, segments=json.dumps([list(segment) for segment in segments]), padding=PADDING))
    open(os.path.join(project_dir, 'scene-plan.md'), 'w', encoding='utf-8').write(
        f"# Kế hoạch cảnh — episode-{name}\n\nTách từ {SOURCE_PROJECT}: đoạn (giây video gốc) {segments}. Dài {float(duration):.1f} s.\n\n"
        "## Chẩn đoán (layout-design/selection-guide.md)\nYêu cầu: …\nKhuôn: …\nLoại: …\nHình: …\nThẩm mỹ: …\nTiết chế: …\nĐổi hiệu ứng: …\nNguồn kho: …\n")
    os.makedirs(os.path.join(project_dir, 'checks'), exist_ok=True)
    json.dump({'source': PLAN['source'], 'padding': PADDING, 'videos': {name: video}}, open(os.path.join(project_dir, 'checks/split-video.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f'{name}: {float(duration):.1f} s · {len(subtitles)} dòng phụ đề · {project_dir}')
