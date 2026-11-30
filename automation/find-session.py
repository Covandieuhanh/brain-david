#!/usr/bin/env python3
"""Tìm lại cuộc trò chuyện cũ với Claude trên Mac này (học từ "session search" của Hermes), không gọi AI.
Tìm trong lịch sử phiên Claude Code (~/.claude/projects/*/*.jsonl): lời David và lời Claude chứa MỌI từ khoá.
In tối đa N đoạn mới nhất: ngày giờ · tên phiên · ai nói · đoạn trích quanh từ khoá.
Dùng: python3 -I find-session.py "từ khoá 1" ["từ khoá 2" …] [--count 8] [--days 60]"""
import glob, json, os, sys, time

PROJECTS_DIRECTORY = os.path.expanduser("~/.claude/projects")


def message_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(block.get("text", "") for block in content if isinstance(block, dict) and block.get("type") == "text")
    return ""


def main():
    arguments = sys.argv[1:]
    count, days = 8, 90
    if "--count" in arguments:
        i = arguments.index("--count"); count = int(arguments[i + 1]); del arguments[i:i + 2]
    if "--days" in arguments:
        i = arguments.index("--days"); days = int(arguments[i + 1]); del arguments[i:i + 2]
    keywords = [keyword.lower() for keyword in arguments if keyword.strip()]
    if not keywords:
        print(__doc__); return
    cutoff = time.time() - days * 86400
    session_files = [file for file in glob.glob(f"{PROJECTS_DIRECTORY}/*/*.jsonl") if os.path.getmtime(file) >= cutoff]
    results = []
    for file in session_files:
        title = ""
        for line in open(file, encoding="utf-8", errors="ignore"):
            if '"ai-title"' in line:
                try: title = json.loads(line).get("aiTitle") or title
                except Exception: pass
            lowered = line.lower()
            if not all(keyword in lowered for keyword in keywords):
                continue
            try:
                record = json.loads(line)
            except Exception:
                continue
            if record.get("type") not in ("user", "assistant"):
                continue
            text = message_text((record.get("message") or {}).get("content")).replace("\n", " ")
            lowered_text = text.lower()
            if not text or not all(keyword in lowered_text for keyword in keywords) or "system-reminder" in lowered_text[:300]:
                continue
            i = lowered_text.find(keywords[0])
            results.append((record.get("timestamp", "")[:16].replace("T", " "), title or os.path.basename(file)[:8],
                       "David" if record["type"] == "user" else "Claude", text[max(0, i - 150): i + 250]))
    results.sort(reverse=True)
    if not results:
        print("Không tìm thấy."); return
    for timestamp, title, speaker, excerpt in results[:count]:
        print(f"- {timestamp} UTC · {title} · {speaker}: …{excerpt}…")
    if len(results) > count:
        print(f"(còn {len(results) - count} đoạn khác; thêm từ khoá cho hẹp lại)")


if __name__ == "__main__":
    main()
