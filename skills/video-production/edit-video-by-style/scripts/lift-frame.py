#!/usr/bin/env python3
"""NÂNG KHUNG (người dùng chốt): nhân vật/vật chính nằm thấp (nửa dưới khung dọc) → đẩy hình lên để người nằm trong vùng an toàn,
không bị phụ đề/thanh nút nền tảng che. Đáy hở lấp bằng chính hình đó làm mờ.

  lift-frame.py <dự án ghép>            → motion/src/layer-lift.js  {idĐoạn: {y, s}} + checks/faces/lift.md   (chế độ ghép; show.jsx tự đọc)
  lift-frame.py <dự án 1 video> apply   → nung vào media/source-video.mp4 (giữ bản trước là source-video-before-lift.mp4)
                                     + checks/faces/lift.md; chạy sau 3a/3b, TRƯỚC 3c và face-position.sh
  lift-frame.py <dự án 1 video>         → chỉ in kế hoạch (không nung)

Luật tính (khung 1080×1920): tâm mặt nên ở ~800 px, cằm không xuống quá 1240 (trên dải phụ đề 1280), đỉnh đầu không lên quá 230.
  y = max(tâm − 800, cằm − 1240), làm tròn 10 px, < 80 px thì bỏ; tối đa 400 px (cần hơn thì ghi chú để xem bằng mắt; không
  phóng, vì phóng với gốc ở mép trên đẩy mặt xuống). Chủ thể là mặt đủ lớn: mặt trên màn hình điện thoại, người hậu cảnh không tính.
  Một video: kế hoạch theo CẢNH (điểm nối bản sạch + chỗ đổi cảnh), không theo cửa sổ cố định → checks/faces/framing-plan.json;
  ghi đè đoạn demo / khóa 0 ở checks/faces/framing-override.json; apply làm đúng kế hoạch, ghi ảnh soát framing-check.jpg.
  Không thấy mặt (đoạn quay đồ vật, màn hình…) → không tự nâng; chế độ ghép đặt tay `lift: {y: 200}` trong cut-list.js.
"""
import json, os, re, subprocess, sys
from pathlib import Path
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.realpath(__file__)))
from _shared import ma_hoa_h264   # bộ mã hoá theo máy (Mac / NVIDIA / CPU)

P = Path(sys.argv[1]).expanduser() if __name__ == '__main__' and len(sys.argv) > 1 else Path('.')
MODE = sys.argv[2] if len(sys.argv) > 2 else 'plan'
W, H = 1080, 1920
TARGET, CHIN_MAX, TOP_MIN, MAX_Y = 800, 1240, 230, 400
SKILL = Path(__file__).resolve().parent.parent
BIN = SKILL / 'scripts/detect-faces.sh'   # Vision trên Mac, YuNet + MediaPipe ở máy khác (cùng định dạng)
ENV = {**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')}


def van_tay(f):
    """Vân tay nội dung (cỡ + 8 MB đầu + 8 MB cuối): đổi bản cắt hay nguồn là đổi vân tay, không dựa vào giờ sửa file."""
    import hashlib
    n = f.stat().st_size
    h = hashlib.sha256(str(n).encode())
    with open(f, 'rb') as x:
        h.update(x.read(8 << 20)); x.seek(max(0, n - (8 << 20))); h.update(x.read())
    return h.hexdigest()[:20]


def detect(video, out):
    """Mặt 2 khung/giây → out (list theo khung, mỗi khung list {x,y,w,h} chuẩn hoá, gốc trên-trái).
    Dùng lại kết quả cũ chỉ khi vân tay video khớp (file .vt cạnh out)."""
    vt, vtf = van_tay(video), out.with_suffix('.vt')
    if out.exists() and vtf.exists() and vtf.read_text().strip() == vt:
        return json.loads(out.read_text())
    d = out.with_suffix('')
    subprocess.run(['rm', '-rf', str(d)], check=True); d.mkdir(parents=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(video), '-vf', 'fps=2,scale=360:-2', '-q:v', '5',
                    str(d / 'f_%05d.jpg')], check=True, env=ENV)
    subprocess.run(['zsh', str(BIN), str(d), str(out)], check=True, env=ENV)
    n_anh = len(list(d.glob('f_*.jpg')))
    subprocess.run(['rm', '-rf', str(d)], check=True)
    fr = json.loads(out.read_text())
    # Bộ dò lỗi môi trường (Vision trong môi trường giới hạn trả rỗng mọi khung) khác cảnh thật không có mặt:
    # thử trên ảnh mẫu có mặt rõ của bộ não; mẫu cũng rỗng thì báo lỗi môi trường, không coi là "không có mặt".
    if fr and not any(fr) and not mau_co_mat():
        sys.exit('⛔ bộ dò mặt trả rỗng cả với ảnh mẫu có mặt rõ: lỗi môi trường (quyền, Vision, mô hình), không phải cảnh không có mặt. '
                 'Sửa môi trường (check-environment.sh) rồi chạy lại; không tự đặt mức nâng 0.')
    out.with_suffix('.vt').write_text(vt)
    return fr


