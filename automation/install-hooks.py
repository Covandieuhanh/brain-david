"""Ghi hook vào ~/.claude/settings.json để đồng bộ 2 chiều bộ não với GitHub:
- SessionStart: kéo bản mới từ GitHub về (sync.sh --pull), rồi đưa bảng chỉ đường bộ não vào phiên (load-brain.sh)
- UserPromptSubmit: nhắc luật phiếu việc và phiếu đang mở (automation/work-ticket/ticket-reminder.py, quy trình phiếu việc (mã A10))
- SessionEnd: đẩy thay đổi lên (sync-hook.sh, chạy nền)
- SessionEnd (thứ hai): ghi tín hiệu tự học (automation/continuous-learning/record-signals.py)
Chạy lại nhiều lần không bị trùng. Dùng: python3 -I automation/install-hooks.py <đường dẫn repo> [--video-only]"""
import json, os, subprocess, sys
if os.environ.get('BRAIN_TEST_SANDBOX') == '1':   # lượt thử AI (automation/portability/test-ai.sh): không can thiệp vào cấu hình máy thật
    print('Bỏ qua: đang trong lượt thử AI (BRAIN_TEST_SANDBOX=1), không cài vào máy thật.'); sys.exit(0)
repo = os.path.abspath(sys.argv[1])
settings_path = os.path.expanduser("~/.claude/settings.json")
settings = json.load(open(settings_path)) if os.path.exists(settings_path) else {}
hooks = settings.setdefault("hooks", {})
wanted_hooks = {
    # chỉ dòng cảnh báo (⛔ xung đột, ⚠ mất mạng) đi vào phiên để Claude báo David; còn lại im lặng
    "SessionStart": (f'bash "{repo}/automation/sync.sh" --pull 2>&1 | grep -E "⛔|⚠" ; true', '/automation/sync.sh" --'),
    "SessionEnd": (f'bash "{repo}/automation/sync-hook.sh"', '/automation/sync-hook.sh"'),
    # Mọi phiên mới: bảng chỉ đường bộ não + trạng thái việc (David 28/11/2026), sau khi đã kéo bản mới về
    "SessionStart#load-brain": (f'bash "{repo}/automation/load-brain.sh"', '/automation/load-brain.sh"'),
    # Đầu mỗi lượt: luật phiếu việc + phiếu đang mở chưa đạt (quy trình phiếu việc, mã A10; cùng hook với Codex)
    "UserPromptSubmit#ticket-reminder": (f'python3 -I "{repo}/automation/work-ticket/ticket-reminder.py"', '/automation/work-ticket/ticket-reminder.py"'),
}
# Máy chỉ dựng video (--video-only: Windows/WSL2, Mac khác; David 20/11/2026): chỉ đồng bộ + tự học, bỏ hook Telegram
# (bot, lịch tự chạy chỉ ở Mac chính).
VIDEO_ONLY = "--video-only" in sys.argv
if not VIDEO_ONLY:
    pass  # Hook Telegram cũ (duyệt từ xa, hộp thư phiên, cổng duyệt phiên việc) đã bỏ: một bot Thư ký, giao việc và duyệt quyền làm trong app Claude.
# Tự học: cuối phiên ghi tín hiệu (lời David sửa, skill dùng, lỗi) cho skill continuous-learning, không gọi AI.
wanted_hooks["SessionEnd#continuous-learning"] = (f'python3 -I "{repo}/automation/continuous-learning/record-signals.py"', '/automation/continuous-learning/record-signals.py"')
timeouts = {}
# Hook trỏ vào tệp không còn trong repo (đổi tên, xoá) thì bỏ trước khi ghi hook mới
sys.path.insert(0, os.path.join(repo, "automation"))
from stale_hooks import remove_broken_hooks
remove_broken_hooks(hooks, repo)
for key, (command, marker) in wanted_hooks.items():
    event = key.split("#")[0]
    groups = hooks.setdefault(event, [])
    existing = [hook for group in groups for hook in group.get("hooks", []) if marker in hook.get("command", "")]
    for hook in existing: hook["command"] = command          # đã có thì cập nhật lệnh theo bản mới
    if not existing:
        group = {"hooks": [{"type": "command", "command": command, "timeout": timeouts.get(event, 30)}]}
        if event in ("PermissionRequest", "PostToolUse", "PreToolUse"): group["matcher"] = "*"
        groups.append(group)
    print(f"Hook {event}: {command}")
remove_broken_hooks(hooks, repo)   # gộp lệnh trùng sinh ra khi cập nhật lệnh cũ theo dấu nhận
# Tự tóm tắt hội thoại sớm hơn (60 % cửa sổ): hội thoại càng dài Claude càng dễ sót (bài học "1000 giờ Claude", 14/11/2026)
settings.setdefault("env", {})["CLAUDE_AUTOCOMPACT_PCT_OVERRIDE"] = "60"
print("Tự tóm tắt hội thoại ở 60 % cửa sổ")
# Tắt tự cập nhật Claude Code: mỗi bản mới là một file mới nên macOS hỏi lại quyền thư mục Tài liệu, làm tắc việc tự chạy.
# Cập nhật tay mỗi sáng thứ 6 trong lịch weekly-packaging (David 17/11/2026)
if not VIDEO_ONLY:   # máy chỉ dựng video không có lịch thứ 6 → để Claude Code tự cập nhật
    settings["env"]["DISABLE_AUTOUPDATER"] = "1"
    print("Tắt tự cập nhật Claude Code (cập nhật thứ 6 trong lịch weekly-packaging)")
# Mọi phiên mở ra đều bật Remote Control để hiện trong app Claude (điện thoại, claude.ai/code) cho David theo dõi (David 14/11/2026)
settings["remoteControlAtStartup"] = True
print("Mọi phiên tự bật Remote Control (hiện trong app)")
# Bộ não công ty (Veltrix, kho private riêng): mọi phiên đọc/ghi được, để tự xếp nội dung công ty sang đó (David 18/11/2026)
company_brain = os.path.expanduser("~/Documents/brain-veltrix")
if os.path.isdir(company_brain):
    additional_directories = settings.setdefault("permissions", {}).setdefault("additionalDirectories", [])
    if company_brain not in additional_directories: additional_directories.append(company_brain)
    print(f"Mọi phiên ghi được bộ não công ty: {company_brain}")
json.dump(settings, open(settings_path, "w"), ensure_ascii=False, indent=2)

subprocess.run([sys.executable, "-I", os.path.join(repo, "automation", "work-log", "install.py"),
                "claude-code", "--config", settings_path, "--if-brain-installed"], check=True)
