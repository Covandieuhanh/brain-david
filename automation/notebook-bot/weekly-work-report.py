#!/usr/bin/env python3
"""Báo cáo công việc trong tuần cho phần nhìn lại tuần của thư ký (bot Sổ nhớ).

Đọc ba nguồn có sẵn trên máy, chỉ đọc, không sửa gì:
  1. Nhật ký mọi phiên của các AI (kho `~/.brain-david/work-log`, xem automation/work-log/README.md):
     mỗi phiên lấy tên phiên, lời giao đầu tiên của David và câu tóm tắt kết quả cuối cùng (wrap_up).
  2. Phiếu việc đã đạt trong tuần (`~/.local/share/work-ticket/passed.jsonl`) và phiếu còn mở (`work-ticket.py open-list`).
  3. Số lần cập nhật bộ não trên GitHub trong tuần (git log của repo).
Phiên của chính bot Sổ nhớ và phiên lịch tự chạy chỉ được đếm, không kể từng phiên.

Dùng: python3 -I weekly-work-report.py [--days 7] [--store <kho nhật ký>] [--length-limit 3000]
Chỉ dùng thư viện chuẩn của Python để chạy được trên mọi thiết bị.
"""
import argparse, glob, json, os, re, subprocess, sys, time
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
HOME = os.path.expanduser("~")
VIETNAM_TIMEZONE = timezone(timedelta(hours=7))
AI_NAME = {"claude-code": "Claude", "codex": "Codex"}
# Khoá dữ liệu đọc từ kho nhật ký (automation/work-log/record.py) và sổ phiếu việc đạt (automation/work-ticket/work-ticket.py).
# Mỗi khoá có tên tiếng Anh mới và tên cũ: đọc tên mới trước, tên cũ cho bản ghi viết trước khi đổi tên.
KEY_NAMES = {
    "session": ("session", "phien"),  # keep-old-name: khoá cũ của bản ghi đã có
    "recorded_at": ("recorded_at", "luc_ghi"),  # keep-old-name
    "source": ("source", "nguon"),  # keep-old-name
    "data": ("data", "du_lieu"),  # keep-old-name
    "application_event": ("application_event", "su_kien_ung_dung"),  # keep-old-name
    "timestamp": ("timestamp", "luc"),  # keep-old-name
    "test_leaf": ("test_leaf", "la_thu"),  # keep-old-name
    "project": ("project", "P"),  # keep-old-name
    "leaf": ("leaf", "la"),  # keep-old-name
}
NOISE = ("<local-command", "<command-", "<system-reminder", "<task-notification", "Caveat:", "[Request interrupted",
         "This session is being continued", "<side-sessions-event", "<ci-monitor-event")


def clean(text, limit):
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def field(record, name, default=None):
    """Đọc một khoá theo tên mới, không có thì đọc tên cũ."""
    for key in KEY_NAMES[name]:
        if key in record:
            return record[key]
    return default


def schedule_prefixes():
    """Đầu lời giao của các phiên lịch tự chạy, để nhận ra và chỉ đếm chúng."""
    output = []
    for file_path in glob.glob(os.path.join(REPO, "automation/schedule/assignment-prompts/*.md")):
        body = open(file_path, encoding="utf-8").read().split("---", 2)[-1].strip()
        if body:
            output.append(body[:50])
    return output


def read_sessions(store, since):
    sessions = {}
    for file_path in glob.glob(os.path.join(store, "*", "*", "*.jsonl")):
        if os.path.getmtime(file_path) < since:
            continue
        for line in open(file_path, encoding="utf-8", errors="replace"):
            try:
                record = json.loads(line)
            except ValueError:
                continue
            session_id = field(record, "session")
            if not session_id:
                continue
            try:
                timestamp = datetime.fromisoformat(field(record, "recorded_at")).timestamp()
            except (TypeError, ValueError):
                continue
            session = sessions.setdefault(session_id, {"ai": AI_NAME.get(field(record, "source"), field(record, "source") or "?"), "start": timestamp, "end": timestamp,
                                          "cwd": "", "title": "", "prompt": "", "recap": "", "prompts": 0})
            session["start"], session["end"] = min(session["start"], timestamp), max(session["end"], timestamp)
            data = field(record, "data") or {}
            event = field(data, "application_event") or {}
            if event.get("cwd") and not session["cwd"]:
                session["cwd"] = event["cwd"]
            record_type = data.get("type")
            if record_type in ("custom-title", "ai-title"):
                title = data.get("customTitle") or data.get("aiTitle") or ""
                if title and (record_type == "custom-title" or not session["title"]):
                    session["title"] = title
            elif record_type == "user" and not data.get("isSidechain"):
                content = (data.get("message") or {}).get("content")
                if isinstance(content, list):
                    content = " ".join(item.get("text", "") for item in content if isinstance(item, dict) and item.get("type") == "text")
                if isinstance(content, str) and content.strip() and not content.lstrip().startswith(NOISE):
                    session["prompts"] += 1
                    if not session["prompt"]:
                        session["prompt"] = content
            elif record_type == "assistant":
                for item in (data.get("message") or {}).get("content") or []:
                    if isinstance(item, dict) and item.get("type") == "tool_use" and str(item.get("name", "")).endswith("wrap_up"):
                        recap = (item.get("input") or {}).get("recap")
                        if recap:
                            session["recap"] = recap
    return {key: value for key, value in sessions.items() if value["end"] >= since}


