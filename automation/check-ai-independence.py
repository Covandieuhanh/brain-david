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
Không kiểm: phần riêng Mac chính (automation/mac-only-list.txt), bộ cài và hook của từng AI (danh sách RIENG_AI), sổ, nhật ký,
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
}
BO_QUA = ('/.git/', '/node_modules/', '/archive/', '/memory/', 'changelog', 'content-log', '/projects/', '/research/',
          '/references/', '/hermes/', '/maps/', '/mac-only/', '__pycache__', 'common-errors.md', 'evidence-log')
DUOI = ('.md', '.py', '.sh', '.mjs', '.js', '.jsx', '.json', '.swift')
SCRIPT = ('.py', '.sh', '.mjs', '.js', '.jsx', '.swift')
THU_MUC_AI = re.compile(r'(~|\$HOME|process\.env\.HOME[^\n]{0,20}|os\.path\.expanduser\(["\']~)[/"\', ]*\.(claude|codex)/')
THAY_THE = re.compile(r'\.agents/skills|\.codex/skills.*\.claude|\.claude.*\.codex|<repo|chỉ Claude|riêng Claude|cho Claude|Claude Code đọc|mọi AI')
MAY = re.compile(r'/Users/[a-z]+/|~/Documents/brain-david|\$HOME/Documents/brain-david')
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
        ds[:] = [d for d in ds if d not in ('.git', 'node_modules', '__pycache__', '.git-mac')]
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
    if loi:
        print(f'⛔ Độc lập AI: {len(loi)} chỗ chỉ chạy được trên một AI hoặc một máy:')
        print('\n'.join('  ' + x for x in loi[:60]))
        sys.exit(1)
    print('✓ Độc lập AI: phần dùng chung không phụ thuộc thư mục riêng của một AI hay một máy; mọi công cụ riêng của Claude đều có cách tương đương')


if __name__ == '__main__':
    main()
