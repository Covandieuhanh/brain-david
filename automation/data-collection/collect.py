#!/usr/bin/env python3
"""Máy gom: đọc phần MỚI kể từ lần trước ở mọi nguồn của David, ghi một file ngày.

Không gọi AI, không tốn token. Dữ liệu ra chỉ ở máy (~/Documents/2-personal/notebook-bot/data-store/), không lên GitHub.
Chạy:  python3 -I automation/data-collection/collect.py [--first-of-day N] [--dry-run]
  --first-of-day N  lần đầu (chưa có mốc) lấy N ngày gần nhất (mặc định 7)
  --dry-run             in ra màn hình, không ghi file, không dời mốc
Nguồn và lý do: skills/productize/SKILL.md mục "Nguồn".
"""
import difflib, glob, hashlib, json, os, re, sys, time
from datetime import datetime

HOME = os.path.expanduser("~")
NOTEBOOK_DIRECTORY = f"{HOME}/Documents/2-personal/notebook-bot"
STORE_DIRECTORY = f"{NOTEBOOK_DIRECTORY}/data-store"
MILESTONE_FILE = f"{STORE_DIRECTORY}/.milestone.json"
BACKUP_DIRECTORY = f"{STORE_DIRECTORY}/.backup-copy"
SECTION_CHARACTER_LIMIT = 15000      # ký tự tối đa mỗi mục trong file ngày
MESSAGE_CHARACTER_LIMIT = 700        # ký tự tối đa mỗi lời David trong phiên

args = sys.argv[1:]
DRY_RUN = "--dry-run" in args
FIRST_RUN_DAYS = int(args[args.index("--first-of-day") + 1]) if "--first-of-day" in args else 7

milestone = json.load(open(MILESTONE_FILE)) if os.path.exists(MILESTONE_FILE) else {}
first_run = not milestone
cutoff_time = time.time() - FIRST_RUN_DAYS * 86400 if first_run else 0
new_milestone = {}


def read_text(path):
    try:
        return open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


def changed(path):
    """True nếu file đổi kể từ lần trước (theo mtime + kích thước)."""
    try:
        file_stat = os.stat(path)
    except OSError:
        return False
    version = f"{file_stat.st_mtime:.0f}:{file_stat.st_size}"
    previous = milestone.get("file_versions", {}).get(path)
    new_milestone.setdefault("file_versions", {})[path] = version
    if previous == version:
        return False
    if previous is None and first_run and file_stat.st_mtime < cutoff_time:
        return False
    return True


def backup_path(path):
    return f"{BACKUP_DIRECTORY}/{hashlib.md5(path.encode()).hexdigest()}.txt"


def added_lines(path):
    """Các dòng mới thêm hoặc sửa so với bản sao lần trước (file chưa có bản sao: cả file)."""
    current = read_text(path)
    previous = read_text(backup_path(path))
    new_milestone.setdefault("copies", {})[path] = current
    if not previous:
        return current.strip()
    added = [line[1:] for line in difflib.unified_diff(previous.splitlines(), current.splitlines(), lineterm="", n=0)
            if line.startswith("+") and not line.startswith("+++")]
    return "\n".join(x for x in added if x.strip())


def truncate(text, limit=SECTION_CHARACTER_LIMIT):
    return text if len(text) <= limit else text[:limit] + f"\n… (cắt bớt {len(text) - limit} ký tự, đọc file gốc nếu cần)"


sections = []  # (tiêu đề, nội dung)

