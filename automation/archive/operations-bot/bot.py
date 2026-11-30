#!/usr/bin/env python3
"""Bot Điều hành (Telegram): trạm điều khiển các phiên Claude trên Mac. Chạy bằng script, KHÔNG cần phiên Claude:
trả lời tức thì, không tốn token. Bot Sổ nhớ (automation/notebook-bot/) chỉ còn lo đời sống: ghi sổ, nhắc, thói quen, tin nhắn tổng hợp.

Làm gì:
- Duyệt từ xa: tin 🔐 / ❓ của remote-approval.py có nút bấm; bấm nút hoặc trả lời (trích) tin → ghi .status/approvals/<mã>.answer.
- Giao việc: nhắn một câu bình thường → assign-task.sh (mở phiên Claude hiện trong app). "#N <lời>" hoặc trả lời tin #N → làm tiếp.
  "đóng #N" hoặc nút [Đóng phiên #N] → đóng phiên.
- Nhắn phiên David tự mở: "@<từ khoá hoặc số>: <lời>" → session-inbox.py gui. /phien liệt kê.
- Lệnh: /dang_chay /viec /viec_do /phien /suc_khoe /vang /ve /huong_dan.
- Tin thoại: nghe bằng notebook-bot/voice-messages.sh rồi xử lý như chữ.
Token: ~/.claude/channels/dieu-hanh/.env (TELEGRAM_BOT_TOKEN=…, không lên GitHub). Chỉ nhận tin của David (allowFrom của Sổ nhớ).
Chạy: launchd com.david.operations-bot (install.sh). Thử không cần Telegram: python3 -I bot.py --dry-run "<tin>".
Nhận tin chuyển từ bot Sổ nhớ: python3 -I bot.py --forward "<tin>" (xử lý thật, trả lời qua bot Điều hành).
"""
import glob, json, os, re, subprocess, sys, time, unicodedata, urllib.parse, urllib.request

BRAIN_ROOT = os.path.expanduser("~/Documents/brain-david")
NOTEBOOK_BOT_DIRECTORY = os.path.join(BRAIN_ROOT, "automation", "notebook-bot")
DATA_DIRECTORY = os.path.expanduser("~/Documents/2-personal/notebook-bot")
STATUS_DIRECTORY = os.path.join(DATA_DIRECTORY, ".status")
APPROVALS_DIRECTORY = os.path.join(STATUS_DIRECTORY, "approvals")
CHANNEL_DIRECTORY = os.path.expanduser("~/.claude/channels/dieu-hanh")
LOG_FILE = os.path.join(STATUS_DIRECTORY, "operations-bot.log")
OFFSET_FILE = os.path.join(STATUS_DIRECTORY, "operations-bot-offset")
HEARTBEAT_FILE = os.path.join(STATUS_DIRECTORY, "operations-bot-heartbeat")
SEARCH_PATH = ":".join([os.path.expanduser("~/.bun/bin"), os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin",
                 "/usr/local/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"])
DRY_RUN = False          # --dry-run: in ra thay vì gửi Telegram
PRINTED_CALLS = []


def write_log(text):
    os.makedirs(STATUS_DIRECTORY, exist_ok=True)
    with open(LOG_FILE, "a") as log_handle:
        log_handle.write(time.strftime("%F %T ") + text.replace("\n", " ")[:300] + "\n")


def read_env_value(path, key):
    try:
        for line in open(path):
            if line.startswith(key + "="):
                return line.split("=", 1)[1].strip().strip("'\"")
    except Exception:
        pass
    return ""


TOKEN = read_env_value(os.path.join(CHANNEL_DIRECTORY, ".env"), "TELEGRAM_BOT_TOKEN")


def david_chat_id():
    configured_chat = read_env_value(os.path.join(CHANNEL_DIRECTORY, ".env"), "TELEGRAM_CHAT_ID")
    if configured_chat:
        return configured_chat
    try:
        return str(json.load(open(os.path.expanduser("~/.claude/channels/so-tay/access.json")))["allowFrom"][0])
    except Exception:
        return ""


CHAT_ID = david_chat_id()


def api(method, **parameters):
    if DRY_RUN:
        PRINTED_CALLS.append((method, parameters)); print(f"[{method}] {parameters.get('text', '')}{' ' + str(parameters.get('reply_markup')) if parameters.get('reply_markup') else ''}")
        return {"ok": True, "result": {}}
    for key, value in list(parameters.items()):
        if isinstance(value, (dict, list)):
            parameters[key] = json.dumps(value, ensure_ascii=False)
    encoded_data = urllib.parse.urlencode(parameters).encode()
    wait_seconds = int(parameters.get("timeout", 0)) + 20
    with urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/{method}", data=encoded_data, timeout=wait_seconds) as response:
        return json.load(response)


