#!/usr/bin/env python3
"""Hook PermissionRequest cho mọi phiên Claude Code trên Mac: David vắng thì gửi yêu cầu duyệt (hoặc câu hỏi nhiều lựa chọn)
lên Telegram qua bot Điều hành (automation/archive/operations-bot/bot.py, có nút bấm; chưa cài thì bot Sổ nhớ), chờ David trả lời, rồi trả quyết định cho phiên.
- David "vắng" khi: .status/away ghi "1" (David nhắn bot "tôi đi vắng"; "tôi về" thì bot ghi "0"), hoặc Mac không có thao tác chuột hoặc phím trong ít nhất 120 giây.
- David đang ngồi máy, hoặc không trả lời trong 30 phút: không quyết, hộp thoại hiện trên máy như thường.
- Bot ghi câu trả lời vào .status/approvals/<mã yêu cầu>.answer: "ok" · "no" kèm lý do · hoặc chữ trả lời câu hỏi.
Cài: python3 -I automation/install-hooks.py <repo> (thêm hook này). Thử: đặt biến REMOTE_APPROVAL_TEST=1 để coi như David vắng."""
import json, os, random, string, subprocess, sys, time, glob

DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
STATUS_DIRECTORY = os.path.join(DATA, ".status")
APPROVAL_DIRECTORY = os.path.join(STATUS_DIRECTORY, "approvals")
SCRIPT_DIRECTORY = os.path.dirname(os.path.realpath(__file__))
MAXIMUM_WAIT_SECONDS = 1800
AWAY_AFTER_SECONDS = 120


def decide(decision=None, message=None, updated_input=None):
    if decision:
        decision_body = {"behavior": decision}
        if message: decision_body["message"] = message
        if updated_input is not None: decision_body["updatedInput"] = updated_input
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PermissionRequest", "decision": decision_body}}, ensure_ascii=False))
    sys.exit(0)


def idle_seconds():
    try:
        output = subprocess.run(["/usr/sbin/ioreg", "-c", "IOHIDSystem"], capture_output=True, text=True, timeout=5).stdout
        for line in output.splitlines():
            if "HIDIdleTime" in line:
                return int(line.split()[-1]) / 1e9
    except Exception:
        pass
    return 0


def session_title(session_id):
    try:
        # Thư mục do công cụ ngoài repo ghi, giữ đúng tên công cụ đó đặt.
        return json.load(open(os.path.expanduser(f"~/.claude/task-count/phien/{session_id}.json"))).get("title") or ""  # keep-old-name
    except Exception:
        return ""


def latest_claude_text(transcript_path):
    """Đoạn chữ gần nhất Claude viết trong phiên (thường là lời giải thích vì sao cần làm bước này)."""
    try:
        lines = open(transcript_path, encoding="utf-8").read().splitlines()[-60:]
    except Exception:
        return ""
    for line in reversed(lines):
        try:
            record = json.loads(line)
        except Exception:
            continue
        message = record.get("message") or {}
        if record.get("type") == "assistant" and isinstance(message.get("content"), list):
            text = " ".join(item.get("text", "") for item in message["content"] if item.get("type") == "text").strip()
            if text:
                return " ".join(text.split())[:1200]
    return ""