# 1. Phiên Claude: chỉ lời David (người dùng gõ), bỏ thông báo máy và phiên bot Sổ nhớ (nội dung bot đã ghi vào sổ nhớ).
SKIPPED_PROJECTS = ("notebook-bot", "so-tay", "so-nho", "scratch-workspaces", "-private-tmp", "-private-var")  # tmp: lời máy nhờ Haiku viết lại yêu cầu duyệt  # keep-old-name: dự án cũ của Claude mang tên thư mục cũ
SKIPPED_MESSAGE_PREFIXES = ("<", "This session is being continued", "[Request interrupted", "Làm việc trong thư mục", "[TOM-TAT", "[HOI-THOI", "[CHO-DUYET", "[TU-HOC", "Caveat:")
session_texts = []
for session_file in sorted(glob.glob(f"{HOME}/.claude/projects/*/*.jsonl"), key=os.path.getmtime):
    if any(skipped in session_file for skipped in SKIPPED_PROJECTS):
        continue
    try:
        file_stat = os.stat(session_file)
    except OSError:
        continue
    offset = milestone.get("session_offsets", {}).get(session_file)
    if offset is None and first_run and file_stat.st_mtime < cutoff_time:
        new_milestone.setdefault("session_offsets", {})[session_file] = file_stat.st_size
        continue
    offset = offset or 0
    if file_stat.st_size < offset:
        offset = 0
    messages = []
    with open(session_file, "rb") as handle:
        handle.seek(offset)
        for raw_line in handle:
            try:
                record = json.loads(raw_line)
            except ValueError:
                continue
            if record.get("type") != "user" or record.get("isMeta"):
                continue
            content = record.get("message", {}).get("content")
            if isinstance(content, list):
                content = " ".join(x.get("text", "") for x in content if isinstance(x, dict) and x.get("type") == "text")
            if not isinstance(content, str):
                continue
            content = content.strip()
            if len(content) < 12 or content.startswith(SKIPPED_MESSAGE_PREFIXES):   # bỏ "ok", "chuyển": không có ý
                continue
            match = re.search(r"Yêu cầu nguyên văn của David:\s*(.*)", content, flags=re.S)   # việc giao qua Telegram: chỉ giữ lời David
            if match:
                content = "[Telegram] " + match.group(1)
            elif content.startswith(("Đây là việc David giao", "Viết lại yêu cầu cấp quyền", "Thử ")):
                continue
            content = re.sub(r"^David (trả lời|nhắn) qua Telegram:\s*", "[Telegram] ", content)
            content = re.sub(r"<pasted_content[^>]*>.*?</pasted_content[^>]*>", "[đoạn dán]", content, flags=re.S)
            timestamp = (record.get("timestamp") or "")[:16].replace("T", " ")
            messages.append(f"- {timestamp} · {content[:MESSAGE_CHARACTER_LIMIT].replace(chr(10), ' ')}")
        new_milestone.setdefault("session_offsets", {})[session_file] = handle.tell()
    if messages:
        project = os.path.basename(os.path.dirname(session_file)).replace("-Users-moon-", "").replace("-Users-moon", "~")
        session_texts.append(f"### Phiên {os.path.basename(session_file)[:8]} ({project})\n" + "\n".join(messages))
if session_texts:
    sections.append(("Lời David trong các phiên Claude", truncate("\n\n".join(session_texts), 40000)))

# 2. Sổ nhớ (bot Telegram ghi): phần mới thêm.
for name in ["task-list.md", "ideas.md", "knowledge.md", "appointments.md", "groups.md", "assigned-tasks.md", "claude-report.md"]:
    path = f"{NOTEBOOK_DIRECTORY}/{name}"
    if changed(path):
        added_text = added_lines(path)
        if added_text:
            sections.append((f"Sổ nhớ · {name}", added_text))
for path in sorted(glob.glob(f"{NOTEBOOK_DIRECTORY}/work-log/*.md")):
    if changed(path):
        added_text = added_lines(path)
        if added_text:
            sections.append((f"Nhật ký · {os.path.basename(path)}", added_text))

# 3. Tổng hợp tin nhắn (Zalo, Messenger, Telegram) đã làm sẵn mỗi sáng.
for path in sorted(glob.glob(f"{NOTEBOOK_DIRECTORY}/messages/digest-*.md")):
    if changed(path):
        added_text = added_lines(path)
        if added_text:
            sections.append((f"Tin nhắn · {os.path.basename(path)}", added_text))

