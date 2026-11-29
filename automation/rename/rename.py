#!/usr/bin/env python3
"""RENAME (lá A11, tách hai lớp ngôn ngữ): đổi mọi tên máy đọc sang tiếng Anh theo một bảng duy nhất.
  rename.py <bảng .md> <thư mục> [<thư mục> …] [--apply] [--report <file>]
--names-only: chỉ đổi tên tệp và thư mục, không sửa nội dung (dữ liệu riêng của David, ví dụ sổ nhớ).
Không có --apply thì chỉ XEM TRƯỚC: in số tệp đổi tên, số tệp đổi nội dung, chỗ trùng tên (dừng nếu có), mẫu thay đổi.

Bảng (knowledge-base/rename-table.md): mỗi dòng `| tên cũ | tên mới | nghĩa tiếng Việt |`.
  · Tên có dấu gạch nối hoặc gạch dưới: thay ở MỌI chỗ là một "từ máy" trọn vẹn (tên file, thư mục, chuỗi trong mã, cờ dòng lệnh).
  · Tên một từ (không gạch nối): chỉ thay khi đứng trong đường dẫn (cạnh dấu /) hoặc trước đuôi file (.js, .py, …), để không đụng câu văn.
  · Tên tệp có hậu tố số (anh-bia-228.jpg): đổi phần trước hậu tố theo bảng; trong nội dung chỉ đổi khi hậu tố là ngày đủ (tong-hop-2026-11-14).
  · Dòng có dấu / ở cột tên cũ: đổi riêng một đường dẫn (ưu tiên hơn đổi theo từng phần).
  · Dòng có chữ keep-old-name: giữ nguyên (cố ý giữ tên cũ, ví dụ bí danh lệnh cũ, thư mục sổ nhớ so-tay).
  · Tiền tố: tap- → episode-, xem-nhanh- → preview-, hl- → highlight- (tên tập là tên nội dung của David, chỉ đổi tiền tố);
    thiet-bi- → device- (ghi nhớ chỉ đúng cho một thiết bị).
Vùng được bảo vệ (không đổi): thư mục riêng của David (Documents/1-nghe-nghiep, Documents/2-ca-nhan, luật 4), tên repo trên
GitHub, nhãn lịch launchd (com.david.*), thư mục trạng thái của bot và của từng AI (~/.claude/…, ~/.local/share/…, channels/…).
Chỉ dùng thư viện chuẩn của Python.
"""
import os, re, sys
from pathlib import Path

DUOI = 'js|jsx|mjs|ts|tsx|py|sh|json|md|txt|html|css|png|jpg|jpeg|webp|svg|mp3|wav|m4a|mp4|mov|srt|vtt|swift|env|toml|yml|yaml|pdf|docx|pptx|tsv|csv|gif'
VAN_BAN = {'.md', '.py', '.sh', '.mjs', '.js', '.jsx', '.ts', '.tsx', '.json', '.txt', '.html', '.css', '.swift', '.env',
           '.toml', '.yml', '.yaml', '.plist', '.srt', '.vtt', '.tsv', '.csv', '.gitignore', ''}
BO_QUA_THU_MUC = {'.git', '.git-mac', 'node_modules', '__pycache__', '.venv', 'DaVinci Resolve', 'TV', '.Trash'}
BAO_VE = re.compile(r"Documents/[12]-[a-z-]+/(?!so-tay(?![a-z0-9-]))[^\s'\"`)\]>]*|Documents/[12]-[a-z-]+(?:/so-tay(?![a-z0-9-]))?|com\.david\.[a-z0-9.-]+|channels/[a-z0-9-]+"
                    r"|\.(?:bo-nao|brain)-david/[^\s'\"`)]*|\.claude/(?:channels|projects|backups)[^\s'\"`)]*"
                    r"|bo-nao-veltrix/[^\s'\"`)\]>]*|bo-nao-\((?:david|veltrix)[^)]*\)|(?:bo-nao-(?:david|veltrix)|brain-david)(?:-mac)?|Covandieuhanh/[A-Za-z0-9._-]+|https?://(?!github\.com/Covandieuhanh/(?:bo-nao|brain)-david)[^\s)\]>'\"`]+")
