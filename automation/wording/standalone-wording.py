#!/usr/bin/env python3
"""LỜI VĂN TỰ ĐỦ NGHĨA (David 29/11/2026: "từng ý nhỏ trong đó đứng riêng thì cũng phải hiểu được vấn đề đang truyền tải").
Tìm và thay các cách gọi tắt chỉ hiểu được khi có ngữ cảnh: mã điểm duyệt (Đ1 tới Đ4), mã quy trình đứng một mình (A11, B13),
số luật của AGENTS.md (luật 5), số tầng của trục tri thức (tầng 2), số khối của tư duy gốc (khối 3), số việc của skill (Việc 1).
  python3 -I automation/wording/standalone-wording.py            kiểm tệp mới hoặc vừa sửa so với GitHub; mã thoát 1 khi còn chỗ cần sửa
  python3 -I automation/wording/standalone-wording.py --all      kiểm mọi tệp đã lưu
  python3 -I automation/wording/standalone-wording.py --all --apply   thay bằng tên đầy đủ (xem lại bằng git diff)
Mã máy đọc vẫn giữ, nhưng đứng sau tên đầy đủ trong ngoặc: "quy trình đặt tên và đổi tên (mã A11)".
Không đụng: sổ ghi lịch sử (nhật ký, lưu trữ, tài liệu tham khảo, nghiên cứu), đường dẫn, giá trị trong ngoặc kép của JSON, cột mã
của bảng, dòng có chữ keep-old-name.
"""
import os, re, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

QUY_TRINH = {
    'A1': 'quy trình đồng bộ bộ não với GitHub', 'A2': 'quy trình cài bộ não lên thiết bị mới',
    'A3': 'quy trình tự học và nhìn lại tuần', 'A4': 'quy trình nâng cấp bộ não',
    'A5': 'quy trình học, sửa và lưu thông tin vào bộ não', 'A6': 'quy trình giao kết quả cho David',
    'A7': 'quy trình làm rõ yêu cầu và trình kế hoạch bốn phần', 'A8': 'quy trình nghiên cứu hình mẫu',
    'A9': 'quy trình lập bảng giao việc', 'A10': 'quy trình phiếu việc', 'A11': 'quy trình đặt tên và đổi tên',
    'A12': 'quy trình độc lập thiết bị và AI', 'A13': 'quy trình viết lời văn tự đủ nghĩa',
    'B1': 'quy trình xử lý tài nguyên mới', 'B2': 'quy trình nhận liên kết hoặc tệp', 'B3': 'quy trình lọc nội dung',
    'B4': 'quy trình cắt và tách video theo hướng nghề', 'B5': 'quy trình dựng đoạn xem trước',
    'B6': 'quy trình dựng video tự quay', 'B7': 'quy trình dựng podcast thành video đồ hoạ', 'B8': 'quy trình cắt đoạn nổi bật',
    'B9': 'quy trình học từ video mẫu', 'B10': 'quy trình viết gói phát hành', 'B11': 'quy trình ghi nhận đã đăng',
    'B12': 'quy trình đọc số liệu sau khi đăng', 'B13': 'quy trình sửa video theo góp ý',
    'B14': 'quy trình dựng đoạn mở đầu thương hiệu', 'B15': 'quy trình dựng bản xem kho hiệu ứng',
    'B16': 'quy trình gom video theo video gốc và dọn máy',
    'C1': 'quy trình làm trang cuộn', 'C2': 'quy trình điều khiển trình duyệt',
    'E1': 'quy trình tổng hợp tin nhắn', 'E2': 'quy trình gom và đóng gói sản phẩm', 'E3': 'quy trình vận hành bot và lịch tự chạy',
}
DIEM = {'Đ1': 'điểm duyệt kế hoạch bốn phần', 'Đ2': 'điểm duyệt gửi tin, tài khoản và xoá',
        'Đ3': 'điểm duyệt thông tin về David', 'Đ4': 'điểm xác nhận hai lần khi yêu cầu khác quy trình'}
LUAT = {'1': 'luật ngôn ngữ chuẩn', '2': 'luật bốn bước làm việc', '3': 'luật video đúng nguyên văn lời David',
        '4': 'luật không tự động vào mạng xã hội và quyền riêng tư', '5': 'luật xác nhận hai lần trước khi đổi quy trình',
        '6': 'luật một GitHub công khai giữ toàn bộ bộ não'}
