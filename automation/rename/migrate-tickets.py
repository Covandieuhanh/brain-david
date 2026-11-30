#!/usr/bin/env python3
"""Chuyển phiếu việc tạo trước các đợt đổi tên (quy trình đặt tên và đổi tên, mã A11) sang tên tiếng Anh hiện hành. migrate-device.sh gọi; chạy lại nhiều lần không sao.
  python3 -I automation/rename/migrate-tickets.py [--dry-run] [--refresh-evidence <đường dẫn tương đối>]… [<thư mục dự án hoặc thư mục chứa dự án> …]
--refresh-evidence: tệp bằng chứng mà một bộ chuyển dữ liệu khác vừa ghi lại chỉ để đổi tên khoá (ví dụ checks/export-stamp.json):
tính lại vân tay của tệp đó trong các bước đã đạt, để bước không bị hết hiệu lực vì đổi tên khoá. Chỉ dùng ngay sau bộ chuyển dữ liệu đó.
Đợt thứ nhất (29/11/2026): mã quy trình cũ và mã bước cũ (bảng OLD_STEP_CODES, ghép theo thứ tự bước của quy trình).
Đợt thứ hai (01/12/2026): tên khoá trong phiếu (checks/work-ticket.json), dấu đạt (checks/ticket-passed.json), sổ đạt (passed.jsonl),
sổ phiếu mở (open-list.jsonl); giá trị trạng thái bước; tiền tố vân tay nhanh. Bảng ở dưới, cột trái là tên cũ.
Tìm phiếu ở: sổ phiếu mở, sổ đạt, các đường dẫn truyền vào (không truyền thì ~/Movies), tìm sâu năm tầng. Kho phiếu: biến môi trường
WORK_TICKET_STORE hoặc ~/.local/share/work-ticket. --dry-run chỉ in việc sẽ làm, không ghi.
"""
import importlib.util, json, os, sys
from pathlib import Path

STORE = Path(os.environ.get('WORK_TICKET_STORE') or os.path.expanduser('~/.local/share/work-ticket'))
LEAVES = Path(__file__).resolve().parent.parent / 'work-ticket' / 'leaves'
OLD_LEAF_CODES = {'GOC': 'ROOT', 'GHEP': 'MONTAGE'}   # keep-old-name
# Mã bước cũ theo từng quy trình (bản 36bcb82), cùng thứ tự với quy trình mới trong automation/work-ticket/leaves/  keep-old-name
OLD_STEP_CODES = {   # keep-old-name
    'ROOT': 'muc-tieu doc-hinh-mau duyet thuc-thi tu-ra-soat giao ghi-lai',   # keep-old-name
    'B1': 'nhan-tai-nguyen loc-phan-huong ban-dai clip bai-dang giao ghi-lai',   # keep-old-name
    'B6': 'nhan-yeu-cau moi-truong tao-du-an lam-sach khung chep-loi phu-de chan-doan phong-cach-nhac ke-hoach-canh tranh-che xem-thu render soat-ban-cuoi phat-hanh giao ghi-lai',   # keep-old-name
    'B7': 'nhan-yeu-cau moi-truong tao-du-an chep-loi-phu-de nguoi-noi phong-cach-nhac chan-doan ke-hoach-canh xem-thu render soat-ban-cuoi phat-hanh giao ghi-lai',   # keep-old-name
    'B8': 'nhan-yeu-cau tao-du-an chon-y cat-kiem-loi dung-clip phat-hanh giao ghi-lai',   # keep-old-name
    'MONTAGE': 'danh-sach-cat khung chan-doan ke-hoach-canh xem-thu render soat-ban-cuoi',   # keep-old-name
}
# Đợt thứ hai: tên khoá cũ → tên khoá mới  keep-old-name
TICKET_KEYS = {'la': 'leaf', 'mo_luc': 'opened_at', 'buoc': 'steps', 'doi_la': 'leaf_change'}   # keep-old-name
LEAF_CHANGE_KEYS = {'tu': 'from', 'ly_do': 'reason'}   # keep-old-name
STEP_RECORD_KEYS = {'trang_thai': 'status', 'luc': 'timestamp', 'van_tay': 'fingerprints', 'mat': 'visual_review', 'ghi': 'note', 'ly_do': 'reason'}   # keep-old-name
STATUS_VALUES = {'dat': 'passed', 'bo': 'skipped', 'chua': 'pending'}   # keep-old-name
PASSED_STAMP_KEYS = {'la': 'leaf', 'P': 'project', 'luc': 'timestamp', 'mo_luc': 'opened_at', 'dat_lan_dau': 'first_passed_at', 'dau_ra': 'outputs'}   # keep-old-name
STORE_LINE_KEYS = {'P': 'project', 'la': 'leaf', 'luc': 'timestamp', 'la_thu': 'test_leaf'}   # keep-old-name
OLD_FAST_PREFIX, NEW_FAST_PREFIX = 'nhanh:', 'fast:'   # keep-old-name
OLD_TICKET_FILE_NAMES = ('work-ticket.json', 'phieu-viec.json')   # keep-old-name
SKIPPED_DIRECTORIES = {'node_modules', '.git', 'media', 'frames', 'faces', '__pycache__'}


