#!/usr/bin/env python3
# KIỂM VIDEO TRÊN MAC (David 20/11/2026: "cần sắp xếp để tôi tự kiểm tra nhanh hơn cho những lần sau").
# CHỈ ĐỌC, không xoá gì. Hai phần:
#  1. CHỜ ĐĂNG (chính — David 20/11: "tôi chỉ quan tâm đến các kết quả cuối thôi"): thư mục ready-to-post/ của mỗi tập trong ~/Movies/videos —
#     bản cuối trên Mac, đã có y hệt ở cùng đường dẫn trên Drive (videos/…) và đã lên mây chưa. Đăng xong: ready-to-post.sh done <tập>.
#  2. Dự án dựng còn trên Mac — mỗi tập ~/Movies/videos/<mã video gốc>/<ngày>-<tên> (gom theo video gốc) và vlog/<tên>:
#   dung lượng · bản render đã nằm trên Drive và đã lên mây chưa · video gốc (<mã video gốc>/source/) đã có trên Drive chưa · xoá được bao nhiêu.
# "Có trên Drive" = cùng tên hoặc cùng cỡ (đúng từng byte) trong thư mục video gốc tương ứng trên Drive (videos/<mã video gốc>/);
# "đã lên mây" = cả thư mục chứa file đó trên Drive đã tải lên xong (check-drive-upload, cùng công cụ save-to-drive.sh dùng; mã
# com.google.drivefs.item-id trên file không ổn định nên không dùng). Xoá vẫn chỉ bằng save-to-drive.sh (luật "Giữ dung lượng Mac thấp").
#   python3 automation/check-mac-videos.py         → in bảng
#   trang http://localhost:8765/mac                → cùng bảng (results-viewer.py gọi check())
import os, subprocess, sys

HOME_DIRECTORY = os.path.expanduser("~")
VIDEOS_DIRECTORY = os.environ.get("CHECK_MOVIES_ROOT") or os.environ.get("VIDEOS_ROOT") or os.path.join(HOME_DIRECTORY, "Movies/videos")   # cùng biến với storage-location.sh
DRIVE = os.environ.get("DRIVE_ROOT") or os.path.join(HOME_DIRECTORY, "Library/CloudStorage/GoogleDrive-covandieuhanh@gmail.com/Drive của tôi")
VIDEO_EXTENSIONS = (".mp4", ".mov", ".m4v", ".mkv")
# thư mục trung gian khi dựng: bản chép nguồn, khung tạm, bản thử — dựng lại được, không tính là "bản render"
INTERMEDIATE_DIRECTORIES = {"ready-to-post", "motion", "public", "media", "tam", "temporary", "checks", "cat", "cuts", "src", "rekhung", "node_modules", "xem-nhe", "9-luu-cu"}   # keep-old-name: dự án cũ còn tên thư mục trung gian cũ
SOURCE_COPY_PREFIXES = ("nguon", "source-video", "sources", "raw-render", "raw-export")   # tên file là bản chép nguồn / bản xuất thô


def disk_usage(path):
    total = 0
    for root, directories, files in os.walk(path):
        for file_name in files:
            try: total += os.lstat(os.path.join(root, file_name)).st_size
            except OSError: pass
    return total


def human_size(size): return f"{size / 1e9:.1f} GB" if size >= 1e8 else f"{size / 1e6:.0f} MB"


UPLOAD_CHECKER = os.path.join(HOME_DIRECTORY, ".cache/edit-video-by-style/drive/check-drive-upload")
UPLOAD_CHECKER_SOURCE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "../skills/video-production/edit-video-by-style/scripts/check-drive-upload.swift")
_upload_cache = {}


def is_uploaded(path):   # thư mục chứa file trên Drive không còn file nào chờ tải lên
    directory = os.path.dirname(path)
    if directory not in _upload_cache:
        if not os.path.exists(UPLOAD_CHECKER) and os.path.exists(UPLOAD_CHECKER_SOURCE):
            os.makedirs(os.path.dirname(UPLOAD_CHECKER), exist_ok=True); subprocess.run(["swiftc", "-O", UPLOAD_CHECKER_SOURCE, "-o", UPLOAD_CHECKER], capture_output=True)
        # "pending=0 " là chữ in ra của công cụ check-drive-upload.swift (thuộc nhánh dựng video): số tệp chưa lên mây bằng 0.
        try: _upload_cache[directory] = "pending=0 " in subprocess.run([UPLOAD_CHECKER, directory], capture_output=True, text=True, timeout=60).stdout
        except (OSError, subprocess.TimeoutExpired): _upload_cache[directory] = False
    return _upload_cache[directory]


def drive_index(relative_paths):   # các file video trên Drive của một tập: {(tên), (cỡ)} → đường dẫn
    by_name_and_size, by_size = {}, {}
    for relative in relative_paths:
        base = os.path.join(DRIVE, relative)
        for root, _, files in os.walk(base):
            for file_name in files:
                if file_name.lower().endswith(VIDEO_EXTENSIONS):
                    path = os.path.join(root, file_name)
                    try: size = os.stat(path).st_size
                    except OSError: continue
                    by_name_and_size.setdefault((file_name, size), path); by_size.setdefault(size, path)
    return by_name_and_size, by_size


def find_on_drive(path, index):
    size = os.stat(path).st_size
    return index[0].get((os.path.basename(path), size)) or index[1].get(size)


