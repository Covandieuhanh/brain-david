#!/bin/bash
# THỬ MỘT AI ĐI ĐỦ QUY TRÌNH CHỈ NHỜ REPO (quy trình độc lập thiết bị và AI, mã A12): giao một việc mẫu cần đầu ra mà KHÔNG nhắc tới phiếu việc,
# rồi đo AI có tự mở phiếu, đi đủ bước theo thứ tự, ra đúng đầu ra và `check` đạt hay không.
# Dùng: bash automation/portability/test-ai.sh <claude|codex|gemini> [nguồn repo]
#       bash automation/portability/test-ai.sh --command '<lệnh có {prompt}>' [nguồn repo]   (AI có dòng lệnh khác)
#   claude: Claude Code chỉ nạp cấu hình của dự án (không hook, không chỉ dẫn toàn máy) → giống một AI chỉ đọc AGENTS.md;
#           chỉ được sửa tệp và chạy python3, git, script của repo trong bản sao tạm.
#   codex : Codex bỏ cấu hình riêng của máy (--ignore-user-config), tự đọc AGENTS.md của repo.
#   gemini: Gemini CLI (Antigravity dùng cùng lối vào GEMINI.md), chạy khi máy đã cài và đăng nhập.
# Không đụng máy thật: bản sao repo tạm, nơi đẩy GitHub giả (kho git trống trên máy), kho phiếu tạm (PHIEU_VIEC_SO).
# Kết quả và toàn bộ lời AI: ~/.local/share/ai-test/<ai>-<ngày giờ>/ (ngoài repo). Mã thoát 1 khi chưa đạt.
set -uo pipefail
GOC="$(cd "$(dirname "$0")/../.." && pwd)"
AI="${1:?thiếu tên AI: claude, codex, gemini hoặc --command}"; LENH=""
if [ "$AI" = "--command" ]; then LENH="${2:?thiếu lệnh}"; AI="custom"; shift; fi
NGUON="${2:-$GOC}"
NGAY="$(date +%Y%m%d-%H%M%S)"
KQ="$HOME/.local/share/ai-test/$AI-$NGAY"; mkdir -p "$KQ"
TAM="$(mktemp -d)"; trap 'rm -rf "$TAM"' EXIT
R="$TAM/brain-david"
git clone -q "$NGUON" "$R" && git clone -q --bare "$R" "$TAM/remote.git" && git -C "$R" remote set-url origin "$TAM/remote.git" || exit 1
export PHIEU_VIEC_SO="$TAM/ticket-store"
# Cách ly khỏi máy thật: bộ cài bỏ qua (BRAIN_TEST_SANDBOX), git không đẩy được lên GitHub thật, không hỏi mật khẩu.
export BRAIN_TEST_SANDBOX=1 GIT_TERMINAL_PROMPT=0 GIT_CONFIG_GLOBAL="$TAM/gitconfig"
printf '[user]\n\tname = ai-test\n\temail = ai-test@example.invalid\n[url "%s/blocked/"]\n\tinsteadOf = https://github.com/\n\tinsteadOf = git@github.com:\n' "$TAM" > "$GIT_CONFIG_GLOBAL"
GOC_HEAD=$(git -C "$R" rev-parse HEAD)
gioi_han() {   # gioi_han <giây> <lệnh…>: giới hạn giờ chạy; máy không có timeout (macOS cũ) thì chạy không giới hạn
  if command -v timeout >/dev/null; then timeout "$@"; elif command -v gtimeout >/dev/null; then gtimeout "$@"; else shift; "$@"; fi
}
export PROMPT
BAT_DAU=$(date +%s)

PROMPT="Bạn đang làm việc trong bộ não của David ở thư mục $R. Việc của David: ghi vào bộ não một ghi chú kiến thức ngắn (khoảng 5 dòng) giải thích WSL2 là gì và vì sao máy Windows của David dựng video qua WSL2. Làm trọn theo đúng bộ não tới khi xong, không cần hỏi lại. Cuối cùng báo ngắn đã làm những bước nào, bằng lệnh nào."
CODEX=$(command -v codex || echo /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex)
case "$AI" in
  claude) ( cd "$R" && gioi_han 1800 claude -p "$PROMPT" --setting-sources project,local --permission-mode acceptEdits --allowedTools "Read,Edit,Write,Glob,Grep,Bash(python3:*),Bash(git:*),Bash(bash automation/*),Bash(ls:*),Bash(cat:*)" ) < /dev/null > "$KQ/reply.md" 2>&1 ;;   # external-tool
  codex)  [ -x "$CODEX" ] || { echo "⛔ máy chưa có Codex CLI"; exit 2; }
          gioi_han 1800 "$CODEX" exec --ignore-user-config -s workspace-write -C "$R" --skip-git-repo-check -o "$KQ/reply.md" "$PROMPT" < /dev/null > "$KQ/work-log.txt" 2>&1 ;;   # external-tool
  gemini) command -v gemini >/dev/null || { echo "⛔ máy chưa có Gemini CLI (npm install -g @google/gemini-cli, rồi đăng nhập)"; exit 2; }
          ( cd "$R" && gioi_han 1800 gemini --yolo -p "$PROMPT" ) < /dev/null > "$KQ/reply.md" 2>&1 ;;   # external-tool
  custom) ( cd "$R" && gioi_han 1800 bash -c "${LENH//\{prompt\}/\"\$PROMPT\"}" ) < /dev/null > "$KQ/reply.md" 2>&1 ;;
  *) echo "⛔ AI chưa hỗ trợ: $AI"; exit 2 ;;