def rename_keys(data, key_map):
    """Đổi tên khoá theo bảng, giữ thứ tự khoá; khoá mới đã có thì giữ giá trị của khoá mới."""
    result = {}
    for key, value in data.items():
        new_key = key_map.get(key, key)
        if new_key in result and key != new_key:
            continue
        result[new_key] = value
    return result


def work_ticket_module():
    """Nạp work-ticket.py để ghi phiếu đúng cách của nó (cả bảng tiến độ checks/work-ticket.md)."""
    specification = importlib.util.spec_from_file_location('work_ticket', LEAVES.parent / 'work-ticket.py')
    module = importlib.util.module_from_spec(specification); specification.loader.exec_module(module)
    return module


def step_code_map(leaf_code):
    """Mã bước cũ → mã bước mới của một quy trình (đợt thứ nhất); rỗng khi số bước không khớp."""
    try:
        leaf = json.loads((LEAVES / f'{leaf_code}.json').read_text(encoding='utf-8'))
        new_codes = [step['id'] for step in leaf['steps']]
    except (OSError, ValueError, KeyError):
        return {}
    old_codes = OLD_STEP_CODES.get(leaf_code, '').split()
    return dict(zip(old_codes, new_codes)) if len(old_codes) == len(new_codes) else {}


def migrate_step_record(record):
    record = rename_keys(record, STEP_RECORD_KEYS)
    record['status'] = STATUS_VALUES.get(record.get('status'), record.get('status'))
    if isinstance(record.get('fingerprints'), dict):
        record['fingerprints'] = {name: (NEW_FAST_PREFIX + value[len(OLD_FAST_PREFIX):] if isinstance(value, str) and value.startswith(OLD_FAST_PREFIX) else value)
                                  for name, value in record['fingerprints'].items()}
    return record


def migrate_ticket_data(ticket):
    ticket = rename_keys(ticket, TICKET_KEYS)
    ticket['leaf'] = OLD_LEAF_CODES.get(ticket.get('leaf'), ticket.get('leaf'))
    codes = step_code_map(ticket['leaf'])
    steps = ticket.get('steps', {})
    if isinstance(steps, dict):
        ticket['steps'] = {codes.get(step_id, step_id): migrate_step_record(record) if isinstance(record, dict) else record
                           for step_id, record in steps.items()}
    if isinstance(ticket.get('leaf_change'), dict):
        change = rename_keys(ticket['leaf_change'], LEAF_CHANGE_KEYS)
        change['from'] = OLD_LEAF_CODES.get(change.get('from'), change.get('from'))
        ticket['leaf_change'] = change
    return ticket