def send(text, buttons=None, reply_to=None):
    text = text.strip() or "(trống)"
    for i in range(0, len(text), 3800):
        payload = {"chat_id": CHAT_ID, "text": text[i:i + 3800]}
        if buttons and i + 3800 >= len(text):
            payload["reply_markup"] = {"inline_keyboard": buttons}
        if reply_to and i == 0:
            payload["reply_to_message_id"] = reply_to
        try:
            api("sendMessage", **payload)
        except Exception as error:
            write_log(f"gửi lỗi {error}")


def run_command(command, timeout_seconds=120):
    env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE") and key != "TELEGRAM_STATE_DIR"}
    env["PATH"] = SEARCH_PATH
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout_seconds, cwd=BRAIN_ROOT, env=env)
        return (result.stdout + ("\n" + result.stderr if result.returncode and result.stderr else "")).strip()
    except subprocess.TimeoutExpired:
        return "Lệnh chạy quá lâu, đã dừng chờ."
    except Exception as error:
        return f"Lỗi chạy lệnh: {error}"


def strip_accents(text):
    text = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "".join(character for character in text if unicodedata.category(character) != "Mn").strip()


# ---------- Duyệt từ xa ----------

# Giao ước với các tập lệnh trong automation/notebook-bot/archive (bot đã lưu trữ, không còn chạy): remote-approval.py ghi yêu cầu khoá "tool", "session"
# và chờ tệp <mã>.answer ("ok", "no <lý do>" hoặc chữ trả lời); nút bấm mang dữ liệu "approval|<mã>|<lựa chọn>"; session-inbox.py có lệnh con "list", "send"
# và trả chữ đầu "SENT", "UNCLEAR". Lệnh Telegram David gõ (/dang_chay …) là lớp người đọc, giữ nguyên; thư mục kênh ~/.claude/channels/dieu-hanh giữ nguyên.
def pending_approvals():
    """Yêu cầu đang chờ: [(mã, dữ liệu)], bỏ yêu cầu đã có câu trả lời."""
    items = []
    for file_path in sorted(glob.glob(os.path.join(APPROVALS_DIRECTORY, "*.json")), key=os.path.getmtime):
        request_id = os.path.basename(file_path)[:-5]
        if os.path.exists(os.path.join(APPROVALS_DIRECTORY, request_id + ".answer")):
            continue
        try:
            items.append((request_id, json.load(open(file_path))))
        except Exception:
            pass
    return items


AGREE_WORDS = {"ok", "oke", "okay", "duyet", "dong y", "duoc", "cho phep", "lam di", "yes", "y", "co", "uh", "u"}
REFUSE_WORDS = {"khong", "ko", "k", "no", "n", "dung", "tu choi", "thoi", "huy"}


def normalize_reply(request_data, text):
    """Đổi lời David thành nội dung tệp .answer: xin phép → ok / no <lý do>; câu hỏi → nguyên văn."""
    if request_data.get("tool") == "AskUserQuestion":
        return text.strip()
    plain_text = strip_accents(text).rstrip(".! ")
    if plain_text in AGREE_WORDS:
        return "ok"
    first_word = plain_text.split(" ", 1)[0].strip(",.;:!")
    if plain_text in REFUSE_WORDS or first_word in ("khong", "ko", "dung", "thoi"):
        reason = text.strip().split(" ", 1)[1].strip(" ,.;:") if " " in text.strip() else ""
        return ("no " + reason).strip()
    return None


def write_reply(request_id, content):
    if not os.path.exists(os.path.join(APPROVALS_DIRECTORY, request_id + ".json")):
        return False
    with open(os.path.join(APPROVALS_DIRECTORY, request_id + ".answer"), "w") as reply_handle:
        reply_handle.write(content)
    write_log(f"duyệt {request_id}: {content[:60]}")
    return True


def reply_confirmation(request_id, content, request_data):
    if request_data.get("tool") == "AskUserQuestion":
        return f"Đã gửi câu trả lời của anh cho Claude ({request_id})."
    return f"Đã cho phép ({request_id})." if content == "ok" else f"Đã từ chối ({request_id})."


# ---------- Xử lý tin ----------

