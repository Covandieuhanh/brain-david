#!/usr/bin/env python3
"""Dò tin Telegram David nhắn bot Sổ nhớ mà bot chưa xử lý được (hết hạn mức gói Claude, lỗi API, phiên tắt giữa chừng).

Lỗi gặp 25–27/11/2026: hết hạn mức tuần, plugin Telegram vẫn nhận tin và đưa vào phiên, Claude trả lỗi
"You've hit your weekly limit"; bot-watchdog /clear rồi mở phiên mới nên tin cũ không bao giờ được làm lại
(5 tin tài chính, 1 tin thói quen, 1 yêu cầu viết quy trình bị mất).

Cách dò (đọc lịch sử phiên bot, ~/.claude/projects/<đường dẫn sổ nhớ, ký tự lạ thành "-">/*.jsonl):
- mỗi tin là một lượt user có khối <channel source="plugin:telegram:telegram" ... message_id="N" ts="...">;
- tin **sót** khi lượt assistant ngay sau nó là lỗi (isApiErrorMessage) hoặc không có lượt assistant nào sau nó
  trong file (phiên tắt) và file đã nghỉ quá 10 phút;
- tin đã được đưa lại bằng khối [TIN-SOT] (chứa "#N") mà lượt sau khối đó không lỗi thì coi là đã xử lý.

Lệnh:
  missed-messages.py liet-ke [--days 3]   in tin sót, mỗi dòng: message_id<TAB>giờ Mac<TAB>nội dung (một dòng)
  missed-messages.py khoi [--days 3]      in khối [TIN-SOT] để bot-watchdog gõ vào phiên bot (trống nếu không có)
  missed-messages.py usage-limit              in "1" nếu lượt gần nhất của bot là lỗi hạn mức / lỗi API, không thì "0"
"""
import glob, json, os, re, sys, time
from datetime import datetime, timezone

THU_MUC = os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", os.path.expanduser("~/Documents/2-personal/notebook-bot"))   # thư mục phiên Claude của bot: đường dẫn bot đổi ký tự lạ thành "-"
KENH = re.compile(r'<channel source="plugin:telegram:telegram"[^>]*message_id="(\d+)"[^>]*ts="([^"]+)"[^>]*>\n?(.*?)\n?</channel>', re.S)


def noi_dung(d):
    c = d.get("message", {}).get("content")
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in c)
    return ""


def gio_mac(ts):
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return ts


def quet(ngay):
    moc = time.time() - ngay * 86400
    tin, da_xu_ly = {}, set()
    for f in glob.glob(os.path.join(THU_MUC, "*.jsonl")):
        if os.path.getmtime(f) < moc:
            continue
        nghi = time.time() - os.path.getmtime(f) > 600
        dong = []
        for l in open(f, encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if d.get("type") in ("user", "assistant"):
                dong.append(d)
        for i, d in enumerate(dong):
            if d["type"] != "user":
                continue
            s = noi_dung(d)
            sau = next((x for x in dong[i + 1:] if x["type"] == "assistant"), None)
            loi = sau is None and nghi or (sau is not None and bool(sau.get("isApiErrorMessage")))
            chua_ro = sau is None and not nghi  # phiên đang xử lý dở
            if "[TIN-SOT]" in s:
                if sau is not None and not sau.get("isApiErrorMessage"):
                    da_xu_ly.update(re.findall(r"#(\d+)", s))
                continue
            for m in KENH.finditer(s):
                mid, ts, nd = m.group(1), m.group(2), m.group(3).strip()
                if datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp() < moc:
                    continue
                cu = tin.get(mid)
                ok = not loi and not chua_ro
                # cùng một tin có thể hiện ở nhiều file (phiên tiếp tục): một lần xử lý được là đủ
                tin[mid] = {"ts": ts, "nd": nd, "ok": ok or (cu or {}).get("ok", False)}
    return [(mid, v) for mid, v in sorted(tin.items(), key=lambda x: x[1]["ts"])
            if not v["ok"] and mid not in da_xu_ly]


def han_muc():
    fs = sorted(glob.glob(os.path.join(THU_MUC, "*.jsonl")), key=os.path.getmtime)[-3:]
    cuoi = None
    for f in fs:
        for l in open(f, encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if d.get("type") == "assistant":
                cuoi = (d.get("timestamp", ""), bool(d.get("isApiErrorMessage")))
    return "1" if cuoi and cuoi[1] else "0"


def main():
    a = sys.argv[1:] or ["liet-ke"]
    ngay = float(a[a.index("--days") + 1]) if "--days" in a else 3
    if a[0] == "usage-limit":
        print(han_muc()); return
    sot = quet(ngay)
    if a[0] == "liet-ke":
        for mid, v in sot:
            print(f"{mid}\t{gio_mac(v['ts'])}\t{' / '.join(v['nd'].splitlines())}")
    elif a[0] == "khoi" and sot:
        dong = [f"- #{mid} · {gio_mac(v['ts'])} · {' / '.join(v['nd'].splitlines())}" for mid, v in sot]
        print("[TIN-SOT] Các tin dưới đây David nhắn bot lúc Claude hết hạn mức hoặc lỗi, chưa được xử lý. "
              "Xử lý từng tin như tin thường, ghi theo giờ gốc của tin (không theo giờ bây giờ). "
              "Trước khi ghi, Grep inbox/ theo đúng giờ và nội dung: tin nào đã có thì bỏ qua. "
              "Xong trả lời David MỘT tin gộp bắt đầu bằng \"📥 Đã xử lý bù n tin anh nhắn lúc Claude hết hạn mức:\", "
              "mỗi tin một dòng (giờ · đã ghi vào đâu).\n" + "\n".join(dong))


if __name__ == "__main__":
    main()
