#!/usr/bin/env python3
"""KIỂM ĐỘC LẬP AI (David 29/11/2026, nhắc nhiều lần: "bất kì ai nào sử dụng ... cũng cần đạt được kết quả như đang dùng claude"):
python3 -I automation/check-ai-independence.py      (chạy trong post-task-review.sh và sync.sh; mã thoát 1 khi có lỗi chặn)

Phần DÙNG CHUNG (skill, quy trình, phiếu việc, luật) phải chạy được trên mọi AI và mọi máy. Công cụ chặn ba kiểu lỗi đã làm
AI khác đọc thiếu hoặc làm sai:
  1. Lệnh, script trong phần dùng chung trỏ vào thư mục riêng của một AI (`~/.claude/...`, `~/.codex/...`) mà không có đường
     tìm thay thế trên cùng dòng (ví dụ danh sách nhiều nơi cài). Skill phải dùng đường dẫn tính từ repo.
  2. Script trong phần dùng chung ghi cố định thư mục của một máy (`/Users/<tên>`, `~/Documents/brain-david`). Script tính repo
     từ vị trí của chính nó.
  3. Skill nhắc tên công cụ riêng của Claude mà bảng "Công cụ riêng của từng AI" trong AGENTS.md chưa có cách tương đương.
  4. Script dùng lệnh hay cú pháp chỉ chạy trên một hệ điều hành (macOS: `sed -i ''`, `stat -f`, `date -j`, `osascript`, `sips`…;
     Linux: `sed -i 's…'` không hậu tố, `stat -c`, `date -d`) mà không có đường lùi trên cùng dòng (`||`, `command -v`, `uname`).
     Windows chạy qua WSL2 (Ubuntu), nên đạt trên macOS và Linux là đạt trên mọi thiết bị (quy trình độc lập thiết bị và AI, mã A12).
Không kiểm: phần chỉ chạy trên Mac chính (automation/mac-only-list.txt), bộ cài và hook của từng AI (danh sách RIENG_AI), sổ, nhật ký,
lưu trữ. Dòng có chữ "chỉ Claude" hoặc "riêng Claude" là lời giải thích có chủ đích, không tính.
"""
import os, re, sys

R = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
RIENG_AI = {   # bộ cài, hook, cấu hình của từng AI: được phép nói tới thư mục của AI đó
    'automation/install-brain.sh', 'automation/install-hooks.py', 'automation/load-brain.sh', 'automation/sync.sh',
    'automation/sync-hook.sh', 'automation/codex/install-codex.py', 'automation/continuous-learning/record-signals.py',
    'automation/continuous-learning/other-ai-signals.py', 'automation/continuous-learning/count-skills.py', 'automation/continuous-learning/promotion.py',
    'automation/continuous-learning/propose-reductions.py', 'automation/links/check-links.py', 'automation/check-ai-independence.py',
    'knowledge-base/global-instructions.md', 'CLAUDE.md', 'setup-guide.md', 'knowledge-base/glossary.md',
    'AGENTS.md', 'knowledge-base/index-catalog.md', 'automation/rename/rename.py', 'automation/rename/migrate-device.sh', 'automation/rename/README.md', 'automation/codex/AGENTS.template.md',
    'automation/portability/clean-install-test.sh', 'automation/portability/test-ai.sh',
}
BO_QUA = ('/.git/', '/node_modules/', '/archive/', '/memory/', 'changelog', 'content-log', '/projects/', '/research/',
          '/references/', '/maps/', '__pycache__', 'common-errors.md', 'evidence-log')
DUOI = ('.md', '.py', '.sh', '.mjs', '.js', '.jsx', '.json', '.swift')
SCRIPT = ('.py', '.sh', '.mjs', '.js', '.jsx', '.swift')
THU_MUC_AI = re.compile(r'(~|\$HOME|process\.env\.HOME[^\n]{0,20}|os\.path\.expanduser\(["\']~)[/"\', ]*\.(claude|codex)/')
THAY_THE = re.compile(r'\.agents/skills|\.codex/skills.*\.claude|\.claude.*\.codex|<repo|chỉ Claude|riêng Claude|cho Claude|Claude Code đọc|mọi AI')
MAY = re.compile(r'/Users/[a-z]+/|~/Documents/brain-david|\$HOME/Documents/brain-david')
# Luật 4: (mẫu chỉ một hệ điều hành, mẫu đường lùi hợp lệ trên cùng dòng)
HDH = [
    (r"sed -i ?''", None),                                         # chỉ BSD: dùng sed -i.bak (chạy cả hai)
    (r"sed -i ['\"]", None),                                       # chỉ GNU: dùng sed -i.bak
    (r"\bstat -f ", r"stat -c"), (r"\bstat -c ", r"stat -f"),
    (r"\bdate -[jv]\b|\bdate -v[+-]", r"date -d"), (r"\bdate -d ", r"date -[jv]"),
    (r"\breadlink -f\b", r"realpath|python3"), (r"\bgrep -P\b", None),
    (r"(^|[;&|(]\s*)timeout [0-9]", r"gtimeout|command -v timeout"),
    (r"\b(osascript|pbcopy|pbpaste|sips|afplay|mdls|launchctl|caffeinate|pmset|diskutil|tmutil|ditto|qlmanage|xdg-open)\b|\bdefaults (read|write)\b|\bopen -a\b",
     r"command -v|uname|Darwin|sys\.platform|platform\.system"),
]
CONG_CU = re.compile(r'\b(SendUserFile|AskUserQuestion|TaskCreate|TodoWrite|SendToProject|ToolSearch|EnterPlanMode|mcp__[A-Za-z_]+)')