# 4. Video: lời nói (chép lời bản gốc), bài đăng, số liệu. Bỏ bản trùng nội dung (bản sạch, clip con).
seen_hashes = set(milestone.get("transcript_hashes", []))
for path in sorted(glob.glob(f"{HOME}/Movies/**/checks/source/transcript.srt", recursive=True)):
    if "/thu-" in path or not changed(path):
        continue
    transcript_text = " ".join(line.strip() for line in read_text(path).splitlines()
                   if line.strip() and not line.strip().isdigit() and "-->" not in line)
    text_hash = hashlib.md5(transcript_text[:2000].encode()).hexdigest()
    if text_hash in seen_hashes:
        continue
    seen_hashes.add(text_hash)
    sections.append((f"Lời trong video · {path.replace(HOME + '/Movies/', '')}", transcript_text))
new_milestone["transcript_hashes"] = sorted(seen_hashes)
for path in sorted(glob.glob(f"{HOME}/Movies/**/posting.md", recursive=True) + glob.glob(f"{HOME}/Movies/**/metrics.md", recursive=True)
                + [f"{HOME}/Movies/_content-catalog/content-catalog.md"]):
    if changed(path):
        if path.endswith("metrics.md") and not re.search(r"Lượt xem\s*\|\s*[\d.,]+", read_text(path)):
            continue                          # mẫu số liệu chưa điền: chưa có gì để học
        added_text = added_lines(path)
        if added_text:
            sections.append((f"Video · {path.replace(HOME + '/Movies/', '')}", added_text))

# (Không gom tín hiệu tự học ~/.claude/continuous-learning: trùng lời David trong phiên ở mục 1.)

# ---- ghi
today = datetime.now().strftime("%Y-%m-%d")
header = (f"# Kho gom {today}\n\nPhần mới kể từ {milestone.get('time', f'{FIRST_RUN_DAYS} ngày trước (lần đầu)')} tới "
          f"{datetime.now():%Y-%m-%d %H:%M}. Dữ liệu thô, chỉ ở máy. Phân loại: skill productize việc 1.\n")
body = "\n".join(f"\n## {i}. {title}\n\n{section_text if len(section_text) > SECTION_CHARACTER_LIMIT and title.startswith('Lời David trong') else truncate(section_text)}\n" for i, (title, section_text) in enumerate(sections, 1)) or "\nKhông có gì mới.\n"
output_text = header + body

if DRY_RUN:
    print(output_text[:6000]); print("\n".join(f"  · {title} ({len(section_text)} ký tự)" for title, section_text in sections)); print(f"\n[thử] {len(sections)} mục, {len(output_text)} ký tự, không ghi.")
    sys.exit(0)

os.makedirs(f"{STORE_DIRECTORY}/days", exist_ok=True); os.makedirs(BACKUP_DIRECTORY, exist_ok=True)
output_path = f"{STORE_DIRECTORY}/days/{today}.md"
if sections:
    if os.path.exists(output_path):                   # chạy lần hai trong ngày: nối thêm
        output_text = read_text(output_path) + f"\n---\n\nThêm lúc {datetime.now():%H:%M}\n" + body
    open(output_path, "w", encoding="utf-8").write(output_text)
for path, copy_text in new_milestone.pop("copies", {}).items():
    open(backup_path(path), "w", encoding="utf-8").write(copy_text)
new_milestone["time"] = datetime.now().strftime("%Y-%m-%d %H:%M")
for key in ("file_versions", "session_offsets"):
    new_milestone[key] = {**milestone.get(key, {}), **new_milestone.get(key, {})}
json.dump(new_milestone, open(MILESTONE_FILE, "w"), ensure_ascii=False, indent=0)
print(f"{output_path} · {len(sections)} mục · {len(output_text)} ký tự" if sections else "Không có gì mới")
