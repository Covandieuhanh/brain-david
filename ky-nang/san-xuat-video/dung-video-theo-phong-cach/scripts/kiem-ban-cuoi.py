#!/usr/bin/env python3
"""SOÁT BẢN CUỐI TRÊN CHÍNH FILE MP4 (khối 17, lá A10): kiem-ban-cuoi.py <dự án> [--chi-dau]
Kiểm trên file sẽ giao, không trên lớp trung gian:
  1. Dấu xuất chính thức (kiem-tra/dau-xuat.json do xem-truoc-ban-dung.py ghi) khớp vân tay file → file do lệnh xuất của repo
     làm ra và không bị sửa sau đó. Mọi cảnh trong canh.js đều có trong dấu xuất (cảnh đã chọn mà không render thì chặn).
  2. Giải mã trọn file không lỗi · đúng khung, fps, thời lượng (lệch tối đa 0,5 s so với nền + đoạn nguồn ảnh) · có tiếng.
  3. Âm lượng đo trên file AAC sau mã hoá: lệch chuẩn hồ sơ chung tối đa sai số, đỉnh thật không vượt chuẩn.
  4. Bảng ảnh lấy từ file cuối ở các mốc dễ lỗi: đầu, cuối, quanh điểm cắt (cac-doan.json), quanh điểm đổi mức khung
     (kiem-tra/khuon-mat/ke-hoach-khung.json), đầu · giữa · cuối mỗi cảnh, màn chốt → kiem-tra/ban-cuoi/bang-anh.jpg để xem bằng mắt.
Ghi kiem-tra/ban-cuoi/ban-cuoi.json (số đo + vân tay file). Mã thoát 1 khi có mục chưa đạt.
--chi-dau: chỉ kiểm mục 1 (dùng ở bước render của phiếu việc).
"""
import hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
P = os.path.expanduser(sys.argv[1]) if len(sys.argv) > 1 else sys.exit('cách dùng: kiem-ban-cuoi.py <dự án> [--chi-dau]')
CHI_DAU = '--chi-dau' in sys.argv
ENV = {**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')}
F = os.path.join(P, 'video-hoan-chinh.mp4')
NH = json.load(open(os.path.join(HERE, '../../ho-so-thuong-hieu/chung.json'), encoding='utf-8'))['nhac']
loi, so = [], {}


def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as x:
        for k in iter(lambda: x.read(1 << 20), b''):
            h.update(k)
    return h.hexdigest()


def canh_js():
    """Mốc cảnh từ canh.js (qua node, giống công cụ render). Lỗi đọc thì trả rỗng và báo."""
    if not os.path.exists(os.path.join(P, 'chuyen-dong/src/du-an.js')):
        return []   # khuôn ghép (danh-sach-cat.js): cảnh nằm trong bản dựng ghép, xuat-chuong-trinh.mjs đã soát trước khi render
    try:
        from _chung import load
        return load(P)['scenes']
    except Exception as e:
        loi.append(f'không đọc được canh.js: {e}')
        return []


if not os.path.exists(F):
    sys.exit('⛔ chưa có video-hoan-chinh.mp4 (xuất bằng xem-truoc-ban-dung.py)')
dau_f = os.path.join(P, 'kiem-tra/dau-xuat.json')
if not os.path.exists(dau_f):
    sys.exit('⛔ thiếu dấu xuất chính thức kiem-tra/dau-xuat.json: bản cuối phải xuất bằng xem-truoc-ban-dung.py của repo, '
             'không dùng script tự viết thay thế')
dau = json.load(open(dau_f, encoding='utf-8'))
h = sha(F)
so['sha256'] = h
if dau.get('sha256') != h:
    loi.append('video-hoan-chinh.mp4 đã đổi sau lần xuất chính thức (vân tay lệch dấu xuất): xuất lại bằng xem-truoc-ban-dung.py')
scenes = canh_js()
thieu = [s['id'] for s in scenes if s['id'] not in set(dau.get('canh', []))]
if thieu:
    loi.append('cảnh trong canh.js chưa có trong bản xuất: ' + ', '.join(thieu[:8]))
if CHI_DAU:
    print('\n'.join('⛔ ' + x for x in loi) if loi else '✓ dấu xuất chính thức khớp file cuối')
    sys.exit(1 if loi else 0)

# 2. giải mã, khung, fps, thời lượng, tiếng
r = subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', F, '-f', 'null', '-'], capture_output=True, text=True, env=ENV)
if r.returncode or r.stderr.strip():
    loi.append('giải mã có lỗi: ' + r.stderr.strip()[:200])
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', F],
                               capture_output=True, text=True, env=ENV).stdout)
v = next(s for s in pr['streams'] if s['codec_type'] == 'video')
a = next((s for s in pr['streams'] if s['codec_type'] == 'audio'), None)
dur = float(pr['format']['duration'])
so.update(rong=v['width'], cao=v['height'], fps=v['r_frame_rate'], giay=round(dur, 2), tieng=bool(a))
if (v['width'], v['height']) != (dau.get('rong'), dau.get('cao')):
    loi.append(f"khung {v['width']}×{v['height']} khác khung xuất {dau.get('rong')}×{dau.get('cao')}")
