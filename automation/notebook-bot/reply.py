#!/usr/bin/env python3
"""Thư ký Sổ nhớ trả lời David qua bot Sổ nhớ (thay công cụ reply của plugin Telegram, 28/11/2026).
Dùng: python3 -I reply.py "<tin>"          (xuống dòng: viết thật trong chuỗi, hoặc gõ \\n)
      python3 -I reply.py --file <file>    (tin dài: Write ra file trong thư mục sổ trước)
Chỉ gửi cho David (allowFrom của Sổ nhớ). Gửi được thì chạm .status/notebook-replied để bộ nhận tin biết đã trả lời.
"""
import json, os, sys, urllib.parse, urllib.request

CHANNEL_DIRECTORY = os.path.expanduser("~/.claude/channels/so-tay")
STATUS_DIRECTORY = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status")


def main():
    arguments = sys.argv[1:]
    if not arguments:
        print("Dùng: reply.py \"<tin>\" | --file <file>"); sys.exit(2)
    if arguments[0] == "--file":
        text = open(os.path.expanduser(arguments[1]), encoding="utf-8").read()
    else:
        text = " ".join(arguments)
    text = text.replace("\\n", "\n").strip()
    if not text:
        print("Tin trống"); sys.exit(2)
    token = ""
    for line in open(os.path.join(CHANNEL_DIRECTORY, ".env")):
        if line.startswith("TELEGRAM_BOT_TOKEN="):
            token = line.split("=", 1)[1].strip().strip("'\"")
    chat = str(json.load(open(os.path.join(CHANNEL_DIRECTORY, "access.json")))["allowFrom"][0])
    for start in range(0, len(text), 3800):
        payload = urllib.parse.urlencode({"chat_id": chat, "text": text[start:start + 3800]}).encode()
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=payload, timeout=30) as response:
            if not json.load(response).get("ok"):
                print("Telegram từ chối tin"); sys.exit(1)
    open(os.path.join(STATUS_DIRECTORY, "notebook-replied"), "w").write("1")
    print("Đã gửi David.")


if __name__ == "__main__":
    main()
