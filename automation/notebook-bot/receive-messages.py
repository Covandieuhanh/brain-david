#!/usr/bin/env python3
"""Bộ nhận tin bot Sổ nhớ (Telegram), chạy bằng script, không cần Claude để NHẬN tin (David duyệt 28/11/2026).

Vì sao: trước đây tin đi thẳng vào một phiên Claude chạy ngầm; phiên hết hạn mức / treo / đang mở lại thì tin mất
(25–27/11 mất 6 tin). Nay:
1. Nhận tin (getUpdates), thả 👀, GHI NGUYÊN VĂN vào inbox/<YYYY-MM>.md ngay (tin thoại nghe bằng voice-messages.sh, ảnh / tệp
   tải về ~/.claude/channels/so-tay/inbox/), xếp vào hàng chờ .status/notebook-queue/, rồi mới lưu offset.
2. Luồng xử lý: hàng chờ có tin thì gọi Claude không giao diện (claude -p, Sonnet, dontAsk) trong thư mục sổ, một đợt
   gom mọi tin đang chờ; trong 10 phút thì nối tiếp phiên trước (--resume) để David nói tiếp được. Claude trả lời David bằng
   reply.py. Xong đợt mới xoá tin khỏi hàng chờ.
3. Hết hạn mức: giữ hàng chờ, báo David một lần "⏳ … đã ghi nguyên văn", chờ tới giờ mở lại rồi tự xử lý tiếp.
Thẻ máy ([TOM-TAT-SANG], [HOI-THOI-QUEN], [NHIN-LAI-TUAN]…) vào cùng hàng chờ: bot-watchdog.sh gọi `receive-messages.py --machine "<chữ>"`.

Chạy: launchd com.david.notebook-receiver (bộ cài install-receiver.sh chưa viết). Token: ~/.claude/channels/so-tay/.env. Chỉ nhận tin của David (allowFrom).
Nhật ký: .status/notebook-received.log; số đo: .status/notebook-message.log.
"""
import glob, hashlib, json, os, re, subprocess, sys, threading, time, urllib.parse, urllib.request
from datetime import datetime, timedelta

SCRIPT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIRECTORY = os.path.dirname(os.path.dirname(SCRIPT_DIRECTORY))
DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
STATUS_DIRECTORY = os.path.join(DATA, ".status")
CHANNEL_DIRECTORY = os.path.expanduser("~/.claude/channels/so-tay")
QUEUE_DIRECTORY = os.path.join(STATUS_DIRECTORY, "notebook-queue")
LOG = os.path.join(STATUS_DIRECTORY, "notebook-received.log")
MEASUREMENT_LOG = os.path.join(STATUS_DIRECTORY, "notebook-message.log")
OFFSET = os.path.join(STATUS_DIRECTORY, "notebook-offset")
HEARTBEAT_FILE = os.path.join(STATUS_DIRECTORY, "notebook-heartbeat")
SESSION_FILE = os.path.join(STATUS_DIRECTORY, "notebook-session.json")
USAGE_LIMIT_FILE = os.path.join(STATUS_DIRECTORY, "notebook-usage-limit")
REPLIED_FILE = os.path.join(STATUS_DIRECTORY, "notebook-replied")
PATH = ":".join([os.path.expanduser("~/.bun/bin"), os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin",
                 "/usr/local/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"])
RESUME_WINDOW_SECONDS = 600          # giây: đợt mới trong 10 phút thì nối tiếp phiên Claude trước
BATCH_TIME_LIMIT_SECONDS = 900      # giây: một đợt Claude chạy tối đa


def log(text):
    os.makedirs(STATUS_DIRECTORY, exist_ok=True)
    with open(LOG, "a") as file:
        file.write(time.strftime("%F %T ") + text.replace("\n", " ")[:300] + "\n")


def measure(text):
    with open(MEASUREMENT_LOG, "a") as file:
        file.write(f"{int(time.time())} {text}\n")


def read_env(path, key):
    try:
        for line in open(path):
            if line.startswith(key + "="):
                return line.split("=", 1)[1].strip().strip("'\"")
    except OSError:
        pass
    return ""


TOKEN = read_env(os.path.join(CHANNEL_DIRECTORY, ".env"), "TELEGRAM_BOT_TOKEN")
try:
    CHAT = str(json.load(open(os.path.join(CHANNEL_DIRECTORY, "access.json")))["allowFrom"][0])
except Exception:
    CHAT = ""


def api(command, **parameters):
    for key, value in list(parameters.items()):
        if isinstance(value, (dict, list)):
            parameters[key] = json.dumps(value, ensure_ascii=False)
    payload = urllib.parse.urlencode(parameters).encode()
    with urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/{command}", data=payload,
                                timeout=int(parameters.get("timeout", 0)) + 20) as response:
        return json.load(response)


