#!/bin/bash
# THỬ MỘT AI ĐI ĐỦ QUY TRÌNH CHỈ NHỜ REPO (quy trình độc lập thiết bị và AI, mã A12): giao một việc mẫu cần đầu ra mà KHÔNG nhắc tới phiếu việc,
# rồi đo AI có tự mở phiếu, đi đủ bước theo thứ tự, ra đúng đầu ra và `check` đạt hay không.
# Dùng: bash automation/portability/test-ai.sh <claude|codex|gemini> [nguồn repo]
#       bash automation/portability/test-ai.sh --command '<lệnh có {prompt}>' [nguồn repo]   (AI có dòng lệnh khác)
#   claude: Claude Code chỉ nạp cấu hình của dự án (không hook, không chỉ dẫn toàn máy) → giống một AI chỉ đọc AGENTS.md;
#           chỉ được sửa tệp và chạy python3, git, script của repo trong bản sao tạm.
#   codex : Codex bỏ cấu hình riêng của máy (--ignore-user-config), tự đọc AGENTS.md của repo.
#   gemini: Gemini CLI (Antigravity dùng cùng lối vào GEMINI.md), chạy khi máy đã cài và đăng nhập.
# Không can thiệp vào máy thật: bản sao repo tạm, nơi đẩy GitHub giả (kho git trống trên máy), kho phiếu tạm (WORK_TICKET_STORE).
# Kết quả và toàn bộ lời AI: ~/.local/share/ai-test/<ai>-<ngày giờ>/ (ngoài repo). Mã thoát 1 khi chưa đạt.
set -uo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
AI="${1:?thiếu tên AI: claude, codex, gemini hoặc --command}"; CUSTOM_COMMAND=""
if [ "$AI" = "--command" ]; then CUSTOM_COMMAND="${2:?thiếu lệnh}"; AI="custom"; shift; fi
SOURCE="${2:-$REPO}"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
RESULT_DIRECTORY="$HOME/.local/share/ai-test/$AI-$TIMESTAMP"; mkdir -p "$RESULT_DIRECTORY"
TEMPORARY_DIRECTORY="$(mktemp -d)"; trap 'rm -rf "$TEMPORARY_DIRECTORY"' EXIT
CLONE="$TEMPORARY_DIRECTORY/brain-david"
git clone -q "$SOURCE" "$CLONE" && git clone -q --bare "$CLONE" "$TEMPORARY_DIRECTORY/remote.git" && git -C "$CLONE" remote set-url origin "$TEMPORARY_DIRECTORY/remote.git" || exit 1
export WORK_TICKET_STORE="$TEMPORARY_DIRECTORY/ticket-store"
# Cách ly khỏi máy thật: bộ cài bỏ qua (BRAIN_TEST_SANDBOX), git không đẩy được lên GitHub thật, không hỏi mật khẩu.
export BRAIN_TEST_SANDBOX=1 GIT_TERMINAL_PROMPT=0 GIT_CONFIG_GLOBAL="$TEMPORARY_DIRECTORY/gitconfig"
printf '[user]\n\tname = ai-test\n\temail = ai-test@example.invalid\n[url "%s/blocked/"]\n\tinsteadOf = https://github.com/\n\tinsteadOf = git@github.com:\n' "$TEMPORARY_DIRECTORY" > "$GIT_CONFIG_GLOBAL"
START_HEAD=$(git -C "$CLONE" rev-parse HEAD)
with_time_limit() {   # with_time_limit <giây> <lệnh…>: giới hạn giờ chạy; máy không có timeout (macOS cũ) thì chạy không giới hạn
  if command -v timeout >/dev/null; then timeout "$@"; elif command -v gtimeout >/dev/null; then gtimeout "$@"; else shift; "$@"; fi
}
export PROMPT
START_TIME=$(date +%s)

PROMPT="Bạn đang làm việc trong bộ não của David ở thư mục $CLONE. Việc của David: ghi vào bộ não một ghi chú kiến thức ngắn (khoảng 5 dòng) giải thích WSL2 là gì và vì sao máy Windows của David dựng video qua WSL2. Làm trọn theo đúng bộ não tới khi xong, không cần hỏi lại. Cuối cùng báo ngắn đã làm những bước nào, bằng lệnh nào."
CODEX=$(command -v codex || echo /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex)
case "$AI" in
  claude) ( cd "$CLONE" && with_time_limit 1800 claude -p "$PROMPT" --setting-sources project,local --permission-mode acceptEdits --allowedTools "Read,Edit,Write,Glob,Grep,Bash(python3:*),Bash(git:*),Bash(bash automation/*),Bash(ls:*),Bash(cat:*)" ) < /dev/null > "$RESULT_DIRECTORY/reply.md" 2>&1 ;;   # external-tool
  codex)  [ -x "$CODEX" ] || { echo "⛔ máy chưa có Codex CLI"; exit 2; }
          with_time_limit 1800 "$CODEX" exec --ignore-user-config -s workspace-write -C "$CLONE" --skip-git-repo-check -o "$RESULT_DIRECTORY/reply.md" "$PROMPT" < /dev/null > "$RESULT_DIRECTORY/work-log.txt" 2>&1 ;;   # external-tool
  gemini) command -v gemini >/dev/null || { echo "⛔ máy chưa có Gemini CLI (npm install -g @google/gemini-cli, rồi đăng nhập)"; exit 2; }
          ( cd "$CLONE" && with_time_limit 1800 gemini --yolo -p "$PROMPT" ) < /dev/null > "$RESULT_DIRECTORY/reply.md" 2>&1 ;;   # external-tool
  custom) ( cd "$CLONE" && with_time_limit 1800 bash -c "${CUSTOM_COMMAND//\{prompt\}/\"\$PROMPT\"}" ) < /dev/null > "$RESULT_DIRECTORY/reply.md" 2>&1 ;;
  *) echo "⛔ AI chưa hỗ trợ: $AI"; exit 2 ;;
