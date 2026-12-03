#!/usr/bin/env python3
"""TÌM TÊN TIẾNG VIỆT CÒN SÓT (quy trình đặt tên và đổi tên, mã A11): quét tên tệp và thư mục ngoài repo (~/Movies, ~/Documents, Drive) tìm tên
còn từ tiếng Việt không dấu hoặc có dấu, để đặt tên tiếng Anh (thêm vào bảng đổi tên hoặc bảng riêng rồi đổi).
  python3 -I automation/rename/find-old-names.py <thư mục>… [--skip <tên>]… [--allow-file <tệp>]
Từ tiếng Việt không dấu lấy từ cột tên cũ của bảng đổi tên (như check-two-layer-language.py) cộng danh sách âm tiết hay gặp.
Không đi vào: .git, node_modules, __pycache__, .obsidian, .venv, .remotion và .cache (bộ nhớ đệm của thư viện ngoài, tên do thư viện đặt), và thư mục truyền qua --skip (ngoại lệ có chủ đích).
Ngoại lệ có sẵn (quy trình đặt tên và đổi tên, mã A11 mục 1): tệp sinh theo mã cảnh của dự án video cũ (media/<mã>.mov, checks/motion*/<mã>@<giây>.png).
--allow-file: mỗi dòng một biểu thức chính quy so với đường dẫn đầy đủ (tên riêng: người, địa danh, bài hát); dòng # là chú thích.
Mã thoát 1 khi còn tên cần đổi.
"""
import importlib.util, os, re, sys, unicodedata

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
specification = importlib.util.spec_from_file_location('check_two_layer_language', os.path.join(REPO, 'automation', 'check-two-layer-language.py'))
language_check = importlib.util.module_from_spec(specification); specification.loader.exec_module(language_check)

EXTRA_VIETNAMESE_WORDS = set('nghe nghiep ca nhan nhac ghep bai dang loi tuan ngay anh hinh tai lieu giao dien cau hinh mau khung doi viec '
           'buoi hoc chuong trinh khach hang du an tong quan van hanh dieu hanh nhat ky so tay ho so giay to hop dong '
           'tien thu chi ke hoach bao cao trang thai danh sach quyet dinh nguoi moi cu ban xem goc cat dung cho xong '
           'phan nho thuc hanh nghien cuu luu tru chung'.split()) - language_check.ENGLISH_WORDS
ENGLISH_OVERLAP = {'to', 'ready', 'call', 'action', 'post', 'an'}   # từ tiếng Anh trùng mảnh tiếng Việt
SCENE_CODE_FILE = re.compile(r'/(media|checks/motion[^/]*)/[^/]+\.(mov|png)$')   # tệp sinh theo mã cảnh của dự án cũ
SKIPPED_DIRECTORIES = {'.git', 'node_modules', '__pycache__', '.obsidian', '.venv', '.Trash', '.remotion', '.cache'}


def main():
    arguments = sys.argv[1:]
    skipped = set(SKIPPED_DIRECTORIES)
    while '--skip' in arguments:
        i = arguments.index('--skip'); skipped.add(unicodedata.normalize('NFC', arguments[i + 1])); del arguments[i:i + 2]
    allowed_patterns = []
    while '--allow-file' in arguments:
        i = arguments.index('--allow-file'); allow_file = arguments[i + 1]; del arguments[i:i + 2]
        if os.path.exists(allow_file):
            allowed_patterns += [re.compile(line.strip()) for line in open(allow_file, encoding='utf-8') if line.strip() and not line.startswith('#')]
    if not arguments:
        print(__doc__); sys.exit(2)
    vietnamese = (language_check.vietnamese_words() | EXTRA_VIETNAMESE_WORDS) - ENGLISH_OVERLAP
    remaining = []
    for root in arguments:
        for directory, subdirectories, files in os.walk(root):
            subdirectories[:] = [subdirectory for subdirectory in subdirectories if unicodedata.normalize('NFC', subdirectory) not in skipped]
            for name in subdirectories + files:
                if name.startswith('.'):
                    continue
                words = language_check.words_of(os.path.splitext(name)[0] if name in files else name)
                vietnamese_found = [word for word in words if word in vietnamese]
                if vietnamese_found or language_check.ACCENTED_LETTER.search(name):
                    path = os.path.join(directory, name)
                    if SCENE_CODE_FILE.search(path) or any(pattern.search(unicodedata.normalize('NFC', path)) for pattern in allowed_patterns):
                        continue
                    remaining.append((path, vietnamese_found))
    for path, vietnamese_found in remaining[:2000]:
        print(f'  {path}' + (f'   ({", ".join(vietnamese_found)})' if vietnamese_found else '   (có dấu)'))
    print(f'Còn {len(remaining)} tên tiếng Việt' + (f' (in 2000 tên đầu)' if len(remaining) > 2000 else ''))
    sys.exit(1 if remaining else 0)


if __name__ == '__main__':
    main()
