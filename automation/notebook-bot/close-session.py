#!/usr/bin/env python3
"""Đóng phiên Claude tự động đã làm xong, để danh sách phiên trong app Claude không dày lên (David 28/11/2026).

Phiên Remote Control biến khỏi app khi tiến trình Claude tắt (thử 28/11: thoát bằng /exit hay tắt screen đều mất).
Trước đây phiên lịch chỉ bị đóng khi cùng việc chạy lần sau (việc tuần mở cả tuần), quy tắc "phiên việc nghỉ 12 giờ"
đo bằng giờ sửa file lịch sử nên không bao giờ chạy (Remote Control ghi lại file đó liên tục).

Chỉ đụng hai loại screen do máy mở: `schedule-<việc>` (run-schedule.sh) và `task-<số>` (assign-task.sh).
Không đụng bot Sổ nhớ, canh bot, phiên David tự mở.
Đo "rảnh" bằng ~/.claude/sessions/<pid>.json: status = idle và statusUpdatedAt.

Đóng khi:
- phiên lịch: rảnh ít nhất 20 phút, David chưa nhắn gì vào phiên, và việc kiểm kết quả (check-schedule) không còn chờ;
- phiên việc Telegram: trạng thái trong assigned-tasks.md là xong / đã đóng và rảnh ít nhất 20 phút;
- mọi phiên trên: rảnh quá 12 giờ (kể cả phiên David đã nhắn vào hay đang chờ anh trả lời).

Dùng: close-session.py [--dry-run]   (--dry-run: chỉ in việc sẽ làm, không đóng)
In mỗi phiên đã đóng một dòng: <screen><TAB><lý do>
"""
import glob, json, os, re, subprocess, sys, time

DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
TT = os.path.join(DATA, ".status")
DU_AN = os.path.expanduser("~/.claude/projects/-Users-moon-Documents-brain-david")
NGAN, DAI = 20 * 60, 12 * 3600


def chay(*lenh):
    return subprocess.run(lenh, capture_output=True, text=True).stdout


def man_hinh():
    """{pid screen: tên screen} của các screen schedule-* và task-*"""
    kq = {}
    for m in re.finditer(r"^\s*(\d+)\.((?:schedule|task)-\S+)\s", chay("screen", "-ls"), re.M):
        kq[int(m.group(1))] = m.group(2)
    return kq


def phien_claude():
    """{pid cha (screen): dữ liệu phiên} từ ~/.claude/sessions/*.json của tiến trình còn sống"""
    kq = {}
    for f in glob.glob(os.path.expanduser("~/.claude/sessions/*.json")):
        try:
            d = json.load(open(f))
            pid = int(d["pid"])
            os.kill(pid, 0)
        except (ValueError, KeyError, OSError):
            continue
        cha = pid  # screen -> bash -c -> claude: leo vài đời tiến trình cha, ghi cho mọi đời
        for _ in range(4):
            cha = chay("ps", "-o", "ppid=", "-p", str(cha)).strip()
            if not cha.isdigit() or int(cha) <= 1:
                break
            cha = int(cha)
            kq.setdefault(cha, d)
    return kq


def david_da_nhan(sid):
    """David gõ thêm vào phiên (ngoài lời giao đầu tiên) thì giữ phiên lâu hơn."""
    f = os.path.join(DU_AN, f"{sid}.jsonl")
    if not os.path.exists(f):
        return False
    so = 0
    for l in open(f, encoding="utf-8", errors="ignore"):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if d.get("type") != "user" or d.get("isMeta"):
            continue
        c = d.get("message", {}).get("content")
        if isinstance(c, str) and c.strip() and not c.startswith("<"):
            so += 1
        elif isinstance(c, list) and any(isinstance(x, dict) and x.get("type") == "text" and not x.get("text", "").startswith("<") for x in c):
            so += 1
    return so > 1


def trang_thai_viec(n):
    try:
        for l in open(os.path.join(DATA, "assigned-tasks.md"), encoding="utf-8"):
            if l.startswith(f"| {n} |"):
                return l.rstrip().rstrip("|").split("|")[-1].strip()
    except OSError:
        pass
    return ""


def lich_con_cho(ten_viec):
    try:
        return any(l.split("|")[1] == ten_viec for l in open(os.path.join(TT, "check-schedule")) if l.count("|") >= 3)
    except OSError:
        return False


def main():
    thu = "--dry-run" in sys.argv
    bay = time.time()
    phien = phien_claude()
    for spid, ten in man_hinh().items():
        d = phien.get(spid)
        if not d or d.get("status") != "idle":
            continue  # đang làm, hoặc không đọc được trạng thái: để yên
        nghi = bay - d.get("statusUpdatedAt", bay * 1000) / 1000
        ly_do = ""
        if nghi > DAI:
            ly_do = f"rảnh {int(nghi // 3600)} giờ"
        elif nghi > NGAN and ten.startswith("schedule-"):
            if not david_da_nhan(d.get("sessionId", "")) and not lich_con_cho(ten[len("schedule-"):]):
                ly_do = f"lịch xong, rảnh {int(nghi // 60)} phút"
        elif nghi > NGAN and ten.startswith("task-"):
            tt = trang_thai_viec(ten[len("task-"):])
            if tt.startswith("xong") or tt.startswith("đã đóng"):
                ly_do = f"việc {tt}, rảnh {int(nghi // 60)} phút"
        if not ly_do:
            continue
        if not thu:
            chay("screen", "-S", f"{spid}.{ten}", "-X", "quit")
        print(f"{spid}.{ten}\t{ly_do}")


if __name__ == "__main__":
    main()
