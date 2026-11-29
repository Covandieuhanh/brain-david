#!/usr/bin/env python3
"""GOM VIDEO THEO VIDEO GỐC (David xác nhận hai lần ngày 29/11/2026: "ok làm và sửa quy trình gom video theo gốc nhé").
Mọi kết quả từ cùng một video gốc nằm chung trong videos/<mã video gốc>/, giống hệt trên máy (~/Movies/videos/) và trên Drive (videos/).
Công cụ đọc một bảng ánh xạ JSON (để ngoài repo vì có tên người, tên buổi họp) rồi đưa từng mục cũ về chỗ mới trên Drive:
  - mục cũ nằm trên Drive thì DI CHUYỂN trong Drive (gộp thư mục, không tải lại);
  - mục cũ nằm trên máy thì CHÉP lên Drive, bỏ tệp tạm dựng lại được (node_modules, .remotion, .cache, lớp hiệu ứng .mov trong media/).
Bảng ánh xạ: [{"from": "<đường dẫn trên Drive, hoặc ~/… trên máy>", "to": "videos/<mã video gốc>/<ngày dựng>-<tên lần dựng>[/<thư mục con>]"}, …]
  python3 -I automation/videos/group-by-source.py <bảng.json>            in kế hoạch, không đổi gì
  python3 -I automation/videos/group-by-source.py <bảng.json> --apply    làm thật
  python3 -I automation/videos/group-by-source.py <bảng.json> --verify   mọi tệp cần giữ của mục trên máy đã có trên Drive (cùng tên, cùng kích thước); mã thoát 1 khi thiếu
Xoá bản trên máy là bước riêng, chỉ sau khi --verify đạt (quy trình dọn trong skills/video-production/modules/17-quality-control/README.md).
"""
import json, os, shutil, subprocess, sys

BO_THU_MUC = {'node_modules', '.remotion', '.cache', '__pycache__'}
BO_TEP = {'.DS_Store'}


def tim_drive():
    lenh = 'source "$1/skills/video-production/edit-video-by-style/scripts/drive-shared.sh" && tim_drive && print -r -- "$G"'
    goc = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    r = subprocess.run(['zsh', '-c', lenh, '_', goc], capture_output=True, text=True)
    g = r.stdout.strip()
    if r.returncode or not os.path.isdir(g):
        sys.exit('⛔ Không tìm thấy thư mục Drive trên máy này (drive-shared.sh, hàm tim_drive).')
    return g


def can_giu(rel):
    """Tệp của dự án trên máy cần đưa lên Drive: bỏ tệp tạm dựng lại được từ video gốc và kịch bản."""
    phan = rel.split('/')
    if BO_THU_MUC & set(phan) or phan[-1] in BO_TEP:
        return False
    if 'media' in phan[:-1] and phan[-1].lower().endswith(('.mov', '.mp4', '.wav')):   # lớp hiệu ứng, phụ đề, bản gốc đã làm sạch: dựng lại được
        return False
    return True


CO_TREN_DRIVE = set()   # kích thước các video đã có trong videos/ trên Drive: video gốc trùng thì không chép lần nữa


def la_video(f):
    return f.lower().endswith(('.mp4', '.mov', '.wav', '.m4a', '.mp3'))


def tep_cua(goc):
    if os.path.isfile(goc):
        yield os.path.basename(goc), goc
        return
    for r, ds, fs in os.walk(goc):
        ds[:] = [d for d in ds if d not in BO_THU_MUC]
        for f in fs:
            p = os.path.join(r, f)
            rel = os.path.relpath(p, goc)
            if can_giu(rel) and not os.path.islink(p):
                yield rel, p


