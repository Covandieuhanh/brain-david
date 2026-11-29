#!/usr/bin/env python3
"""Dọn file tạm của một tập sau khi David chốt bản cuối (chốt là dọn luôn, không hỏi lại), rồi đưa tập lên Drive bằng save-to-drive.sh.

  python3 -I clean-episode.py --delete <dự án> [...]    David chốt bản cuối → Claude chạy thẳng, KHÔNG gửi danh sách hỏi duyệt
  python3 -I clean-episode.py <dự án> [...]          chỉ LIỆT KÊ (xem trước khi cần), không đụng gì
  <dự án> = thư mục tập ~/Movies/videos/<mã video gốc>/<ngày>-<tên> hoặc ~/Movies/videos/vlog/<tên> (vlog ghép: bản cuối nằm ngay ở gốc thư mục).

VIỆC ĐANG DỞ → tự bỏ qua, báo ⏸ để Claude hỏi David riêng phần đó (chỉ lúc này mới hỏi):
  · có tiến trình (render, node, ffmpeg…) đang chạy trong dự án — thường là phiên khác đang làm;
  · có file kịch bản (cut-list.js, scenes.js, captions.js, projects.js, plan.json, cut-points.json) sửa SAU final-video.mp4 (chưa render lại = đang làm lại);
  · chưa có final-video.mp4.

Giữ:  ready-to-post/ · final-video*.mp4 ở gốc mỗi dự án (2-full-version/, clip-X/; trừ bản -khong-teaser) · mọi thứ trong publishing/ · mọi file chữ
      (kịch bản, phụ đề, kế hoạch cắt, bài đăng, số liệu, canh.js…).
Bỏ:   node_modules, .remotion, .cache → xoá hẳn (cài lại được).
      Mọi file hình / tiếng / video còn lại (media, motion/public, source-media.mp4, src/, cat/, checks/, bản cũ…)
      → xoá hẳn (file tạm, dựng lại được từ gốc + kịch bản).
Video gốc nằm ở <mã video gốc>/source/ ngoài thư mục tập: công cụ này không đụng.
Xong mà không có phần ⏸ → chạy nền: zsh save-to-drive.sh <dự án> (lên Drive videos/<mã video gốc>/, kiểm khớp, xoá trên Mac).
"""
import os, shutil, subprocess, sys, time

MEDIA = {'.mp4', '.mov', '.m4a', '.wav', '.aac', '.mp3', '.mkv', '.webm', '.mxf', '.png', '.jpg', '.jpeg', '.webp',
         '.gif', '.heic', '.tif', '.tiff', '.psd', '.ttf', '.otf', '.woff', '.woff2', '.pack'}
XOA_HAN = {'node_modules', '.remotion', '.cache'}
MOVIES = os.path.realpath(os.path.expanduser('~/Movies'))
VIDEOS = os.path.realpath(os.environ.get('VIDEOS_GOC') or os.path.join(MOVIES, 'videos'))   # gom theo video gốc (storage-location.sh)
VLOG = os.path.join(VIDEOS, 'vlog')
KICH_BAN = {'cut-list.js', 'scenes.js', 'captions.js', 'projects.js', 'plan.json', 'cut-points.json'}   # sửa sau bản cuối mà chưa render = đang làm lại
GOC_VLOG = set()   # gốc các dự án vlog ghép (bản cuối nằm ngay ở gốc)


def co(n):
    for u in ('B', 'KB', 'MB', 'GB'):
        if n < 1024: return f'{n:.0f} {u}' if u in ('B', 'KB') else f'{n:.1f} {u}'
        n /= 1024
    return f'{n:.1f} TB'


def du(p):
    t = 0
    for r, ds, fs in os.walk(p):
        for f in fs:
            try: t += os.lstat(os.path.join(r, f)).st_size
            except OSError: pass
    return t


def la_du_an(d):  # thư mục dự án cần có bản cuối
    b = os.path.basename(d)
    return d in GOC_VLOG or b == '2-full-version' or (b.startswith('clip-') and os.path.basename(os.path.dirname(d)) == '3-highlights')


DO = {}   # dự án đang dở → lý do


def dang_chay(T):
    o = subprocess.run(['pgrep', '-fl', T], capture_output=True, text=True).stdout.strip()
    return [l for l in o.splitlines() if 'clean-episode.py' not in l]


