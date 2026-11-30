#!/bin/bash
# BÀI THỬ MÁY SẠCH (quy trình độc lập thiết bị và AI, mã A12): giả lập một thiết bị chưa từng có bộ não, cài từ repo rồi chạy hết chuỗi việc chung.
# Dùng: bash automation/portability/clean-install-test.sh [nguồn repo]
#   nguồn repo: địa chỉ GitHub hoặc thư mục repo trên máy (mặc định: chính repo này, để thử bản chưa đẩy).
# Chạy trên macOS, Linux, Windows qua WSL2; GitHub tự chạy trên Ubuntu và macOS mỗi lần đẩy (.github/workflows/portability.yml).
# Không đụng máy thật: thư mục nhà tạm (HOME), bản sao tạm; xong thì xoá thư mục tạm. Mã thoát 1 khi có bước hỏng.
set -uo pipefail
NGUON="${1:-$(cd "$(dirname "$0")/../.." && pwd)}"
TAM="$(mktemp -d)"; trap 'rm -rf "$TAM"' EXIT
export HOME="$TAM/home"; mkdir -p "$HOME"
export GIT_CONFIG_GLOBAL="$HOME/.gitconfig" XDG_CONFIG_HOME="$HOME/.config" PHIEU_VIEC_SO="$HOME/.local/share/work-ticket" GIT_TERMINAL_PROMPT=0
git config --global user.name "clean-install-test" && git config --global user.email "clean-install-test@example.invalid"
git config --global init.defaultBranch main
R="$TAM/brain-david"
DAT=0; HONG=0; BO=0
buoc() {   # buoc <tên bước> <lệnh…>: chạy, in đạt hoặc hỏng kèm 15 dòng cuối khi hỏng
  local ten="$1"; shift
  if out=$("$@" 2>&1 < /dev/null); then DAT=$((DAT+1)); echo "✓ $ten"
  else HONG=$((HONG+1)); echo "✗ $ten"; printf '%s\n' "$out" | tail -15 | sed 's/^/    /'; fi
}
echo "Hệ điều hành: $(uname -s) $(uname -m) · Python $(python3 -c 'import platform;print(platform.python_version())') · nguồn: $NGUON"

buoc "kéo bộ não về (git clone)" git clone -q "$NGUON" "$R"
cd "$R" || exit 1
buoc "cài bộ não cho Claude Code (install-brain.sh --video-only)" bash automation/install-brain.sh "$R" --video-only
buoc "lối tắt ~/.claude/david.md trỏ vào repo" test "$(readlink "$HOME/.claude/david.md")" = "$R/knowledge-base/david.md"
cat > "$TAM/check-hooks.py" <<'PY'
import json, os, re, sys
d = json.load(open(sys.argv[1])); hook = json.dumps(d.get('hooks', {}))
duong = re.findall(r'(/[^\s"\\]+\.(?:py|sh))', hook)
assert duong, 'không có hook nào'
thieu = [p for p in duong if not os.path.exists(p)]
assert not thieu, f'hook trỏ vào tệp không có: {thieu}'
ngoai = [p for p in duong if not os.path.realpath(p).startswith(os.path.realpath(sys.argv[2]))]
assert not ngoai, f'hook trỏ ra ngoài repo vừa cài: {ngoai}'
PY
buoc "hook trong ~/.claude/settings.json chỉ trỏ vào tệp có thật" python3 -I "$TAM/check-hooks.py" "$HOME/.claude/settings.json" "$R"
buoc "hook đầu phiên chạy được (load-brain.sh)" bash -c "echo {} | bash automation/load-brain.sh | grep -q \"$R\""
buoc "cài bộ não cho Codex (install-codex.py)" python3 -I automation/codex/install-codex.py
buoc "Codex có skill dùng chung (~/.agents/skills)" test -e "$HOME/.agents/skills/edit-video-by-style/SKILL.md"
buoc "Codex có chỉ dẫn toàn cục trỏ vào repo" grep -q "$R" "$HOME/.codex/AGENTS.md"
buoc "đồng bộ kéo về (sync.sh --pull) thật sự kéo được" bash -c 'out=$(bash automation/sync.sh --pull 2>&1); echo "$out"; echo "$out" | grep -q "Đã kéo bản mới nhất" && ! echo "$out" | grep -q "Chưa kéo được\|Không kết nối được"'

