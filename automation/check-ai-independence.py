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
Không kiểm: phần chỉ chạy trên Mac chính (automation/mac-only-list.txt), bộ cài và hook của từng AI (danh sách AI_SPECIFIC_FILES), sổ, nhật ký,
lưu trữ. Dòng có chữ "chỉ Claude" hoặc "riêng Claude" là lời giải thích có chủ đích, không tính.
"""
import os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
AI_SPECIFIC_FILES = {   # bộ cài, hook, cấu hình của từng AI: được phép nói tới thư mục của AI đó
    'automation/install-brain.sh', 'automation/install-hooks.py', 'automation/load-brain.sh', 'automation/sync.sh',
    'automation/sync-hook.sh', 'automation/codex/install-codex.py', 'automation/continuous-learning/record-signals.py',
    'automation/continuous-learning/other-ai-signals.py', 'automation/continuous-learning/count-skills.py', 'automation/continuous-learning/promotion.py',
    'automation/continuous-learning/propose-reductions.py', 'automation/links/check-links.py', 'automation/check-ai-independence.py',
    'knowledge-base/global-instructions.md', 'CLAUDE.md', 'setup-guide.md', 'knowledge-base/glossary.md',
    'AGENTS.md', 'knowledge-base/index-catalog.md', 'automation/rename/rename.py', 'automation/rename/migrate-device.sh', 'automation/rename/migrate-signals.py', 'automation/rename/README.md', 'automation/codex/AGENTS.template.md',
    'automation/portability/clean-install-test.sh', 'automation/portability/test-ai.sh',
}
SKIPPED_PATHS = ('/.git/', '/node_modules/', '/archive/', '/memory/', 'changelog', 'content-log', '/projects/', '/research/',
          '/references/', '/maps/', '__pycache__', 'common-errors.md', 'evidence-log')
EXTENSIONS = ('.md', '.py', '.sh', '.mjs', '.js', '.jsx', '.json', '.swift')
SCRIPT_EXTENSIONS = ('.py', '.sh', '.mjs', '.js', '.jsx', '.swift')
AI_DIRECTORY = re.compile(r'(~|\$HOME|process\.env\.HOME[^\n]{0,20}|os\.path\.expanduser\(["\']~)[/"\', ]*\.(claude|codex)/')
ALTERNATIVE = re.compile(r'\.agents/skills|\.codex/skills.*\.claude|\.claude.*\.codex|<repo|chỉ Claude|riêng Claude|cho Claude|Claude Code đọc|mọi AI')
MACHINE_PATH = re.compile(r'/Users/[a-z]+/|~/Documents/brain-david|\$HOME/Documents/brain-david')
# Luật 4: (mẫu chỉ một hệ điều hành, mẫu đường lùi hợp lệ trên cùng dòng)
OPERATING_SYSTEM_PATTERNS = [
    (r"sed -i ?''", None),                                         # chỉ BSD: dùng sed -i.backup (chạy cả hai)
    (r"sed -i ['\"]", None),                                       # chỉ GNU: dùng sed -i.backup
    (r"\bstat -f ", r"stat -c"), (r"\bstat -c ", r"stat -f"),
    (r"\bdate -[jv]\b|\bdate -v[+-]", r"date -d"), (r"\bdate -d ", r"date -[jv]"),
    (r"\breadlink -f\b", r"realpath|python3"), (r"\bgrep -P\b", None),
    (r"(^|[;&|(]\s*)timeout [0-9]", r"gtimeout|command -v timeout"),
    (r"\b(osascript|pbcopy|pbpaste|sips|afplay|mdls|launchctl|caffeinate|pmset|diskutil|tmutil|ditto|qlmanage|xdg-open)\b|\bdefaults (read|write)\b|\bopen -a\b",
     r"command -v|uname|Darwin|sys\.platform|platform\.system"),
]
CLAUDE_TOOLS = re.compile(r'\b(SendUserFile|AskUserQuestion|TaskCreate|TodoWrite|SendToProject|ToolSearch|EnterPlanMode|mcp__[A-Za-z_]+)')


def mac_only_paths():
    path = os.path.join(REPO, 'automation/mac-only-list.txt')
    if not os.path.exists(path):
        return ()
    return tuple(line.strip() for line in open(path, encoding='utf-8') if line.strip() and not line.startswith('#'))


def main():
    mac_only = mac_only_paths()
    tool_table = open(os.path.join(REPO, 'AGENTS.md'), encoding='utf-8').read()
    tool_table = tool_table.split('**Công cụ riêng của từng AI:**')[1].split('**Không chạy được lệnh**')[0] if '**Công cụ riêng của từng AI:**' in tool_table else ''
    errors, warnings = [], []
    for directory, subdirectories, file_names in os.walk(REPO):
        subdirectories[:] = [name for name in subdirectories if name not in ('.git', 'node_modules', '__pycache__')]
        for file_name in file_names:
            path = os.path.join(directory, file_name)
            relative = os.path.relpath(path, REPO)
            if not file_name.endswith(EXTENSIONS) or relative in AI_SPECIFIC_FILES or any(skipped in '/' + relative for skipped in SKIPPED_PATHS) or any(relative.startswith(prefix) for prefix in mac_only):
                continue
            try:
                lines = open(path, encoding='utf-8').read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            is_script = file_name.endswith(SCRIPT_EXTENSIONS)
            for i, line in enumerate(lines, 1):
                if AI_DIRECTORY.search(line) and not ALTERNATIVE.search(line):
                    errors.append(f'{relative}:{i}: trỏ vào thư mục riêng của một AI → dùng đường dẫn tính từ repo · {line.strip()[:110]}')
                if is_script and MACHINE_PATH.search(line) and not line.lstrip().startswith(('#', '//')) and 'brain-david/skills/video-production/edit-video-by-style' not in line:
                    errors.append(f'{relative}:{i}: ghi cố định thư mục của một máy → tính repo từ vị trí script · {line.strip()[:110]}')
                if file_name.endswith('.md'):
                    for match in CLAUDE_TOOLS.finditer(line):
                        tool_name = 'mcp__' if match.group(1).startswith('mcp__') else match.group(1)
                        if tool_name not in tool_table:
                            errors.append(f'{relative}:{i}: công cụ riêng của Claude "{match.group(1)}" chưa có cách tương đương trong bảng của AGENTS.md')
    for directory, subdirectories, file_names in os.walk(REPO):                     # luật 4: mọi script dùng chung, kể cả bộ cài và script thử
        subdirectories[:] = [name for name in subdirectories if name not in ('.git', 'node_modules', '__pycache__')]
        for file_name in file_names:
            relative = os.path.relpath(os.path.join(directory, file_name), REPO)
            if not file_name.endswith(('.sh', '.zsh', '.py', '.mjs', '.js')) or any(relative.startswith(prefix) for prefix in mac_only) or relative == 'automation/check-ai-independence.py':
                continue
            try:
                lines = open(os.path.join(directory, file_name), encoding='utf-8').read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for i, line in enumerate(lines, 1):
                if line.lstrip().startswith(('#', '//')):
                    continue
                code = re.split(r'\s#\s|\s//\s', line)[0]                # bỏ chú thích cuối dòng
                for pattern, fallback in OPERATING_SYSTEM_PATTERNS:
                    match = re.search(pattern, code)
                    if match and not (fallback and re.search(fallback, code)):
                        errors.append(f'{relative}:{i}: lệnh chỉ chạy trên một hệ điều hành ("{match.group(0).strip()}") mà không có đường lùi đúng loại trên cùng dòng → quy trình độc lập thiết bị và AI (mã A12) bước 1 · {line.strip()[:100]}')
                        break
    if errors:
        print(f'⛔ Độc lập AI: {len(errors)} chỗ chỉ chạy được trên một AI hoặc một máy:')
        print('\n'.join('  ' + error for error in errors[:60]))
        sys.exit(1)
    print('✓ Độc lập máy và AI: phần dùng chung không phụ thuộc thư mục riêng của một AI, một máy hay một hệ điều hành; mọi công cụ riêng của Claude đều có cách tương đương')


if __name__ == '__main__':
    main()