def mau_co_mat():
    """Bộ dò có chạy thật không: thử trên ảnh mẫu có mặt rõ (assets/test-samples/clear-face.jpg, hoặc biến MAU_MAT_RO).
    Không có ảnh mẫu thì chỉ cho qua khi đã có framing-override.json (đã xem hình, xác nhận cả video không có mặt)."""
    mau = Path(os.environ.get('MAU_MAT_RO', SKILL / 'assets/test-samples/clear-face.jpg'))
    if not mau.exists():
        return (P / 'checks/faces/framing-override.json').exists()
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['cp', str(mau), f'{t}/f_00001.jpg'], check=True)
        subprocess.run(['zsh', str(BIN), t, f'{t}/ra.json'], check=False, env=ENV, capture_output=True)
        try:
            return any(json.loads(open(f'{t}/ra.json').read()))
        except Exception:
            return False


def pct(v, q):
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))]


MAT_LON = 0.12   # bề rộng mặt tối thiểu (tỉ lệ khung) để là chủ thể: mặt trên màn hình điện thoại, người hậu cảnh nhỏ hơn → bỏ


def need(frames):
    """frames: list khung (mỗi khung list mặt). Trả (y, s, ghi chú, chủ thể) hoặc None khi không đủ mặt chủ thể.
    Chủ thể: mặt đủ lớn (MAT_LON). Hai mặt lớn cùng lúc ở ít nhất 40% khung → giữ cả hai trong khung (không nhảy theo mặt lớn nhất).
    Chỉ hỗ trợ DỊCH LÊN (s luôn 1): phóng với gốc ở mép trên đẩy mặt xuống thấp hơn, ngược mục đích, nên đã bỏ nhánh phóng."""
    lon = [[f for f in fs if f['w'] >= MAT_LON] for fs in frames]
    co = [fs for fs in lon if fs]
    if len(co) < max(2, 0.25 * len(frames)):
        return None
    hai = sum(len(fs) >= 2 for fs in co) >= 0.4 * len(co)
    if hai:
        thap = [max(fs, key=lambda f: f['y'] + f['h']) for fs in co]     # mặt thấp nhất quyết định cằm
        cao = [min(fs, key=lambda f: f['y']) for fs in co]               # mặt cao nhất quyết định đỉnh đầu
        cy = pct([(f['y'] + f['h'] / 2) * H for f in thap], .7)
        chin = pct([(f['y'] + 1.06 * f['h']) * H for f in thap], .9)
        top = pct([(f['y'] - 0.4 * f['h']) * H for f in cao], .1)
    else:
        boxes = [max(fs, key=lambda f: f['w'] * f['h']) for fs in co]
        cy = pct([(f['y'] + f['h'] / 2) * H for f in boxes], .7)
        chin = pct([(f['y'] + 1.06 * f['h']) * H for f in boxes], .9)
        top = pct([(f['y'] - 0.4 * f['h']) * H for f in boxes], .1)
    can = max(cy - TARGET, chin - CHIN_MAX, 0)
    y = min(can, max(0, top - TOP_MIN), MAX_Y)
    y = int(round(y / 10) * 10)
    if y < 80:
        y = 0
    note = f'tâm mặt {cy:.0f} · cằm {chin:.0f} · đỉnh đầu {top:.0f} · {len(co)}/{len(frames)} mẫu có mặt'
    if can > MAX_Y:
        note += f' · cần {can:.0f} px, giới hạn {MAX_Y}: xem bằng mắt'
    return y, 1.0, note, 'two-people' if hai else 'speakers'


