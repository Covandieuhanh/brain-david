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
  missed-messages.py list [--days 3]      in tin sót, mỗi dòng: message_id<TAB>giờ Mac<TAB>nội dung (một dòng)
  missed-messages.py block [--days 3]     in khối [TIN-SOT] để bot-watchdog gõ vào phiên bot (trống nếu không có)
  missed-messages.py usage-limit              in "1" nếu lượt gần nhất của bot là lỗi hạn mức / lỗi API, không thì "0"
"""
import glob, json, os, re, sys, time
from datetime import datetime, timezone

SESSION_DIRECTORY = os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", os.path.expanduser("~/Documents/2-personal/notebook-bot"))   # thư mục phiên Claude của bot: đường dẫn bot đổi ký tự lạ thành "-"
CHANNEL_PATTERN = re.compile(r'<channel source="plugin:telegram:telegram"[^>]*message_id="(\d+)"[^>]*ts="([^"]+)"[^>]*>\n?(.*?)\n?</channel>', re.S)


def message_text(record):
    content = record.get("message", {}).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in content)
    return ""


def mac_time(timestamp):
    try:
        return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return timestamp


def scan(days):
    cutoff = time.time() - days * 86400
    messages, handled = {}, set()
    for file_path in glob.glob(os.path.join(SESSION_DIRECTORY, "*.jsonl")):
        if os.path.getmtime(file_path) < cutoff:
            continue
        idle = time.time() - os.path.getmtime(file_path) > 600
        records = []
        for line in open(file_path, encoding="utf-8", errors="ignore"):
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if record.get("type") in ("user", "assistant"):
                records.append(record)
        for i, record in enumerate(records):
            if record["type"] != "user":
                continue
            text = message_text(record)
            reply = next((x for x in records[i + 1:] if x["type"] == "assistant"), None)
            failed = reply is None and idle or (reply is not None and bool(reply.get("isApiErrorMessage")))
            pending = reply is None and not idle  # phiên đang xử lý dở
            if "[TIN-SOT]" in text:
                if reply is not None and not reply.get("isApiErrorMessage"):
                    handled.update(re.findall(r"#(\d+)", text))
                continue
            for match in CHANNEL_PATTERN.finditer(text):
                message_id, timestamp, body = match.group(1), match.group(2), match.group(3).strip()
                if datetime.fromisoformat(timestamp.replace("Z", "+00:00")).timestamp() < cutoff:
                    continue
                previous = messages.get(message_id)
                ok = not failed and not pending
                # cùng một tin có thể hiện ở nhiều file (phiên tiếp tục): một lần xử lý được là đủ
                messages[message_id] = {"timestamp": timestamp, "body": body, "ok": ok or (previous or {}).get("ok", False)}
    return [(message_id, entry) for message_id, entry in sorted(messages.items(), key=lambda x: x[1]["timestamp"])
            if not entry["ok"] and message_id not in handled]


def usage_limit_status():
    files = sorted(glob.glob(os.path.join(SESSION_DIRECTORY, "*.jsonl")), key=os.path.getmtime)[-3:]
    last = None
    for file_path in files:
        for line in open(file_path, encoding="utf-8", errors="ignore"):
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if record.get("type") == "assistant":
                last = (record.get("timestamp", ""), bool(record.get("isApiErrorMessage")))
    return "1" if last and last[1] else "0"


def main():
    arguments = sys.argv[1:] or ["list"]
    days = float(arguments[arguments.index("--days") + 1]) if "--days" in arguments else 3
    if arguments[0] == "usage-limit":
        print(usage_limit_status()); return
    missed = scan(days)
    if arguments[0] == "list":
        for message_id, entry in missed:
            print(f"{message_id}\t{mac_time(entry['timestamp'])}\t{' / '.join(entry['body'].splitlines())}")
    elif arguments[0] == "block" and missed:
        records = [f"- #{message_id} · {mac_time(entry['timestamp'])} · {' / '.join(entry['body'].splitlines())}" for message_id, entry in missed]
        print("[TIN-SOT] Các tin dưới đây David nhắn bot lúc Claude hết hạn mức hoặc lỗi, chưa được xử lý. "
              "Xử lý từng tin như tin thường, ghi theo giờ gốc của tin (không theo giờ bây giờ). "
              "Trước khi ghi, Grep inbox/ theo đúng giờ và nội dung: tin nào đã có thì bỏ qua. "
              "Xong trả lời David MỘT tin gộp bắt đầu bằng \"📥 Đã xử lý bù n tin anh nhắn lúc Claude hết hạn mức:\", "
              "mỗi tin một dòng (giờ · đã ghi vào đâu).\n" + "\n".join(records))


if __name__ == "__main__":
    main()
