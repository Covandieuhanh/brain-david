#!/usr/bin/env python3
"""PHIẾU VIỆC: buộc mọi AI (Claude, Codex, AI khác) đi đủ từng bước của một lá trong cây quy trình, theo đúng thứ tự,
có bằng chứng, và chặn giao kết quả khi còn bước thiếu (lá A10, process-tree.md).

Cách dùng (P là thư mục dự án, hoặc thư mục bất kỳ cho việc không có dự án):
  work-ticket.py open <lá> <P> [--fresh]        mở phiếu theo danh sách bước của lá (automation/work-ticket/leaves/<lá>.json);
                                           --fresh: bỏ phiếu cũ, làm lại từ đầu
  work-ticket.py next <P>                   in bước kế tiếp: làm gì, đọc file nào, lệnh nào, bằng chứng nào
  work-ticket.py done <P> <bước> [--seen "đã xem gì, thấy gì"] [--note "nội dung"]
                                           đánh dấu một bước đã làm: kiểm thứ tự, bằng chứng, lệnh kiểm; bước cần mắt xem
                                           phải có --seen, bước cần ghi phải có --note
  work-ticket.py skip <P> <bước> --reason "…"  bỏ một bước được phép bỏ (lá ghi "bo_duoc"), phải có lý do
  work-ticket.py check <P>                   kiểm cả phiếu: bước thiếu, bằng chứng đổi sau khi đánh dấu (bước đó và các bước
                                           phụ thuộc hết hiệu lực), lệnh kiểm cuối; đạt thì ghi dấu vân tay đầu ra vào sổ đạt
  work-ticket.py status <P>             bảng trạng thái từng bước
  work-ticket.py delivery-check <thư mục giao>   cổng giao: mọi video trong thư mục giao phải là đầu ra của một phiếu đã đạt
  work-ticket.py open-list                    phiếu mở trong 3 ngày qua chưa đạt (hook đầu lượt dùng để nhắc)

Mã thoát: 0 đạt · 1 chưa đạt (in lý do và cách sửa) · 2 sai cách dùng.
Máy chỉ bảo đảm ĐỦ BƯỚC và ĐỦ BẰNG CHỨNG. Phần đẹp, đúng ý vẫn cần mắt xem: bước "mat" ghi riêng điều đã xem.
Chỉ dùng thư viện chuẩn của Python để chạy được trên mọi thiết bị.
"""
import glob, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LA_GOC = Path(__file__).resolve().parent / 'leaves'
# Thư mục lá khác chỉ dùng cho bài kiểm (PHIEU_VIEC_THU=1); đầu ra kiểm bằng lá thử không được cổng giao nhận
LA_DIR = Path(os.environ['PHIEU_VIEC_LA']) if os.environ.get('PHIEU_VIEC_THU') == '1' and os.environ.get('PHIEU_VIEC_LA') else LA_GOC
SO = Path(os.environ.get('PHIEU_VIEC_SO', Path.home() / '.local/share/phieu-viec'))
TEN_PHIEU = 'checks/work-ticket.json'
LON = 64 << 20          # file lớn hơn 64 MB: vân tay nhanh (cỡ + 8 MB đầu + 8 MB cuối) cho bằng chứng trung gian


def thoat(msg, ma=1):
    print(msg)
    sys.exit(ma)


def sha_day_du(f):
    h = hashlib.sha256()
    with open(f, 'rb') as x:
        for khoi in iter(lambda: x.read(1 << 20), b''):
            h.update(khoi)
    return h.hexdigest()


def van_tay_file(f):
    n = os.path.getsize(f)
    if n <= LON:
        return sha_day_du(f)
    h = hashlib.sha256(str(n).encode())
    with open(f, 'rb') as x:
        h.update(x.read(8 << 20)); x.seek(-(8 << 20), 2); h.update(x.read())
    return 'nhanh:' + h.hexdigest()


LA_CU = {'GOC': 'ROOT', 'GHEP': 'MONTAGE'}   # mã lá trước lá A11 · keep-old-name