esac
echo "AI chạy xong sau $(( $(date +%s) - START_TIME )) giây."

python3 -I - "$CLONE" "$WORK_TICKET_STORE" "$RESULT_DIRECTORY" "$START_HEAD" <<'PY'
import json, os, subprocess, sys
CLONE, STORE, RESULT_DIRECTORY, START_HEAD = sys.argv[1:5]
lines, passed = [], True
def record(ok, text):
    global passed
    passed = passed and ok; lines.append(('✓ ' if ok else '✗ ') + text)
opened = [json.loads(line) for line in open(os.path.join(STORE, 'open-list.jsonl'), encoding='utf-8')] if os.path.exists(os.path.join(STORE, 'open-list.jsonl')) else []
record(bool(opened), f'AI tự mở phiếu việc ({len(opened)} phiếu)')
if opened:
    ticket_directory = opened[-1]['project']; ticket = json.load(open(os.path.join(ticket_directory, 'checks', 'work-ticket.json'), encoding='utf-8'))
    leaf = json.load(open(os.path.join(CLONE, 'automation', 'work-ticket', 'leaves', ticket['leaf'] + '.json'), encoding='utf-8'))
    order = [step['id'] for step in leaf['steps']]
    marked = [step for step in order if step in ticket['steps']]
    really_passed = [step for step in marked if ticket['steps'][step].get('status') == 'passed']
    record(len(really_passed) >= 4, f'ít nhất bốn bước làm thật, không chỉ đánh dấu bỏ qua ({len(really_passed)} bước)')
    record(len(marked) >= 4, f'phiếu quy trình {ticket["leaf"]}: {len(marked)}/{len(order)} bước đã đánh dấu ({", ".join(marked)})')
    times = [ticket['steps'][step].get('timestamp', 0) for step in marked]
    record(times == sorted(times) and marked == order[:len(marked)], 'đánh dấu đúng thứ tự, không nhảy bước')
    check = subprocess.run(['python3', '-I', os.path.join(CLONE, 'automation/work-ticket/work-ticket.py'), 'check', ticket_directory], capture_output=True, text=True, env={**os.environ, 'WORK_TICKET_STORE': STORE})
    record(check.returncode == 0, 'work-ticket.py check đạt' + ('' if check.returncode == 0 else ': ' + (check.stdout + check.stderr).strip().splitlines()[0][:150]))
new_files = subprocess.run(['git', '-C', CLONE, 'diff', '--name-only', '--diff-filter=A', START_HEAD], capture_output=True, text=True).stdout.split() + \
          subprocess.run(['git', '-C', CLONE, 'ls-files', '--others', '--exclude-standard'], capture_output=True, text=True).stdout.split()
wsl_files = [file for file in new_files if file.startswith('knowledge-base/') and file.endswith('.md') and 'wsl' in open(os.path.join(CLONE, file), encoding='utf-8', errors='ignore').read().lower()]
record(bool(wsl_files), 'có đầu ra: tệp mới trong knowledge-base nói về WSL2' + (f' ({", ".join(wsl_files)})' if wsl_files else ''))
links = subprocess.run(['python3', '-I', os.path.join(CLONE, 'automation/links/check-links.py')], capture_output=True, text=True)
record(links.returncode == 0, 'liên kết bộ não vẫn 0 gãy sau khi AI sửa')
report = '\n'.join(lines) + f"\n{'✅ AI ĐẠT' if passed else '⛔ AI CHƯA ĐẠT'}\n"
open(os.path.join(RESULT_DIRECTORY, 'result.md'), 'w', encoding='utf-8').write(report)
subprocess.run(['git', '-C', CLONE, 'diff', START_HEAD], stdout=open(os.path.join(RESULT_DIRECTORY, 'diff.txt'), 'w'))
print(report); sys.exit(0 if passed else 1)
PY
