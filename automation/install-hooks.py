"""Ghi hook vào ~/.claude/settings.json để đồng bộ 2 chiều bộ não với GitHub:
- SessionStart: kéo bản mới từ GitHub về (sync.sh --pull), rồi đưa bảng chỉ đường bộ não vào phiên (load-brain.sh)
- UserPromptSubmit: nhắc luật phiếu việc và phiếu đang mở (automation/work-ticket/ticket-reminder.py, quy trình phiếu việc (mã A10))
- SessionEnd: đẩy thay đổi lên (sync-hook.sh, chạy nền)
- PostToolUse + Stop: hộp thư phiên, lời David qua Telegram vào đúng phiên (automation/notebook-bot/session-inbox.py)
- PreToolUse: cổng duyệt việc rủi ro cho phiên việc toàn quyền (automation/notebook-bot/approval-gate.py)
- SessionEnd (thứ hai): ghi tín hiệu tự học (automation/continuous-learning/record-signals.py)
- PermissionRequest: duyệt từ xa qua Telegram khi David vắng (automation/notebook-bot/remote-approval.py)
Chạy lại nhiều lần không bị trùng. Dùng: python3 -I automation/install-hooks.py <đường dẫn repo> [--video-only]"""
import json, os, subprocess, sys
if os.environ.get('BRAIN_TEST_SANDBOX') == '1':   # lượt thử AI (automation/portability/test-ai.sh): không đụng cấu hình máy thật
    print('Bỏ qua: đang trong lượt thử AI (BRAIN_TEST_SANDBOX=1), không cài vào máy thật.'); sys.exit(0)
repo = os.path.abspath(sys.argv[1])
p = os.path.expanduser("~/.claude/settings.json")
cfg = json.load(open(p)) if os.path.exists(p) else {}
hooks = cfg.setdefault("hooks", {})
can = {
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
CHI_VIDEO = "--video-only" in sys.argv
if not CHI_VIDEO:
    # Duyệt từ xa qua Telegram (bot Sổ nhớ): David vắng thì yêu cầu duyệt và câu hỏi chuyển lên Telegram, chờ tối đa 30 phút.
    can["PermissionRequest"] = (f'python3 -I "{repo}/automation/notebook-bot/remote-approval.py"', '/automation/notebook-bot/remote-approval.py"')
    # Hộp thư phiên: lời David gửi qua bot Telegram cho một phiên đang mở, đưa vào sau mỗi bước (PostToolUse) hoặc khi xong lượt (Stop).
    can["PostToolUse"] = (f'python3 -I "{repo}/automation/notebook-bot/session-inbox.py"', '/automation/notebook-bot/session-inbox.py"')
    can["Stop"] = (f'python3 -I "{repo}/automation/notebook-bot/session-inbox.py"', '/automation/notebook-bot/session-inbox.py"')
    # Cổng duyệt cho phiên việc toàn quyền giao qua Telegram (chỉ bật khi TELEGRAM_VIEC=1): việc rủi ro hỏi David qua Telegram.
    can["PreToolUse"] = (f'python3 -I "{repo}/automation/notebook-bot/approval-gate.py"', '/automation/notebook-bot/approval-gate.py"')
# Tự học: cuối phiên ghi tín hiệu (lời David sửa, skill dùng, lỗi) cho skill continuous-learning, không gọi AI.
can["SessionEnd#continuous-learning"] = (f'python3 -I "{repo}/automation/continuous-learning/record-signals.py"', '/automation/continuous-learning/record-signals.py"')
cho = {"PermissionRequest": 1800, "PreToolUse": 1800}
# Hook trỏ vào tệp không còn trong repo (đổi tên, xoá) thì bỏ trước khi ghi hook mới
sys.path.insert(0, os.path.join(repo, "automation"))
from stale_hooks import bo_hook_gay
bo_hook_gay(hooks, repo)
for khoa, (cmd, dau) in can.items():
    su_kien = khoa.split("#")[0]
    ds = hooks.setdefault(su_kien, [])
    co = [h for g in ds for h in g.get("hooks", []) if dau in h.get("command", "")]
    for h in co: h["command"] = cmd          # đã có thì cập nhật lệnh theo bản mới
    if not co:
        g = {"hooks": [{"type": "command", "command": cmd, "timeout": cho.get(su_kien, 30)}]}
        if su_kien in ("PermissionRequest", "PostToolUse", "PreToolUse"): g["matcher"] = "*"
        ds.append(g)
    print(f"Hook {su_kien}: {cmd}")
bo_hook_gay(hooks, repo)   # gộp lệnh trùng sinh ra khi cập nhật lệnh cũ theo dấu nhận
# Tự tóm tắt hội thoại sớm hơn (60 % cửa sổ): hội thoại càng dài Claude càng dễ sót (bài học "1000 giờ Claude", 14/11/2026)
cfg.setdefault("env", {})["CLAUDE_AUTOCOMPACT_PCT_OVERRIDE"] = "60"
print("Tự tóm tắt hội thoại ở 60 % cửa sổ")
# Tắt tự cập nhật Claude Code: mỗi bản mới là một file mới nên macOS hỏi lại quyền thư mục Tài liệu, làm tắc việc tự chạy.
# Cập nhật tay mỗi sáng thứ 6 trong lịch weekly-packaging (David 17/11/2026)
if not CHI_VIDEO:   # máy chỉ dựng video không có lịch thứ 6 → để Claude Code tự cập nhật
    cfg["env"]["DISABLE_AUTOUPDATER"] = "1"
    print("Tắt tự cập nhật Claude Code (cập nhật thứ 6 trong lịch weekly-packaging)")
# Mọi phiên mở ra đều bật Remote Control để hiện trong app Claude (điện thoại, claude.ai/code) cho David theo dõi (David 14/11/2026)
cfg["remoteControlAtStartup"] = True
print("Mọi phiên tự bật Remote Control (hiện trong app)")
# Bộ não công ty (Veltrix, kho private riêng): mọi phiên đọc/ghi được, để tự xếp nội dung công ty sang đó (David 18/11/2026)
cty = os.path.expanduser("~/Documents/brain-veltrix")
if os.path.isdir(cty):
    ad = cfg.setdefault("permissions", {}).setdefault("additionalDirectories", [])
    if cty not in ad: ad.append(cty)
    print(f"Mọi phiên ghi được bộ não công ty: {cty}")
json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=2)

subprocess.run([sys.executable, "-I", os.path.join(repo, "automation", "work-log", "install.py"),
                "claude-code", "--config", p, "--if-brain-installed"], check=True)
