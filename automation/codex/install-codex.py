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
if os.environ.get('BRAIN_TEST_SANDBOX') == '1':   # lượt thử AI (automation/portability/test-ai.sh): không đụng cấu hình máy thật
    print('Bỏ qua: đang trong lượt thử AI (BRAIN_TEST_SANDBOX=1), không cài vào máy thật.'); sys.exit(0)
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HOME = Path.home()
SK = HOME / '.agents/skills'
CX = HOME / '.codex'
SAO = CX / 'backups' / f'install-codex-{time.strftime("%Y%m%d-%H%M%S")}'
PY = 'python3'   # tên lệnh, không ghi đường dẫn có số phiên bản (nâng cấp Python không làm gãy hook)


def sao_luu(p):
    SAO.mkdir(parents=True, exist_ok=True)
    shutil.move(str(p), str(SAO / p.name))
    print(f'  sao lưu {p} → {SAO / p.name}')


# 1. skill
rieng = set()
pr = REPO / 'automation/mac-only-list.txt'
if pr.exists():
    rieng = {l.strip().rstrip('/') for l in pr.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')}
SK.mkdir(parents=True, exist_ok=True)
ten_dung = set()
for f in sorted(REPO.glob('skills/**/SKILL.md')):
    d = f.parent
    rel = str(d.relative_to(REPO))
    if any(rel == r or rel.startswith(r + '/') for r in rieng):
        continue
    ten = d.name
    ten_dung.add(ten)
    dich = SK / ten
    if dich.is_symlink() and Path(os.readlink(dich)).resolve() == d.resolve():
        continue
    if dich.exists() or dich.is_symlink():
        sao_luu(dich)
    dich.symlink_to(d)
    print(f'  skill {ten} → {d}')
for p in SK.iterdir():   # bí danh cũ trỏ vào repo dưới tên khác: bỏ để không trùng skill
    if p.is_symlink() and p.name not in ten_dung and str(REPO) in str(Path(os.readlink(p)).resolve()):
        sao_luu(p)

# 2. AGENTS.md toàn cục
import re
mau = (REPO / 'automation/codex/AGENTS.template.md').read_text(encoding='utf-8')
mau = re.sub(r'\A---\n.*?\n---\n+', '', mau, flags=re.S).replace('{REPO}', str(REPO))   # bỏ phần mô tả đầu file
ag = CX / 'AGENTS.md'
CX.mkdir(exist_ok=True)
if not ag.exists() or ag.read_text(encoding='utf-8') != mau:
    if ag.exists():
        SAO.mkdir(parents=True, exist_ok=True); shutil.copy2(ag, SAO / 'AGENTS.md')
    ag.write_text(mau, encoding='utf-8')
    print(f'  ghi {ag}')

# 3. hook
hf = CX / 'hooks.json'
cfg = json.loads(hf.read_text(encoding='utf-8')) if hf.exists() else {}
hooks = cfg.setdefault('hooks', {})
can = {
    'SessionStart': (f'{PY} -I {REPO}/automation/codex/session-start-load.py', ('session-start-load.py', 'david-brain-session-start.py')),
    'UserPromptSubmit': (f'{PY} -I {REPO}/automation/work-ticket/ticket-reminder.py', ('ticket-reminder.py',)),
}
sys.path.insert(0, str(Path(REPO) / 'automation'))   # hook trỏ vào tệp không còn trong repo thì bỏ trước khi ghi hook mới
from stale_hooks import bo_hook_gay
bo_hook_gay(hooks, REPO)
for su_kien, (cmd, dau) in can.items():
    ds = hooks.setdefault(su_kien, [])
    co = [h for g in ds for h in g.get('hooks', []) if any(x in h.get('command', '') for x in dau)]
    for h in co:
        h['command'] = cmd
    if not co:
        ds.append({'hooks': [{'type': 'command', 'command': cmd, 'timeout': 10}]})
    print(f'  hook {su_kien}: {cmd}')
if hf.exists():
    SAO.mkdir(parents=True, exist_ok=True); shutil.copy2(hf, SAO / 'hooks.json')
hf.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
# Nhật ký phiên Codex: chưa có thì cài (đã có thì giữ nguyên lệnh, kể cả kho nhật ký David đã chọn)
if not any('/work-log/record.py' in h.get('command', '') and 'codex' in h.get('command', '')
           for ds in hooks.values() for g in ds for h in g.get('hooks', [])):
    import subprocess
    subprocess.run([sys.executable, '-I', str(REPO / 'automation' / 'work-log' / 'install.py'), 'codex'], check=False)
print('Xong. Mở phiên Codex mới; lần đầu vào /hooks chọn Trust cho hook mới.')
