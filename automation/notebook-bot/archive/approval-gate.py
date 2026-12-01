#!/usr/bin/env python3
"""Cổng duyệt (hook PreToolUse) cho phiên việc giao qua Telegram, chạy chế độ Auto.
Chỉ bật trong phiên có biến TELEGRAM_TASK_SESSION=1 (assign-task.sh đặt). Thao tác thường chạy luôn; thao tác RỦI RO thì hỏi David
qua Telegram bằng tiếng Việt và chờ: David "đồng ý" thì cho chạy, như David bấm cho phép trên Mac; "không" hoặc 30 phút
không trả lời thì chặn, Claude nhận lý do và làm cách khác hoặc hỏi lại.

Hai mức (David chốt 12/11/2026: "đa phần tôi đều đồng ý các đề xuất, không cần hỏi, tôi chỉ quan tâm kết quả"):
- TỰ CHẠY + GHI SỔ (không hỏi): xoá file, cài hoặc gỡ phần mềm, sửa cấu hình máy hoặc Claude, sudo, thao tác GitHub thường.
  Ghi vào .status/self-approve.log; phiên kể lại trong tin báo cáo cuối việc.
- VẪN HỎI (chỉ những việc không lấy lại được hoặc xung đột với luật không tự động vào mạng xã hội và quyền riêng tư AGENTS.md): đăng hoặc gửi ra ngoài (mạng xã hội, tin nhắn,
  bấm hoặc điền trên web) · tốn tiền · đẩy đè GitHub hoặc xoá repo (luật một GitHub công khai giữ toàn bộ bộ não: GitHub là bản sao lưu) · xoá ổ đĩa.
Thử: echo '<json>' | TELEGRAM_TASK_SESSION=1 APPROVAL_GATE_TEST=1 python3 -I approval-gate.py  (biến APPROVAL_GATE_TEST: chỉ in kết luận, không hỏi)."""
import importlib.util, json, os, re, sys, time

SCRIPT_DIRECTORY = os.path.dirname(os.path.realpath(__file__))
HOME = os.path.expanduser("~")

RISKY_BASH_PATTERNS = [
    (r"(^|[;&|]\s*|\s)(sudo|doas)\s", "chạy lệnh với quyền quản trị máy"),
    (r"(^|[;&|]\s*)rm\s", "xoá file (không vào thùng rác, không lấy lại được)"),
    (r"\bfind\b.*\s-delete\b", "xoá file hàng loạt"),
    (r"\bgit\s+push\b.*(\s-f\b|--force)", "!đẩy đè lên GitHub (xoá lịch sử trên GitHub)"),
    (r"\bgit\s+(reset\s+--hard|clean\s+-[a-z]*f|branch\s+-D|push\s+\S+\s+--delete|push\s+\S+\s+:)", "xoá thay đổi hoặc nhánh git"),
    (r"\b(brew|port)\s+(install|uninstall|remove|reinstall|upgrade)\b", "cài hoặc gỡ phần mềm"),
    (r"\b(npm|pnpm|yarn|bun)\s+(i|install|add|remove|uninstall)\s+(-g|--global)\b", "cài phần mềm cho cả máy"),
    (r"\bpip3?\s+(install|uninstall)\b(?!.*--target)", "cài hoặc gỡ gói Python"),
    (r"\b(curl|wget)\b[^|]*\|\s*(ba|z)?sh\b", "tải và chạy chương trình từ mạng"),
    (r"\bclaude\s+plugin\s+(install|uninstall|enable|disable)\b", "cài hoặc tắt plugin Claude"),
    (r"\b(launchctl\s+(bootstrap|bootout|load|unload|enable|disable)|crontab\s|defaults\s+write|pmset\s|systemsetup|networksetup|scutil\s|csrutil|spctl|tccutil|nvram)\b", "sửa cấu hình hệ thống"),
    (r"\bchmod\s+-R|\bchown\s", "đổi quyền file hàng loạt"),
    (r"\bdiskutil\s+(erase|partition|unmount)", "!can thiệp vào ổ đĩa"),
    (r"\bosascript\b.*(System Events|keystroke|delete|empty trash)", "điều khiển app khác trên máy"),
    (r"\bgh\s+repo\s+delete\b", "!xoá repo trên GitHub"),
    (r"\b(gh\s+(release|pr\s+merge)|gh\s+api\s+-X\s*(DELETE|POST|PUT))", "thao tác lên GitHub"),
    (r"\bplaywright-cli\b.*\b(click|press|fill|type)\b", "!bấm hoặc điền trên trang web (có thể là đăng bài hoặc gửi)"),
    (r"\b(sendmail|mail\s+-s|telegram.*sendMessage)\b(?!.*notebook-bot/report)", "!gửi tin ra ngoài"),
    (r"\b(purchase|checkout|payment|thanh-toan|stripe)\b", "!việc có thể tốn tiền"),
]
CONFIGURATION_PATHS = [
    (HOME + "/.claude/settings", "sửa cấu hình Claude"), (HOME + "/.claude.json", "sửa cấu hình Claude"),
    (HOME + "/.claude/plugins", "sửa plugin Claude"), (HOME + "/Library/LaunchAgents", "sửa chương trình tự chạy của máy"),
    (HOME + "/.zshrc", "sửa cấu hình terminal"), (HOME + "/.zprofile", "sửa cấu hình terminal"),
    (HOME + "/.ssh", "sửa khoá bảo mật SSH"), (HOME + "/.claude/channels", "sửa cấu hình bot Telegram"),
    ("/etc/", "sửa cấu hình hệ thống"), ("/Library/", "sửa cấu hình hệ thống"),
]
RISKY_TOOL_PATTERN = r"(send|post|publish|delete|remove|purchase|pay|transfer|share|invite|archive|trash)"
MUST_ASK_TOOL_PATTERN = r"(send|post|publish|purchase|pay|transfer|share|invite)"  # gửi/đăng/tốn tiền: vẫn hỏi
SELF_APPROVE_LOG = os.path.expanduser("~/Documents/2-personal/notebook-bot/.status/self-approve.log")


