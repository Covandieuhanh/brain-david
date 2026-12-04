#!/usr/bin/env python3
"""Lấy tệp quá 20 MB mà Telegram không cho bot tải (David 02/12/2026: "quan trọng là tôi cần kết quả phải hoạt động được").

Hai cách, theo thứ tự:
1. Có mã tin Telegram (--message-id) và mã ứng dụng Telegram (TELEGRAM_API_ID, TELEGRAM_API_HASH trong ~/.claude/channels/so-tay/.env,
   David tự lấy ở my.telegram.org): tải thẳng qua giao thức gốc MTProto bằng thư viện Telethon, đăng nhập bằng chính token bot,
   giới hạn 2 GB, tệp gửi từ điện thoại hay máy nào cũng tải được. Thư viện nằm trong môi trường Python riêng
   ~/.local/share/notebook-bot-environment (install.sh tạo).
2. Không tải được theo cách 1: tìm chính tệp đó trên Mac theo tên (tệp David gửi từ Mac thường vẫn còn trên Mac).


Vì sao: Telegram chỉ cho bot tải tệp tối đa 20 MB. Bản ghi âm buổi họp dài (ví dụ "Bản ghi mới 38.m4a", 74 phút, 37 MB) thì bot
không nghe được. Tệp David gửi từ Mac thường vẫn còn trên Mac (thư mục Tải về, Màn hình, iCloud Drive, Google Drive), nên script
tìm theo tên tệp, chép vào thư mục tệp đính kèm của bot, rồi chép lời nếu là tệp tiếng hoặc video.

Dùng (bot Thư ký gọi khi công cụ tải tệp đính kèm báo tệp quá lớn):
  python3 -I find-large-file.py "<tên tệp đúng như trong tin Telegram>" --message-id <message_id của tin>
In ra một dòng kết quả để bot trả lời David. Tệp tiếng hoặc video thì việc chép lời chạy nền, từng đoạn 30 giây (khoảng 3 phút cho mỗi 10 phút ghi âm);
chép xong, script ghi lời vào sổ nhớ ở thư mục transcription/ và tự nhắn David qua report.sh (tin có số #N).
Không tìm thấy thì in hướng dẫn để David đưa tệp lên Mac (AirDrop vào thư mục Tải về, hoặc Drive), rồi nhắn lại để bot tìm lần nữa.
"""
import json, os, shutil, subprocess, sys, time, unicodedata

SCRIPT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
TRANSCRIPTION_DIRECTORY = os.path.join(DATA, "transcription")
ATTACHMENT_DIRECTORY = os.path.expanduser("~/.claude/channels/so-tay/inbox")
PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
SEARCH_DIRECTORIES = ["~/Downloads", "~/Desktop", "~/Documents", "~/Movies", "~/Music",
                      "~/Library/Mobile Documents/com~apple~CloudDocs", "~/Library/CloudStorage"]
MEDIA_EXTENSIONS = {".m4a", ".mp3", ".wav", ".aac", ".ogg", ".oga", ".opus", ".flac", ".mp4", ".mov", ".m4v", ".webm"}
MAXIMUM_AGE_DAYS = 7                 # chỉ lấy tệp sửa trong 7 ngày gần đây, tránh nhầm tệp cũ trùng tên
CHANNEL_DIRECTORY = os.path.expanduser("~/.claude/channels/so-tay")
ENVIRONMENT_PYTHON = os.path.expanduser("~/.local/share/notebook-bot-environment/bin/python")
CHUNK_TRANSCRIBE_SCRIPT = os.path.join(os.path.dirname(os.path.dirname(SCRIPT_DIRECTORY)),
                                       "skills/video-production/edit-video-by-style/scripts/transcribe-by-chunks.py")


def normalize(text):
    """Tên tệp tiếng Việt trên macOS có thể lưu dạng dấu tách rời (NFD), Telegram gửi dạng dấu liền (NFC): đưa về một dạng."""
    return unicodedata.normalize("NFC", text).strip().lower()