def send(text):
    for start in range(0, len(text), 3800):
        try:
            api("sendMessage", chat_id=CHAT, text=text[start:start + 3800])
        except Exception as error:
            log(f"gửi lỗi {error}")


def append_inbox(time_text, text):
    path = os.path.join(DATA, "inbox", time_text[:7] + ".md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path) and os.path.getsize(path):
        with open(path, "rb") as file:
            file.seek(-1, 2)
            needs_newline = file.read(1) != b"\n"
    else:
        needs_newline = False
    with open(path, "a", encoding="utf-8") as file:
        file.write(("\n" if needs_newline else "") + f"- {time_text} · {text}\n")


def enqueue(name, payload):
    os.makedirs(QUEUE_DIRECTORY, exist_ok=True)
    temporary = os.path.join(QUEUE_DIRECTORY, "." + name + ".temporary")
    json.dump(payload, open(temporary, "w"), ensure_ascii=False)
    os.replace(temporary, os.path.join(QUEUE_DIRECTORY, name + ".json"))


def download(file_id, original_name=""):
    file = api("getFile", file_id=file_id)["result"]["file_path"]
    saved_path = os.path.join(CHANNEL_DIRECTORY, "inbox", f"{int(time.time() * 1000)}-{original_name or os.path.basename(file)}")
    os.makedirs(os.path.dirname(saved_path), exist_ok=True)
    urllib.request.urlretrieve(f"https://api.telegram.org/file/bot{TOKEN}/{file}", saved_path)
    return saved_path


def run(command, time_limit=300):
    env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE") and key != "TELEGRAM_STATE_DIR"}
    env["PATH"] = PATH
    try:
        response = subprocess.run(command, capture_output=True, text=True, timeout=time_limit, env=env)
        return response.stdout.strip()
    except Exception as error:
        return f"ERROR: {error}"


def receive(update):
    message = update.get("message") or update.get("edited_message") or {}
    if not message:
        return
    if str(message.get("from", {}).get("id")) != CHAT:
        log(f"bỏ qua tin từ người lạ {message.get('from', {}).get('id')}")
        return
    try:
        api("setMessageReaction", chat_id=CHAT, message_id=message["message_id"], reaction=[{"type": "emoji", "emoji": "👀"}])
    except Exception as error:
        log(f"thả cảm xúc lỗi {error}")
    time_text = datetime.fromtimestamp(message.get("date", time.time())).strftime("%Y-%m-%d %H:%M")
    text = (message.get("text") or message.get("caption") or "").strip()
    try:
        audio = message.get("voice") or message.get("audio")
        if audio:
            saved_path = download(audio["file_id"])
            transcript = run(["bash", os.path.join(SCRIPT_DIRECTORY, "voice-messages.sh"), saved_path])
            text = (f"🎤 {transcript}" if transcript and not transcript.startswith("ERROR") else f"[tin thoại chưa nghe được: {saved_path}]") + (f" · {text}" if text else "")
        elif message.get("photo"):
            text = f"[ảnh {download(message['photo'][-1]['file_id'], 'image.jpg')}]" + (f" {text}" if text else "")
        elif message.get("document"):
            document = message["document"]
            text = f"[tệp {download(document['file_id'], document.get('file_name', ''))}]" + (f" {text}" if text else "")
        elif message.get("video") or message.get("video_note"):
            video = message.get("video") or message.get("video_note")
            text = f"[video {download(video['file_id'], 'video.mp4')}]" + (f" {text}" if text else "")
    except Exception as error:
        log(f"tải tệp lỗi {error}")
        attachment = message.get("document") or message.get("audio") or message.get("video") or {}
        if "too big" in str(error).lower() or attachment.get("file_size", 0) > 20 * 1024 * 1024:
            # Telegram không cho bot tải tệp trên 20 MB: tải qua giao thức gốc, không được thì tìm trên Mac (find-large-file.py).
            result = run(["python3", "-I", os.path.join(SCRIPT_DIRECTORY, "find-large-file.py"), attachment.get("file_name", ""),
                          "--message-id", str(message["message_id"])], 600)
            text = f"[tệp trên 20 MB: {result}]" + (f" {text}" if text else "")
        else:
            text = text or "[tệp đính kèm chưa tải được]"
    if not text:
        text = "[sticker hoặc tin không có chữ]"
    one_line = " / ".join(part.strip() for part in text.splitlines() if part.strip())
    if "edited_message" in update:
        one_line = f"(sửa tin lúc {datetime.now().strftime('%H:%M')}) {one_line}"
    append_inbox(time_text, one_line)
    reply_to_text = ((message.get("reply_to_message") or {}).get("text") or "")[:200].replace("\n", " / ")
    enqueue(f"{update['update_id']:012d}", {"kind": "david", "id": message["message_id"], "time_text": time_text, "timestamp": message.get("date", time.time()),
                                         "text": one_line, "reply_to_text": reply_to_text})
    measure(f"received {message['message_id']}")
    log(f"nhận tin {message['message_id']}: {one_line[:100]}")


# ---------------- Luồng xử lý bằng Claude ----------------

def read_usage_limit():
    try:
        return float(open(USAGE_LIMIT_FILE).read().strip())
    except (OSError, ValueError):
        return 0


def reopen_time(text):
    """Đoán giờ hạn mức mở lại từ câu "resets 5:30pm" / "resets Nov 27 at 1pm"; không đoán được thì 30 phút."""
    now = datetime.now()
    match = re.search(r"resets\s+(?:([A-Z][a-z]{2})\s+(\d{1,2})\s+at\s+)?(\d{1,2})(?::(\d{2}))?\s*(am|pm)", text or "", re.I)
    if not match:
        return time.time() + 1800
    month, day, hour, minute, meridiem = match.groups()
    hour = int(hour) % 12 + (12 if meridiem.lower() == "pm" else 0)
    target = now.replace(hour=hour, minute=int(minute or 0), second=0, microsecond=0)
    if month:
        try:
            target = target.replace(month=datetime.strptime(month, "%b").month, day=int(day))
        except ValueError:
            pass
    if target <= now:
        target += timedelta(days=1)
    return target.timestamp() + 60


def run_batch():
    queue_files = sorted(glob.glob(os.path.join(QUEUE_DIRECTORY, "*.json")))
    if not queue_files:
        return
    queued = []
    for queue_file in queue_files:
        try:
            queued.append((queue_file, json.load(open(queue_file))))
        except (OSError, ValueError):
            os.remove(queue_file)
    if not queued:
        return
    lines = []
    for _, item in queued:
        if item.get("kind") == "machine":
            lines.append(item["text"])
        else:
            lines.append(f"- #{item['id']} · {item['time_text']} · {item['text']}" + (f" · (trả lời tin: {item['reply_to_text']})" if item.get("reply_to_text") else ""))
    has_david_message = any(item.get("kind") != "machine" for _, item in queued)
    prompt = ("Tin mới cho thư ký. Tin của David (dòng bắt đầu bằng #) máy đã ghi nguyên văn vào hộp thư, không ghi lại hộp thư.\n"
                + "\n".join(lines) +
                "\n\nXử lý theo CLAUDE.md. Trả lời David bằng reply.py (một tin gộp cho các tin trên; thẻ máy làm theo bảng \"Tin máy gửi\").")
    command = ["claude", "-p", prompt, "--output-format", "json", "--model", "sonnet", "--permission-mode", "dontAsk",
            "--tools", "Read,Edit,Write,Grep,Glob,Bash", "--settings", os.path.join(SCRIPT_DIRECTORY, "settings-processing.json")]
    try:
        previous_session = json.load(open(SESSION_FILE))
        if time.time() - previous_session.get("timestamp", 0) < RESUME_WINDOW_SECONDS and previous_session.get("session_id"):
            command += ["--resume", previous_session["session_id"]]
    except (OSError, ValueError):
        pass
    env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE") and key != "TELEGRAM_STATE_DIR"}
    env.update(PATH=PATH, NOTEBOOK_BOT_SESSION="1", ENABLE_CLAUDEAI_MCP_SERVERS="false", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
               ENABLE_TOOL_SEARCH="false", LANG="en_US.UTF-8")
    token_file = os.path.join(CHANNEL_DIRECTORY, "claude-token")
    if os.path.exists(token_file) and os.path.getsize(token_file):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(token_file).read().strip()
    if os.path.exists(REPLIED_FILE):
        os.remove(REPLIED_FILE)
    started_at = time.time()
    try:
        process = subprocess.run(command, capture_output=True, text=True, timeout=BATCH_TIME_LIMIT_SECONDS, cwd=DATA, env=env)
        output, error_output, exit_code = process.stdout, process.stderr, process.returncode
    except subprocess.TimeoutExpired:
        output, error_output, exit_code = "", "quá thời gian", -1
    result = {}
    try:
        result = json.loads(output.strip().splitlines()[-1]) if output.strip() else {}
    except ValueError:
        pass
    result_text = str(result.get("result", "")) + " " + error_output
    if "--resume" in command and (exit_code != 0 or result.get("is_error")) and re.search(r"No conversation|not found|resume", result_text, re.I):
        os.remove(SESSION_FILE)  # phiên cũ không mở lại được: lần sau mở phiên mới
        return
    limit_hit = re.search(r"hit your .{0,20}limit|usage limit|limit reached|out of (extra )?usage|rate.?limit", result_text, re.I)
    if limit_hit:
        reopen_at = reopen_time(result_text)
        open(USAGE_LIMIT_FILE, "w").write(str(reopen_at))
        measure("usage-limit-reached " + " ".join(str(item.get("id", "machine")) for _, item in queued))
        log(f"hết hạn mức, chờ tới {datetime.fromtimestamp(reopen_at):%H:%M %d/%m}")
        alert_file = os.path.join(STATUS_DIRECTORY, "notebook-limit-alert")
        if has_david_message and (not os.path.exists(alert_file) or open(alert_file).read().strip() != str(int(reopen_at))):
            send(f"⏳ Claude đang hết hạn mức, khoảng {datetime.fromtimestamp(reopen_at):%H:%M} ngày {datetime.fromtimestamp(reopen_at):%d/%m} mới có lại. "
                "Tin của anh đã ghi nguyên văn vào hộp thư; có hạn mức lại em phân loại và trả lời ngay, anh cứ nhắn bình thường.")
            open(alert_file, "w").write(str(int(reopen_at)))
        return
    if exit_code != 0 or result.get("is_error"):
        attempt = int(open(os.path.join(STATUS_DIRECTORY, "notebook-consecutive-errors")).read() or 0) + 1 if os.path.exists(os.path.join(STATUS_DIRECTORY, "notebook-consecutive-errors")) else 1
        open(os.path.join(STATUS_DIRECTORY, "notebook-consecutive-errors"), "w").write(str(attempt))
        measure("error " + " ".join(str(item.get("id", "machine")) for _, item in queued))
        log(f"đợt lỗi lần {attempt}: thoát {exit_code} {result_text[:200]}")
        if attempt == 3 and has_david_message:
            send("⚠ Thư ký đang gặp lỗi khi xử lý tin (đã thử 3 lần). Tin của anh vẫn được giữ trong hộp thư và hàng chờ; máy tự thử lại.")
        open(USAGE_LIMIT_FILE, "w").write(str(time.time() + min(120 * attempt, 1800)))
        return
    for queue_file, _ in queued:
        try:
            os.remove(queue_file)
        except OSError:
            pass
    if os.path.exists(os.path.join(STATUS_DIRECTORY, "notebook-consecutive-errors")):
        os.remove(os.path.join(STATUS_DIRECTORY, "notebook-consecutive-errors"))
    if result.get("session_id"):
        json.dump({"session_id": result["session_id"], "timestamp": time.time()}, open(SESSION_FILE, "w"))
    delay_seconds = int(time.time() - min(item.get("timestamp", started_at) for _, item in queued))
    measure(f"done {delay_seconds} " + " ".join(str(item.get("id", "machine")) for _, item in queued))
    log(f"xong đợt {len(queued)} tin, {int(time.time() - started_at)}s")
    if has_david_message and not os.path.exists(REPLIED_FILE):
        send("Đã ghi vào hộp thư.")
        log("Claude không trả lời, gửi câu mặc định")


def processing_loop():
    while True:
        try:
            if time.time() >= read_usage_limit():
                run_batch()
        except Exception as error:
            log(f"luồng xử lý lỗi {error}")
            time.sleep(30)
        time.sleep(2)


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--machine":
        text = " ".join(sys.argv[2:]).strip()
        name = "machine-" + hashlib.md5(text.encode()).hexdigest()[:16]   # cùng một chữ thì cùng tên: bot-watchdog gọi lại không bị trùng
        enqueue(name, {"kind": "machine", "text": text, "timestamp": time.time()})
        print(f"Đã xếp vào hàng chờ: {text[:60]}")
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--is-queued":
        text = " ".join(sys.argv[2:]).strip()
        sys.exit(0 if os.path.exists(os.path.join(QUEUE_DIRECTORY, "machine-" + hashlib.md5(text.encode()).hexdigest()[:16] + ".json")) else 1)
    if not TOKEN or not CHAT:
        log("chưa có token hoặc chat David"); time.sleep(300); return
    log("bộ nhận tin Sổ nhớ bắt đầu")
    threading.Thread(target=processing_loop, daemon=True).start()
    offset = int(open(OFFSET).read().strip() or 0) if os.path.exists(OFFSET) else 0
    while True:
        open(HEARTBEAT_FILE, "w").write(str(int(time.time())))
        try:
            updates = api("getUpdates", offset=offset, timeout=50, allowed_updates=["message", "edited_message"])
        except Exception as error:
            log(f"getUpdates lỗi {error}"); time.sleep(10); continue
        for update in updates.get("result", []):
            try:
                receive(update)
            except Exception as error:
                log(f"nhận lỗi {error}")
            offset = update["update_id"] + 1
            open(OFFSET, "w").write(str(offset))   # lưu sau khi đã ghi hộp thư và hàng chờ: tắt giữa chừng thì nhận lại, không mất


if __name__ == "__main__":
    main()
