#!/bin/bash
# In ra mọi việc Claude đang có trên Mac, cho bot Sổ nhớ trả lời "đang chạy gì?".
# --short: in sẵn câu trả lời tiếng Việt gọn để bot gửi nguyên văn (chỉ các phiên).
[ "$1" = "--short" ] && export COMPACT_OUTPUT=1
# Nguồn: tiến trình Claude đang sống (app Claude, terminal, việc giao qua Telegram) + tiến trình con (render, ffmpeg…)
#        + dữ liệu phiên của app Claude (tên, tóm tắt lượt cuối) + đoạn Claude viết gần nhất trong phiên.
DATA="$HOME/Documents/2-personal/notebook-bot"
python3 -I - "$DATA" <<'PY'
import json, glob, os, re, subprocess, sys, time

data = sys.argv[1]
now = time.time()
APP_SESSION_DIRECTORY = os.path.expanduser("~/Library/Application Support/Claude/claude-code-sessions")
PROJECT_HISTORY_DIRECTORY = os.path.expanduser("~/.claude/projects")

process_lines = subprocess.run(["ps", "-axo", "pid=,ppid=,etime=,command="], capture_output=True, text=True).stdout.splitlines()
processes, children = {}, {}
for line in process_lines:
    fields = line.split(None, 3)
    if len(fields) < 4: continue
    pid, parent_pid = int(fields[0]), int(fields[1]); processes[pid] = (parent_pid, fields[2], fields[3]); children.setdefault(parent_pid, []).append(pid)

def descendants(pid):
    result = []
    for child in children.get(pid, []):
        result.append(child); result += descendants(child)
    return result

def environment_of(pid):
    try:
        process_text = subprocess.run(["ps", "eww", "-p", str(pid)], capture_output=True, text=True, timeout=5).stdout
    except Exception:
        return {}
    return dict(re.findall(r"\b(CLAUDE_CODE_HOST_SESSION_ID|TELEGRAM_STATE_DIR)=(\S+)", process_text))

meta = {}
for file_path in glob.glob(os.path.join(APP_SESSION_DIRECTORY, "*", "*", "local_*.json")):
    try:
        record = json.load(open(file_path)); meta[record.get("sessionId")] = record
    except Exception:
        pass

def describe_work(command):
    if "ffmpeg" in command: return "ffmpeg (ghép/xuất video)"
    if "remotion" in command and "render" in command: return "Remotion render"
    if "chrome-headless-shell" in command: return None
    match = re.search(r"(\S+\.py)\b", command)
    if match and "Python" in command: return f"python {os.path.basename(match.group(1))}"
    if re.search(r"\bnode\b|npx", command): return "node " + " ".join(command.split()[1:3])[:60]
    return None

def latest_claude_text(cli_session_id, cwd):
    file_path = os.path.join(PROJECT_HISTORY_DIRECTORY, re.sub(r"[^A-Za-z0-9]", "-", cwd), f"{cli_session_id}.jsonl")
    try:
        lines = open(file_path, encoding="utf-8").read().splitlines()[-80:]; age_seconds = now - os.path.getmtime(file_path)
    except Exception:
        return "", None
    for line in reversed(lines):
        try: record = json.loads(line)
        except Exception: continue
        message = record.get("message") or {}
        if record.get("type") == "assistant" and isinstance(message.get("content"), list):
            text = " ".join(item.get("text", "") for item in message["content"] if item.get("type") == "text").strip()
            if text: return " ".join(text.split())[:300], age_seconds
    return "", age_seconds

