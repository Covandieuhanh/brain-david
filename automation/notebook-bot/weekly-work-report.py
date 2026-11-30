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
VN = timezone(timedelta(hours=7))
AI_NAME = {"claude-code": "Claude", "codex": "Codex"}
NOISE = ("<local-command", "<command-", "<system-reminder", "<task-notification", "Caveat:", "[Request interrupted",
         "This session is being continued", "<side-sessions-event", "<ci-monitor-event")


def clean(text, limit):
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def schedule_prefixes():
    """Đầu lời giao của các phiên lịch tự chạy, để nhận ra và chỉ đếm chúng."""
    out = []
    for f in glob.glob(os.path.join(REPO, "automation/schedule/assignment-prompts/*.md")):
        body = open(f, encoding="utf-8").read().split("---", 2)[-1].strip()
        if body:
            out.append(body[:50])
    return out


def read_sessions(store, since):
    sessions = {}
    for f in glob.glob(os.path.join(store, "*", "*", "*.jsonl")):
        if os.path.getmtime(f) < since:
            continue
        for line in open(f, encoding="utf-8", errors="replace"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            sid = d.get("phien")
            if not sid:
                continue
            try:
                ts = datetime.fromisoformat(d["luc_ghi"]).timestamp()
            except (KeyError, ValueError):
                continue
            s = sessions.setdefault(sid, {"ai": AI_NAME.get(d.get("nguon"), d.get("nguon") or "?"), "start": ts, "end": ts,
                                          "cwd": "", "title": "", "prompt": "", "recap": "", "prompts": 0})
            s["start"], s["end"] = min(s["start"], ts), max(s["end"], ts)
            du = d.get("du_lieu") or {}
            ev = du.get("su_kien_ung_dung") or {}
            if ev.get("cwd") and not s["cwd"]:
                s["cwd"] = ev["cwd"]
            t = du.get("type")
            if t in ("custom-title", "ai-title"):
                title = du.get("customTitle") or du.get("aiTitle") or ""
                if title and (t == "custom-title" or not s["title"]):
                    s["title"] = title
            elif t == "user" and not du.get("isSidechain"):
                c = (du.get("message") or {}).get("content")
                if isinstance(c, list):
                    c = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
                if isinstance(c, str) and c.strip() and not c.lstrip().startswith(NOISE):
                    s["prompts"] += 1
                    if not s["prompt"]:
                        s["prompt"] = c
            elif t == "assistant":
                for x in (du.get("message") or {}).get("content") or []:
                    if isinstance(x, dict) and x.get("type") == "tool_use" and str(x.get("name", "")).endswith("wrap_up"):
                        recap = (x.get("input") or {}).get("recap")
                        if recap:
                            s["recap"] = recap
    return {k: v for k, v in sessions.items() if v["end"] >= since}


def passed_tickets(since):
    f = os.path.join(HOME, ".local/share/work-ticket/passed.jsonl")
    seen = {}
    if os.path.exists(f):
        for line in open(f, encoding="utf-8"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("luc", 0) >= since and not d.get("la_thu"):
                seen[d.get("P")] = d.get("la")
    return seen


def open_tickets():
    try:
        out = subprocess.run([sys.executable, "-I", os.path.join(REPO, "automation/work-ticket/work-ticket.py"), "open-list"],
                             capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return []
    return [l for l in out.splitlines() if l.startswith("- ")]


def commit_count(since):
    try:
        out = subprocess.run(["git", "-C", REPO, "log", "--since=@%d" % since, "--oneline"],
                             capture_output=True, text=True, timeout=30).stdout
        return len(out.splitlines())
    except Exception:
        return 0


def short_path(p):
    p = p.rstrip("/")
    parts = p.split("/")
    return "/".join(parts[-2:]) if len(parts) > 1 else p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--store", default=os.path.join(HOME, ".brain-david/work-log"))
    ap.add_argument("--length-limit", type=int, default=6000)
    ap.add_argument("--summary-length", type=int, default=160)
    a = ap.parse_args()
    now = time.time()
    since = now - a.days * 86400
    fmt = lambda ts: datetime.fromtimestamp(ts, VN).strftime("%d/%m")

    sessions = read_sessions(a.store, since) if os.path.isdir(a.store) else {}
    prefixes = schedule_prefixes()
    bot, scheduled, short, work = 0, 0, 0, []
    for s in sessions.values():
        pr = s["prompt"].lstrip()
        if "notebook-bot" in s["cwd"] or "so-tay" in s["cwd"] or re.match(r"\[[A-Z-]+\]", pr):
            bot += 1
        elif pr.startswith(("(Chạy bù", "This is an automated run", "Làm việc trong thư mục")) or any(s["prompt"].strip().startswith(p) for p in prefixes):
            scheduled += 1
        elif s["recap"] or s["prompts"] > 2:
            work.append(s)
        elif s["prompts"]:
            short += 1
    # Phiên tiếp nối cùng tên (mở lại, chạy tiếp sau khi hết ngữ cảnh) gộp thành một việc, giữ kết quả mới nhất.
    merged = {}
    for s in sorted(work, key=lambda s: s["start"]):
        key = (s["title"] or clean(s["prompt"], 60)).lower()
        m = merged.get(key)
        if m:
            m["end"] = s["end"]; m["recap"] = s["recap"] or m["recap"]; m["n"] += 1
        else:
            merged[key] = dict(s, n=1)
    work = sorted(merged.values(), key=lambda s: s["end"])
    by_ai = {}
    for s in work:
        by_ai[s["ai"]] = by_ai.get(s["ai"], 0) + 1

    lines = ["BÁO CÁO CÔNG VIỆC %s–%s" % (fmt(since), fmt(now))]
    if not os.path.isdir(a.store):
        lines.append("Chưa có kho nhật ký ở %s (xem automation/work-log/README.md)." % a.store)
    lines.append("Việc làm cùng David: %d (%s); phiên lịch tự chạy: %d; lượt thư ký trả lời: %d phiên; phiên hỏi nhanh: %d."
                 % (len(work), ", ".join("%s %d" % kv for kv in sorted(by_ai.items())) or "không có", scheduled, bot, short))
    passed = passed_tickets(since)
    lines.append("Phiếu việc đạt trong tuần: %d · cập nhật bộ não lên GitHub: %d lần." % (len(passed), commit_count(since)))
    lines.append("")
    lines.append("Từng việc (ngày · AI · việc → kết quả mới nhất):")
    body = []
    for s in work:
        name = clean(s["title"] or s["prompt"], 70)
        first = re.split(r"(?<=[.!?])\s", clean(s["recap"], 400))[0] if s["recap"] else ""
        result = clean(first, a.summary_length) if first else "(phiên chưa ghi câu tóm tắt kết quả)"
        day = fmt(s["start"]) if fmt(s["start"]) == fmt(s["end"]) else "%s–%s" % (fmt(s["start"]), fmt(s["end"]))
        body.append("- %s · %s · %s → %s" % (day, s["ai"], name, result))
    opened = open_tickets()
    tail = [""]
    tail.append("Phiếu việc còn mở chưa đạt: %d" % len(opened))
    for l in opened[:8]:
        m = re.match(r"- (.+?) · quy trình (\S+) · bước kế tiếp: (\S+)", l)
        tail.append("- %s (quy trình %s, đang ở bước %s)" % (short_path(m.group(1)), m.group(2), m.group(3)) if m else l[:140])

    # Giữ trong giới hạn ký tự: bớt phiên cũ nhất trước, ghi rõ đã bớt bao nhiêu.
    head_len = len("\n".join(lines + tail))
    kept = list(body)
    while kept and head_len + len("\n".join(kept)) > a.length_limit:
        kept.pop(0)
    if len(kept) < len(body):
        lines.append("(bớt %d phiên cũ nhất cho gọn; xem đủ bằng --length-limit lớn hơn)" % (len(body) - len(kept)))
    print("\n".join(lines + kept + tail))


if __name__ == "__main__":
    main()