def rieng_mac():
    p = os.path.join(R, 'automation/mac-only-list.txt')
    if not os.path.exists(p):
        return ()
    return tuple(l.strip() for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#'))


def main():
    rm = rieng_mac()
    bang = open(os.path.join(R, 'AGENTS.md'), encoding='utf-8').read()
    bang = bang.split('**Công cụ riêng của từng AI:**')[1].split('**Không chạy được lệnh**')[0] if '**Công cụ riêng của từng AI:**' in bang else ''
    loi, canh = [], []
    for goc, ds, fs in os.walk(R):
        ds[:] = [d for d in ds if d not in ('.git', 'node_modules', '__pycache__')]
        for f in fs:
            p = os.path.join(goc, f)
            rel = os.path.relpath(p, R)
            if not f.endswith(DUOI) or rel in RIENG_AI or any(b in '/' + rel for b in BO_QUA) or any(rel.startswith(x) for x in rm):
                continue
            try:
                dong = open(p, encoding='utf-8').read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            la_script = f.endswith(SCRIPT)
            for i, d in enumerate(dong, 1):
                if THU_MUC_AI.search(d) and not THAY_THE.search(d):
                    loi.append(f'{rel}:{i}: trỏ vào thư mục riêng của một AI → dùng đường dẫn tính từ repo · {d.strip()[:110]}')
                if la_script and MAY.search(d) and not d.lstrip().startswith(('#', '//')) and 'brain-david/skills/video-production/edit-video-by-style' not in d:
                    loi.append(f'{rel}:{i}: ghi cố định thư mục của một máy → tính repo từ vị trí script · {d.strip()[:110]}')
                if f.endswith('.md'):
                    for m in CONG_CU.finditer(d):
                        ten = 'mcp__' if m.group(1).startswith('mcp__') else m.group(1)
                        if ten not in bang:
                            loi.append(f'{rel}:{i}: công cụ riêng của Claude "{m.group(1)}" chưa có cách tương đương trong bảng của AGENTS.md')
    for goc, ds, fs in os.walk(R):                     # luật 4: mọi script dùng chung, kể cả bộ cài và script thử
        ds[:] = [d for d in ds if d not in ('.git', 'node_modules', '__pycache__')]
        for f in fs:
            rel = os.path.relpath(os.path.join(goc, f), R)
            if not f.endswith(('.sh', '.zsh', '.py', '.mjs', '.js')) or any(rel.startswith(x) for x in rm) or rel == 'automation/check-ai-independence.py':
                continue
            try:
                dong = open(os.path.join(goc, f), encoding='utf-8').read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for i, d in enumerate(dong, 1):
                if d.lstrip().startswith(('#', '//')):
                    continue
                ma = re.split(r'\s#\s|\s//\s', d)[0]                # bỏ chú thích cuối dòng
                for mau, lui in HDH:
                    m = re.search(mau, ma)
                    if m and not (lui and re.search(lui, ma)):
                        loi.append(f'{rel}:{i}: lệnh chỉ chạy trên một hệ điều hành ("{m.group(0).strip()}") mà không có đường lùi đúng loại trên cùng dòng → quy trình độc lập thiết bị và AI (mã A12) bước 1 · {d.strip()[:100]}')
                        break
    if loi:
        print(f'⛔ Độc lập AI: {len(loi)} chỗ chỉ chạy được trên một AI hoặc một máy:')
        print('\n'.join('  ' + x for x in loi[:60]))
        sys.exit(1)
    print('✓ Độc lập máy và AI: phần dùng chung không phụ thuộc thư mục riêng của một AI, một máy hay một hệ điều hành; mọi công cụ riêng của Claude đều có cách tương đương')


if __name__ == '__main__':
    main()
