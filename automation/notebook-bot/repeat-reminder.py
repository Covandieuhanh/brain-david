#!/usr/bin/env python3
"""Nhắc lặp cho bot-watchdog.sh: đọc task-reminder.md, in các lần nhắc lặp tới giờ trong 60 phút qua chưa gửi.
Dạng dòng: "- mỗi ngày 06:00 · …" · "- mỗi thứ 2, thứ 5 07:00 · …" · "- mỗi chủ nhật 18:00 · …" · "- mỗi ngày 15 09:00 · …" (hằng tháng) · "- chỉ ngày 2026-11-15 07:00 · …" (một lần, dùng cho nhắc có thẻ máy).
"hằng"/"hàng" thay "mỗi" cũng được. Dừng: "(đã dừng)" ngay sau "· ".
Nội dung bắt đầu bằng thẻ máy "[THE] …" (ví dụ [HOI-THOI-QUEN]): in trên một dòng, bot-watchdog gõ vào phiên bot thay vì gửi thẳng.
Dòng kết bằng "+ việc chưa xong": tin nhắc kèm danh sách việc "[ ]" trong task-list.md (việc không hạn cũng có), bỏ mục "Thói quen…".
In mỗi lần nhắc một dòng: "<khoá>\t<nội dung>" (xuống dòng trong nội dung thay bằng \x1f); bot-watchdog gửi xong thì ghi khoá vào .status/repeat-reminded.
Chạy bù (Mac ngủ / mất mạng thì lỡ giờ): mặc định chỉ in lần tới giờ trong 60 phút qua; "--catch-up <phút>" nới cho cả file;
dòng kết bằng " · bù <N>h" thì lần lỡ còn được in tới N giờ sau giờ hẹn (đuôi này không nằm trong khoá và nội dung).
Dùng: python3 -I repeat-reminder.py [--catch-up <phút>] <task-reminder.md> <repeat-reminded> [task-list.md]"""
import datetime, os, re, sys

LINE_PATTERN = re.compile(r"^- (?:mỗi|hằng|hàng|chỉ) (.+?) (\d{1,2}):(\d{2}) · (.+)$")
WEEKDAYS = {"2": 0, "3": 1, "4": 2, "5": 3, "6": 4, "7": 5, "hai": 0, "ba": 1, "tư": 2, "năm": 3, "sáu": 4, "bảy": 5}


def matches_day(spec, day):
    text = spec.strip().lower()
    if text in ("ngày", "sáng", "tối", "chiều", "trưa", "đêm"):
        return True
    match = re.fullmatch(r"ngày (\d{4})-(\d{2})-(\d{2})", text)
    if match:
        return day == datetime.date(*map(int, match.groups()))
    match = re.fullmatch(r"ngày (\d{1,2})", text)
    if match:
        return day.day == int(match.group(1))
    weekdays = set()
    for part in re.split(r"\s*(?:,|và)\s*", text):
        part = part.strip()
        if part in ("chủ nhật", "cn"):
            weekdays.add(6)
        elif part.startswith("thứ "):
            weekday_name = part[4:].strip()
            if weekday_name in WEEKDAYS:
                weekdays.add(WEEKDAYS[weekday_name])
            else:
                return False
        elif part:
            return False
    return day.weekday() in weekdays


ATTACH_TASKS = "+ việc chưa xong"


def unfinished_tasks(file_path, today):
    """Danh sách việc "[ ]": quá hạn trước, rồi có hạn, rồi không hạn."""
    try:
        lines = open(file_path, encoding="utf-8").read().splitlines()
    except (OSError, TypeError):
        return []
    groups = ([], [], [])
    for line in lines:
        match = re.match(r"^- \[ \] (.+)$", line.strip())
        if not match:
            continue
        parts = [x.strip() for x in match.group(1).split(" · ")]
        name = parts[0]
        if name.lower().startswith("thói quen"):
            continue  # thói quen đã có hai lần hỏi thăm riêng (07:00 và 19:00)
        deadline = next((x[4:].strip() for x in parts[1:] if x.startswith("hạn ")), "")
        date_match = re.match(r"\d{4}-\d{2}-\d{2}(?: \d{1,2}:\d{2})?", deadline)
        deadline = date_match.group() if date_match else deadline.split(" (")[0]
        if date_match and date_match.group()[:10] < f"{today:%Y-%m-%d}":
            groups[0].append(f"• {name} (quá hạn {deadline})")
        elif deadline:
            groups[1].append(f"• {name} (hạn {deadline})")
        else:
            groups[2].append(f"• {name} (chưa có hạn)")
    return groups[0] + groups[1] + groups[2]


def main():
    arguments = sys.argv[1:]
    default_catch_up = 60
    if arguments[:1] == ["--catch-up"]:
        default_catch_up, arguments = int(arguments[1]), arguments[2:]
    file_path, sent_file = arguments[0], arguments[1]
    task_file = arguments[2] if len(arguments) > 2 else os.path.join(os.path.dirname(file_path), "task-list.md")
    try:
        lines = open(file_path, encoding="utf-8").read().splitlines()
    except OSError:
        return
    try:
        sent = set(open(sent_file, encoding="utf-8").read().splitlines())
    except OSError:
        sent = set()
    now = datetime.datetime.now().replace(second=0, microsecond=0)
    for line in lines:
        match = LINE_PATTERN.match(line.strip())
        if not match or match.group(4).startswith("(đã "):
            continue
        spec, hour, minute, content = match.group(1), int(match.group(2)), int(match.group(3)), match.group(4)
        catch_up = default_catch_up
        catch_up_match = re.search(r"\s*·\s*bù (\d+)\s*h$", content)
        if catch_up_match:
            catch_up, content = int(catch_up_match.group(1)) * 60, content[: catch_up_match.start()]
        for days_back in range(catch_up // 1440 + 2):  # hôm nay và các ngày trước còn trong hạn bù
            day = now.date() - datetime.timedelta(days=days_back)
            moment = datetime.datetime.combine(day, datetime.time(hour % 24, minute % 60))
            if not (now - datetime.timedelta(minutes=catch_up) <= moment <= now) or not matches_day(spec, day):
                continue
            key = f"{moment:%Y-%m-%d %H:%M} | {content}"
            if key not in sent:
                message = content
                if content.endswith(ATTACH_TASKS):
                    tasks = unfinished_tasks(task_file, now.date())
                    message = content[: -len(ATTACH_TASKS)].rstrip(" ·.") + "\n\n" + (
                        "Việc chưa xong:\n" + "\n".join(tasks) if tasks else "Không còn việc nào chưa xong.")
                if message.startswith("["):  # thẻ máy: bot-watchdog gõ vào phiên bot, phải nằm trên một dòng
                    message = re.sub(r"\s*\n+\s*", " / ", message)
                print(f"{key}\t{message.replace(chr(10), chr(31))}")


if __name__ == "__main__":
    main()
