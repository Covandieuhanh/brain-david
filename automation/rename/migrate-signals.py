#!/usr/bin/env python3
"""Chuyển khoá tiếng Việt cũ trong sổ tín hiệu tự học sang khoá tiếng Anh mới (đổi tên trong automation/continuous-learning).
Dùng: python3 -I migrate-signals.py [--dry-run] [đường dẫn sổ, mặc định ~/.claude/continuous-learning/signals.jsonl]
--dry-run chỉ đếm dòng sẽ đổi, không ghi. Khi ghi thật, bản cũ được giữ lại cạnh sổ với đuôi .before-rename."""
import json, os, shutil, sys

KEY_RENAMES = {'luc': 'time', 'phien': 'session', 'tieu_de': 'title', 'luot_david': 'david_turns',  # keep-old-name
               'loi_cong_cu': 'tool_errors', 'loi_theo_cong_cu': 'tool_errors_by_name', 'david_sua': 'david_corrections'}  # keep-old-name
dry_run = '--dry-run' in sys.argv
arguments = [argument for argument in sys.argv[1:] if not argument.startswith('--')]
signals_path = arguments[0] if arguments else os.path.expanduser('~/.claude/continuous-learning/signals.jsonl')
output_lines, changed_count = [], 0
for line in open(signals_path, encoding='utf-8'):
    try:
        record = json.loads(line)
    except Exception:
        output_lines.append(line.rstrip('\n')); continue
    renamed = {KEY_RENAMES.get(key, key): value for key, value in record.items()}
    changed_count += renamed.keys() != record.keys()
    output_lines.append(json.dumps(renamed, ensure_ascii=False))
print(f'{signals_path}: {len(output_lines)} dòng, {changed_count} dòng có khoá cũ' + (' (chạy thử, chưa ghi)' if dry_run else ''))
if not dry_run and changed_count:
    shutil.copy2(signals_path, signals_path + '.before-rename')
    open(signals_path, 'w', encoding='utf-8').write('\n'.join(output_lines) + '\n')
