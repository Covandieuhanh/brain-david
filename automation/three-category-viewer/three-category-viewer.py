#!/usr/bin/env python3
"""Trang tổng ba phạm trù của David: Tài chính · Thị trường · Con người (David 05/12/2026: "trang này tự đọc thì cũng
phải tự động hoàn toàn, thống kê và báo cáo theo đúng khung tư duy của tôi. tự điều phối từ thư ký nhé, tôi chỉ xem thôi").

Trang chỉ đọc, không ghi tệp nào, không tốn lượt AI. Mỗi lần trang hỏi số liệu, máy chủ đọc lại thẳng sổ nhớ của bot Thư ký
(~/Documents/2-personal/notebook-bot/) và bảng trạng thái của bộ não, nên số liệu luôn là bản mới nhất mà không cần ai bấm.
Sổ nhớ là nguồn duy nhất: trang không giữ bản sao dữ liệu. Thư ký giữ đúng dạng dòng sổ theo bảng Sổ trong
automation/notebook-bot/bot-rules.md; dòng sai dạng thì trang báo ở mục "Dòng sổ chưa đọc được" để thư ký sửa.

Phán định Kết quả hoặc Vấn đề của từng phạm trù theo phiếu chấm ba phạm trù (knowledge-base/business-model.md, mục
"Phiếu chấm ba phạm trù cho mọi đầu ra giao David"): mỗi phán định kèm bằng chứng và dòng sổ gốc.

Ba thẻ, mỗi thẻ đúng việc của phạm trù đó (David xác nhận hai lần 05/12/2026): Tài chính chỉ nhập, xuất, tồn; Thị trường
quản trị theo vòng gốc Vấn đề, Giải pháp, Kết quả và giữ mọi việc trong sổ (việc nào cũng ghi phạm trù của nó theo khung gốc:
ô "phạm trù <tên>" thư ký ghi, chưa có thì máy xếp theo nội dung). Thẻ Con người có hai phần (David xác nhận hai lần 06/12/2026):
phần trên là David Cường theo vòng gốc Vấn đề, Giải pháp, Kết quả (giấc ngủ, phản ứng cơ thể, thói quen, chất kích thích, cân nặng
và vòng bụng, đọc từ nhật ký và sổ kiến thức của thư ký); phần dưới là Đối tác: lời nhắc chăm sóc do thư ký chuẩn bị (sinh nhật,
dịp đặc biệt, quá 30 ngày chưa liên lạc, mỗi lời nhắc kèm ba giải pháp) và danh sách mọi đối tác trong sổ người quen, mỗi người
mở ra thấy toàn bộ thông tin và các lần làm việc.

Chạy:  python3 -I automation/three-category-viewer/three-category-viewer.py   → http://127.0.0.1:8780
Bản gọn cho bot Thư ký: thêm --summary (phiếu chấm và dòng sổ cần sửa); bản đầy đủ dạng JSON: --print
Chỉ mở ở 127.0.0.1 (máy này), không mở ra mạng. Tự bật khi mở máy: bash automation/three-category-viewer/install-three-category-viewer.sh
"""
import calendar, datetime, html, http.server, importlib.util, json, os, re, socketserver, sys, threading, time

HOME_DIRECTORY = os.path.expanduser("~")
NOTEBOOK = os.environ.get("NOTEBOOK_DIRECTORY") or os.path.join(HOME_DIRECTORY, "Documents/2-personal/notebook-bot")
REPOSITORY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = int(os.environ.get("PORT", 8780))
PAGE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page.html")

# Dùng lại cách cộng tiền của thư ký (một nguồn tính tiền duy nhất cho bot và trang).
_specification = importlib.util.spec_from_file_location(
    "expense_calculator", os.path.join(REPOSITORY, "automation/notebook-bot/expense-calculator.py"))
expense_calculator = importlib.util.module_from_spec(_specification)
_specification.loader.exec_module(expense_calculator)

DATE_PATTERN = re.compile(r"(\d{4})-(\d{2})-(\d{2})", re.ASCII)
SHORT_DATE_PATTERN = re.compile(r"(?<![\d/])(\d{1,2})/(\d{1,2})(?:/(\d{4}))?(?![\d/])", re.ASCII)
TASK_PATTERN = re.compile(r"^- \[( |x|-)\] (.*)$")
DEBT_PATTERN = re.compile(r"^- (NỢ|ĐÃ-TRẢ|ĐỂ-RIÊNG) · (.*)$")
DUE_FIELD = re.compile(r"^hạn (?!mức)")  # ô hạn trả; "hạn mức 100.000.000đ" là ghi chú, không phải hạn


MISSING_FILES = set()  # tệp sổ không đọc được trong lần tính hiện tại; phiếu chấm báo Vấn đề thay vì coi như sổ trống
REPORT_LOCK = threading.Lock()  # mỗi lần chỉ một yêu cầu lập báo cáo, để danh sách tệp thiếu không lẫn giữa hai yêu cầu


def notebook_path(relative_path):
    """Đường dẫn thật trong thư mục sổ; trỏ ra ngoài sổ (liên kết tượng trưng) thì trả None."""
    notebook_root = os.path.realpath(NOTEBOOK)
    path = os.path.realpath(os.path.join(NOTEBOOK, relative_path))
    return path if os.path.commonpath([notebook_root, path]) == notebook_root else None


def read_lines(relative_path):
    """Đọc một tệp trong sổ nhớ. Tệp thiếu, không đọc được hay trỏ ra ngoài sổ thì ghi vào danh sách tệp thiếu."""
    path = notebook_path(relative_path)
    if path is None:
        MISSING_FILES.add(relative_path)
        return []
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read().splitlines()
    except (OSError, UnicodeDecodeError):
        MISSING_FILES.add(relative_path)
        return []


def issue(text, solution, detail=None):
    """Một vấn đề trên trang: câu ngắn để thấy ngay, chi tiết (danh sách dòng) và giải pháp để bấm vào xem."""
    return {"text": text, "solution": solution, "detail": detail or []}


def missing_problem(relative_path):
    return [issue(f"không đọc được tệp {relative_path} trong sổ nhớ, chưa đủ dữ liệu để chấm",
                  "Mở lại máy chủ trang tổng; tệp vẫn thiếu thì nhắn thư ký kiểm tra sổ nhớ.")] if relative_path in MISSING_FILES else []


def file_time(relative_path):
    try:
        path = notebook_path(relative_path)
        if path is None:
            return "không có tệp"
        return datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%d/%m %H:%M")
    except OSError:
        return "không có tệp"


def source(file_name, line_number, text):
    """Dòng sổ gốc đi kèm mọi con số: tên tệp, số dòng, nguyên văn dòng."""
    return {"file": file_name, "line": line_number, "text": text}


def parse_day(text, reference_day, today):
    """Tìm ngày đứng trước nhất trong một đoạn chữ: YYYY-MM-DD hoặc dd/mm(/yyyy). Không có thì trả None.
    Ngày đứng trước là ngày hạn chính; ngày trong ghi chú phía sau (ví dụ "12/12 (dời từ 2026-12-01)") không thay nó."""
    long_match, short_match = DATE_PATTERN.search(text), SHORT_DATE_PATTERN.search(text)
    if long_match and short_match and short_match.start() < long_match.start():
        long_match = None
    match = long_match
    if match:
        try:
            return datetime.date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
        except ValueError:
            return None
    match = short_match
    if match:
        day_number, month_number = int(match.group(1)), int(match.group(2))
        if match.group(3):
            try:
                return datetime.date(int(match.group(3)), month_number, day_number)
            except ValueError:
                return None
        anchor = reference_day or today
        candidates = []
        for year_number in (anchor.year - 1, anchor.year, anchor.year + 1):  # không ghi năm thì lấy năm gần ngày tham chiếu nhất
            try:
                candidates.append(datetime.date(year_number, month_number, day_number))
            except ValueError:
                pass
        return min(candidates, key=lambda candidate: abs((candidate - anchor).days)) if candidates else None
    return None


LEADING_DATE = re.compile(r"\s*(?:(?:thứ [2-7]|chủ nhật)\s+)?(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}(?:/\d{4})?)(?=[\s(,.;]|$)", re.ASCII)


def parse_due(due_text, reference_day, today, need_year=False, recurring_skips_passed=False):
    """Đọc hạn ở đầu ô hạn: "ngày N hằng tháng", "YYYY-MM-DD", "dd/mm", "thứ 7 05/12". Ngày nằm trong ghi chú phía sau
    không được dùng. Không đọc được thì trả None; phiếu chấm báo hạn sai dạng nếu ô hạn có chữ số.
    need_year: khoản nợ không có ngày ghi dòng để suy năm, nên hạn phải ghi đủ năm."""
    if re.match(r"\s*ngày \d{1,2} hằng tháng(?=[\s(,.;]|$)", due_text):
        return next_due_day(due_text, today, recurring_skips_passed)
    match = LEADING_DATE.match(due_text)
    if not match or (need_year and not re.search(r"\d{4}", match.group(1))):
        return None
    return parse_day(match.group(1), reference_day, today)


def shorten(text, limit=90):
    """Cắt câu dài ở ranh giới chữ, không cắt giữa chữ."""
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def money(number):
    return expense_calculator.format_money(number)