def montage():
    edl = P / 'motion/src/cut-list.js'
    js = f"import('file://{edl}').then(m => console.log(JSON.stringify(m.SEGS)))"
    segs = json.loads(subprocess.run(['node', '--input-type=module', '-e', js], capture_output=True, text=True,
                                     check=True, env=ENV).stdout)
    out, rows = {}, []
    for s in segs:
        why = None
        if 'cite' in s:
            why = 'trích dẫn (khung bo góc, không nâng)'
        elif s.get('fit'):
            why = 'nền mờ sẵn'
        elif s.get('grade') == 'title':
            why = 'nền tiêu đề'
        elif s.get('lift'):
            why = f"đặt tay y {s['lift'].get('y', 0)} · s {s['lift'].get('s', 1)}"
        if why:
            rows.append((s['id'], '—', why)); continue
        clip = P / f"motion/public/video-segments/{s['clip']}.mp4"
        fr = detect(clip, P / f"checks/faces/{s['clip']}.json")
        a, b = s['from'], s['from'] + (0 if s.get('freeze') else s['dur'] * s['rate'])
        sub = [fr[i] for i in range(len(fr)) if a - 0.25 <= i / 2 <= b + 0.25] or fr[int(a * 2):int(a * 2) + 1]
        r = need(sub)
        if not r:
            rows.append((s['id'], '0', 'không thấy mặt → nâng tay nếu vật chính nằm thấp')); continue
        y, sc, note, _ct = r
        if y or sc > 1:
            out[s['id']] = {'y': y, **({'s': sc} if sc > 1 else {})}
        rows.append((s['id'], f'{y}' + (f' · ×{sc}' if sc > 1 else ''), note))
    (P / 'motion/src/layer-lift.js').write_text(
        '// Nâng khung từng đoạn {idĐoạn: {y: px đẩy lên, s: phóng}} — tự sinh bởi scripts/lift-frame.py; đặt tay: `lift` trong cut-list.js\n'
        f'export default {json.dumps(out, ensure_ascii=False)};\n')
    report(rows)


def diem_cat_canh(video, dur):
    """Điểm đổi cảnh: điểm nối của bản sạch (segments.json) + chỗ máy lia / đổi cảnh (ffmpeg scene > 0,3)."""
    cat = set()
    try:
        for d in json.loads((P / 'checks/cleanup/segments.json').read_text())[1:]:
            cat.add(round(float(d['clean_start']), 2))
    except Exception:
        pass
    r = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', str(video), '-vf', "scale=180:-2,select='gt(scene,0.3)',showinfo",
                        '-an', '-f', 'null', '-'], capture_output=True, text=True, env=ENV)
    for t in re.findall(r'pts_time:([\d.]+)', r.stderr):
        cat.add(round(float(t), 2))
    out, truoc = [], 0.0
    for t in sorted(cat):
        if 1.0 <= t - truoc and t < dur - 1.0:   # bỏ điểm sát nhau (< 1 s): một lần chuyển
            out.append(t); truoc = t
    return out


