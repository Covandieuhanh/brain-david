#!/usr/bin/env python3
"""ĐỔI TÊN THEO BẢNG TÊN ĐẦY ĐỦ (lá A11): dùng cho thư mục riêng của David, Drive, bộ não công ty, nơi tên do người đặt
(có dấu cách, dấu, chữ hoa) nên không tách được thành từng mảnh như rename.py.
  python3 -I automation/rename/rename-by-map.py <bảng.json> <thư mục>… [--apply]
Bảng là JSON {"tên cũ": "tên mới"}, khớp nguyên tên (thư mục) hoặc phần trước đuôi tệp; đuôi tệp giữ nguyên.
Khoá "thư mục cha/tên" thắng khoá "tên" (cùng tên, nghĩa khác theo chỗ: "slide-ban-xem/anh" là thư mục ảnh).
Bảng có tên người, tên tài liệu riêng nên để ngoài repo (ví dụ ~/.local/share/rename-personal/map.json).
Đổi từ trong ra ngoài; tên mới đã có thì báo trùng, không ghi đè. Ghi chú Obsidian: liên kết [[tên cũ]] trong tệp .md đổi theo.
--content: sửa cả chỗ nhắc tên cũ trong tệp chữ (mã, ghi chú) cho những tên vừa đổi: tên có gạch nối thay ở mọi chỗ,
tên một từ chỉ thay khi nằm trong đường dẫn (cạnh dấu /) hoặc kèm đuôi tệp; dòng có chữ keep-old-name giữ nguyên.
Không đi vào: .git, node_modules, __pycache__, .obsidian, .venv. Mặc định chỉ xem trước; --apply mới đổi.
"""
import json, os, re, sys

BO_QUA = {'.git', 'node_modules', '__pycache__', '.obsidian', '.venv'}
DUOI_CHU = {'.md', '.js', '.ts', '.html', '.css', '.json', '.sh', '.py', '.txt', '.yml', '.yaml', '.plist'}


def doi_dong(dong, cap):
    for cu in sorted(cap, key=len, reverse=True):
        moi = cap[cu]
        if '-' in cu or '.' in cu:     # tên có gạch nối hoặc kèm đuôi tệp: thay ở mọi chỗ
            dong = re.sub(r'(?<![A-Za-z0-9_.-])' + re.escape(cu) + r'(?![A-Za-z0-9_-])', moi, dong)
        else:                           # tên một từ: chỉ thay khi nằm trong đường dẫn
            dong = re.sub(r'(?<=/)' + re.escape(cu) + r'(?=[/"\'`)\s]|$)', moi, dong)
            dong = re.sub(r'(?<![A-Za-z0-9_./-])' + re.escape(cu) + r'(?=/)', moi, dong)
    return dong


def ten_moi(ten, bang, cha=''):
    if f'{cha}/{ten}' in bang:                # khoá "thư mục cha/tên": cùng một tên, nghĩa khác theo chỗ
        return bang[f'{cha}/{ten}']
    if ten in bang:
        return bang[ten]
    goc, duoi = os.path.splitext(ten)
    if duoi and goc in bang:
        return bang[goc] + duoi
    return None


def main():
    ds = [a for a in sys.argv[1:] if not a.startswith('--')]
    lam = '--apply' in sys.argv
    sua_noi_dung = '--content' in sys.argv
    if len(ds) < 2:
        print(__doc__); sys.exit(2)
    bang = {k: v for k, v in json.load(open(ds[0], encoding='utf-8')).items() if k != v}
    doi, trung, lien_ket = [], [], 0
    for goc_quet in ds[1:]:
        for g, thu_muc, tep in os.walk(goc_quet, topdown=False):
            if any(p in BO_QUA for p in g.split(os.sep)):
                continue
            for ten in tep + thu_muc:
                if ten in BO_QUA:
                    continue
                moi = ten_moi(ten, bang, os.path.basename(g))
                if not moi:
                    continue
                cu_p, moi_p = os.path.join(g, ten), os.path.join(g, moi)
                if os.path.exists(moi_p) and os.path.realpath(moi_p) != os.path.realpath(cu_p):
                    trung.append(f'{cu_p} → {moi}'); continue
                doi.append((cu_p, moi_p))
                if lam:
                    os.rename(cu_p, moi_p)
        # cặp tên cũ → tên mới đã đổi trong lần quét này (dùng cho --content)
        cap = {}
        for c, mo in doi:
            a, b = os.path.basename(c), os.path.basename(mo)
            cap[a] = b
            ga, da = os.path.splitext(a)
            gb, db = os.path.splitext(b)
            if da and da == db:
                cap.setdefault(ga, gb)
        # liên kết kiểu Obsidian trong ghi chú
        for g, thu_muc, tep in os.walk(goc_quet):
            thu_muc[:] = [d for d in thu_muc if d not in BO_QUA]
            for ten in tep:
                la_md = ten.endswith('.md')
                if not la_md and not (sua_noi_dung and os.path.splitext(ten)[1] in DUOI_CHU):
                    continue
                p = os.path.join(g, ten)
                try:
                    s = open(p, encoding='utf-8').read()
                except (OSError, UnicodeDecodeError):
                    continue
                n = re.sub(r'\[\[([^\]|#]+)', lambda m: '[[' + bang.get(m.group(1).strip(), m.group(1)), s) if la_md else s
                if sua_noi_dung and cap:
                    n = '\n'.join(l if 'keep-old-name' in l else doi_dong(l, cap) for l in n.split('\n'))
                if n != s:
                    lien_ket += 1
                    if lam:
                        open(p, 'w', encoding='utf-8').write(n)
    for c, m in doi[:40]:
        print(f'  {c} → {os.path.basename(m)}')
    print(f'Đổi tên: {len(doi)} · sửa liên kết ghi chú: {lien_ket} tệp · trùng tên: {len(trung)}')
    for t in trung[:20]:
        print('  TRÙNG ' + t)
    if not lam:
        print('(xem trước: chưa đổi gì; thêm --apply để đổi)')
    sys.exit(1 if trung else 0)


if __name__ == '__main__':
    main()