TANG = {'0': 'trục', '1': 'nguyên lý', '2': 'quy trình', '3': 'dữ liệu'}
KHOI = {'1': 'Bóc tách', '2': 'Hành động', '3': 'Học và thay đổi', '4': 'Nghiên cứu và phát triển'}
VIEC_HOC = {'1': 'nhìn lại tuần', '2': 'học từ hình mẫu', '3': 'học thành skill', '4': 'nâng cấp bộ não'}
VIEC_GOM = {'1': 'phân loại mỗi đêm', '2': 'đóng gói sáng thứ 6'}

SO = ('knowledge-base/root-evidence-log.md', 'knowledge-base/rename-table.md', 'knowledge-base/machine-vocabulary.md',
      'projects/standardize-names.md', 'automation/rename/migrate-tickets.py', 'automation/wording/standalone-wording.py')
THU_MUC_SO = ('/archive/', 'references/', 'research/', 'projects/upgrades/', 'projects/packaged/', 'projects/content-log/',
              'projects/continuous-learning/', 'node_modules/', '/reference-sources/')
TEP_LUAT = ('AGENTS.md', 'knowledge-base/global-instructions.md', 'knowledge-base/david.md', 'process-tree.md',
            'skills/working-standards.md', 'knowledge-base/knowledge-axis.md', 'skills/shared-operating-procedure.md')
RE_LA_MA = re.compile(r'(?<![\w/.-])(?:quy trình|lá) ([A-H]\d{1,2})\b(?!\.)')
MA_NGUON = ('.py', '.sh', '.mjs', '.js', '.swift')
DUOI = ('.md', '.json', '.py', '.sh', '.mjs', '.html', '.txt')
MA = '|'.join(sorted(QUY_TRINH, key=len, reverse=True))
RE_MA = re.compile(r'(?<![\w/.<"\'-])(?<!mã )(?:(lá|quy trình) )?(' + MA + r')(?![\w"\'-]|\.json|\.md)')
RE_LUAT = re.compile(r'(?:(`?AGENTS(?:\.md)?`?) )?(?:luật|quy tắc) ([1-6])\b(?! trạng thái)')
RE_TANG = re.compile(r'(?<!đến )tầng ([0-3])(?:\s*[–-]\s*([0-3]))?(?!\s*\(| đến|\s*[–-])')
RE_KHOI = re.compile(r'\b(khối|Khối) ([1-4])\b(?! \(| [A-ZĐ])')
RE_VIEC = re.compile(r'\bViệc ([1-4])\b(?! \(| —| [–-] )')


def la_so(p):
    return p in SO or any(t in '/' + p for t in THU_MUC_SO) or p.endswith('changelog.md')


def thay_dong(d, p):
    if 'keep-old-name' in d:
        return d
    o = re.match(r'(\s*\| (?:' + MA + r') \|)(.*)', d)   # cột mã đầu bảng: giữ ô mã, các ô sau vẫn gọi đủ tên
    if o:
        return o.group(1) + thay_dong(o.group(2), p)
    if p.endswith(MA_NGUON):   # script: chỉ sửa chú thích và chuỗi chữ, không bao giờ đụng lệnh (bài học: "pv_mo B6" bị thay thành tên dài, 29/11/2026)
        phan = re.split(r'(#.*$|//.*$|"[^"\n]*"|\'[^\'\n]*\')', d)
        return ''.join(thay_doan(x, p) if x[:1] in '#/"\'' else x for x in phan)
    mau = r'(`[^`]*`|"[^"]*")' if p.endswith('.json') else r'(`[^`]*`)'   # JSON: giữ giá trị trong ngoặc kép
    phan = re.split(mau, d)
    return ''.join(x if x[:1] in '`"' and x[-1:] == x[:1] and len(x) > 1 else thay_doan(x, p) for x in phan)


