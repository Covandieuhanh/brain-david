#!/usr/bin/env python3
# KIỂM VIDEO TRÊN MAC (David 20/11/2026: "cần sắp xếp để tôi tự kiểm tra nhanh hơn cho những lần sau").
# CHỈ ĐỌC, không xoá gì. Hai phần:
#  1. CHỜ ĐĂNG (chính — David 20/11: "tôi chỉ quan tâm đến các kết quả cuối thôi"): thư mục ready-to-post/ của mỗi tập trong ~/Movies/videos —
#     bản cuối trên Mac, đã có y hệt ở cùng đường dẫn trên Drive (videos/…) và đã lên mây chưa. Đăng xong: ready-to-post.sh done <tập>.
#  2. Dự án dựng còn trên Mac — mỗi tập ~/Movies/videos/<mã video gốc>/<ngày>-<tên> (gom theo video gốc) và vlog/<tên>:
#   dung lượng · bản render đã nằm trên Drive và đã lên mây chưa · video gốc (<mã video gốc>/source/) đã có trên Drive chưa · xoá được bao nhiêu.
# "Có trên Drive" = cùng tên hoặc cùng cỡ (đúng từng byte) trong thư mục video gốc tương ứng trên Drive (videos/<mã video gốc>/);
# "đã lên mây" = cả thư mục chứa file đó trên Drive đã tải lên xong (check-drive-upload, cùng công cụ save-to-drive.sh dùng; mã
# com.google.drivefs.item-id trên file không ổn định nên không dùng). Xoá vẫn chỉ bằng save-to-drive.sh (luật "Giữ dung lượng Mac thấp").
#   python3 automation/check-mac-videos.py         → in bảng
#   trang http://localhost:8765/mac                → cùng bảng (results-viewer.py gọi kiem())
import os, subprocess, sys

H0 = os.path.expanduser("~")
MOV = os.environ.get("KIEM_MOVIES") or os.environ.get("VIDEOS_GOC") or os.path.join(H0, "Movies/videos")   # cùng biến với storage-location.sh
DRIVE = os.environ.get("DRIVE_GOC") or os.path.join(H0, "Library/CloudStorage/GoogleDrive-covandieuhanh@gmail.com/Drive của tôi")
VID = (".mp4", ".mov", ".m4v", ".mkv")
# thư mục trung gian khi dựng: bản chép nguồn, khung tạm, bản thử — dựng lại được, không tính là "bản render"
TRUNG_GIAN = {"ready-to-post", "motion", "public", "media", "tam", "temporary", "checks", "cat", "cuts", "src", "rekhung", "node_modules", "xem-nhe", "9-luu-cu"}   # keep-old-name: dự án cũ còn tên thư mục trung gian cũ
NGUON = ("nguon", "source-video", "goc", "raw-render", "raw-export")   # tên file là bản chép nguồn / bản xuất thô


def du(p):
    t = 0
    for r, ds, fs in os.walk(p):
        for f in fs:
            try: t += os.lstat(os.path.join(r, f)).st_size
            except OSError: pass
    return t


def gb(n): return f"{n / 1e9:.1f} GB" if n >= 1e8 else f"{n / 1e6:.0f} MB"


BIN = os.path.join(H0, ".cache/edit-video-by-style/drive/check-drive-upload")
SWIFT = os.path.join(os.path.dirname(os.path.realpath(__file__)), "../skills/video-production/edit-video-by-style/scripts/check-drive-upload.swift")
_da = {}


def len_may(p):   # thư mục chứa file trên Drive không còn file nào chờ tải lên
    d = os.path.dirname(p)
    if d not in _da:
        if not os.path.exists(BIN) and os.path.exists(SWIFT):
            os.makedirs(os.path.dirname(BIN), exist_ok=True); subprocess.run(["swiftc", "-O", SWIFT, "-o", BIN], capture_output=True)
        try: _da[d] = "chua_len=0 " in subprocess.run([BIN, d], capture_output=True, text=True, timeout=60).stdout
        except (OSError, subprocess.TimeoutExpired): _da[d] = False
    return _da[d]


def chi_muc(rels):   # các file video trên Drive của một tập: {(tên), (cỡ)} → đường dẫn
    ten, co = {}, {}
    for rel in rels:
        b = os.path.join(DRIVE, rel)
        for r, _, fs in os.walk(b):
            for f in fs:
                if f.lower().endswith(VID):
                    p = os.path.join(r, f)
                    try: s = os.stat(p).st_size
                    except OSError: continue
                    ten.setdefault((f, s), p); co.setdefault(s, p)
    return ten, co


def tim(p, idx):
    s = os.stat(p).st_size
    return idx[0].get((os.path.basename(p), s)) or idx[1].get(s)


def phan_loai(tap):
    goc, render = [], []
    la_nguon = os.path.basename(tap) == "source"   # <mã video gốc>/source: mọi video trong đó là video gốc
    for r, ds, fs in os.walk(tap):
        rel = os.path.relpath(r, tap).split(os.sep)
        ds[:] = [d for d in ds if d not in TRUNG_GIAN]
        for f in fs:
            if not f.lower().endswith(VID): continue
            p = os.path.join(r, f)
            if os.path.getsize(p) < 1e6: continue
            if la_nguon or rel[0] == "source": goc.append(p)
            elif not os.path.splitext(f)[0].lower().startswith(NGUON): render.append(p)
    return goc, render