rows = []
for pid, (parent_pid, elapsed, command) in processes.items():
    if not re.search(r"(/|^)claude( |$)", command.split(" --")[0]) or "disclaimer" in command: continue
    environment = environment_of(pid)
    if "TELEGRAM_STATE_DIR" in environment: continue                    # chính bot
    if " -p" in command.split(" --remote-control")[0] and "Telegram #" not in command: continue  # phiên phụ (viết diễn giải…)
    descendant_pids = descendants(pid)
    work = [work_item for work_item in (describe_work(processes[child][2]) for child in descendant_pids) if work_item]
    projects = sorted({project_match.group(1) for child in descendant_pids for project_match in [re.search(r"/Users/[^/]+/Movies/([A-Za-z0-9._-]+)", processes[child][2])] if project_match})
    running_shells = [child for child in descendant_pids if re.search(r"zsh -c|bash -c", processes[child][2])]
    host_session_id = environment.get("CLAUDE_CODE_HOST_SESSION_ID", "")
    metadata = meta.get(host_session_id, {})
    if metadata.get("isArchived"): continue
    remote_control_match = re.search(r"--remote-control=(.+?)( --|$)", command)
    title = metadata.get("title") or (remote_control_match.group(1) if remote_control_match else (re.search(r"--name '?([^']+)", command).group(1) if "--name" in command else "phiên terminal"))
    if remote_control_match: title += " (xem trong app Claude: điện thoại, claude.ai/code)"
    cwd = metadata.get("cwd") or ""
    if not metadata:
        session_match = re.search(r"--(?:session-id|resume) (\S+)", command)
        try: cwd = os.readlink(f"/proc/{pid}/cwd")
        except Exception: cwd = os.path.expanduser("~/Documents/brain-david")
        if session_match: metadata = {"cliSessionId": session_match.group(1), "cwd": cwd}
    status_detail = (metadata.get("postTurnSummary") or {}).get("status_detail", "")
    needs_action = (metadata.get("postTurnSummary") or {}).get("needs_action", "")
    claude_text, age_seconds = latest_claude_text(metadata.get("cliSessionId", ""), cwd) if metadata else ("", None)
    last_activity = metadata.get("lastActivityAt", 0) / 1000
    if running_shells or (age_seconds is not None and age_seconds < 90):
        state = "ĐANG LÀM" + (f": {', '.join(sorted(set(work)))}" if work else (" (đang chạy lệnh)" if running_shells else " (đang nghĩ/viết)"))
        if running_shells:
            state += f" · lệnh đã chạy {processes[running_shells[0]][1]}"
    else:
        state = "chờ / nghỉ" + (f" · hoạt động cuối {time.strftime('%H:%M', time.localtime(last_activity))}" if last_activity else "")
    row = f"- {title} · {state}" + (f" · dự án {', '.join(projects)}" if projects else "")
    if status_detail: row += f"\n  Tình trạng: {status_detail}"
    if needs_action: row += f"\n  Cần anh: {needs_action}"
    if claude_text: row += f"\n  Claude vừa viết: {claude_text}"
    rows.append((0 if state.startswith("ĐANG") else 1, -last_activity, row))

COMPACT = os.environ.get("COMPACT_OUTPUT") == "1"
working = [item for item in sorted(rows) if item[0] == 0]; idle = [item for item in sorted(rows) if item[0] == 1]
if COMPACT:
    print(f"Claude trên Mac đang làm {len(working)} việc:" if working else "Hiện không có phiên Claude nào đang làm việc.")
    for i, (_, _, row) in enumerate(working, 1):
        lines = row[2:].split("\n")
        print(f"{i}. " + lines[0])
        for detail_line in lines[1:]:
            detail_line = detail_line.strip()
            if detail_line.startswith("Claude vừa viết:"): detail_line = "Vừa nói: " + detail_line[16:].strip()[:220]
            print("   " + detail_line)
    if idle:
        print("\nĐang mở nhưng nghỉ: " + "; ".join(row[2:].split(" · ")[0] for *_, row in idle))
    sys.exit(0)
print("## Các phiên Claude đang mở trên Mac")
print("\n".join(row for *_, row in sorted(rows)) or "Không có phiên nào đang mở")

screen_list = subprocess.run(["screen", "-ls"], capture_output=True, text=True).stdout
assigned_tasks = sorted(re.findall(r"\.task-(\d+)\s", screen_list), key=int)
print("\n## Việc giao qua Telegram đang chạy")
print(", ".join("#" + task_number for task_number in assigned_tasks) if assigned_tasks else "Không có")
PY
[ "$COMPACT_OUTPUT" = 1 ] && exit 0
echo; echo "## Sức khoẻ bot"
STATUS_DIRECTORY="$DATA/.status"; read -r LAST_CHECK SESSION_STATE TELEGRAM_STATE < "$STATUS_DIRECTORY/heartbeat" 2>/dev/null
echo "Kiểm lần cuối: $( [ -n "$LAST_CHECK" ] && echo "$(( ($(date +%s) - LAST_CHECK) )) giây trước · $SESSION_STATE · $TELEGRAM_STATE" || echo "chưa có")"
echo "Tự mở lại hôm nay: $(grep -c "^$(date +%F).*mở phiên bot" "$STATUS_DIRECTORY/bot-watchdog.log" 2>/dev/null) lần · cảnh báo gần nhất: $(grep "cảnh báo" "$STATUS_DIRECTORY/bot-watchdog.log" 2>/dev/null | tail -1 | cut -c1-60)"
echo; echo "## Việc dở và chờ David quyết: đọc status-report.md (bảng 'Đang làm chưa xong', mục 'Câu hỏi còn mở')"