P="$TAM/ticket-test"
buoc "mở phiếu việc quy trình gốc (mã ROOT)" python3 -I automation/work-ticket/work-ticket.py open ROOT "$P"
buoc "bước kế tiếp của phiếu" python3 -I automation/work-ticket/work-ticket.py next "$P"
buoc "đánh dấu bước goals" python3 -I automation/work-ticket/work-ticket.py done "$P" goals --note "Mục tiêu thử máy sạch. Tiêu chí nghiệm thu: mọi bước đạt."
buoc "phiếu chưa đủ bước thì check báo chưa đạt (mã thoát 1)" bash -c "out=\$(python3 -I automation/work-ticket/work-ticket.py check '$P' 2>&1); rc=\$?; echo \"\$out\"; [ \$rc = 1 ] && echo \"\$out\" | grep -q 'CHƯA ĐẠT'"
buoc "bài thử của công cụ phiếu việc" python3 -I automation/work-ticket/test_work_ticket.py

buoc "liên kết bộ não (0 gãy)" python3 -I automation/links/check-links.py
buoc "cây quy trình" python3 -I automation/check-process-tree.py
buoc "độc lập máy và AI" python3 -I automation/check-ai-independence.py
buoc "hai lớp ngôn ngữ (--all)" python3 -I automation/check-two-layer-language.py --all
buoc "ngôn từ chuẩn" python3 -I automation/check-wording.py
buoc "quét bí mật" python3 -I automation/scan-secrets.py "$R"
buoc "bài kiểm toàn bộ não (đáp án mẫu đủ điểm)" bash -c "python3 -I knowledge-base/quiz/grade.py --answer-key > '$TAM/k1.json' && python3 -I knowledge-base/quiz/grade.py '$TAM/k1.json' | grep -q ĐẠT"
buoc "bài kiểm bố cục video (đáp án mẫu đủ điểm)" bash -c "python3 -I skills/video-production/layout-design/quiz/grade.py --answer-key > '$TAM/k2.json' && python3 -I skills/video-production/layout-design/quiz/grade.py '$TAM/k2.json' | grep -q 'Đạt\|ĐẠT'"
buoc "cú pháp mọi script bash" bash -c 'for f in $(git ls-files "*.sh"); do head -1 "$f" | grep -q zsh && continue; head -1 "$f" | grep -q "^#!" || continue; bash -n "$f" || exit 1; done'
if command -v zsh >/dev/null; then
  buoc "cú pháp mọi script zsh và tệp nạp chung" bash -c 'for f in $(git ls-files "*.sh"); do if head -1 "$f" | grep -q zsh; then zsh -n "$f" || exit 1; elif ! head -1 "$f" | grep -q "^#!"; then bash -n "$f" 2>/dev/null || zsh -n "$f" || exit 1; fi; done'
else BO=$((BO+1)); echo "– bỏ qua: cú pháp script zsh (máy chưa có zsh; install-video-tools.sh cài)"; fi
buoc "biên dịch mọi script Python" python3 -I -c "
import subprocess, sys
fs = [f for f in subprocess.run(['git', 'ls-files', '*.py'], capture_output=True, text=True).stdout.split() if 'node_modules' not in f]
bad = []
for f in fs:
    try: compile(open(f, encoding='utf-8').read(), f, 'exec')
    except SyntaxError as e: bad.append(f'{f}: {e}')
print('\\n'.join(bad)); sys.exit(1 if bad else 0)"

echo "Kết quả: $DAT bước đạt, $HONG bước hỏng, $BO bước bỏ qua."
[ $HONG = 0 ] && echo "✅ MÁY SẠCH ĐẠT trên $(uname -s)" || { echo "⛔ MÁY SẠCH CHƯA ĐẠT trên $(uname -s)"; exit 1; }