def interpret(tool_name, tool_input, detail, context, session_name):
    """Nhờ Haiku viết lại yêu cầu bằng tiếng Việt dễ hiểu; lỗi hoặc quá 40 giây thì dùng câu mẫu."""
    template = {"Bash": "Claude muốn chạy một lệnh trên máy", "Edit": f"Claude muốn sửa file {os.path.basename(detail)}",
           "Write": f"Claude muốn tạo hoặc ghi đè file {os.path.basename(detail)}", "Read": f"Claude muốn đọc file {os.path.basename(detail)}",
           "WebFetch": "Claude muốn mở một trang web", "WebSearch": "Claude muốn tìm trên mạng"}.get(tool_name, f"Claude muốn dùng công cụ {tool_name}")
    description = tool_input.get("description", "")
    fallback = template + (f": {description}" if description else "") + "."
    prompt = f"""Viết lại yêu cầu cấp quyền dưới đây cho David (người không rành kỹ thuật) bằng tiếng Việt tự nhiên, đầy đủ ý, như người trợ lý giải thích.
Đúng 3 dòng, không markdown, không lời chào:
Việc muốn làm: <Claude định làm gì, nói bằng việc đời thường, không dùng tên lệnh>
Để làm gì: <vì sao cần, dựa vào bối cảnh>
Rủi ro: <có xoá/ghi đè/gửi/đăng/tốn tiền gì không; không có thì ghi "thấp, không xoá hay gửi gì">

Phiên đang làm: {session_name}
Công cụ: {tool_name}
Chi tiết: {detail[:1500]}
Mô tả Claude ghi kèm: {description}
Lời Claude vừa nói trong phiên: {context[-1000:]}"""
    # Bỏ dấu "đang ở trong phiên Claude" để gọi được một phiên Haiku riêng.
    env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE") and key not in ("TELEGRAM_STATE_DIR",)}
    env.update({"CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "ENABLE_CLAUDEAI_MCP_SERVERS": "false"})
    try:
        process = subprocess.run([os.path.expanduser("~/.local/bin/claude"), "-p", "--model", "haiku", "--setting-sources", "project",
                            "--tools", ""], input=prompt, capture_output=True, text=True, timeout=40, cwd="/tmp", env=env)
        output_text = process.stdout.strip()
        if process.returncode == 0 and "Việc muốn làm" in output_text:
            return output_text
        open(os.path.join(STATUS_DIRECTORY, "interpretation.log"), "a").write(f"{time.strftime('%F %T')} rc={process.returncode} {process.stderr[-300:]} {output_text[:200]}\n")
    except Exception as error:
        open(os.path.join(STATUS_DIRECTORY, "interpretation.log"), "a").write(f"{time.strftime('%F %T')} lỗi {error}\n")
    return fallback




def send(message_text, buttons=None):
    """Gửi qua bot Điều hành (report.sh mặc định); buttons là inline_keyboard; bot Điều hành nhận nút bấm và ghi tệp <mã yêu cầu>.answer."""
    command = ["bash", os.path.join(SCRIPT_DIRECTORY, "report.sh"), "--send-only"] + (["--button", json.dumps(buttons, ensure_ascii=False)] if buttons else []) + [message_text]
    # Không vào hàng chờ gửi lại: yêu cầu duyệt hết hạn thì tin gửi muộn chỉ gây nhầm.
    process = subprocess.run(command, capture_output=True, text=True, timeout=60, env={**os.environ, "REPORT_SKIP_QUEUE": "1"})
    return process.returncode == 0



def ask_david(request, reason="", timeout_returns_to_mac=True):
    """Gửi David yêu cầu (xin phép hoặc câu hỏi) qua Telegram, chờ trả lời. Trả về chữ David trả lời, hoặc None."""
    cwd = request.get("cwd", "")
    tool_name = request.get("tool_name", "?")
    tool_input = request.get("tool_input") or {}
    request_code = "".join(random.choice("ABCDEFGHJKMNPQRSTUVWXYZ23456789") for _ in range(4))
    os.makedirs(APPROVAL_DIRECTORY, exist_ok=True)
    session_name = session_title(request.get("session_id", "")) or os.path.basename(cwd) or "phiên Claude"

    context = latest_claude_text(request.get("transcript_path", ""))
    if tool_name == "AskUserQuestion" and tool_input.get("questions"):
        questions = tool_input["questions"]
        lines = [f"❓ Claude đang hỏi anh (phiên: {session_name})"]
        if context:
            lines.append(f"\nBối cảnh: {context[-500:]}")
        for i, question in enumerate(questions, 1):
            lines.append(f"\n{('Câu ' + str(i) + ': ') if len(questions) > 1 else ''}{question.get('question', '')}")
            for option_number, option in enumerate(question.get("options", []), 1):
                description = option.get("description", "")
                lines.append(f"  {option_number}. {option.get('label', '')}" + (f" — {description}" if description else ""))
        if len(questions) > 1:
            lines.append(f"\nAnh trả lời lần lượt từng câu, cách nhau dấu phẩy (ví dụ: 1, 2), hoặc viết ý của anh.")
        else:
            lines.append(f"\nAnh trả lời bằng số lựa chọn (ví dụ: 1), hoặc viết ý của anh.")
        lines.append(f"(Mã yêu cầu: {request_code}, chỉ cần ghi khi có nhiều yêu cầu cùng lúc)")
        message_text = "\n".join(lines)
        buttons = None
        if len(questions) == 1 and questions[0].get("options"):
            buttons = [[{"text": f"{option_number}. {option.get('label', '')}"[:60], "callback_data": f"approval|{request_code}|{option_number}"}] for option_number, option in enumerate(questions[0]["options"], 1)]
    else:
        if tool_name == "Bash":
            detail = tool_input.get("command", "")
        elif tool_name in ("Edit", "Write", "Read", "NotebookEdit"):
            detail = tool_input.get("file_path", "")
        else:
            detail = json.dumps(tool_input, ensure_ascii=False)
        explanation = interpret(tool_name, tool_input, detail, context, session_name)
        if reason:
            explanation += f"\nVì sao phải hỏi: {reason}"
        message_text = (f"🔐 Claude cần anh cho phép (phiên: {session_name})\n\n{explanation}\n\n"
               f"Chi tiết kỹ thuật: {tool_name} · {detail[:300]}\n\n"
               f"Anh bấm nút, hoặc trả lời tin này \"không\" kèm lý do.\n(Mã yêu cầu: {request_code}, chỉ cần ghi khi có nhiều yêu cầu cùng lúc)")
        buttons = [[{"text": "✅ Đồng ý", "callback_data": f"approval|{request_code}|ok"}, {"text": "❌ Từ chối", "callback_data": f"approval|{request_code}|no"}]]

    json.dump({"request_code": request_code, "time_text": time.strftime("%Y-%m-%d %H:%M"), "session": session_name, "tool": tool_name, "message": message_text},
              open(os.path.join(APPROVAL_DIRECTORY, request_code + ".json"), "w"), ensure_ascii=False)
    if not send(message_text, buttons):
        os.remove(os.path.join(APPROVAL_DIRECTORY, request_code + ".json"))
        return None

    answer_file = os.path.join(APPROVAL_DIRECTORY, request_code + ".answer")
    deadline = time.time() + MAXIMUM_WAIT_SECONDS
    while time.time() < deadline:
        if os.path.exists(answer_file):
            time.sleep(0.3)
            answer = open(answer_file).read().strip()
            for file_path in glob.glob(os.path.join(APPROVAL_DIRECTORY, request_code + ".*")):
                os.remove(file_path)
            return answer
        time.sleep(2)
    for file_path in glob.glob(os.path.join(APPROVAL_DIRECTORY, request_code + ".*")):
        os.remove(file_path)
    send(f"⌛ Hết 30 phút anh chưa trả lời yêu cầu {request_code}." + (" Câu hỏi chuyển về màn hình Mac, Claude chờ ở đó." if timeout_returns_to_mac else " Claude không làm bước đó."))
    return None


def is_approval(answer):
    return (answer or "").strip().lower() in ("ok", "duyệt", "yes", "y", "có", "đồng ý", "được")


def main():
    try:
        request = json.load(sys.stdin)
    except Exception:
        decide()
    cwd = request.get("cwd", "")
    if cwd.rstrip("/").endswith("notebook-bot"):
        decide()  # chính bot: không hỏi vòng
    if not os.path.exists(os.path.expanduser("~/.claude/channels/so-tay/.env")):
        decide()
    try:
        away_flag = open(os.path.join(STATUS_DIRECTORY, "away")).read().strip() == "1"
    except Exception:
        away_flag = False
    away = os.environ.get("REMOTE_APPROVAL_TEST") == "1" or away_flag or idle_seconds() >= AWAY_AFTER_SECONDS
    if not away:
        decide()

    tool_name = request.get("tool_name", "?")
    tool_input = request.get("tool_input") or {}
    answer = ask_david(request)
    if answer is None:
        decide()
    if tool_name == "AskUserQuestion" and tool_input.get("questions"):
        questions = tool_input["questions"]; parts = [part.strip() for part in answer.split(",")] if len(questions) > 1 else [answer]
        answers = {}
        for i, question in enumerate(questions):
            part = parts[i] if i < len(parts) else parts[-1]
            options = question.get("options", [])
            answers[question.get("question", "")] = options[int(part) - 1]["label"] if part.isdigit() and 0 < int(part) <= len(options) else part
        decide("allow", updated_input={**tool_input, "answers": answers})
    if is_approval(answer):
        decide("allow")
    decide("deny", message=f"David từ chối qua Telegram{': ' + answer if answer.lower() not in ('no', 'không', 'n') else ''}")

if __name__ == "__main__":
    main()
