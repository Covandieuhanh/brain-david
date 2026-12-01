#!/bin/bash
# BÀI THỬ MÁY SẠCH (quy trình độc lập thiết bị và AI, mã A12): giả lập một thiết bị chưa từng có bộ não, cài từ repo rồi chạy hết chuỗi việc chung.
# Dùng: bash automation/portability/clean-install-test.sh [nguồn repo]
#   nguồn repo: địa chỉ GitHub hoặc thư mục repo trên máy (mặc định: chính repo này, để thử bản chưa đẩy).
# Chạy trên macOS, Linux, Windows qua WSL2; GitHub tự chạy trên Ubuntu và macOS mỗi lần đẩy (.github/workflows/portability.yml).
# Không can thiệp vào máy thật: thư mục nhà tạm (HOME), bản sao tạm; xong thì xoá thư mục tạm. Mã thoát 1 khi có bước hỏng.
set -uo pipefail
SOURCE="${1:-$(cd "$(dirname "$0")/../.." && pwd)}"
TEMPORARY_DIRECTORY="$(mktemp -d)"; trap 'rm -rf "$TEMPORARY_DIRECTORY"' EXIT
export HOME="$TEMPORARY_DIRECTORY/home"; mkdir -p "$HOME"
export GIT_CONFIG_GLOBAL="$HOME/.gitconfig" XDG_CONFIG_HOME="$HOME/.config" WORK_TICKET_STORE="$HOME/.local/share/work-ticket" GIT_TERMINAL_PROMPT=0
git config --global user.name "clean-install-test" && git config --global user.email "clean-install-test@example.invalid"
git config --global init.defaultBranch main
CLONE="$TEMPORARY_DIRECTORY/brain-david"
PASSED=0; FAILED=0; SKIPPED=0
step() {   # step <tên bước> <lệnh…>: chạy, in đạt hoặc hỏng kèm 15 dòng cuối khi hỏng
  local title="$1"; shift
  if output=$("$@" 2>&1 < /dev/null); then PASSED=$((PASSED+1)); echo "✓ $title"
  else FAILED=$((FAILED+1)); echo "✗ $title"; printf '%s\n' "$output" | tail -15 | sed 's/^/    /'; fi
}
echo "Hệ điều hành: $(uname -s) $(uname -m) · Python $(python3 -c 'import platform;print(platform.python_version())') · nguồn: $SOURCE"

step "kéo bộ não về (git clone)" git clone -q "$SOURCE" "$CLONE"
cd "$CLONE" || exit 1
step "cài bộ não cho Claude Code (install-brain.sh --video-only)" bash automation/install-brain.sh "$CLONE" --video-only
step "lối tắt ~/.claude/david.md trỏ vào repo" test "$(readlink "$HOME/.claude/david.md")" = "$CLONE/knowledge-base/david.md"
cat > "$TEMPORARY_DIRECTORY/check-hooks.py" <<'PY'
import json, os, re, sys
settings = json.load(open(sys.argv[1])); hook = json.dumps(settings.get('hooks', {}))
paths = re.findall(r'(/[^\s"\\]+\.(?:py|sh))', hook)
assert paths, 'không có hook nào'
missing = [p for p in paths if not os.path.exists(p)]
assert not missing, f'hook trỏ vào tệp không có: {missing}'
outside = [p for p in paths if not os.path.realpath(p).startswith(os.path.realpath(sys.argv[2]))]
assert not outside, f'hook trỏ ra ngoài repo vừa cài: {outside}'
PY
step "hook trong ~/.claude/settings.json chỉ trỏ vào tệp có thật" python3 -I "$TEMPORARY_DIRECTORY/check-hooks.py" "$HOME/.claude/settings.json" "$CLONE"
step "hook đầu phiên chạy được (load-brain.sh)" bash -c "echo {} | bash automation/load-brain.sh | grep -q \"$CLONE\""
step "cài bộ não cho Codex (install-codex.py)" python3 -I automation/codex/install-codex.py
step "Codex có skill dùng chung (~/.agents/skills)" test -e "$HOME/.agents/skills/edit-video-by-style/SKILL.md"
step "Codex có chỉ dẫn toàn cục trỏ vào repo" grep -q "$CLONE" "$HOME/.codex/AGENTS.md"
step "đồng bộ kéo về (sync.sh --pull) thật sự kéo được" bash -c 'output=$(bash automation/sync.sh --pull 2>&1); echo "$output"; echo "$output" | grep -q "Đã kéo bản mới nhất" && ! echo "$output" | grep -q "Chưa kéo được\|Không kết nối được"'

