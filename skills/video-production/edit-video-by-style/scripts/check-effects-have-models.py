#!/usr/bin/env python3
"""Chặn hiệu ứng ngoài kho đã duyệt và giao diện ngoài bộ nhận diện chung.

  python3 -I check-effects-have-models.py <scenes.js>

Luật (asset-library/shared-identity.md mục 0): mọi hiệu ứng dùng chung một bộ nhận diện (asset-library/design-tokens.js);
học từ hình mẫu chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp. Công cụ này KHÔNG so thẩm mỹ với hình mẫu gốc, chỉ chặn:
  - hiệu ứng tự chế, không có hình mẫu (danh sách ở layout-design/archived-effects.json);
  - props.giao_dien không thuộc bộ nhận diện chung (kenh, sang-huynh-sang, sang-huynh-the);
  - cảnh chỉ hợp khung ngang (chi_khung_ngang) dùng trong video dọc (đọc width, height ở projects.js cạnh scenes.js).
Mã thoát 1 nếu có lỗi. Sửa: chọn hiệu ứng trong kho hợp nội dung, không có thì để người và phụ đề.
"""
import json, os, re, subprocess, sys

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # skills/video-production
LUU = json.load(open(os.path.join(GOC, 'layout-design', 'archived-effects.json'), encoding='utf-8'))


def doc_canh(p):
    js = open(p, encoding='utf-8').read()
    k = re.search(r'export const SCENES = (\[.*?\n\]);', js, flags=re.S).group(1)
    try:
        return json.loads(k)
    except ValueError:
        r = subprocess.run(['node', '-e', 'process.stdout.write(JSON.stringify(' + k + '))'], capture_output=True, text=True)
        return json.loads(r.stdout)


def la_khung_doc(p):
    q = os.path.join(os.path.dirname(os.path.abspath(p)), 'projects.js')
    if not os.path.exists(q):
        return False
    js = open(q, encoding='utf-8').read()
    w, h = re.search(r'width:\s*(\d+)', js), re.search(r'height:\s*(\d+)', js)
    return bool(w and h and int(h.group(1)) > int(w.group(1)))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    loi = []
    hop_le = set(LUU.get('giao_dien_hop_le', []))
    doc = la_khung_doc(sys.argv[1])
    ngang = LUU.get('chi_khung_ngang', {})
    for c in doc_canh(sys.argv[1]):
        t, p = c['type'], c.get('props', {})
        if t in LUU['loai']:
            loi.append(f"{c['id']}: loại '{t}' tự chế, không có mẫu")
        elif t == 've' and p.get('ve') in LUU['ve']:
            loi.append(f"{c['id']}: cảnh tự vẽ '{p['ve']}' không có mẫu, mã đã xoá")
        elif t == 've' and p.get('ve') == 'DuongMay' and not (p.get('ten_the') or p.get('cau')):
            loi.append(f"{c['id']}: DuongMay chỉ còn thẻ tên và câu đắt; kiểu này tự chế, mã đã xoá")
        if t == 've' and p.get('ve') == 'DuongMay' and p.get('cau'):
            quote = p['cau'].get('text', '')
            if not quote.strip() or '\n' in quote or '\r' in quote:
                loi.append(f"{c['id']}: câu đắt phải để theo nhịp chữ tự nhiên, không ép xuống dòng")
        if t == 'bocuc' and isinstance(p.get('noi_dung'), dict) and p['noi_dung'].get('type') in LUU['loai']:
            loi.append(f"{c['id']}: nội dung lồng '{p['noi_dung']['type']}' tự chế, không có mẫu")
        if t == 'bocuc' and p.get('kieu') in LUU.get('bocuc_kieu', {}):
            loi.append(f"{c['id']}: bocuc '{p['kieu']}' lưu trữ ({LUU['bocuc_kieu'][p['kieu']]})")
        if doc and t == 've' and p.get('ve') in ngang:
            loi.append(f"{c['id']}: cảnh '{p['ve']}' chỉ dùng ở khung ngang ({ngang[p['ve']]})")
        if p.get('giao_dien') and hop_le and p['giao_dien'] not in hop_le:
            loi.append(f"{c['id']}: giao_dien '{p['giao_dien']}' ngoài bộ nhận diện chung ({', '.join(sorted(hop_le))})")
    for x in loi:
        print('!  ' + x)
    print(f"Hiệu ứng ngoài kho hoặc ngoài bộ nhận diện: {len(loi)}")
    sys.exit(1 if loi else 0)


if __name__ == '__main__':
    main()
