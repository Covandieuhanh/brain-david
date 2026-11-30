#!/usr/bin/env python3
"""PHIẾU VIỆC: buộc mọi AI (Claude, Codex, AI khác) đi đủ từng bước của một quy trình trong cây quy trình, theo đúng thứ tự,
có bằng chứng, và chặn giao kết quả khi còn bước thiếu (quy trình phiếu việc, mã A10, process-tree.md).

Cách dùng (<P> là thư mục dự án, hoặc thư mục bất kỳ cho việc không có dự án):
  work-ticket.py open <mã quy trình> <P> [--fresh]        mở phiếu theo danh sách bước của quy trình (automation/work-ticket/leaves/<mã quy trình>.json);
                                           --fresh: bỏ phiếu cũ, làm lại từ đầu
  work-ticket.py next <P>                   in bước kế tiếp: làm gì, đọc file nào, lệnh nào, bằng chứng nào
  work-ticket.py done <P> <bước> [--seen "đã xem gì, thấy gì"] [--note "nội dung"]
                                           đánh dấu một bước đã làm: kiểm thứ tự, bằng chứng, lệnh kiểm; bước cần mắt xem
                                           phải có --seen, bước cần ghi phải có --note
  work-ticket.py skip <P> <bước> --reason "…"  bỏ một bước được phép bỏ (quy trình ghi "skippable_when"), phải có lý do
  work-ticket.py check <P>                   kiểm cả phiếu: bước thiếu, bằng chứng đổi sau khi đánh dấu (bước đó và các bước
                                           phụ thuộc hết hiệu lực), lệnh kiểm cuối; đạt thì ghi dấu vân tay đầu ra vào sổ đạt
  work-ticket.py status <P>             bảng trạng thái từng bước
  work-ticket.py delivery-check <thư mục giao>   cổng giao: mọi video trong thư mục giao phải là đầu ra của một phiếu đã đạt
  work-ticket.py open-list                    phiếu mở trong 3 ngày qua chưa đạt (hook đầu lượt dùng để nhắc)

Mã thoát: 0 đạt · 1 chưa đạt (in lý do và cách sửa) · 2 sai cách dùng.
Máy chỉ bảo đảm ĐỦ BƯỚC và ĐỦ BẰNG CHỨNG. Phần đẹp, đúng ý vẫn cần mắt xem: bước "visual_review" ghi riêng điều đã xem.
Chỉ dùng thư viện chuẩn của Python để chạy được trên mọi thiết bị.
"""
import glob, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DEFAULT_LEAVES_DIRECTORY = Path(__file__).resolve().parent / 'leaves'
# Thư mục quy trình khác chỉ dùng cho bài kiểm (WORK_TICKET_TEST=1); đầu ra kiểm bằng quy trình thử không được cổng giao nhận
LEAVES_DIRECTORY = Path(os.environ['WORK_TICKET_LEAVES']) if os.environ.get('WORK_TICKET_TEST') == '1' and os.environ.get('WORK_TICKET_LEAVES') else DEFAULT_LEAVES_DIRECTORY
STORE = Path(os.environ.get('WORK_TICKET_STORE', Path.home() / '.local/share/work-ticket'))
TICKET_FILE = 'checks/work-ticket.json'
LARGE_FILE_BYTES = 64 << 20          # file lớn hơn 64 MB: vân tay nhanh (cỡ + 8 MB đầu + 8 MB cuối) cho bằng chứng trung gian


def exit_with(message, code=1):
    print(message)
    sys.exit(code)


def full_sha256(file_path):
    digest = hashlib.sha256()
    with open(file_path, 'rb') as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def file_fingerprint(file_path):
    size = os.path.getsize(file_path)
    if size <= LARGE_FILE_BYTES:
        return full_sha256(file_path)
    digest = hashlib.sha256(str(size).encode())
    with open(file_path, 'rb') as handle:
        digest.update(handle.read(8 << 20)); handle.seek(-(8 << 20), 2); digest.update(handle.read())
    return 'fast:' + digest.hexdigest()


