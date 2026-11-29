#!/usr/bin/env python3
"""KIỂM HAI LỚP NGÔN NGỮ (lá A11, David duyệt 29/11/2026: "đã chuẩn là chuẩn giống nhau hết từ máy đến drive"):
python3 -I automation/check-two-layer-language.py [--all]      (chạy trong post-task-review.sh và sync.sh; mã thoát 1 khi có lỗi chặn)

Hai lớp:
  · Lớp máy đọc (tên file, thư mục, script, tên script tạo ra, tên trên Drive, tên skill, cờ dòng lệnh): tiếng Anh chuẩn, viết đủ chữ.
    Bảng tên cũ → tên mới: knowledge-base/rename-table.md.
  · Lớp người đọc (luật, skill, hồ sơ, báo cáo, chú thích): tiếng Việt có dấu, viết đủ chữ, không viết tắt (AGENTS.md luật 1).
Công cụ chặn ba kiểu lỗi, chỉ ở phần vừa đổi (so với commit gần nhất; --all thì kiểm tên của mọi tệp):
  1. Tên tệp, thư mục mới, hoặc cờ dòng lệnh mới trong mã (--ten-co), có từ chưa nằm trong từ vựng tên máy đọc
     (knowledge-base/machine-vocabulary.md). Từ tiếng Việt không dấu (cột tên cũ của bảng đổi tên) báo riêng để đặt tên tiếng Anh.
     Tên nội dung của David được giữ: phần sau tiền tố episode-, preview-, highlight-, device-.
  2. Dòng văn bản mới trong tệp .md viết tiếng Việt không dấu (từ bốn từ quen thuộc trở lên, không có chữ có dấu).
  3. Dòng văn bản mới trong tệp .md dùng chữ viết tắt thường ngày ("vd.", "ko", "TB", "đc", "ntn").
Không kiểm: bảng đổi tên và công cụ đổi tên; câu văn trong tài liệu tham khảo và nghiên cứu (trích nguồn bên ngoài; tên tệp vẫn kiểm);
dòng có chữ keep-old-name (cố ý giữ tên cũ). Chỉ dùng thư viện chuẩn của Python.
"""
import os, re, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
BANG = os.path.join(R, 'knowledge-base', 'rename-table.md')
TU_VUNG = os.path.join(R, 'knowledge-base', 'machine-vocabulary.md')
BO_QUA = ('references/', 'research/')   # chỉ khi kiểm câu văn: trích nguồn bên ngoài; tên tệp thì kiểm mọi nơi
BO_QUA_TEP = ('knowledge-base/rename-table.md', 'knowledge-base/machine-vocabulary.md', 'automation/rename/rename.py', 'automation/check-two-layer-language.py')
TIEN_TO_NOI_DUNG = ('episode-', 'preview-', 'highlight-', 'device-', '_session-', '_buoi-')   # keep-old-name
# Từ tiếng Việt viết không dấu hay gặp trong câu văn (không trùng từ tiếng Anh thông dụng)
KHONG_DAU = set('khong duoc nhung cua mot nguoi viec lam voi trong nay khi thi cac nhieu phai nen dang bang chua cung '
                'nhu sau truoc hoac neu vao ra theo tung moi rieng chung dung xong giao duyet kiem tao sua them bot '
                'video ban dau cuoi gio ngay tuan thang nam minh chi'.split()) - {'video', 'ban', 'dung', 'them', 'bot'}
TIENG_ANH = set('chat can cat day man may mod ten the them than tin van gap cap bat con lap nap sat illus ban bot dung hang '
                'long tong tan dan sang kho lam thu mau goal han'.split())   # trùng từ tiếng Anh hoặc tên riêng: không coi là tiếng Việt
VIET_TAT = re.compile(r'(?<![\w/.-])(vd\.|ko|TB|đc|ntn|mn|k0)(?![\w/.-])')
CO_DAU = re.compile(r'[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]', re.I)