def passed_tickets(since):
    file_path = os.path.join(HOME, ".local/share/work-ticket/passed.jsonl")
    seen = {}
    if os.path.exists(file_path):
        for line in open(file_path, encoding="utf-8"):
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if field(record, "timestamp", 0) >= since and not field(record, "test_leaf"):
                seen[field(record, "project")] = field(record, "leaf")
    return seen


def open_tickets():
    try:
        output = subprocess.run([sys.executable, "-I", os.path.join(REPO, "automation/work-ticket/work-ticket.py"), "open-list"],
                             capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return []
    return [line for line in output.splitlines() if line.startswith("- ")]


def commit_count(since):
    try:
        output = subprocess.run(["git", "-C", REPO, "log", "--since=@%d" % since, "--oneline"],
                             capture_output=True, text=True, timeout=30).stdout
        return len(output.splitlines())
    except Exception:
        return 0


def short_path(path):
    path = path.rstrip("/")
    parts = path.split("/")
    return "/".join(parts[-2:]) if len(parts) > 1 else path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--store", default=os.path.join(HOME, ".brain-david/work-log"))
    parser.add_argument("--length-limit", type=int, default=6000)
    parser.add_argument("--summary-length", type=int, default=160)
    options = parser.parse_args()
    now = time.time()
    since = now - options.days * 86400
    format_day = lambda timestamp: datetime.fromtimestamp(timestamp, VIETNAM_TIMEZONE).strftime("%d/%m")

    sessions = read_sessions(options.store, since) if os.path.isdir(options.store) else {}
    prefixes = schedule_prefixes()
    bot, scheduled, short, work = 0, 0, 0, []
    for session in sessions.values():
        prompt = session["prompt"].lstrip()
        if "notebook-bot" in session["cwd"] or "so-tay" in session["cwd"] or re.match(r"\[[A-Z-]+\]", prompt):  # keep-old-name: thư mục khoá bot Sổ nhớ cũ
            bot += 1
        elif prompt.startswith(("(Chạy bù", "This is an automated run", "Làm việc trong thư mục")) or any(session["prompt"].strip().startswith(prefix) for prefix in prefixes):
            scheduled += 1
        elif session["recap"] or session["prompts"] > 2:
            work.append(session)
        elif session["prompts"]:
            short += 1
    # Phiên tiếp nối cùng tên (mở lại, chạy tiếp sau khi hết ngữ cảnh) gộp thành một việc, giữ kết quả mới nhất.
    merged = {}
    for session in sorted(work, key=lambda session: session["start"]):
        key = (session["title"] or clean(session["prompt"], 60)).lower()
        existing = merged.get(key)
        if existing:
            existing["end"] = session["end"]; existing["recap"] = session["recap"] or existing["recap"]; existing["count"] += 1
        else:
            merged[key] = dict(session, count=1)
    work = sorted(merged.values(), key=lambda session: session["end"])
    by_ai = {}
    for session in work:
        by_ai[session["ai"]] = by_ai.get(session["ai"], 0) + 1

    lines = ["BÁO CÁO CÔNG VIỆC %s–%s" % (format_day(since), format_day(now))]
    if not os.path.isdir(options.store):
        lines.append("Chưa có kho nhật ký ở %s (xem automation/work-log/README.md)." % options.store)
    lines.append("Việc làm cùng David: %d (%s); phiên lịch tự chạy: %d; lượt thư ký trả lời: %d phiên; phiên hỏi nhanh: %d."
                 % (len(work), ", ".join("%s %d" % kv for kv in sorted(by_ai.items())) or "không có", scheduled, bot, short))
    passed = passed_tickets(since)
    lines.append("Phiếu việc đạt trong tuần: %d · cập nhật bộ não lên GitHub: %d lần." % (len(passed), commit_count(since)))
    lines.append("")
    lines.append("Từng việc (ngày · AI · việc → kết quả mới nhất):")
    body = []
    for session in work:
        name = clean(session["title"] or session["prompt"], 70)
        first = re.split(r"(?<=[.!?])\s", clean(session["recap"], 400))[0] if session["recap"] else ""
        result = clean(first, options.summary_length) if first else "(phiên chưa ghi câu tóm tắt kết quả)"
        day = format_day(session["start"]) if format_day(session["start"]) == format_day(session["end"]) else "%s–%s" % (format_day(session["start"]), format_day(session["end"]))
        body.append("- %s · %s · %s → %s" % (day, session["ai"], name, result))
    opened = open_tickets()
    tail = [""]
    tail.append("Phiếu việc còn mở chưa đạt: %d" % len(opened))
    for line in opened[:8]:
        match = re.match(r"- (.+?) · quy trình (\S+) · bước kế tiếp: (\S+)", line)
        tail.append("- %s (quy trình %s, đang ở bước %s)" % (short_path(match.group(1)), match.group(2), match.group(3)) if match else line[:140])

    # Giữ trong giới hạn ký tự: bớt phiên cũ nhất trước, ghi rõ đã bớt bao nhiêu.
    head_len = len("\n".join(lines + tail))
    kept = list(body)
    while kept and head_len + len("\n".join(kept)) > options.length_limit:
        kept.pop(0)
    if len(kept) < len(body):
        lines.append("(bớt %d phiên cũ nhất cho gọn; xem đủ bằng --length-limit lớn hơn)" % (len(body) - len(kept)))
    print("\n".join(lines + kept + tail))


if __name__ == "__main__":
    main()
