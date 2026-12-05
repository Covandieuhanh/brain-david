#!/usr/bin/env python3
"""Trang tổng ba phạm trù của David: Tài chính · Thị trường · Con người (David 05/12/2026: "trang này tự đọc thì cũng
phải tự động hoàn toàn, thống kê và báo cáo theo đúng khung tư duy của tôi. tự điều phối từ thư ký nhé, tôi chỉ xem thôi").

Trang chỉ đọc, không ghi tệp nào, không tốn lượt AI. Mỗi lần trang hỏi số liệu, máy chủ đọc lại thẳng sổ nhớ của bot Thư ký
(~/Documents/2-personal/notebook-bot/) và bảng trạng thái của bộ não, nên số liệu luôn là bản mới nhất mà không cần ai bấm.
Sổ nhớ là nguồn duy nhất: trang không giữ bản sao dữ liệu. Thư ký giữ đúng dạng dòng sổ theo bảng Sổ trong
automation/notebook-bot/bot-rules.md; dòng sai dạng thì trang báo ở mục "Dòng sổ chưa đọc được" để thư ký sửa.

Phán định Kết quả hoặc Vấn đề của từng phạm trù theo phiếu chấm ba phạm trù (knowledge-base/business-model.md, mục
"Phiếu chấm ba phạm trù cho mọi đầu ra giao David"): mỗi phán định kèm bằng chứng và dòng sổ gốc.

Chạy:  python3 -I automation/three-category-viewer/three-category-viewer.py   → http://127.0.0.1:8780
Bản gọn cho bot Thư ký: thêm --summary (phiếu chấm và dòng sổ cần sửa); bản đầy đủ dạng JSON: --print
Chỉ mở ở 127.0.0.1 (máy này), không mở ra mạng. Tự bật khi mở máy: bash automation/three-category-viewer/install-three-category-viewer.sh
"""
import calendar, datetime, html, http.server, importlib.util, json, os, re, socketserver, sys, threading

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