def tu_viet():
    """Từ tiếng Việt không dấu: các mảnh của cột tên cũ mà không xuất hiện trong cột tên mới (tên mới là tiếng Anh)."""
    cu, moi = set(), set()
    for d in open(BANG, encoding='utf-8'):
        c = [x.strip().strip('`') for x in d.strip().strip('|').split('|')]
        if len(c) < 2 or c[0] in ('Tên cũ', '---') or set(c[0]) <= {'-'}:
            continue
        cu |= set(re.split(r'[-_/.]', c[0])); moi |= set(re.split(r'[-_/.]', c[1]))
    return {t for t in cu - moi - TIENG_ANH if len(t) >= 3 and t.isalpha()}


def tu_vung():
    """Các từ trong khối ```text của từ vựng tên máy đọc."""
    s = open(TU_VUNG, encoding='utf-8').read()
    khoi = s.split('```text', 1)[1].split('```', 1)[0] if '```text' in s else ''
    return set(khoi.split())


def tu_cua(ten):
    """Tách một tên thành từ; bỏ số, mã băm, ngày, cỡ khung (1080x1920)."""
    return [t for t in re.split(r'[-_.\s]+', ten.lower())
            if t and not re.fullmatch(r'\d+[a-z]{0,2}|[0-9a-f]{8,}|\d+x\d+|v\d+', t)]


GIT = ['git', '-C', R]   # repo đang kiểm: công khai (.git), rồi riêng tư (.git-mac) nếu máy có


