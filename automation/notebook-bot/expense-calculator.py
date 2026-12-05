#!/usr/bin/env python3
"""Cộng tiền trong sổ finance.md bằng máy, để bot không cộng nhẩm (28/11/2026: bot cộng sai một lần, sổ lệch nhiều lần).

Dòng sổ: "- YYYY-MM-DD HH:MM · NHẬP|XUẤT|TỒN · <số>đ · nội dung". Dòng TỒN: "· tổng <số>đ" (không có "tổng" thì cộng
"tiền mặt" + "tài khoản ngân hàng"). Dòng có "không tính vào tồn" hoặc "[ngoài-tồn]" thì không cộng vào tiền tiêu, in riêng.

Dùng:
  expense-calculator.py                      tồn theo sổ = mốc TỒN gần nhất + NHẬP − XUẤT sau mốc
  expense-calculator.py --from 2026-11-22 [--to 2026-11-28]   tổng NHẬP, XUẤT trong khoảng ngày (gồm cả hai đầu)
"""
import datetime, os, re, sys

LEDGER_FILE = os.path.expanduser("~/Documents/2-personal/notebook-bot/finance.md")
LINE_PATTERN = re.compile(r"^- (\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}) · (NHẬP|XUẤT|TỒN) · (.*)$", re.ASCII)  # chỉ nhận chữ số thường, chữ số toàn chiều rộng thì vào danh sách dòng không đọc được


def amount(text):
    match = re.search(r"(?<![\d.,])(\d{1,3}(?:\.\d{3})+|\d+)\s*đ", text)  # không nhận "1,500đ" thành 500đ
    return int(match.group(1).replace(".", "")) if match else None


def format_money(number):
    return f"{number:,}".replace(",", ".") + "đ"


def first_field_amount(first_field):
    """Ô số tiền đứng ngay sau NHẬP/XUẤT: nhận cả số có "đ" lẫn số trơn (05/12/2026: ba dòng "190.000", "70.000",
    "60.000" thiếu chữ "đ" nên máy bỏ sót, tồn theo sổ lệch 320.000đ)."""
    # Ô phải đúng là một con số (có hoặc không có chữ "đ"); "chưa rõ (dự kiến 300.000đ)", "-50.000đ", "1,500đ" đều không nhận.
    match = re.fullmatch(r"\s*(\d{1,3}(?:\.\d{3})+|\d+)\s*(?:đ|đồng|vnđ|VNĐ)?\s*", first_field)
    return int(match.group(1).replace(".", "")) if match else None


def parse_entry(kind, rest):
    """Trả (số tiền, không tính vào tồn) của một dòng sổ, hoặc None khi không đọc được số tiền."""
    outside_balance = "không tính vào tồn" in rest or "[ngoài-tồn]" in rest
    if kind == "TỒN":
        # chỉ đọc ô bắt đầu bằng "tổng", "tiền mặt", "tài khoản ngân hàng"; không lấy số nằm trong ghi chú
        fields = [field.strip() for field in rest.split(" · ")]
        def field_value(prefix):
            for field in fields:
                match = re.fullmatch(prefix + r" (\d{1,3}(?:\.\d{3})+|\d+)\s*đ(?:\s.*)?", field)
                if match:
                    return match
            return None
        total_match = field_value("tổng")
        if total_match:
            value = int(total_match.group(1).replace(".", ""))
        elif any(field.startswith("tổng") for field in fields):
            return None  # ô tổng sai dạng thì không lấy mốc từ các ô khác
        else:
            cash_match = field_value("tiền mặt")
            bank_match = field_value("tài khoản ngân hàng")
            for prefix, match in (("tiền mặt", cash_match), ("tài khoản ngân hàng", bank_match)):
                if match is None and any(field.startswith(prefix) for field in fields):
                    return None  # một phần của mốc sai dạng thì không lấy mốc thiếu, để trang báo dòng cần sửa
            found = [item for item in (cash_match, bank_match) if item]
            value = sum(int(item.group(1).replace(".", "")) for item in found) if found else None
    else:
        value = first_field_amount(rest.split(" · ")[0])  # không lấy số trong phần mô tả (ví dụ "chưa rõ · dự kiến 300.000đ")
    return None if value is None else (value, outside_balance)


UNREADABLE_LINES = []  # dòng NHẬP / XUẤT / TỒN máy không đọc được số tiền; main() in cảnh báo để bot báo thư ký sửa


def read_ledger():
    entries = []
    UNREADABLE_LINES.clear()
    for line in open(LEDGER_FILE, encoding="utf-8"):
        match = LINE_PATTERN.match(line.strip())
        if not match:
            if re.match(r"^- \d{4}-\d{2}-\d{2}.* · (NHẬP|XUẤT|TỒN)(?: ·.*)?$", line.strip()):  # kể cả dòng bỏ trống phần sau
                UNREADABLE_LINES.append(line.strip())
            continue
        day, time_text, kind, rest = match.groups()
        try:
            datetime.datetime.strptime(f"{day} {time_text}", "%Y-%m-%d %H:%M")  # ngày giờ không có thật thì không cộng
        except ValueError:
            UNREADABLE_LINES.append(line.strip())
            continue
        parsed = parse_entry(kind, rest)
        if parsed is not None:
            entries.append((f"{day} {time_text}", kind, parsed[0], parsed[1], rest.split(" · ", 1)[-1][:60]))
        else:
            UNREADABLE_LINES.append(line.strip())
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
        entries.sort(key=lambda entry: entry[0])  # theo ngày giờ trong dòng; dòng bổ sung sau mà xảy ra trước mốc TỒN đã nằm trong mốc
        balance_indexes = [index for index, entry in enumerate(entries) if entry[1] == "TỒN"]
        if not balance_indexes:
            print("Sổ chưa có dòng TỒN đọc được.")
            for line in UNREADABLE_LINES:
                print(f"CẢNH BÁO: dòng sổ sai dạng, máy chưa cộng: {line[:110]}")
            return
        index = balance_indexes[-1]; match = entries[index]
        after = entries[index + 1:]
        income = sum(entry[2] for entry in after if entry[1] == "NHẬP" and not entry[3])
        expense = sum(entry[2] for entry in after if entry[1] == "XUẤT" and not entry[3])
        print(f"Mốc TỒN {match[0]}: {format_money(match[2])} · sau mốc NHẬP {format_money(income)}, XUẤT {format_money(expense)} · tồn theo sổ {format_money(match[2] + income - expense)}")
        if match[2] + income - expense < 0:  # tiền thật không thể âm: xuất lớn hơn nhập cộng mốc là sổ thiếu khoản nhận hoặc ghi trùng khoản xuất
            print("CẢNH BÁO: tồn theo sổ âm, thực tế không thể xuất nhiều hơn tiền đang có. Thư ký rà lại tin Telegram trong hộp thư từ mốc TỒN này tới nay: tìm khoản nhận chưa ghi, khoản xuất ghi trùng, khoản ghi nhầm [ngoài-tồn]; báo David từng chỗ lệch trước khi đưa con số tồn.")
    for line in UNREADABLE_LINES:
        print(f"CẢNH BÁO: dòng sổ sai dạng, máy chưa cộng, số trên có thể sai: {line[:110]}")
    outside_balance = [entry for entry in entries if entry[3]]
    if outside_balance:
        print("Không tính vào tồn: " + "; ".join(f"{entry[0][:10]} {entry[1]} {format_money(entry[2])}" for entry in outside_balance[-5:]))


if __name__ == "__main__":
    main()
