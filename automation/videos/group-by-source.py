#!/usr/bin/env python3
"""GOM VIDEO THEO VIDEO GỐC (David xác nhận hai lần ngày 29/11/2026: "ok làm và sửa quy trình gom video theo gốc nhé").
Mọi kết quả từ cùng một video gốc nằm chung trong videos/<mã video gốc>/, giống hệt trên máy (~/Movies/videos/) và trên Drive (videos/).
Công cụ đọc một bảng ánh xạ JSON (để ngoài repo vì có tên người, tên buổi họp) rồi đưa từng mục cũ về chỗ mới trên Drive:
  - mục cũ nằm trên Drive thì DI CHUYỂN trong Drive (gộp thư mục, không tải lại);
  - mục cũ nằm trên máy thì CHÉP lên Drive, bỏ tệp tạm dựng lại được (node_modules, .remotion, .cache, lớp hiệu ứng .mov trong media/).
Bảng ánh xạ: [{"from": "<đường dẫn trên Drive, hoặc ~/… trên máy>", "to": "videos/<mã video gốc>/<ngày dựng>-<tên lần dựng>[/<thư mục con>]"}, …]
  python3 -I automation/videos/group-by-source.py <bảng.json>            in kế hoạch, không đổi gì
  python3 -I automation/videos/group-by-source.py <bảng.json> --apply    làm thật
  python3 -I automation/videos/group-by-source.py <bảng.json> --verify   mọi tệp cần giữ của mục trên máy đã có trên Drive (cùng tên, cùng kích thước); mã thoát 1 khi thiếu
Xoá bản trên máy là bước riêng, chỉ sau khi --verify đạt (quy trình dọn trong skills/video-production/modules/17-quality-control/README.md).
"""
import hashlib, json, os, shutil, subprocess, sys

SKIPPED_DIRECTORIES = {'node_modules', '.remotion', '.cache', '__pycache__'}
SKIPPED_FILES = {'.DS_Store'}


def find_drive_root():
    # find_drive và biến $DRIVE_DIR là tên trong drive-shared.sh (tập lệnh shell của nhánh dựng video).
    command = 'source "$1/skills/video-production/edit-video-by-style/scripts/drive-shared.sh" && find_drive && print -r -- "$DRIVE_DIR"'
    repository_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    result = subprocess.run(['zsh', '-c', command, '_', repository_root], capture_output=True, text=True)
    drive_root = result.stdout.strip()
    if result.returncode or not os.path.isdir(drive_root):
        sys.exit('⛔ Không tìm thấy thư mục Drive trên máy này (drive-shared.sh, hàm find_drive).')
    return drive_root


def should_keep(relative_path):
    """Tệp của dự án trên máy cần đưa lên Drive: bỏ tệp tạm dựng lại được từ video gốc và kịch bản."""
    parts = relative_path.split('/')
    if SKIPPED_DIRECTORIES & set(parts) or parts[-1] in SKIPPED_FILES:
        return False
    if 'media' in parts[:-1] and parts[-1].lower().endswith(('.mov', '.mp4', '.wav')):   # lớp hiệu ứng, phụ đề, bản gốc đã làm sạch: dựng lại được
        return False
    return True


SIZES_ON_DRIVE = set()   # kích thước các video đã có trong videos/ trên Drive: video gốc trùng thì không chép lần nữa


HASH_SIZE_LIMIT = 64 * 1024 * 1024   # tệp nhỏ hơn thì so mã băm; tệp lớn trên Drive chỉ so tên + kích thước (băm thì phải tải cả tệp về)


def are_identical(first, second):
    if os.path.getsize(first) != os.path.getsize(second):
        return False
    if os.path.getsize(first) > HASH_SIZE_LIMIT:
        return True
    file_hash = lambda path: hashlib.sha256(open(path, 'rb').read()).hexdigest()
    return file_hash(first) == file_hash(second)


def unique_name(destination, label):
    stem, extension = os.path.splitext(destination)
    candidate, i = f'{stem}-from-{label}{extension}', 2
    while os.path.exists(candidate):
        candidate, i = f'{stem}-from-{label}-{i}{extension}', i + 1
    return candidate


def is_media(file_name):
    return file_name.lower().endswith(('.mp4', '.mov', '.wav', '.m4a', '.mp3'))


def files_of(origin_path):
    if os.path.isfile(origin_path):
        yield os.path.basename(origin_path), origin_path
        return
    for walk_root, directory_names, file_names in os.walk(origin_path):
        directory_names[:] = [directory_name for directory_name in directory_names if directory_name not in SKIPPED_DIRECTORIES]
        for file_name in file_names:
            path = os.path.join(walk_root, file_name)
            relative_path = os.path.relpath(path, origin_path)
            if should_keep(relative_path) and not os.path.islink(path):
                yield relative_path, path


