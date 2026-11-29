#!/usr/bin/env python3
"""TÍN HIỆU TỰ HỌC TỪ AI KHÁC (không gọi AI, không tốn token): other-ai-signals.py [--all]
Bộ não phải học được từ mọi AI David dùng, không chỉ Claude: lời David sửa trong phiên Codex trước đây không bao giờ quay về
bộ não. Script đọc phiên Codex (~/.codex/sessions/**/*.jsonl, hoặc thư mục ở biến CODEX_SESSIONS) chưa đọc, rồi ghi tín hiệu
CÙNG ĐỊNH DẠNG với record-signals.py (thêm khoá "ai") vào ~/.claude/continuous-learning/signals.jsonl để vòng nhìn lại tuần gom chung.
AI khác chưa có trình đọc riêng: xuất lịch sử trò chuyện rồi nhập bằng automation/work-log/ (quy trình phiếu việc, mã A10, README phiếu việc).
Đã đọc phiên nào ghi ở ~/.claude/continuous-learning/other-ai-read.txt; --all đọc lại từ đầu."""
import glob, importlib.util, json, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('gth', os.path.join(HERE, 'record-signals.py'))
gth = importlib.util.module_from_spec(spec); spec.loader.exec_module(gth)   # dùng chung mẫu nhận lời sửa và nơi ghi
DA = os.path.join(os.path.dirname(gth.RA), 'other-ai-read.txt')
NGUON = os.environ.get('CODEX_SESSIONS', os.path.expanduser('~/.codex/sessions'))


def doc_codex(f):
    luot, sua, loi, skill, cwd = 0, [], 0, {}, ''
    for l in open(f, encoding='utf-8', errors='ignore'):
        try:
            d = json.loads(l)
        except Exception:
            continue
        p = d.get('payload') or {}
        if d.get('type') == 'session_meta':
            cwd = p.get('cwd', '')
        if d.get('type') == 'response_item' and p.get('type') == 'message' and p.get('role') == 'user':
            s = ' '.join(c.get('text', '') for c in p.get('content') or [] if isinstance(c, dict)).strip()
            if not s or s.startswith(('<', '#', 'The following is the Codex agent history')) or 'AGENTS.md' in s[:80] or len(s) > 2000:
                continue   # bỏ lời hệ thống và lời của bộ duyệt tự động
            luot += 1
            if gth.SUA.search(s):
                sua.append(s[:300])
        if d.get('type') == 'response_item' and p.get('type') in ('function_call', 'custom_tool_call'):
            for k in gth.DUONG.findall(str(p.get('arguments') or p.get('input') or '')):
                if any(os.path.exists(os.path.join(gth.REPO, 'skills', *x, 'SKILL.md')) for x in ((k,), ('video-production', k))):
                    skill[k] = 1
        if d.get('type') == 'response_item' and p.get('type') in ('function_call_output', 'custom_tool_call_output'):
            if re.search(r'"exit_code":\s*[1-9]|Process exited with code [1-9]', str(p.get('output', ''))[:400]):
                loi += 1
    return luot, sua, loi, skill, cwd


def main():
    da = set() if '--all' in sys.argv or not os.path.exists(DA) else set(open(DA, encoding='utf-8').read().split())
    moi = 0
    os.makedirs(os.path.dirname(gth.RA), exist_ok=True)
    for f in sorted(glob.glob(os.path.join(NGUON, '**/*.jsonl'), recursive=True)):
        ten = os.path.basename(f)
        if ten in da or time.time() - os.path.getmtime(f) < 600:   # phiên còn đang mở (sửa trong 10 phút) thì để lần sau
            continue
        luot, sua, loi, skill, cwd = doc_codex(f)
        da.add(ten)
        if luot == 0:
            continue
        with open(gth.RA, 'a', encoding='utf-8') as x:
            x.write(json.dumps({'luc': time.strftime('%Y-%m-%d %H:%M', time.localtime(os.path.getmtime(f))), 'ai': 'codex',
                                'phien': ten[:-6], 'tieu_de': '', 'cwd': cwd, 'luot_david': luot, 'skill': skill,
                                'loi_cong_cu': loi, 'loi_theo_cong_cu': {}, 'david_sua': sua[-15:]}, ensure_ascii=False) + '\n')
        moi += 1
    open(DA, 'w', encoding='utf-8').write('\n'.join(sorted(da)) + '\n')
    print(f'tín hiệu từ AI khác: {moi} phiên Codex mới → {gth.RA}')


if __name__ == '__main__':
    main()
