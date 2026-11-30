#!/usr/bin/env python3
"""Chuyển khoá tiếng Việt cũ trong tệp mốc của máy gom (~/Documents/2-personal/notebook-bot/data-store/.milestone.json)
sang khoá tiếng Anh mới của automation/data-collection/collect.py.
Dùng: python3 -I migrate-collection-milestone.py [--dry-run] [đường dẫn tệp mốc]
--dry-run chỉ in khoá sẽ đổi, không ghi. Khi ghi thật, bản cũ được giữ cạnh tệp với đuôi .before-rename."""
import json, os, shutil, sys

KEY_RENAMES = {'f': 'file_versions', 'jsonl': 'session_offsets', 'bam_loi': 'transcript_hashes', 'luc': 'time'}  # keep-old-name
dry_run = '--dry-run' in sys.argv
arguments = [argument for argument in sys.argv[1:] if not argument.startswith('--')]
milestone_path = arguments[0] if arguments else os.path.expanduser('~/Documents/2-personal/notebook-bot/data-store/.milestone.json')
milestone = json.load(open(milestone_path, encoding='utf-8'))
renamed = {KEY_RENAMES.get(key, key): value for key, value in milestone.items()}
changes = [f'{key} → {KEY_RENAMES[key]}' for key in milestone if key in KEY_RENAMES]
print(f'{milestone_path}: ' + (', '.join(changes) if changes else 'không còn khoá cũ') + (' (chạy thử, chưa ghi)' if dry_run else ''))
if not dry_run and changes:
    shutil.copy2(milestone_path, milestone_path + '.before-rename')
    json.dump(renamed, open(milestone_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
