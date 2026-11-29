#!/usr/bin/env python3
"""KIỂM NGUỒN (phiếu việc quy trình dựng video tự quay (mã B6) bước "create-project"): check-source.py <dự án>
Đọc chiều hiển thị thật của video gốc (kể cả xoay trong ma trận hiển thị) rồi đối chiếu với thông số dự án (projects.js) và
bản đã chuẩn hoá (media/source-video.mp4 nếu đã có). Ví dụ phải đạt: MOV lưu 1920×1080 kèm xoay −90° thì dự án là dọc 1080×1920.
Mã thoát 1 khi lệch chiều, thiếu tiếng, không giải mã được khung đầu. Ghi checks/source-media.json (số đo).
"""
import glob, json, os, re, subprocess, sys

P = os.path.expanduser(sys.argv[1]) if len(sys.argv) > 1 else sys.exit('cách dùng: check-source.py <dự án>')
ENV = {**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')}


def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f],
                       capture_output=True, text=True, env=ENV)
    if r.returncode:
        sys.exit(f'⛔ ffprobe không đọc được {f}: {r.stderr.strip()[:200]}')
    return json.loads(r.stdout)


def hien_thi(d):
    v = next((s for s in d['streams'] if s.get('codec_type') == 'video'), None) or sys.exit('⛔ không có luồng hình')
    w, h, rot = int(v['width']), int(v['height']), 0
    for sd in v.get('side_data_list', []) or []:
        if 'rotation' in sd:
            rot = int(float(sd['rotation']))
    rot = int(v.get('tags', {}).get('rotate', rot) or rot)
    if abs(rot) % 180 == 90:
        w, h = h, w
    co_tieng = any(s.get('codec_type') == 'audio' for s in d['streams'])
    return w, h, rot, co_tieng, float(d['format'].get('duration', 0))


loi, so = [], {}
tho = sorted(glob.glob(os.path.join(P, 'media/source-video-raw.*')) + glob.glob(os.path.join(P, 'media/source-video.*')))
goc = next((f for f in tho if 'source-video-raw.' in f), None) or next((f for f in tho if not f.endswith('.mp4')), None) \
    or next(iter(tho), None)
if not goc:
    sys.exit('⛔ không thấy media/source-video-raw.* hay source-video.* (chạy create-project.sh)')
w, h, rot, tieng, dur = hien_thi(probe(goc))
so['nguon'] = {'file': os.path.basename(goc), 'hien_thi': [w, h], 'xoay': rot, 'tieng': tieng, 'giay': round(dur, 2)}
if not tieng:
    loi.append('video gốc không có tiếng')
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', goc, '-frames:v', '1', '-f', 'null', '-'], capture_output=True, text=True, env=ENV)
if r.returncode:
    loi.append('không giải mã được khung đầu: ' + r.stderr.strip()[:160])

da = os.path.join(P, 'motion/src/projects.js')
if os.path.exists(da):
    t = open(da, encoding='utf-8').read()
    m = re.search(r'width:\s*(\d+),\s*height:\s*(\d+)', t)
    if m:
        dw, dh = int(m.group(1)), int(m.group(2))
        so['du_an'] = [dw, dh]
        doi_khung = 'layout' in t or os.path.exists(os.path.join(P, 'checks/reframe/plan.json'))
        if (dw > dh) != (w > h) and not doi_khung:
            loi.append(f'projects.js {dw}×{dh} khác chiều hiển thị của nguồn {w}×{h} (xoay {rot}°) mà không có kế hoạch đổi khung')
chuan = os.path.join(P, 'media/source-video.mp4')
if os.path.exists(chuan) and chuan != goc:
    cw, ch, crot, _, _ = hien_thi(probe(chuan))
    so['ban_chuan'] = [cw, ch, crot]
    if (cw > ch) != (w > h) and not os.path.exists(os.path.join(P, 'checks/reframe/plan.json')):
        loi.append(f'bản chuẩn hoá {cw}×{ch} khác chiều nguồn {w}×{h}')
    if crot:
        loi.append(f'bản chuẩn hoá vẫn còn cờ xoay {crot}° (phải xoay hẳn vào điểm ảnh một lần)')

os.makedirs(os.path.join(P, 'checks'), exist_ok=True)
json.dump({**so, 'loi': loi}, open(os.path.join(P, 'checks/source-media.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"nguồn {so['nguon']['file']}: hiển thị {w}×{h}, xoay {rot}°, {dur:.1f} s, tiếng {'có' if tieng else 'không'}")
if loi:
    print('⛔ ' + '\n⛔ '.join(loi)); sys.exit(1)
print('✓ nguồn đạt')