HELP_TEXT = """Bot Điều hành: điều khiển các phiên Claude trên Mac (ghi nhớ, nhắc việc, thói quen vẫn nhắn bot Sổ nhớ).

• Nhắn một câu bình thường → giao việc cho Claude (mở phiên mới, xem trong app Claude).
• #N <lời> (hoặc trả lời tin #N) → nhắn tiếp cho việc #N.
• đóng #N → đóng phiên việc #N.
• @<tên hoặc số phiên>: <lời> → nhắn cho phiên anh tự mở (xem số bằng /phien).
• Tin 🔐 ❓ → bấm nút, hoặc trả lời tin đó.
• /dang_chay · /viec · /viec_do · /phien · /suc_khoe
• /vang (đi vắng: mọi yêu cầu duyệt lên đây ngay) · /ve (ở máy)"""

COMMANDS = [("dang_chay", "Claude đang làm gì"), ("viec", "Việc đã giao gần đây"), ("viec_do", "Việc dở, chờ anh quyết"),
        ("phien", "Phiên đang mở (để nhắn @số)"), ("suc_khoe", "Sức khoẻ hai bot"), ("vang", "Tôi đi vắng"),
        ("ve", "Tôi ở máy"), ("huong_dan", "Cách dùng bot")]


def recent_tasks(count=8):
    try:
        lines = [line for line in open(os.path.join(DATA_DIRECTORY, "assigned-tasks.md")) if re.match(r"^\| \d+ \|", line)]
    except Exception:
        return "Chưa có việc nào."
    output = []
    for line in lines[-count:]:
        cells = [cell.strip() for cell in line.split("|")]
        output.append(f"#{cells[1]} · {cells[3][:70]} · {cells[5]}")
    return "Việc đã giao gần đây:\n" + "\n".join(output)


def unfinished_tasks():
    try:
        report_text = open(os.path.join(BRAIN_ROOT, "status-report.md")).read()
    except Exception:
        return "Không đọc được status-report.md."
    skipped = ""
    try:
        skipped = strip_accents(open(os.path.join(DATA_DIRECTORY, "skipped.md")).read())
    except Exception:
        pass

    def section(name):
        match = re.search(r"^## " + re.escape(name) + r".*?$(.*?)(?=^## |\Z)", report_text, re.M | re.S)
        return match.group(1) if match else ""
    in_progress = []
    for line in section("Đang làm dở").splitlines():
        if line.startswith("|") and not re.match(r"^\|\s*-", line) and "Việc" not in line.split("|")[1]:
            name = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line.split("|")[1]).strip()
            if name and strip_accents(name)[:30] not in skipped:
                in_progress.append("• " + name[:110])
    questions = [line.strip() for line in section("Câu hỏi còn mở với David").splitlines() if line.strip().startswith(("-", "1", "2", "3", "4", "5"))]
    return ("Đang làm dở:\n" + "\n".join(in_progress[:15]) if in_progress else "Không có việc dở.") + \
           ("\n\nCâu hỏi chờ anh:\n" + "\n".join(question[:200] for question in questions[:8]) if questions else "")


def bot_health():
    output = run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "running-tasks.sh")], 60)
    i = output.find("## Sức khoẻ bot")
    notebook_health = output[i:].strip() if i >= 0 else "(không đọc được phần sức khoẻ bot Sổ nhớ)"
    return notebook_health + f"\n\nBot Điều hành: đang chạy (đã nhận lệnh này)."


POST_PATTERN = re.compile(r"\b(loc lai|loc trung|sua bai|bai dang)\b")


def assign(text):
    if POST_PATTERN.search(strip_accents(text)):   # bài Facebook cá nhân: kèm bối cảnh để phiên làm đúng chỗ
        text = (f"Bài đăng Facebook cá nhân (projects/posting-schedule.md): {text}. Lọc lại = chạy bước 0 của "
               f"automation/schedule/assignment-prompts/weekly-posting-schedule.md rồi bù bài nếu có bài bị bỏ.")
    return run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "assign-task.sh"), text], 60) or "Đã giao."