# ---------- Tài chính ----------
def finance_report(today):
    lines = read_lines("finance.md")
    entries, unreadable = [], []
    for index, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        match = expense_calculator.LINE_PATTERN.match(line)
        if not match:
            if re.match(r"^- \d{4}-\d{2}-\d{2}.* · (NHẬP|XUẤT|TỒN)(?: ·.*)?$", line):  # kể cả dòng bỏ trống phần sau
                unreadable.append(source("finance.md", index, line))
            continue
        day_text, time_text, kind, rest = match.groups()
        try:
            datetime.datetime.strptime(f"{day_text} {time_text}", "%Y-%m-%d %H:%M")
        except ValueError:
            unreadable.append(source("finance.md", index, line))
            continue
        parsed = expense_calculator.parse_entry(kind, rest)
        if parsed is None:
            unreadable.append(source("finance.md", index, line))
            continue
        value, outside_balance = parsed
        entries.append({"time": f"{day_text} {time_text}", "kind": kind, "value": value, "outside": outside_balance,
                        "description": rest.split(" · ", 1)[-1], "source": source("finance.md", index, line)})

    balance = None
    # xếp theo ngày giờ ghi trong dòng (cùng phút thì giữ thứ tự dòng): dòng bổ sung sau mà xảy ra trước mốc TỒN đã nằm trong mốc
    entries.sort(key=lambda entry: entry["time"])
    balance_indexes = [index for index, entry in enumerate(entries) if entry["kind"] == "TỒN"]
    if balance_indexes:
        anchor = entries[balance_indexes[-1]]
        after = entries[balance_indexes[-1] + 1:]
        income = sum(entry["value"] for entry in after if entry["kind"] == "NHẬP" and not entry["outside"])
        expense = sum(entry["value"] for entry in after if entry["kind"] == "XUẤT" and not entry["outside"])
        anchor_day = datetime.date.fromisoformat(anchor["time"][:10])
        newer_wrong_anchor = [item for item in unreadable if " · TỒN · " in item["text"] and item["line"] > anchor["source"]["line"]]
        balance = {"anchor_time": anchor["time"], "anchor_value": anchor["value"], "income_after": income,
                   "expense_after": expense, "estimated": anchor["value"] + income - expense,
                   "days_since_anchor": (today - anchor_day).days, "source": anchor["source"],
                   "newer_wrong_anchor": bool(newer_wrong_anchor)}

    weeks = []
    monday = today - datetime.timedelta(days=today.weekday())
    for week_index in range(7, -1, -1):
        start = monday - datetime.timedelta(weeks=week_index)
        end = start + datetime.timedelta(days=6)
        selected = [entry for entry in entries if entry["kind"] != "TỒN" and not entry["outside"]
                    and start.isoformat() <= entry["time"][:10] <= end.isoformat()]
        weeks.append({"label": f"{start.strftime('%d/%m')}–{end.strftime('%d/%m')}",
                      "income": sum(entry["value"] for entry in selected if entry["kind"] == "NHẬP"),
                      "expense": sum(entry["value"] for entry in selected if entry["kind"] == "XUẤT"),
                      "current": week_index == 0})

    week_start = (today - datetime.timedelta(days=today.weekday())).isoformat()
    month_start = today.replace(day=1).isoformat()
    def total(kind, start):
        return sum(entry["value"] for entry in entries if entry["kind"] == kind and not entry["outside"]
                   and start <= entry["time"][:10] <= today.isoformat())
    totals = {"month_label": f"tháng {today.month}", "month_income": total("NHẬP", month_start), "month_expense": total("XUẤT", month_start),
              "week_income": total("NHẬP", week_start), "week_expense": total("XUẤT", week_start)}

    debts, reserves, paid = [], [], []
    for index, raw_line in enumerate(lines, start=1):
        match = DEBT_PATTERN.match(raw_line.strip())
        if not match:
            continue
        kind, rest = match.groups()
        fields = [field.strip() for field in rest.split(" · ")]
        record = {"who": fields[0] if fields else "", "amount_text": fields[1] if len(fields) > 1 else "chưa rõ",
                  "amount": expense_calculator.first_field_amount(fields[1]) if len(fields) > 1 else None,
                  "note": " · ".join(field for field in fields[2:] if not DUE_FIELD.match(field)),
                  "due_text": next((field[4:] for field in reversed(fields[2:]) if DUE_FIELD.match(field)), "chưa có"),
                  "source": source("finance.md", index, raw_line.strip())}
        record["due_day"] = parse_due(record["due_text"], today, today, need_year=True, recurring_skips_passed=True)
        record["due_in_days"] = (record["due_day"] - today).days if record["due_day"] else None
        (debts if kind == "NỢ" else reserves if kind == "ĐỂ-RIÊNG" else paid).append(record)
    # khoản trả hằng tháng giữ dòng NỢ; kỳ đã trả thư ký ghi thêm dòng
    # "ĐÃ-TRẢ · <chủ nợ> · <số>đ · kỳ tháng <tháng> · trả <YYYY-MM-DD>". Một dòng trả chỉ xác nhận một kỳ của một khoản:
    # cùng chủ nợ, cùng số tiền, kỳ tháng trùng tháng của hạn kỳ này, ngày trả cách hạn không quá 45 ngày.
    def creditor(record):
        return record["who"].split(",")[0].strip().casefold()
    payments = []
    for record in paid:
        fields = [field.strip() for field in record["source"]["text"].split(" · ")]
        period = next((int(found.group(1)) for field in fields for found in [re.fullmatch(r"kỳ tháng (\d{1,2})", field)] if found), None)
        paid_day = None
        for field in fields:
            found = re.fullmatch(r"trả (\d{4}-\d{2}-\d{2})", field)
            if found:
                try:
                    paid_day = datetime.date.fromisoformat(found.group(1))
                except ValueError:
                    pass
        if period and paid_day:
            payments.append({"creditor": creditor(record), "amount": record["amount"], "period": period, "day": paid_day})
    # ghép khoản định kỳ với dòng trả bằng phép ghép cặp tối đa (đường tăng cường), nên kết quả không phụ thuộc thứ tự dòng;
    # chỉ khoản có ô hạn bắt đầu bằng "ngày N hằng tháng" mới là khoản định kỳ
    # dòng trả khớp nhiều khoản (cùng chủ nợ, cùng số tiền) thì không phân biệt được khoản nào đã trả: khoản hạn xa nhất
    # nhận trước, để khoản hạn gần vẫn được nhắc (nhắc thừa an toàn hơn bỏ sót)
    recurring = [record for record in sorted(debts, key=lambda record: -record["due_day"].toordinal() if record["due_day"] else 0)
                 if record["due_day"] and re.match(r"\s*ngày \d{1,2} hằng tháng(?=[\s(,.;]|$)", record["due_text"])]
    def fits(record, payment):
        return (payment["creditor"] == creditor(record) and payment["period"] == record["due_day"].month
                and (record["amount"] is None or payment["amount"] == record["amount"])
                and abs((record["due_day"] - payment["day"]).days) <= 45)
    payment_owner = {}  # chỉ số dòng trả → chỉ số khoản đang giữ dòng đó
    def assign(record_index, visited):
        for payment_index, payment in enumerate(payments):
            if payment_index in visited or not fits(recurring[record_index], payment):
                continue
            visited.add(payment_index)
            if payment_index not in payment_owner or assign(payment_owner[payment_index], visited):
                payment_owner[payment_index] = record_index
                return True
        return False
    try:
        for record_index in range(len(recurring)):
            assign(record_index, set())
    except RecursionError:  # sổ có hàng trăm khoản định kỳ (không thực tế): bỏ ghép, mọi khoản vẫn được nhắc, trang không sập
        payment_owner.clear()
    for record_index in payment_owner.values():
        recurring[record_index]["paid_this_period"] = True
        recurring[record_index]["due_in_days"] = None  # kỳ này đã trả: không vào nhóm quá hạn hay tới hạn
    debts.sort(key=lambda record: (record["due_in_days"] is None, record["due_in_days"] or 0))

    recent = [entry for entry in entries if entry["kind"] != "TỒN"][-12:][::-1]
    problems = []
    ask_balance = "Nhắn thư ký số dư thật, ví dụ \"tồn: tiền mặt 500.000đ, tài khoản 1.200.000đ\"; thư ký ghi dòng TỒN mới và trang tự tính lại."
    if balance is None:
        problems.append(issue("sổ chưa có dòng TỒN để làm mốc", ask_balance))
    else:
        anchor_detail = [f"Mốc số dư thật ngày {balance['anchor_time'][:10]}: {money(balance['anchor_value'])}",
                         f"Sau mốc: nhập {money(balance['income_after'])}, xuất {money(balance['expense_after'])}"]
        if balance["newer_wrong_anchor"]:
            problems.append(issue("có dòng TỒN mới hơn nhưng sai dạng, tồn đang tính từ mốc cũ",
                                  "Thư ký sửa dòng TỒN đó theo mẫu \"· tổng <số>đ\" (thư ký tự sửa trong tóm tắt sáng).", anchor_detail))
        if balance["estimated"] < 0:
            problems.append(issue(f"tồn theo sổ âm {money(-balance['estimated'])}: sổ đang sai, thực tế không thể xuất nhiều hơn tiền đang có",
                                  "Thư ký rà lại tin Telegram từ mốc số dư thật tới nay (khoản nhận chưa ghi, khoản xuất ghi trùng, khoản ghi nhầm ngoài tồn), sửa sổ rồi báo anh từng chỗ lệch; anh nhắn số dư thật thì trang tính lại từ mốc mới.",
                                  anchor_detail + ["Tiền không thể âm: hoặc có khoản tiền vào chưa ghi, hoặc có khoản tiền ra bị ghi trùng hay ghi nhầm."]))
        elif balance["days_since_anchor"] > 7:
            problems.append(issue(f"mốc số dư thật đã {balance['days_since_anchor']} ngày, sổ dễ lệch", ask_balance, anchor_detail))
    problems += missing_problem("finance.md")
    def debt_line(record):
        return f"{record['who']} · {record['amount_text']} · hạn {record['due_text']}"
    overdue_debts = [record for record in debts if record["due_in_days"] is not None and record["due_in_days"] < 0]
    if overdue_debts:
        problems.append(issue(f"{len(overdue_debts)} khoản nợ quá hạn",
                              "Trả hoặc hẹn lại hạn với chủ nợ; xong thì nhắn thư ký ghi đã trả hoặc hạn mới.",
                              [debt_line(record) for record in overdue_debts]))
    due_soon = [record for record in debts if record["due_in_days"] is not None and 0 <= record["due_in_days"] <= 7]
    if due_soon:
        problems.append(issue(f"{len(due_soon)} khoản tới hạn trong 7 ngày",
                              "Chuẩn bị đủ tiền trước ngày hạn; đã trả kỳ này thì nhắn thư ký ghi để trang thôi nhắc.",
                              [f"{debt_line(record)} (còn {record['due_in_days']} ngày)" for record in due_soon]))
    wrong_due = [record for record in debts if record["due_day"] is None and re.search(r"\d", record["due_text"])]
    wrong_amount = [record for record in debts if record["amount"] is None and not (record["amount_text"].startswith("chưa rõ")
                                                                   and not re.search(r"\d", record["amount_text"]))]
    wrong_lines = [record["source"]["text"] for record in wrong_due + wrong_amount] + [item["text"] for item in unreadable]
    if wrong_lines:
        problems.append(issue(f"{len(wrong_lines)} dòng sổ tiền sai dạng, máy chưa cộng được",
                              "Thư ký tự sửa các dòng này theo mẫu trong luật thư ký khi gửi tóm tắt sáng; anh không cần làm gì.",
                              [shorten(line, 120) for line in wrong_lines]))
    evidence = (f"tồn theo sổ {money(balance['estimated'])} (mốc {balance['anchor_time'][:10]})" if balance else "chưa có mốc tồn")
    open_total = sum(record["amount"] for record in debts if record["amount"])
    verdict = {"category": "Tài chính", "verdict": "Vấn đề" if problems else "Kết quả",
               "evidence": evidence + f" · {len(debts)} khoản nợ đang mở, cộng phần có số {money(open_total)}",
               "problems": problems}
    for record in debts + reserves + paid:
        record["due_day"] = record["due_day"].isoformat() if record["due_day"] else None
    return {"verdict": verdict, "balance": balance, "totals": totals, "weeks": weeks, "debts": debts, "reserves": reserves,
            "paid": paid, "recent": recent, "unreadable": unreadable, "updated": file_time("finance.md")}


def next_due_day(due_text, today, skip_passed=True):
    """'ngày 15 hằng tháng' thì ra ngày 15 gần nhất từ hôm nay (tháng ngắn thì lấy ngày cuối tháng).
    Hạn hằng tháng là lời nhắc định kỳ: kỳ vừa qua không bị tính quá hạn, vì sổ chưa ghi từng kỳ đã trả;
    kỳ nào đã trả thì thư ký ghi dòng ĐÃ-TRẢ, trang chỉ nhắc kỳ sắp tới trong 7 ngày.
    skip_passed=False dùng cho việc đang mở: trả về kỳ của tháng này, đã qua thì việc bị tính quá hạn."""
    monthly = re.match(r"\s*ngày (\d{1,2}) hằng tháng(?=[\s(,.;]|$)", due_text)
    if monthly:
        day_number = int(monthly.group(1))
        if not 1 <= day_number <= 31:
            return None
        year_number, month_number = today.year, today.month
        for _ in range(2):
            candidate = datetime.date(year_number, month_number, min(day_number, calendar.monthrange(year_number, month_number)[1]))
            if candidate >= today or not skip_passed:  # việc đang mở: kỳ tháng này đã qua mà chưa xong thì là quá hạn
                return candidate
            year_number, month_number = (year_number + 1, 1) if month_number == 12 else (year_number, month_number + 1)
        return candidate
    return None


# ---------- Phạm trù của từng việc ----------
CATEGORIES = ("Tài chính", "Thị trường", "Con người")
# Xếp việc theo bộ khung gốc (knowledge-base/business-model.md mục 1 và 1b; David 05/12/2026: "việc tôi nói ... lúc nào
# cũng vẫn phải xem phân theo bộ khung gốc của tư duy"). Thư ký ghi ô "phạm trù <tên>" khi ghi việc; dòng chưa có ô đó
# thì máy xếp theo từ khoá: chủ thể (người, năng lực, trợ lý, thói quen, hệ 135) là Con người; giá trị (tiền, nợ, lãi,
# giao dịch hàng hoá) là Tài chính; còn lại (khách, kênh, nội dung, hội thảo, giải pháp) là Thị trường.
PEOPLE_WORDS = re.compile(r"trợ lý|tuyển|ứng viên|nhân sự|cố vấn|trưởng phòng|thói quen|sức khoẻ|hệ 135|từ trường|đào tạo|phát triển bản thân|học thạc sĩ", re.IGNORECASE)
FINANCE_WORDS = re.compile(r"(?<!\w)(trả(?! lời)|nợ|vay|lãi|hụi|tiền mặt|ngân hàng|giao dịch hàng ho[áa]|tiết kiệm|chuyển khoản|đóng tiền|thu chi)(?!\w)", re.IGNORECASE)  # không lấy "tiền", "tài khoản" đứng riêng vì hay nằm trong việc thị trường ("ra tiền", "tài khoản chạy thử")


# Luật chia ba (knowledge-base/business-model.md mục 1c; David xác nhận hai lần 05/12/2026): mỗi phạm trù ba hạng mục,
# mỗi việc ba cấp độ ưu tiên và ba phương án giải pháp, phương án đề xuất đứng đầu.
ITEM_GROUPS = {"Tài chính": ("nhập", "xuất", "tồn"),
               "Thị trường": ("khách hàng", "kênh và nội dung", "giải pháp"),
               "Con người": ("sinh nhật", "dịp đặc biệt", "mối quan hệ cần chăm sóc lại")}
PRIORITIES = ("Làm ngay", "Lên lịch", "Theo dõi")
CONTENT_WORDS = re.compile(r"video|kênh|bài đăng|bài trang|nội dung|trang Facebook|fanpage|TikTok|YouTube|quay|ấn phẩm|slide|màu nhận diện|truyền thông|thumbnail|ảnh bìa", re.IGNORECASE)
CUSTOMER_WORDS = re.compile(r"khách|hội thảo|Zoom|mời|phễu|chẩn đoán|ra tiền|đối tác|nhà tài trợ", re.IGNORECASE)