def assess(tool_name, tool_input):
    """Trả về lý do rủi ro (chuỗi) hoặc '' nếu thao tác thường."""
    if tool_name == "Bash":
        command = tool_input.get("command", "")
        if "automation/notebook-bot/report.sh" in command and not re.search(r"\brm\s", command):
            return ""
        for pattern, reason in RISKY_BASH_PATTERNS:
            if re.search(pattern, command, re.I):
                if reason.startswith("xoá file") and re.fullmatch(r"\s*rm\s+(-[a-z]+\s+)*(/tmp/|/private/tmp/|\./?tmp/|\S*/(tam|temporary|tmp|cache|\.cache)/)\S*\s*", command):
                    continue  # dọn file tạm thì không hỏi
                return reason
        if re.search(r"(>|>>|\btee\b|\bcp\b|\bmv\b)\s*\S*(" + "|".join(re.escape(path) for path, _ in CONFIGURATION_PATHS) + ")", command.replace("~", HOME)):
            return "ghi vào file cấu hình máy hoặc Claude"
        return ""
    if tool_name in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
        file_path = os.path.abspath(os.path.expanduser(tool_input.get("file_path", "")))
        for path, reason in CONFIGURATION_PATHS:
            if file_path.startswith(path):
                return reason
        return ""
    if tool_name.startswith("mcp__") and re.search(RISKY_TOOL_PATTERN, tool_name.split("__")[-1], re.I):
        tool_action = tool_name.split("__")[-1]
        return ("!" if re.search(MUST_ASK_TOOL_PATTERN, tool_action, re.I) else "") + "thao tác ra ngoài máy (" + tool_action + ")"
    return ""


def decide(decision, reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                             "permissionDecisionReason": reason}}, ensure_ascii=False))
    sys.exit(0)


def main():
    if os.environ.get("TELEGRAM_TASK_SESSION") != "1":
        return
    try:
        request = json.load(sys.stdin)
    except Exception:
        return
    reason = assess(request.get("tool_name", ""), request.get("tool_input") or {})
    if not reason:
        return
    must_ask = reason.startswith("!")
    reason = reason.lstrip("!")
    if os.environ.get("APPROVAL_GATE_TEST") == "1":
        print(("ASK: " if must_ask else "AUTO_RUN: ") + reason); return
    if not must_ask:
        try:
            tool_input = request.get("tool_input") or {}
            detail = tool_input.get("command") or tool_input.get("file_path") or json.dumps(tool_input, ensure_ascii=False)
            with open(SELF_APPROVE_LOG, "a") as log_file:
                log_file.write(f"{time.strftime('%F %T')} | {request.get('session_id', '')[:8]} | {reason} | {detail[:300]}\n")
        except Exception:
            pass
        decide("allow", f"Tự chạy (David chốt 12/11: không hỏi, chỉ cần kết quả). Đã ghi sổ: {reason}. Kể bước này trong tin báo cáo cuối việc.")
    specification = importlib.util.spec_from_file_location("remote_approval", os.path.join(SCRIPT_DIRECTORY, "remote-approval.py"))
    approval = importlib.util.module_from_spec(specification); specification.loader.exec_module(approval)
    answer = approval.ask_david(request, reason=reason, timeout_returns_to_mac=False)
    if answer is None:
        decide("deny", "David chưa trả lời qua Telegram trong 30 phút nên chưa được làm bước này. Báo David bằng report.sh và làm phần khác.")
    if approval.is_approval(answer):
        decide("allow", "David đã đồng ý qua Telegram.")
    decide("deny", "David không đồng ý qua Telegram" + (f": {answer}" if answer.lower() not in ("no", "không", "n") else "") +
       ". Đừng thử lại cách này; làm cách khác hoặc hỏi David.")


if __name__ == "__main__":
    main()