def ke_hoach(base, dur):
    """Kế hoạch khung theo cảnh: mỗi đoạn giữa hai điểm đổi cảnh một mức, chủ thể, số mẫu, lý do. Ghi đè tay ở
    checks/faces/framing-override.json: [{"tu": 9.6, "den": 27.5, "muc": 0, "chu_the": "screen", "ly_do": "demo điện thoại"}]."""
    fr = detect(base, P / 'checks/faces/lift_faces.json')
    gd = []
    gdf = P / 'checks/faces/framing-override.json'
    if gdf.exists():
        gd = json.loads(gdf.read_text(encoding='utf-8'))
    # mốc của ghi đè cũng là điểm đổi cảnh: máy lia chậm sang màn hình demo không tạo điểm cắt cảnh nên bộ dò bỏ sót
    moc_gd = {round(float(g[k]), 2) for g in gd for k in ('tu', 'den') if 0.5 < float(g[k]) < dur - 0.5}
    moc = sorted({0.0, round(dur, 2)} | set(diem_cat_canh(base, dur)) | moc_gd)
    moc = [t for i, t in enumerate(moc) if i == 0 or t - moc[i - 1] >= 0.3 or t in moc_gd]
    doan = []
    for t0, t1 in zip(moc, moc[1:]):
        sub = fr[int(t0 * 2):max(int(t0 * 2) + 1, int(t1 * 2))]
        r = need(sub)
        d = {'tu': round(t0, 2), 'den': round(t1, 2), 'so_mau': len(sub)}
        if r:
            d.update(muc=r[0], chu_the=r[3], ly_do=r[2])
        else:
            d.update(muc=0, chu_the='khong-ro', ly_do=f'không đủ mặt chủ thể ({len(sub)} mẫu): giữ khung; xem ảnh soát, cần thì ghi đè')
        for g in gd:   # ghi đè có chủ đích (đoạn demo, khóa 0, mức tay) thắng số đo
            if g['tu'] < t1 - 0.05 and g['den'] > t0 + 0.05:
                d.update(muc=int(g['muc']), chu_the=g.get('chu_the', d['chu_the']), ly_do='ghi đè: ' + g.get('ly_do', ''))
        doan.append(d)
    for a_, b_ in zip(doan, doan[1:]):   # lệch không quá 30 px với đoạn trước (cùng chủ thể, không ghi đè): giữ mức cũ, đỡ nhảy khung
        if b_['chu_the'] == a_['chu_the'] and abs(b_['muc'] - a_['muc']) <= 30 and not b_['ly_do'].startswith('ghi đè'):
            b_['muc'] = a_['muc']
    gop = []
    for d in doan:   # gộp đoạn liền nhau cùng mức và cùng chủ thể
        if gop and gop[-1]['muc'] == d['muc'] and gop[-1]['chu_the'] == d['chu_the']:
            gop[-1]['den'] = d['den']; gop[-1]['so_mau'] += d['so_mau']
        else:
            gop.append(d)
    return {'nguon': base.name, 'van_tay': van_tay(base), 'giay': round(dur, 2), 'doan': gop,
            'cach_doi': 'đổi mức ngay tại điểm đổi cảnh (điểm cắt che chỗ đổi), không trượt qua giữa cảnh'}