def handle(text, quoted=None, message_id=None):
    """chu: lời David; tra_loi: chữ của tin David đang trích (nếu có)."""
    text = text.strip()
    if not text:
        return
    plain_text = strip_accents(text)

    # 1. Trả lời (trích) một tin 🔐 ❓ hoặc tin #N.
    if quoted:
        match = re.search(r"Mã yêu cầu: ([A-Z0-9]{4})", quoted)
        if match:
            request_id = match.group(1); file_path = os.path.join(APPROVALS_DIRECTORY, request_id + ".json")
            if not os.path.exists(file_path):
                return send("Yêu cầu này đã hết hạn hoặc đã được xử lý.")
            request_data = json.load(open(file_path)); reply_content = normalize_reply(request_data, text)
            if reply_content is None:
                reply_content = "no " + text   # xin phép mà trả lời bằng câu dài: coi là từ chối kèm lời dặn, để Claude đọc
            write_reply(request_id, reply_content); return send(reply_confirmation(request_id, reply_content, request_data))
        match = re.match(r"^#(\d+)\b", quoted.strip())
        if match:
            return send(run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "assign-task.sh"), "--continue", match.group(1), text], 60))

    # 2. Lệnh.
    if text.startswith("/"):
        command_name = text[1:].split()[0].split("@")[0].lower()
        if command_name in ("start", "huong_dan", "help"):
            return send(HELP_TEXT)
        if command_name == "dang_chay":
            return send(run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "running-tasks.sh"), "--short"], 60))
        if command_name == "viec":
            return send(recent_tasks())
        if command_name == "viec_do":
            return send(unfinished_tasks())
        if command_name == "phien":
            session_list = run_command(["python3", "-I", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "session-inbox.py"), "list"], 30)
            return send((session_list or "Không có phiên Claude nào đang mở.") + "\n\nNhắn: @số: lời của anh")
        if command_name == "suc_khoe":
            return send(bot_health())
        if command_name in ("vang", "ve"):
            open(os.path.join(STATUS_DIRECTORY, "away"), "w").write("1" if command_name == "vang" else "0")
            return send("Đã ghi anh đi vắng: mọi yêu cầu duyệt chuyển lên đây ngay." if command_name == "vang"
                       else "Đã ghi anh ở máy: chỉ chuyển yêu cầu khi Mac không có thao tác 2 phút.")
        return send("Không có lệnh này.\n\n" + HELP_TEXT)

    if plain_text in ("toi di vang", "di vang", "vang"):
        return handle("/vang")
    if plain_text in ("toi ve", "toi ve roi", "toi o may", "toi o may roi"):
        return handle("/ve")

    # 3. #N <lời> · đóng #N.
    match = re.match(r"^(?:dong|dong phien)\s*(?:viec\s*)?#?(\d+)$", plain_text)
    if match:
        return send(run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "assign-task.sh"), "--stop", match.group(1)], 30))
    match = re.match(r"^#(\d+)[\s:,.-]+(.+)$", text, re.S)
    if match:
        return send(run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "assign-task.sh"), "--continue", match.group(1), match.group(2).strip()], 60))

    # 4. @phiên: lời.
    match = re.match(r"^@([^:]{0,60}):\s*(.+)$", text, re.S)
    if match:
        output = run_command(["python3", "-I", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "session-inbox.py"), "send", match.group(1).strip(), match.group(2).strip()], 30)
        if output.startswith("SENT"):
            return send(output.split(":", 1)[1].strip())
        if output.startswith("UNCLEAR"):
            return send(output.split(":", 1)[1].strip() + "\n\nNhắn lại: @số: lời của anh")
        return send(output.split(":", 1)[-1].strip())

    # 5. Câu trả lời ngắn cho yêu cầu duyệt đang chờ.
    pending = pending_approvals()
    is_short = len(text) <= 40
    if pending and is_short:
        if len(pending) == 1:
            request_id, request_data = pending[0]; reply_content = normalize_reply(request_data, text)
            if reply_content is not None:
                write_reply(request_id, reply_content); return send(reply_confirmation(request_id, reply_content, request_data))
        else:
            return send("Đang có nhiều yêu cầu chờ, anh bấm nút ở đúng tin, hoặc trả lời (trích) tin đó:\n" +
                       "\n".join(f"• {request_id} · {request_data.get('session', '')} · {request_data.get('tool', '')}" for request_id, request_data in pending))
    if (len(plain_text) < 12 and not POST_PATTERN.search(plain_text)) or plain_text in AGREE_WORDS or plain_text in REFUSE_WORDS:
        return send("Không có yêu cầu nào đang chờ anh. Muốn giao việc cho Claude thì nhắn rõ việc cần làm.")

    # 6. Còn lại: giao việc mới cho Claude.
    return send(assign(text))


