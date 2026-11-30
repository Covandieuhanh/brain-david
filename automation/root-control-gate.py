#!/usr/bin/env python3
"""Cổng kiểm soát gốc (knowledge-base/knowledge-axis.md mục 7). Chạy trong sync.sh --push; tay: python3 -I automation/root-control-gate.py
File tầng 0 (knowledge-base/layers.json) có thay đổi chưa đẩy mà knowledge-base/root-evidence-log.md không có dòng ghi (trong 7 ngày,
đúng tên file, loại "nâng cấp" hoặc "đổi gốc"; đổi gốc phải có trạng thái "chốt") → trả mã 1, không đẩy."""
import os, re, json, subprocess, sys, datetime, fnmatch
REPO = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
layers = json.load(open(os.path.join(REPO, 'knowledge-base/layers.json'), encoding='utf-8'))
def layer_of(path):
    for pattern, layer in layers['rules']:
        if fnmatch.fnmatch(path, pattern.replace('**', '*')): return layer
    return 2
def git(*arguments):
    return subprocess.run(['git', '-C', REPO, *arguments], capture_output=True, text=True).stdout.split()
changed = set(git('diff', '--name-only', 'HEAD')) | set(git('diff', '--name-only', '--cached')) | set(git('log', '--name-only', '--format=', 'origin/main..HEAD'))
root_files = sorted(path for path in changed if layer_of(path) == 0)
if not root_files: sys.exit(0)
evidence_log = open(os.path.join(REPO, 'knowledge-base/root-evidence-log.md'), encoding='utf-8').read()
today = datetime.date.today(); errors = []
for path in root_files:
    has_entry = False
    for line in evidence_log.splitlines():
        if not line.startswith('| 20') or path not in line: continue
        try: day = datetime.date.fromisoformat(line.split('|')[1].strip())
        except ValueError: continue
        if (today - day).days > 7: continue
        if 'đổi gốc' in line and 'chốt' not in line: continue
        if 'nâng cấp' in line or 'đổi gốc' in line: has_entry = True; break
    if not has_entry: errors.append(path)
if errors:
    print('⛔ File gốc (tầng 0 (trục)) thay đổi mà sổ dẫn chứng chưa ghi:', *errors, sep='\n  - ')
    print('Ghi một dòng vào knowledge-base/root-evidence-log.md (ngày hôm nay, tên file, "nâng cấp" hoặc "đổi gốc" đã chốt, lời David) rồi đẩy lại.')
    sys.exit(1)
print('✓ Cổng kiểm soát gốc: ' + ', '.join(root_files) + ' có dòng sổ dẫn chứng.')