def read_leaf(leaf):
    file_path = LEAVES_DIRECTORY / f'{leaf}.json'
    if not file_path.exists():
        available = ', '.join(sorted(leaf_file.stem for leaf_file in LEAVES_DIRECTORY.glob('*.json')))
        exit_with(f'⛔ quy trình "{leaf}" chưa có danh sách bước. Quy trình có sẵn: {available}. Việc chưa có danh sách bước riêng thì mở phiếu quy trình gốc (mã ROOT).', 2)
    data = json.loads(file_path.read_text(encoding='utf-8'))
    ids = [step['id'] for step in data['steps']]
    if len(ids) != len(set(ids)):
        exit_with(f'⛔ {file_path.name}: trùng mã bước', 2)
    return data


def substitute(text, project, leaf, note=''):
    skill = REPO / leaf.get('skill', '.')
    return (text.replace('{PROJECT}', str(project)).replace('{SKILL}', str(skill)).replace('{REPO}', str(REPO))
            .replace('{NOTE}', (note or '').strip().replace('"', '').replace('\\', '\\\\').replace('$', '\\$').replace('`', '\\`')))


def read_ticket(project):
    file_path = project / TICKET_FILE
    if not file_path.exists():
        exit_with(f'⛔ {project} chưa có phiếu việc. Mở phiếu trước khi làm: python3 -I {REPO}/automation/work-ticket/work-ticket.py open <mã quy trình> "{project}"')
    ticket = json.loads(file_path.read_text(encoding='utf-8'))
    if 'leaf' not in ticket:   # phiếu tạo trước đợt đổi tên khoá ngày 01/12/2026
        exit_with(f'⛔ Phiếu ở {project} còn tên khoá cũ (trước đợt đổi tên). Chuyển phiếu sang tên mới: python3 -I {REPO}/automation/rename/migrate-tickets.py "{project}"')
    return ticket


def write_ticket(project, ticket):
    file_path = project / TICKET_FILE
    file_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = file_path.with_suffix('.temporary')
    temporary.write_text(json.dumps(ticket, ensure_ascii=False, indent=1), encoding='utf-8')
    temporary.replace(file_path)
    (project / 'checks/work-ticket.md').write_text(table(project, ticket, read_leaf(ticket['leaf'])), encoding='utf-8')


def commit():
    try:
        return subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--short', 'HEAD'], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except Exception:
        return 'chưa xác định'


def collect_evidence(step, project, leaf):
    """Trả (dict file → vân tay, danh sách mẫu không khớp file nào)."""
    fingerprints, missing = {}, []
    for pattern in step.get('evidence', []):
        matches = sorted(file_path for file_path in glob.glob(str(project / substitute(pattern, project, leaf)), recursive=True) if os.path.isfile(file_path) and os.path.getsize(file_path) > 0)
        if not matches:
            missing.append(pattern)
        for file_path in matches:
            fingerprints[os.path.relpath(file_path, project)] = file_fingerprint(file_path)
    return fingerprints, missing


