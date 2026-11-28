#!/usr/bin/env python3
"""Hook đầu phiên của Codex: báo commit bộ não trên máy và các tệp khởi tạo đọc được (chỉ đọc). Cài bằng tu-dong-hoa/codex/cai-codex.py."""
import json
from pathlib import Path
import subprocess

REPO = Path(__file__).resolve().parents[2]   # repo bộ não (file này nằm ở tu-dong-hoa/codex/)
REQUIRED = (
    "AGENTS.md",
    "co-so-tri-thuc/muc-tieu.md",
    "ky-nang/chuan-muc-lam-viec.md",
    "quy-trinh.md",
)

def git(*args):
    return subprocess.check_output(
        ["/usr/bin/git", "--no-optional-locks", "-C", str(REPO), *args],
        stderr=subprocess.DEVNULL,
        text=True,
        timeout=3,
    ).strip()

def inspect():
    missing = []
    for relative in REQUIRED:
        try:
            with (REPO / relative).open("rb") as handle:
                if not handle.read(1):
                    missing.append(relative)
        except OSError:
            missing.append(relative)
    try:
        commit = git("rev-parse", "HEAD")
        dirty = git("status", "--porcelain", "--untracked-files=no")
        state = "có thay đổi chưa commit" if dirty else "tệp Git theo dõi sạch"
        snapshot = f"Commit cục bộ: {commit} ({state}). GitHub chưa được đối chiếu trong hook."
    except (OSError, subprocess.SubprocessError):
        snapshot = "Không xác định được commit cục bộ."
    availability = "Thiếu hoặc không đọc được: " + ", ".join(missing) if missing else "Các tệp khởi tạo có thể đọc."
    return (
        f"Bộ não David: {REPO}. {snapshot} {availability} "
        "Thực hiện bước đọc đầu phiên trong AGENTS.md toàn cục trước khi làm việc. "
        "Trạng thái này xác nhận nguồn, việc đọc và áp dụng tài liệu được xác nhận riêng."
    )

if __name__ == "__main__":
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": inspect(),
    }}, ensure_ascii=False))
