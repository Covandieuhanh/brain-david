#!/usr/bin/env python3
"""Đo chất lượng bot Sổ nhớ trong N ngày qua (mặc định 7) — năm số cho tin "Nhìn lại tuần" (hình mẫu IAAP: đo kết quả, 28/11/2026).

1. số tin David nhắn · 2. số tin gặp lỗi Claude (hết hạn mức, lỗi máy chủ) và số còn sót chưa xử lý bù
3. số lần ghi sổ bị từ chối quyền · 4. độ trễ trả lời (trung vị, 90%) · 5. số việc quá hạn trong task-list.md

Dùng: measure-bot.py [--days 7]
"""
import glob, json, os, re, statistics, subprocess, sys, time
from datetime import date, datetime

SESSION_DIRECTORY = os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", os.path.expanduser("~/Documents/2-personal/notebook-bot"))   # thư mục phiên Claude của bot: đường dẫn bot đổi ký tự lạ thành "-"
TASK_LIST_FILE = os.path.expanduser("~/Documents/2-personal/notebook-bot/task-list.md")


def main():
    arguments = sys.argv[1:]
    days = float(arguments[arguments.index("--days") + 1]) if "--days" in arguments else 7
    cutoff = time.time() - days * 86400
    messages = claude_errors = permission_refusals = 0
    delays = []
    for file_path in glob.glob(os.path.join(SESSION_DIRECTORY, "*.jsonl")):
        if os.path.getmtime(file_path) < cutoff:
            continue
        records = []
        for line in open(file_path, encoding="utf-8", errors="ignore"):
            try:
                records.append(json.loads(line))
            except ValueError:
                pass
        for index, record in enumerate(records):
            timestamp = record.get("timestamp", "")
            if not timestamp or datetime.fromisoformat(timestamp.replace("Z", "+00:00")).timestamp() < cutoff:
                continue
            content = record.get("message", {}).get("content") if isinstance(record.get("message"), dict) else None
            text = json.dumps(content, ensure_ascii=False) if content is not None else ""
            if record.get("type") == "user" and isinstance(content, list):
                for item in content:
                    if isinstance(item, dict) and item.get("type") == "tool_result" and item.get("is_error"):
                        error_text = json.dumps(item.get("content"), ensure_ascii=False)
                        if "denied" in error_text or "don't ask mode" in error_text:
                            permission_refusals += 1
            if record.get("type") != "user" or "plugin:telegram:telegram" not in text or "<channel" not in text or "[TIN-SOT]" in text:
                continue
            messages += text.count("<channel")
            received_at = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            for item in records[index + 1:]:
                if item.get("type") != "assistant":
                    continue
                if item.get("isApiErrorMessage"):
                    claude_errors += 1
                    break
                reply_content = item.get("message", {}).get("content") or []
                if any(isinstance(part, dict) and part.get("type") == "tool_use" and "reply" in part.get("name", "") for part in reply_content):
                    delays.append((datetime.fromisoformat(item["timestamp"].replace("Z", "+00:00")) - received_at).total_seconds())
                    break
    missed = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(__file__), "missed-messages.py"), "list", "--days", str(days)],
                         capture_output=True, text=True).stdout.strip()
    missed_count = len(missed.splitlines()) if missed else 0
    today = date.today().isoformat()
    overdue = []
    try:
        for line in open(TASK_LIST_FILE, encoding="utf-8"):
            if line.startswith("- [ ]"):
                match = re.search(r"hạn (\d{4}-\d{2}-\d{2})", line)
                if match and match.group(1) < today:
                    overdue.append(match.group(1))
    except OSError:
        pass
    delay_text = f"trung vị {int(statistics.median(delays))} giây, chậm nhất 90% {int(sorted(delays)[int(len(delays) * .9)])} giây" if delays else "chưa có"
    print(f"Đo bot {int(days)} ngày: {messages} tin · {claude_errors} tin gặp lỗi Claude, còn sót {missed_count} · {permission_refusals} lần ghi bị từ chối quyền · "
          f"trả lời {delay_text} · {len(overdue)} việc quá hạn" + (f" (cũ nhất hạn {min(overdue)})" if overdue else ""))


if __name__ == "__main__":
    main()
