#!/usr/bin/env python3
"""Máy Windows: xác nhận từng tệp ĐÃ LÊN MÂY Google Drive (chạy bằng Python phía Windows).

Cách dùng: python -I -X utf8 drive-upload.py <thư mục trên máy> <đường dẫn dưới "My Drive", dùng /> [--wait GIÂY] [--exclude TÊN ...]
Đọc bản chép tạm của cơ sở dữ liệu ứng dụng Google Drive (chỉ đọc). Một tệp tính là đã lên mây khi bản ghi cùng đường dẫn có đủ:
mã trên mây thật (không phải mã tạm "local-…"), dung lượng phía mây bằng tệp trên máy, và mã MD5 của tệp trên máy.
Đo 26/11/2026: tệp đang chờ có mã "local-…" và dung lượng 0. Cơ sở dữ liệu này Google không công bố: ứng dụng đổi cấu trúc thì
công cụ trả mã 3 ("không kiểm được"), khi đó không được báo là đã lên mây.
Mã thoát: 0 mọi tệp đã lên mây · 1 còn tệp chưa xác nhận được khi hết giờ chờ · 3 không kiểm được.
"""
import argparse, hashlib, os, shutil, sqlite3, sys, tempfile, time, unicodedata

parser = argparse.ArgumentParser()
parser.add_argument('local_dir'); parser.add_argument('drive_path')
parser.add_argument("--wait", dest='wait_seconds', type=int, default=0)
parser.add_argument("--exclude", dest='excluded_names', nargs='*', default=[])          # tên tệp hoặc thư mục bỏ qua
arguments = parser.parse_args()
normalize = lambda text: unicodedata.normalize('NFC', text)
EXCLUDED = {name.lower() for name in arguments.excluded_names} | {'desktop.ini'}


def local_files():
    files = {}
    for root, directories, file_names in os.walk(arguments.local_dir):
        directories[:] = [directory for directory in directories if directory.lower() not in EXCLUDED]
        for file_name in file_names:
            if file_name.lower() in EXCLUDED:
                continue
            path = os.path.join(root, file_name)
            digest = hashlib.md5()
            with open(path, 'rb') as file:
                for block in iter(lambda: file.read(1 << 22), b''):
                    digest.update(block)
            files[normalize(os.path.relpath(path, arguments.local_dir).replace('\\', '/'))] = (os.path.getsize(path), digest.hexdigest().encode())
    return files


def read_drive():
    """→ {đường dẫn tương đối trong thư mục đích: [(mã, dung lượng phía mây, bản ghi)]}"""
    drive_root = os.path.join(os.environ['LOCALAPPDATA'], 'Google', 'DriveFS')
    accounts = [directory for directory in os.listdir(drive_root) if directory.isdigit()]
    if len(accounts) != 1:
        raise RuntimeError('ứng dụng Drive có %d tài khoản, công cụ cần đúng 1' % len(accounts))
    temporary_dir = tempfile.mkdtemp()
    try:
        for file_name in ('metadata_sqlite_db', 'metadata_sqlite_db-wal', 'metadata_sqlite_db-shm'):
            path = os.path.join(drive_root, accounts[0], file_name)
            if os.path.exists(path):
                shutil.copy(path, temporary_dir)
        connection = sqlite3.connect(os.path.join(temporary_dir, 'metadata_sqlite_db'))
        connection.text_factory = lambda raw: raw.decode('utf-8', 'surrogateescape')
        try:
            items = {row[0]: row for row in connection.execute('select stable_id, id, local_title, is_folder, file_size, trashed, is_tombstone from items')}
            parents = dict(connection.execute('select item_stable_id, parent_stable_id from stable_parents'))
            prefix = '/' + normalize(arguments.drive_path.strip('/')) + '/'
            found = {}
            for stable_id, row in items.items():
                if row[3] or row[5] or row[6]:
                    continue
                names, current = [], stable_id
                while current in items and len(names) < 40:
                    names.append(items[current][2] or ''); current = parents.get(current)
                full_path = '/' + normalize('/'.join(reversed(names)))
                # names[-1] là gốc "My Drive": đường dẫn đích phải bắt đầu ngay dưới gốc
                parts = full_path.split('/', 2)
                if len(parts) < 3 or not ('/' + parts[2]).startswith(prefix):
                    continue
                (record,) = connection.execute('select proto from items where stable_id=?', (stable_id,)).fetchone()
                if not isinstance(record, bytes):
                    record = str(record).encode('utf-8', 'surrogateescape')
                found.setdefault(('/' + parts[2])[len(prefix):], []).append((str(row[1]), row[4], record))
            return found
        finally:
            connection.close()
    finally:
        shutil.rmtree(temporary_dir, ignore_errors=True)


def main():
    local = local_files()
    if not local:
        print('✗ không có tệp nào để kiểm ở ' + arguments.local_dir); return 3
    deadline = time.time() + arguments.wait_seconds
    last_report = 0
    while True:
        try:
            on_drive = read_drive()
        except Exception as error:                       # cấu trúc đổi, tệp đang bị khoá…
            on_drive, read_error = None, error
        if on_drive is not None:
            remaining = [path for path, (size, md5) in local.items()
                         if not any(not cloud_id.startswith('local') and cloud_size == size and md5 in record
                                    for cloud_id, cloud_size, record in on_drive.get(path, []))]
            if not remaining:
                print('✓ ĐÃ LÊN MÂY: %d/%d tệp, khớp dung lượng và mã MD5' % (len(local), len(local))); return 0
        if time.time() >= deadline:
            break
        if time.time() - last_report >= 60:
            last_report = time.time()
            print('  đợi Drive tải lên… còn %s' % (len(remaining) if on_drive is not None else '?'), flush=True)
        time.sleep(10)
    if on_drive is None:
        print('✗ KHÔNG KIỂM ĐƯỢC trạng thái trên mây: %s' % read_error); return 3
    print('✗ CHƯA xác nhận được %d/%d tệp đã lên mây:' % (len(remaining), len(local)))
    for path in remaining[:20]:
        print('   - ' + path)
    return 1


sys.exit(main())