def merge_within_drive(source, destination, apply):
    """Di chuyển trong Drive: thư mục đích chưa có thì đổi chỗ cả thư mục; có rồi thì gộp từng mục con."""
    if not os.path.exists(destination):
        print(f'  chuyển  {source} → {destination}')
        if apply:
            os.makedirs(os.path.dirname(destination), exist_ok=True)
            shutil.move(source, destination)
        return
    if os.path.isdir(source) and os.path.isdir(destination):
        for child in sorted(os.listdir(source)):
            if child in SKIPPED_FILES:
                continue
            merge_within_drive(os.path.join(source, child), os.path.join(destination, child), apply)
        if apply and not [name for name in os.listdir(source) if name not in SKIPPED_FILES]:
            shutil.rmtree(source)
        return
    if os.path.isfile(source) and os.path.isfile(destination) and are_identical(source, destination):
        print(f'  trùng   {source} (đã có y hệt ở đích, bỏ bản thừa)')
        if apply:
            os.remove(source)
        return
    candidate = unique_name(destination, os.path.basename(os.path.dirname(source)))
    print(f'  khác    {source} → {candidate} (trùng tên, khác nội dung: giữ cả hai)')
    if apply:
        shutil.move(source, candidate)


def destination_of(origin_path, target, relative_path):
    return target if os.path.isfile(origin_path) else os.path.join(target, relative_path)   # ánh xạ một tệp: đích là đúng đường dẫn ghi trong bảng


def copy_to_drive(origin_path, destination, apply):
    count = 0
    for relative_path, path in files_of(origin_path):
        destination_path = destination_of(origin_path, destination, relative_path)
        if os.path.exists(destination_path) and are_identical(path, destination_path):
            continue
        if os.path.exists(destination_path):
            destination_path = unique_name(destination_path, 'local')   # đích đã có tệp khác nội dung: giữ cả hai, không ghi đè
        if '1-source/' in relative_path and is_media(path) and os.path.getsize(path) in SIZES_ON_DRIVE:
            continue   # video gốc đã có trên Drive
        count += 1
        if apply:
            os.makedirs(os.path.dirname(destination_path), exist_ok=True)
            shutil.copy2(path, destination_path)
    print(f'  chép    {origin_path} → {destination} ({count} tệp)')


def missing_files(origin_path, destination):
    return [relative_path for relative_path, path in files_of(origin_path)
            if not (os.path.exists(destination_of(origin_path, destination, relative_path)) and os.path.getsize(destination_of(origin_path, destination, relative_path)) == os.path.getsize(path))
            and not ('1-source/' in relative_path and is_media(path) and os.path.getsize(path) in SIZES_ON_DRIVE)]   # chỉ video gốc mới được coi là đã có ở chỗ khác


def load_sizes_on_drive(drive_root):
    for walk_root, directory_names, file_names in os.walk(os.path.join(drive_root, 'videos')):
        for file_name in file_names:
            if is_media(file_name):
                try:
                    SIZES_ON_DRIVE.add(os.path.getsize(os.path.join(walk_root, file_name)))
                except OSError:
                    pass


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    table = json.load(open(sys.argv[1], encoding='utf-8'))
    apply, verify = '--apply' in sys.argv, '--verify' in sys.argv
    drive_root = find_drive_root()
    failed = 0
    for stage in ('drive', 'local'):   # chuyển trong Drive trước, rồi mới chép từ máy (để biết video gốc nào đã có)
        if stage == 'local':
            load_sizes_on_drive(drive_root)
        for entry in table:
            origin, target_relative = entry['from'], entry['to']
            is_local = origin.startswith('~')
            if (stage == 'local') != is_local:
                continue
            if not target_relative.startswith('videos/'):
                sys.exit(f'⛔ đích phải nằm trong videos/: {target_relative}')
            destination = os.path.join(drive_root, target_relative)
            source = os.path.expanduser(origin) if is_local else os.path.join(drive_root, origin)
            if not os.path.exists(source):
                if verify and not os.path.exists(destination):
                    failed = 1
                    print(f'⛔ {origin}: chỗ cũ không còn mà đích {target_relative} cũng không có')
                elif not verify:
                    print(f'  · không còn {origin}, bỏ qua')
                continue
            if os.path.realpath(source) == os.path.realpath(destination) or os.path.realpath(destination).startswith(os.path.realpath(source) + os.sep) \
                    or os.path.realpath(source).startswith(os.path.realpath(destination) + os.sep):
                sys.exit(f'⛔ nguồn và đích trùng hoặc lồng nhau: {origin} → {target_relative}')
            if '..' in target_relative.split('/'):
                sys.exit(f'⛔ đích thoát khỏi videos/: {target_relative}')
            target = destination
            if verify:
                if is_local:
                    missing = missing_files(source, target)
                    if missing:
                        failed = 1
                        print(f'⛔ {origin}: {len(missing)} tệp chưa có trên Drive, ví dụ {missing[:3]}')
                else:
                    failed = 1
                    print(f'⛔ {origin}: vẫn còn ở chỗ cũ trên Drive')
            elif is_local:
                copy_to_drive(source, target, apply)
            else:
                merge_within_drive(source, destination, apply)
    if verify:
        print('✓ Mọi mục trong bảng đã nằm đúng chỗ trên Drive' if not failed else '⛔ Còn mục chưa đúng chỗ (xem trên)')
        sys.exit(failed)
    if not apply:
        print('(chỉ in kế hoạch; thêm --apply để làm thật)')


if __name__ == '__main__':
    main()
