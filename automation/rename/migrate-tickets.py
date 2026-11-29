#!/usr/bin/env python3
"""Chuyển phiếu việc tạo trước đợt đổi tên (lá A11, 29/11/2026) sang mã lá, mã bước tiếng Anh. migrate-device.sh gọi; chạy lại không sao.
  python3 -I automation/rename/migrate-tickets.py [--dry-run]
Việc làm: sổ phiếu mở (open-list.jsonl) đổi đường dẫn kho cũ sang kho mới, mã lá cũ sang mới, bỏ dòng mà phiếu không còn;
mỗi phiếu trong sổ (checks/work-ticket.json, hoặc tên cũ của tệp phiếu) đổi mã lá và khoá bước theo bảng dưới (bảng ghép theo thứ tự bước của lá cũ).
"""
import importlib.util, json, os, sys
from pathlib import Path

KHO = os.path.expanduser('~/.local/share/work-ticket')
LA = {'GOC': 'ROOT', 'GHEP': 'MONTAGE'}
# Mã bước cũ theo từng lá (bản 36bcb82), cùng thứ tự với lá mới trong automation/work-ticket/leaves/
CU = {
    'ROOT': 'muc-tieu doc-hinh-mau duyet thuc-thi tu-ra-soat giao ghi-lai',
    'B1': 'nhan-tai-nguyen loc-phan-huong ban-dai clip bai-dang giao ghi-lai',
    'B6': 'nhan-yeu-cau moi-truong tao-du-an lam-sach khung chep-loi phu-de chan-doan phong-cach-nhac ke-hoach-canh tranh-che xem-thu render soat-ban-cuoi phat-hanh giao ghi-lai',
    'B7': 'nhan-yeu-cau moi-truong tao-du-an chep-loi-phu-de nguoi-noi phong-cach-nhac chan-doan ke-hoach-canh xem-thu render soat-ban-cuoi phat-hanh giao ghi-lai',
    'B8': 'nhan-yeu-cau tao-du-an chon-y cat-kiem-loi dung-clip phat-hanh giao ghi-lai',
    'MONTAGE': 'danh-sach-cat khung chan-doan ke-hoach-canh xem-thu render soat-ban-cuoi',
}
LEAVES = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), 'work-ticket', 'leaves')


def cong_cu_phieu():
    """Nạp work-ticket.py để ghi phiếu đúng cách của nó (cả bảng tiến độ checks/work-ticket.md)."""
    f = os.path.join(os.path.dirname(LEAVES), 'work-ticket.py')
    spec = importlib.util.spec_from_file_location('work_ticket', f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def bang_buoc(la):
    try:
        moi = [b['id'] for b in json.load(open(os.path.join(LEAVES, f'{la}.json')))['buoc']]
    except (OSError, KeyError, ValueError):
        return {}
    cu = CU.get(la, '').split()
    return dict(zip(cu, moi)) if len(cu) == len(moi) else {}


def sua_phieu(p, thu):
    for ten in ('work-ticket.json', 'phieu-viec.json'):
        f = os.path.join(p, 'checks', ten)
        if os.path.exists(f):
            break
    else:
        return False
    d = json.load(open(f, encoding='utf-8'))
    la = LA.get(d.get('la'), d.get('la'))
    bb = bang_buoc(la)
    buoc = d.get('buoc', {})
    moi = {bb.get(k, k): v for k, v in buoc.items()} if isinstance(buoc, dict) else buoc
    dich = os.path.join(p, 'checks', 'work-ticket.json')
    doi = dict(d.get('doi_la') or {})
    if doi.get('tu') in LA:
        doi['tu'] = LA[doi['tu']]
    if (la, moi, f, doi) != (d.get('la'), buoc, dich, dict(d.get('doi_la') or {})):
        print(f'  phiếu {p}: lá {d.get("la")} → {la}, {sum(k != bb.get(k, k) for k in buoc)} bước đổi mã')
        if not thu:
            d['la'], d['buoc'] = la, moi
            if doi:
                d['doi_la'] = doi
            try:
                cong_cu_phieu().ghi_phieu(Path(p), d)       # ghi phiếu và vẽ lại bảng tiến độ
            except Exception as e:                         # phiếu thiếu trường: vẫn lưu phiếu, bảng vẽ lại ở lần done kế tiếp
                print(f'  ⚠ chưa vẽ lại được bảng tiến độ ({e}); đã lưu phiếu')
                json.dump(d, open(dich, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            if f != dich:
                os.remove(f)
    return True


def main():
    thu = '--dry-run' in sys.argv
    so = os.path.join(KHO, 'open-list.jsonl')
    if not os.path.exists(so):
        return
    ra = []
    for l in open(so, encoding='utf-8'):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        d['P'] = d['P'].replace('/.local/share/phieu-viec/', '/.local/share/work-ticket/')
        d['la'] = LA.get(d.get('la'), d.get('la'))
        if sua_phieu(d['P'], thu):
            ra.append(d)
        else:
            print(f'  bỏ khỏi sổ (phiếu không còn): {d["P"]}')
    if not thu:
        with open(so, 'w', encoding='utf-8') as x:
            x.writelines(json.dumps(d, ensure_ascii=False) + '\n' for d in ra)
    print(f'Sổ phiếu mở: {len(ra)} phiếu')


if __name__ == '__main__':
    main()