def cac_tap():   # <mã video gốc>/<ngày>-<tên>, <mã video gốc>/source, vlog/<tên>
    out = []
    for n in sorted(os.listdir(MOV)) if os.path.isdir(MOV) else []:
        p = os.path.join(MOV, n)
        if os.path.isdir(p) and not n.startswith("."):
            out += [f"{n}/{m}" for m in sorted(os.listdir(p)) if os.path.isdir(os.path.join(p, m)) and not m.startswith(".")]
    return out


def kiem():
    rows = []
    co_drive = os.path.isdir(DRIVE)
    for rel in cac_tap():
        tap = os.path.join(MOV, rel); ten = os.path.basename(rel)
        size = du(tap); goc, render = phan_loai(tap)
        idx = chi_muc([f"videos/{rel}"] + ([f"videos/{os.path.dirname(rel)}/source"] if os.path.basename(rel) != "source" else [])) if co_drive else ({}, {})   # đúng thư mục tương ứng trên Drive (và video gốc của nhóm)
        def an_toan(p):
            d = tim(p, idx); return bool(d) and len_may(d)
        r_ok = [p for p in render if an_toan(p)]; g_ok = [p for p in goc if an_toan(p)]
        thieu_r = [os.path.relpath(p, tap) for p in render if p not in r_ok]
        thieu_g = [os.path.relpath(p, tap) for p in goc if p not in g_ok]
        het = not thieu_r and not thieu_g
        rows.append({"tap": rel, "size": size, "render": len(render), "render_ok": len(r_ok), "goc": len(goc), "goc_ok": len(g_ok),
                     "thieu_render": thieu_r, "thieu_goc": thieu_g,
                     "ket_luan": ("🗑 thư mục trống — xoá tay được" if size < 1e6 and not render and not goc
                                  else "✅ an toàn — chuyển bằng save-to-drive.sh là xoá được" if het and (render or goc)
                                  else "🆕 chưa có bản render nào (đang làm?)" if not render and not goc
                                  else "❌ chưa an toàn — còn file chưa lên Drive"),
                     "xoa_duoc": size if het and (render or goc) else 0})
    return {"drive": co_drive, "rows": rows, "cho_dang": cho_dang() if co_drive else []}


def cho_dang():
    rows = []
    for t in cac_tap():
        b = os.path.join(MOV, t, "ready-to-post")
        if not os.path.isdir(b): continue
        vids, thieu = [], []
        for r, _, fs in os.walk(b):
            for f in fs:
                if f.startswith(".") or f == "posted.txt": continue
                p = os.path.join(r, f); rel = os.path.relpath(p, b); d = os.path.join(DRIVE, "videos", t, "ready-to-post", rel)
                if f.lower().endswith(VID): vids.append(rel)
                ok = os.path.isfile(d) and os.path.getsize(d) == os.path.getsize(p) and len_may(d)
                if not ok: thieu.append(rel)
        rows.append({"tap": t, "size": du(b), "video": sorted(vids), "thieu": thieu,
                     "ket_luan": "✅ có trên Mac + Drive — sẵn sàng đăng" if not thieu else "⚠️ Drive chưa đủ — chạy ready-to-post.sh send"})
    return rows


def bang(k):
    if not k["drive"]: return "⚠️ Google Drive chưa mở: không kiểm được. Mở app Google Drive rồi chạy lại."
    C = k.get("cho_dang") or []
    L = ["## Chờ đăng (ready-to-post/ trong mỗi tập ở ~/Movies/videos)", ""]
    if not C: L.append("Không có bản cuối nào chờ đăng.")
    else:
        L += ["| Tập | Video | Dung lượng | Kết luận |", "|---|---|---|---|"]
        L += [f"| {r['tap']} | {len(r['video'])} | {gb(r['size'])} | {r['ket_luan']} |" for r in C]
    L += ["", "## Dự án dựng còn trên Mac", ""]
    if not k["rows"]: return "\n".join(L + ["Không còn — Mac chỉ giữ bản cuối."])
    L += ["| Tập | Dung lượng | Bản render trên Drive | Bản gốc trên Drive | Kết luận |", "|---|---|---|---|---|"]
    for r in k["rows"]:
        L.append(f"| {r['tap']} | {gb(r['size'])} | {r['render_ok']}/{r['render']} | {r['goc_ok']}/{r['goc']} | {r['ket_luan']} |")
    tong = sum(r["xoa_duoc"] for r in k["rows"])
    L.append(f"\nXoá được ngay (chạy save-to-drive.sh): **{gb(tong)}**.")
    for r in k["rows"]:
        if r["thieu_render"] or r["thieu_goc"]:
            L.append(f"\n**{r['tap']}** còn thiếu trên Drive:")
            L += [f"- render: {x}" for x in r["thieu_render"][:8]] + [f"- gốc: {x}" for x in r["thieu_goc"][:8]]
    return "\n".join(L)


if __name__ == "__main__":
    print(bang(kiem()))