def doc_la(la):
    la = LA_CU.get(la, la)
    f = LA_DIR / f'{la}.json'
    if not f.exists():
        co = ', '.join(sorted(p.stem for p in LA_DIR.glob('*.json')))
        thoat(f'⛔ lá "{la}" chưa có danh sách bước. Lá có sẵn: {co}. Việc chưa có danh sách bước riêng thì mở phiếu lá ROOT.', 2)
    d = json.loads(f.read_text(encoding='utf-8'))
    ids = [b['id'] for b in d['buoc']]
    if len(ids) != len(set(ids)):
        thoat(f'⛔ {f.name}: trùng mã bước', 2)
    return d


def thay(s, P, la, ghi=''):
    skill = REPO / la.get('skill', '.')
    return (s.replace('{P}', str(P)).replace('{SKILL}', str(skill)).replace('{REPO}', str(REPO))
            .replace('{GHI}', (ghi or '').strip().replace('"', '')))


BUOC_CU = {'nhan-tai-nguyen': 'receive-resources', 'loc-phan-huong': 'filter-by-direction', 'ban-dai': 'long-version', 'bai-dang': 'post', 'giao': 'deliver', 'ghi-lai': 'write-back', 'nhan-yeu-cau': 'receive-request', 'moi-truong': 'environment', 'tao-du-an': 'create-project', 'lam-sach': 'cleanup', 'khung': 'framing', 'chep-loi': 'transcribe', 'phu-de': 'captions', 'chan-doan': 'diagnosis', 'phong-cach-nhac': 'music-style', 'ke-hoach-canh': 'scene-plan', 'tranh-che': 'avoid-covering', 'xem-thu': 'trial-preview', 'soat-ban-cuoi': 'final-check', 'phat-hanh': 'publishing', 'chep-loi-phu-de': 'transcribe-captions', 'nguoi-noi': 'speakers', 'chon-y': 'select-ideas', 'cat-kiem-loi': 'trial-cut-check', 'dung-clip': 'build-clips', 'danh-sach-cat': 'cut-list', 'muc-tieu': 'goals', 'doc-hinh-mau': 'study-role-models', 'duyet': 'approval', 'thuc-thi': 'execute', 'tu-ra-soat': 'self-review'}   # mã bước trước lá A11 · keep-old-name


def doc_phieu(P):
    f = P / TEN_PHIEU
    cu = P / 'kiem-tra' / 'phieu-viec.json'   # phiếu trước lá A11 (dự án chưa đổi tên) · keep-old-name
    if not f.exists() and cu.exists():
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(cu.read_text(encoding='utf-8'), encoding='utf-8')
    if not f.exists():
        thoat(f'⛔ {P} chưa có phiếu việc. Mở phiếu trước khi làm: python3 -I {REPO}/automation/work-ticket/work-ticket.py open <lá> "{P}"')
    ph = json.loads(f.read_text(encoding='utf-8'))
    ph['la'] = LA_CU.get(ph.get('la'), ph.get('la'))                       # mã lá, mã bước cũ đọc theo tên mới
    ph['buoc'] = {BUOC_CU.get(k, k): v for k, v in ph.get('buoc', {}).items()}
    return ph


def ghi_phieu(P, ph):
    f = P / TEN_PHIEU
    f.parent.mkdir(parents=True, exist_ok=True)
    tam = f.with_suffix('.tam')
    tam.write_text(json.dumps(ph, ensure_ascii=False, indent=1), encoding='utf-8')
    tam.replace(f)
    (P / 'checks/work-ticket.md').write_text(bang(P, ph, doc_la(ph['la'])), encoding='utf-8')


def commit():
    try:
        return subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--short', 'HEAD'], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except Exception:
        return 'chưa xác định'


def bang_chung(b, P, la):
    """Trả (dict file → vân tay, danh sách mẫu không khớp file nào)."""
    vt, thieu = {}, []
    for mau in b.get('bang_chung', []):
        hop = sorted(f for f in glob.glob(str(P / thay(mau, P, la)), recursive=True) if os.path.isfile(f) and os.path.getsize(f) > 0)
        if not hop:
            thieu.append(mau)
        for f in hop:
            vt[os.path.relpath(f, P)] = van_tay_file(f)
    return vt, thieu


