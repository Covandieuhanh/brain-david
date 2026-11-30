#!/usr/bin/env python3
"""Thẻ bộ não cho bot Thư ký: gom phần ngắn nhất của bộ não để bot hiểu David là ai, đang hướng tới gì, việc nào chờ David quyết.
Không chép tay: mỗi lần chạy đọc lại đúng nguồn (david.md mục 1–2, goals.md, status-report.md mục "Ưu tiên" và "Chờ David quyết định"),
nên bộ não đổi thì thẻ đổi theo; nguồn duy nhất vẫn là bộ não.
Ghi ra ~/Documents/2-personal/notebook-bot/.status/brain-card.md (CLAUDE.md của bot nhập tệp này). Máy canh bot chạy mỗi giờ.
Chạy tay: python3 -I automation/notebook-bot/build-brain-card.py   (--print: chỉ in, không ghi)."""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
OUT = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status/brain-card.md")
GIOI_HAN = 9000  # ký tự; thẻ dài hơn thì cắt bớt để bot không tốn token


def doc(p):
    with open(os.path.join(REPO, p), encoding="utf-8") as f:
        return f.read()


def bo_dau_file(t):
    return re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)


def muc(t, dau, cap="## "):
    """Lấy phần từ dòng tiêu đề bắt đầu bằng `dau` tới tiêu đề cùng cấp kế tiếp (không kèm tiêu đề)."""
    dong = t.splitlines()
    ra, lay = [], False
    for l in dong:
        if l.startswith(cap):
            if lay: break
            lay = l[len(cap):].startswith(dau)
            continue
        if lay: ra.append(l)
    return "\n".join(ra).strip()


def main():
    david = doc("knowledge-base/david.md")
    goals = bo_dau_file(doc("knowledge-base/goals.md"))
    status = doc("status-report.md")
    phan = [
        "# Thẻ bộ não (máy tự tạo từ bộ não, không sửa tay)",
        "Nguồn: `knowledge-base/david.md` mục 1–2, `knowledge-base/goals.md`, `status-report.md`. Cần sâu hơn thì Grep `knowledge-base/index-catalog.md` rồi đọc đúng đoạn.",
        "## David là ai\n" + muc(david, "1. David là ai"),
        "## Cách David làm việc\n" + muc(david, "2. Cách David làm việc"),
        "## Mục tiêu\n" + "\n".join(l for l in goals.splitlines() if l.startswith("- ")),
        "## Ưu tiên hiện tại\n" + muc(status, "Ưu tiên"),
        "## Việc chờ David quyết định\n" + muc(status, "Chờ David quyết định"),
    ]
    the = "\n\n".join(phan).strip() + "\n"
    if len(the) > GIOI_HAN:
        the = the[:GIOI_HAN].rsplit("\n", 1)[0] + "\n\n(thẻ bị cắt cho gọn; xem đủ ở `status-report.md`)\n"
    if "--print" in sys.argv:
        print(the); return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    cu = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if cu != the:
        tam = OUT + ".tmp"
        with open(tam, "w", encoding="utf-8") as f:
            f.write(the)
        os.replace(tam, OUT)
        print(f"Đã cập nhật thẻ bộ não ({len(the)} ký tự)")
    else:
        print("Thẻ bộ não không đổi")


if __name__ == "__main__":
    main()
