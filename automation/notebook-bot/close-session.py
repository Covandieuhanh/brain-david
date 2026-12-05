#!/usr/bin/env python3
"""Đóng phiên Claude tự động đã làm xong, để danh sách phiên trong app Claude không dày lên (David 28/11/2026).

Phiên Remote Control biến khỏi app khi tiến trình Claude tắt (thử 28/11: thoát bằng /exit hay tắt screen đều mất).
Trước đây phiên lịch chỉ bị đóng khi cùng việc chạy lần sau (việc tuần mở cả tuần), quy tắc "phiên việc nghỉ 12 giờ"
đo bằng giờ sửa file lịch sử nên không bao giờ chạy (Remote Control ghi lại file đó liên tục).

Chỉ can thiệp vào hai loại screen do máy mở: `schedule-<việc>` (run-schedule.sh) và `task-<số>` (assign-task.sh).
Không can thiệp vào bot Sổ nhớ, canh bot, phiên David tự mở.
Đo "rảnh" bằng ~/.claude/sessions/<pid>.json: status = idle và statusUpdatedAt.

Đóng khi:
- phiên lịch: rảnh ít nhất 20 phút, David chưa nhắn gì vào phiên, và việc kiểm kết quả (check-schedule) không còn chờ;
- phiên việc Telegram: trạng thái trong assigned-tasks.md là xong / đã đóng và rảnh ít nhất 20 phút;
- mọi phiên trên: rảnh quá 12 giờ (kể cả phiên David đã nhắn vào hay đang chờ anh trả lời).

Đóng đàng hoàng (David 05/12/2026: "làm xong là đóng phiên trên claude code luôn, tránh để nhiều"): chỉ đóng khi có mạng,
gửi tín hiệu tắt để Claude tự dọn và Remote Control báo app gỡ dòng phiên, chờ tối đa 20 giây rồi mới tắt hẳn screen.
Lỗi cũ (02/12/2026): tắt screen lúc mất mạng thì app không nhận được tin, dòng "Lịch · …" nằm lại trong app.

Dùng: close-session.py [--dry-run]   (--dry-run: chỉ in việc sẽ làm, không đóng)
In mỗi phiên đã đóng một dòng: <screen><TAB><lý do>
"""
import glob, json, os, re, subprocess, sys, time

DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
STATUS_DIRECTORY = os.path.join(DATA, ".status")
PROJECT_HISTORY_DIRECTORY = os.path.expanduser("~/.claude/projects/-Users-moon-Documents-brain-david")
SHORT_IDLE_SECONDS, LONG_IDLE_SECONDS = 20 * 60, 12 * 3600


def run(*command):
    return subprocess.run(command, capture_output=True, text=True).stdout


def screen_sessions():
    """{pid screen: tên screen} của các screen schedule-* và task-*"""
    result = {}
    for match in re.finditer(r"^\s*(\d+)\.((?:schedule|task)-\S+)\s", run("screen", "-ls"), re.M):
        result[int(match.group(1))] = match.group(2)
    return result


def claude_sessions():
    """{pid cha (screen): dữ liệu phiên} từ ~/.claude/sessions/*.json của tiến trình còn sống"""
    result = {}
    for file_path in glob.glob(os.path.expanduser("~/.claude/sessions/*.json")):
        try:
            record = json.load(open(file_path))
            pid = int(record["pid"])
            os.kill(pid, 0)
        except (ValueError, KeyError, OSError):
            continue
        parent = pid  # screen -> bash -c -> claude: leo vài đời tiến trình cha, ghi cho mọi đời
        for _ in range(4):
            parent = run("ps", "-o", "ppid=", "-p", str(parent)).strip()
            if not parent.isdigit() or int(parent) <= 1:
                break
            parent = int(parent)
            result.setdefault(parent, record)
    return result


def david_typed(session_id):
    """David gõ thêm vào phiên (ngoài lời giao đầu tiên) thì giữ phiên lâu hơn."""
    file_path = os.path.join(PROJECT_HISTORY_DIRECTORY, f"{session_id}.jsonl")
    if not os.path.exists(file_path):
        return False
    count = 0
    for line in open(file_path, encoding="utf-8", errors="ignore"):
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if record.get("type") != "user" or record.get("isMeta"):
            continue
        content = record.get("message", {}).get("content")
        if isinstance(content, str) and content.strip() and not content.startswith("<"):
            count += 1
        elif isinstance(content, list) and any(isinstance(x, dict) and x.get("type") == "text" and not x.get("text", "").startswith("<") for x in content):
            count += 1
    return count > 1


def task_status(task_number):
    try:
        for line in open(os.path.join(DATA, "assigned-tasks.md"), encoding="utf-8"):
            if line.startswith(f"| {task_number} |"):
                return line.rstrip().rstrip("|").split("|")[-1].strip()
    except OSError:
        pass
    return ""


def schedule_still_waiting(task_name):
    try:
        return any(line.split("|")[1] == task_name for line in open(os.path.join(STATUS_DIRECTORY, "check-schedule")) if line.count("|") >= 3)
    except OSError:
        return False


def network_ready():
    """Có mạng tới máy chủ Claude thì app mới nhận được tin phiên đã đóng."""
    return subprocess.run(["curl", "-s", "-m", "5", "-o", "/dev/null", "https://api.anthropic.com"]).returncode == 0


def close_gracefully(screen_id, claude_pid):
    """Gửi tín hiệu tắt (SIGTERM) để Claude tự dọn và báo app gỡ phiên; chờ tối đa 20 giây, còn sống thì tắt screen.
    Gõ /exit hay Ctrl+C qua screen không tới được Claude khi screen không có ai xem (thử 05/12/2026)."""
    try:
        os.kill(int(claude_pid), 15)
    except (TypeError, ValueError, OSError):
        pass
    for _ in range(20):
        time.sleep(1)
        if screen_id not in run("screen", "-ls"):
            return
    run("screen", "-S", screen_id, "-X", "quit")


def main():
    dry_run = "--dry-run" in sys.argv
    now = time.time()
    if not dry_run and not network_ready():
        return  # mất mạng: chờ vòng sau, tránh để lại dòng phiên trong app
    sessions = claude_sessions()
    for screen_pid, screen_name in screen_sessions().items():
        record = sessions.get(screen_pid)
        if not record or record.get("status") != "idle":
            continue  # đang làm, hoặc không đọc được trạng thái: để yên
        idle = now - record.get("statusUpdatedAt", now * 1000) / 1000
        reason = ""
        if idle > LONG_IDLE_SECONDS:
            reason = f"rảnh {int(idle // 3600)} giờ"
        elif idle > SHORT_IDLE_SECONDS and screen_name.startswith("schedule-"):
            if not david_typed(record.get("sessionId", "")) and not schedule_still_waiting(screen_name[len("schedule-"):]):
                reason = f"lịch xong, rảnh {int(idle // 60)} phút"
        elif idle > SHORT_IDLE_SECONDS and screen_name.startswith("task-"):
            status = task_status(screen_name[len("task-"):])
            if status.startswith("xong") or status.startswith("đã đóng"):
                reason = f"việc {status}, rảnh {int(idle // 60)} phút"
        if not reason:
            continue
        if not dry_run:
            close_gracefully(f"{screen_pid}.{screen_name}", record.get("pid"))
        print(f"{screen_pid}.{screen_name}\t{reason}")


if __name__ == "__main__":
    main()