phan = lambda x: (lambda a, b=1: float(a) / float(b))(*str(x).split('/'))
if dau.get('bo_qua_soat'):
    loi.append('bản xuất chạy với BO_QUA_SOAT (bỏ qua soát cảnh): xuất lại khi soát cảnh đạt')
if dau.get('fps') and abs(phan(v['r_frame_rate']) - phan(dau['fps'])) > 0.01:
    loi.append(f"fps {v['r_frame_rate']} khác dự án {dau['fps']}")
if any(sd.get('rotation') for sd in v.get('side_data_list', []) or []):
    loi.append('bản cuối còn cờ xoay: nền tảng có thể hiện sai chiều')
if dau.get('giay_nen') and dur < dau['giay_nen'] - 0.5:
    loi.append(f"bản cuối {dur:.2f} s ngắn hơn nền {dau['giay_nen']:.2f} s: mất đoạn (mở đầu, cuối) khi ghép")
if dau.get('giay_xuat') and abs(dur - dau['giay_xuat']) > 0.1:
    loi.append(f"thời lượng {dur:.2f} s khác lúc xuất {dau['giay_xuat']:.2f} s")
if not a:
    loi.append('không có tiếng')

# 3. âm lượng trên file sau mã hoá
if a:
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', F, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True, env=ENV).stderr
    i_ = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
    tp_ = re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', o)
    tp = -120.0 if not tp_ or tp_[-1] == '-inf' else float(tp_[-1])
    so.update(lufs=i_, dinh_dbtp=tp)
    if abs(i_ - NH['do_to_cuoi_LUFS']) > NH['sai_so_LU']:
        loi.append(f"âm lượng {i_:.1f} LUFS, chuẩn {NH['do_to_cuoi_LUFS']} ± {NH['sai_so_LU']}")
    if tp > NH['dinh_dB']:
        loi.append(f"đỉnh thật {tp:.1f} dBTP vượt chuẩn {NH['dinh_dB']}")

# 4. bảng ảnh mốc dễ lỗi
moc = {0.3, max(0.0, dur - 0.5)}
try:
    cd = json.load(open(os.path.join(P, 'kiem-tra/lam-sach/cac-doan.json'), encoding='utf-8'))
    for d in cd[1:]:   # mỗi đoạn sau đoạn đầu bắt đầu ở một điểm nối của bản sạch
        t = float(d['clean_start'])
        moc.update({max(0, t - 0.2), t + 0.2})
except Exception:
    pass
try:
    kh = json.load(open(os.path.join(P, 'kiem-tra/khuon-mat/ke-hoach-khung.json'), encoding='utf-8'))
    for d in kh.get('doan', []):
        moc.update({d['tu'] + 0.1, d['tu'] + 0.6})
except Exception:
    pass
for s in scenes:
    st, en = float(s.get('start', 0)), float(s.get('end', s.get('start', 0)))
    moc.update({st + 0.15, (st + en) / 2, max(st, en - 0.15)})
moc = sorted(round(m, 2) for m in moc if 0 <= m < dur)
if len(moc) > 64:   # giữ tối đa 64 mốc: ưu tiên rải đều
    moc = [moc[int(i * len(moc) / 64)] for i in range(64)]
os.makedirs(os.path.join(P, 'kiem-tra/ban-cuoi'), exist_ok=True)
r = subprocess.run(['zsh', os.path.join(HERE, 'kiem-khung-hinh.sh'), P, F, *map(str, moc)], capture_output=True, text=True, env=ENV)
if r.returncode == 0 and os.path.exists(os.path.join(P, 'kiem-tra/bang-anh.jpg')):
    os.replace(os.path.join(P, 'kiem-tra/bang-anh.jpg'), os.path.join(P, 'kiem-tra/ban-cuoi/bang-anh.jpg'))
    so['bang_anh'] = 'kiem-tra/ban-cuoi/bang-anh.jpg'
else:
    loi.append('không tạo được bảng ảnh soát: ' + (r.stderr or r.stdout).strip()[:160])
so['moc_soat'] = moc
so['loi'] = loi
json.dump(so, open(os.path.join(P, 'kiem-tra/ban-cuoi/ban-cuoi.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"bản cuối {so.get('rong')}×{so.get('cao')} · {so.get('giay')} s · {so.get('lufs', '–')} LUFS · đỉnh {so.get('dinh_dbtp', '–')} dBTP"
      f" · {len(moc)} mốc soát → kiem-tra/ban-cuoi/bang-anh.jpg")
if loi:
    print('⛔ ' + '\n⛔ '.join(loi)); sys.exit(1)
print('✓ bản cuối đạt phần đo được. Còn phần mắt xem: mở bảng ảnh, xem từng mốc (mặt, chữ, vùng an toàn, chỗ nối).')