def find_file(name):
    wanted = normalize(name)
    found = []
    # Spotlight tìm nhanh trên toàn ổ đĩa người dùng.
    try:
        output = subprocess.run(["mdfind", "-onlyin", os.path.expanduser("~"), f'kMDItemFSName == "{name}"c'],
                                capture_output=True, text=True, timeout=30).stdout
        found += [line for line in output.splitlines() if line]
    except Exception:
        pass
    # Spotlight có thể chưa đánh chỉ mục tệp vừa tải: duyệt thêm các thư mục hay chứa tệp.
    for directory in SEARCH_DIRECTORIES:
        root = os.path.expanduser(directory)
        if not os.path.isdir(root):
            continue
        for current, folders, files in os.walk(root):
            folders[:] = [folder for folder in folders if not folder.startswith(".") and folder != "node_modules"]
            if current.count(os.sep) - root.count(os.sep) >= 4:
                folders[:] = []
            found += [os.path.join(current, file) for file in files if normalize(file) == wanted]
    limit = time.time() - MAXIMUM_AGE_DAYS * 86400
    candidates = {os.path.realpath(path) for path in found
                  if os.path.isfile(path) and normalize(os.path.basename(path)) == wanted and os.path.getmtime(path) >= limit
                  and not path.startswith(ATTACHMENT_DIRECTORY)}
    return max(candidates, key=os.path.getmtime) if candidates else ""


def read_env(key):
    try:
        for line in open(os.path.join(CHANNEL_DIRECTORY, ".env")):
            if line.startswith(key + "="):
                return line.split("=", 1)[1].strip().strip("'\"")
    except OSError:
        pass
    return ""


def download_by_protocol(message_id, output_file):
    """Chạy trong môi trường Python riêng (có Telethon): tải tệp của tin message_id về output_file. In "OK" hoặc lý do lỗi."""
    import asyncio
    from telethon import TelegramClient
    api_id, api_hash, token = read_env("TELEGRAM_API_ID"), read_env("TELEGRAM_API_HASH"), read_env("TELEGRAM_BOT_TOKEN")
    if not (api_id and api_hash and token):
        print("THIẾU MÃ ỨNG DỤNG: chưa có TELEGRAM_API_ID hoặc TELEGRAM_API_HASH trong .env của bot"); sys.exit(3)

    async def work():
        # receive_updates=False: phiên này chỉ tải tệp, không nhận tin, để không giành tin của bot đang chạy.
        client = TelegramClient(os.path.join(CHANNEL_DIRECTORY, "large-file"), int(api_id), api_hash, receive_updates=False)
        await client.start(bot_token=token)
        try:
            message = await client.get_messages(None, ids=int(message_id))
            if not message or not message.media:
                print(f"KHÔNG CÓ TỆP: tin {message_id} không có tệp đính kèm"); sys.exit(4)
            # Telethon tự thêm đuôi tệp khi output_file không có đuôi, nên trả về đường dẫn thật đã ghi.
            return await client.download_media(message, file=output_file)
        finally:
            await client.disconnect()
    saved_path = asyncio.run(work())
    print("OK")
    print(json.dumps(saved_path or output_file))  # Dạng JSON để tên tệp có ký tự xuống dòng không bị cắt.


