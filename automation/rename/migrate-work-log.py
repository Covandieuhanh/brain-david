#!/usr/bin/env python3
"""Chuyển khoá tiếng Việt cũ trong kho nhật ký phiên (automation/work-log/record.py) sang khoá tiếng Anh mới.

Dùng: python3 -I migrate-work-log.py [--dry-run] [thư mục kho, mặc định ~/.brain-david/work-log]
--dry-run chỉ đếm tệp và dòng sẽ đổi, không ghi.
Khi ghi thật, mỗi tệp được khoá bằng đúng cách khoá của record.py rồi ghi đè tại chỗ, nên móc nhật ký đang chạy chờ tới lượt
và không mất dòng nào. Trước khi chạy thật nên chép cả kho làm bản dự phòng (migrate-device.sh làm việc này).
Chạy lại nhiều lần không sao: dòng đã mang khoá mới được giữ nguyên.
"""
import fcntl
import glob
import json
import os
import sys

KEY_RENAMES = {  # keep-old-name: cột trái là khoá cũ của bản ghi đã có
    "phien_ban": "version", "su_kien": "event_id", "thu_tu": "sequence", "nguon": "source", "phien": "session",
    "thiet_bi": "device", "may": "host", "viec": "task", "luc_ghi": "recorded_at", "loai": "kind",
    "vi_tri_nguon": "source_position", "dot_nguon": "source_generation", "du_lieu": "data",
}
KIND_VALUES = {  # keep-old-name
    "lich_su_nguon": "source_history", "moc_ghi": "recording_checkpoint", "nguon_khoi_dong_lai": "source_restarted",
    "dong_nguon_khong_doc_duoc": "unreadable_source_line", "van_ban_nguon": "source_text",
}
CHECKPOINT_KEYS = {"muc_bao_phu": "coverage", "su_kien_ung_dung": "application_event"}  # keep-old-name
COVERAGE_VALUES = {  # keep-old-name
    "da_doc_den_vi_tri_nguon": "read_to_source_position", "khong_co_tep_nguon": "no_source_file",
    "da_nhap_van_ban": "imported_text",
}


def renamed_event(event):
    if not isinstance(event, dict) or not any(key in event for key in KEY_RENAMES):
        return None
    result = {KEY_RENAMES.get(key, key): value for key, value in event.items()}
    result["kind"] = KIND_VALUES.get(result.get("kind"), result.get("kind"))
    data = result.get("data")
    if result["kind"] == "recording_checkpoint" and isinstance(data, dict):
        data = {CHECKPOINT_KEYS.get(key, key): value for key, value in data.items()}
        data["coverage"] = COVERAGE_VALUES.get(data.get("coverage"), data.get("coverage"))
        result["data"] = data
    return result


def migrate_file(path, dry_run):
    """Trả về số dòng có khoá cũ trong tệp; khi ghi thật thì đổi tại chỗ dưới khoá tệp."""
    with open(path, "r+b") as file:
        fcntl.flock(file, fcntl.LOCK_EX)
        lines = file.read().split(b"\n")
        changed_count = 0
        output = []
        for line in lines:
            try:
                event = json.loads(line) if line.strip() else None
            except (ValueError, UnicodeError):
                event = None
            renamed = renamed_event(event)
            if renamed is None:
                output.append(line)
                continue
            changed_count += 1
            output.append(json.dumps(renamed, ensure_ascii=False, separators=(",", ":")).encode())
        if changed_count and not dry_run:
            file.seek(0)
            file.write(b"\n".join(output))
            file.truncate()
            file.flush()
            os.fsync(file.fileno())
    return changed_count


def main():
    dry_run = "--dry-run" in sys.argv
    arguments = [argument for argument in sys.argv[1:] if not argument.startswith("--")]
    store = os.path.expanduser(arguments[0] if arguments else "~/.brain-david/work-log")
    if not os.path.isdir(store):
        print(f"{store}: không có kho nhật ký, bỏ qua")
        return
    file_count = line_count = 0
    for path in sorted(glob.glob(os.path.join(store, "*", "*", "*.jsonl"))):
        changed = migrate_file(path, dry_run)
        if changed:
            file_count += 1
            line_count += changed
    print(f"{store}: {file_count} tệp, {line_count} dòng có khoá cũ" + (" (chạy thử, chưa ghi)" if dry_run else " đã đổi sang khoá mới"))


if __name__ == "__main__":
    main()
