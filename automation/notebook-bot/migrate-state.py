#!/usr/bin/env python3
"""Chuyển dữ liệu trạng thái của bot Sổ nhớ sang tên khoá tiếng Anh mới, chạy một lần sau đợt đổi tên ngày 01/12/2026.

Vì sao: mã trong automation/notebook-bot đã đổi tên khoá JSON và đuôi tệp sang tiếng Anh đủ chữ; dữ liệu cũ nằm ngoài repo
(~/Documents/2-personal/notebook-bot/.status) vẫn mang tên cũ. Script này đổi tên khoá trong dữ liệu đó, không xoá dữ liệu nào.
Chạy lại không sao: khoá đã mang tên mới thì giữ nguyên.

Phần được chuyển:
- hàng chờ bộ nhận tin (.status/notebook-queue/*.json): khoá kind, time_text, timestamp, text, reply_to_text; giá trị kind "machine";
- tệp phiên bộ nhận tin (.status/notebook-session.json): khoá session_id, timestamp;
- tệp tài khoản bot (.status/accounts): giá trị "long-term-token";
- yêu cầu duyệt từ xa (.status/approvals/*.json): khoá request_code, time_text, session, tool, message;
  tệp trả lời đổi đuôi thành .answer, câu từ chối bắt đầu bằng "no ".

Dùng:
  python3 -I migrate-state.py --dry-run     chỉ in việc sẽ làm, không ghi gì
  python3 -I migrate-state.py               ghi thật
"""
import glob, json, os, sys

STATUS_DIRECTORY = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status")
# Bảng tên cũ thành tên mới. Tên cũ là dữ liệu cần đọc, nên các dòng dưới mang dấu giữ tên cũ.
QUEUE_KEYS = {"loai": "kind", "gio": "time_text", "luc": "timestamp", "chu": "text", "tra_loi_tin": "reply_to_text"}  # keep-old-name
QUEUE_KIND_VALUES = {"may": "machine"}  # keep-old-name
SESSION_KEYS = {"sid": "session_id", "luc": "timestamp"}  # keep-old-name
ACCOUNT_VALUES = {"ma-dai-han": "long-term-token"}  # keep-old-name
APPROVAL_KEYS = {"ma": "request_code", "luc": "time_text", "phien": "session", "cong_cu": "tool", "tin": "message"}  # keep-old-name
OLD_ANSWER_SUFFIX = ".tra"  # keep-old-name
OLD_REFUSAL_PREFIXES = ("khong ", "không ")  # keep-old-name

dry_run = "--dry-run" in sys.argv
changes = []


def write_text(path, text):
    """Ghi nguyên tử: ghi tệp tạm cạnh tệp đích rồi thay thế."""
    temporary = path + ".migrating"
    with open(temporary, "w", encoding="utf-8") as file:
        file.write(text)
    os.replace(temporary, path)


def rename_keys(path, key_names, value_names=None, value_key=None):
    try:
        data = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError) as error:
        changes.append(f"bỏ qua {path}: không đọc được ({error})")
        return
    if not isinstance(data, dict):
        return
    renamed = {}
    for key, value in data.items():
        new_key = key_names.get(key, key)
        if new_key in data and new_key != key:
            continue  # đã có khoá tên mới: giữ giá trị mới
        renamed[new_key] = value
    if value_names and value_key in renamed and renamed[value_key] in value_names:
        renamed[value_key] = value_names[renamed[value_key]]
    if renamed != data:
        changes.append(f"đổi khoá {path}: {sorted(data)} thành {sorted(renamed)}")
        if not dry_run:
            write_text(path, json.dumps(renamed, ensure_ascii=False))


def migrate_queue():
    for path in sorted(glob.glob(os.path.join(STATUS_DIRECTORY, "notebook-queue", "*.json"))):
        rename_keys(path, QUEUE_KEYS, QUEUE_KIND_VALUES, "kind")


def migrate_session():
    path = os.path.join(STATUS_DIRECTORY, "notebook-session.json")
    if os.path.exists(path):
        rename_keys(path, SESSION_KEYS)


def migrate_account():
    path = os.path.join(STATUS_DIRECTORY, "accounts")
    if not os.path.exists(path):
        return
    value = open(path, encoding="utf-8").read().strip()
    if value in ACCOUNT_VALUES:
        changes.append(f"đổi giá trị {path}: thành {ACCOUNT_VALUES[value]}")
        if not dry_run:
            write_text(path, ACCOUNT_VALUES[value] + "\n")


def migrate_approvals():
    directory = os.path.join(STATUS_DIRECTORY, "approvals")
    for path in sorted(glob.glob(os.path.join(directory, "*.json"))):
        rename_keys(path, APPROVAL_KEYS)
    for old_path in sorted(glob.glob(os.path.join(directory, "*" + OLD_ANSWER_SUFFIX))):
        new_path = old_path[: -len(OLD_ANSWER_SUFFIX)] + ".answer"
        if os.path.exists(new_path):
            changes.append(f"bỏ qua {old_path}: đã có {os.path.basename(new_path)}")
            continue
        answer = open(old_path, encoding="utf-8").read()
        for prefix in OLD_REFUSAL_PREFIXES:
            if answer.startswith(prefix):
                answer = "no " + answer[len(prefix):]
        changes.append(f"đổi đuôi {old_path} thành {os.path.basename(new_path)}")
        if not dry_run:
            os.replace(old_path, new_path)  # đổi tên tệp, không mất dữ liệu
            write_text(new_path, answer)


def main():
    if not os.path.isdir(STATUS_DIRECTORY):
        print(f"Chưa có thư mục trạng thái {STATUS_DIRECTORY}: không có gì để chuyển.")
        return
    migrate_queue()
    migrate_session()
    migrate_account()
    migrate_approvals()
    header = "Chạy thử, chưa ghi gì" if dry_run else "Đã chuyển"
    print(f"{header}: {len(changes)} việc.")
    for change in changes:
        print("- " + change)


if __name__ == "__main__":
    main()
