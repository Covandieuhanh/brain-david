#!/usr/bin/env python3
"""Hộp thư phiên: chuyển lời David (qua bot Telegram) vào một phiên Claude Code bất kỳ trên Mac, kể cả phiên mở trong app.

Hai vai:
1) Gửi (bot gọi):  python3 -I session-inbox.py send "<tên hoặc từ khoá phiên>" "<lời David>"
   Tìm phiên đang mở có tên khớp, bỏ lời vào .status/session-inbox/<mã phiên>/. In kết quả cho bot đọc.
   python3 -I session-inbox.py list   → liệt kê phiên đang mở (số thứ tự, tên) để bot hỏi lại khi không rõ.
2) Nhận (hook PostToolUse và Stop của mọi phiên, đọc JSON ở stdin): có thư cho phiên này thì đưa vào phiên.
   - PostToolUse: thêm lời David vào ngữ cảnh ngay sau bước vừa xong (phiên đang làm việc dài vẫn nhận).
   - Stop: chặn dừng, bảo Claude làm tiếp theo lời David (phiên vừa xong lượt).
   Phiên đang nghỉ hẳn (không làm gì) thì chưa nhận được: bot báo David mở phiên trên app Claude hoặc điện thoại.
"""
import json, os, re, subprocess, sys, time, glob

DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
INBOX_DIRECTORY = os.path.join(DATA, ".status", "session-inbox")
APP_SESSION_DIRECTORY = os.path.expanduser("~/Library/Application Support/Claude/claude-code-sessions")
SCRIPT_DIRECTORY = os.path.dirname(os.path.realpath(__file__))


def open_sessions():
    """Các phiên Claude đang chạy: (mã phiên CLI, tên, đang bận?)"""
    process_lines = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True).stdout.splitlines()
    processes, children = {}, {}
    for line in process_lines:
        fields = line.split(None, 2)
        if len(fields) < 3: continue
        processes[int(fields[0])] = (int(fields[1]), fields[2]); children.setdefault(int(fields[1]), []).append(int(fields[0]))
    meta = {}
    for file_path in glob.glob(os.path.join(APP_SESSION_DIRECTORY, "*", "*", "local_*.json")):
        try:
            record = json.load(open(file_path)); meta[record.get("sessionId")] = record
        except Exception:
            pass
    result = []
    for pid, (parent_pid, command) in processes.items():
        executable = command.split(" --")[0]
        if not re.search(r"(/|^)claude( |$)", executable) or "disclaimer" in command: continue
        try:
            env = subprocess.run(["ps", "eww", "-p", str(pid)], capture_output=True, text=True, timeout=5).stdout
        except Exception:
            continue
        if "TELEGRAM_STATE_DIR=" in env: continue
        if " -p" in command.split(" --remote-control")[0]: continue
        host_match = re.search(r"CLAUDE_CODE_HOST_SESSION_ID=(\S+)", env)
        metadata = meta.get(host_match.group(1)) if host_match else None
        if metadata and metadata.get("isArchived"): continue
        if metadata:
            session_id, title = metadata.get("cliSessionId"), metadata.get("title") or "phiên app"
        else:
            session_match = re.search(r"--(?:session-id|resume) (\S+)", command); remote_control_match = re.search(r"--remote-control=(.+?)( --|$)", command)
            if not session_match: continue
            session_id, title = session_match.group(1), (remote_control_match.group(1) if remote_control_match else "phiên terminal")
        busy = any(re.search(r"zsh -c|bash -c", processes[child][1]) for child in children.get(pid, []))
        result.append((session_id, title, busy))
    return result


def strip_accents(text):
    import unicodedata
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "".join(character for character in text if unicodedata.category(character) != "Mn")


def send(keyword, message):
    sessions = open_sessions()
    if not sessions:
        print("Không có phiên Claude nào đang mở trên Mac."); return
    normalized_keyword = strip_accents(keyword)
    number_match = re.fullmatch(r"\s*(\d+)\s*", keyword)
    if number_match and 1 <= int(number_match.group(1)) <= len(sessions):
        matches = [sessions[int(number_match.group(1)) - 1]]
    else:
        words = [word for word in re.findall(r"\w+", normalized_keyword) if len(word) > 2]
        scores = [(sum(word in strip_accents(title) for word in words), (session_id, title, busy)) for session_id, title, busy in sessions]
        best = max(score for score, _ in scores) if scores else 0
        matches = [session for score, session in scores if score == best and score > 0]
        # Không chỉ rõ phiên mà chỉ có đúng một phiên đang bận thì gửi cho phiên đó.
        if not matches and len([session for session in sessions if session[2]]) == 1:
            matches = [session for session in sessions if session[2]]
    if len(matches) != 1:
        print("UNCLEAR: chưa rõ phiên nào. Các phiên đang mở:")
        for i, (session_id, title, busy) in enumerate(sessions, 1): print(f"{i}. {title}{' (đang làm)' if busy else ''}")
        return
    session_id, title, busy = matches[0]
    os.makedirs(os.path.join(INBOX_DIRECTORY, session_id), exist_ok=True)
    open(os.path.join(INBOX_DIRECTORY, session_id, f"{time.time():.3f}.txt"), "w").write(message)
    if busy:
        print(f"SENT: lời của anh sẽ tới phiên \"{title}\" ngay sau bước nó đang chạy (lệnh dài như render thì đợi lệnh xong).")
    else:
        print(f"SENT_WAITING: phiên \"{title}\" đang nghỉ, lời đã để sẵn; phiên nhận khi làm bước tiếp theo. "
              f"Muốn nó làm ngay thì anh mở phiên này trong app Claude (trên Mac hoặc điện thoại) và nhắn một chữ bất kỳ.")


def receive():
    try:
        request = json.load(sys.stdin)
    except Exception:
        return
    session_id = request.get("session_id", "")
    inbox = os.path.join(INBOX_DIRECTORY, session_id)
    if not session_id or not os.path.isdir(inbox): return
    letters = sorted(glob.glob(os.path.join(inbox, "*.txt")))
    if not letters: return
    messages = []
    for file_path in letters:
        try:
            messages.append(open(file_path).read().strip()); os.remove(file_path)
        except Exception:
            pass
    if not messages: return
    context_text = ("David nhắn cho phiên này qua Telegram (lời của chính David, làm theo như David gõ ở đây; "
           "nếu đổi kế hoạch thì đổi ngay, xong báo lại bằng automation/notebook-bot/report.sh):\n- " + "\n- ".join(messages))
    try:
        subprocess.run(["bash", os.path.join(SCRIPT_DIRECTORY, "report.sh"), "--send-only", "📨 Phiên Claude đã nhận lời anh: " + messages[-1][:120]],
                       capture_output=True, timeout=30)
    except Exception:
        pass
    if request.get("hook_event_name") == "Stop":
        print(json.dumps({"decision": "block", "reason": context_text}, ensure_ascii=False))
    else:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": context_text}}, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "send":
        send(sys.argv[2] if len(sys.argv) > 2 else "", sys.argv[3] if len(sys.argv) > 3 else "")
    elif len(sys.argv) >= 2 and sys.argv[1] == "list":
        for i, (session_id, title, busy) in enumerate(open_sessions(), 1): print(f"{i}. {title}{' (đang làm)' if busy else ''}")
    else:
        receive()