def transcribe(source, output_file):
    """Chạy nền: chép lời theo từng đoạn 30 giây, kiểm độ phủ, ghi vào sổ, nhắn David.

    Không chép cả tệp một lần: với bản ghi 74 phút (02/12/2026) whisper lặp câu bịa từ phút 7 và dừng ở phút 19.
    Chép theo đoạn dùng script sẵn có của bộ dựng video (transcribe-by-chunks.py), mỗi đoạn tự lọc câu bịa.
    """
    environment = {"PATH": PATH + ":" + os.path.expanduser("~/.local/bin"), "HOME": os.path.expanduser("~")}
    work_directory = output_file + ".work"
    os.makedirs(work_directory, exist_ok=True)
    duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", source],
                                             env=environment, text=True).strip())
    subprocess.run(["python3", "-I", CHUNK_TRANSCRIBE_SCRIPT, source, work_directory, "30"], env=environment, check=True,
                   stdout=subprocess.DEVNULL)
    rows = []
    for line in open(os.path.join(work_directory, "merged-transcript.txt"), encoding="utf-8"):
        try:
            times, text = line.split("]", 1)
            start_second, end_second = (float(value) for value in times.strip("[ ").split("→"))
            rows.append((start_second, end_second, text.strip()))
        except ValueError:
            continue
    # Kiểm độ phủ: bao nhiêu phút trong bản ghi có lời; lời trùng lặp liên tục là dấu hiệu mô hình bịa.
    covered_minutes = len({int(start_second // 60) for start_second, _, _ in rows})
    total_minutes = max(1, int(duration // 60) + 1)
    distinct_ratio = len({text for _, _, text in rows}) / max(1, len(rows))
    passed = covered_minutes / total_minutes >= 0.7 and distinct_ratio >= 0.7
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(f"# Lời chép tự động: {os.path.basename(source)}\n\nTệp gốc: {source}\n"
                   f"Chép lúc: {time.strftime('%Y-%m-%d %H:%M')} bằng whisper trên Mac, từng đoạn 30 giây. Độ dài {duration / 60:.0f} phút, "
                   f"có lời ở {covered_minutes}/{total_minutes} phút. Tên riêng và con số cần đối chiếu với tệp gốc.\n\n")
        for start_second, _, text in rows:
            file.write(f"[{int(start_second // 3600):02d}:{int(start_second % 3600 // 60):02d}:{int(start_second % 60):02d}] {text}\n")
    shutil.rmtree(work_directory, ignore_errors=True)
    relative = os.path.relpath(output_file, DATA)
    state = "đã chép xong" if passed else "chép lời chưa đạt"
    subprocess.run(["bash", os.path.join(SCRIPT_DIRECTORY, "add-row.sh"), f"inbox/{time.strftime('%Y-%m')}.md",
                    f"- {time.strftime('%Y-%m-%d %H:%M')} · (máy) {state} lời tệp {os.path.basename(source)} "
                    f"({covered_minutes}/{total_minutes} phút có lời): {relative}"], env=environment)
    if passed:
        message = (f"Em đã nghe xong {os.path.basename(source).split('-', 1)[-1]} ({duration / 60:.0f} phút, có lời ở {covered_minutes}/{total_minutes} phút), "
                   f"lời chép lưu ở sổ nhớ: {relative}. Anh nhắn \"tóm tắt bản ghi\" để em rút ra điều đã chốt, con số, việc mỗi bên.")
    else:
        message = (f"Em đã lấy được {os.path.basename(source).split('-', 1)[-1]} nhưng chép lời chưa đạt (chỉ có lời ở {covered_minutes}/{total_minutes} phút). "
                   f"Bản chép dở lưu ở {relative}; anh giao một phiên Claude trong app chép lại giúp em.")
    # Gửi qua report.sh để tin máy gửi thẳng cũng có số #N ở dòng đầu (reply.py không đánh số; David nhắc đánh số #N nhiều lần, lần gần nhất 02/12/2026).
    subprocess.run(["bash", os.path.join(SCRIPT_DIRECTORY, "report.sh"), message], env=environment)


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "--transcribe":
        try:
            transcribe(sys.argv[2], sys.argv[3])
        except Exception as error:
            # Chép lời hỏng thì vẫn báo David, không để David chờ mãi.
            subprocess.run(["bash", os.path.join(SCRIPT_DIRECTORY, "report.sh"),
                            f"Em đã lấy được tệp {os.path.basename(sys.argv[2])} nhưng chép lời bị lỗi ({str(error)[:150]}). "
                            f"Tệp lưu ở {sys.argv[2]}; anh giao một phiên Claude trong app xử lý giúp em."], env={"PATH": PATH, "HOME": os.path.expanduser("~")})
            raise
        return
    if len(sys.argv) >= 4 and sys.argv[1] == "--protocol-download":
        download_by_protocol(sys.argv[2], sys.argv[3]); return
    arguments = sys.argv[1:]
    message_id = ""
    if "--message-id" in arguments:
        position = arguments.index("--message-id")
        message_id = arguments[position + 1] if position + 1 < len(arguments) else ""
        del arguments[position:position + 2]
    name = " ".join(arguments).strip()
    # Tin không kèm tên tệp vẫn tải được bằng mã tin; chỉ dừng khi thiếu cả tên tệp lẫn mã tin.
    if not name and not message_id:
        print("Dùng: find-large-file.py \"<tên tệp>\" --message-id <mã tin>"); sys.exit(2)
    source, protocol_note = "", ""
    if message_id:
        os.makedirs(ATTACHMENT_DIRECTORY, exist_ok=True)
        target = os.path.join(ATTACHMENT_DIRECTORY, f"{int(time.time() * 1000)}-{os.getpid()}-{name or 'telegram-file'}")
        if os.path.exists(ENVIRONMENT_PYTHON):
            try:
                # Giới hạn 9 phút, dưới mức 10 phút mà bot đặt cho lệnh Bash (luật bot).
                result = subprocess.run([ENVIRONMENT_PYTHON, "-I", os.path.abspath(__file__), "--protocol-download", message_id, target],
                                        capture_output=True, text=True, timeout=540)
                output_lines = (result.stdout.strip() + "\n" + result.stderr.strip()).strip().splitlines()
                # Dòng thứ hai là đường dẫn thật (tin không kèm tên tệp thì tên đích không có đuôi và Telethon tự thêm đuôi; 02/12/2026 script báo nhầm là không tải được).
                try:
                    saved_path = json.loads(output_lines[1]) if len(output_lines) > 1 else target
                except ValueError:
                    saved_path = target
                if output_lines and output_lines[0] == "OK" and os.path.isfile(saved_path):
                    source = target = saved_path
                else:
                    protocol_note = (output_lines[-1] if output_lines else "lỗi không rõ")[:200]
            except subprocess.TimeoutExpired:
                protocol_note = "tải quá 9 phút"
            if not source and os.path.exists(target):
                try:
                    os.remove(target)
                except OSError:
                    pass  # Xoá tệp tải dở không được thì vẫn đi tiếp sang bước tìm trên Mac.
        else:
            protocol_note = "chưa cài môi trường Python riêng (chạy install.sh)"
    if not source and name:
        source = find_file(name)
    if not source:
        if protocol_note:
            print(f"(tải qua giao thức gốc chưa được: {protocol_note})")
        print(f"KHÔNG THẤY: tệp \"{name}\" chưa có trên Mac. Trả lời David: \"Telegram không cho bot tải tệp trên 20 MB và em chưa thấy tệp này "
              f"trên Mac. Anh lưu tệp vào thư mục Tải về của Mac (AirDrop từ điện thoại, hoặc tải từ Telegram trên Mac) rồi nhắn 'tìm lại tệp', em tự nghe.\"")
        sys.exit(1)
    os.makedirs(ATTACHMENT_DIRECTORY, exist_ok=True)
    if source.startswith(ATTACHMENT_DIRECTORY):
        copied = source
        source = "Telegram"
    else:
        copied = os.path.join(ATTACHMENT_DIRECTORY, f"{int(time.time() * 1000)}-{os.path.basename(source)}")
        shutil.copy2(source, copied)
    size = os.path.getsize(copied) / 1024 / 1024
    if os.path.splitext(copied)[1].lower() not in MEDIA_EXTENSIONS:
        print(f"ĐÃ LẤY: {copied} ({size:.0f} MB, lấy từ {source}). Đọc tệp này như tệp đính kèm bình thường.")
        return
    os.makedirs(TRANSCRIPTION_DIRECTORY, exist_ok=True)
    # Tên tệp lời chép theo lớp máy đọc (quy trình đặt tên và đổi tên, mã A11): ngày giờ tới giây, mã tiến trình (hai lượt cùng lúc không ghi đè nhau) cộng chữ "recording", không lấy tên tệp do người đặt; tên gốc vẫn ghi ở đầu tệp lời chép.
    output_file = os.path.join(TRANSCRIPTION_DIRECTORY, time.strftime("%Y-%m-%d-%H%M%S-") + f"{os.getpid()}-recording.md")
    log_file = open(os.path.join(DATA, ".status", "find-large-file.log"), "a")
    subprocess.Popen([sys.executable, "-I", os.path.abspath(__file__), "--transcribe", copied, output_file],
                     stdout=log_file, stderr=log_file, stdin=subprocess.DEVNULL, start_new_session=True)
    print(f"ĐANG NGHE: đã lấy tệp ({size:.0f} MB, từ {source}); máy đang chép lời chạy nền, xong sẽ tự nhắn David và lưu ở "
          f"{os.path.relpath(output_file, DATA)}. Trả lời David: \"Em đã lấy được tệp, đang nghe; nghe xong em nhắn anh.\"")


if __name__ == "__main__":
    main()
