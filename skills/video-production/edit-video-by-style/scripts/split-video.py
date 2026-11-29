# TÁCH MỘT BUỔI NÓI DÀI THÀNH NHIỀU VIDEO THEO HƯỚNG (references/split-by-direction.md):  python3 -I split-video.py <split-plan.json>
# Đầu vào: dự án gốc đã làm sạch + chép lời đã soát (media/source-video.mp4 + motion/src/captions.js) và file kế hoạch:
#   {"nguon": "~/Movies/videos/<mã video gốc>/<ngày>-<tập phân hướng>/2-full-version", "dem": 0.12,
#    "video": {"<tên>": {"doan": [[giây_đầu, giây_cuối], …], "topic": "MAY ĐO", "tuyen": "kien_thuc", "ytEnd": 20}, …}}
#   Mốc lấy đúng đầu / cuối câu trong phụ đề dự án gốc (cắt giữa hai câu, không cắt giữa từ).
# Mỗi video: cắt + nối các đoạn (đệm `dem` giây, fade âm 50 ms ở điểm nối) → create-project.sh <tên> → ghi projects.js (topic, tuyen, ytEnd),
# captions.js (lấy từ phụ đề gốc, dời mốc theo đoạn cắt — không chép lời lại), scenes.js khung sẵn hàm g() (viết mốc theo video GỐC, g() đổi
# sang mốc video đã cắt), scene-plan.md khung, checks/split-video.json (lưu lại đúng kế hoạch đã dùng).
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from _shared import ma_hoa_h264, node_env

SKILL = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
KH = json.load(open(sys.argv[1], encoding='utf-8'))
P0 = os.path.expanduser(KH['nguon'])
SRC = os.path.join(P0, 'media', 'source-video.mp4')
DEM = float(KH.get('dem', 0.12))
TAM = os.path.expanduser('~/Movies/downloads/tach-' + os.path.basename(os.path.dirname(P0.rstrip('/'))))
os.makedirs(TAM, exist_ok=True)

s = open(os.path.join(P0, 'motion/src/captions.js'), encoding='utf-8').read()
s = s[s.index('export default') + len('export default'):].strip().rstrip(';')
SUBS = json.loads(re.sub(r'(\b(?:start|end|text)\b)\s*:', r'"\1":', s))

CANH = '''// Kịch bản cảnh — episode-{ten}: tách từ {goc} (split-video.py, checks/split-video.json).
// Mốc viết theo VIDEO GỐC (dễ đối chiếu phụ đề gốc); g() đổi sang mốc video đã cắt. Mỗi cảnh ghi nguồn kho (selection-guide.md bước 4d).
import project from './projects.js';

export const FPS = project.fpsNum / project.fpsDen;
export const W = project.width;
export const H = project.height;
export const fr = (sec) => Math.round(sec * FPS);

const DOAN = {doan}.map(([a, b]) => [a - {dem}, b + {dem}]);
const g = (t) => {{
  let off = 0;
  for (const [a, b] of DOAN) {{ if (t <= b) return +(off + Math.max(0, t - a)).toFixed(3); off += b - a; }}
  return +off.toFixed(3);
}};
// Cảnh tự vẽ trong chỗ trống thật (custom/stitch-line.jsx): ve('id', giây_gốc_đầu, giây_gốc_cuối, {{kieu, …, at: g(giây_gốc)}})
const O = {{x: 0.305, y: 0.062, w: 0.41, h: 0.168}};   // đo lại chỗ trống của video này (khung đầu / giữa / cuối)
const ve = (id, a, b, props) => ({{id, type: 've', start: g(a), end: g(b), props: {{ve: 'DuongMay', o: O, giuPhuDe: true, ...props}}}});
const tg = (f, at, v) => ({{f, at: g(at), v}});

export const SCENES = [
];

export const COVER = null;
export const STAGE = null;
export const TOPICS = [];
export const CHAPTERS = [];
export const GHI_CHU = [];
export const GHI_CHU_O = null;
export const SIDES = null;
'''

