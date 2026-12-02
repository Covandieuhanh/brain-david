#!/usr/bin/env python3
"""Thẻ bộ não cho bot Thư ký: gom phần cốt lõi của bộ não chung để bot làm việc theo cùng luật, cùng tư duy với mọi phiên Claude Code.
Không sao chép thủ công: mỗi lần chạy đọc lại đúng nguồn, nên bộ não đổi thì thẻ đổi theo; nguồn duy nhất vẫn là bộ não.
Nguồn: `AGENTS.md` (câu đối tác độc lập và sáu luật không được phá), `skills/working-standards.md` mục 0 điểm "Tiêu chuẩn đứng trên ý kiến",
`knowledge-base/david.md` mục 1–2, `knowledge-base/goals.md`, `status-report.md` mục "Ưu tiên" và "Chờ David quyết định",
và nhật ký làm việc chung `~/.brain-david/work-log` (việc các phiên Claude Code vừa làm trong 24 giờ qua).
Ghi ra ~/Documents/2-personal/notebook-bot/.status/brain-card.md (CLAUDE.md của bot nhập tệp này). Máy canh bot tạo lại khi một nguồn đổi.
Chạy tay: python3 -I automation/notebook-bot/build-brain-card.py   (--print: chỉ in, không ghi)."""
import importlib.util, os, re, sys, time

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
HERE = os.path.dirname(os.path.realpath(__file__))
OUT = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status/brain-card.md")
WORK_LOG_STORE = os.path.expanduser("~/.brain-david/work-log")
NOTEBOOK_DIRECTORY = os.path.expanduser("~/Documents/2-personal/notebook-bot")
LENGTH_LIMIT = 18000  # ký tự; luật chung đứng đầu nên phần bị cắt (nếu có) luôn là phần trạng thái ở cuối
SOURCES = ["AGENTS.md", "skills/working-standards.md", "knowledge-base/david.md", "knowledge-base/goals.md", "status-report.md"]


def read(relative_path):
    with open(os.path.join(REPO, relative_path), encoding="utf-8") as file:
        return re.sub(r"<!--.*?-->", "", file.read(), flags=re.S)


def strip_front_matter(text):
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def section(text, heading, level="## "):
    """Lấy phần từ dòng tiêu đề bắt đầu bằng `heading` tới tiêu đề cùng cấp kế tiếp (không kèm tiêu đề)."""
    output, taking = [], False
    for line in text.splitlines():
        if line.startswith(level):
            if taking:
                break
            taking = line[len(level):].startswith(heading)
            continue
        if taking:
            output.append(line)
    return "\n".join(output).strip()