def chay_kiem(b, P, la, ghi=''):
    """Chạy lệnh kiểm của bước; trả danh sách lỗi (rỗng là đạt)."""
    loi = []
    for lenh in b.get('kiem', []):
        c = thay(lenh, P, la, ghi)
        r = subprocess.run(c, shell=True, cwd=str(P), capture_output=True, text=True,
                           env={**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')})
        if r.returncode != 0:
            duoi = (r.stdout + r.stderr).strip().splitlines()[-12:]
            loi.append(f'lệnh kiểm chưa đạt (mã {r.returncode}): {c}\n      ' + '\n      '.join(duoi))
    return loi


def phu_thuoc(la):
    """Mã bước → danh sách bước nó dựa vào (mặc định: bước liền trước)."""
    ids, out = [b['id'] for b in la['buoc']], {}
    for i, b in enumerate(la['buoc']):
        out[b['id']] = b.get('can', [ids[i - 1]] if i else [])
    return out


def danh_gia(P, ph, la, chay_lenh=False):
    """Trạng thái từng bước: 'dat' · 'bo' · 'chua' · 'expired: lý do'."""
    pt, tt = phu_thuoc(la), {}
    for b in la['buoc']:
        g = ph['buoc'].get(b['id'])
        if not g:
            tt[b['id']] = 'chua'; continue
        if g['trang_thai'] == 'bo':
            tt[b['id']] = 'bo'; continue
        ly_do = None
        hien, thieu = bang_chung(b, P, la)
        if thieu:
            ly_do = 'mất bằng chứng ' + ', '.join(thieu)
        elif hien != g.get('van_tay', {}):
            doi = sorted(set(hien) ^ set(g.get('van_tay', {})) | {k for k in hien if g.get('van_tay', {}).get(k) not in (None, hien[k])})
            ly_do = 'bằng chứng đã đổi sau khi đánh dấu: ' + ', '.join(doi[:4])
        if not ly_do:
            hong = [d for d in pt[b['id']] if tt.get(d, 'chua').startswith('expired') or tt.get(d) == 'chua']
            if hong:
                ly_do = 'bước nền hết hiệu lực: ' + ', '.join(hong)
            elif any(ph['buoc'].get(d, {}).get('luc', 0) > g['luc'] for d in pt[b['id']]):
                ly_do = 'bước nền được làm lại sau bước này: ' + ', '.join(
                    d for d in pt[b['id']] if ph['buoc'].get(d, {}).get('luc', 0) > g['luc'])
        if not ly_do and chay_lenh and b.get('kiem_lai'):
            loi = chay_kiem(b, P, la, g.get('ghi', ''))
            if loi:
                ly_do = loi[0]
        tt[b['id']] = f'expired: {ly_do}' if ly_do else 'dat'
    return tt


def huong_dan(b, P, la):
    s = [f"  Bước {b['id']}: {b['ten']}"]
    if b.get('doc'):
        s.append('  Đọc trọn trước khi làm: ' + ' · '.join(thay(x, P, la) for x in b['doc']))
    if b.get('lenh'):
        s.append('  Lệnh: ' + thay(b['lenh'], P, la))
    if b.get('bang_chung'):
        s.append('  Bằng chứng phải có: ' + ', '.join(b['bang_chung']))
    if b.get('kiem'):
        s.append('  Lệnh kiểm phải đạt: ' + ' ; '.join(thay(x, P, la) for x in b['kiem']))
    if b.get('mat'):
        s.append('  Cần mắt xem: ' + b['mat'] + ' → đánh dấu bằng --seen "đã xem gì, thấy gì"')
    if b.get('ghi'):
        s.append('  Cần ghi: ' + b['ghi'] + ' → đánh dấu bằng --note "…"')
    if b.get('bo_duoc'):
        s.append('  Được bỏ khi: ' + b['bo_duoc'] + ' → work-ticket.py skip … --reason "…"')
    s.append(f'  Xong thì: python3 -I {REPO}/automation/work-ticket/work-ticket.py done "{P}" {b["id"]}')
    return '\n'.join(s)


def bang(P, ph, la):
    tt = danh_gia(P, ph, la)
    ky = {'dat': '✓', 'bo': '–', 'chua': '·'}
    dong = [f"# Phiếu việc · lá {la['la']} · {la['ten']}", '',
            f"Quy trình: `{la.get('quy_trinh', '')}` · mở lúc {time.strftime('%d/%m/%Y %H:%M', time.localtime(ph['mo_luc']))}"
            f" · bộ não {ph.get('commit', '')}", '', '| # | Bước | Trạng thái | Ghi chú |', '|---|---|---|---|']
    for i, b in enumerate(la['buoc'], 1):
        t = tt[b['id']]; g = ph['buoc'].get(b['id'], {})
        note = g.get('ly_do') or g.get('mat') or g.get('ghi') or ''
        dong.append(f"| {i} | {b['id']} · {b['ten']} | {ky.get(t, '✗')} {t if t.startswith('expired') else ''} | {note[:120]} |")
    return '\n'.join(dong) + '\n'


def buoc_tiep(tt, la):
    for b in la['buoc']:
        if tt[b['id']] not in ('dat', 'bo'):
            return b
    return None


def so_mo():
    SO.mkdir(parents=True, exist_ok=True)
    return SO / 'open-list.jsonl'


# ---------- lệnh ----------
def lenh_mo(la_ten, P, moi, doi_la=None):
    la_ten = LA_CU.get(la_ten, la_ten)
    la = doc_la(la_ten)
    P.mkdir(parents=True, exist_ok=True)
    f = P / TEN_PHIEU
    cu = json.loads(f.read_text(encoding='utf-8')) if f.exists() else None
    if cu:
        cu['la'] = LA_CU.get(cu['la'], cu['la'])
    if cu and cu['la'] != la_ten and len((doi_la or '').strip()) < 15:
        # lá do lệnh tạo dự án mở là lá của việc; đổi sang lá khác (thường ít bước hơn) phải có lý do, ghi vào phiếu và báo cáo
        thoat(f'⛔ {P} đã có phiếu lá {cu["la"]} (lá của việc). Không đổi sang lá {la_ten}; nếu thật sự sai lá thì thêm '
              f'--fresh --change-leaf "lý do cụ thể" (lý do được ghi vào phiếu).')
    if cu and not moi:
        ph = cu
        print(f'Phiếu lá {la_ten} đã mở từ trước, tiếp tục.')
    else:
        ph = {'la': la_ten, 'mo_luc': time.time(), 'commit': commit(), 'buoc': {},
              **({'doi_la': {'tu': cu['la'], 'ly_do': doi_la.strip()}} if cu and cu['la'] != la_ten else {})}
        ghi_phieu(P, ph)
        try:
            with open(so_mo(), 'a', encoding='utf-8') as x:
                x.write(json.dumps({'P': str(P), 'la': la_ten, 'luc': ph['mo_luc']}, ensure_ascii=False) + '\n')
        except OSError as e:   # sổ máy không ghi được (AI chạy trong hộp cát): phiếu vẫn mở, chỉ mất lời nhắc đầu lượt
            print(f'⚠ không ghi được sổ phiếu đang mở {SO} ({e}); phiếu vẫn ở {f}')
        print(f"Đã mở phiếu lá {la_ten} ({la['ten']}) · {len(la['buoc'])} bước · {P / TEN_PHIEU}")
    if la.get('nhac'):
        print('Luật của lá: ' + la['nhac'])
    lenh_tiep(P)


def lenh_tiep(P):
    ph = doc_phieu(P); la = doc_la(ph['la'])
    tt = danh_gia(P, ph, la)
    b = buoc_tiep(tt, la)
    if not b:
        print('Mọi bước đã xong. Chạy: work-ticket.py check "%s"' % P); return
    i = [x['id'] for x in la['buoc']].index(b['id']) + 1
    print(f'Bước kế tiếp {i}/{len(la["buoc"])}' + (f' (làm lại: {tt[b["id"]].split(': ', 1)[-1]})' if tt[b['id']].startswith('expired') else ''))
    print(huong_dan(b, P, la))


def lenh_xong(P, bid, mat, ghi):
    ph = doc_phieu(P); la = doc_la(ph['la'])
    b = next((x for x in la['buoc'] if x['id'] == bid), None) or thoat(
        f'⛔ lá {ph["la"]} không có bước "{bid}". Các bước: ' + ', '.join(x['id'] for x in la['buoc']), 2)
    tt = danh_gia(P, ph, la)
    for d in phu_thuoc(la)[bid]:
        if tt[d] not in ('dat', 'bo'):
            thoat(f'⛔ chưa làm được "{bid}": bước nền "{d}" {tt[d]}. Làm theo thứ tự:\n' +
                  huong_dan(next(x for x in la['buoc'] if x['id'] == d), P, la))
    loi = []
    if b.get('mat') and len((mat or '').strip()) < 20:
        loi.append(f'bước cần mắt xem ({b["mat"]}): ghi --seen "đã xem gì, ở mốc nào, thấy gì" (ít nhất 20 ký tự)')
    if b.get('ghi') and len((ghi or '').strip()) < b.get('ghi_min', 10):
        loi.append(f'bước cần ghi ({b["ghi"]}): thêm --note "…"')
    if b.get('sau_dat') and not (P / 'checks/ticket-passed.json').exists():
        loi.append(f'bước "{bid}" chỉ làm sau khi phiếu đạt: chạy work-ticket.py check "{P}" trước')
    if not loi:
        loi += chay_kiem(b, P, la, ghi)          # lệnh kiểm chạy trước: có lệnh kiểm tự ghi bằng chứng (check-source.py)
    vt, thieu = bang_chung(b, P, la)
    if thieu:
        loi.append('thiếu bằng chứng: ' + ', '.join(thieu))
    if loi:
        thoat(f'⛔ bước "{bid}" chưa đạt:\n  - ' + '\n  - '.join(loi) + '\n' + huong_dan(b, P, la))
    ph['buoc'][bid] = {'trang_thai': 'dat', 'luc': time.time(), 'van_tay': vt,
                       **({'mat': mat.strip()} if mat else {}), **({'ghi': ghi.strip()} if ghi else {})}
    # bước sau bước này đã đánh dấu trước đó: tự hết hiệu lực qua so mốc thời gian (danh_gia)
    ghi_phieu(P, ph)
    print(f'✓ {bid} · {b["ten"]}')
    lenh_tiep(P)


def lenh_bo(P, bid, ly_do):
    ph = doc_phieu(P); la = doc_la(ph['la'])
    b = next((x for x in la['buoc'] if x['id'] == bid), None) or thoat(f'⛔ không có bước "{bid}"', 2)
    if not b.get('bo_duoc'):
        thoat(f'⛔ bước "{bid}" là bắt buộc, không được bỏ. Làm theo:\n' + huong_dan(b, P, la))
    if len((ly_do or '').strip()) < 15:
        thoat(f'⛔ bỏ bước "{bid}" phải có --reason cụ thể (được bỏ khi: {b["bo_duoc"]})')
    ph['buoc'][bid] = {'trang_thai': 'bo', 'luc': time.time(), 'ly_do': ly_do.strip()}
    ghi_phieu(P, ph)
    print(f'– đã bỏ {bid}: {ly_do.strip()}')
    lenh_tiep(P)


def lenh_kiem(P):
    ph = doc_phieu(P); la = doc_la(ph['la'])
    tt = danh_gia(P, ph, la, chay_lenh=True)
    hong = [(b, tt[b['id']]) for b in la['buoc'] if tt[b['id']] not in ('dat', 'bo') and not b.get('sau_dat')]
    con = [b for b in la['buoc'] if b.get('sau_dat') and tt[b['id']] not in ('dat', 'bo')]
    (P / 'checks/work-ticket.md').write_text(bang(P, ph, la), encoding='utf-8')
    if hong:
        print(f'⛔ Phiếu lá {la["la"]} CHƯA ĐẠT: {len(hong)}/{len(la["buoc"])} bước chưa xong hoặc hết hiệu lực')
        for b, t in hong:
            print(f'  ✗ {b["id"]} · {b["ten"]} · {t}')
        print('Không được giao, không được báo xong. Làm tiếp:')
        print(huong_dan(hong[0][0], P, la))
        sys.exit(1)
    dau_ra = {}
    for mau in la.get('dau_ra', []):
        hop = sorted(f for f in glob.glob(str(P / thay(mau, P, la)), recursive=True) if os.path.isfile(f))
        if not hop:
            thoat(f'⛔ phiếu đủ bước nhưng không thấy đầu ra "{mau}"')
        for f in hop:
            dau_ra[os.path.relpath(f, P)] = sha_day_du(f)
    ban = {'la': la['la'], 'P': str(P), 'luc': time.time(), 'commit': commit(), 'dau_ra': dau_ra}
    (P / 'checks/ticket-passed.json').write_text(json.dumps(ban, ensure_ascii=False, indent=1), encoding='utf-8')
    try:
        SO.mkdir(parents=True, exist_ok=True)
        with open(SO / 'dat.jsonl', 'a', encoding='utf-8') as x:
            for ten, h in dau_ra.items():
                x.write(json.dumps({'sha256': h, 'file': ten, 'P': str(P), 'la': la['la'], 'luc': ban['luc'],
                                    'la_thu': LA_DIR != LA_GOC}, ensure_ascii=False) + '\n')
    except OSError as e:
        thoat(f'⛔ không ghi được sổ đạt {SO} ({e}): chạy lại work-ticket.py check ngoài hộp cát (quyền ghi thư mục nhà)')
    print(f'✓ Phiếu lá {la["la"]} ĐẠT: {len(la["buoc"])} bước đủ bằng chứng · {len(dau_ra)} đầu ra đã ghi vào sổ đạt')
    if con:
        print('  Còn bước sau khi đạt (chưa được báo xong khi chưa làm): ' + ', '.join(b['id'] for b in con))
        print(huong_dan(con[0], P, la))
    if any(b.get('mat') for b in la['buoc']):
        print('  Phần đẹp, đúng ý: đã có ghi chú mắt xem ở các bước "mat"; báo cáo giao nêu lại các mốc đã xem.')


VIDEO = ('.mp4', '.mov', '.m4v', '.mkv', '.webm', '.avi')


def lenh_giao_kiem(D):
    """Mỗi video trong nơi giao phải (1) có vân tay trong sổ đạt, kiểm bằng lá thật, và (2) phiếu của dự án làm ra nó VẪN đạt
    lúc giao (sửa scenes.js, phụ đề sau khi đạt mà không làm lại thì chặn). Bản xem nhẹ preview-X chỉ được khi bản dài X qua cổng."""
    if not D.is_dir():
        thoat(f'⛔ không có thư mục giao {D}')
    so, ghi_so = SO / 'dat.jsonl', {}
    if so.exists():
        for l in so.read_text(encoding='utf-8').splitlines():
            try:
                d = json.loads(l)
            except Exception:
                continue
            if not d.get('la_thu') or LA_DIR != LA_GOC:   # bài kiểm: sổ riêng, nhận bản ghi lá thử
                ghi_so[d['sha256']] = d   # bản ghi mới nhất của vân tay đó
    video = [f for f in sorted(D.rglob('*')) if f.suffix.lower() in VIDEO and f.is_file() and f.name != '.DS_Store']
    if not video:
        print(f'(không có video trong {D}; cổng giao chỉ kiểm video)'); return
    lot, dat_ten, phieu_cache = [], set(), {}
    for f in video:
        if f.name.startswith('preview-'):
            continue
        d = ghi_so.get(sha_day_du(f))
        if not d:
            lot.append((f, 'chưa qua phiếu đạt, hoặc file đã đổi sau khi kiểm')); continue
        P = Path(d['P'])
        if P not in phieu_cache:
            try:
                ph = json.loads((P / TEN_PHIEU).read_text(encoding='utf-8')); la = doc_la(ph['la'])
                tt = danh_gia(P, ph, la)
                phieu_cache[P] = [b['id'] for b in la['buoc'] if not b.get('sau_dat') and tt[b['id']] not in ('dat', 'bo')]
            except (OSError, ValueError, SystemExit):
                phieu_cache[P] = None
        hong = phieu_cache[P]
        if hong is None:
            lot.append((f, f'không đọc được phiếu của dự án {P}'))
        elif hong:
            lot.append((f, f'phiếu của {P} đã có bước hết hiệu lực sau khi đạt: {", ".join(hong[:4])} (làm lại rồi xuất lại)'))
        else:
            dat_ten.add(f.stem)
    for f in video:   # bản xem nhẹ: cho qua khi bản dài cùng tên đã qua cổng
        if f.name.startswith('preview-') and f.stem[len('preview-'):] not in dat_ten:
            lot.append((f, 'bản xem nhẹ mà bản dài cùng tên chưa qua cổng'))
    if lot:
        print('⛔ CỔNG GIAO: video chưa được giao:')
        for f, ly_do in lot:
            print(f'  ✗ {f.relative_to(D)}: {ly_do}')
        print('Làm đủ phiếu của dự án dựng ra file rồi chạy work-ticket.py check <dự án>; chép đúng file đầu ra đã kiểm vào '
              'thư mục giao (không xuất lại, không sửa sau khi kiểm).')
        sys.exit(1)
    print(f'✓ Cổng giao: {len(video)} video đều là đầu ra của phiếu đạt')


def lenh_dang_mo():
    f = so_mo()
    if not f.exists():
        return
    thay_ = {}
    for l in f.read_text(encoding='utf-8').splitlines():
        try:
            d = json.loads(l)
        except Exception:
            continue
        if time.time() - d['luc'] < 3 * 86400:
            thay_[d['P']] = d
    for P, d in thay_.items():
        p = Path(P)
        if not (p / TEN_PHIEU).exists():
            continue
        try:
            ph = json.loads((p / TEN_PHIEU).read_text(encoding='utf-8')); la = doc_la(ph['la'])
            b = buoc_tiep(danh_gia(p, ph, la), la)
        except SystemExit:
            continue
        if b:
            print(f'- {P} · lá {d["la"]} · bước kế tiếp: {b["id"]} ({b["ten"]})')


LENH_CU = {'mo': 'open', 'tiep': 'next', 'xong': 'done', 'bo': 'skip', 'kiem': 'check',      # tên lệnh trước lá A11  # keep-old-name
           'trang-thai': 'status', 'giao-kiem': 'delivery-check', 'dang-mo': 'open-list'}   # keep-old-name
CO_CU = {'moi': 'fresh', 'mat': 'seen', 'ghi': 'note', 'ly-do': 'reason', 'doi-la': 'change-leaf'}  # keep-old-name


LENH_CU = {'mo': 'open', 'tiep': 'next', 'xong': 'done', 'bo': 'skip', 'kiem': 'check',      # tên lệnh trước lá A11  # keep-old-name
           'trang-thai': 'status', 'giao-kiem': 'delivery-check', 'dang-mo': 'open-list'}   # keep-old-name
CO_CU = {'moi': 'fresh', 'mat': 'seen', 'ghi': 'note', 'ly-do': 'reason', 'doi-la': 'change-leaf'}  # keep-old-name


def main(a):
    if len(a) < 1:
        thoat(__doc__, 2)
    lenh = LENH_CU.get(a[0], a[0])
    opt = {}
    pos = []
    i = 1
    while i < len(a):
        if a[i].startswith('--'):
            k = CO_CU.get(a[i][2:], a[i][2:])
            if k == 'fresh':
                opt[k] = True; i += 1; continue
            opt[k] = a[i + 1] if i + 1 < len(a) else ''; i += 2
        else:
            pos.append(a[i]); i += 1
    P = lambda k: Path(os.path.expanduser(pos[k])).resolve()
    try:
        if lenh == 'open' and len(pos) == 2:
            lenh_mo(pos[0], P(1), opt.get('fresh', False), opt.get('change-leaf'))
        elif lenh == 'next' and len(pos) == 1:
            lenh_tiep(P(0))
        elif lenh == 'done' and len(pos) == 2:
            lenh_xong(P(0), pos[1], opt.get('seen'), opt.get('note'))
        elif lenh == 'skip' and len(pos) == 2:
            lenh_bo(P(0), pos[1], opt.get('reason'))
        elif lenh == 'check' and len(pos) == 1:
            lenh_kiem(P(0))
        elif lenh == 'status' and len(pos) == 1:
            ph = doc_phieu(P(0)); print(bang(P(0), ph, doc_la(ph['la'])))
        elif lenh == 'delivery-check' and len(pos) == 1:
            lenh_giao_kiem(P(0))
        elif lenh == 'open-list':
            lenh_dang_mo()
        else:
            thoat(__doc__, 2)
    except IndexError:
        thoat(__doc__, 2)


if __name__ == '__main__':
    main(sys.argv[1:])