def task_item_group(category, title, fields):
    """Hạng mục của việc trong phạm trù: thư ký ghi ô "hạng mục <tên>"; chưa ghi thì máy xếp theo từ khoá (chỉ cho Thị trường)."""
    written = next((field[8:].strip().lower() for field in reversed(fields) if field.startswith("hạng mục ")), "")
    for name in ITEM_GROUPS[category]:
        if written.startswith(name):
            return name, True
    if category != "Thị trường":
        return "", False
    if CONTENT_WORDS.search(title):
        return "kênh và nội dung", False
    if CUSTOMER_WORDS.search(title):
        return "khách hàng", False
    return "giải pháp", False


def task_priority(due_in_days):
    """Làm ngay: quá hạn hoặc tới hạn trong 3 ngày; Lên lịch: 4 tới 14 ngày; Theo dõi: xa hơn hoặc chưa có hạn."""
    if due_in_days is None or due_in_days > 14:
        return "Theo dõi"
    return "Làm ngay" if due_in_days <= 3 else "Lên lịch"


def task_options(fields):
    """Ba phương án, mỗi phương án giữ số gốc trong sổ: ô "phương án 1/2/3 <câu>" và "lý do đề xuất <câu>"; dòng cũ chỉ có ô "giải pháp" thì đó là phương án 1."""
    options = {}
    for field in fields:
        match = re.match(r"phương án ([123]) (.+)", field)
        if match:
            options[int(match.group(1))] = match.group(2).strip()
    if not options:
        old = next((field[10:].strip() for field in reversed(fields) if field.startswith("giải pháp ")), "")
        if old:
            options[1] = old
    reason = next((field[14:].strip() for field in reversed(fields) if field.startswith("lý do đề xuất ")), "")
    chosen = next((int(match.group(1)) for field in reversed(fields) for match in [re.match(r"chọn phương án ([123])", field)] if match), None)
    return [{"number": number, "text": options[number]} for number in sorted(options)], reason, chosen


def task_category(title, fields):
    written = next((field[9:].strip() for field in reversed(fields) if field.startswith("phạm trù ")), "")
    for category in CATEGORIES:
        if written.lower().startswith(category.lower()):
            return category, True
    if PEOPLE_WORDS.search(title):
        return "Con người", False
    if FINANCE_WORDS.search(title):
        return "Tài chính", False
    return "Thị trường", False


def task_view(task):
    days = task["due_in_days"]
    reason = ("chưa có hạn" if days is None else f"quá hạn {-days} ngày" if days < 0 else "tới hạn hôm nay" if days == 0 else f"còn {days} ngày")
    return {key: task[key] for key in ("title", "due_text", "due_day", "due_in_days", "detail", "options", "option_reason", "chosen_option",
                                       "category", "category_from_notebook", "item_group", "item_group_from_notebook", "priority", "written_day", "source")} | {"reason": reason}


def category_tasks(market, category=None):
    """Việc của một phạm trù (category None: mọi phạm trù, cho thẻ Thị trường) chia ba cấp độ ưu tiên (làm ngay, lên lịch,
    theo dõi), trong mỗi cấp việc gần hạn đứng đầu; kèm vấn đề quá hạn."""
    def mine(tasks):
        return [task for task in tasks if category is None or task["category"] == category]
    overdue = mine(market["overdue"])
    ordered = overdue + mine(market["due_today"]) + mine(market["this_week"]) + mine(market["later"]) + mine(market["no_date"])
    groups = [{"name": name, "tasks": [task_view(task) for task in ordered if task["priority"] == name]} for name in PRIORITIES]
    problems = []
    if overdue:
        overdue_issue = issue(f"{len(overdue)} việc quá hạn, lâu nhất {-overdue[0]['due_in_days']} ngày",
                              "Với từng việc, chọn một trong ba: làm xong hôm nay, dời hạn mới, hoặc bỏ; nhắn thư ký để ghi lại.",
                              [f"{shorten(task['title'], 80)} (quá {-task['due_in_days']} ngày)" for task in overdue])
        overdue_issue["kind"] = "overdue-tasks"  # trang hiện từng việc quá hạn trong khối Vấn đề, nên không hiện thêm dòng gộp này
        problems.append(overdue_issue)
    return {"groups": groups, "item_groups": list(ITEM_GROUPS[category]) if category else []}, problems


# ---------- Thị trường ----------
def tasks_from_notebook(today):
    lines = read_lines("task-list.md")
    tasks = []
    for index, raw_line in enumerate(lines, start=1):
        match = TASK_PATTERN.match(raw_line.strip())
        if not match:
            continue
        state, body = match.groups()
        fields = [field.strip() for field in body.split(" · ")]
        written_field = next((field for field in fields[1:] if field.startswith("ghi ")), "")  # bỏ ô tiêu đề
        written_day = parse_day(written_field, today, today)
        due_field = next((field for field in fields[1:] if DUE_FIELD.match(field)), "")  # ô đầu là tiêu đề, không đọc hạn ở đó
        due_day = parse_due(due_field[4:], written_day or today, today) if due_field else None
        progress = [field for field in fields[1:] if re.match(r"^\d{1,2}/\d{1,2}", field)]
        options, option_reason, chosen_option = task_options(fields[1:])
        category, category_from_notebook = task_category(fields[0], fields[1:])
        item_group, item_group_from_notebook = task_item_group(category, fields[0], fields[1:])
        # chi tiết: mọi ô sau tiêu đề trừ ô máy đọc (hạn, ghi, xong, bỏ, giải pháp, phương án, lý do đề xuất, phạm trù, hạng mục), giữ thứ tự thời gian
        detail = [field for field in fields[1:] if field and not re.match(r"^(hạn|ghi|xong|bỏ|giải pháp|phương án [123]|chọn phương án [123]|lý do đề xuất|phạm trù|hạng mục|đã làm|kết quả)( |$)", field)]
        finished_day, finished_note = finished_from_fields(fields[1:], written_day, today)
        executed = next((field[7:].strip() for field in reversed(fields[1:]) if field.startswith("đã làm ")), "")
        outcome = next((field[8:].strip() for field in reversed(fields[1:]) if field.startswith("kết quả ")), "")
        tasks.append({"state": {" ": "open", "x": "done", "-": "dropped"}[state], "title": fields[0],
                      "due_text": due_field[4:] if due_field else "chưa có",
                      "due_day": due_day.isoformat() if due_day else None,
                      "due_in_days": (due_day - today).days if due_day else None,
                      "latest_progress": progress[-1] if progress else "",
                      "detail": detail, "options": options, "option_reason": option_reason, "chosen_option": chosen_option,
                      "category": category, "category_from_notebook": category_from_notebook,
                      "item_group": item_group, "item_group_from_notebook": item_group_from_notebook,
                      "priority": task_priority((due_day - today).days if due_day else None),
                      "written_day": written_day.isoformat() if written_day else None,
                      "finished_day": finished_day.isoformat() if finished_day else None, "finished_note": finished_note,
                      "executed": executed, "outcome": outcome,
                      "source": source("task-list.md", index, raw_line.strip())})
    return tasks


FINISHED_FIELD = re.compile(r"xong (\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}(?:/\d{4})?)(?![\d/-])(.*)$", re.ASCII | re.DOTALL)


def finished_from_fields(fields, written_day, today):
    """Ngày xong và ghi chú đi kèm của ô "xong <ngày>" cuối cùng; ngày không có thật hoặc ở tương lai thì coi như chưa ghi ngày."""
    for field in reversed(fields):
        match = FINISHED_FIELD.match(field)
        if not match:
            continue
        day = parse_day(match.group(1), written_day or today, today)
        short = re.fullmatch(r"(\d{1,2})/(\d{1,2})", match.group(1), re.ASCII)
        if short:  # ngày xong không ghi năm: chọn ngày sớm nhất không trước ngày ghi việc và không sau hôm nay; thư ký được nhắc viết lại đủ năm
            candidates = []
            for year_number in range((written_day or today).year - (0 if written_day else 1), today.year + 1):
                try:
                    candidates.append(datetime.date(year_number, int(short.group(2)), int(short.group(1))))
                except ValueError:
                    pass
            valid = [candidate for candidate in candidates if candidate <= today and (written_day is None or candidate >= written_day)]
            day = (min(valid) if written_day else max(valid)) if valid else None
        note = match.group(2).strip().lstrip(":").strip()
        if note.startswith("(") and note.endswith(")"):
            note = note[1:-1].strip()
        return (day if day and day <= today else None), note
    return None, ""


def task_result(task):
    """Một việc đã hoàn thành theo vòng gốc Vấn đề, Giải pháp, Kết quả: vấn đề là tên việc,
    giải pháp đã thực thi là ô "đã làm" (dòng cũ chưa có ô này thì lấy phương án David đã chọn), kết quả là ô "kết quả" (dòng cũ thì lấy ghi chú sau ngày xong)."""
    executed, executed_written = task["executed"], bool(task["executed"])
    if not executed and task["chosen_option"]:
        chosen = next((option["text"] for option in task["options"] if option["number"] == task["chosen_option"]), "")
        executed = f"phương án {task['chosen_option']}: {chosen}" if chosen else ""
    outcome, outcome_written = task["outcome"] or task["finished_note"], bool(task["outcome"])
    return {"title": task["title"], "finished_day": task["finished_day"], "category": task["category"],
            "executed": executed, "executed_written": executed_written, "outcome": outcome, "outcome_written": outcome_written,
            "source": task["source"]}


def appointments_from_notebook(today):
    result = []
    for index, raw_line in enumerate(read_lines("appointments.md"), start=1):
        line = raw_line.strip()
        if not line.startswith("- "):
            continue
        leading = LEADING_DATE.match(line[2:])  # đọc trọn ngày ở đầu dòng, kể cả "thứ 7 05/12/2026"
        # lịch hẹn phải ghi đủ năm: ngày không có năm sẽ lặp lại mỗi năm, nên báo thư ký sửa thay vì đoán năm
        day = parse_day(leading.group(1), today, today) if leading and re.search(r"\d{4}", leading.group(1)) else None
        if not day:
            if re.match(r"[0-9０-９]|thứ|chủ nhật", line[2:]):  # dòng bắt đầu như một ngày mà không đọc được thì báo sửa
                result.append({"day": None, "source": source("appointments.md", index, line)})
            continue
        fields = [field.strip() for field in line[2:].split(" · ")]
        moved = "(đã dời" in line
        result.append({"day": day.isoformat(), "in_days": (day - today).days, "when": fields[0],
                       "what": fields[1] if len(fields) > 1 else "", "with": " · ".join(fields[2:]),
                       "moved": moved, "source": source("appointments.md", index, line)})
    result.sort(key=lambda item: item["day"] or "")
    return result


def schedule_today(today, now=None):
    """Việc tự chạy của một ngày: đọc lịch trong bộ não và sổ đã chạy của máy canh, chấm theo thời điểm now."""
    table_path = os.path.join(REPOSITORY, "automation/schedule/run-schedule-table.md")
    weekday_names = ["thứ 2", "thứ 3", "thứ 4", "thứ 5", "thứ 6", "thứ 7", "chủ nhật"]
    planned = []
    try:
        with open(table_path, encoding="utf-8") as handle:
            table_lines = handle.read().splitlines()
    except (OSError, UnicodeDecodeError):
        MISSING_FILES.add("automation/schedule/run-schedule-table.md")  # phiếu chấm Thị trường báo chưa kiểm được lịch
        table_lines = []
    for line in table_lines:
        match = re.match(r"^- (mỗi ngày|mỗi (thứ \d|chủ nhật)|chỉ ngày (\d{4}-\d{2}-\d{2})) (\d{2}:\d{2}) · ((?:\(đã dừng\) )?)([\w-]+)", line)
        if not match or match.group(5):
            continue
        rule, weekday, only_day, time_text, _, name = match.groups()
        if rule == "mỗi ngày" or (weekday and weekday == weekday_names[today.weekday()]) or only_day == today.isoformat():
            planned.append({"time": time_text, "name": name})
    # sổ của máy canh ghi "YYYY-MM-DD HH:MM | tên việc" theo giờ hẹn của lượt đó, nên so cả giờ lẫn tên:
    # một việc có hai lượt trong ngày thì lượt nào chưa chạy vẫn bị nhận ra
    done_today = set()
    runs_lines = read_lines(".status/schedule-runs-done")
    runs_readable = ".status/schedule-runs-done" not in MISSING_FILES
    for line in runs_lines:
        parts = [part.strip() for part in line.split("|")]
        if len(parts) == 2 and parts[0].startswith(today.isoformat()):
            done_today.add((parts[0][11:16], parts[1]))
    now = now or datetime.datetime.now()  # so bằng ngày giờ đầy đủ nên lần đọc đi qua nửa đêm vẫn chấm đúng
    # máy canh mở phiên trong vòng một phút, có thể chờ Chrome tới 10 phút: 20 phút sau giờ hẹn mới tính là quá giờ
    grace = now - datetime.timedelta(minutes=20)
    for item in planned:
        hour, minute = (int(part) for part in item["time"].split(":"))
        planned_at = datetime.datetime.combine(today, datetime.time(hour, minute))
        item["state"] = ("đã chạy" if (item["time"], item["name"]) in done_today else "chưa tới giờ" if planned_at > now
                         else "đang mở phiên" if planned_at > grace
                         else "chưa chạy" if runs_readable else "chưa rõ")
    return sorted(planned, key=lambda item: item["time"])