def run_checks(step, project, leaf, note=''):
    """Chạy lệnh kiểm của bước; trả danh sách lỗi (rỗng là đạt)."""
    errors = []
    for command in step.get('checks', []):
        command_text = substitute(command, project, leaf, note)
        result = subprocess.run(command_text, shell=True, cwd=str(project), capture_output=True, text=True,
                           env={**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')})
        if result.returncode != 0:
            tail = (result.stdout + result.stderr).strip().splitlines()[-12:]
            errors.append(f'lệnh kiểm chưa đạt (mã {result.returncode}): {command_text}\n      ' + '\n      '.join(tail))
    return errors


def dependencies(leaf):
    """Mã bước → danh sách bước nó dựa vào (mặc định: bước liền trước)."""
    ids, out = [step['id'] for step in leaf['steps']], {}
    for i, step in enumerate(leaf['steps']):
        out[step['id']] = step.get('depends_on', [ids[i - 1]] if i else [])
    return out


def first_pass_time(project, ticket):
    """Mốc phiếu đạt lần đầu trong đúng lần mở phiếu hiện tại; None nếu lần mở này chưa đạt."""
    passed_file = project / 'checks/ticket-passed.json'
    if not passed_file.exists():
        return None
    try:
        data = json.loads(passed_file.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    if 'opened_at' in data:
        return data.get('first_passed_at', data.get('timestamp')) if data['opened_at'] == ticket.get('opened_at') else None
    timestamp = data.get('timestamp', 0)   # dấu đạt cũ chưa ghi lần mở: chỉ nhận khi đạt sau lần mở hiện tại
    return timestamp if timestamp >= ticket.get('opened_at', 0) else None


def evaluate(project, ticket, leaf, run_commands=False):
    """Trạng thái từng bước: 'passed' · 'skipped' · 'pending' · 'expired: lý do'."""
    dependency_map, states = dependencies(leaf), {}
    passed_at = first_pass_time(project, ticket)
    for step in leaf['steps']:
        record = ticket['steps'].get(step['id'])
        if not record and step.get('applies_from') and passed_at is not None and passed_at < step['applies_from']:
            states[step['id']] = 'skipped'; continue  # bước thêm sau khi phiếu đã đạt: không đòi phiếu cũ làm lại
        if not record:
            states[step['id']] = 'pending'; continue
        if record['status'] == 'skipped':
            states[step['id']] = 'skipped'; continue
        reason = None
        current, missing = collect_evidence(step, project, leaf)
        if missing:
            reason = 'mất bằng chứng ' + ', '.join(missing)
        elif current != record.get('fingerprints', {}):
            changed = sorted(set(current) ^ set(record.get('fingerprints', {})) | {key for key in current if record.get('fingerprints', {}).get(key) not in (None, current[key])})
            reason = 'bằng chứng đã đổi sau khi đánh dấu: ' + ', '.join(changed[:4])
        if not reason:
            broken = [dependency for dependency in dependency_map[step['id']] if states.get(dependency, 'pending').startswith('expired') or states.get(dependency) == 'pending']
            if broken:
                reason = 'bước nền hết hiệu lực: ' + ', '.join(broken)
            elif any(ticket['steps'].get(dependency, {}).get('timestamp', 0) > record['timestamp'] for dependency in dependency_map[step['id']]):
                reason = 'bước nền được làm lại sau bước này: ' + ', '.join(
                    dependency for dependency in dependency_map[step['id']] if ticket['steps'].get(dependency, {}).get('timestamp', 0) > record['timestamp'])
        if not reason and run_commands and step.get('recheck'):
            errors = run_checks(step, project, leaf, record.get('note', ''))
            if errors:
                reason = errors[0]
        states[step['id']] = f'expired: {reason}' if reason else 'passed'
    return states


def instructions(step, project, leaf):
    lines = [f"  Bước {step['id']}: {step['name']}"]
    if step.get('read'):
        lines.append('  Đọc trọn trước khi làm: ' + ' · '.join(substitute(path, project, leaf) for path in step['read']))
    if step.get('command'):
        lines.append('  Lệnh: ' + substitute(step['command'], project, leaf))
    if step.get('evidence'):
        lines.append('  Bằng chứng phải có: ' + ', '.join(step['evidence']))
    if step.get('checks'):
        lines.append('  Lệnh kiểm phải đạt: ' + ' ; '.join(substitute(check, project, leaf) for check in step['checks']))
    if step.get('visual_review'):
        lines.append('  Cần mắt xem: ' + step['visual_review'] + ' → đánh dấu bằng --seen "đã xem gì, thấy gì"')
    if step.get('note'):
        lines.append('  Cần ghi: ' + step['note'] + ' → đánh dấu bằng --note "…"')
    if step.get('skippable_when'):
        lines.append('  Được bỏ khi: ' + step['skippable_when'] + ' → work-ticket.py skip … --reason "…"')
    lines.append(f'  Xong thì: python3 -I {REPO}/automation/work-ticket/work-ticket.py done "{project}" {step["id"]}')
    return '\n'.join(lines)


def table(project, ticket, leaf):
    states = evaluate(project, ticket, leaf)
    symbols = {'passed': '✓', 'skipped': '–', 'pending': '·'}
    lines = [f"# Phiếu việc · quy trình {leaf['code']} · {leaf['name']}", '',
            f"Quy trình: `{leaf.get('process', '')}` · mở lúc {time.strftime('%d/%m/%Y %H:%M', time.localtime(ticket['opened_at']))}"
            f" · bộ não {ticket.get('commit', '')}", '', '| # | Bước | Trạng thái | Ghi chú |', '|---|---|---|---|']
    for i, step in enumerate(leaf['steps'], 1):
        state = states[step['id']]; record = ticket['steps'].get(step['id'], {})
        note = record.get('reason') or record.get('visual_review') or record.get('note') or ''
        lines.append(f"| {i} | {step['id']} · {step['name']} | {symbols.get(state, '✗')} {state if state.startswith('expired') else ''} | {note[:120]} |")
    return '\n'.join(lines) + '\n'


def next_step(states, leaf):
    for step in leaf['steps']:
        if states[step['id']] not in ('passed', 'skipped'):
            return step
    return None


def open_list_file():
    STORE.mkdir(parents=True, exist_ok=True)
    return STORE / 'open-list.jsonl'


# ---------- lệnh ----------
def command_open(leaf_name, project, fresh, change_leaf_reason=None):
    leaf = read_leaf(leaf_name)
    project.mkdir(parents=True, exist_ok=True)
    file_path = project / TICKET_FILE
    previous = json.loads(file_path.read_text(encoding='utf-8')) if file_path.exists() else None
    if previous and previous['leaf'] != leaf_name and len((change_leaf_reason or '').strip()) < 15:
        # quy trình do lệnh tạo dự án mở là quy trình của việc; đổi sang quy trình khác (thường ít bước hơn) phải có lý do, ghi vào phiếu và báo cáo
        exit_with(f'⛔ {project} đã có phiếu quy trình {previous["leaf"]} (quy trình của việc). Không đổi sang quy trình {leaf_name}; nếu thật sự sai quy trình thì thêm '
              f'--fresh --change-leaf "lý do cụ thể" (lý do được ghi vào phiếu).')
    if previous and not fresh:
        ticket = previous
        print(f'Phiếu quy trình {leaf_name} đã mở từ trước, tiếp tục.')
    else:
        ticket = {'leaf': leaf_name, 'opened_at': time.time(), 'commit': commit(), 'steps': {},
              **({'leaf_change': {'from': previous['leaf'], 'reason': change_leaf_reason.strip()}} if previous and previous['leaf'] != leaf_name else {})}
        write_ticket(project, ticket)
        try:
            with open(open_list_file(), 'a', encoding='utf-8') as handle:
                handle.write(json.dumps({'project': str(project), 'leaf': leaf_name, 'timestamp': ticket['opened_at']}, ensure_ascii=False) + '\n')
        except OSError as error:   # sổ máy không ghi được (AI chạy trong hộp cát): phiếu vẫn mở, chỉ mất lời nhắc đầu lượt
            print(f'⚠ không ghi được sổ phiếu đang mở {STORE} ({error}); phiếu vẫn ở {file_path}')
        print(f"Đã mở phiếu quy trình {leaf_name} ({leaf['name']}) · {len(leaf['steps'])} bước · {project / TICKET_FILE}")
    if leaf.get('reminder'):
        print('Luật của quy trình: ' + leaf['reminder'])
    command_next(project)


def command_next(project):
    ticket = read_ticket(project); leaf = read_leaf(ticket['leaf'])
    states = evaluate(project, ticket, leaf)
    step = next_step(states, leaf)
    if not step:
        print('Mọi bước đã xong. Chạy: work-ticket.py check "%s"' % project); return
    i = [candidate['id'] for candidate in leaf['steps']].index(step['id']) + 1
    print(f'Bước kế tiếp {i}/{len(leaf["steps"])}' + (f' (làm lại: {states[step["id"]].split(': ', 1)[-1]})' if states[step['id']].startswith('expired') else ''))
    print(instructions(step, project, leaf))


def command_done(project, step_id, seen, note):
    ticket = read_ticket(project); leaf = read_leaf(ticket['leaf'])
    step = next((candidate for candidate in leaf['steps'] if candidate['id'] == step_id), None) or exit_with(
        f'⛔ quy trình {ticket["leaf"]} không có bước "{step_id}". Các bước: ' + ', '.join(candidate['id'] for candidate in leaf['steps']), 2)
    states = evaluate(project, ticket, leaf)
    if step_id not in ticket['steps']:
        for candidate in leaf['steps'][:[item['id'] for item in leaf['steps']].index(step_id)]:
            if candidate.get('blocks_new_steps') and states[candidate['id']] not in ('passed', 'skipped'):
                exit_with(f'⛔ chưa làm được "{step_id}": phải xong bước "{candidate["id"]}" trước khi làm bước mới phía sau. Làm theo:\n' + instructions(candidate, project, leaf))
    for dependency in dependencies(leaf)[step_id]:
        if states[dependency] not in ('passed', 'skipped'):
            exit_with(f'⛔ chưa làm được "{step_id}": bước nền "{dependency}" {states[dependency]}. Làm theo thứ tự:\n' +
                  instructions(next(candidate for candidate in leaf['steps'] if candidate['id'] == dependency), project, leaf))
    errors = []
    if step.get('visual_review') and len((seen or '').strip()) < 20:
        errors.append(f'bước cần mắt xem ({step["visual_review"]}): ghi --seen "đã xem gì, ở mốc nào, thấy gì" (ít nhất 20 ký tự)')
    if step.get('note') and len((note or '').strip()) < step.get('note_minimum_length', 10):
        errors.append(f'bước cần ghi ({step["note"]}): thêm --note "…"')
    if step.get('after_pass') and not (project / 'checks/ticket-passed.json').exists():
        errors.append(f'bước "{step_id}" chỉ làm sau khi phiếu đạt: chạy work-ticket.py check "{project}" trước')
    if not errors:
        errors += run_checks(step, project, leaf, note)          # lệnh kiểm chạy trước: có lệnh kiểm tự ghi bằng chứng (check-source.py)
    fingerprints, missing = collect_evidence(step, project, leaf)
    if missing:
        errors.append('thiếu bằng chứng: ' + ', '.join(missing))
    if errors:
        exit_with(f'⛔ bước "{step_id}" chưa đạt:\n  - ' + '\n  - '.join(errors) + '\n' + instructions(step, project, leaf))
    ticket['steps'][step_id] = {'status': 'passed', 'timestamp': time.time(), 'fingerprints': fingerprints,
                       **({'visual_review': seen.strip()} if seen else {}), **({'note': note.strip()} if note else {})}
    # bước sau bước này đã đánh dấu trước đó: tự hết hiệu lực qua so mốc thời gian (evaluate)
    write_ticket(project, ticket)
    print(f'✓ {step_id} · {step["name"]}')
    command_next(project)


def command_skip(project, step_id, reason):
    ticket = read_ticket(project); leaf = read_leaf(ticket['leaf'])
    step = next((candidate for candidate in leaf['steps'] if candidate['id'] == step_id), None) or exit_with(f'⛔ không có bước "{step_id}"', 2)
    if not step.get('skippable_when'):
        exit_with(f'⛔ bước "{step_id}" là bắt buộc, không được bỏ. Làm theo:\n' + instructions(step, project, leaf))
    if len((reason or '').strip()) < 15:
        exit_with(f'⛔ bỏ bước "{step_id}" phải có --reason cụ thể (được bỏ khi: {step["skippable_when"]})')
    ticket['steps'][step_id] = {'status': 'skipped', 'timestamp': time.time(), 'reason': reason.strip()}
    write_ticket(project, ticket)
    print(f'– đã bỏ {step_id}: {reason.strip()}')
    command_next(project)


def command_check(project):
    ticket = read_ticket(project); leaf = read_leaf(ticket['leaf'])
    states = evaluate(project, ticket, leaf, run_commands=True)
    broken = [(step, states[step['id']]) for step in leaf['steps'] if states[step['id']] not in ('passed', 'skipped') and not step.get('after_pass')]
    remaining = [step for step in leaf['steps'] if step.get('after_pass') and states[step['id']] not in ('passed', 'skipped')]
    (project / 'checks/work-ticket.md').write_text(table(project, ticket, leaf), encoding='utf-8')
    if broken:
        print(f'⛔ Phiếu quy trình {leaf["code"]} CHƯA ĐẠT: {len(broken)}/{len(leaf["steps"])} bước chưa xong hoặc hết hiệu lực')
        for step, state in broken:
            print(f'  ✗ {step["id"]} · {step["name"]} · {state}')
        print('Không được giao, không được báo xong. Làm tiếp:')
        print(instructions(broken[0][0], project, leaf))
        sys.exit(1)
    outputs = {}
    for pattern in leaf.get('outputs', []):
        matches = sorted(file_path for file_path in glob.glob(str(project / substitute(pattern, project, leaf)), recursive=True) if os.path.isfile(file_path))
        if not matches:
            exit_with(f'⛔ phiếu đủ bước nhưng không thấy đầu ra "{pattern}"')
        for file_path in matches:
            outputs[os.path.relpath(file_path, project)] = full_sha256(file_path)
    now = time.time(); earlier = first_pass_time(project, ticket)
    passed_record = {'leaf': leaf['code'], 'project': str(project), 'timestamp': now, 'opened_at': ticket.get('opened_at'), 'first_passed_at': earlier if earlier is not None else now,
           'commit': commit(), 'outputs': outputs}
    (project / 'checks/ticket-passed.json').write_text(json.dumps(passed_record, ensure_ascii=False, indent=1), encoding='utf-8')
    try:
        STORE.mkdir(parents=True, exist_ok=True)
        with open(STORE / 'passed.jsonl', 'a', encoding='utf-8') as handle:
            for name, digest in outputs.items():
                handle.write(json.dumps({'sha256': digest, 'file': name, 'project': str(project), 'leaf': leaf['code'], 'timestamp': passed_record['timestamp'],
                                    'test_leaf': LEAVES_DIRECTORY != DEFAULT_LEAVES_DIRECTORY}, ensure_ascii=False) + '\n')
    except OSError as error:
        exit_with(f'⛔ không ghi được sổ đạt {STORE} ({error}): chạy lại work-ticket.py check ngoài hộp cát (quyền ghi thư mục nhà)')
    print(f'✓ Phiếu quy trình {leaf["code"]} ĐẠT: {len(leaf["steps"])} bước đủ bằng chứng · {len(outputs)} đầu ra đã ghi vào sổ đạt')
    if remaining:
        print('  Còn bước sau khi đạt (chưa được báo hoàn thành khi chưa làm): ' + ', '.join(step['id'] for step in remaining))
        print(instructions(remaining[0], project, leaf))
    if any(step.get('visual_review') for step in leaf['steps']):
        print('  Phần đẹp, đúng ý: đã có ghi chú mắt xem ở các bước "visual_review"; báo cáo giao nêu lại các mốc đã xem.')


VIDEO_EXTENSIONS = ('.mp4', '.mov', '.m4v', '.mkv', '.webm', '.avi')


def command_delivery_check(delivery_directory):
    """Mỗi video trong nơi giao phải (1) có vân tay trong sổ đạt, kiểm bằng quy trình thật, và (2) phiếu của dự án làm ra nó VẪN đạt
    lúc giao (sửa scenes.js, phụ đề sau khi đạt mà không làm lại thì chặn). Bản xem nhẹ preview-X chỉ được khi bản dài X qua cổng."""
    if not delivery_directory.is_dir():
        exit_with(f'⛔ không có thư mục giao {delivery_directory}')
    passed_log, passed_records = STORE / 'passed.jsonl', {}
    if passed_log.exists():
        for line in passed_log.read_text(encoding='utf-8').splitlines():
            try:
                data = json.loads(line)
            except Exception:
                continue
            if 'sha256' not in data or 'project' not in data:   # bản ghi tên khoá cũ: cần chạy automation/rename/migrate-tickets.py
                continue
            if not data.get('test_leaf') or LEAVES_DIRECTORY != DEFAULT_LEAVES_DIRECTORY:   # bài kiểm: sổ riêng, nhận bản ghi quy trình thử
                passed_records[data['sha256']] = data   # bản ghi mới nhất của vân tay đó
    videos = [file_path for file_path in sorted(delivery_directory.rglob('*')) if file_path.suffix.lower() in VIDEO_EXTENSIONS and file_path.is_file() and file_path.name != '.DS_Store']
    if not videos:
        print(f'(không có video trong {delivery_directory}; cổng giao chỉ kiểm video)'); return
    rejected, passed_stems, ticket_cache = [], set(), {}
    for file_path in videos:
        if file_path.name.startswith('preview-'):
            continue
        data = passed_records.get(full_sha256(file_path))
        if not data:
            rejected.append((file_path, 'chưa qua phiếu đạt, hoặc file đã đổi sau khi kiểm')); continue
        project = Path(data['project'])
        if project not in ticket_cache:
            try:
                ticket = json.loads((project / TICKET_FILE).read_text(encoding='utf-8')); leaf = read_leaf(ticket['leaf'])
                states = evaluate(project, ticket, leaf)
                ticket_cache[project] = [step['id'] for step in leaf['steps'] if not step.get('after_pass') and states[step['id']] not in ('passed', 'skipped')]
            except (OSError, ValueError, KeyError, SystemExit):
                ticket_cache[project] = None
        broken = ticket_cache[project]
        if broken is None:
            rejected.append((file_path, f'không đọc được phiếu của dự án {project}'))
        elif broken:
            rejected.append((file_path, f'phiếu của {project} đã có bước hết hiệu lực sau khi đạt: {", ".join(broken[:4])} (làm lại rồi xuất lại)'))
        else:
            passed_stems.add(file_path.stem)
    for file_path in videos:   # bản xem nhẹ: cho qua khi bản dài cùng tên đã qua cổng
        if file_path.name.startswith('preview-') and file_path.stem[len('preview-'):] not in passed_stems:
            rejected.append((file_path, 'bản xem nhẹ mà bản dài cùng tên chưa qua cổng'))
    if rejected:
        print('⛔ CỔNG GIAO: video chưa được giao:')
        for file_path, reason in rejected:
            print(f'  ✗ {file_path.relative_to(delivery_directory)}: {reason}')
        print('Làm đủ phiếu của dự án dựng ra file rồi chạy work-ticket.py check <dự án>; chép đúng file đầu ra đã kiểm vào '
              'thư mục giao (không xuất lại, không sửa sau khi kiểm).')
        sys.exit(1)
    print(f'✓ Cổng giao: {len(videos)} video đều là đầu ra của phiếu đạt')


def command_open_list():
    file_path = open_list_file()
    if not file_path.exists():
        return
    latest = {}
    for line in file_path.read_text(encoding='utf-8').splitlines():
        try:
            data = json.loads(line)
        except Exception:
            continue
        if 'project' not in data:   # dòng ghi bằng tên khoá cũ trước đợt đổi tên: bỏ qua cho tới khi chạy automation/rename/migrate-tickets.py
            continue
        if time.time() - data.get('timestamp', 0) < 3 * 86400:
            latest[data['project']] = data
    for project, data in latest.items():
        project_path = Path(project)
        if not (project_path / TICKET_FILE).exists():
            continue
        try:
            ticket = json.loads((project_path / TICKET_FILE).read_text(encoding='utf-8')); leaf = read_leaf(ticket['leaf'])
            step = next_step(evaluate(project_path, ticket, leaf), leaf)
        except (SystemExit, KeyError):   # phiếu còn tên khoá cũ: cần chạy automation/rename/migrate-tickets.py
            continue
        if step:
            print(f'- {project} · quy trình {data["leaf"]} · bước kế tiếp: {step["id"]} ({step["name"]})')


def main(arguments):
    if len(arguments) < 1:
        exit_with(__doc__, 2)
    command = arguments[0]
    options = {}
    positional = []
    i = 1
    while i < len(arguments):
        if arguments[i].startswith('--'):
            key = arguments[i][2:]
            if key == 'fresh':
                options[key] = True; i += 1; continue
            options[key] = arguments[i + 1] if i + 1 < len(arguments) else ''; i += 2
        else:
            positional.append(arguments[i]); i += 1
    project_at = lambda index: Path(os.path.expanduser(positional[index])).resolve()
    try:
        if command == 'open' and len(positional) == 2:
            command_open(positional[0], project_at(1), options.get('fresh', False), options.get('change-leaf'))
        elif command == 'next' and len(positional) == 1:
            command_next(project_at(0))
        elif command == 'done' and len(positional) == 2:
            command_done(project_at(0), positional[1], options.get('seen'), options.get('note'))
        elif command == 'skip' and len(positional) == 2:
            command_skip(project_at(0), positional[1], options.get('reason'))
        elif command == 'check' and len(positional) == 1:
            command_check(project_at(0))
        elif command == 'status' and len(positional) == 1:
            ticket = read_ticket(project_at(0)); print(table(project_at(0), ticket, read_leaf(ticket['leaf'])))
        elif command == 'delivery-check' and len(positional) == 1:
            command_delivery_check(project_at(0))
        elif command == 'open-list':
            command_open_list()
        else:
            exit_with(__doc__, 2)
    except IndexError:
        exit_with(__doc__, 2)


if __name__ == '__main__':
    main(sys.argv[1:])