def thay_doan(d, p):
    for k, v in DIEM.items():   # "Điểm Đ1" → "Điểm duyệt …", không thành "Điểm điểm duyệt …"; không đụng đích liên kết (…Đ1…)
        d = re.sub(r'(?<![\w#/(-])(?:([Đđ])iểm )?' + k + r'(?![\w)-])',
                   lambda m: (v[0].upper() + v[1:]) if m.group(1) == 'Đ' else v, d)
    if True:
        d = RE_MA.sub(lambda m: f'{QUY_TRINH[m.group(2)]} (mã {m.group(2)})', d)
        d = re.sub(r'\((quy trình (?:(?!, mã)[^()])+) \(mã (\w+)\)', r'(\1, mã \2', d)   # "(lá A11, …)" → "(quy trình …, mã A11, …)"
    if p in TEP_LUAT or 'AGENTS' in d:   # chỉ số luật của AGENTS.md; "luật 2 của trò chơi" ở tệp khác giữ nguyên
        d = RE_LUAT.sub(lambda m: (f'{m.group(1)}, ' if m.group(1) else '') + LUAT[m.group(2)], d)
    d = RE_TANG.sub(lambda m: (f'tầng {m.group(1)} đến tầng {m.group(2)} ({", ".join(TANG[str(i)] for i in range(int(m.group(1)), int(m.group(2)) + 1))})'
                               if m.group(2) else f'tầng {m.group(1)} ({TANG[m.group(1)]})'), d)
    if 'root-thinking' in p or 'tư duy gốc' in d or 'root-thinking' in d or 'bốn khối' in d:
        d = RE_KHOI.sub(lambda m: f'{m.group(1)} {m.group(2)} ({KHOI[m.group(2)]})', d)
    bang = VIEC_GOM if ('productize' in p or 'productize' in d) else VIEC_HOC if ('continuous-learning' in p or 'continuous-learning' in d or 'restructure' in p) else None
    if bang:
        d = RE_VIEC.sub(lambda m: f'Việc {m.group(1)} ({bang[m.group(1)]})' if m.group(1) in bang else m.group(0), d)
    # "lá" (một quy trình cụ thể trong cây quy trình): gọi đủ là "quy trình"
    d = d.replace('lá ROOT', 'quy trình gốc (mã ROOT)').replace('lá MONTAGE', 'quy trình ghép nhiều video (mã MONTAGE)')
    d = d.replace('bỏ lá héo', 'cắt bỏ phần không còn dùng').replace('nhánh, rồi lá', 'nhánh, rồi quy trình cụ thể')
    d = re.sub(r'(?<![\w/<])(?<!thuốc )([Ll])á(?![\w>])', lambda m: 'Quy trình' if m.group(1) == 'L' else 'quy trình', d)
    d = re.sub(r'mã quy trình (?=một|của|trong|ở)', 'mã quy trình ', d)
    d = d.replace('điểm duyệt điểm duyệt', 'điểm duyệt').replace('Điểm duyệt điểm duyệt', 'Điểm duyệt')   # "điểm Đ1" đã có chữ "điểm"
    return d.replace('quy trình quy trình', 'quy trình').replace('Quy trình quy trình', 'Quy trình')


def tep(tat_ca):
    if tat_ca:
        ds = subprocess.run(['git', '-C', R, 'ls-files'], capture_output=True, text=True).stdout.split()
    else:
        ds = subprocess.run(['git', '-C', R, 'diff', '--name-only', 'origin/main'], capture_output=True, text=True).stdout.split()
        ds += subprocess.run(['git', '-C', R, 'ls-files', '--others', '--exclude-standard'], capture_output=True, text=True).stdout.split()
    return sorted({p for p in ds if p.endswith(DUOI) and not la_so(p) and os.path.exists(os.path.join(R, p))})


def main():
    tat_ca, lam = '--all' in sys.argv, '--apply' in sys.argv
    con, doi = [], 0
    for p in tep(tat_ca):
        f = os.path.join(R, p)
        try:
            s = open(f, encoding='utf-8').read()
        except (OSError, UnicodeDecodeError):
            continue
        dong = s.split('\n'); moi, rao = [], False
        for d in dong:   # khối mã ``` … ```: giữ nguyên
            if d.lstrip().startswith('```'):
                rao = not rao; moi.append(d); continue
            moi.append(d if rao else thay_dong(d, p))
        for i, (a, b) in enumerate(zip(dong, moi), 1):
            if a != b:
                con.append(f'{p}:{i}: {a.strip()[:110]}')
            elif 'keep-old-name' not in a:   # mã quy trình chưa có trong bảng tên: người soát đặt tên rồi thêm vào QUY_TRINH
                for m in RE_LA_MA.finditer(a):
                    if m.group(1) not in QUY_TRINH:
                        con.append(f'{p}:{i}: mã {m.group(1)} chưa có tên đầy đủ trong bảng QUY_TRINH của công cụ')
        if lam and moi != dong:
            open(f, 'w', encoding='utf-8').write('\n'.join(moi)); doi += 1
    if lam:
        print(f'Đã thay {len(con)} dòng trong {doi} tệp. Xem lại bằng git diff.')
        sys.exit(0)
    if con:
        print(f'⛔ Lời văn tự đủ nghĩa: {len(con)} dòng còn mã hoặc số cần gọi đủ tên (chạy --apply rồi đọc lại):')
        for c in con[:40]:
            print('  ' + c)
        sys.exit(1)
    print('✓ Lời văn tự đủ nghĩa: không còn mã điểm duyệt, mã quy trình, số luật, số tầng đứng một mình')


if __name__ == '__main__':
    main()