def first_sentences(line, limit):
    """Giữ phần đầu của một dòng luật tới hết câu gần nhất trong giới hạn ký tự, để mỗi luật vẫn trọn ý."""
    line = re.sub(r"\s+", " ", line).strip()
    if len(line) <= limit:
        return line
    cut = line[:limit]
    end = max(cut.rfind(". "), cut.rfind(": "), cut.rfind("; "))
    return (cut[: end + 1] if end > limit // 3 else cut.rstrip()) + " …"


def shared_rules(agents):
    """Câu đối tác độc lập và sáu luật không được phá của AGENTS.md, mỗi luật giữ phần cốt lõi."""
    paragraph = next((block.strip() for block in agents.split("\n\n") if "đối tác độc lập" in block), "")
    partner = paragraph[paragraph.find("Đọc xong"):] if "Đọc xong" in paragraph else paragraph
    lines, keep_whole = [], False
    for line in section(agents, "Sáu luật không được phá").splitlines():
        # Luật ngôn ngữ chuẩn giữ trọn vì bot dùng ở mọi câu trả lời; các luật khác giữ câu cốt lõi để tiết kiệm chi phí mỗi lượt.
        if re.match(r"^\d\. ", line):
            keep_whole = line.startswith("1. ")
            lines.append(re.sub(r"\s+", " ", line).strip() if keep_whole else first_sentences(line, 380))
        elif re.match(r"^\s+- ", line) and lines:
            lines.append("   " + (re.sub(r"\s+", " ", line).strip() if keep_whole else first_sentences(line.strip(), 240)))
    return (partner + "\n\n" if partner else "") + "\n".join(lines)


def independent_partner(standards):
    """Điểm "Tiêu chuẩn đứng trên ý kiến" của working-standards.md mục 0, giữ trọn cả các ý con."""
    block = section(standards, "0. Khi hai điều ngược nhau")
    match = re.search(r"^\d+\. \*\*Tiêu chuẩn đứng trên ý kiến.*?(?=^\d+\. |\Z)", block, flags=re.S | re.M)
    return match.group(0).strip() if match else ""


def recent_work(hours=24, limit=8):
    """Việc các phiên Claude Code và AI khác vừa làm (không kể phiên của bot và phiên lịch tự chạy), đọc từ nhật ký làm việc chung."""
    report_path = os.path.join(HERE, "weekly-work-report.py")
    if not os.path.isdir(WORK_LOG_STORE) or not os.path.exists(report_path):
        return ""
    # Lỗi đọc nhật ký (tệp bị dọn giữa chừng, dữ liệu hỏng) không được làm hỏng cả thẻ: bỏ mục này, các mục khác vẫn tạo.
    try:
        specification = importlib.util.spec_from_file_location("weekly_work_report", report_path)
        report = importlib.util.module_from_spec(specification)
        specification.loader.exec_module(report)
        since = time.time() - hours * 3600
        schedule = report.schedule_prefixes()
        sessions = sorted(report.read_sessions(WORK_LOG_STORE, since).values(), key=lambda item: item["end"], reverse=True)
    except Exception as error:
        return f"(chưa đọc được nhật ký làm việc chung: {type(error).__name__})"
    lines = []
    for session in sessions:
        if session["cwd"].startswith(NOTEBOOK_DIRECTORY) or report.session_kind(session, schedule) not in ("work", "short"):
            continue
        name = report.clean(session["title"] or session["prompt"], 90)
        result = report.clean(session["recap"], 160)
        when = time.strftime("%d/%m %H:%M", time.localtime(session["end"]))
        lines.append(f"- {when} · {session['ai']} · {name}" + (f" · kết quả: {result}" if result else ""))
        if len(lines) >= limit:
            break
    return "\n".join(lines) or "Không có phiên nào trong 24 giờ qua."


def main():
    agents = read("AGENTS.md")
    standards = read("skills/working-standards.md")
    david = read("knowledge-base/david.md")
    goals = strip_front_matter(read("knowledge-base/goals.md"))
    status = read("status-report.md")
    parts = [
        "# Thẻ bộ não (máy tự tạo từ bộ não chung, không sửa tay)",
        "Bot Thư ký và mọi phiên Claude Code dùng chung một bộ não: cùng luật, cùng tư duy, cùng nhật ký; chỉ khác cách làm việc "
        "(bot lo giao tiếp từ xa, Claude Code lo thực thi trên máy). Nguồn: `AGENTS.md`, `skills/working-standards.md`, "
        "`knowledge-base/david.md` mục 1–2, `knowledge-base/goals.md`, `status-report.md`, nhật ký làm việc chung. "
        "Cần sâu hơn thì Grep `knowledge-base/index-catalog.md` rồi đọc đúng đoạn.",
        "## Luật chung của mọi AI làm việc với David\n" + shared_rules(agents),
        "## Đối tác độc lập: tiêu chuẩn đứng trên ý kiến, kể cả ý kiến của David\n" + independent_partner(standards),
        "## David là ai\n" + section(david, "1. David là ai"),
        "## Cách David làm việc\n" + section(david, "2. Cách David làm việc"),
        "## Mục tiêu\n" + "\n".join(line for line in goals.splitlines() if line.startswith("- ")),
        "## Việc các phiên Claude Code vừa làm (24 giờ qua)\n" + recent_work(),
        "## Ưu tiên hiện tại\n" + section(status, "Ưu tiên"),
        "## Việc chờ David quyết định\n" + section(status, "Chờ David quyết định"),
    ]
    card = "\n\n".join(parts).strip() + "\n"
    if len(card) > LENGTH_LIMIT:
        notice = "\n\n(thẻ bị cắt cho gọn; xem đủ ở `status-report.md`)\n"
        card = card[: LENGTH_LIMIT - len(notice)].rsplit("\n", 1)[0] + notice
    if "--print" in sys.argv:
        print(card)
        return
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