def git(*a):
    r = subprocess.run([*GIT, *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def phan_rieng():
    """Đường dẫn trong automation/mac-only-list.txt: repo riêng chỉ theo dõi các đường dẫn này."""
    try:
        return tuple(l.strip() for l in open(os.path.join(R, 'automation', 'mac-only-list.txt'), encoding='utf-8')
                     if l.strip() and not l.startswith('#'))
    except OSError:
        return ()


def chua_theo_doi(*mau):
    ds = git('ls-files', '--others', '--exclude-standard', '--', *mau).splitlines()
    if '.git-mac' in ' '.join(GIT):                   # repo riêng: tệp chưa theo dõi chỉ tính trong phần riêng
        rieng = phan_rieng()
        ds = [t for t in ds if any(t == r.rstrip('/') or t.startswith(r if r.endswith('/') else r + '/') for r in rieng)]
    return ds


def bo_qua_ten(p):
    return p in BO_QUA_TEP or '/node_modules/' in p


def bo_qua(p):
    return bo_qua_ten(p) or any(p.startswith(b) or ('/' + b) in p for b in BO_QUA)


def moc():
    """Mốc so sánh: điểm chung với nhánh trên GitHub (gồm cả commit đã tạo mà chưa đẩy); không có nhánh trên thì HEAD."""
    m = git('merge-base', 'HEAD', '@{upstream}').strip()
    return m or 'HEAD'


def tep_doi(tat_ca):
    if tat_ca:
        return [l for l in git('ls-files').splitlines() if os.path.exists(os.path.join(R, l))]
    doi = git('diff', '--name-only', '--diff-filter=AR', moc()).splitlines()
    return doi + chua_theo_doi()


def dong_moi(mau=('*.md',)):
    """{tệp .md: [(số dòng, nội dung)]} các dòng thêm mới so với HEAD (cả tệp chưa theo dõi)."""
    ra, tep, so = {}, None, 0
    for d in git('diff', '-U0', moc(), '--', *mau).splitlines():
        if d.startswith('+++ '):
            tep = d[6:] if d.startswith('+++ b/') else None
        elif d.startswith('@@'):
            so = int(re.search(r'\+(\d+)', d).group(1)) - 1
        elif d.startswith('+') and tep:
            so += 1; ra.setdefault(tep, []).append((so, d[1:]))
    for t in chua_theo_doi(*mau):
        try:
            ra[t] = list(enumerate(open(os.path.join(R, t), encoding='utf-8').read().splitlines(), 1))
        except (OSError, UnicodeDecodeError):
            pass
    return ra


def bo_ma(d):
    """Bỏ mã nội dòng, link, đường dẫn: chỉ giữ câu văn."""
    d = re.sub(r'`[^`]*`', ' ', d)
    d = re.sub(r'\]\([^)]*\)', ']', d)
    return re.sub(r'\S*[/\\]\S*|https?://\S+', ' ', d)


def main():
    global GIT
    tat_ca = '--all' in sys.argv
    viet = tu_viet()
    loi = []
    vung = tu_vung()
    kho = [['git', '-C', R]]
    if os.path.isdir(os.path.join(R, '.git-mac')):
        kho.append(['git', '-C', R, '--git-dir=' + os.path.join(R, '.git-mac'), '--work-tree=' + R])
    for GIT in kho:
        kiem(tat_ca, viet, vung, loi)
    if loi:
        print(f'⛔ Hai lớp ngôn ngữ: {len(loi)} chỗ chưa đúng:')
        print('\n'.join('  ' + x for x in loi[:60]))
        sys.exit(1)
    print('✓ Hai lớp ngôn ngữ: tên máy đọc bằng tiếng Anh, văn bản người đọc tiếng Việt có dấu, không viết tắt')


def kiem(tat_ca, viet, vung, loi):
    for p in tep_doi(tat_ca):
        if bo_qua_ten(p):
            continue
        for phan in p.split('/'):
            if phan.lstrip('._').startswith(TIEN_TO_NOI_DUNG):
                break                                  # tên tập: nội dung của David, giữ nguyên phía sau
            la = [t for t in tu_cua(phan) if t not in vung]
            if la:
                viet_ = [t for t in la if t in viet]
                loi.append(f'{p}: tên "{phan}" có từ ' + (f'tiếng Việt không dấu ({", ".join(viet_)}): đặt tên tiếng Anh đủ chữ, thêm dòng vào knowledge-base/rename-table.md'
                           if viet_ else f'chưa có trong từ vựng ({", ".join(la)}): nếu là từ tiếng Anh đủ chữ thì thêm vào knowledge-base/machine-vocabulary.md, không thì đổi tên'))
                break
    for p, ds in dong_moi(('*.py', '*.sh', '*.mjs', '*.js')).items():     # cờ dòng lệnh mới trong mã
        if bo_qua(p):
            continue
        for so, d in ds:
            if 'keep-old-name' in d:
                continue
            for m in re.finditer(r'(?<![\w:(-])--([a-z][a-z0-9]*(?:-[a-z0-9]+)*)(?![a-z0-9-])(?!\s*:)', d):   # bỏ biến CSS (--bg: …, var(--bg))
                la = [t for t in tu_cua(m.group(1)) if t not in vung]
                if la:
                    loi.append(f'{p}:{so}: cờ "--{m.group(1)}" có từ chưa có trong từ vựng ({", ".join(la)}): dùng từ tiếng Anh đủ chữ, thêm vào knowledge-base/machine-vocabulary.md nếu cần')
    for p, ds in dong_moi().items():
        if bo_qua(p):
            continue
        trong_ma = False
        for so, d in ds:
            if d.lstrip().startswith('```'):
                trong_ma = not trong_ma; continue
            if trong_ma or 'keep-old-name' in d:
                continue
            van = bo_ma(d)
            tu = re.findall(r'[a-zà-ỹđ]+', van.lower())
            if not CO_DAU.search(van) and sum(t in KHONG_DAU for t in tu) >= 4:
                loi.append(f'{p}:{so}: câu tiếng Việt viết không dấu → viết có dấu đủ chữ · {d.strip()[:100]}')
            m = VIET_TAT.search(van)
            if m:
                loi.append(f'{p}:{so}: chữ viết tắt "{m.group(1)}" → viết đủ chữ (AGENTS.md luật 1) · {d.strip()[:100]}')


if __name__ == '__main__':
    main()
