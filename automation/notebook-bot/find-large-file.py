#!/usr/bin/env python3
"""Lấy tệp quá 20 MB mà Telegram không cho bot tải, bằng cách tìm chính tệp đó trên Mac (David 02/12/2026).

Vì sao: Telegram chỉ cho bot tải tệp tối đa 20 MB. Bản ghi âm buổi họp dài (ví dụ "Bản ghi mới 38.m4a", 74 phút, 37 MB) thì bot
không nghe được. Tệp David gửi từ Mac thường vẫn còn trên Mac (thư mục Tải về, Màn hình, iCloud Drive, Google Drive), nên script
tìm theo tên tệp, chép vào thư mục tệp đính kèm của bot, rồi chép lời nếu là tệp tiếng hoặc video.

Dùng (bot Thư ký gọi khi công cụ tải tệp đính kèm báo tệp quá lớn):
  python3 -I find-large-file.py "<tên tệp đúng như trong tin Telegram>"
In ra một dòng kết quả để bot trả lời David. Tệp tiếng hoặc video thì việc chép lời chạy nền (khoảng 1 phút cho mỗi 10 phút ghi âm);
chép xong, script ghi lời vào sổ nhớ ở thư mục transcription/ và tự nhắn David qua reply.py.
Không tìm thấy thì in hướng dẫn để David đưa tệp lên Mac (AirDrop vào thư mục Tải về, hoặc Drive), rồi nhắn lại để bot tìm lần nữa.
"""
import os, shutil, subprocess, sys, time, unicodedata

SCRIPT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
TRANSCRIPTION_DIRECTORY = os.path.join(DATA, "transcription")
ATTACHMENT_DIRECTORY = os.path.expanduser("~/.claude/channels/so-tay/inbox")
PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
SEARCH_DIRECTORIES = ["~/Downloads", "~/Desktop", "~/Documents", "~/Movies", "~/Music",
                      "~/Library/Mobile Documents/com~apple~CloudDocs", "~/Library/CloudStorage"]
MEDIA_EXTENSIONS = {".m4a", ".mp3", ".wav", ".aac", ".ogg", ".oga", ".opus", ".flac", ".mp4", ".mov", ".m4v", ".webm"}
MAXIMUM_AGE_DAYS = 7                 # chỉ lấy tệp sửa trong 7 ngày gần đây, tránh nhầm tệp cũ trùng tên
MODEL_FILE = os.environ.get("WHISPER_MODEL", os.path.expanduser("~/whisper-models/ggml-large-v3-turbo.bin"))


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


def transcribe(source, output_file):
    """Chạy nền: chép lời có mốc thời gian, ghi vào sổ, nhắn David."""
    environment = {"PATH": PATH, "HOME": os.path.expanduser("~")}
    work_directory = output_file + ".work"
    os.makedirs(work_directory, exist_ok=True)
    audio_file = os.path.join(work_directory, "audio.wav")
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", source, "-af", "loudnorm", "-ar", "16000", "-ac", "1", audio_file],
                   env=environment, check=True)
    result = subprocess.run(["whisper-cli", "-m", MODEL_FILE, "-l", "vi", "-np", "-t", "8", "-f", audio_file],
                            capture_output=True, text=True, env=environment)
    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(f"# Lời chép tự động: {os.path.basename(source)}\n\nTệp gốc: {source}\n"
                   f"Chép lúc: {time.strftime('%Y-%m-%d %H:%M')} bằng whisper trên Mac; tên riêng và con số cần đối chiếu với tệp gốc.\n\n")
        file.write("\n".join(lines) + "\n")
    shutil.rmtree(work_directory, ignore_errors=True)
    relative = os.path.relpath(output_file, DATA)
    subprocess.run(["bash", os.path.join(SCRIPT_DIRECTORY, "add-row.sh"), f"inbox/{time.strftime('%Y-%m')}.md",
                    f"- {time.strftime('%Y-%m-%d %H:%M')} · (máy) đã chép xong lời tệp {os.path.basename(source)}: {relative}"], env=environment)
    subprocess.run(["python3", "-I", os.path.join(SCRIPT_DIRECTORY, "reply.py"),
                    f"Em đã nghe xong {os.path.basename(source)} ({len(lines)} đoạn), lời chép lưu ở sổ nhớ: {relative}. "
                    f"Anh nhắn \"tóm tắt bản ghi\" để em rút ra con số, việc mỗi bên và điều đã chốt."], env=environment)


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--transcribe":
        transcribe(sys.argv[2], sys.argv[3]); return
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("Dùng: find-large-file.py \"<tên tệp>\""); sys.exit(2)
    name = sys.argv[1].strip()
    source = find_file(name)
    if not source:
        print(f"KHÔNG THẤY: tệp \"{name}\" chưa có trên Mac. Trả lời David: \"Telegram không cho bot tải tệp trên 20 MB và em chưa thấy tệp này "
              f"trên Mac. Anh lưu tệp vào thư mục Tải về của Mac (AirDrop từ điện thoại, hoặc tải từ Telegram trên Mac) rồi nhắn 'tìm lại tệp', em tự nghe.\"")
        sys.exit(1)
    os.makedirs(ATTACHMENT_DIRECTORY, exist_ok=True)
    copied = os.path.join(ATTACHMENT_DIRECTORY, f"{int(time.time() * 1000)}-{os.path.basename(source)}")
    shutil.copy2(source, copied)
    size = os.path.getsize(copied) / 1024 / 1024
    if os.path.splitext(copied)[1].lower() not in MEDIA_EXTENSIONS:
        print(f"ĐÃ LẤY: {copied} ({size:.0f} MB, lấy từ {source}). Đọc tệp này như tệp đính kèm bình thường.")
        return
    os.makedirs(TRANSCRIPTION_DIRECTORY, exist_ok=True)
    output_file = os.path.join(TRANSCRIPTION_DIRECTORY, time.strftime("%Y-%m-%d-") + os.path.splitext(os.path.basename(source))[0] + ".md")
    log_file = open(os.path.join(DATA, ".status", "find-large-file.log"), "a")
    subprocess.Popen([sys.executable, "-I", os.path.abspath(__file__), "--transcribe", copied, output_file],
                     stdout=log_file, stderr=log_file, stdin=subprocess.DEVNULL, start_new_session=True)
    print(f"ĐANG NGHE: đã lấy tệp từ Mac ({size:.0f} MB, {source}); máy đang chép lời chạy nền, xong sẽ tự nhắn David và lưu ở "
          f"{os.path.relpath(output_file, DATA)}. Trả lời David: \"Em đã lấy được tệp trên Mac, đang nghe; nghe xong em nhắn anh.\"")


if __name__ == "__main__":
    main()
