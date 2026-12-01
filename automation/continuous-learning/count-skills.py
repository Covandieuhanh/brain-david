#!/usr/bin/env python3
"""Người dọn kho skill (học từ "curator" của Hermes), không gọi AI: đếm skill nào được dùng, skill nào lâu không dùng,
skill nào bị David sửa nhiều; in bảng ngắn cho skill continuous-learning. Nguồn: ~/.claude/continuous-learning/signals.jsonl + danh sách skill trong repo.
Dùng: python3 -I count-skills.py [số ngày, mặc định 30]"""
import datetime, glob, json, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIGNALS_FILE = os.path.expanduser("~/.claude/continuous-learning/signals.jsonl")
# Tên cũ → tên hiện hành (đổi tên skill thì thêm một dòng ở đây, để tín hiệu cũ vẫn đếm đúng skill).


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    since = (datetime.datetime.now() - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    skills = sorted({os.path.basename(os.path.dirname(p)) for p in glob.glob(f"{REPO}/skills/**/SKILL.md", recursive=True)})
    used, corrections, outside, errors = {skill: 0 for skill in skills}, {}, {}, {}
    try:
        lines = open(SIGNALS_FILE, encoding="utf-8").read().splitlines()
    except OSError:
        lines = []
    by_session = {}  # một phiên có thể được ghi nhiều lần (mở lại, tóm tắt): giữ dòng cuối
    for line in lines:
        try:
            record = json.loads(line)
        except Exception:
            continue
        if record.get("time", "") >= since:
            by_session[record.get("session") or line] = record
    for record in by_session.values():
        for skill, count in (record.get("skill") or {}).items():
            skill = skill.split(":")[-1]
            target = used if skill in used else outside
            target[skill] = target.get(skill, 0) + count
            if record.get("david_corrections"):
                corrections[skill] = corrections.get(skill, 0) + len(record["david_corrections"])
        for tool, count in (record.get("tool_errors_by_name") or {}).items():
            errors[tool] = errors.get(tool, 0) + count
    print(f"Skill trong {days} ngày qua ({len(by_session)} phiên có tín hiệu, đã gộp dòng trùng):")
    for skill in sorted(used, key=lambda item: -used[item]):
        note = "  ← không dùng" if used[skill] == 0 else ""
        print(f"- {skill}: dùng {used[skill]} lần, David sửa trong phiên đó {corrections.get(skill, 0)} câu{note}")
    if outside:
        print("Skill có sẵn của Claude (ngoài bộ): " + ", ".join(f"{skill} {count}" for skill, count in sorted(outside.items(), key=lambda item: -item[1])))
    if errors:
        print("Lỗi công cụ theo tên: " + ", ".join(f"{skill} {count}" for skill, count in sorted(errors.items(), key=lambda item: -item[1])))


if __name__ == "__main__":
    main()
