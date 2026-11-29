#!/usr/bin/env python3
"""Cộng tiền trong sổ finance.md bằng máy, để bot không cộng nhẩm (28/11/2026: bot cộng sai một lần, sổ lệch nhiều lần).

Dòng sổ: "- YYYY-MM-DD HH:MM · NHẬP|XUẤT|TỒN · <số>đ · nội dung". Dòng TỒN: "· tổng <số>đ" (không có "tổng" thì cộng
"tiền mặt" + "tài khoản ngân hàng"). Dòng có "không tính vào tồn" hoặc "[ngoài-tồn]" thì không cộng vào tiền tiêu, in riêng.

Dùng:
  expense-calculator.py                      tồn theo sổ = mốc TỒN gần nhất + NHẬP − XUẤT sau mốc
  expense-calculator.py --from 2026-11-22 [--to 2026-11-28]   tổng NHẬP, XUẤT trong khoảng ngày (gồm cả hai đầu)
"""
import os, re, sys

SO = os.path.expanduser("~/Documents/2-personal/notebook-bot/finance.md")
DONG = re.compile(r"^- (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) · (NHẬP|XUẤT|TỒN) · (.*)$")


def tien(s):
    m = re.search(r"(\d{1,3}(?:\.\d{3})+|\d+)\s*đ", s)
    return int(m.group(1).replace(".", "")) if m else None


def dd(n):
    return f"{n:,}".replace(",", ".") + "đ"


def doc():
    kq = []
    for l in open(SO, encoding="utf-8"):
        m = DONG.match(l.strip())
        if not m:
            continue
        ngay, gio, loai, phan = m.groups()
        ngoai = "không tính vào tồn" in phan or "[ngoài-tồn]" in phan
        if loai == "TỒN":
            mt = re.search(r"tổng (\d{1,3}(?:\.\d{3})+|\d+)\s*đ", phan)
            if mt:
                so = int(mt.group(1).replace(".", ""))
            else:
                a = re.search(r"tiền mặt (\d{1,3}(?:\.\d{3})+|\d+)\s*đ", phan)
                b = re.search(r"ngân hàng (\d{1,3}(?:\.\d{3})+|\d+)\s*đ", phan)
                so = sum(int(x.group(1).replace(".", "")) for x in (a, b) if x)
        else:
            so = tien(phan.split(" · ")[0]) or tien(phan)
        if so is not None:
            kq.append((f"{ngay} {gio}", loai, so, ngoai, phan.split(" · ", 1)[-1][:60]))
    return kq


def main():
    a = sys.argv[1:]
    dong = doc()
    if "--from" in a:
        tu = a[a.index("--from") + 1]
        den = a[a.index("--to") + 1] if "--to" in a else "9999-12-31"
        chon = [d for d in dong if tu <= d[0][:10] <= den and d[1] != "TỒN"]
        nhap = sum(d[2] for d in chon if d[1] == "NHẬP" and not d[3])
        xuat = sum(d[2] for d in chon if d[1] == "XUẤT" and not d[3])
        print(f"Từ {tu} tới {den if den[0] != '9' else 'nay'}: NHẬP {dd(nhap)} ({sum(1 for d in chon if d[1]=='NHẬP' and not d[3])} dòng) · "
              f"XUẤT {dd(xuat)} ({sum(1 for d in chon if d[1]=='XUẤT' and not d[3])} dòng) · chênh {dd(nhap - xuat)}")
        lon = sorted((d for d in chon if d[1] == "XUẤT" and not d[3]), key=lambda d: -d[2])[:3]
        if lon:
            print("Chi lớn nhất: " + "; ".join(f"{d[0][:10]} {dd(d[2])} {d[4]}" for d in lon))
    else:
        moc = [i for i, d in enumerate(dong) if d[1] == "TỒN"]
        if not moc:
            print("Sổ chưa có dòng TỒN."); return
        i = moc[-1]; m = dong[i]
        sau = dong[i + 1:]
        nhap = sum(d[2] for d in sau if d[1] == "NHẬP" and not d[3])
        xuat = sum(d[2] for d in sau if d[1] == "XUẤT" and not d[3])
        print(f"Mốc TỒN {m[0]}: {dd(m[2])} · sau mốc NHẬP {dd(nhap)}, XUẤT {dd(xuat)} · tồn theo sổ {dd(m[2] + nhap - xuat)}")
    ngoai = [d for d in dong if d[3]]
    if ngoai:
        print("Không tính vào tồn: " + "; ".join(f"{d[0][:10]} {d[1]} {dd(d[2])}" for d in ngoai[-5:]))


if __name__ == "__main__":
    main()
