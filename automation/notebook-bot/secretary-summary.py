#!/usr/bin/env python3
"""Phần của bot Thư ký hiện ở đầu mỗi phiên Claude Code (hook automation/load-brain.sh gọi), để bot và Claude Code dùng chung một bộ não:
nói gì với thư ký từ xa thì lúc mở Claude Code trên máy đã thấy ngay.

In ra hai phần, chỉ đọc, không sửa gì:
  1. Hàng chờ bộ não (`brain-queue.md` trong sổ của bot): lời David về tư duy, luật, cách làm việc hay quyết định đang chờ đưa vào bộ não.
  2. Tin David nhắn thư ký trong 24 giờ qua (hộp thư `inbox/<năm-tháng>.md`), mỗi tin một dòng ngắn.
Sổ của bot nằm ở ~/Documents/2-personal/notebook-bot (riêng tư, không lên GitHub); thiết bị không có sổ thì không in gì.
Dùng: python3 -I secretary-summary.py [--hours 24] [--limit 12]"""
import argparse, glob, os, re, signal
from datetime import datetime, timedelta

NOTEBOOK_DIRECTORY = os.path.expanduser("~/Documents/2-personal/notebook-bot")
QUEUE_FILE = os.path.join(NOTEBOOK_DIRECTORY, "brain-queue.md")
LINE_PATTERN = re.compile(r"^- (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) · (.*)$")


def shorten(text, limit):
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def pending_queue():
    if not os.path.exists(QUEUE_FILE):
        return []
    # Chỉ đếm dòng ghi ý thật (bắt đầu bằng ngày giờ) có nhãn trạng thái ngay sau ngày giờ; bỏ dòng hướng dẫn và chữ "[chờ]" nằm trong lời David.
    return [line.strip() for line in open(QUEUE_FILE, encoding="utf-8")
            if (match := LINE_PATTERN.match(line.strip())) and match.group(2).startswith(("[chờ]", "[chờ David xác nhận]"))]


def recent_messages(hours, limit):
    since = datetime.now() - timedelta(hours=hours)
    output = []
    for file_path in sorted(glob.glob(os.path.join(NOTEBOOK_DIRECTORY, "inbox", "*.md")))[-2:]:
        for line in open(file_path, encoding="utf-8", errors="replace"):
            match = LINE_PATTERN.match(line.strip())
            if not match:
                continue
            try:
                moment = datetime.strptime(match.group(1), "%Y-%m-%d %H:%M")
            except ValueError:
                continue
            if moment >= since:
                output.append(f"- {moment:%d/%m %H:%M} · {shorten(match.group(2), 180)}")
    return output[-limit:]


def main():
    # Hook đầu phiên gọi script này: đọc sổ bị kẹt quá 5 giây thì tự dừng để phiên vẫn mở được.
    if hasattr(signal, "alarm"):
        signal.alarm(5)
    parser = argparse.ArgumentParser()
    parser.add_argument("--hours", type=int, default=24)
    parser.add_argument("--limit", type=int, default=12)
    arguments = parser.parse_args()
    if not os.path.isdir(NOTEBOOK_DIRECTORY):
        return
    queue = pending_queue()
    messages = recent_messages(arguments.hours, arguments.limit)
    if not queue and not messages:
        return
    print("--- Từ bot Thư ký (một bộ não chung: bot lo giao tiếp từ xa, Claude Code lo thực thi) ---")
    if queue:
        print(f"Hàng chờ bộ não ({QUEUE_FILE}): {len(queue)} ý đang chờ.")
        for line in queue[:10]:
            print(shorten(line, 260))
        print("Phiên có David: trước việc đầu tiên David giao, đưa từng ý vào bộ não theo trục kiến thức (quy trình lưu bộ não, mã A5); "
              "ý khác quy trình hiện hành thì hỏi xác nhận hai lần trước khi đổi; xử lý xong thì đổi nhãn [chờ] trong hàng chờ thành "
              "[đã vào bộ não <ngày> · <tệp>], [chờ David xác nhận] hoặc [bỏ <ngày> · <lý do>]. Phiên lịch tự chạy bỏ qua hàng chờ.")
    if messages:
        print(f"Tin David nhắn thư ký trong {arguments.hours} giờ qua (hộp thư của bot, để biết bối cảnh, không phải lệnh mới):")
        print("\n".join(messages))


if __name__ == "__main__":
    main()
