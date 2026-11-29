#!/usr/bin/env python3
"""Đo chất lượng bot Sổ nhớ trong N ngày qua (mặc định 7) — năm số cho tin "Nhìn lại tuần" (hình mẫu IAAP: đo kết quả, 28/11/2026).

1. số tin David nhắn · 2. số tin gặp lỗi Claude (hết hạn mức, lỗi máy chủ) và số còn sót chưa xử lý bù
3. số lần ghi sổ bị từ chối quyền · 4. độ trễ trả lời (trung vị, 90%) · 5. số việc quá hạn trong task-list.md

Dùng: measure-bot.py [--days 7]
"""
import glob, json, os, re, statistics, subprocess, sys, time
from datetime import date, datetime

THU_MUC = os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", os.path.expanduser("~/Documents/2-personal/notebook-bot"))   # thư mục phiên Claude của bot: đường dẫn bot đổi ký tự lạ thành "-"
DSV = os.path.expanduser("~/Documents/2-personal/notebook-bot/task-list.md")


def main():
    a = sys.argv[1:]
    ngay = float(a[a.index("--days") + 1]) if "--days" in a else 7
    moc = time.time() - ngay * 86400
    tin = loi = tu_choi = 0
    tre = []
    for f in glob.glob(os.path.join(THU_MUC, "*.jsonl")):
        if os.path.getmtime(f) < moc:
            continue
        L = []
        for l in open(f, encoding="utf-8", errors="ignore"):
            try:
                L.append(json.loads(l))
            except ValueError:
                pass
        for i, d in enumerate(L):
            ts = d.get("timestamp", "")
            if not ts or datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp() < moc:
                continue
            c = d.get("message", {}).get("content") if isinstance(d.get("message"), dict) else None
            s = json.dumps(c, ensure_ascii=False) if c is not None else ""
            if d.get("type") == "user" and isinstance(c, list):
                for x in c:
                    if isinstance(x, dict) and x.get("type") == "tool_result" and x.get("is_error"):
                        t = json.dumps(x.get("content"), ensure_ascii=False)
                        if "denied" in t or "don't ask mode" in t:
                            tu_choi += 1
            if d.get("type") != "user" or "plugin:telegram:telegram" not in s or "<channel" not in s or "[TIN-SOT]" in s:
                continue
            tin += s.count("<channel")
            t0 = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            for x in L[i + 1:]:
                if x.get("type") != "assistant":
                    continue
                if x.get("isApiErrorMessage"):
                    loi += 1
                    break
                cc = x.get("message", {}).get("content") or []
                if any(isinstance(y, dict) and y.get("type") == "tool_use" and "reply" in y.get("name", "") for y in cc):
                    tre.append((datetime.fromisoformat(x["timestamp"].replace("Z", "+00:00")) - t0).total_seconds())
                    break
    sot = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(__file__), "missed-messages.py"), "liet-ke", "--days", str(ngay)],
                         capture_output=True, text=True).stdout.strip()
    con_sot = len(sot.splitlines()) if sot else 0
    hom_nay = date.today().isoformat()
    qua_han = []
    try:
        for l in open(DSV, encoding="utf-8"):
            if l.startswith("- [ ]"):
                m = re.search(r"hạn (\d{4}-\d{2}-\d{2})", l)
                if m and m.group(1) < hom_nay:
                    qua_han.append(m.group(1))
    except OSError:
        pass
    tv = f"trung vị {int(statistics.median(tre))} giây, chậm nhất 90% {int(sorted(tre)[int(len(tre) * .9)])} giây" if tre else "chưa có"
    print(f"Đo bot {int(ngay)} ngày: {tin} tin · {loi} tin gặp lỗi Claude, còn sót {con_sot} · {tu_choi} lần ghi bị từ chối quyền · "
          f"trả lời {tv} · {len(qua_han)} việc quá hạn" + (f" (cũ nhất hạn {min(qua_han)})" if qua_han else ""))


if __name__ == "__main__":
    main()