TIEN_TO = [('xem-nhanh-', 'preview-'), ('tap-', 'episode-'), ('hl-', 'highlight-'), ('thiet-bi-', 'device-')]
BO_QUA_DUONG = ('/automation/rename/', 'check-two-layer-language.py')   # tài liệu về chính việc đổi tên: nói tới tên cũ có chủ đích
BO_QUA_TEP = ('rename-table.md', 'bang-doi-ten.md', 'rename.py', 'doi-ten.py')   # bảng và chính công cụ: giữ tên cũ
TU = re.compile(r'(?<![A-Za-z0-9])[a-z0-9]+(?:[-_][a-z0-9]+)*(?![A-Za-z0-9])')


def doc_bang(f):
    tu, duong, nghia = {}, {}, {}
    for d in open(f, encoding='utf-8'):
        c = [x.strip().strip('`') for x in d.strip().strip('|').split('|')]
        if len(c) < 2 or not c[0] or c[0] in ('Tên cũ', '---') or set(c[0]) <= {'-'}:
            continue
        if 'keep-old-name' in d:
            continue
        cu, moi = c[0], c[1]
        dich = duong if '/' in cu else tu
        if cu in dich and dich[cu] != moi:
            sys.exit(f'⛔ bảng có hai tên mới cho "{cu}": {dich[cu]} và {moi}')
        dich[cu] = moi
        nghia[cu] = c[2] if len(c) > 2 else ''
    return tu, duong


def tao_thay(tu):
    def doi_tu(t, la_ten=False):
        if t in tu:
            return tu[t]
        # hậu tố: tên tệp đổi phần trước mọi hậu tố số (anh-bia-228 → thumbnail-228); nội dung chỉ đổi khi hậu tố là ngày đủ
        # (tong-hop-2026-11-14 → digest-2026-11-14), để không đụng tên thẻ git, ví dụ trong tài liệu
        m = re.fullmatch(r'(.+?)((?:-\d+)+)' if la_ten else r'(.+?)(-\d{4}-\d{2}-\d{2})', t)
        if m and m.group(1) in tu:
            return tu[m.group(1)] + m.group(2)
        for cu, moi in TIEN_TO:
            if t.startswith(cu) and len(t) > len(cu):
                con = t[len(cu):]
                return moi + tu.get(con, con)
        return t
    mot = {k: v for k, v in tu.items() if '-' not in k and '_' not in k}
    mot_re = re.compile(r'(?<![A-Za-z0-9_.-])(' + '|'.join(sorted(map(re.escape, mot), key=len, reverse=True)) +
                        r')(?=/|\.(?:' + DUOI + r')\b)|(?<=/)(' + '|'.join(sorted(map(re.escape, mot), key=len, reverse=True)) +
                        r')(?![A-Za-z0-9_-])') if mot else None
    tien_to_le = re.compile(r'(?<![A-Za-z0-9_-])(xem-nhanh|thiet-bi|tap|hl)-(?=[^a-z0-9]|$)')

    def thay_doan(s):
        s = TU.sub(lambda m: doi_tu(m.group(0)) if ('-' in m.group(0) or '_' in m.group(0)) else m.group(0), s)
        if mot_re:
            def doi_mot(m):
                ngan = ' \t\n()[]<>`\'"'      # cụm = đoạn liền giữa các dấu ngăn; link Markdown [chữ có dấu](đường/dẫn) vẫn là đường dẫn
                dau = max(s.rfind(c, 0, m.start()) for c in ngan) + 1
                cuoi = min([x for x in (s.find(c, m.end()) for c in ngan) if x >= 0] or [len(s)])
                if any(ord(ch) > 127 for ch in s[dau:cuoi]):     # câu văn tiếng Việt ("đọc/ghi"): không phải đường dẫn
                    return m.group(0)
                return mot[m.group(1) or m.group(2)]
            s = mot_re.sub(doi_mot, s)
            def doi_mo_dun(m):   # import ghi → import record as ghi (giữ tên biến trong mã); from ghi import → from record import
                moi = mot.get(m.group(3), m.group(3)).replace('-', '_')
                if moi == m.group(3):
                    return m.group(0)
                return m.group(1) + moi + ('' if m.group(2).strip() == 'from' else ' as ' + m.group(3))
            s = re.sub(r'(?m)^(\s*(from|import)\s+)([a-z0-9_]+)(?=\s*$|\s+import\b)', doi_mo_dun, s)
        s = tien_to_le.sub(lambda m: dict((a[:-1], b) for a, b in TIEN_TO)[m.group(1)], s)
        return s

    def thay(s):
        if 'keep-old-name' in s:       # dòng có chữ keep-old-name: cố ý giữ tên cũ (bí danh lệnh cũ, thư mục riêng của David)
            return ''.join(d if 'keep-old-name' in d else thay(d) for d in s.splitlines(keepends=True))
        out, i = [], 0
        for m in BAO_VE.finditer(s):
            out.append(thay_doan(s[i:m.start()])); out.append(m.group(0)); i = m.end()
        out.append(thay_doan(s[i:]))
        return ''.join(out)

    def ten_moi(ten):
        if ten.startswith('.'):          # tệp, thư mục ẩn (.trang-thai): đổi phần sau dấu chấm như mọi tên khác
            return '.' + ten_moi(ten[1:]) if len(ten) > 1 else ten
        goc, _, duoi = ten.partition('.')
        moi = goc if goc in ('',) else (tu[goc] if goc in tu else doi_tu(goc, True) if ('-' in goc or '_' in goc) else tu.get(goc, goc))
        return moi + ('.' + duoi if duoi else '')
    return thay, ten_moi


