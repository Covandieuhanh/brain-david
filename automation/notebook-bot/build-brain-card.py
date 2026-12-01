#!/usr/bin/env python3
"""Thẻ bộ não cho bot Thư ký: gom phần ngắn nhất của bộ não để bot hiểu David là ai, đang hướng tới gì, việc nào chờ David quyết.
Không sao chép thủ công: mỗi lần chạy đọc lại đúng nguồn (david.md mục 1–2, goals.md, status-report.md mục "Ưu tiên" và "Chờ David quyết định"),
nên bộ não đổi thì thẻ đổi theo; nguồn duy nhất vẫn là bộ não.
Ghi ra ~/Documents/2-personal/notebook-bot/.status/brain-card.md (CLAUDE.md của bot nhập tệp này). Máy canh bot chạy mỗi giờ.
Chạy tay: python3 -I automation/notebook-bot/build-brain-card.py   (--print: chỉ in, không ghi)."""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
OUT = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status/brain-card.md")
LENGTH_LIMIT = 9000  # ký tự; thẻ dài hơn thì cắt bớt để bot không tốn token


def read(relative_path):
    with open(os.path.join(REPO, relative_path), encoding="utf-8") as file:
        return file.read()


def strip_front_matter(text):
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def section(text, heading, level="## "):
    """Lấy phần từ dòng tiêu đề bắt đầu bằng `heading` tới tiêu đề cùng cấp kế tiếp (không kèm tiêu đề)."""
    lines = text.splitlines()
    output, taking = [], False
    for line in lines:
        if line.startswith(level):
            if taking: break
            taking = line[len(level):].startswith(heading)
            continue
        if taking: output.append(line)
    return "\n".join(output).strip()


def main():
    david = read("knowledge-base/david.md")
    goals = strip_front_matter(read("knowledge-base/goals.md"))
    status = read("status-report.md")
    parts = [
        "# Thẻ bộ não (máy tự tạo từ bộ não, không sửa tay)",
        "Nguồn: `knowledge-base/david.md` mục 1–2, `knowledge-base/goals.md`, `status-report.md`. Cần sâu hơn thì Grep `knowledge-base/index-catalog.md` rồi đọc đúng đoạn.",
        "## David là ai\n" + section(david, "1. David là ai"),
        "## Cách David làm việc\n" + section(david, "2. Cách David làm việc"),
        "## Mục tiêu\n" + "\n".join(line for line in goals.splitlines() if line.startswith("- ")),
        "## Ưu tiên hiện tại\n" + section(status, "Ưu tiên"),
        "## Việc chờ David quyết định\n" + section(status, "Chờ David quyết định"),
    ]
    card = "\n\n".join(parts).strip() + "\n"
    if len(card) > LENGTH_LIMIT:
        card = card[:LENGTH_LIMIT].rsplit("\n", 1)[0] + "\n\n(thẻ bị cắt cho gọn; xem đủ ở `status-report.md`)\n"
    if "--print" in sys.argv:
        print(card); return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    previous = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if previous != card:
        temporary = OUT + ".temporary"
        with open(temporary, "w", encoding="utf-8") as file:
            file.write(card)
        os.replace(temporary, OUT)
        print(f"Đã cập nhật thẻ bộ não ({len(card)} ký tự)")
    else:
        print("Thẻ bộ não không đổi")


if __name__ == "__main__":
    main()