def missing_problem(relative_path):
    return [f"không đọc được tệp {relative_path} trong sổ nhớ, chưa đủ dữ liệu để chấm"] if relative_path in MISSING_FILES else []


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
    debts.sort(key=lambda record: (record["due_in_days"] is None, record["due_in_days"] or 0))

    recent = [entry for entry in entries if entry["kind"] != "TỒN"][-12:][::-1]
    problems = []
    if balance is None:
        problems.append("sổ chưa có dòng TỒN để làm mốc")
    else:
        if balance["newer_wrong_anchor"]:
            problems.append("có dòng TỒN mới hơn nhưng sai dạng, tồn theo sổ đang tính từ mốc cũ nên chưa đúng: thư ký cần sửa dòng đó")
        if balance["estimated"] < 0:
            problems.append(f"sổ tính ra tồn âm {money(-balance['estimated'])}: còn khoản nhận chưa ghi, cần David báo số dư thật để thư ký ghi dòng TỒN mới")
        if balance["days_since_anchor"] > 7:
            problems.append(f"mốc số dư thật đã {balance['days_since_anchor']} ngày, sổ dễ lệch")
    problems += missing_problem("finance.md")
    overdue_debts = [record for record in debts if record["due_in_days"] is not None and record["due_in_days"] < 0]
    if overdue_debts:
        problems.append("khoản nợ quá hạn: " + "; ".join(f"{record['who']} ({record['due_day'].strftime('%d/%m')})" for record in overdue_debts))
    wrong_due = [record for record in debts if record["due_day"] is None and re.search(r"\d", record["due_text"])]
    if wrong_due:
        problems.append("khoản nợ có hạn sai dạng, thư ký cần sửa: " + "; ".join(record["who"] for record in wrong_due))
    due_soon = [record for record in debts if record["due_in_days"] is not None and 0 <= record["due_in_days"] <= 7]
    if due_soon:
        problems.append("khoản tới hạn trong 7 ngày: " + "; ".join(f"{record['who']} ({record['due_day'].strftime('%d/%m')})" for record in due_soon))
    wrong_amount = [record for record in debts if record["amount"] is None and not (record["amount_text"].startswith("chưa rõ")
                                                                   and not re.search(r"\d", record["amount_text"]))]
    if wrong_amount:
        problems.append("khoản nợ có số tiền sai dạng, thư ký cần sửa: " + "; ".join(record["who"] for record in wrong_amount))
    if unreadable:
        problems.append(f"{len(unreadable)} dòng tiền thiếu số tiền đúng dạng, máy chưa cộng được")
    if not any(DEBT_PATTERN.match(line.strip()) for line in lines):
        problems.append("sổ chưa có mục khoản nợ đúng dạng")
    evidence = (f"tồn theo sổ {money(balance['estimated'])} (mốc {balance['anchor_time'][:10]})" if balance else "chưa có mốc tồn")
    open_total = sum(record["amount"] for record in debts if record["amount"])
    verdict = {"category": "Tài chính", "verdict": "Vấn đề" if problems else "Kết quả",
               "evidence": evidence + f" · {len(debts)} khoản nợ đang mở, cộng phần có số {money(open_total)}",
               "problems": problems}
    for record in debts + reserves + paid:
        record["due_day"] = record["due_day"].isoformat() if record["due_day"] else None
    return {"verdict": verdict, "balance": balance, "weeks": weeks, "debts": debts, "reserves": reserves,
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
        tasks.append({"state": {" ": "open", "x": "done", "-": "dropped"}[state], "title": fields[0],
                      "due_text": due_field[4:] if due_field else "chưa có",
                      "due_day": due_day.isoformat() if due_day else None,
                      "due_in_days": (due_day - today).days if due_day else None,
                      "latest_progress": progress[-1] if progress else "",
                      "written_day": written_day.isoformat() if written_day else None,
                      "source": source("task-list.md", index, raw_line.strip())})
    return tasks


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


def schedule_today(today):
    """Việc tự chạy hôm nay: đọc lịch trong bộ não và sổ đã chạy của máy canh."""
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
    now = datetime.datetime.now()
    if now.date() != today:  # lần đọc đi qua nửa đêm: chấm ngày đã chốt như lúc cuối ngày đó
        now = datetime.datetime.combine(today, datetime.time(23, 59))
    now_text = now.strftime("%H:%M")
    # máy canh mở phiên trong vòng một phút, có thể chờ Chrome tới 10 phút: 20 phút sau giờ hẹn mới tính là quá giờ
    grace_text = (now - datetime.timedelta(minutes=20)).strftime("%H:%M") if now.hour or now.minute >= 20 else ""
    for item in planned:
        item["state"] = ("đã chạy" if (item["time"], item["name"]) in done_today else "chưa tới giờ" if item["time"] > now_text
                         else "đang mở phiên" if item["time"] > grace_text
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
    week_start = (today - datetime.timedelta(days=today.weekday())).isoformat()
    def finished_day(task):
        """Ngày xong ghi trong dòng việc ("xong YYYY-MM-DD"); ngày không có thật thì bỏ qua."""
        fields = [field.strip() for field in task["source"]["text"].split(" · ")[1:]]  # bỏ ô tiêu đề
        match = next((re.match(r"xong (\d{4}-\d{2}-\d{2})", field, re.ASCII) for field in reversed(fields)
                      if re.match(r"xong \d{4}-\d{2}-\d{2}", field, re.ASCII)), None)
        try:
            return datetime.date.fromisoformat(match.group(1)) if match else None
        except ValueError:
            return None
    done_this_week = [task for task in tasks if task["state"] == "done" and finished_day(task)
                      and week_start <= finished_day(task).isoformat() <= today.isoformat()]
    appointments = appointments_from_notebook(today)
    wrong_appointments = [item for item in appointments if item["day"] is None]
    appointments = [item for item in appointments if item["day"] is not None]
    upcoming = [item for item in appointments if 0 <= item["in_days"] <= 14 and not item["moved"]]
    schedule = schedule_today(today)
    missed = [item for item in schedule if item["state"] == "chưa chạy"]
    unknown = [item for item in schedule if item["state"] == "chưa rõ"]
    problems = missing_problem("task-list.md") + missing_problem("appointments.md")
    if "automation/schedule/run-schedule-table.md" in MISSING_FILES:
        problems.append("không đọc được bảng lịch tự chạy, chưa kiểm được việc tự chạy hôm nay")
    if wrong_appointments:
        problems.append(f"{len(wrong_appointments)} dòng lịch hẹn có ngày sai dạng hoặc thiếu năm, thư ký cần sửa: "
                        + "; ".join(shorten(item["source"]["text"], 50) for item in wrong_appointments[:3]))
    wrong_due = [task for task in no_date if re.search(r"\d", task["due_text"])]
    if wrong_due:
        problems.append(f"{len(wrong_due)} việc có hạn sai dạng, thư ký cần sửa: " + "; ".join(shorten(task["title"], 50) for task in wrong_due[:3]))
    if overdue:
        problems.append(f"{len(overdue)} việc quá hạn, lâu nhất {-overdue[0]['due_in_days']} ngày: {shorten(overdue[0]['title'])}")
    if missed:
        problems.append("việc tự chạy quá giờ chưa chạy: " + ", ".join(item["name"] for item in missed))
    if unknown:
        problems.append("không đọc được sổ lịch đã chạy, chưa xác nhận được: " + ", ".join(item["name"] for item in unknown))
    verdict = {"category": "Thị trường", "verdict": "Vấn đề" if problems else "Kết quả",
               "evidence": f"{len(open_tasks)} việc đang mở · {len(due_today)} tới hạn hôm nay · {len(this_week)} trong 7 ngày · xong {len(done_this_week)} việc tuần này",
               "problems": problems}
    return {"verdict": verdict, "overdue": overdue, "due_today": due_today, "this_week": this_week, "later": later,
            "no_date": no_date, "done_this_week": done_this_week, "appointments": upcoming, "schedule": schedule,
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
    def mentions(keyword, title):
        return len(keyword) >= 3 and re.search(r"(?<!\w)" + re.escape(keyword) + r"(?!\w)", title)
    all_short = {people[heading]["short"] for heading in order}
    result, duplicates = [], []
    for heading in order:
        person = people[heading]
        if len(person["heading_lines"]) > 1:
            duplicates.append({"name": heading, "lines": person["heading_lines"]})
        days = [note["day"] for note in person["notes"] if note["day"]]
        last_day = max(days) if days else None
        last_note = next((note for note in reversed(person["notes"]) if note["day"] == last_day), person["notes"][-1] if person["notes"] else None)
        keyword = person["short"]
        # phân biệt chữ hoa: tên người viết hoa, "Minh" không khớp "minh bạch";
        # tên dài hơn có chứa tên này cũng khớp (ví dụ "Vũ Linh" chứa "Linh") thì việc thuộc người tên dài hơn
        linked = [task for task in open_tasks if mentions(keyword, task["title"])
                  and not any(other != keyword and keyword in other and mentions(other, task["title"]) for other in all_short)]
        group_match = re.search(r"\(([^)]*)\)", heading)
        result.append({"name": heading, "group": group_match.group(1) if group_match else "",
                       "note_count": len(person["notes"]), "last_day": last_day,
                       "days_since": (today - datetime.date.fromisoformat(last_day)).days if last_day else None,
                       "last_note": last_note["text"] if last_note else "", "last_source": last_note["source"] if last_note else None,
                       "open_tasks": [{"title": task["title"], "due_text": task["due_text"], "source": task["source"]} for task in linked]})
    by_short_name = {}
    for heading in order:
        by_short_name.setdefault(re.sub(r"\s*\(.*$", "", heading).strip().lower(), []).append(heading)
    for headings in by_short_name.values():
        descriptions = [(re.search(r"\(([^)]*)\)", heading) or [None, ""])[1] for heading in headings]
        same_person = any(not description or description.startswith("bổ sung") for description in descriptions)
        if len(headings) > 1 and same_person:
            duplicates.append({"name": " và ".join(headings), "lines": [people[heading]["heading_lines"][0] for heading in headings]})
    result.sort(key=lambda person: (-(len(person["open_tasks"]) > 0), person["days_since"] if person["days_since"] is not None else 9999))
    waiting_quiet = [person for person in result if person["open_tasks"] and (person["days_since"] is None or person["days_since"] > 7)]
    active_week = [person for person in result if person["days_since"] is not None and person["days_since"] <= 7]
    problems = missing_problem("contacts.md") + missing_problem("task-list.md")
    if waiting_quiet:
        problems.append(f"{len(waiting_quiet)} người đang có việc mở mà hơn 7 ngày chưa có cập nhật: " + ", ".join(person["name"] for person in waiting_quiet[:4]))
    if duplicates:
        problems.append(f"{len(duplicates)} người bị ghi trùng mục trong danh bạ, thư ký cần gộp: " + ", ".join(item["name"] for item in duplicates[:3]))
    verdict = {"category": "Con người", "verdict": "Vấn đề" if problems else "Kết quả",
               "evidence": f"{len(result)} người trong danh bạ · {len(active_week)} người có cập nhật trong 7 ngày · {sum(1 for person in result if person['open_tasks'])} người đang có việc mở",
               "problems": problems}
    return {"verdict": verdict, "people": result, "duplicates": duplicates, "updated": file_time("contacts.md")}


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
        for index, line in enumerate(read_lines(os.path.join("messages", latest)), start=1):
            if line.startswith("UNREADABLE-CHROME: "):
                result.append({"text": f"Tiện ích Claude in Chrome chưa nối khi đọc {line.split(': ', 1)[1]} (bản tổng hợp tin {latest[13:15]}/{latest[10:12]}): mở Chrome, bấm biểu tượng tiện ích Claude", "source": source("messages/" + latest, index, line)})
            elif line.startswith("UNREADABLE: "):
                result.append({"text": f"{line.split(': ', 1)[1]} cần anh đăng nhập lại trên Chrome (theo bản tổng hợp tin {latest[13:15]}/{latest[10:12]}; đã đăng nhập thì bản tổng hợp kế tiếp sẽ hết dòng này)", "source": source("messages/" + latest, index, line)})
        if not latest.startswith(f"digest-{today.isoformat()}") and datetime.datetime.now().hour >= 9:
            result.append({"text": f"Chưa có bản tổng hợp tin hôm nay (bản mới nhất: {latest[7:17]})", "source": None})
    return result


def build_report():
    with REPORT_LOCK:
        MISSING_FILES.clear()
        return build_report_unlocked()


def build_report_unlocked():
    today = datetime.date.today()
    finance = finance_report(today)
    market = market_report(today)
    open_tasks = market["overdue"] + market["due_today"] + market["this_week"] + market["later"] + market["no_date"]
    people = people_report(today, open_tasks)
    appointments_today = [item for item in market["appointments"] if item["in_days"] in (0, 1)]
    debts_soon = [record for record in finance["debts"] if record["due_in_days"] is not None and 0 <= record["due_in_days"] <= 7]
    return {
        "read_at": datetime.datetime.now().strftime("%H:%M:%S %d/%m/%Y"),
        "today": today.isoformat(),
        "verdicts": [finance["verdict"], market["verdict"], people["verdict"]],
        "today_panel": {"overdue": market["overdue"][:8], "due_today": market["due_today"], "appointments": appointments_today,
                        "debts_soon": debts_soon, "alerts": alerts(today)},
        "finance": finance, "market": market, "people": people,
        "sources": {name: file_time(name) for name in ("finance.md", "task-list.md", "appointments.md", "contacts.md")},
    }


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
        if path == "/api/report":
            try:
                return self.send(200, json.dumps(build_report(), ensure_ascii=False), "application/json; charset=utf-8")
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
                print(f"- {item['category']}: {problem}")
        for item in report["finance"]["unreadable"]:
            print(f"- Dòng tiền cần sửa dạng (finance.md dòng {item['line']}): {item['text'][:120]}")
        for item in report["people"]["duplicates"]:
            print(f"- Mục danh bạ trùng (contacts.md dòng {', '.join(map(str, item['lines']))}): {item['name']}")
        sys.exit(0)
    if "--print" in sys.argv:
        print(json.dumps(build_report(), ensure_ascii=False, indent=1)[:6000]); sys.exit(0)
    print(f"Trang tổng ba phạm trù: http://127.0.0.1:{PORT}")
    Server(("127.0.0.1", PORT), Handler).serve_forever()
