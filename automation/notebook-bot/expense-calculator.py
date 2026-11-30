#!/usr/bin/env python3
"""Cộng tiền trong sổ finance.md bằng máy, để bot không cộng nhẩm (28/11/2026: bot cộng sai một lần, sổ lệch nhiều lần).

Dòng sổ: "- YYYY-MM-DD HH:MM · NHẬP|XUẤT|TỒN · <số>đ · nội dung". Dòng TỒN: "· tổng <số>đ" (không có "tổng" thì cộng
"tiền mặt" + "tài khoản ngân hàng"). Dòng có "không tính vào tồn" hoặc "[ngoài-tồn]" thì không cộng vào tiền tiêu, in riêng.

Dùng:
  expense-calculator.py                      tồn theo sổ = mốc TỒN gần nhất + NHẬP − XUẤT sau mốc
  expense-calculator.py --from 2026-11-22 [--to 2026-11-28]   tổng NHẬP, XUẤT trong khoảng ngày (gồm cả hai đầu)
"""
import os, re, sys

LEDGER_FILE = os.path.expanduser("~/Documents/2-personal/notebook-bot/finance.md")
LINE_PATTERN = re.compile(r"^- (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) · (NHẬP|XUẤT|TỒN) · (.*)$")


def amount(text):
    match = re.search(r"(\d{1,3}(?:\.\d{3})+|\d+)\s*đ", text)
    return int(match.group(1).replace(".", "")) if match else None


def format_money(number):
    return f"{number:,}".replace(",", ".") + "đ"


def read_ledger():
    entries = []
    for line in open(LEDGER_FILE, encoding="utf-8"):
        match = LINE_PATTERN.match(line.strip())
        if not match:
            continue
        day, time_text, kind, rest = match.groups()
        outside_balance = "không tính vào tồn" in rest or "[ngoài-tồn]" in rest
        if kind == "TỒN":
            total_match = re.search(r"tổng (\d{1,3}(?:\.\d{3})+|\d+)\s*đ", rest)
            if total_match:
                value = int(total_match.group(1).replace(".", ""))
            else:
                cash_match = re.search(r"tiền mặt (\d{1,3}(?:\.\d{3})+|\d+)\s*đ", rest)
                bank_match = re.search(r"ngân hàng (\d{1,3}(?:\.\d{3})+|\d+)\s*đ", rest)
                value = sum(int(item.group(1).replace(".", "")) for item in (cash_match, bank_match) if item)
        else:
            value = amount(rest.split(" · ")[0]) or amount(rest)
        if value is not None:
            entries.append((f"{day} {time_text}", kind, value, outside_balance, rest.split(" · ", 1)[-1][:60]))
    return entries


def main():
    arguments = sys.argv[1:]
    entries = read_ledger()
    if "--from" in arguments:
        start_day = arguments[arguments.index("--from") + 1]
        end_day = arguments[arguments.index("--to") + 1] if "--to" in arguments else "9999-12-31"
        selected = [entry for entry in entries if start_day <= entry[0][:10] <= end_day and entry[1] != "TỒN"]
        income = sum(entry[2] for entry in selected if entry[1] == "NHẬP" and not entry[3])
        expense = sum(entry[2] for entry in selected if entry[1] == "XUẤT" and not entry[3])
        print(f"Từ {start_day} tới {end_day if end_day[0] != '9' else 'nay'}: NHẬP {format_money(income)} ({sum(1 for entry in selected if entry[1]=='NHẬP' and not entry[3])} dòng) · "
              f"XUẤT {format_money(expense)} ({sum(1 for entry in selected if entry[1]=='XUẤT' and not entry[3])} dòng) · chênh {format_money(income - expense)}")
        largest = sorted((entry for entry in selected if entry[1] == "XUẤT" and not entry[3]), key=lambda entry: -entry[2])[:3]
        if largest:
            print("Chi lớn nhất: " + "; ".join(f"{entry[0][:10]} {format_money(entry[2])} {entry[4]}" for entry in largest))
    else:
        balance_indexes = [index for index, entry in enumerate(entries) if entry[1] == "TỒN"]
        if not balance_indexes:
            print("Sổ chưa có dòng TỒN."); return
        index = balance_indexes[-1]; match = entries[index]
        after = entries[index + 1:]
        income = sum(entry[2] for entry in after if entry[1] == "NHẬP" and not entry[3])
        expense = sum(entry[2] for entry in after if entry[1] == "XUẤT" and not entry[3])
        print(f"Mốc TỒN {match[0]}: {format_money(match[2])} · sau mốc NHẬP {format_money(income)}, XUẤT {format_money(expense)} · tồn theo sổ {format_money(match[2] + income - expense)}")
    outside_balance = [entry for entry in entries if entry[3]]
    if outside_balance:
        print("Không tính vào tồn: " + "; ".join(f"{entry[0][:10]} {entry[1]} {format_money(entry[2])}" for entry in outside_balance[-5:]))


if __name__ == "__main__":
    main()