for ten, v in KH['video'].items():
    doan = [tuple(x) for x in v['doan']]
    parts = [(max(0.0, a - DEM), b + DEM) for a, b in doan]
    subs, t = [], 0.0
    for (a, b), (a0, b0) in zip(doan, parts):
        for x in SUBS:
            if x['end'] > a + 0.05 and x['start'] < b - 0.05:
                subs.append({'start': round(max(a0, x['start']) - a0 + t, 2), 'end': round(min(b0, x['end']) - a0 + t, 2), 'text': x['text']})
        t += b0 - a0
    fl, cat = [], ''
    for i, (a, b) in enumerate(parts):
        fl.append(f'[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,'
                  f'afade=t=in:d=0.05,afade=t=out:st={b - a - 0.06:.3f}:d=0.06[a{i}]')
        cat += f'[v{i}][a{i}]'
    fl.append(f'{cat}concat=n={len(parts)}:v=1:a=1[v][a]')
    mp4 = os.path.join(TAM, ten + '.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', SRC, '-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[a]',
                    *ma_hoa_h264('20M'), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', mp4], check=True, env=node_env())
    # gom theo video gốc: tập mới nằm cùng thư mục video gốc với tập phân hướng (storage-location.sh)
    VIDEOS = os.environ.get('VIDEOS_GOC') or os.path.expanduser('~/Movies/videos')
    ma = os.environ.get('MA_GOC') or os.path.basename(os.path.dirname(os.path.dirname(os.path.realpath(P0))))   # …/videos/<mã>/<tập>/2-full-version
    if [d for d in (os.listdir(os.path.join(VIDEOS, ma)) if os.path.isdir(os.path.join(VIDEOS, ma)) else []) if re.fullmatch(r'\d{4}-\d{2}-\d{2}-' + re.escape(ten), d)]:
        sys.exit(f'{VIDEOS}/{ma} đã có tập "{ten}" — đổi tên video hoặc tự xoá dự án cũ trước (không tự xoá dự án của David)')
    ra = subprocess.run(['zsh', os.path.join(SKILL, 'scripts/create-project.sh'), mp4, '', ten], check=True, env={**node_env(), 'MA_GOC': ma, 'SKIP_SOURCE': '1'}, capture_output=True, text=True)
    P = ra.stdout.strip().splitlines()[-1]   # đường dẫn dự án do create-project.sh in ở dòng cuối (một nguồn đường dẫn: storage-location.sh)
    src = os.path.join(P, 'motion/src')
    dur = re.search(r'duration: ([\d.]+)', open(os.path.join(src, 'projects.js'), encoding='utf-8').read()).group(1)
    them = ''.join(f", {k}: {json.dumps(v[k], ensure_ascii=False)}" for k in ('topic', 'tuyen', 'ytEnd') if k in v)
    open(os.path.join(src, 'projects.js'), 'w', encoding='utf-8').write(
        f"// Thông số video gốc (tách từ {P0} — split-video.py); topic/tuyen/ytEnd lấy từ checks/split-video.json\n"
        f"export default {{fpsNum: 60000, fpsDen: 1001, width: 1920, height: 1080, duration: {dur}, source: 'source-video.mp4'{them}}};\n")
    # fps/frames lấy đúng từ dự án gốc
    goc = open(os.path.join(P0, 'motion/src/projects.js'), encoding='utf-8').read()
    for k in ('fpsNum', 'fpsDen', 'width', 'height'):
        m = re.search(rf'{k}: (\d+)', goc)
        if m:
            p = os.path.join(src, 'projects.js'); c = open(p, encoding='utf-8').read()
            open(p, 'w', encoding='utf-8').write(re.sub(rf'{k}: \d+', f'{k}: {m.group(1)}', c, count=1))
    open(os.path.join(src, 'captions.js'), 'w', encoding='utf-8').write(
        f'// Phụ đề lấy từ {P0} (đã soát chữ, khớp tiếng), dời mốc theo các đoạn cắt (split-video.py)\nexport default '
        + re.sub(r'"(start|end|text)":', r'\1:', json.dumps(subs, ensure_ascii=False, indent=1)) + ';\n')
    open(os.path.join(src, 'scenes.js'), 'w', encoding='utf-8').write(
        CANH.format(ten=ten, goc=P0, doan=json.dumps([list(x) for x in doan]), dem=DEM))
    open(os.path.join(P, 'scene-plan.md'), 'w', encoding='utf-8').write(
        f"# Kế hoạch cảnh — episode-{ten}\n\nTách từ {P0}: đoạn (giây video gốc) {doan}. Dài {float(dur):.1f} s.\n\n"
        "## Chẩn đoán (layout-design/selection-guide.md)\nYêu cầu: …\nKhuôn: …\nLoại: …\nHình: …\nThẩm mỹ: …\nTiết chế: …\nĐổi hiệu ứng: …\nNguồn kho: …\n")
    os.makedirs(os.path.join(P, 'checks'), exist_ok=True)
    json.dump({'nguon': KH['nguon'], 'dem': DEM, 'video': {ten: v}}, open(os.path.join(P, 'checks/split-video.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(f'{ten}: {float(dur):.1f} s · {len(subs)} dòng phụ đề · {P}')