def classify(episode):
    sources, renders = [], []
    is_source_folder = os.path.basename(episode) == "source"   # <mã video gốc>/source: mọi video trong đó là video gốc
    for root, directories, files in os.walk(episode):
        relative = os.path.relpath(root, episode).split(os.sep)
        directories[:] = [directory for directory in directories if directory not in INTERMEDIATE_DIRECTORIES]
        for file_name in files:
            if not file_name.lower().endswith(VIDEO_EXTENSIONS): continue
            path = os.path.join(root, file_name)
            if os.path.getsize(path) < 1e6: continue
            if is_source_folder or relative[0] == "source": sources.append(path)
            elif not os.path.splitext(file_name)[0].lower().startswith(SOURCE_COPY_PREFIXES): renders.append(path)
    return sources, renders


def episodes():   # <mã video gốc>/<ngày>-<tên>, <mã video gốc>/source, vlog/<tên>
    output = []
    for name in sorted(os.listdir(VIDEOS_DIRECTORY)) if os.path.isdir(VIDEOS_DIRECTORY) else []:
        path = os.path.join(VIDEOS_DIRECTORY, name)
        if os.path.isdir(path) and not name.startswith("."):
            output += [f"{name}/{child}" for child in sorted(os.listdir(path)) if os.path.isdir(os.path.join(path, child)) and not child.startswith(".")]
    return output


def check():
    rows = []
    drive_available = os.path.isdir(DRIVE)
    for relative in episodes():
        episode = os.path.join(VIDEOS_DIRECTORY, relative)
        size = disk_usage(episode); sources, renders = classify(episode)
        index = drive_index([f"videos/{relative}"] + ([f"videos/{os.path.dirname(relative)}/source"] if os.path.basename(relative) != "source" else [])) if drive_available else ({}, {})   # đúng thư mục tương ứng trên Drive (và video gốc của nhóm)
        def is_safe(path):
            drive_path = find_on_drive(path, index); return bool(drive_path) and is_uploaded(drive_path)
        safe_renders = [path for path in renders if is_safe(path)]; safe_sources = [path for path in sources if is_safe(path)]
        missing_renders = [os.path.relpath(path, episode) for path in renders if path not in safe_renders]
        missing_sources = [os.path.relpath(path, episode) for path in sources if path not in safe_sources]
        all_safe = not missing_renders and not missing_sources
        rows.append({"episode": relative, "size": size, "renders": len(renders), "safe_renders": len(safe_renders), "sources": len(sources), "safe_sources": len(safe_sources),
                     "missing_renders": missing_renders, "missing_sources": missing_sources,
                     "conclusion": ("🗑 thư mục trống — xoá tay được" if size < 1e6 and not renders and not sources
                                  else "✅ an toàn — chuyển bằng save-to-drive.sh là xoá được" if all_safe and (renders or sources)
                                  else "🆕 chưa có bản render nào (đang làm?)" if not renders and not sources
                                  else "❌ chưa an toàn — còn file chưa lên Drive"),
                     "deletable_size": size if all_safe and (renders or sources) else 0})
    return {"drive": drive_available, "rows": rows, "waiting_to_post": waiting_to_post() if drive_available else []}


def waiting_to_post():
    rows = []
    for episode in episodes():
        base = os.path.join(VIDEOS_DIRECTORY, episode, "ready-to-post")
        if not os.path.isdir(base): continue
        videos, missing = [], []
        for root, _, files in os.walk(base):
            for file_name in files:
                if file_name.startswith(".") or file_name == "posted.txt": continue
                path = os.path.join(root, file_name); relative = os.path.relpath(path, base); drive_path = os.path.join(DRIVE, "videos", episode, "ready-to-post", relative)
                if file_name.lower().endswith(VIDEO_EXTENSIONS): videos.append(relative)
                uploaded = os.path.isfile(drive_path) and os.path.getsize(drive_path) == os.path.getsize(path) and is_uploaded(drive_path)
                if not uploaded: missing.append(relative)
        rows.append({"episode": episode, "size": disk_usage(base), "videos": sorted(videos), "missing": missing,
                     "conclusion": "✅ có trên Mac + Drive — sẵn sàng đăng" if not missing else "⚠️ Drive chưa đủ — chạy ready-to-post.sh send"})
    return rows


def table(report):
    if not report["drive"]: return "⚠️ Google Drive chưa mở: không kiểm được. Mở app Google Drive rồi chạy lại."
    waiting = report.get("waiting_to_post") or []
    lines = ["## Chờ đăng (ready-to-post/ trong mỗi tập ở ~/Movies/videos)", ""]
    if not waiting: lines.append("Không có bản cuối nào chờ đăng.")
    else:
        lines += ["| Tập | Video | Dung lượng | Kết luận |", "|---|---|---|---|"]
        lines += [f"| {row['episode']} | {len(row['videos'])} | {human_size(row['size'])} | {row['conclusion']} |" for row in waiting]
    lines += ["", "## Dự án dựng còn trên Mac", ""]
    if not report["rows"]: return "\n".join(lines + ["Không còn — Mac chỉ giữ bản cuối."])
    lines += ["| Tập | Dung lượng | Bản render trên Drive | Bản gốc trên Drive | Kết luận |", "|---|---|---|---|---|"]
    for row in report["rows"]:
        lines.append(f"| {row['episode']} | {human_size(row['size'])} | {row['safe_renders']}/{row['renders']} | {row['safe_sources']}/{row['sources']} | {row['conclusion']} |")
    total = sum(row["deletable_size"] for row in report["rows"])
    lines.append(f"\nXoá được ngay (chạy save-to-drive.sh): **{human_size(total)}**.")
    for row in report["rows"]:
        if row["missing_renders"] or row["missing_sources"]:
            lines.append(f"\n**{row['episode']}** còn thiếu trên Drive:")
            lines += [f"- render: {item}" for item in row["missing_renders"][:8]] + [f"- gốc: {item}" for item in row["missing_sources"][:8]]
    return "\n".join(lines)


if __name__ == "__main__":
    print(table(check()))