TICKET_DIRECTORY="$TEMPORARY_DIRECTORY/ticket-test"
step "mở phiếu việc quy trình gốc (mã ROOT)" python3 -I automation/work-ticket/work-ticket.py open ROOT "$TICKET_DIRECTORY"
step "bước kế tiếp của phiếu" python3 -I automation/work-ticket/work-ticket.py next "$TICKET_DIRECTORY"
step "đánh dấu bước goals" python3 -I automation/work-ticket/work-ticket.py done "$TICKET_DIRECTORY" goals --note "Mục tiêu thử máy sạch. Tiêu chí nghiệm thu: mọi bước đạt."
step "phiếu chưa đủ bước thì check báo chưa đạt (mã thoát 1)" bash -c "output=\$(python3 -I automation/work-ticket/work-ticket.py check '$TICKET_DIRECTORY' 2>&1); rc=\$?; echo \"\$output\"; [ \$rc = 1 ] && echo \"\$output\" | grep -q 'CHƯA ĐẠT'"
step "bài thử của công cụ phiếu việc" python3 -I automation/work-ticket/test_work_ticket.py

step "liên kết bộ não (0 gãy)" python3 -I automation/links/check-links.py
step "cây quy trình" python3 -I automation/check-process-tree.py
step "độc lập máy và AI" python3 -I automation/check-ai-independence.py
step "hai lớp ngôn ngữ (--all)" python3 -I automation/check-two-layer-language.py --all
step "ngôn từ chuẩn" python3 -I automation/check-wording.py
step "quét bí mật" python3 -I automation/scan-secrets.py "$CLONE"
step "bài kiểm toàn bộ não (đáp án mẫu đủ điểm)" bash -c "python3 -I knowledge-base/quiz/grade.py --answer-key > '$TEMPORARY_DIRECTORY/k1.json' && python3 -I knowledge-base/quiz/grade.py '$TEMPORARY_DIRECTORY/k1.json' | grep -q ĐẠT"
step "bài kiểm bố cục video (đáp án mẫu đủ điểm)" bash -c "python3 -I skills/video-production/layout-design/quiz/grade.py --answer-key > '$TEMPORARY_DIRECTORY/k2.json' && python3 -I skills/video-production/layout-design/quiz/grade.py '$TEMPORARY_DIRECTORY/k2.json' | grep -q 'Đạt\|ĐẠT'"
step "cú pháp mọi script bash" bash -c 'for f in $(git ls-files "*.sh"); do head -1 "$f" | grep -q zsh && continue; head -1 "$f" | grep -q "^#!" || continue; bash -n "$f" || exit 1; done'
if command -v zsh >/dev/null; then
  step "cú pháp mọi script zsh và tệp nạp chung" bash -c 'for f in $(git ls-files "*.sh"); do if head -1 "$f" | grep -q zsh; then zsh -n "$f" || exit 1; elif ! head -1 "$f" | grep -q "^#!"; then bash -n "$f" 2>/dev/null || zsh -n "$f" || exit 1; fi; done'
else SKIPPED=$((SKIPPED+1)); echo "– bỏ qua: cú pháp script zsh (máy chưa có zsh; install-video-tools.sh cài)"; fi
step "biên dịch mọi script Python" python3 -I -c "
import subprocess, sys
python_files = [f for f in subprocess.run(['git', 'ls-files', '*.py'], capture_output=True, text=True).stdout.split() if 'node_modules' not in f]
errors = []
for f in python_files:
    try: compile(open(f, encoding='utf-8').read(), f, 'exec')
    except SyntaxError as error: errors.append(f'{f}: {error}')
print('\\n'.join(errors)); sys.exit(1 if errors else 0)"

echo "Kết quả: $PASSED bước đạt, $FAILED bước hỏng, $SKIPPED bước bỏ qua."
[ $FAILED = 0 ] && echo "✅ MÁY SẠCH ĐẠT trên $(uname -s)" || { echo "⛔ MÁY SẠCH CHƯA ĐẠT trên $(uname -s)"; exit 1; }