def gop_trong_drive(nguon, dich, lam):
    """Di chuyển trong Drive: thư mục đích chưa có thì đổi chỗ cả thư mục; có rồi thì gộp từng mục con."""
    if not os.path.exists(dich):
        print(f'  chuyển  {nguon} → {dich}')
        if lam:
            os.makedirs(os.path.dirname(dich), exist_ok=True)
            shutil.move(nguon, dich)
        return
    if os.path.isdir(nguon) and os.path.isdir(dich):
        for con in sorted(os.listdir(nguon)):
            if con in BO_TEP:
                continue
            gop_trong_drive(os.path.join(nguon, con), os.path.join(dich, con), lam)
        if lam and not [x for x in os.listdir(nguon) if x not in BO_TEP]:
            shutil.rmtree(nguon)
        return
    if os.path.isfile(nguon) and os.path.isfile(dich) and os.path.getsize(nguon) == os.path.getsize(dich):
        print(f'  trùng   {nguon} (đã có ở đích, bỏ bản thừa)')
        if lam:
            os.remove(nguon)
        return
    goc, duoi = os.path.splitext(dich)
    moi = f'{goc}-from-{os.path.basename(os.path.dirname(nguon))}{duoi}'
    print(f'  khác    {nguon} → {moi} (trùng tên, khác nội dung: giữ cả hai)')
    if lam:
        shutil.move(nguon, moi)


def chep_len_drive(goc, dich, lam):
    so = 0
    for rel, p in tep_cua(goc):
        d = os.path.join(dich, rel)
        if os.path.exists(d) and os.path.getsize(d) == os.path.getsize(p):
            continue
        if '1-source/' in rel and la_video(p) and os.path.getsize(p) in CO_TREN_DRIVE:
            continue   # video gốc đã có trên Drive
        so += 1
        if lam:
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(p, d)
    print(f'  chép    {goc} → {dich} ({so} tệp)')


def thieu(goc, dich):
    return [rel for rel, p in tep_cua(goc)
            if not (os.path.exists(os.path.join(dich, rel)) and os.path.getsize(os.path.join(dich, rel)) == os.path.getsize(p))
            and not (la_video(p) and os.path.getsize(p) in CO_TREN_DRIVE)]


def nap_co_tren_drive(G):
    for r, ds, fs in os.walk(os.path.join(G, 'videos')):
        for f in fs:
            if la_video(f):
                try:
                    CO_TREN_DRIVE.add(os.path.getsize(os.path.join(r, f)))
                except OSError:
                    pass


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    bang = json.load(open(sys.argv[1], encoding='utf-8'))
    lam, kiem = '--apply' in sys.argv, '--verify' in sys.argv
    G = tim_drive()
    loi = 0
    for vong in ('drive', 'may'):   # chuyển trong Drive trước, rồi mới chép từ máy (để biết video gốc nào đã có)
        if vong == 'may':
            nap_co_tren_drive(G)
        for m in bang:
            tu, toi = m['from'], m['to']
            tren_may = tu.startswith('~')
            if (vong == 'may') != tren_may:
                continue
            if not toi.startswith('videos/'):
                sys.exit(f'⛔ đích phải nằm trong videos/: {toi}')
            dich = os.path.join(G, toi)
            nguon = os.path.expanduser(tu) if tren_may else os.path.join(G, tu)
            if not os.path.exists(nguon):
                if not kiem:
                    print(f'  · không còn {tu}, bỏ qua')
                continue
            noi = dich if os.path.isdir(nguon) else os.path.dirname(dich)
            if kiem:
                if tren_may:
                    t = thieu(nguon, noi)
                    if t:
                        loi = 1
                        print(f'⛔ {tu}: {len(t)} tệp chưa có trên Drive, ví dụ {t[:3]}')
                else:
                    loi = 1
                    print(f'⛔ {tu}: vẫn còn ở chỗ cũ trên Drive')
            elif tren_may:
                chep_len_drive(nguon, noi, lam)
            else:
                gop_trong_drive(nguon, dich, lam)
    if kiem:
        print('✓ Mọi mục trong bảng đã nằm đúng chỗ trên Drive' if not loi else '⛔ Còn mục chưa đúng chỗ (xem trên)')
        sys.exit(loi)
    if not lam:
        print('(chỉ in kế hoạch; thêm --apply để làm thật)')


if __name__ == '__main__':
    main()
