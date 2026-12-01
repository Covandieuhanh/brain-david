#!/usr/bin/env python3
"""CÀI BỘ NÃO CHO CODEX (quy trình phiếu việc, mã A10): python3 -I automation/codex/install-codex.py
Chạy lại nhiều lần không trùng. Làm ba việc, để Codex đi cùng quy trình như Claude:
  1. Liên kết MỌI skill dùng chung của repo vào ~/.agents/skills/<tên skill> (Codex tự nhận skill theo mô tả). Bí danh cũ
     (video-style-edit, podcast-style-edit) chuyển vào thư mục sao lưu để không có hai bản cùng một skill.
  2. Ghi ~/.codex/AGENTS.md từ automation/codex/AGENTS.template.md (thay {REPO} bằng đường dẫn repo trên máy này; bản cũ sao lưu).
  3. Gộp hook vào ~/.codex/hooks.json: SessionStart (session-start-load.py: commit bộ não) và UserPromptSubmit (ticket-reminder.py: luật
     phiếu việc, phiếu đang mở). Codex hỏi tin cậy hook mới một lần: mở /hooks trong Codex và chọn Trust.
"""
import json, os, shutil, sys, time
if os.environ.get('BRAIN_TEST_SANDBOX') == '1':   # lượt thử AI (automation/portability/test-ai.sh): không can thiệp vào cấu hình máy thật
    print('Bỏ qua: đang trong lượt thử AI (BRAIN_TEST_SANDBOX=1), không cài vào máy thật.'); sys.exit(0)
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HOME = Path.home()
SKILLS_DIRECTORY = HOME / '.agents/skills'
CODEX_DIRECTORY = HOME / '.codex'
BACKUP_DIRECTORY = CODEX_DIRECTORY / 'backups' / f'install-codex-{time.strftime("%Y%m%d-%H%M%S")}'
PYTHON = 'python3'   # tên lệnh, không ghi đường dẫn có số phiên bản (nâng cấp Python không làm gãy hook)


def back_up(path):
    BACKUP_DIRECTORY.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(BACKUP_DIRECTORY / path.name))
    print(f'  sao lưu {path} → {BACKUP_DIRECTORY / path.name}')


# 1. skill
mac_only = set()
mac_only_list = REPO / 'automation/mac-only-list.txt'
if mac_only_list.exists():
    mac_only = {line.strip().rstrip('/') for line in mac_only_list.read_text(encoding='utf-8').splitlines() if line.strip() and not line.startswith('#')}
SKILLS_DIRECTORY.mkdir(parents=True, exist_ok=True)
used_names = set()
for skill_file in sorted(REPO.glob('skills/**/SKILL.md')):
    skill_directory = skill_file.parent
    relative = str(skill_directory.relative_to(REPO))
    if any(relative == prefix or relative.startswith(prefix + '/') for prefix in mac_only):
        continue
    name = skill_directory.name
    used_names.add(name)
    target = SKILLS_DIRECTORY / name
    if target.is_symlink() and Path(os.readlink(target)).resolve() == skill_directory.resolve():
        continue
    if target.exists() or target.is_symlink():
        back_up(target)
    target.symlink_to(skill_directory)
    print(f'  skill {name} → {skill_directory}')
for path in SKILLS_DIRECTORY.iterdir():   # bí danh cũ trỏ vào repo dưới tên khác: bỏ để không trùng skill
    if path.is_symlink() and path.name not in used_names and str(REPO) in str(Path(os.readlink(path)).resolve()):
        back_up(path)

# 2. AGENTS.md toàn cục
import re
template = (REPO / 'automation/codex/AGENTS.template.md').read_text(encoding='utf-8')
template = re.sub(r'\A---\n.*?\n---\n+', '', template, flags=re.S).replace('{REPO}', str(REPO))   # bỏ phần mô tả đầu file
agents_file = CODEX_DIRECTORY / 'AGENTS.md'
CODEX_DIRECTORY.mkdir(exist_ok=True)
if not agents_file.exists() or agents_file.read_text(encoding='utf-8') != template:
    if agents_file.exists():
        BACKUP_DIRECTORY.mkdir(parents=True, exist_ok=True); shutil.copy2(agents_file, BACKUP_DIRECTORY / 'AGENTS.md')
    agents_file.write_text(template, encoding='utf-8')
    print(f'  ghi {agents_file}')

# 3. hook
hooks_file = CODEX_DIRECTORY / 'hooks.json'
configuration = json.loads(hooks_file.read_text(encoding='utf-8')) if hooks_file.exists() else {}
hooks = configuration.setdefault('hooks', {})
wanted_hooks = {
    'SessionStart': (f'{PYTHON} -I {REPO}/automation/codex/session-start-load.py', ('session-start-load.py', 'david-brain-session-start.py')),
    'UserPromptSubmit': (f'{PYTHON} -I {REPO}/automation/work-ticket/ticket-reminder.py', ('ticket-reminder.py',)),
}
sys.path.insert(0, str(Path(REPO) / 'automation'))   # hook trỏ vào tệp không còn trong repo thì bỏ trước khi ghi hook mới
from stale_hooks import remove_broken_hooks
remove_broken_hooks(hooks, REPO)
for event, (command, markers) in wanted_hooks.items():
    groups = hooks.setdefault(event, [])
    existing = [hook for group in groups for hook in group.get('hooks', []) if any(marker in hook.get('command', '') for marker in markers)]
    for hook in existing:
        hook['command'] = command
    if not existing:
        groups.append({'hooks': [{'type': 'command', 'command': command, 'timeout': 10}]})
    print(f'  hook {event}: {command}')
if hooks_file.exists():
    BACKUP_DIRECTORY.mkdir(parents=True, exist_ok=True); shutil.copy2(hooks_file, BACKUP_DIRECTORY / 'hooks.json')
hooks_file.write_text(json.dumps(configuration, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
# Nhật ký phiên Codex: chưa có thì cài (đã có thì giữ nguyên lệnh, kể cả kho nhật ký David đã chọn)
if not any('/work-log/record.py' in hook.get('command', '') and 'codex' in hook.get('command', '')
           for groups in hooks.values() for group in groups for hook in group.get('hooks', [])):
    import subprocess
    subprocess.run([sys.executable, '-I', str(REPO / 'automation' / 'work-log' / 'install.py'), 'codex'], check=False)
print('Xong. Mở phiên Codex mới; lần đầu vào /hooks chọn Trust cho hook mới.')