def migrate_project(project, dry_run, module, refreshed_evidence=()):
    """Chuyển phiếu và dấu đạt của một dự án. Trả về False khi dự án không có phiếu."""
    checks = project / 'checks'
    ticket_file = next((checks / name for name in OLD_TICKET_FILE_NAMES if (checks / name).exists()), None)
    if ticket_file is None:
        return False
    target = checks / 'work-ticket.json'
    old = json.loads(ticket_file.read_text(encoding='utf-8'))
    new = migrate_ticket_data(old)
    for record in new.get('steps', {}).values():
        fingerprints = record.get('fingerprints') if isinstance(record, dict) and record.get('status') == 'passed' else None
        for relative in refreshed_evidence:
            if isinstance(fingerprints, dict) and relative in fingerprints and (project / relative).is_file():
                fingerprints[relative] = module.file_fingerprint(project / relative)
    if new != old or ticket_file != target:
        print(f'  phiếu {project}: quy trình {new.get("leaf")}, {len(new.get("steps", {}))} bước')
        if not dry_run:
            try:
                module.write_ticket(project, new)       # ghi phiếu và vẽ lại bảng tiến độ
            except (Exception, SystemExit) as error:   # phiếu thiếu trường: vẫn lưu phiếu, bảng vẽ lại ở lần done kế tiếp
                print(f'  ⚠ chưa vẽ lại được bảng tiến độ ({error}); đã lưu phiếu')
                target.write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding='utf-8')
            if ticket_file != target:
                ticket_file.unlink()
    stamp_file = checks / 'ticket-passed.json'
    if stamp_file.exists():
        try:
            stamp = json.loads(stamp_file.read_text(encoding='utf-8'))
        except ValueError:
            stamp = None
        if isinstance(stamp, dict):
            new_stamp = rename_keys(stamp, PASSED_STAMP_KEYS)
            new_stamp['leaf'] = OLD_LEAF_CODES.get(new_stamp.get('leaf'), new_stamp.get('leaf'))
            if new_stamp != stamp:
                print(f'  dấu đạt {stamp_file}')
                if not dry_run:
                    stamp_file.write_text(json.dumps(new_stamp, ensure_ascii=False, indent=1), encoding='utf-8')
    return True


def migrate_store_line(data):
    data = rename_keys(data, STORE_LINE_KEYS)
    if isinstance(data.get('project'), str):
        data['project'] = data['project'].replace('/.local/share/phieu-viec/', '/.local/share/work-ticket/')   # keep-old-name
    data['leaf'] = OLD_LEAF_CODES.get(data.get('leaf'), data.get('leaf'))
    return data


def read_lines(file_path):
    lines = []
    for line in file_path.read_text(encoding='utf-8').splitlines():
        try:
            lines.append(json.loads(line))
        except ValueError:
            continue
    return lines


def find_projects(root, depth=5):
    """Thư mục dự án có checks/work-ticket.json (hoặc tên cũ của tệp phiếu) trong root, tìm sâu tối đa depth tầng."""
    found = []
    root = Path(os.path.expanduser(str(root)))
    if not root.is_dir():
        return found
    for directory, subdirectories, files in os.walk(root):
        level = len(Path(directory).relative_to(root).parts)
        subdirectories[:] = [name for name in subdirectories if name not in SKIPPED_DIRECTORIES and not name.startswith('.') and (level < depth or name == 'checks')]
        if Path(directory).name == 'checks' and any(name in files for name in OLD_TICKET_FILE_NAMES):
            found.append(Path(directory).parent)
    return found


def main():
    arguments = sys.argv[1:]
    dry_run = '--dry-run' in arguments
    refreshed_evidence = []
    while '--refresh-evidence' in arguments:
        index = arguments.index('--refresh-evidence'); refreshed_evidence.append(arguments[index + 1]); del arguments[index:index + 2]
    roots = [argument for argument in arguments if not argument.startswith('--')] or [os.path.expanduser('~/Movies')]
    module = work_ticket_module()
    open_list, passed_log = STORE / 'open-list.jsonl', STORE / 'passed.jsonl'
    open_lines = [migrate_store_line(data) for data in read_lines(open_list)] if open_list.exists() else []
    passed_lines = [migrate_store_line(data) for data in read_lines(passed_log)] if passed_log.exists() else []
    projects = [Path(data['project']) for data in open_lines + passed_lines if isinstance(data.get('project'), str)]
    for root in roots:
        projects += find_projects(root)
    migrated, kept_open = 0, []
    for project in dict.fromkeys(projects):
        if project.is_dir() and migrate_project(project, dry_run, module, refreshed_evidence):
            migrated += 1
    for data in open_lines:
        project = Path(data.get('project', ''))
        if any((project / 'checks' / name).exists() for name in OLD_TICKET_FILE_NAMES):
            kept_open.append(data)
        else:
            print(f'  bỏ khỏi sổ phiếu mở (phiếu không còn): {project}')
    if not dry_run:
        if open_list.exists():
            open_list.write_text(''.join(json.dumps(data, ensure_ascii=False) + '\n' for data in kept_open), encoding='utf-8')
        if passed_log.exists():
            passed_log.write_text(''.join(json.dumps(data, ensure_ascii=False) + '\n' for data in passed_lines), encoding='utf-8')
    print(f'{"(xem trước) " if dry_run else ""}Phiếu có trong danh sách: {migrated} · sổ phiếu mở: {len(kept_open)} dòng · sổ đạt: {len(passed_lines)} dòng')


if __name__ == '__main__':
    main()