def quet(T):
    bo_qua, xoa_han, rac = [], [], []
    # dự án chưa có bản cuối → bỏ qua cả thư mục (3-highlights: một clip thiếu thì giữ nguồn chung)
    for r, ds, fs in os.walk(T):
        ds[:] = [d for d in ds if d not in XOA_HAN]
        if la_du_an(r) and 'final-video.mp4' not in fs:
            bo_qua.append(r)
    # việc đang dở: tiến trình đang chạy trong dự án, hoặc file chữ sửa sau bản cuối (bỏ qua publishing/, metrics: sửa sau là bình thường)
    for r, ds, fs in os.walk(T):
        ds[:] = [d for d in ds if d not in XOA_HAN]
        if la_du_an(r) and 'final-video.mp4' in fs and r not in bo_qua:
            mf = os.path.getmtime(os.path.join(r, 'final-video.mp4'))
            moi = []
            for r2, ds2, fs2 in os.walk(r):
                ds2[:] = [d for d in ds2 if d not in XOA_HAN and d != 'publishing']
                moi += [os.path.join(r2, f) for f in fs2 if f in KICH_BAN and os.path.getmtime(os.path.join(r2, f)) > mf + 120]
            if moi:
                bo_qua.append(r); DO[r] = f'{len(moi)} file sửa sau bản cuối, vd. {os.path.relpath(moi[0], r)}'
    hl = os.path.join(T, '3-highlights')
    if os.path.isdir(hl):
        clips = [d for d in os.listdir(hl) if d.startswith('clip-')]
        if not clips or any(os.path.join(hl, c) in bo_qua for c in clips):
            bo_qua = [b for b in bo_qua if not b.startswith(hl + os.sep)] + [hl]
    skip = lambda p: any(p == b or p.startswith(b + os.sep) for b in bo_qua)
    for r, ds, fs in os.walk(T):
        if skip(r):
            ds[:] = []; continue
        for d in list(ds):
            if d in XOA_HAN:
                xoa_han.append(os.path.join(r, d)); ds.remove(d)
        if r == os.path.join(T, 'ready-to-post') or r.startswith(os.path.join(T, 'ready-to-post') + os.sep):
            ds[:] = []; continue   # bản cuối để đăng: giữ nguyên
        if 'publishing' in os.path.relpath(r, T).split(os.sep):
            continue
        for f in fs:
            p = os.path.join(r, f)
            if la_du_an(r) and f.startswith('final-video') and f.endswith('.mp4') and 'khong-teaser' not in f:   # vd. complete-video-phone.mp4
                continue
            if os.path.splitext(f)[1].lower() in MEDIA or f.endswith('_tmp'):
                rac.append(p)
    return bo_qua, xoa_han, rac


def main():
    a = sys.argv[1:]
    thuc = '--delete' in a
    taps = [os.path.realpath(os.path.expanduser(x)) for x in a if x != '--delete']
    if not taps: sys.exit(__doc__)
    tong = 0
    for T in taps:
        ten = os.path.basename(T)
        la_vlog = os.path.dirname(T) == VLOG
        la_tap = os.path.dirname(os.path.dirname(T)) == VIDEOS and not la_vlog and ten != 'source'
        if not (la_tap or la_vlog) or not os.path.isdir(T):
            print(f'✗ {T}: chỉ dọn ~/Movies/videos/<mã video gốc>/<ngày>-<tên> hoặc ~/Movies/videos/vlog/<tên> — bỏ qua'); continue
        if la_vlog: GOC_VLOG.add(T)
        ch = dang_chay(T)
        if ch:
            print(f'\n== {ten}: ⏸ BỎ QUA CẢ DỰ ÁN — có tiến trình đang chạy (phiên khác đang làm?) → hỏi David\n   ' + '\n   '.join(ch[:3])); continue
        bo_qua, xoa_han, rac = quet(T)
        s_han = sum(du(p) for p in xoa_han)
        s_rac = sum(os.lstat(p).st_size for p in rac)
        # file liên kết cứng với nơi khác (vd. 1-source) không giải phóng chỗ
        s_that = sum(os.lstat(p).st_size for p in rac if os.lstat(p).st_nlink == 1)
        tong += s_han + s_that
        print(f'\n== {ten}: {co(du(T))} → giải phóng ~{co(s_han + s_that)}')
        for b in bo_qua:
            print(f'   ⏸ bỏ qua {os.path.relpath(b, T) if b != T else "cả dự án"}/ ({DO.get(b, "chưa có final-video.mp4")}) → hỏi David')
        if xoa_han:
            print(f'   xoá hẳn  {co(s_han):>9}  node_modules / .remotion / .cache ({len(xoa_han)} thư mục)')
        nhom = {}
        for p in rac:
            k = os.path.relpath(os.path.dirname(p), T).split(os.sep)
            k = os.sep.join(k[:3])
            n = nhom.setdefault(k, [0, 0]); n[0] += 1; n[1] += os.lstat(p).st_size
        for k, (n, s) in sorted(nhom.items(), key=lambda x: -x[1][1]):
            print(f'   xoá tạm  {co(s):>9}  {k}/ ({n} file)')
        if thuc:
            for p in xoa_han: shutil.rmtree(p, ignore_errors=True)
            for p in rac:
                try: os.remove(p)
                except OSError: pass
            for r, ds, fs in os.walk(T, topdown=False):   # bỏ thư mục rỗng
                if r != T and not os.listdir(r):
                    try: os.rmdir(r)
                    except OSError: pass
            if xoa_han or rac: print('   ✓ đã dọn file tạm')
            if not bo_qua: print(f'   → tiếp: zsh {os.path.dirname(os.path.abspath(__file__))}/save-to-drive.sh "{T}"   (chạy nền)')
    print(f'\nTổng giải phóng ~{co(tong)}' + ('' if thuc else ' (CHƯA làm gì — chỉ liệt kê)')
          )


main()
