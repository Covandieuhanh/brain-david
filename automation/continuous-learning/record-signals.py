#!/usr/bin/env python3
"""Hook SessionEnd (không gọi AI, không tốn token): đọc nhật ký phiên vừa xong, ghi TÍN HIỆU để skill continuous-learning gom cuối tuần.
Tín hiệu: skill đã dùng · lời David sửa/nhắc lại/không hài lòng (trích ngắn) · lỗi công cụ (tổng + theo tên công cụ) · số lượt.
Ghi vào ~/.claude/continuous-learning/signals.jsonl (ở lại máy: có trích lời chat, không đưa GitHub).
Dùng tay: python3 -I record-signals.py <transcript.jsonl>   (hook thì đọc JSON từ stdin)."""
import json, os, re, sys, time
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILL_PATH_PATTERN = re.compile(r"(?:skills|skills)(?:[/\\]video-production)?[/\\]([a-z0-9-]+)")

SIGNALS_FILE = os.path.expanduser("~/.claude/continuous-learning/signals.jsonl")
CORRECTION_PATTERN = re.compile(r"(sai|chưa đúng|không đúng|không phải|nhắc lại|đã bảo|đã nói|sao vẫn|sao lại|lại nữa|lần nữa|làm lại|"
                 r"không được|tệ|chán|tốn token|lâu quá|chậm|nhầm|thiếu|bỏ cái|đừng|không cần|vẫn còn|vẫn chưa)", re.I)


def message_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(block.get("text", "") for block in content if isinstance(block, dict) and block.get("type") == "text")
    return ""


def main():
    if len(sys.argv) > 1:
        transcript_path, session_id = sys.argv[1], os.path.basename(sys.argv[1])[:-6]
        cwd = ""
    else:
        try:
            hook_input = json.load(sys.stdin)
        except Exception:
            return
        transcript_path, session_id, cwd = hook_input.get("transcript_path", ""), hook_input.get("session_id", ""), hook_input.get("cwd", "")
    if not transcript_path or not os.path.exists(transcript_path):
        return
    skill, corrections, errors, turns, title = {}, [], 0, 0, ""
    path_skills = set()   # skill dùng qua đường dẫn script (Bash, Read…) — mỗi phiên tính một lần
    tool_names, errors_by_tool = {}, {}  # id lệnh → tên công cụ; tên công cụ → số lỗi
    for line in open(transcript_path, encoding="utf-8", errors="ignore"):
        try:
            record = json.loads(line)
        except Exception:
            continue
        kind = record.get("type")
        if kind == "ai-title":
            title = record.get("aiTitle") or record.get("title") or title
        message = record.get("message") or {}
        if kind == "user":
            content = message.get("content")
            if isinstance(content, list) and any(isinstance(block, dict) and block.get("type") == "tool_result" for block in content):
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "tool_result" and block.get("is_error"):
                        errors += 1
                        tool = tool_names.get(block.get("tool_use_id"), "?")
                        errors_by_tool[tool] = errors_by_tool.get(tool, 0) + 1
                continue
            text = message_text(content).strip()
            if not text or text.startswith(("<", "[", "Đây là việc David giao")) or "system-reminder" in text[:200] or len(text) > 2000:
                continue
            turns += 1
            if CORRECTION_PATTERN.search(text):
                corrections.append(text[:300])
        elif kind == "assistant":
            for block in message.get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    tool_names[block.get("id")] = block.get("name", "?")
                if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") != "Skill":
                    for skill_name in SKILL_PATH_PATTERN.findall(json.dumps(block.get("input") or {}, ensure_ascii=False)):
                        if os.path.exists(os.path.join(REPO, "skills", skill_name, "SKILL.md")) or os.path.exists(os.path.join(REPO, "skills", "video-production", skill_name, "SKILL.md")):
                            path_skills.add(skill_name)
                if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Skill":
                    skill_name = (block.get("input") or {}).get("skill", "?")
                    skill[skill_name] = skill.get(skill_name, 0) + 1
    if turns == 0:
        return
    for skill_name in path_skills:
        skill.setdefault(skill_name, 1)
    os.makedirs(os.path.dirname(SIGNALS_FILE), exist_ok=True)
    with open(SIGNALS_FILE, "a", encoding="utf-8") as output:
        output.write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M"), "session": session_id, "title": title, "cwd": cwd,
                            "david_turns": turns, "skill": skill, "tool_errors": errors, "tool_errors_by_name": errors_by_tool, "david_corrections": corrections[-15:]},
                           ensure_ascii=False) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
