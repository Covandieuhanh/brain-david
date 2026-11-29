#!/usr/bin/env python3
"""Thư ký Sổ nhớ trả lời David qua bot Sổ nhớ (thay công cụ reply của plugin Telegram, 28/11/2026).
Dùng: python3 -I reply.py "<tin>"          (xuống dòng: viết thật trong chuỗi, hoặc gõ \\n)
      python3 -I reply.py --file <file>    (tin dài: Write ra file trong thư mục sổ trước)
Chỉ gửi cho David (allowFrom của Sổ nhớ). Gửi được thì chạm .status/notebook-replied để bộ nhận tin biết đã trả lời.
"""
import json, os, sys, urllib.parse, urllib.request

KENH = os.path.expanduser("~/.claude/channels/so-tay")
TT = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status")


def main():
    a = sys.argv[1:]
    if not a:
        print("Dùng: reply.py \"<tin>\" | --file <file>"); sys.exit(2)
    if a[0] == "--file":
        chu = open(os.path.expanduser(a[1]), encoding="utf-8").read()
    else:
        chu = " ".join(a)
    chu = chu.replace("\\n", "\n").strip()
    if not chu:
        print("Tin trống"); sys.exit(2)
    token = ""
    for l in open(os.path.join(KENH, ".env")):
        if l.startswith("TELEGRAM_BOT_TOKEN="):
            token = l.split("=", 1)[1].strip().strip("'\"")
    chat = str(json.load(open(os.path.join(KENH, "access.json")))["allowFrom"][0])
    for i in range(0, len(chu), 3800):
        du_lieu = urllib.parse.urlencode({"chat_id": chat, "text": chu[i:i + 3800]}).encode()
        with urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=du_lieu, timeout=30) as r:
            if not json.load(r).get("ok"):
                print("Telegram từ chối tin"); sys.exit(1)
    open(os.path.join(TT, "notebook-replied"), "w").write("1")
    print("Đã gửi David.")


if __name__ == "__main__":
    main()