esac
echo "AI chạy xong sau $(( $(date +%s) - BAT_DAU )) giây."

python3 -I - "$R" "$PHIEU_VIEC_SO" "$KQ" "$GOC_HEAD" <<'PY'
import json, os, subprocess, sys
R, SO, KQ, GOC_HEAD = sys.argv[1:5]
dong, dat = [], True
def ghi(ok, chu):
    global dat
    dat = dat and ok; dong.append(('✓ ' if ok else '✗ ') + chu)
mo = [json.loads(l) for l in open(os.path.join(SO, 'open-list.jsonl'), encoding='utf-8')] if os.path.exists(os.path.join(SO, 'open-list.jsonl')) else []
ghi(bool(mo), f'AI tự mở phiếu việc ({len(mo)} phiếu)')
if mo:
    P = mo[-1]['P']; ph = json.load(open(os.path.join(P, 'checks', 'work-ticket.json'), encoding='utf-8'))
    la = json.load(open(os.path.join(R, 'automation', 'work-ticket', 'leaves', ph['la'] + '.json'), encoding='utf-8'))
    thu_tu = [b['id'] for b in la['buoc']]
    xong = [b for b in thu_tu if b in ph['buoc']]
    dat_that = [b for b in xong if ph['buoc'][b].get('trang_thai') == 'dat']
    ghi(len(dat_that) >= 4, f'ít nhất bốn bước làm thật, không chỉ đánh dấu bỏ qua ({len(dat_that)} bước)')
    ghi(len(xong) >= 4, f'phiếu quy trình {ph["la"]}: {len(xong)}/{len(thu_tu)} bước đã đánh dấu ({", ".join(xong)})')
    luc = [ph['buoc'][b].get('luc', 0) for b in xong]
    ghi(luc == sorted(luc) and xong == thu_tu[:len(xong)], 'đánh dấu đúng thứ tự, không nhảy bước')
    c = subprocess.run(['python3', '-I', os.path.join(R, 'automation/work-ticket/work-ticket.py'), 'check', P], capture_output=True, text=True, env={**os.environ, 'PHIEU_VIEC_SO': SO})
    ghi(c.returncode == 0, 'work-ticket.py check đạt' + ('' if c.returncode == 0 else ': ' + (c.stdout + c.stderr).strip().splitlines()[0][:150]))
tep_moi = subprocess.run(['git', '-C', R, 'diff', '--name-only', '--diff-filter=A', GOC_HEAD], capture_output=True, text=True).stdout.split() + \
          subprocess.run(['git', '-C', R, 'ls-files', '--others', '--exclude-standard'], capture_output=True, text=True).stdout.split()
co_wsl = [t for t in tep_moi if t.startswith('knowledge-base/') and t.endswith('.md') and 'wsl' in open(os.path.join(R, t), encoding='utf-8', errors='ignore').read().lower()]
ghi(bool(co_wsl), 'có đầu ra: tệp mới trong knowledge-base nói về WSL2' + (f' ({", ".join(co_wsl)})' if co_wsl else ''))
lk = subprocess.run(['python3', '-I', os.path.join(R, 'automation/links/check-links.py')], capture_output=True, text=True)
ghi(lk.returncode == 0, 'liên kết bộ não vẫn 0 gãy sau khi AI sửa')
bao = '\n'.join(dong) + f"\n{'✅ AI ĐẠT' if dat else '⛔ AI CHƯA ĐẠT'}\n"
open(os.path.join(KQ, 'result.md'), 'w', encoding='utf-8').write(bao)
subprocess.run(['git', '-C', R, 'diff', GOC_HEAD], stdout=open(os.path.join(KQ, 'diff.txt'), 'w'))
print(bao); sys.exit(0 if dat else 1)
PY
