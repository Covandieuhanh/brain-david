#!/usr/bin/env python3
"""TÌM TÊN TIẾNG VIỆT CÒN SÓT (quy trình đặt tên và đổi tên, mã A11): quét tên tệp và thư mục ngoài repo (~/Movies, ~/Documents, Drive) tìm tên
còn từ tiếng Việt không dấu hoặc có dấu, để đặt tên tiếng Anh (thêm vào bảng đổi tên hoặc bảng riêng rồi đổi).
  python3 -I automation/rename/find-old-names.py <thư mục>… [--skip <tên>]… [--allow-file <tệp>]
Từ tiếng Việt không dấu lấy từ cột tên cũ của bảng đổi tên (như check-two-layer-language.py) cộng danh sách âm tiết hay gặp.
Không đi vào: .git, node_modules, __pycache__, .obsidian, .venv và thư mục truyền qua --skip (ngoại lệ có chủ đích).
Ngoại lệ có sẵn (quy trình đặt tên và đổi tên, mã A11 mục 1): tệp sinh theo mã cảnh của dự án video cũ (media/<mã>.mov, checks/motion*/<mã>@<giây>.png).
--allow-file: mỗi dòng một biểu thức chính quy so với đường dẫn đầy đủ (tên riêng: người, địa danh, bài hát); dòng # là chú thích.
Mã thoát 1 khi còn tên cần đổi.
"""
import importlib.util, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
dac = importlib.util.spec_from_file_location('kiem', os.path.join(R, 'automation', 'check-two-layer-language.py'))
kiem = importlib.util.module_from_spec(dac); dac.loader.exec_module(kiem)

THEM = set('nghe nghiep ca nhan nhac ghep bai dang loi tuan ngay anh hinh tai lieu giao dien cau hinh mau khung doi viec '
           'buoi hoc chuong trinh khach hang du an tong quan van hanh dieu hanh nhat ky so tay ho so giay to hop dong '
           'tien thu chi ke hoach bao cao trang thai danh sach quyet dinh nguoi moi cu ban xem goc cat dung cho xong '
           'phan nho thuc hanh nghien cuu luu tru chung'.split()) - kiem.TIENG_ANH
TU_ANH = {'to', 'ready', 'call', 'action', 'post', 'an'}   # từ tiếng Anh trùng mảnh tiếng Việt
MA_CANH = re.compile(r'/(media|checks/motion[^/]*)/[^/]+\.(mov|png)$')   # tệp sinh theo mã cảnh của dự án cũ
BO_QUA = {'.git', 'node_modules', '__pycache__', '.obsidian', '.venv', '.Trash'}


def main():
    a = sys.argv[1:]
    bo = set(BO_QUA)
    while '--skip' in a:
        i = a.index('--skip'); bo.add(unicodedata.normalize('NFC', a[i + 1])); del a[i:i + 2]
    cho = []
    while '--allow-file' in a:
        i = a.index('--allow-file'); f = a[i + 1]; del a[i:i + 2]
        if os.path.exists(f):
            cho += [re.compile(l.strip()) for l in open(f, encoding='utf-8') if l.strip() and not l.startswith('#')]
    if not a:
        print(__doc__); sys.exit(2)
    viet = (kiem.tu_viet() | THEM) - TU_ANH
    con = []
    for goc in a:
        for g, thu_muc, tep in os.walk(goc):
            thu_muc[:] = [d for d in thu_muc if unicodedata.normalize('NFC', d) not in bo]
            for ten in thu_muc + tep:
                if ten.startswith('.'):
                    continue
                tu = kiem.tu_cua(os.path.splitext(ten)[0] if ten in tep else ten)
                la = [t for t in tu if t in viet]
                if la or kiem.CO_DAU.search(ten):
                    p = os.path.join(g, ten)
                    if MA_CANH.search(p) or any(r.search(unicodedata.normalize('NFC', p)) for r in cho):
                        continue
                    con.append((p, la))
    for p, la in con[:2000]:
        print(f'  {p}' + (f'   ({", ".join(la)})' if la else '   (có dấu)'))
    print(f'Còn {len(con)} tên tiếng Việt' + (f' (in 2000 tên đầu)' if len(con) > 2000 else ''))
    sys.exit(1 if con else 0)


if __name__ == '__main__':
    main()