def brain_work_in_progress():
    rows = []
    try:
        with open(os.path.join(REPOSITORY, "status-report.md"), encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except (OSError, UnicodeDecodeError):
        return rows
    inside = False
    for index, line in enumerate(lines, start=1):
        if line.startswith("## "):
            inside = line.strip() == "## Đang làm chưa xong"
            continue
        if inside and line.startswith("| ") and not line.startswith("| Việc") and not line.startswith("|---"):
            cells = [cell.strip() for cell in line.strip("|").split(" | ")]
            if len(cells) >= 3 and not cells[1].startswith("Đã xong") and cells[2] not in ("—", "-"):
                rows.append({"title": re.sub(r"\s*\(.*$", "", cells[0]), "next": cells[2][:220],
                             "source": {"file": "status-report.md", "line": index, "text": line[:600]}})
    return rows


def market_report(today):
    tasks = tasks_from_notebook(today)
    open_tasks = [task for task in tasks if task["state"] == "open"]
    overdue = sorted([task for task in open_tasks if task["due_in_days"] is not None and task["due_in_days"] < 0], key=lambda task: task["due_in_days"])
    due_today = [task for task in open_tasks if task["due_in_days"] == 0]
    this_week = sorted([task for task in open_tasks if task["due_in_days"] is not None and 1 <= task["due_in_days"] <= 7], key=lambda task: task["due_in_days"])
    later = sorted([task for task in open_tasks if task["due_in_days"] is not None and task["due_in_days"] > 7], key=lambda task: task["due_in_days"])
    no_date = [task for task in open_tasks if task["due_in_days"] is None]
    # Khối Kết quả: việc hoàn thành trong bảy ngày gần nhất (tính cả hôm nay), việc mới xong đứng đầu
    results_start = (today - datetime.timedelta(days=6)).isoformat()
    recent_results = sorted([task_result(task) for task in tasks if task["state"] == "done" and task["finished_day"]
                             and results_start <= task["finished_day"] <= today.isoformat()],
                            key=lambda item: item["finished_day"], reverse=True)
    appointments = appointments_from_notebook(today)
    wrong_appointments = [item for item in appointments if item["day"] is None]
    appointments = [item for item in appointments if item["day"] is not None]
    upcoming = [item for item in appointments if 0 <= item["in_days"] <= 14 and not item["moved"]]
    schedule = schedule_today(today)
    missed = [item for item in schedule if item["state"] == "chưa chạy"]
    unknown = [item for item in schedule if item["state"] == "chưa rõ"]
    now = datetime.datetime.now()
    if now.hour == 0 and now.date() == today:  # giờ đầu ngày mới (cùng ngày đã chốt của lần đọc): lượt cuối ngày hôm qua chỉ đủ 20 phút chờ sau nửa đêm, vẫn phải bị nhận ra
        yesterday = today - datetime.timedelta(days=1)
        late_yesterday = [dict(item, name=f"{item['name']} (hôm qua)") for item in schedule_today(yesterday, now)
                          if item["time"] >= "23:00"]
        missed += [item for item in late_yesterday if item["state"] == "chưa chạy"]
        unknown += [item for item in late_yesterday if item["state"] == "chưa rõ"]
    problems = missing_problem("task-list.md") + missing_problem("appointments.md")
    if "automation/schedule/run-schedule-table.md" in MISSING_FILES:
        problems.append(issue("không đọc được bảng lịch tự chạy, chưa kiểm được việc tự chạy hôm nay",
                              "Mở phiên Claude kiểm tệp automation/schedule/run-schedule-table.md."))
    if missed:
        problems.append(issue("việc tự chạy quá giờ chưa chạy: " + ", ".join(item["name"] for item in missed),
                              "Mở app Claude xem phiên của việc đó; máy chưa bật thì việc sẽ chạy bù ở lần canh kế tiếp.",
                              [f"{item['time']} · {item['name']}" for item in missed]))
    if unknown:
        problems.append(issue("không đọc được sổ lịch đã chạy, chưa xác nhận được việc tự chạy",
                              "Mở phiên Claude kiểm máy canh lịch tự chạy.", [item["name"] for item in unknown]))
    wrong_due = [task for task in no_date if re.search(r"\d", task["due_text"])]
    wrong_lines = [shorten(task["source"]["text"], 120) for task in wrong_due] + [shorten(item["source"]["text"], 120) for item in wrong_appointments]
    if wrong_lines:
        problems.append(issue(f"{len(wrong_lines)} dòng việc hoặc lịch hẹn có ngày sai dạng",
                              "Thư ký tự sửa ngày theo mẫu YYYY-MM-DD khi gửi tóm tắt sáng; anh không cần làm gì.", wrong_lines))

    verdict = {"category": "Thị trường", "verdict": "Vấn đề" if problems else "Kết quả", "evidence": "",  # bằng chứng ghi ở build_report_unlocked
               "problems": problems}
    return {"verdict": verdict, "overdue": overdue, "due_today": due_today, "this_week": this_week, "later": later,
            "no_date": no_date, "recent_results": recent_results, "appointments": upcoming, "schedule": schedule,
            "brain_work": brain_work_in_progress(), "updated": file_time("task-list.md")}


# ---------- Con người ----------
def short_name(heading):
    name = re.sub(r"\s*\(.*$", "", heading).strip()
    name = re.sub(r"^(Anh|Chị|Em|Cô|Chú|Bác|Mẹ|Ông|Bà)\s+", "", name)
    name = re.sub(r",.*$", "", name).strip()
    return name


def people_report(today, open_tasks):
    lines = read_lines("contacts.md")
    people, order, current = {}, [], None
    for index, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if line.startswith("## "):
            heading = line[3:].strip()
            if heading not in people:
                people[heading] = {"name": heading, "short": short_name(heading), "notes": [], "heading_lines": []}
                order.append(heading)
            people[heading]["heading_lines"].append(index)
            current = people[heading]
            continue
        if current and line.startswith("- "):
            day = parse_day(line[:14], today, today)
            current["notes"].append({"day": day.isoformat() if day else None, "text": line[2:],
                                     "source": source("contacts.md", index, line)})
    honorifics = {"Anh", "Chị", "Em", "Cô", "Chú", "Bác", "Mẹ", "Bố", "Ông", "Bà", "Với", "Gặp", "Hỏi", "Nhắn", "Nhờ", "Cùng", "Gọi", "Mời", "Hẹn", "Báo", "Chúc", "Thăm"}
    def mentions(keyword, title):
        """Tên đứng riêng, không dính vào một tên riêng dài hơn: "Duy" trong "Khuất Duy Tiến" không phải anh Duy.
        Tên ngắn dưới ba chữ cái ("An", "Vy") chỉ khớp khi đứng ngay sau từ xưng hô hay động từ gọi tên ("Nhắn An", "chị Vy"),
        để "An toàn" không bị tính là việc của An."""
        if not keyword:
            return False
        for match in re.finditer(r"(?<!\w)" + re.escape(keyword) + r"(?!\w)", title):
            before = re.search(r"(\w+)\s+$", title[:match.start()])
            after = re.match(r"\s+(\w+)", title[match.end():])
            joined_before = before and before.group(1)[0].isupper() and before.group(1).capitalize() not in honorifics
            joined_after = after and after.group(1)[0].isupper()
            # tên ngắn: cần từ xưng hô hay động từ gọi tên đứng ngay trước ("Báo" là danh từ nên không tính),
            # và chữ sau không ghép với tên thành từ thường ("An toàn", "An ninh", "An tâm")
            if len(keyword) < 3 and (not (before and before.group(1).capitalize() in honorifics - {"Báo"})
                                     or (after and (keyword + " " + after.group(1)).lower() in SHORT_NAME_COMPOUNDS)):
                continue
            if not joined_before and not joined_after:
                return True
        return False
    all_short = {people[heading]["short"] for heading in order}
    group_patterns = [re.compile(r"(?<!\w)(" + re.escape(people[heading]["short"]) + r"\s*)(\(\s*" + re.escape(group.group(1).strip()) + r"\s*\))",
                                 re.IGNORECASE)
                      for heading in order for group in [re.search(r"\(([^)]*)\)", heading)] if group and group.group(1).strip()]
    result, duplicates = [], []
    for heading in order:
        person = people[heading]
        if len(person["heading_lines"]) > 1:
            duplicates.append({"name": heading, "lines": person["heading_lines"]})
        # dòng thư ký ghi sinh nhật, dịp đặc biệt, phương án chăm sóc không phải lần liên lạc
        days = [note["day"] for note in person["notes"] if note["day"] and not RECORD_ONLY_PATTERN.match(note["text"])]
        last_day = max(days) if days else None
        # chưa có lần liên lạc nào thì không có tin gần nhất (dòng chỉ ghi thông tin không phải tin)
        last_note = next((note for note in reversed(person["notes"]) if note["day"] == last_day and not RECORD_ONLY_PATTERN.match(note["text"])), None)
        keyword = person["short"]
        # phân biệt chữ hoa: tên người viết hoa, "Minh" không khớp "minh bạch";
        # tên dài hơn có chứa tên này cũng khớp (ví dụ "Vũ Linh" chứa "Linh") thì việc thuộc người tên dài hơn
        longer = sorted((other for other in all_short if other != keyword and keyword in other), key=len, reverse=True)
        def without_longer(title):
            """Che chỗ tên dài hơn đứng: "Gọi Minh (Khách) và nhắn Nguyễn Minh" vẫn còn một chữ Minh đứng riêng.
            Che cả nhóm trong ngoặc đứng sau tên của một mục có đúng nhóm đó: "Lan (Minh)" là nhóm của Lan, không phải người
            tên Minh; ngoặc ghi biệt danh như "Ngọc Anh (Rex)" vẫn được đọc."""
            def mask(found):
                # tên phải đứng riêng: "Nguyễn Lan (Minh)" là người khác, ngoặc đó không phải nhóm của mục Lan
                before = re.search(r"(\w+)\s+$", found.string[:found.start()])
                if before and before.group(1)[0].isupper() and before.group(1).capitalize() not in honorifics:
                    return found.group(0)
                return found.group(1) + "·" * len(found.group(2))
            for pattern in group_patterns:
                title = pattern.sub(mask, title)
            for other in longer:
                title = re.sub(r"(?<!\w)" + re.escape(other) + r"(?!\w)", lambda found: "·" * len(found.group(0)), title)
            return title
        linked = [task for task in open_tasks if mentions(keyword, without_longer(task["title"]))]
        group_match = re.search(r"\(([^)]*)\)", heading)
        # nhiều mục cùng tên khác nhóm: việc ghi rõ nhóm của mục nào ("Nhắn Minh (Khách hàng)") thì chỉ thuộc mục đó
        namesakes = [people[other] for other in order if other != heading and people[other]["short"] == keyword]
        if namesakes:
            def groups_after_name(title):
                """Nhóm trong ngoặc ngay sau tên này khi tên đứng riêng: "Nguyễn Minh (Khách)" là người khác, không phải Minh."""
                for match in re.finditer(r"(?<!\w)" + re.escape(keyword) + r"\s*\(([^)]*)\)", title):
                    before = re.search(r"(\w+)\s+$", title[:match.start()])
                    if not (before and before.group(1)[0].isupper() and before.group(1).capitalize() not in honorifics):
                        yield match.group(1)
            def names_group(other_heading, title):
                """Việc ghi đúng trọn nhóm trong ngoặc ngay sau tên: "(Khách)" không khớp "(Khách hàng)",
                và ngoặc của người khác ("hồ sơ của Lan (Khách)") không tính cho Minh."""
                group = re.search(r"\(([^)]*)\)", other_heading)
                wanted = group and " ".join(group.group(1).lower().split())
                return bool(wanted) and any(" ".join(found.lower().split()) == wanted for found in groups_after_name(title))
            linked = [task for task in linked if names_group(heading, task["title"])
                      or not any(names_group(other["name"], task["title"]) for other in namesakes)]
        result.append({"name": heading, "group": group_match.group(1) if group_match else "",
                       "note_count": len(person["notes"]), "last_day": last_day,
                       "days_since": (today - datetime.date.fromisoformat(last_day)).days if last_day else None,
                       "last_note": last_note["text"] if last_note else "", "last_source": last_note["source"] if last_note else None,
                       "open_tasks": [{"title": task["title"], "due_text": task["due_text"], "source": task["source"]} for task in linked],
                       # toàn bộ ghi chép của đối tác (David xác nhận hai lần 05/12/2026: phần Đối tác của thẻ Con người phải đủ hết về đối tác):
                       # dòng chỉ ghi thông tin (sinh nhật, dịp, phương án chăm sóc) và dòng chưa có ngày là "thông tin"; còn lại là lần làm việc
                       "notes": [{"day": note["day"], "text": re.sub(r"^\d{4}-\d{2}-\d{2}\s*·\s*", "", note["text"]),
                                  "kind": "thông tin" if not note["day"] or RECORD_ONLY_PATTERN.match(note["text"]) else "làm việc",
                                  "source": note["source"]} for note in person["notes"]],
                       "heading_source": source("contacts.md", person["heading_lines"][0], "## " + heading)})
    by_short_name = {}
    for heading in order:
        by_short_name.setdefault(re.sub(r"\s*\(.*$", "", heading).strip().lower(), []).append(heading)
    for headings in by_short_name.values():
        descriptions = [(re.search(r"\(([^)]*)\)", heading) or [None, ""])[1] for heading in headings]
        same_person = any(not description or description.startswith("bổ sung") for description in descriptions)
        if len(headings) > 1 and same_person:
            duplicates.append({"name": " và ".join(headings), "lines": [people[heading]["heading_lines"][0] for heading in headings]})
    # danh sách mọi đối tác: người liên lạc gần nhất đứng đầu, người chưa có lần liên lạc nào đứng cuối
    result.sort(key=lambda person: (person["days_since"] if person["days_since"] is not None else 99999, person["name"].lower()))

    reminders = partner_reminders(today, order, people, result)
    problems = missing_problem("contacts.md")
    if duplicates:
        problems.append(issue(f"{len(duplicates)} người bị ghi trùng mục trong danh bạ",
                              "Thư ký tự gộp các mục trùng khi gửi tóm tắt sáng; anh không cần làm gì.",
                              [item["name"] for item in duplicates]))
    counts = {kind: sum(1 for item in reminders if item["kind"] == kind) for kind in ("sinh nhật", "dịp đặc biệt", "chăm sóc lại")}
    verdict = {"category": "Con người", "verdict": "Vấn đề" if problems else "Kết quả",
               "evidence": f"{counts['sinh nhật']} sinh nhật và {counts['dịp đặc biệt']} dịp đặc biệt trong {UPCOMING_DAYS} ngày tới · {counts['chăm sóc lại']} người quá {RECONNECT_DAYS} ngày chưa liên lạc",
               "problems": problems}
    return {"verdict": verdict, "reminders": reminders, "people": result, "duplicates": duplicates,
            "birthday_known": sum(1 for heading in order if any(real_birthday(match, today) for text, _ in record_texts(heading, people[heading]["notes"])
                                                          for match in birthday_matches(text, _))),
            "updated": file_time("contacts.md")}


# Thẻ Đối tác (David xác nhận hai lần 05/12/2026): thư ký chuẩn bị giải pháp chăm sóc từng đối tác: báo ngày sinh nhật,
# báo các dịp đặc biệt của họ, nhắc chăm sóc lại mối quan hệ quá 30 ngày chưa liên lạc; mỗi lời nhắc kèm ba giải pháp, đề xuất đứng đầu.
# Dạng dòng trong contacts.md (thư ký ghi khi thấy trong tin nhắn hoặc khi David báo):
#   - YYYY-MM-DD · sinh nhật dd/mm            (hoặc "ngày sinh dd/mm/yyyy")
#   - YYYY-MM-DD · dịp <tên dịp> dd/mm        (hằng năm, ví dụ "dịp kỷ niệm ngày cưới 12/03")
#   - YYYY-MM-DD · dịp <tên dịp> YYYY-MM-DD   (một lần, ví dụ "dịp khai trương văn phòng 2026-12-20")
#   - YYYY-MM-DD · chăm sóc · phương án 1 <câu> · phương án 2 <câu> · phương án 3 <câu> · lý do đề xuất <câu>
#     (ba giải pháp thư ký viết riêng cho người đó; chưa có thì trang dùng ba giải pháp mặc định theo loại lời nhắc)
UPCOMING_DAYS, RECONNECT_DAYS = 14, 30
BIRTHDAY_PATTERN = re.compile(r"(?:sinh nhật|ngày sinh)\s+(\d{1,2})/(\d{1,2})(?:/(\d{4}))?(?![\d/])", re.IGNORECASE)
# tên dịp lấy tới ngày cuối cùng trong cùng một ô (không vượt dấu "·"): "dịp tổng kết 12/12 đội cũ 2026-12-18" là ngày 2026-12-18
OCCASION_PATTERN = re.compile(r"(?<!\w)dịp\s+([^·,]+)\s+(?:(\d{4})-(\d{2})-(\d{2})|(\d{1,2})/(\d{1,2}))(?![\d/])", re.IGNORECASE)
# dòng chỉ để ghi thông tin (sinh nhật, dịp đặc biệt, phương án chăm sóc), không tính là ngày liên lạc
# chỉ khi cả dòng đúng dạng ghi thông tin; "sinh nhật của Bình, David đã gọi chúc mừng" là lần liên lạc;
# dòng hồ sơ bắt đầu bằng "số điện thoại", "địa chỉ", "email", "ảnh chân dung" cũng chỉ là thông tin
RECORD_ONLY_PATTERN = re.compile(r"^[-*]?\s*\d{4}-\d{2}-\d{2}\s*·\s*(?:(?:sinh nhật|ngày sinh)\s+\d{1,2}/\d{1,2}(?:/\d{4})?\s*$"
                                 r"|dịp\s+[^·,]+\s+(?:\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2})\s*$|chăm sóc\s*·"
                                 r"|(?:số điện thoại|địa chỉ|email|ảnh chân dung)\b)", re.IGNORECASE)
# chữ ghép với tên ngắn thành từ thường: "An toàn" không phải việc của An
# chỉ giữ từ ghép không đứng đầu một từ ghép khác hay gặp ("bình luận", "vui vẻ", "sinh nhật" làm "An bình luận" mơ hồ)
SHORT_NAME_COMPOUNDS = {"an toàn", "an ninh", "an khang", "an nhàn", "an cư", "an ủi", "an phận", "an dưỡng", "an táng"}
# dòng hồ sơ chỉ là thông tin liên hệ: không đọc ngày sinh hay dịp đặc biệt từ dòng này
PROFILE_LINE_PATTERN = re.compile(r"^[-*]?\s*\d{4}-\d{2}-\d{2}\s*·\s*(?:số điện thoại|địa chỉ|email|ảnh chân dung)\b", re.IGNORECASE)


def is_care_line(text):
    """Dòng phương án chăm sóc: câu trong phương án có thể nhắc ngày, không phải ngày sinh hay ngày của dịp."""
    return "chăm sóc" in [field.strip() for field in text.split(" · ")]
DEFAULT_CARE = {
    "sinh nhật": (["Nhắn chúc mừng sinh nhật bằng lời riêng, nhắc một kỷ niệm hoặc việc chung gần nhất, kèm món quà nhỏ gửi tận nơi",
                   "Gọi điện chúc mừng vào buổi sáng ngày sinh nhật",
                   "Hẹn cà phê hoặc bữa ăn trong tuần sinh nhật để chúc trực tiếp"],
                  "lời chúc riêng kèm quà nhỏ cho thấy anh nhớ tới họ, tốn ít thời gian mà giữ quan hệ lâu"),
    "dịp đặc biệt": (["Nhắn chúc mừng đúng ngày, gọi đúng tên dịp của họ",
                      "Gửi hoa hoặc quà nhỏ tới đúng ngày",
                      "Gọi điện hỏi thăm sau dịp đó vài ngày"],
                     "chúc đúng ngày, đúng tên dịp là cách đơn giản nhất cho thấy anh quan tâm"),
    "chăm sóc lại": (["Nhắn một câu hỏi thăm gắn với điều mới nhất anh biết về họ, không kèm lời nhờ việc",
                      "Gọi điện ngắn khoảng năm phút hỏi thăm sức khoẻ và công việc",
                      "Hẹn cà phê khi tiện đường, hoặc gửi một bài viết hay tài liệu hữu ích cho việc của họ"],
                     "một câu hỏi thăm không kèm lời nhờ việc nối lại quan hệ nhẹ nhàng nhất"),
}


def next_yearly_day(day, month, today):
    """Ngày gần nhất từ hôm nay trở đi có ngày và tháng này; 29/02 năm không nhuận tính là 28/02; ngày không có thật như 31/11 thì bỏ."""
    if not 1 <= month <= 12 or not 1 <= day <= calendar.monthrange(2024, month)[1]:
        return None
    for year in (today.year, today.year + 1):
        try:
            candidate = datetime.date(year, month, min(day, calendar.monthrange(year, month)[1]))
        except ValueError:
            return None
        if candidate >= today:
            return candidate
    return None


def real_birthday(match, today):
    """Ngày sinh có thật: ngày và tháng tồn tại; có năm thì năm từ 1900 tới năm nay và năm đó có ngày này (29/02/2001 không có)."""
    day, month = int(match.group(1)), int(match.group(2))
    if not 1 <= month <= 12 or not 1 <= day <= calendar.monthrange(2024, month)[1]:
        return False
    if match.group(3):
        year = int(match.group(3))
        if not 1900 <= year <= today.year:
            return False
        try:
            datetime.date(year, month, day)
        except ValueError:
            return False
    return True


def record_texts(heading, notes):
    """Nơi đọc ngày sinh và dịp: tên mục và dòng đúng trọn dạng thư ký ghi; câu kể chuyện có ngày ("đã gọi nhắc sinh nhật 01/12
    của bạn cùng nhóm") và câu trong phương án chăm sóc không phải ngày của đối tác."""
    return [(heading, None)] + [(note["text"], note) for note in notes
                                if RECORD_ONLY_PATTERN.match(note["text"]) and not is_care_line(note["text"])
                                and not PROFILE_LINE_PATTERN.match(note["text"])]


def birthday_matches(text, note):
    """Ngày sinh trong tên mục, hoặc dòng bắt đầu bằng "sinh nhật"/"ngày sinh"; dòng dịp có chữ sinh nhật trong tên dịp
    ("dịp kỷ niệm sinh nhật 12/12 của đội 18/12") không phải ngày sinh của đối tác."""
    if note is None:
        return list(BIRTHDAY_PATTERN.finditer(text))
    match = BIRTHDAY_PATTERN.match(re.sub(r"^[-*]?\s*\d{4}-\d{2}-\d{2}\s*·\s*", "", text))
    return [match] if match else []


def written_care(person_notes):
    """Ba giải pháp thư ký viết riêng cho người đó (dòng "chăm sóc" mới nhất), nếu có."""
    for note in reversed(person_notes):
        fields = [field.strip() for field in note["text"].split(" · ")]
        if "chăm sóc" in fields:
            options, reason, _ = task_options(fields)
            # chỉ dùng khi đủ ba giải pháp, có phương án 1 là đề xuất; thiếu thì dùng bộ mặc định
            if {option["number"] for option in options} >= {1, 2, 3}:
                return options, reason
    return None


def partner_reminders(today, order, people, result):
    reminders = []
    by_heading = {person["name"]: person for person in result}
    for heading in order:
        notes = people[heading]["notes"]
        texts = record_texts(heading, notes)
        found = {}
        # ngày sinh ghi sau cùng là ngày đúng (thư ký sửa thì ghi dòng mới); ngày sinh cũ không tạo lời nhắc
        birthdays = [(match, note) for text, note in texts for match in birthday_matches(text, note) if real_birthday(match, today)]
        if birthdays:
            match, note = birthdays[-1]
            day = next_yearly_day(int(match.group(1)), int(match.group(2)), today)
            if day and (day - today).days <= UPCOMING_DAYS:
                age = f", tròn {day.year - int(match.group(3))} tuổi" if match.group(3) else ""
                found[("sinh nhật", "")] = {"kind": "sinh nhật", "occasion": "sinh nhật" + age, "day": day, "note": note}
        for text, note in texts:
            for match in OCCASION_PATTERN.finditer(text):
                name = match.group(1).strip()
                try:
                    day = (datetime.date(int(match.group(2)), int(match.group(3)), int(match.group(4))) if match.group(2)
                           else next_yearly_day(int(match.group(5)), int(match.group(6)), today))
                except ValueError:
                    day = None
                if day and 0 <= (day - today).days <= UPCOMING_DAYS:
                    found[("dịp đặc biệt", name.lower(), day)] = {"kind": "dịp đặc biệt", "occasion": name, "day": day, "note": note}
        person = by_heading[heading]
        if person["days_since"] is not None and person["days_since"] > RECONNECT_DAYS:
            found[("chăm sóc lại", "")] = {"kind": "chăm sóc lại", "occasion": f"{person['days_since']} ngày chưa liên lạc", "day": None,
                                         "note": None}
        custom = written_care(notes)
        for item in found.values():
            options, reason = custom if custom else ([{"number": index + 1, "text": text} for index, text in enumerate(DEFAULT_CARE[item["kind"]][0])],
                                                     DEFAULT_CARE[item["kind"]][1])
            in_days = (item["day"] - today).days if item["day"] else None
            reminders.append({"kind": item["kind"], "name": heading, "occasion": item["occasion"],
                              "day": item["day"].isoformat() if item["day"] else None, "in_days": in_days,
                              "options": options, "option_reason": reason, "options_written": bool(custom),
                              "note_count": person["note_count"], "days_since": person["days_since"],
                              "last_day": person["last_day"], "last_note": person["last_note"],
                              "source": item["note"]["source"] if item["note"] else person["last_source"]})
    kind_order = {"sinh nhật": 0, "dịp đặc biệt": 0, "chăm sóc lại": 1}
    # sinh nhật và dịp đặc biệt gần ngày đứng đầu; người cần chăm sóc lại thì quan hệ gần (nhiều ghi chép) đứng đầu
    reminders.sort(key=lambda item: (kind_order[item["kind"]], item["in_days"] if item["in_days"] is not None else 0, -item["note_count"]))
    return reminders


# ---------- Con người · phần David Cường ----------
# Thẻ Con người, phần trên là David Cường (David xác nhận hai lần 06/12/2026): chính David theo vòng gốc Vấn đề, Giải pháp, Kết quả,
# đọc từ nhật ký (work-log/<YYYY-MM>.md) và sổ kiến thức (knowledge.md) của thư ký. Trang chỉ đọc, không ghi sổ.
# Khối Vấn đề: ít nhất ba đêm trong bảy đêm gần nhất ngủ sau 0 giờ; ngày có ghi phản ứng cơ thể; thói quen đang theo dõi quá ba ngày
# chưa được báo; sáng thứ Sáu chưa báo cân nặng và vòng bụng. Khối Kết quả: số liệu bảy ngày gần nhất.
# Đây là lời khuyên lối sống, không chẩn đoán (automation/notebook-bot/bot-rules/eating-habits.md).
HABIT_START, HABIT_TARGET_DAYS = datetime.date(2026, 11, 1), 66  # mốc hình thành thói quen 66 ngày (thư ký nhắc từ 01/11/2026)
BODY_BASELINE = {"day": datetime.date(2026, 11, 14), "weight": 65.0, "waist": 80.0}  # mốc đo thể trạng 14/11/2026 trong luật thư ký
LATE_NIGHTS_LIMIT, HABIT_SILENT_DAYS = 3, 3
# Năm thói quen đang theo dõi; mỗi thói quen là các cụm chữ thư ký hay ghi trong nhật ký
HABITS = [
    ("thiền", re.compile(r"(?<!\w)thiền(?!\w)", re.IGNORECASE)),
    ("vận động", re.compile(r"(?<!\w)(?:chống đẩy|đi bộ|chạy bộ|vận động|tập thể dục|tập gym|đạp xe|bơi|plank|gập bụng)(?!\w)", re.IGNORECASE)),
    ("đọc sách", re.compile(r"(?<!\w)(?:đọc sách|đọc \d+ trang|đọc được \d+ trang)(?!\w)", re.IGNORECASE)),
    ("ăn uống", re.compile(r"(?<!\w)(?:ăn uống|bữa (?:sáng|trưa|tối|ăn|đầu tiên|thứ \d)|ăn (?:sáng|trưa|tối|cơm|bún|phở|mì|cháo|bánh|\d+ quả|\d+ bát|\d+ bữa|1 quả|một quả|đủ bữa))(?!\w)", re.IGNORECASE)),
    ("viết sổ", re.compile(r"(?<!\w)(?:viết sổ|viết nhật ký|viết tay|viết sổ tay)(?!\w)", re.IGNORECASE)),
]
# Chất kích thích; "trà" phân biệt chữ hoa để tên riêng như "Trà Opic" không bị tính
STIMULANTS = [
    ("cà phê", re.compile(r"(?<!\w)(?:cà phê|cafe|cafê|cà-phê|coffee)(?!\w)", re.IGNORECASE)),
    ("thuốc lá", re.compile(r"(?<!\w)(?:thuốc lá|hút thuốc|hút \d+ điếu|hút một điếu|\d+ điếu|điếu thuốc|điếu thứ)(?!\w)", re.IGNORECASE)),
    ("trà", re.compile(r"(?<!\w)(?:trà|Trà(?=\s*:?\s+(?:mạn|đá|xanh|sen|chanh|nóng|ly|cốc|chén|một|\d)))(?!\w)")),  # "Trà" viết hoa đứng riêng thường là tên người
    ("bia, rượu", re.compile(r"(?<!\w)(?:bia|rượu|nhậu)(?!\w)", re.IGNORECASE)),
]
# vế so sánh hay ý định ("so với cà phê", "muốn bớt rượu bia") không phải lần dùng thật
STIMULANT_NOT_USE = re.compile(r"(?<!\w)(?<!ổn )(?<!quy )(?<!quyết )(?<!trở )(?:so với|muốn|bớt|định|nên|nếu|sẽ|mỗi lần|thường xuyên)(?!\w)", re.IGNORECASE)  # chỉ xét phần trước từ khoá trong cùng vế
HABIT_NOT_DONE = re.compile(r"(?<!\w)(?<!ổn )(?<!quy )(?<!quyết )(?<!trở )(?:muốn|định|sẽ|nên|nếu|kế hoạch|dự định)(?!\w)", re.IGNORECASE)  # ý định chưa phải đã làm
BODY_REACTION = re.compile(r"(?<!\w)(?:(?:ra |đổ )?mồ hôi tay(?: chân)?|ra mồ hôi|đổ mồ hôi|tim đập nhanh|tim đập nhiều|rát cổ họng|rát họng|đau cổ họng|nôn nao|người run)(?!\w)",
                           re.IGNORECASE)
NEGATION = re.compile(r"(?<!\w)(?:không(?!\s+(?:chỉ|những))|chưa|chẳng(?!\s+những)|bỏ|hết)(?!\w)", re.IGNORECASE)  # "không chỉ … mà còn" là khẳng định
LOG_LINE = re.compile(r"^- (\d{4}-\d{2}-\d{2})(?:\s*→\s*(\d{4}-\d{2}-\d{2}))?(?:\s+(\d{1,2}):(\d{2}))?[^·]*·\s*(.*)$")
TIME_TEXT = r"(\d{1,2})(?::(\d{2})|h(\d{2})?)(?!\d)"
BEDTIME = re.compile(r"(?<!\w)(?:đi )?ngủ(?! trưa)(?:\s*:)?(?:\s+(?:lúc|khoảng|từ|vào))*\s+" + TIME_TEXT, re.IGNORECASE)
WAKE = re.compile(r"(?<!\w)(?:thức dậy|ngủ dậy|dậy|tự tỉnh|tỉnh dậy)(?:\s+(?:lúc|khoảng|vào))*\s+" + TIME_TEXT, re.IGNORECASE)
NIGHT_DAY = re.compile(r"(?<!\w)đêm\s+(?:hôm\s+)?(\d{1,2})/(\d{1,2})(?![\d/])", re.IGNORECASE)
BODY_MEASURE = re.compile(r"^- (\d{4}-\d{2}-\d{2})\s*·\s*Đo thể trạng:\s*([\d.,]+)\s*kg,\s*bụng\s*([\d.,]+)\s*cm", re.IGNORECASE)
SLEEP_LABEL = re.compile(r"(?<!\w)giấc ngủ\s*:", re.IGNORECASE)  # mẫu thư ký "Giấc ngủ: ngủ HH:MM đêm dd/mm · dậy HH:MM"
PLAN_LABEL = re.compile(r"(?<!\w)(?:kế hoạch|dự định)[^:·]{0,30}:", re.IGNORECASE)  # "Kế hoạch hôm nay: …"
AFTER_NEGATION = re.compile(r"\s*:?\s*(?:chưa|không)(?!\s+(?:chỉ|những))(?!\w)", re.IGNORECASE)  # "Đọc sách: chưa"
ALL_HABITS_LINE = re.compile(r"đầy đủ (?:tất cả|hết) (?:các )?thói quen", re.IGNORECASE)


def clauses(text):
    """Chia câu nhật ký thành từng vế (dấu phẩy, chấm phẩy, chấm, chấm than, dấu cộng) để chữ "không" chỉ phủ định vế của nó."""
    return [part for part in re.split(r"[,;.!?+·]|\s→\s|\s-\s", text) if part.strip()]


def blocked_before(text, start):
    """Phần trước vị trí start trong cùng vế có phủ định hay ý định ("chưa dậy lúc 07:00", "muốn làm đầy đủ các thói quen") thì không phải việc đã xảy ra."""
    before = re.split(r"[,;.!?+·]|\s→\s|\s-\s", text[:start])[-1]
    return bool(NEGATION.search(before) or HABIT_NOT_DONE.search(before))


def mentioned(pattern, text, extra_exclude=None):
    """Có vế nào nhắc tới cụm chữ mà không bị phủ định hay loại trừ ở phần trước nó trong cùng vế ("không hút thuốc", "muốn bớt bia");
    phần sau cụm chữ không xét, nên "uống cà phê ít hơn hôm qua" vẫn tính là đã dùng."""
    for part in clauses(text):
        for match in pattern.finditer(part):
            before = part[:match.start()]
            if NEGATION.search(before) or AFTER_NEGATION.match(part[match.end():]):  # "không hút thuốc", "Cà phê: chưa"
                continue
            if extra_exclude and extra_exclude.search(before):
                continue
            return True
    return False


def habit_state(pattern, text):
    """Một thói quen trong dòng nhật ký: "done" khi đã làm, "not done" khi báo chưa làm (phủ định trước tên, hoặc "Đọc sách: chưa" sau tên),
    None khi không nhắc hay chỉ là ý định."""
    state = None
    for part in clauses(text):
        for match in pattern.finditer(part):
            before, after = part[:match.start()], part[match.end():]
            if HABIT_NOT_DONE.search(before):
                continue
            if NEGATION.search(before) or AFTER_NEGATION.match(after):
                state = state or "not done"
            else:
                return "done"
    return state


def clock(match):
    """Giờ và phút từ một cụm giờ ("22:30", "2h", "2h30"); giờ không có thật thì trả None."""
    hour = int(match.group(1))
    minute = int(match.group(2) or match.group(3) or 0)
    return (hour, minute) if hour < 24 and minute < 60 else None


def log_entries(today):
    """Các dòng nhật ký có ngày, từ mọi tệp work-log/<YYYY-MM>.md; dòng sai dạng thì bỏ qua (nhật ký là lời kể tự do)."""
    directory = notebook_path("work-log")
    try:
        names = sorted(name for name in os.listdir(directory) if re.fullmatch(r"\d{4}-\d{2}\.md", name)) if directory else []
    except OSError:
        names = []
    if not names:
        MISSING_FILES.add("work-log")
    entries = []
    for name in names:
        relative = os.path.join("work-log", name)
        for index, line in enumerate(read_lines(relative), start=1):
            match = LOG_LINE.match(line.strip())
            if not match:
                continue
            try:
                day = datetime.date.fromisoformat(match.group(1))
                end = datetime.date.fromisoformat(match.group(2)) if match.group(2) else day
            except ValueError:
                continue
            if day > today or end < day or day.year < 2000:  # năm lạ là dòng sai dạng; chặn cả khoảng ngày quá dài
                continue
            entries.append({"day": day, "end": min(end, today), "range": end != day, "text": match.group(5),
                            "hour": int(match.group(3)) if match.group(3) else None,
                            "source": source(relative, index, line.strip())})
    return entries


def sleep_records(entries):
    """Giờ ngủ theo đêm và giờ dậy theo ngày. Đêm của một giờ ngủ: ngày ghi rõ ("đêm 05/12", "22:30 (11/11)"); không ghi thì giờ ngủ
    từ 0 giờ tới trước 12 giờ trưa là đêm hôm trước của ngày ghi dòng, giờ ngủ từ 12 giờ trưa trở đi là đêm của chính ngày ghi dòng."""
    nights, wakes = {}, {}
    for entry in entries:
        if entry["range"]:
            continue
        text = entry["text"]
        bed_marks = []
        for match in BEDTIME.finditer(text):
            time_of_bed = clock(match)
            if not time_of_bed or blocked_before(text, match.start()):
                continue
            clause_rest = re.split(r"[,;.!?+·]|\s→\s|\s-\s", text[match.end():])[0]  # ngày ghi rõ chỉ lấy trong chính vế của giờ ngủ
            explicit = re.match(r"\s*\((\d{1,2})/(\d{1,2})\)", text[match.end():]) or NIGHT_DAY.search(clause_rest)
            night = parse_day(f"{explicit.group(1)}/{explicit.group(2)}", entry["day"], entry["day"]) if explicit else None
            if night is None or night > entry["day"]:
                explicit = None
                night = entry["day"] - datetime.timedelta(days=1) if time_of_bed[0] < 12 else entry["day"]
            nights[night] = {"time": time_of_bed, "late": time_of_bed < (12, 0) and time_of_bed != (0, 0),  # sau 0 giờ; dòng ghi sau cùng là đúng
                             "source": entry["source"]}
            bed_marks.append((match.start(), night if explicit else None))
        for match in WAKE.finditer(text):
            stated_night = next((night for position, night in reversed(bed_marks) if position < match.start()), None)  # giờ ngủ gần nhất phía trước
            time_of_wake = clock(match)
            if time_of_wake and (time_of_wake[0] >= 3 or SLEEP_LABEL.search(text)) and not blocked_before(text, match.start()):  # thức giấc trước 3 giờ là giữa đêm, trừ dòng "Giấc ngủ:" theo luật thư ký
                wake_day = stated_night + datetime.timedelta(days=1) if stated_night else entry["day"]  # dậy sáng hôm sau của đêm ghi rõ
                wakes[wake_day] = {"time": time_of_wake, "source": entry["source"]}
    return nights, wakes


def average_clock(times, evening):
    """Giờ trung bình; giờ ngủ tính lệch qua nửa đêm (01:00 sau 23:00) để trung bình không rơi vào giữa trưa."""
    if not times:
        return None
    minutes = [hour * 60 + minute + (24 * 60 if evening and hour < 12 else 0) for hour, minute in times]
    mean = round(sum(minutes) / len(minutes)) % (24 * 60)
    return f"{mean // 60:02d}:{mean % 60:02d}"


def body_measurements(today):
    result = []
    for index, line in enumerate(read_lines("knowledge.md"), start=1):
        match = BODY_MEASURE.match(line.strip())
        if not match:
            continue
        try:
            day = datetime.date.fromisoformat(match.group(1))
            weight, waist = float(match.group(2).replace(",", ".")), float(match.group(3).replace(",", "."))
        except ValueError:
            continue
        if day > today or not (20 <= weight <= 300 and 30 <= waist <= 250):  # số đo tương lai hoặc không có thật thì bỏ, để trang không hỏng
            continue
        result.append({"day": day, "weight": weight, "waist": waist, "source": source("knowledge.md", index, line.strip())})
    result.sort(key=lambda item: item["day"])
    return result


def number_text(value):
    return (f"{value:.1f}".rstrip("0").rstrip(".")).replace(".", ",")


def self_problem(kind, text, detail, options, reason, sources):
    return {"kind": kind, "text": text, "detail": detail, "options": [{"number": index + 1, "text": option} for index, option in enumerate(options)],
            "option_reason": reason, "sources": sources}


def self_report(today, now=None):
    now = now or datetime.datetime.now()
    entries = log_entries(today)
    for entry in entries:  # phần từ nhãn kế hoạch trở đi là ý định, không phải kết quả; vế trước nhãn vẫn giữ
        plan = PLAN_LABEL.search(entry["text"])
        if plan:
            entry["text"] = entry["text"][:plan.start()]
    week = [today - datetime.timedelta(days=offset) for offset in range(6, -1, -1)]  # bảy ngày gần nhất, tính cả hôm nay
    nights_window = [today - datetime.timedelta(days=offset) for offset in range(7, 0, -1)]  # bảy đêm gần nhất, đêm qua là đêm cuối
    nights, wakes = sleep_records(entries)
    problems = []

    late = [night for night in nights_window if night in nights and nights[night]["late"]]
    if len(late) >= LATE_NIGHTS_LIMIT:
        problems.append(self_problem(
            "late-sleep", f"{len(late)} trong bảy đêm gần nhất ngủ sau 0 giờ",
            [f"đêm {night.strftime('%d/%m')}: ngủ lúc {nights[night]['time'][0]:02d}:{nights[night]['time'][1]:02d}" for night in late],
            ["Tối nay bỏ máy tính và điện thoại lúc 21 giờ, viết sổ hoặc đọc sách, lên giường trước 22 giờ 30",
             "Ghi ý tưởng nảy ra ban đêm vào sổ đặt cạnh giường rồi ngủ, sáng hôm sau mới làm",
             "Thử dậy 4 giờ sáng làm việc yên tĩnh như anh muốn, để buổi tối buồn ngủ sớm hơn"],
            "nhật ký ghi khi anh bỏ thiết bị từ 19 giờ rồi viết và đọc sách thì ngủ ngon, liền mạch",
            [nights[night]["source"] for night in late]))

    reactions = [(entry["day"], entry) for entry in entries if entry["day"] in week and not entry["range"]
                 and mentioned(BODY_REACTION, entry["text"], re.compile(r"đỡ|bớt", re.IGNORECASE))]
    if reactions:
        reaction_days = sorted({day for day, _ in reactions})
        problems.append(self_problem(
            "body-reaction", f"{len(reaction_days)} ngày trong bảy ngày gần nhất có ghi phản ứng cơ thể",
            [f"{day.strftime('%d/%m')}: {shorten(entry['text'], 140)}" for day, entry in reactions],
            ["Bảy ngày tới chỉ dùng trà mạn loãng trước 14 giờ thay cho cà phê, không hút thuốc, rồi báo thư ký tay có còn ra mồ hôi không",
             "Ăn sáng và uống một cốc nước trước khi dùng cà phê hay trà, uống đủ khoảng 2 lít nước mỗi ngày",
             "Nếu vẫn ra mồ hôi tay nhiều ngày liền khi không dùng chất kích thích, đặt lịch khám sức khoẻ tổng quát để bác sĩ kiểm tra"],
            "sổ kiến thức ghi cơ thể anh phản ứng rất rõ với chất kích thích, và trà mạn làm anh tỉnh táo mà ít bồn chồn hơn cà phê",
            [entry["source"] for _, entry in reactions]))

    habit_days = {name: set() for name, _ in HABITS}
    habit_sources = {name: None for name, _ in HABITS}
    habit_reports = {name: set() for name, _ in HABITS}  # ngày có báo thói quen nhưng chưa làm
    for entry in entries:
        all_habits = ALL_HABITS_LINE.search(entry["text"])
        if all_habits and not blocked_before(entry["text"], all_habits.start()):
            span = (entry["end"] - entry["day"]).days
            for name, _ in HABITS:
                habit_days[name].update(entry["day"] + datetime.timedelta(days=offset) for offset in range(span + 1))
                habit_sources[name] = entry["source"]
            continue
        if entry["range"]:
            continue
        for name, pattern in HABITS:
            state = habit_state(pattern, entry["text"])
            if state == "done":
                habit_days[name].add(entry["day"])
            elif state == "not done":
                habit_reports[name].add(entry["day"])  # báo "chưa đọc sách" là đã báo, chỉ không cộng ngày thực hiện
            if state:
                habit_sources[name] = entry["source"]
    silent = []
    for name, _ in HABITS:
        reported = habit_days[name] | habit_reports[name]
        last = max(reported) if reported else None
        if last is None or (today - last).days > HABIT_SILENT_DAYS:
            silent.append((name, last))
    if silent:
        problems.append(self_problem(
            "silent-habits", f"{len(silent)} thói quen quá ba ngày chưa được báo",
            [f"{name}: " + (f"lần báo gần nhất {last.strftime('%d/%m')} ({(today - last).days} ngày trước)" if last else "chưa có lần báo nào trong nhật ký")
             for name, last in silent],
            ["Tối nay trả lời lần hỏi thăm 19 giờ của thư ký một dòng gọn cho đủ năm thói quen, ví dụ \"thiền 10 phút, đi bộ, đọc 10 trang, ăn 3 bữa, viết sổ\"",
             "Chọn một thói quen dễ nhất làm lại ngay hôm nay rồi báo thư ký, quay lại nhịp bằng việc nhỏ nhất",
             "Thói quen nào không còn muốn giữ thì nhắn thư ký bỏ khỏi danh sách theo dõi"],
            "một dòng báo mỗi tối giữ số liệu đúng mà tốn ít thời gian nhất",
            [habit_sources[name] for name, _ in silent if habit_sources[name]]))

    measurements = body_measurements(today)
    friday = today - datetime.timedelta(days=(today.weekday() - 4) % 7)
    if friday == today and now.hour < 12:  # sáng thứ Sáu chưa hết thì chưa tính là thiếu
        friday -= datetime.timedelta(days=7)
    if not any(item["day"] >= friday for item in measurements):
        last = measurements[-1] if measurements else None
        problems.append(self_problem(
            "body-measure", f"sáng thứ Sáu {friday.strftime('%d/%m')} chưa báo cân nặng và vòng bụng",
            [f"lần đo gần nhất {last['day'].strftime('%d/%m')}: {number_text(last['weight'])} kg, bụng {number_text(last['waist'])} cm" if last
             else f"chưa có lần đo nào trong sổ kiến thức; mốc {BODY_BASELINE['day'].strftime('%d/%m')}: {number_text(BODY_BASELINE['weight'])} kg, bụng {number_text(BODY_BASELINE['waist'])} cm"],
            ["Sáng mai sau khi đi vệ sinh, trước khi ăn, cân và đo vòng bụng ngang rốn rồi nhắn thư ký \"cân X kg, bụng Y cm\"",
             "Đo đúng sáng thứ Sáu tới, lúc thư ký nhắc 07:30",
             "Để cân và thước dây cạnh chỗ đánh răng để đo ngay khi vừa dậy"],
            "số đo đều đặn mỗi tuần mới so được với mốc và thấy thay đổi thật",
            [last["source"]] if last else []))

    week_nights = [nights[night]["time"] for night in nights_window if night in nights]
    week_wakes = [wakes[day]["time"] for day in week if day in wakes]
    stimulant_days = {name: sorted({entry["day"] for entry in entries if entry["day"] in week and not entry["range"]
                                    and mentioned(pattern, entry["text"], STIMULANT_NOT_USE)}) for name, pattern in STIMULANTS}
    last_measure = measurements[-1] if measurements else None
    body = {"baseline": {"day": BODY_BASELINE["day"].isoformat(), "weight": BODY_BASELINE["weight"], "waist": BODY_BASELINE["waist"]},
            "last": {"day": last_measure["day"].isoformat(), "weight": last_measure["weight"], "waist": last_measure["waist"],
                     "source": last_measure["source"]} if last_measure else None}
    target_day = HABIT_START + datetime.timedelta(days=HABIT_TARGET_DAYS - 1)
    progress = [{"name": name, "days": len({day for day in habit_days[name] if HABIT_START <= day <= min(today, target_day)}), "target": HABIT_TARGET_DAYS,
                 "week_days": len({day for day in habit_days[name] if day in week})} for name, _ in HABITS]
    results = {
        "sleep": {"bedtime": average_clock(week_nights, True), "wake": average_clock(week_wakes, False),
                  "nights": len(week_nights), "wake_days": len(week_wakes), "late_nights": len(late)},
        "habits": progress,
        "stimulants": [{"name": name, "days": len(days), "day_list": [day.isoformat() for day in days]} for name, days in stimulant_days.items()],
        "body": body,
        "habit_target_day": target_day.isoformat(),
        "habit_days_left": max(0, (target_day - today).days),
    }
    if not entries:
        problems.insert(0, self_problem("missing-log", "chưa đọc được nhật ký của thư ký (work-log), chưa đủ dữ liệu về anh",
                                        [], ["Nhắn thư ký kiểm tra thư mục work-log trong sổ nhớ", "Mở lại máy chủ trang tổng",
                                             "Báo thư ký giấc ngủ và thói quen hôm nay để có dòng nhật ký đầu tiên"],
                                        "nhật ký là nguồn duy nhất của phần David Cường", []))
    return {"problems": problems, "results": results, "updated": file_time("knowledge.md")}


# ---------- Hôm nay ----------
def alerts(today):
    result = []
    messages_directory = notebook_path("messages")
    try:
        digests = sorted(name for name in os.listdir(messages_directory) if name.startswith("digest-") and name.endswith(".md")) if messages_directory else []
    except OSError:
        digests = []
    if digests:
        latest = digests[-1]
        relative = os.path.join("messages", latest)
        lines = read_lines(relative)
        if relative in MISSING_FILES:  # có tên tệp nhưng không đọc được thì chưa xác nhận được bản tổng hợp
            result.append({"text": f"Không đọc được bản tổng hợp tin {latest[15:17]}/{latest[12:14]}, chưa xác nhận được tin của ai cần xử lý", "source": None})
        for index, line in enumerate(lines, start=1):
            if line.startswith("UNREADABLE-CHROME: "):
                result.append({"text": f"Tiện ích Claude in Chrome chưa nối khi đọc {line.split(': ', 1)[1]} (bản tổng hợp tin {latest[15:17]}/{latest[12:14]}): mở Chrome, bấm biểu tượng tiện ích Claude", "source": source("messages/" + latest, index, line)})
            elif line.startswith("UNREADABLE: "):
                result.append({"text": f"{line.split(': ', 1)[1]} cần anh đăng nhập lại trên Chrome (theo bản tổng hợp tin {latest[15:17]}/{latest[12:14]}; đã đăng nhập thì bản tổng hợp kế tiếp sẽ hết dòng này)", "source": source("messages/" + latest, index, line)})
        if not latest.startswith(f"digest-{today.isoformat()}") and datetime.datetime.now().hour >= 9:
            result.append({"text": f"Chưa có bản tổng hợp tin hôm nay (bản mới nhất: {latest[7:17]})", "source": None})
    elif datetime.datetime.now().hour >= 9:  # thư mục tin trống hoặc không đọc được cũng là chưa có bản hôm nay
        result.append({"text": "Chưa có bản tổng hợp tin hôm nay (không thấy bản tổng hợp tin nào trong sổ)", "source": None})
    return result


class ReportBusy(Exception):
    """Lượt lập báo cáo trước chưa xong sau 10 giây: trả lỗi ngay thay vì xếp thêm luồng chờ."""


def build_report(wait_seconds=None):
    if not REPORT_LOCK.acquire(timeout=-1 if wait_seconds is None else wait_seconds):
        raise ReportBusy("lượt đọc sổ trước chưa xong")
    try:
        MISSING_FILES.clear()
        return build_report_unlocked()
    finally:
        REPORT_LOCK.release()


def build_report_unlocked():
    version = change_signature()  # lấy dấu trước khi đọc: thư ký ghi giữa chừng thì dấu mới khác dấu này, trang sẽ đọc lại
    today = datetime.date.today()
    finance = finance_report(today)
    market = market_report(today)
    open_tasks = market["overdue"] + market["due_today"] + market["this_week"] + market["later"] + market["no_date"]
    people = people_report(today, open_tasks)
    people["self"] = self_report(today)
    people["verdict"]["evidence"] = f"David Cường: {len(people['self']['problems'])} vấn đề · Đối tác: " + people["verdict"]["evidence"]
    if people["self"]["problems"]:
        people["verdict"]["verdict"] = "Vấn đề"
    message_alerts = alerts(today)
    # Mọi việc của sổ (cả việc phạm trù Tài chính, Con người) và cảnh báo của bản tổng hợp tin nằm ở khối Vấn đề, Kết quả của thẻ
    # Thị trường (David xác nhận hai lần 05/12/2026). Phần David Cường của thẻ Con người có vòng Vấn đề, Giải pháp, Kết quả riêng về
    # chính David, đọc từ nhật ký và sổ kiến thức (David xác nhận hai lần 06/12/2026).
    market["verdict"]["problems"] += [issue(alert["text"], "Làm đúng việc ghi trong câu; bản tổng hợp tin kế tiếp sẽ tự hết dòng này.",
                                            [alert["source"]["text"]] if alert["source"] else []) for alert in message_alerts]
    market["tasks"], overdue_problems = category_tasks(market)
    market["results"] = market["recent_results"]
    market["verdict"]["problems"] = overdue_problems + market["verdict"]["problems"]
    now_tasks = next((group["tasks"] for group in market["tasks"]["groups"] if group["name"] == "Làm ngay"), [])
    other_problems = [problem for problem in market["verdict"]["problems"] if problem.get("kind") != "overdue-tasks"]
    market["verdict"]["problem_count"] = len(other_problems) + len(now_tasks)
    market["verdict"]["verdict"] = "Vấn đề" if market["verdict"]["problem_count"] else "Kết quả"
    market["verdict"]["evidence"] = (f"{len(open_tasks)} việc đang mở · {len(market['due_today'])} tới hạn hôm nay · {len(market['this_week'])} trong 7 ngày"
                                     f" · xong {len(market['recent_results'])} việc trong 7 ngày gần nhất")
    # Thẻ Tài chính chỉ nhập, xuất, tồn; phiếu chấm của thẻ Tài chính và phần Đối tác chỉ để thư ký sửa sổ; vấn đề của phần David Cường đi riêng
    for part in (finance, people):
        part["verdict"]["problem_count"] = len(part["verdict"]["problems"])
    appointments_today = [item for item in market["appointments"] if item["in_days"] in (0, 1)]
    debts_soon = [record for record in finance["debts"] if record["due_in_days"] is not None and 0 <= record["due_in_days"] <= 7]
    return {
        "version": version,
        "read_at": datetime.datetime.now().strftime("%H:%M:%S %d/%m/%Y"),
        "today": today.isoformat(),
        "verdicts": [finance["verdict"], market["verdict"], people["verdict"]],
        "today_panel": {"overdue": market["overdue"][:8], "due_today": market["due_today"], "appointments": appointments_today,
                        "debts_soon": debts_soon, "alerts": message_alerts},
        "finance": finance, "market": market, "people": people,
        "sources": {name: file_time(name) for name in ("finance.md", "task-list.md", "appointments.md", "contacts.md", "knowledge.md", latest_work_log())},
    }


def latest_work_log():
    """Tệp nhật ký tháng mới nhất (thư ký ghi tiếp vào tệp này nên dấu của thư mục không đổi)."""
    directory = notebook_path("work-log")
    try:
        names = sorted(name for name in os.listdir(directory) if re.fullmatch(r"\d{4}-\d{2}\.md", name)) if directory else []
    except OSError:
        names = []
    return os.path.join("work-log", names[-1]) if names else "work-log"


def change_signature():
    """Dấu thay đổi của mọi tệp trang đọc: chỉ lấy thời điểm sửa và cỡ tệp, rất nhẹ, để trang hỏi mỗi 2 giây
    và đọc lại ngay khi thư ký vừa ghi sổ, không phải chờ lượt đọc lại mỗi phút."""
    # tệp trong sổ đi qua notebook_path: liên kết trỏ ra ngoài sổ thì không lấy dấu của đích
    paths = [notebook_path(name) for name in ("finance.md", "task-list.md", "appointments.md", "contacts.md", "knowledge.md", "work-log",
                                              latest_work_log(), "messages", ".status/schedule-runs-done")]
    paths += [os.path.join(REPOSITORY, "status-report.md"), os.path.join(REPOSITORY, "automation/schedule/run-schedule-table.md")]
    # Bản tổng hợp tin mới nhất: thư ký sửa ngay trong tệp thì dấu của thư mục không đổi, nên lấy thêm dấu của chính tệp đó
    messages_directory = notebook_path("messages")
    try:
        digests = sorted(name for name in os.listdir(messages_directory) if name.startswith("digest-") and name.endswith(".md")) if messages_directory else []
    except OSError:
        digests = []
    if digests:
        paths.append(notebook_path(os.path.join("messages", digests[-1])))
    parts = []
    for path in paths:
        if path is None:
            parts.append("outside")
            continue
        try:
            status = os.stat(path)
            parts.append(f"{status.st_mtime_ns}:{status.st_size}")
        except OSError:
            parts.append("missing")
    parts.append(datetime.date.today().isoformat())  # sang ngày mới thì việc quá hạn đổi, trang cũng đọc lại
    return "|".join(parts)


LATEST_SIGNATURE = {"version": "", "checked": 0.0}


def watch_signature():
    """Một luồng duy nhất lấy dấu thay đổi mỗi giây; yêu cầu /api/version chỉ trả giá trị đã lưu,
    nên hệ thống tệp có treo thì cũng chỉ kẹt một luồng này, không dồn luồng theo từng yêu cầu."""
    while True:
        LATEST_SIGNATURE["version"] = change_signature()
        LATEST_SIGNATURE["checked"] = time.time()
        time.sleep(1)


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *arguments):
        pass

    def send(self, status, body, content_type):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
                         "script-src 'self' 'unsafe-inline'; img-src 'self' data:")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get("Host", "").split(":")[0] not in ("127.0.0.1", "localhost"):
            return self.send(403, "Chỉ mở trên máy này.", "text/plain; charset=utf-8")
        path = self.path.split("?")[0]
        if path == "/api/version":
            age = time.time() - LATEST_SIGNATURE["checked"]
            return self.send(200, json.dumps({"version": LATEST_SIGNATURE["version"], "stale": age > 10}), "application/json; charset=utf-8")
        if path == "/api/report":
            try:
                return self.send(200, json.dumps(build_report(wait_seconds=10), ensure_ascii=False), "application/json; charset=utf-8")
            except ReportBusy as error:  # khâu đọc sổ đang kẹt: báo ngay, trang hiện lỗi và tự thử lại, không dồn luồng chờ
                return self.send(503, json.dumps({"error": str(error)}, ensure_ascii=False), "application/json; charset=utf-8")
            except Exception as error:  # trang vẫn mở được và báo lỗi đọc sổ thay vì trắng trang
                return self.send(500, json.dumps({"error": f"{type(error).__name__}: {error}"}, ensure_ascii=False), "application/json; charset=utf-8")
        if path in ("/", "/index.html"):
            try:
                return self.send(200, open(PAGE_FILE, encoding="utf-8").read(), "text/html; charset=utf-8")
            except OSError:
                return self.send(500, "Thiếu tệp page.html", "text/plain; charset=utf-8")
        return self.send(404, html.escape("Không có trang này."), "text/plain; charset=utf-8")


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == "__main__":
    if "--summary" in sys.argv:  # bản gọn cho bot Thư ký: phiếu chấm ba phạm trù và dòng sổ cần sửa, ít chữ để đỡ token
        report = build_report()
        print(" · ".join(f"{item['category']}: {item['verdict']} – {item['evidence']}" for item in report["verdicts"]))
        for item in report["verdicts"]:
            for problem in item["problems"]:
                print(f"- {item['category']}: {problem['text']} → {problem['solution']}")
        for name, part in (("Thị trường", report["market"]),):
            for group in part["tasks"]["groups"]:  # việc Làm ngay chưa quá hạn cũng là Vấn đề, nên tóm tắt nêu từng việc như trang
                if group["name"] == "Làm ngay":
                    for task in group["tasks"]:
                        if task["due_in_days"] is None or task["due_in_days"] >= 0:
                            print(f"- {name}: làm ngay, hạn {task['due_text']}: {task['title'][:80]}")
        for part in (report["market"],):
            for group in part["tasks"]["groups"]:
                for task in group["tasks"]:
                    # việc phạm trù Con người không cần hạng mục: ba hạng mục của Con người là ba loại lời nhắc chăm sóc đối tác
                    missing = [name for name, ok in (("phạm trù", task["category_from_notebook"]), ("hạng mục", task["item_group_from_notebook"] or task["category"] == "Con người"),
                                                     ("ba phương án", len(task["options"]) >= 3 or task["options"][:1] and task["options"][0]["text"].startswith("chờ anh")),
                                                     ("lý do đề xuất", bool(task["option_reason"]) or task["options"][:1] and task["options"][0]["text"].startswith("chờ anh"))) if not ok]
                    if missing:
                        print(f"- Việc thiếu {', '.join(missing)} (task-list.md dòng {task['source']['line']}): {task['title'][:80]}")
        for task in tasks_from_notebook(datetime.date.today()):  # ngày xong thiếu năm dễ đọc nhầm năm: thư ký viết lại dạng YYYY-MM-DD
            if task["state"] == "done" and any(re.match(r"xong \d{1,2}/\d{1,2}(?!/\d{4})(?![\d/])", field, re.ASCII) for field in task["source"]["text"].split(" · ")[1:]):
                print(f"- Việc đã xong ghi ngày xong thiếu năm (task-list.md dòng {task['source']['line']}): viết lại dạng xong YYYY-MM-DD: {task['title'][:80]}")
        for part in (report["market"],):
            for item in part["results"]:  # việc xong trong bảy ngày chưa ghi đủ giải pháp đã thực thi và kết quả: thư ký ghi bổ sung
                missing = [name for name, ok in (("đã làm", item["executed_written"]), ("kết quả", item["outcome_written"])) if not ok]
                if missing:
                    print(f"- Việc đã xong thiếu {', '.join(missing)} (task-list.md dòng {item['source']['line']}): {item['title'][:80]}")
        for item in report["finance"]["unreadable"]:
            print(f"- Dòng tiền cần sửa dạng (finance.md dòng {item['line']}): {item['text'][:120]}")
        for problem in report["people"]["self"]["problems"]:  # phần David Cường: thư ký báo anh kèm giải pháp đề xuất
            print(f"- David Cường: {problem['text']} → {problem['options'][0]['text']}")
        for item in report["people"]["reminders"]:  # lời nhắc chăm sóc đối tác: thư ký báo anh trong tóm tắt sáng
            if item["kind"] != "chăm sóc lại":
                print(f"- Đối tác: {item['occasion']} của {item['name']} ngày {item['day'][8:10]}/{item['day'][5:7]} (còn {item['in_days']} ngày) → {item['options'][0]['text']}")
        for item in report["people"]["duplicates"]:
            print(f"- Mục danh bạ trùng (contacts.md dòng {', '.join(map(str, item['lines']))}): {item['name']}")
        sys.exit(0)
    if "--print" in sys.argv:
        print(json.dumps(build_report(), ensure_ascii=False, indent=1)[:6000]); sys.exit(0)
    print(f"Trang tổng ba phạm trù: http://127.0.0.1:{PORT}")
    threading.Thread(target=watch_signature, daemon=True).start()
    Server(("127.0.0.1", PORT), Handler).serve_forever()