def duyet(goc):
    for g, ds, fs in os.walk(goc, topdown=True):
        ds[:] = [d for d in ds if d not in BO_QUA_THU_MUC]
        yield g, ds, fs


def la_van_ban(p):
    if p.suffix.lower() not in VAN_BAN and p.name not in ('.gitignore', 'Makefile'):
        return False
    try:
        return p.stat().st_size < 3_000_000 and not p.is_symlink()
    except OSError:
        return False


def main(a):
    apply = '--apply' in a
    chi_ten = '--names-only' in a
    rp = a[a.index('--report') + 1] if '--report' in a else None
    pos = [x for x in a if not x.startswith('--') and x != rp]
    if len(pos) < 2:
        sys.exit(__doc__)
    tu, duong = doc_bang(pos[0])
    thay, ten_moi = tao_thay(tu)
    doi_ten, doi_noi_dung, mau, trung = [], [], [], {}
    for goc in map(lambda x: Path(os.path.expanduser(x)).resolve(), pos[1:]):
        for g, ds, fs in duyet(goc):
            G = Path(g)
            for ten in fs + ds:
                p = G / ten
                rel = str(p.relative_to(goc))
                moi = duong.get(rel) or ten_moi(ten)
                if moi != ten:
                    doi_ten.append((p, goc / moi if '/' in moi else p.with_name(moi)))
                if ten in fs and not chi_ten and ten not in BO_QUA_TEP and not any(x in str(p) for x in BO_QUA_DUONG) and la_van_ban(p):
                    try:
                        s = p.read_text(encoding='utf-8')
                    except (UnicodeDecodeError, OSError):
                        continue
                    s2 = thay(s)
                    if s2 != s:
                        doi_noi_dung.append((p, s2))
                        if len(mau) < 40:
                            for d1, d2 in zip(s.splitlines(), s2.splitlines()):
                                if d1 != d2:
                                    mau.append(f'{p}: {d1.strip()[:90]}  →  {d2.strip()[:90]}'); break
    for cu, moi in doi_ten:
        trung.setdefault(moi, []).append(cu)
    dung = {k: v for k, v in trung.items() if len(v) > 1 or (k.exists() and k not in [c for c, _ in doi_ten])}
    bao = [f'Đổi tên: {len(doi_ten)} tệp và thư mục · đổi nội dung: {len(doi_noi_dung)} tệp · trùng tên: {len(dung)}']
    for k, v in list(dung.items())[:30]:
        bao.append(f'  ⛔ trùng: {k} ← ' + ', '.join(map(str, v)))
    bao.append('Mẫu thay đổi nội dung:'); bao += ['  ' + x for x in mau]
    bao.append('Mẫu đổi tên:'); bao += [f'  {c} → {m.name}' for c, m in doi_ten[:40]]
    if rp:
        Path(rp).write_text('\n'.join(bao[:3]) + '\n' + '\n'.join(f'{c} → {m}' for c, m in doi_ten) + '\n', encoding='utf-8')
    print('\n'.join(bao))
    if dung:
        sys.exit('⛔ có trùng tên: sửa bảng rồi chạy lại (không đổi gì)')
    if not apply:
        print('(xem trước: chưa đổi gì; thêm --apply để đổi)'); return
    for p, s2 in doi_noi_dung:              # nội dung trước, theo đường dẫn cũ
        p.write_text(s2, encoding='utf-8')
    for cu, moi in sorted(doi_ten, key=lambda x: -len(x[0].parts)):   # sâu trước, thư mục cha sau
        os.rename(cu, moi)
    print(f'✓ đã đổi {len(doi_ten)} tên, {len(doi_noi_dung)} tệp nội dung')


if __name__ == '__main__':
    main(sys.argv[1:])