def single():
    v = P / 'media/source-video.mp4'
    src = P / 'media/source-video-before-lift.mp4'
    base = src if src.exists() else v                       # chạy lại → tính từ bản chưa nâng
    khf = P / 'checks/faces/framing-plan.json'
    khf.parent.mkdir(parents=True, exist_ok=True)
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0', str(base)], capture_output=True, text=True, env=ENV).stdout.strip().split(',')[:2])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(base)],
                               capture_output=True, text=True, env=ENV).stdout.strip())
    if (w, h) != (W, H):   # khung khác dọc 1080×1920: không nâng, vẫn ghi quyết định để bước sau có bằng chứng
        kh = {'nguon': base.name, 'van_tay': van_tay(base), 'giay': round(dur, 2),
              'doan': [{'tu': 0, 'den': round(dur, 2), 'muc': 0, 'chu_the': 'khung-khac', 'so_mau': 0,
                        'ly_do': f'chỉ nâng khung dọc {W}×{H}; video {w}×{h} giữ khung'}]}
        khf.write_text(json.dumps(kh, ensure_ascii=False, indent=1), encoding='utf-8')
        report([(f"{d['tu']:.1f}–{d['den']:.1f}s", '0', d['ly_do']) for d in kh['doan']]); return
    kh = json.loads(khf.read_text(encoding='utf-8')) if khf.exists() else None
    if MODE == 'plan' or not kh or kh.get('van_tay') != van_tay(base) or \
            (P / 'checks/faces/framing-override.json').exists() and \
            (P / 'checks/faces/framing-override.json').stat().st_mtime > khf.stat().st_mtime:
        kh = ke_hoach(base, dur)
        khf.write_text(json.dumps(kh, ensure_ascii=False, indent=1), encoding='utf-8')
    report([(f"{d['tu']:.1f}–{d['den']:.1f}s", str(d['muc']), f"{d['chu_the']} · {d['ly_do']}") for d in kh['doan']])
    if MODE != 'apply':
        print(f'kế hoạch: {khf} (sửa bằng framing-override.json rồi chạy lại; apply làm đúng kế hoạch này)'); return
    # apply: thực thi ĐÚNG kế hoạch đã ghi, đổi mức ngay tại điểm đổi cảnh
    expr, prev = '0', 0
    for d in kh['doan']:
        if d['muc'] != prev:
            expr += f"+({d['muc'] - prev})*gte(t,{d['tu']:.3f})"
            prev = d['muc']
    if not src.exists():
        v.rename(src)
    if all(d['muc'] == 0 for d in kh['doan']):
        subprocess.run(['cp', str(src), str(v)], check=True)
        print('không cần nâng: giữ khung (quyết định ghi trong kế hoạch)')
    else:
        tam = v.with_suffix('.temporary.mp4')
        fc = (f"[0:v]split[a][b];[a]scale={W}:{H},boxblur=30:2,eq=brightness=-0.08[bg];"
              f"[bg][b]overlay=x=0:y='-({expr})':eval=frame,format=yuv420p[v]")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-filter_complex', fc, '-map', '[v]', '-map', '0:a?',
                        *ma_hoa_h264('20M'), '-c:a', 'copy', '-movflags', '+faststart', str(tam)], check=True, env=ENV)
        tam.replace(v)
        print('đã nung →', v)
    # ảnh soát khung: đầu, giữa, cuối mỗi đoạn và hai bên điểm đổi mức, lấy từ bản đã nâng
    moc = sorted({round(x, 2) for d in kh['doan'] for x in (d['tu'] + 0.2, (d['tu'] + d['den']) / 2, max(d['tu'], d['den'] - 0.2))})
    r = subprocess.run(['zsh', str(SKILL / 'scripts/check-frames.sh'), str(P), str(v), *map(str, moc[:48])],
                       capture_output=True, text=True, env=ENV)
    if r.returncode == 0:
        (P / 'checks/contact-sheet.jpg').replace(P / 'checks/faces/framing-check.jpg')
        print('ảnh soát khung:', P / 'checks/faces/framing-check.jpg')
    else:
        sys.exit('⛔ không tạo được ảnh soát khung: ' + (r.stderr or r.stdout)[:200])


def report(rows):
    md = P / 'checks/faces/lift.md'
    md.parent.mkdir(parents=True, exist_ok=True)
    md.write_text('# Nâng khung\n\n| Đoạn / mốc | Nâng (px) | Chủ thể · lý do · số đo |\n|---|---|---|\n'
                  + ''.join(f'| {a} | {b} | {c} |\n' for a, b, c in rows))
    print(md.read_text())


if __name__ == '__main__':
    (montage if (P / 'motion/src/cut-list.js').exists() else single)()
