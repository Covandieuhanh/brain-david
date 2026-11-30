#!/usr/bin/env python3
"""TÍN HIỆU TỰ HỌC TỪ AI KHÁC (không gọi AI, không tốn token): other-ai-signals.py [--all]
Bộ não phải học được từ mọi AI David dùng, không chỉ Claude: lời David sửa trong phiên Codex trước đây không bao giờ quay về
bộ não. Script đọc phiên Codex (~/.codex/sessions/**/*.jsonl, hoặc thư mục ở biến CODEX_SESSIONS) chưa đọc, rồi ghi tín hiệu
CÙNG ĐỊNH DẠNG với record-signals.py (thêm khoá "ai") vào ~/.claude/continuous-learning/signals.jsonl để vòng nhìn lại tuần gom chung.
AI khác chưa có trình đọc riêng: xuất lịch sử trò chuyện rồi nhập bằng automation/work-log/ (quy trình phiếu việc, mã A10, README phiếu việc).
Đã đọc phiên nào ghi ở ~/.claude/continuous-learning/other-ai-read.txt; --all đọc lại từ đầu."""
import glob, importlib.util, json, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('record_signals', os.path.join(HERE, 'record-signals.py'))
record_signals = importlib.util.module_from_spec(spec); spec.loader.exec_module(record_signals)   # dùng chung mẫu nhận lời sửa và nơi ghi
READ_LIST_FILE = os.path.join(os.path.dirname(record_signals.SIGNALS_FILE), 'other-ai-read.txt')
SESSIONS_DIRECTORY = os.environ.get('CODEX_SESSIONS', os.path.expanduser('~/.codex/sessions'))


def read_codex_session(f):
    turns, corrections, errors, skill, cwd = 0, [], 0, {}, ''
    for line in open(f, encoding='utf-8', errors='ignore'):
        try:
            record = json.loads(line)
        except Exception:
            continue
        payload = record.get('payload') or {}
        if record.get('type') == 'session_meta':
            cwd = payload.get('cwd', '')
        if record.get('type') == 'response_item' and payload.get('type') == 'message' and payload.get('role') == 'user':
            text = ' '.join(part.get('text', '') for part in payload.get('content') or [] if isinstance(part, dict)).strip()
            if not text or text.startswith(('<', '#', 'The following is the Codex agent history')) or 'AGENTS.md' in text[:80] or len(text) > 2000:
                continue   # bỏ lời hệ thống và lời của bộ duyệt tự động
            turns += 1
            if record_signals.CORRECTION_PATTERN.search(text):
                corrections.append(text[:300])
        if record.get('type') == 'response_item' and payload.get('type') in ('function_call', 'custom_tool_call'):
            for skill_name in record_signals.SKILL_PATH_PATTERN.findall(str(payload.get('arguments') or payload.get('input') or '')):
                if any(os.path.exists(os.path.join(record_signals.REPO, 'skills', *parts, 'SKILL.md')) for parts in ((skill_name,), ('video-production', skill_name))):
                    skill[skill_name] = 1
        if record.get('type') == 'response_item' and payload.get('type') in ('function_call_output', 'custom_tool_call_output'):
            if re.search(r'"exit_code":\s*[1-9]|Process exited with code [1-9]', str(payload.get('output', ''))[:400]):
                errors += 1
    return turns, corrections, errors, skill, cwd


def main():
    already_read = set() if '--all' in sys.argv or not os.path.exists(READ_LIST_FILE) else set(open(READ_LIST_FILE, encoding='utf-8').read().split())
    new_count = 0
    os.makedirs(os.path.dirname(record_signals.SIGNALS_FILE), exist_ok=True)
    for f in sorted(glob.glob(os.path.join(SESSIONS_DIRECTORY, '**/*.jsonl'), recursive=True)):
        name = os.path.basename(f)
        if name in already_read or time.time() - os.path.getmtime(f) < 600:   # phiên còn đang mở (sửa trong 10 phút) thì để lần sau
            continue
        turns, corrections, errors, skill, cwd = read_codex_session(f)
        already_read.add(name)
        if turns == 0:
            continue
        with open(record_signals.SIGNALS_FILE, 'a', encoding='utf-8') as output:
            output.write(json.dumps({'time': time.strftime('%Y-%m-%d %H:%M', time.localtime(os.path.getmtime(f))), 'ai': 'codex',
                                'session': name[:-6], 'title': '', 'cwd': cwd, 'david_turns': turns, 'skill': skill,
                                'tool_errors': errors, 'tool_errors_by_name': {}, 'david_corrections': corrections[-15:]}, ensure_ascii=False) + '\n')
        new_count += 1
    open(READ_LIST_FILE, 'w', encoding='utf-8').write('\n'.join(sorted(already_read)) + '\n')
    print(f'tín hiệu từ AI khác: {new_count} phiên Codex mới → {record_signals.SIGNALS_FILE}')


if __name__ == '__main__':
    main()