def transcribe_voice(file_id):
    try:
        remote_path = api("getFile", file_id=file_id)["result"]["file_path"]
        local_path = os.path.join(CHANNEL_DIRECTORY, "inbox", f"{int(time.time())}-{os.path.basename(remote_path)}")
        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        urllib.request.urlretrieve(f"https://api.telegram.org/file/bot{TOKEN}/{remote_path}", local_path)
        return run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "voice-messages.sh"), local_path], 300)
    except Exception as error:
        write_log(f"nghe thoại lỗi {error}")
        return ""


def handle_button(query):
    data = query.get("data", ""); message = query.get("message") or {}
    parts = data.split("|")
    reply = ""
    if parts[0] == "approval" and len(parts) == 3:
        request_id, choice = parts[1], parts[2]
        file_path = os.path.join(APPROVALS_DIRECTORY, request_id + ".json")
        if not os.path.exists(file_path) or os.path.exists(os.path.join(APPROVALS_DIRECTORY, request_id + ".answer")):
            reply = "Yêu cầu này đã hết hạn hoặc đã được xử lý."
        else:
            request_data = json.load(open(file_path))
            write_reply(request_id, choice); reply = reply_confirmation(request_id, choice, request_data)
    elif parts[0] == "close" and len(parts) == 2:
        reply = run_command(["bash", os.path.join(NOTEBOOK_BOT_DIRECTORY, "archive", "assign-task.sh"), "--stop", parts[1]], 30)
    try:
        api("answerCallbackQuery", callback_query_id=query["id"], text=reply[:190])
        if message.get("message_id"):
            api("editMessageReplyMarkup", chat_id=CHAT_ID, message_id=message["message_id"], reply_markup={"inline_keyboard": []})
    except Exception as error:
        write_log(f"bấm nút lỗi {error}")
    send("→ " + reply, reply_to=message.get("message_id"))


def handle_update(update):
    if "callback_query" in update:
        query = update["callback_query"]
        if str(query.get("from", {}).get("id")) != CHAT_ID:
            return
        return handle_button(query)
    message = update.get("message") or {}
    if str(message.get("from", {}).get("id")) != CHAT_ID:
        if message:
            write_log(f"bỏ qua tin từ người lạ {message.get('from', {}).get('id')}")
        return
    text = message.get("text") or message.get("caption") or ""
    audio = message.get("voice") or message.get("audio")
    if audio and not text:
        text = transcribe_voice(audio["file_id"])
        if not text:
            return send("Em nghe chưa rõ, anh nhắn lại giúp em.")
        send(f"🎤 {text}")
    quoted = (message.get("reply_to_message") or {}).get("text") or ""
    write_log(f"tin: {text[:120]}")
    handle(text, quoted, message.get("message_id"))


def main():
    global DRY_RUN
    if len(sys.argv) >= 3 and sys.argv[1] == "--dry-run":
        DRY_RUN = True
        handle(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--forward":
        # Bot Sổ nhớ nhận nhầm tin điều khiển phiên Claude: chuyển sang đây xử lý như David nhắn bot Điều hành (28/11/2026).
        forwarded_text = " ".join(sys.argv[2:]).strip()
        write_log(f"chuyển từ Sổ nhớ: {forwarded_text[:120]}")
        send(f"↪️ Chuyển từ Sổ nhớ: {forwarded_text}")
        handle(forwarded_text)
        print("Đã chuyển sang bot Điều hành.")
        return
    if not TOKEN or not CHAT_ID:
        write_log("chưa có token hoặc chat David"); time.sleep(300); return
    try:
        api("setMyCommands", commands=[{"command": command, "description": description} for command, description in COMMANDS])
    except Exception as error:
        write_log(f"setMyCommands lỗi {error}")
    write_log("bot Điều hành bắt đầu")
    offset = int(open(OFFSET_FILE).read().strip() or 0) if os.path.exists(OFFSET_FILE) else 0
    while True:
        open(HEARTBEAT_FILE, "w").write(str(int(time.time())))
        try:
            output = api("getUpdates", offset=offset, timeout=50, allowed_updates=["message", "callback_query"])
        except Exception as error:
            write_log(f"getUpdates lỗi {error}"); time.sleep(10); continue
        for update in output.get("result", []):
            offset = update["update_id"] + 1
            open(OFFSET_FILE, "w").write(str(offset))   # ghi trước khi xử lý: lỗi giữa chừng không lặp lại lệnh giao việc
            try:
                handle_update(update)
            except Exception as error:
                write_log(f"xử lý lỗi {error}")
                send(f"Bot Điều hành gặp lỗi khi xử lý tin này: {error}")


if __name__ == "__main__":
    main()
