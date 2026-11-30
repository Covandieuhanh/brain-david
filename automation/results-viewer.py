# Trang xem kết quả (David 13/11/2026: "xem được đầy đủ mọi kết quả của từng video làm ra").
# Chỉ ĐỌC, không dựng, không tốn token. Gom mỗi tập từ bốn nguồn rồi trả một trang web:
#   1. ~/Movies/videos/<mã video gốc>/<ngày>-<tên>   — đang làm trên Mac (mới nhất)
#   2. Drive videos/<mã video gốc>/<ngày>-<tên>      — dự án đã xong (thumbnail, publishing.md, lời từng clip, số liệu)
#   3. ready-to-post/ trong mỗi tập (máy và Drive)    — thành quả video giao David
#   Gom theo video gốc (David xác nhận hai lần ngày 29/11/2026), cùng đường dẫn trên máy và Drive.
#   4. ~/Movies/_content-catalog/content-catalog.md  — kết luận lọc, điểm, kênh, lịch, trạng thái
#   python3 automation/results-viewer.py            → http://localhost:8765 (mở luôn trình duyệt; --not-opened để không mở)
# Giao diện (David 13/11/2026: "xem được video và ảnh bìa ngay khi mở, giảm thao tác, file ấn mới xem"): mỗi tập một hàng
# bìa · bản dài · clip phát ngay tại chỗ; bài đăng, kế hoạch, lời clip, số liệu ẩn sau nút "Tài liệu", bấm mở khung xem có nút chép.
import html, http.server, os, re, socketserver, sys, time, urllib.parse, webbrowser

HOME_DIRECTORY = os.path.expanduser("~")
DRIVE = os.environ.get("DRIVE_ROOT") or os.path.join(HOME_DIRECTORY, "Library/CloudStorage/GoogleDrive-covandieuhanh@gmail.com/Drive của tôi")   # cùng biến môi trường với drive-shared.sh
ROOTS = {  # id → (thư mục, nhãn)
    "mac": (os.environ.get("VIDEOS_ROOT") or os.path.join(HOME_DIRECTORY, "Movies/videos"), "Mac · đang làm"),   # cùng biến môi trường với storage-location.sh
    "drive": (os.path.join(DRIVE, "videos"), "Drive · dự án"),
    "post": (os.path.join(HOME_DIRECTORY, "Documents/1-career/posts"), "Bài đăng Facebook cá nhân"),
}
CATALOG_FILE = os.path.join(HOME_DIRECTORY, "Movies/_content-catalog/content-catalog.md")
PORT = int(os.environ.get("PORT", 8765))
VIDEO_EXTENSIONS, IMAGE_EXTENSIONS = (".mp4", ".mov", ".m4v"), (".jpg", ".jpeg", ".png", ".webp")
ALIAS = {}   # tên cũ → tên mới của cùng một tập (để trống: mọi nơi đã cùng tên)
DISPLAY_NAMES = {  # tên hiển thị gọn
    "busy-all-day": "Bận cả ngày mà không ra kết quả", "marketing-pain-points-and-needs": "Marketing là nỗi đau và nhu cầu", "tailored-ai-solution": "May đo giải pháp AI", "partnership-call": "Cuộc gọi hợp tác", "commodity-trading": "Lý do chọn giao dịch hàng hoá",
    "becoming-a-trainer": "Trainer cho người làm trainer", "goals-and-mission": "Mục tiêu và sứ mệnh", "retaking-university-exam": "Thi lại 4 lần đại học",
    "focus": "Sự tập trung", "wealthy-life": "Cuộc sống giàu có", "dont-buy-what-you-like": "Đừng mua những thứ bạn thích",
    "five-money-principles": "5 nguyên tắc quản lý tiền", "daily-walking": "Đi bộ hằng ngày", "small-habits": "Thói quen nhỏ (phơi nắng)",
    "coin-cycle": "Vòng đồng xu cổ", "nang-luc": "Năng lực (thumbnail)", "vlog-the-view-vung-tau": "Vlog The View Vũng Tàu",
    "vlog-nhan-xe-vf3": "Vlog nhận xe VF3", "vlog-mieu-ba-cam": "Vlog Miếu Bà Cam",
}
SKIPPED_DIRECTORIES = {"ready-to-post", "source", "checks", "motion", "images", "src", "node_modules", "references", "media", "1-source", "9-luu-cu", "contact-sheet", "small-images", "public"}

# ---------- đọc ----------
def list_visible(path):
    try: return sorted(file_name for file_name in os.listdir(path) if not file_name.startswith("."))
    except OSError: return []

def is_file(path): return os.path.isfile(path)

class Episode:
    def __init__(self, key):
        self.key, self.sources, self.mtime = key, [], 0
        self.long_videos, self.thumbnails, self.long_texts = [], [], []        # (root, rel)
        self.clips = {}                                       # chữ cái → {"videos": [...], "texts": [...]}
        self.highlight_texts, self.others = [], []
        self.catalog_rows = []
    def add(self, target_list, root, relative_path):
        path = os.path.join(ROOTS[root][0], relative_path)
        try: size = os.path.getsize(path); self.mtime = max(self.mtime, os.path.getmtime(path))
        except OSError: return
        is_text = relative_path.lower().endswith((".md", ".txt"))   # chữ: trùng tên là trùng (giữ nguồn đọc trước = mới hơn); video, ảnh: trùng dung lượng
        for index, (existing_root, existing_path) in enumerate(target_list):
            if (os.path.basename(existing_path) == os.path.basename(relative_path)) if is_text else (os.path.getsize(os.path.join(ROOTS[existing_root][0], existing_path)) == size):
                if os.path.basename(relative_path).startswith("thumbnail"): target_list[index] = (root, relative_path)   # ảnh David đã chọn thắng bản trùng
                return
        target_list.append((root, relative_path))
    def clip(self, letter): return self.clips.setdefault(letter.upper(), {"videos": [], "texts": []})

def scan_project(episode, root, relative_path):
    """Một thư mục dự án kiểu episode-x/{2-full-version,3-highlights} hoặc phẳng (vlog/x, edit-…)."""
    base = os.path.join(ROOTS[root][0], relative_path)
    episode.sources.append(ROOTS[root][1])
    long_folder = os.path.join(relative_path, "2-full-version") if os.path.isdir(os.path.join(base, "2-full-version")) else None
    if not long_folder and not os.path.isdir(os.path.join(base, "3-highlights")): long_folder = relative_path          # dự án phẳng
    for subfolder in ([long_folder] if long_folder else []) + [os.path.join(relative_path, folder) for folder in list_visible(base) if folder not in ("2-full-version", "3-highlights") and folder not in SKIPPED_DIRECTORIES and os.path.isdir(os.path.join(base, folder))]:
        subfolder_path = os.path.join(ROOTS[root][0], subfolder)
        for file_name in list_visible(subfolder_path):
            child_path = os.path.join(subfolder, file_name); lower_name = file_name.lower()
            if lower_name.endswith(VIDEO_EXTENSIONS) and ("final" in lower_name or subfolder != relative_path): episode.add(episode.long_videos, root, child_path)
            elif lower_name.endswith(IMAGE_EXTENSIONS) and "@160" not in lower_name and subfolder != relative_path: episode.add(episode.thumbnails, root, child_path)
            elif lower_name.endswith((".md", ".txt")) and lower_name not in ("image-credits.txt", "type.txt", "style.md", "process-tree.md"): episode.add(episode.long_texts, root, child_path)
        publishing_folder = os.path.join(subfolder_path, "publishing")
        for file_name in list_visible(publishing_folder):
            child_path = os.path.join(subfolder, "publishing", file_name); lower_name = file_name.lower()
            if lower_name.endswith(VIDEO_EXTENSIONS): episode.add(episode.long_videos, root, child_path)
            elif lower_name.endswith(IMAGE_EXTENSIONS) and "@160" not in lower_name: episode.add(episode.thumbnails, root, child_path)
            elif lower_name.endswith((".md", ".txt")): episode.add(episode.long_texts, root, child_path)
    highlights_path = os.path.join(relative_path, "3-highlights"); highlights_folder = os.path.join(ROOTS[root][0], highlights_path)
    for file_name in list_visible(highlights_folder):
        child_path = os.path.join(highlights_path, file_name); match = re.match(r"clip-([a-z])$", file_name, re.I)
        if match:
            for clip_file in list_visible(os.path.join(highlights_folder, file_name)):
                if clip_file.lower().endswith(VIDEO_EXTENSIONS): episode.add(episode.clip(match.group(1))["videos"], root, os.path.join(child_path, clip_file))
        elif file_name.lower().endswith((".md",)): episode.add(episode.highlight_texts, root, child_path)
    for file_name in list_visible(os.path.join(highlights_folder, "cuts")):
        match = re.match(r"([A-Z])\.md$", file_name)
        if match: episode.add(episode.clip(match.group(1))["texts"], root, os.path.join(highlights_path, "cuts", file_name))

def scan_ready_to_post(episode, root, relative_path):
    """Thư mục ready-to-post/ của một tập: long-version/, highlight/, bài đăng, ảnh bìa."""
    base = os.path.join(ROOTS[root][0], relative_path)
    if is_file(base): return episode.add(episode.long_videos, root, relative_path)
    for folder in [""] + [child for child in list_visible(base) if os.path.isdir(os.path.join(base, child))]:
        for file_name in list_visible(os.path.join(base, folder)):
            child_path = os.path.join(relative_path, folder, file_name); lower_name = file_name.lower(); match = re.match(r"clip-([a-z])\.", lower_name)
            if os.path.isdir(os.path.join(base, folder, file_name)): continue
            if folder == "highlight" and match and lower_name.endswith(VIDEO_EXTENSIONS): episode.add(episode.clip(match.group(1))["videos"], root, child_path)
            elif lower_name.endswith(VIDEO_EXTENSIONS): episode.add(episode.long_videos, root, child_path)
            elif lower_name.endswith(IMAGE_EXTENSIONS) and "@160" not in lower_name: episode.add(episode.thumbnails, root, child_path)
            elif lower_name.endswith((".md", ".txt")): episode.add(episode.long_texts, root, child_path)

def read_catalog():
    """Bảng sổ danh mục → [(dict cột, các khoá tập nhắc tới)]."""
    try: lines = open(CATALOG_FILE, encoding="utf-8").read().split("\n")
    except OSError: return []
    rows, header = [], None
    for line in lines:
        if not line.startswith("|"): header = None if not line.strip() else header; continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if header is None: header = cells; continue
        if set("".join(cells)) <= set("-: "): continue
        row = dict(zip(header, cells)); text = line
        keys = set(re.findall(r"episode-([a-z0-9-]+[a-z0-9])", text))
        for group in re.findall(r"episode-\{([^}]+)\}", text): keys |= set(group.split(","))
        for vlog_name in re.findall(r"vlog/([a-z0-9-]+)", text): keys.add("vlog-" + vlog_name)
        if "The View" in text: keys.add("vlog-the-view-vung-tau")
        if "VF3" in text: keys.add("vlog-nhan-xe-vf3")
        if "Miếu Bà Cam" in text: keys.add("vlog-mieu-ba-cam")
        rows.append((row, {ALIAS.get(key, key) for key in keys}))
    return rows

def group_label(key):
    if key.startswith(("thu-", "mau-")) or "-thu-" in key or key.startswith("edit-"): return "Bản thử"
    return ""

def all_episodes():
    episodes_by_key = {}
    def get_episode(key): key = ALIAS.get(key, key); return episodes_by_key.setdefault(key, Episode(key))
    first_source_by_name = {}   # tên tập → mã video gốc đầu tiên dùng tên đó
    for root in ("mac", "drive"):   # máy trước (mới hơn), rồi Drive; cùng đường dẫn videos/<mã video gốc>/<ngày>-<tên>
        root_path = ROOTS[root][0]
        for source_id in list_visible(root_path):
            if source_id == "vlog":
                for vlog_name in list_visible(os.path.join(root_path, source_id)):
                    path = os.path.join(root_path, source_id, vlog_name)
                    if os.path.isdir(path) and not vlog_name.startswith("_") and re.fullmatch(r"[a-z0-9-]+", vlog_name):
                        scan_project(get_episode("vlog-" + vlog_name), root, os.path.join(source_id, vlog_name))
                if os.path.isdir(os.path.join(root_path, source_id, "ready-to-post")): scan_ready_to_post(get_episode("vlog"), root, os.path.join(source_id, "ready-to-post"))
                continue
            for build_folder in list_visible(os.path.join(root_path, source_id)):
                match = re.match(r"\d{4}-\d{2}-\d{2}-(.+)$", build_folder)
                if not match or not os.path.isdir(os.path.join(root_path, source_id, build_folder)): continue
                key = match.group(1)   # tên tập không có ngày; trùng tên với tập của video gốc khác (session, full-version, vertical…) thì kèm mã video gốc
                if key == "session" or first_source_by_name.setdefault(key, source_id) != source_id: key = f"{source_id}-{key}"
                relative_path = os.path.join(source_id, build_folder)
                scan_project(get_episode(key), root, relative_path)
                if os.path.isdir(os.path.join(root_path, relative_path, "ready-to-post")): scan_ready_to_post(get_episode(key), root, os.path.join(relative_path, "ready-to-post"))
    for row, keys in read_catalog():
        for key in keys:
            if key in episodes_by_key: episodes_by_key[key].catalog_rows.append(row)
    out = [episode for episode in episodes_by_key.values() if episode.long_videos or episode.thumbnails or episode.long_texts or any(clip["videos"] or clip["texts"] for clip in episode.clips.values())]
    return sorted(out, key=lambda episode: -episode.mtime)

# ---------- hiển thị ----------
def inline(line):
    line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
    line = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<i>\1</i>", line)
    line = re.sub(r"`(.+?)`", r"<code>\1</code>", line)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target=_blank>\1</a>', line)

def md(text):
    """Markdown tối giản → HTML: tiêu đề, gạch đầu dòng, danh sách số, bảng, đậm, nghiêng, mã, đoạn."""
    out, table_rows = [], []
    def flush():
        if not table_rows: return
        rows = [row for row in table_rows if not set("".join(row)) <= set("-: ")]
        header_html = "".join(f"<th>{inline(cell)}</th>" for cell in rows[0]) if rows else ""
        body_html = "".join("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in row) + "</tr>" for row in rows[1:])
        out.append(f"<div class=table-wrap><table><tr>{header_html}</tr>{body_html}</table></div>"); table_rows.clear()
    for line in html.escape(text, quote=False).split("\n"):
        if line.lstrip().startswith("|"): table_rows.append([cell.strip() for cell in line.strip().strip("|").split("|")]); continue
        flush()
        match = re.match(r"^(#{1,4}) (.*)", line)
        if match: out.append(f"<h{len(match.group(1)) + 2}>{inline(match.group(2))}</h{len(match.group(1)) + 2}>")
        elif re.match(r"^\s*[-*] ", line): out.append(f"<div class=list-item>• {inline(line.lstrip()[2:])}</div>")
        elif re.match(r"^\s*\d+[.)] ", line): out.append(f"<div class=list-item>{inline(line.strip())}</div>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    flush()
    return "\n".join(out)

def url(root, relative_path): return f"/file/{root}/" + urllib.parse.quote(relative_path)
def esc(value): return html.escape(str(value))
def display_name(episode): return DISPLAY_NAMES.get(episode.key, episode.key.replace("-", " ").capitalize())

def video_label(name):
    name = name.lower()
    if "xem" in name or "dien-thoai" in name: return "Bản nhẹ điện thoại"
    if "without-teaser" in name: return "Bản không teaser"
    return "Bản dài"

def is_main_video(name): return video_label(name) == "Bản dài"
def is_chosen_thumbnail(item): return os.path.basename(item[1]).lower().startswith("thumbnail")
def quote_path(relative_path): return urllib.parse.quote(relative_path)

TEXT_LABELS = {"publishing.md": "Bài phát hành", "posting.md": "Bài đăng clip", "chapters.txt": "Chương YouTube",
            "posting-plan.md": "Kế hoạch đăng", "scene-plan.md": "Kế hoạch cảnh", "cut-plan.md": "Kế hoạch cắt",
            "montage-plan.md": "Kế hoạch ghép", "metrics.md": "Số liệu"}

def read(root, relative_path):
    try: return open(os.path.join(ROOTS[root][0], relative_path), encoding="utf-8").read()
    except Exception: return ""

def is_empty_metrics(text):
    """Mẫu số liệu chưa điền?"""
    return "<tên video>" in text or not re.search(r"\|[^|\n]*\|\s*[^|\s][^|\n]*\|", text.split("## Sau 7 ngày")[-1].split("\n", 3)[-1])

def sort_texts(target_list):
    order = list(TEXT_LABELS)
    return sorted(target_list, key=lambda item: order.index(os.path.basename(item[1])) if os.path.basename(item[1]) in order else 99)

FOLDER_ICON = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4l2 2.5h9A1.5 1.5 0 0 1 21 9v9.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/></svg><span>Finder</span>'
def finder_path(item): return f"{item[0]}/{quote_path(item[1])}"

def media_video(root, relative_path, label, vertical=False):
    return (f'<figure class="media{" vertical" if vertical else ""}"><video controls playsinline preload=none poster="/poster/{root}/{quote_path(relative_path)}" src="{url(root, relative_path)}"></video>'
            f'<figcaption>{esc(label)}</figcaption><button class=finder-button onclick="finder(\'{root}/{quote_path(relative_path)}\',event)" title="Mở trong Finder">{FOLDER_ICON}</button></figure>')

def media_image(root, relative_path, label):
    return (f'<figure class=media><img loading=lazy src="{url(root, relative_path)}" onclick="viewImage(this.src)" alt="">'
            f'<figcaption>{esc(label)}</figcaption><button class=finder-button onclick="finder(\'{root}/{quote_path(relative_path)}\',event)" title="Mở trong Finder">{FOLDER_ICON}</button></figure>')

def button(label, onclick, disabled=False):
    return f'<button class=file-button{" disabled" if disabled else ""} onclick="{esc(onclick)}"{" disabled" if disabled else ""}>{esc(label)}</button>'

def status_html(episode):
    out = ""
    for row in episode.catalog_rows:
        cells = "".join(f"<div><span>{esc(key)}</span>{inline(esc(value))}</div>" for key, value in row.items() if value and key != "Tài nguyên")
        out += f'<div class=resource>{inline(esc(row.get("Tài nguyên", "")))}</div><div class=key-values>{cells}</div>'
    return out

def section(episode):
    key = episode.key
    thumbs = sorted(episode.thumbnails, key=lambda item: not is_chosen_thumbnail(item))
    covers = [item for item in thumbs if is_chosen_thumbnail(item)][:1] or thumbs          # đã chọn → chỉ hiện ảnh chọn; chưa chọn → hiện mọi phương án
    main_videos = [item for item in episode.long_videos if is_main_video(item[1])] or episode.long_videos[:1]
    strip = "".join(media_video(*item, "Bản dài") for item in main_videos)
    for letter in sorted(episode.clips):
        videos = episode.clips[letter]["videos"]
        strip += media_video(*videos[-1], f"Clip {letter}", vertical=True) if videos else f'<figure class="media vertical pending"><div>Clip {letter}<br><small>đang dựng</small></div><figcaption>Clip {letter}</figcaption></figure>'
    strip += "".join(media_image(*item, "Bìa đã chọn" if is_chosen_thumbnail(item) else f"Bìa {index + 1}" if len(covers) > 1 else "Bìa") for index, item in enumerate(covers))
    # Tài liệu: ẩn sau một nút
    files, seen = [], set()
    for item in sort_texts(episode.long_texts + episode.highlight_texts):
        file_name = os.path.basename(item[1]); text = read(*item)
        if not text.strip() or file_name in seen: continue   # cùng tên ở hai nguồn (dự án + deliverables) → giữ bản đọc trước
        seen.add(file_name)
        label = TEXT_LABELS.get(file_name, file_name)
        if file_name == "metrics.md" and is_empty_metrics(text): files.append(button(f"{label}: chưa có", "", True)); continue
        files.append(button(label, f"viewDocument('/document/{item[0]}/{quote_path(item[1])}','{esc(display_name(episode))} · {label}','{finder_path(item)}')"))
    for letter in sorted(episode.clips):
        for item in episode.clips[letter]["texts"]: files.append(button(f"Lời clip {letter}", f"viewDocument('/document/{item[0]}/{quote_path(item[1])}','{esc(display_name(episode))} · Lời clip {letter}','{finder_path(item)}')"))
    for item in episode.long_videos:
        if item not in main_videos: files.append(button(video_label(item[1]), f"playVideo('{url(*item)}','{finder_path(item)}')"))
    for index, item in enumerate(thumbs):
        if item not in covers: files.append(button(f"Bìa phương án {index}", f"viewImage('{url(*item)}','{finder_path(item)}')"))
    if episode.catalog_rows: files.insert(0, button("Lọc & trạng thái", f"viewTemplate('status-{key}','{esc(display_name(episode))} · Lọc & trạng thái')"))
    status = episode.catalog_rows[-1].get("Trạng thái", "") if episode.catalog_rows else ""
    first_item = (main_videos + [video for clip in episode.clips.values() for video in clip["videos"]] + episode.thumbnails + episode.long_texts + episode.highlight_texts)[:1]
    folder_button = (f'<button class="more folder-button" onclick="finder(\'{first_item[0][0]}/{quote_path(first_item[0][1].split("/")[0])}\',event)" title="Mở thư mục tập trong Finder">{FOLDER_ICON}</button>' if first_item else "")
    chip = f'<span class=chip title="{esc(re.sub(r"[`*]", "", status))}">{esc(re.sub(r"[`*]", "", status))}</span>' if status else ""
    document_count = len([file_name for file_name in files if "disabled" not in file_name])
    return (f'<section class=episode id="episode-{esc(key)}" data-test="{1 if group_label(key) else 0}" data-search="{esc((display_name(episode) + " " + key + " " + status).lower())}">'
            f'<div class=episode-header><h2>{esc(display_name(episode))}</h2>{chip}'
            f'{f"<button class=more onclick=toggleFiles(this)>Tài liệu · {document_count}</button>" if files else ""}{folder_button}</div>'
            f'<div class=strip>{strip or "<div class=empty>Chưa có video</div>"}</div>'
            f'<div class=files hidden>{"".join(files)}</div>'
            f'{f"<template id=status-{esc(key)}>{status_html(episode)}</template>" if episode.catalog_rows else ""}</section>')

def page_home(episodes):
    count = sum(1 for episode in episodes if not group_label(episode.key)); test_count = len(episodes) - count
    return (f'<header><h1>Kết quả video</h1><a class=nav href=/post>Bài đăng →</a><a class=nav href=/mac>Chờ đăng →</a><span class=counter>{count} video</span>'
            f'<input id=search type=search placeholder="Tìm…" oninput="filterEpisodes()">'
            f'{f"<label class=test-toggle><input type=checkbox id=show-tests onchange=filterEpisodes()> Bản thử ({test_count})</label>" if test_count else ""}</header>'
            + "".join(section(episode) for episode in episodes)
            + '<dialog id=dialog><div class=dialog-header><b id=dialog-title></b><button id=dialog-finder onclick="finder(currentFinderPath,event)">Mở trong Finder</button><button id=copy-button onclick="copyDialog()">Chép</button><button onclick="dialogElement.close()" aria-label="Đóng">✕</button></div><div id=dialog-body></div></dialog>')

CSS = """
:root{--background:#121216;--card:#1c1c22;--card2:#26262e;--text:#ececf1;--dim:#8d8d99;--accent:#ff7a2f;--border:#2c2c36;--media-height:230px}
*{box-sizing:border-box} body{margin:0;background:var(--background);color:var(--text);font:15px/1.55 -apple-system,system-ui,sans-serif}
main{max-width:1400px;margin:0 auto;padding:0 20px 80px}
header{position:sticky;top:0;z-index:5;background:rgba(18,18,22,.92);backdrop-filter:blur(10px);display:flex;align-items:center;gap:14px;flex-wrap:wrap;padding:14px 0;margin-bottom:6px;border-bottom:1px solid var(--border)}
h1{margin:0;font-size:20px;letter-spacing:.01em} .nav{color:var(--accent);text-decoration:none;font-size:14px;border:1px solid var(--border);border-radius:999px;padding:4px 12px} .nav:hover{border-color:var(--accent)} .counter{color:var(--dim);font-size:13px}
#search{margin-left:auto;width:220px;padding:7px 12px;border-radius:8px;border:1px solid var(--border);background:var(--card);color:var(--text);font-size:14px}
.test-toggle{color:var(--dim);font-size:13px;display:flex;gap:6px;align-items:center;cursor:pointer}
.episode{padding:22px 0 8px;border-bottom:1px solid var(--border)} .episode[hidden]{display:none}
.episode-header{display:flex;align-items:center;gap:10px;margin-bottom:12px;min-width:0}
h2{margin:0;font-size:17px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:none;max-width:60%}
.chip{color:var(--dim);font-size:12.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1}
.more{flex:none;margin-left:auto;background:var(--card2);color:var(--text);border:1px solid var(--border);border-radius:999px;padding:5px 14px;font-size:13px;cursor:pointer}
.more:hover,.more.on{border-color:var(--accent);color:var(--accent)}
.strip{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x proximity;padding-bottom:8px;scrollbar-width:thin}
.media{margin:0;flex:none;scroll-snap-align:start;position:relative}
.media video,.media img{display:block;height:var(--media-height);width:auto;max-width:min(86vw,520px);aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:#000;cursor:pointer}
.media.vertical video{aspect-ratio:9/16} .media img{object-fit:contain;background:#000}
.media figcaption{position:absolute;left:8px;top:8px;background:rgba(0,0,0,.6);color:#fff;font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:6px;pointer-events:none}
.finder-button{position:absolute;right:8px;top:8px;display:flex;gap:4px;align-items:center;background:rgba(0,0,0,.6);color:#fff;border:0;border-radius:6px;padding:3px 8px;font-size:11.5px;font-weight:600;cursor:pointer}
.finder-button:hover,.folder-button:hover{background:var(--accent);color:#fff} .finder-button.ok,.folder-button.ok{background:#2e9e5b;color:#fff}
.folder-button{display:flex;align-items:center;gap:4px;padding:5px 10px} .media.vertical .finder-button span{display:none}
.media video:not([data-play]) + figcaption{opacity:1} .media video[data-play] + figcaption{opacity:0}
.pending div{height:var(--media-height);aspect-ratio:9/16;border:1px dashed var(--border);border-radius:10px;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--dim);font-size:14px}
.empty{color:var(--dim);font-size:13px;padding:10px 0}
.files[hidden]{display:none} .files{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px}
.file-button{background:var(--card);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:6px 12px;font-size:13px;cursor:pointer}
.file-button:hover{border-color:var(--accent)} .file-button.disabled{color:var(--dim);cursor:default;border-style:dashed}
dialog{width:min(860px,94vw);max-height:88vh;padding:0;border:1px solid var(--border);border-radius:14px;background:var(--card);color:var(--text)}
dialog::backdrop{background:rgba(0,0,0,.7)}
.dialog-header{position:sticky;top:0;display:flex;gap:10px;align-items:center;padding:12px 16px;background:var(--card);border-bottom:1px solid var(--border)}
.dialog-header b{flex:1;font-size:14px} .dialog-header button{background:var(--card2);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:4px 12px;cursor:pointer;font-size:13px}
#dialog-body{padding:6px 20px 20px;overflow:auto} #dialog-body img,#dialog-body video{max-width:100%;max-height:78vh;display:block;margin:10px auto;border-radius:8px}
#dialog-body h3,#dialog-body h4,#dialog-body h5{color:var(--accent);margin:18px 0 6px} #dialog-body p{margin:6px 0} #dialog-body .list-item{margin:2px 0 2px 8px} code{color:var(--accent)}
pre{white-space:pre-wrap;font:13px/1.6 ui-monospace,monospace} .table-wrap{overflow-x:auto} table{border-collapse:collapse;margin:8px 0;font-size:13px}
td,th{border:1px solid var(--border);padding:4px 8px;text-align:left;vertical-align:top}
.resource{font-weight:600;margin:14px 0 8px} .key-values{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px 16px;font-size:14px}
.key-values span{display:block;color:var(--dim);font-size:12px}
@media(max-width:700px){:root{--media-height:190px} main{padding:0 16px 60px} #search{width:100%;margin-left:0;order:3} h2{max-width:100%;white-space:normal} .episode-header{flex-wrap:wrap} .chip{flex-basis:100%;order:3}}
"""
JS = r"""
const dialogElement=document.getElementById('dialog'),dialogTitle=document.getElementById('dialog-title'),dialogBody=document.getElementById('dialog-body'),copyButton=document.getElementById('copy-button');
function toggleFiles(button){const files=button.closest('.episode').querySelector('.files');files.hidden=!files.hidden;button.classList.toggle('on',!files.hidden)}
let currentFinderPath='';const dialogFinderButton=document.getElementById('dialog-finder');
function showDialog(title,content,copyable,finderPath){dialogTitle.textContent=title;dialogBody.innerHTML=content;copyButton.hidden=!copyable;currentFinderPath=finderPath||'';dialogFinderButton.hidden=!finderPath;dialogElement.showModal();dialogBody.scrollTop=0}
async function viewDocument(address,title,finderPath){showDialog(title,'<p style="color:var(--dim)">Đang mở…</p>',true,finderPath);dialogBody.innerHTML=await (await fetch(address)).text()}
function finder(path,event){event&&(event.preventDefault(),event.stopPropagation());const button=event&&event.currentTarget;fetch('/finder/'+path,{method:'POST'}).then(()=>{if(button){button.classList.add('ok');setTimeout(()=>button.classList.remove('ok'),1200)}})}
function viewTemplate(templateId,title){showDialog(title,document.getElementById(templateId).innerHTML,true)}
function viewImage(address,finderPath){showDialog('Ảnh bìa','<img src="'+address+'">',false,finderPath)}
function playVideo(address,finderPath){showDialog('Video','<video controls autoplay playsinline src="'+address+'"></video>',false,finderPath)}
function copyDialog(){navigator.clipboard.writeText(dialogBody.innerText).then(()=>{copyButton.textContent='Đã chép';setTimeout(()=>copyButton.textContent='Chép',1500)})}
dialogElement.addEventListener('close',()=>{dialogBody.querySelectorAll('video').forEach(video=>video.pause())});
dialogElement.addEventListener('click',event=>{if(event.target===dialogElement)dialogElement.close()});
document.addEventListener('play',event=>{document.querySelectorAll('video').forEach(video=>{if(video!==event.target)video.pause()});event.target.dataset.play=1},true);
// khung đúng tỉ lệ thật của video (ngang hoặc dọc) theo ảnh đại diện
document.querySelectorAll('.media video').forEach(video=>{const image=new Image();image.onload=()=>{video.style.aspectRatio=image.naturalWidth+'/'+image.naturalHeight};image.src=video.poster});
document.querySelectorAll('.media img').forEach(image=>{const fit=()=>{image.style.aspectRatio=image.naturalWidth+'/'+image.naturalHeight};image.complete?fit():image.onload=fit});
function filterEpisodes(){const query=document.getElementById('search').value.toLowerCase().trim(),checkbox=document.getElementById('show-tests'),showTests=checkbox&&checkbox.checked;
 document.querySelectorAll('.episode').forEach(episode=>{episode.hidden=(episode.dataset.test==='1'&&!showTests)||(query&&!episode.dataset.search.includes(query))})}
filterEpisodes();
if(location.hash){const target=document.querySelector(location.hash);target&&target.scrollIntoView()}
"""

def document_html(root, relative_path):
    text = read(root, relative_path)
    return f"<pre>{esc(text)}</pre>" if relative_path.endswith(".txt") else md(text)

def page(selected):
    episodes = all_episodes()
    return (f'<!doctype html><html lang=vi><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'
            f"<title>Kết quả video</title><style>{CSS}</style><main>{page_home(episodes)}</main><script>{JS}</script></html>")

# ---------- trang video trên Mac (David 20/11/2026: "sắp xếp để tôi tự kiểm tra nhanh hơn") — chỉ đọc, gọi check-mac-videos.py ----------
def page_mac():
    import importlib.util
    spec = importlib.util.spec_from_file_location("check_mac_videos", os.path.join(os.path.dirname(os.path.realpath(__file__)), "check-mac-videos.py"))
    mac_check = importlib.util.module_from_spec(spec); spec.loader.exec_module(mac_check)
    report = mac_check.check()
    head = ('<header><h1>Chờ đăng</h1><a class=nav href=/>← Kết quả video</a>'
            '<span class=counter>bản cuối chưa đăng trên Mac · chỉ đọc</span></header>')
    table_html = lambda columns, rows: ("<div style='overflow-x:auto'><table style='border-collapse:collapse;width:100%'><tr style='text-align:left;color:var(--dim)'>"
                             + "".join(f"<th>{column}</th>" for column in columns) + "</tr>" + rows + "</table></div>")
    if not report["drive"]: return _mac_html(head + "<p>⚠️ Google Drive chưa mở, không kiểm được. Mở app Google Drive rồi tải lại trang.</p>")
    waiting = report["waiting_to_post"]
    body = "<h2 style='margin:18px 0 8px'>Bản cuối chờ đăng</h2>"
    if not waiting: body += "<p class=counter>Không có bản cuối nào chờ đăng.</p>"
    else:
        body += ("<p class=counter>Mở trong Finder: <code>~/Movies/videos/&lt;mã video gốc&gt;/&lt;tập&gt;/ready-to-post/</code> (long-version, highlight, bài đăng). Đăng xong nhắn Claude "
                 "\"đã đăng &lt;tập&gt;\" — kiểm Drive rồi mới xoá bản Mac.</p>")
        body += table_html(["Tập", "Video", "Dung lượng", "Kết luận"], "".join(
            f"<tr><td>{esc(display_name(type('EpisodeName', (), {'key': row['episode'].removeprefix('episode-')})))}<div class=counter>{esc(row['episode'])}</div></td>"
            f"<td>{''.join(f'<div>{esc(video)}</div>' for video in row['videos'])}</td><td>{mac_check.human_size(row['size'])}</td><td>{esc(row['conclusion'])}"
            + "".join(f"<div class=counter>thiếu trên Drive: {esc(item)}</div>" for item in row['missing'][:6]) + "</td></tr>" for row in waiting))
    project_rows = report["rows"]
    body += "<h2 style='margin:28px 0 8px'>Dự án dựng còn trên Mac</h2>"
    if not project_rows: body += "<p class=counter>Không còn — Mac chỉ giữ bản cuối.</p>"
    else:
        body += (f"<p class=counter>Dự án chỉ cần khi đang dựng. Xong thì chuyển lên Drive (save-to-drive.sh). Xoá được ngay: "
                 f"<b>{mac_check.human_size(sum(row['deletable_size'] for row in project_rows))}</b>.</p>")
        body += table_html(["Tập", "Dung lượng", "Render trên Drive", "Gốc trên Drive", "Kết luận"], "".join(
            f"<tr><td>{esc(row['episode'])}</td><td>{mac_check.human_size(row['size'])}</td><td>{row['safe_renders']}/{row['renders']}</td><td>{row['safe_sources']}/{row['sources']}</td>"
            f"<td>{esc(row['conclusion'])}" + "".join(f"<div class=counter>thiếu: {esc(item)}</div>" for item in (row['missing_renders'] + row['missing_sources'])[:6]) + "</td></tr>" for row in project_rows))
    return _mac_html(head + body)


def _mac_html(inner):
    return (f'<!doctype html><html lang=vi><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'
            f"<title>Chờ đăng</title><style>{CSS} td,th{{padding:10px 12px;border-bottom:1px solid var(--border);vertical-align:top}} code{{color:var(--accent)}}</style>"
            f"<main>{inner}</main></html>")

# ---------- trang bài đăng (David 17/11/2026: "tạo riêng 1 trang … với đầy đủ mọi thứ trong 1 bài đăng để tôi lên copy nội dung và tự tải ảnh") ----------
# Đọc ~/Documents/1-career/posts/YYYY-MM-DD/post.md (đầu file: "# tiêu đề", các dòng ghi chú, "Tệp: <đường dẫn video>" nếu có; sau "---" là chữ đăng)
# + image.png. Nút Đã đăng ghi file .posted trong thư mục ngày. Hệ thống lịch: projects/posting-schedule.md.
POST_ID_PATTERN = r"(\d{4}-\d{2}-\d{2}|ready-video/[a-z0-9-]+)"   # bài theo ngày, hoặc video sẵn (không thuộc lịch)
WEEKDAYS = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]

def read_post(post_id):
    post_folder = os.path.join(ROOTS["post"][0], post_id); text = read("post", f"{post_id}/post.md")
    head_text, _, body = text.partition("\n---\n")
    head_lines = head_text.strip().splitlines(); title = head_lines[0].lstrip("# ").strip() if head_lines else post_id
    notes = [line for line in head_lines[1:] if line.strip() and not line.startswith(("Tệp:", "Lọc:"))]
    duplicate_filter = next((line[4:].strip() for line in head_lines if line.startswith("Lọc:")), "")   # dòng lọc trùng do lịch thứ 6 ghi
    posted_marker = os.path.join(post_folder, ".posted"); posted_text = open(posted_marker, encoding="utf-8").read().strip() if is_file(posted_marker) else ""
    video_file = next((os.path.expanduser(line[4:].strip()) for line in head_lines if line.startswith("Tệp:")), "")
    return {"post_id": post_id, "title": title, "notes": notes, "body": body.strip(), "has_image": is_file(os.path.join(post_folder, "image.png")),
            "video": video_file if is_file(video_file) else "", "video_missing": bool(video_file) and not is_file(video_file), "posted": is_file(posted_marker), "self_posted": "tự đăng" in posted_text, "duplicate_filter": duplicate_filter}

def post_card(post):
    import datetime
    post_id = post["post_id"]; anchor_id = post_id.replace("/", "-")
    heading = f'{WEEKDAYS[datetime.date.fromisoformat(post_id).weekday()]} {datetime.date.fromisoformat(post_id):%d/%m}' if post_id[:1].isdigit() else esc(post["title"].split(" · ")[0])
    status = (f'<span class="status-tag posted">{"David tự đăng" if post["self_posted"] else "Đã đăng"}</span>' if post["posted"] else ('<span class=status-tag>Chờ đăng · 20:00</span>' if post_id[:1].isdigit() else '<span class=status-tag>Đăng thêm khi muốn</span>'))
    status += f'<span class=filter-tag title="{esc(post["duplicate_filter"])}">Lọc: {esc(post["duplicate_filter"][:70])}</span>' if post["duplicate_filter"] else '<span class="filter-tag unfiltered">Chưa lọc trùng</span>'
    media = ""
    if post["video"]:
        media = (f'<div class=post-media><video controls preload=metadata playsinline src="/post-video/{post_id}"></video>'
                 f'<a class=file-button href="/post-video/{post_id}" download="video-{anchor_id}.mp4">Tải video</a></div>')
    elif post["has_image"]:
        media = (f'<div class=post-media><img src="/file/post/{post_id}/image.png" alt="Ảnh bài {post_id}" onclick="viewImage(this.src)">'
                 f'<a class=file-button href="/file/post/{post_id}/image.png" download="image-{anchor_id}.png">Tải ảnh</a></div>')
    else:
        media = f'<div class="post-media pending"><div>{"Không thấy tệp video" if post["video_missing"] else "Chưa có ảnh"}</div></div>'
    notes = "".join(f"<div>{esc(note)}</div>" for note in post["notes"])
    return (f'<section class="post{" posted" if post["posted"] else ""}" id="post-{anchor_id}"><div class=post-header><h2>{heading}</h2>{status}'
            f'<button class=more onclick="togglePosted(\'{post_id}\',this)">{"Bỏ đánh dấu" if post["posted"] else "Đã đăng"}</button></div>'
            f'<div class=post-title>{esc(post["title"])}</div><div class=post-body>{media}<div class=post-content>'
            f'<pre class=post-text id="post-text-{anchor_id}">{esc(post["body"])}</pre><button class=copy-post onclick="copyPost(\'{anchor_id}\',this)">Chép bài</button>'
            f'{f"<details><summary>Ghi chú soạn</summary>{notes}</details>" if notes else ""}</div></div></section>')

def page_posts():
    posts_root = ROOTS["post"][0]
    days = [day for day in list_visible(posts_root) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) and is_file(os.path.join(posts_root, day, "post.md"))]
    posts = [read_post(day) for day in days]; waiting = [post for post in posts if not post["posted"]]; posted = [post for post in posts if post["posted"]]   # đã đăng: ẩn, chỉ đếm (David 17/11)
    ready_videos = [read_post("ready-video/" + day) for day in list_visible(os.path.join(posts_root, "ready-video")) if is_file(os.path.join(posts_root, "ready-video", day, "post.md"))]
    ready_videos = [post for post in ready_videos if not post["posted"]]
    base_posts = [file_name for file_name in list_visible(os.path.join(posts_root, "base-post-bank")) if file_name.endswith(".md")]
    body = (f'<header><h1>Bài đăng Facebook cá nhân</h1><a class=nav href=/>← Kết quả video</a>'
            f'<span class=counter>{len(waiting)} bài chờ đăng · đã đăng {len(posted)} (ẩn) · kho bài nền {len(base_posts)}</span></header>'
            '<p class=guide>Mỗi bài: bấm <b>Chép bài</b> → dán vào Facebook · <b>Tải ảnh</b> (hay video) → đính kèm · đăng xong bấm <b>Đã đăng</b>.</p>'
            + ("".join(post_card(post) for post in waiting) or "<div class=empty>Chưa có bài chờ đăng.</div>")
            + (f'<h3 class=group-heading>Video sẵn ({len(ready_videos)}) · không thuộc lịch 4 bài/tuần, đăng thêm khi muốn</h3>' + "".join(post_card(post) for post in ready_videos) if ready_videos else "")
            + '<dialog id=dialog><div class=dialog-header><b id=dialog-title></b><button id=dialog-finder hidden></button><button id=copy-button hidden></button><button onclick="dialogElement.close()" aria-label="Đóng">✕</button></div><div id=dialog-body></div></dialog>')
    return (f'<!doctype html><html lang=vi><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'
            f"<title>Bài đăng</title><style>{CSS}{CSS_POSTS}</style><main>{body}</main><script>{JS_POSTS}</script></html>")

CSS_POSTS = """
.guide{color:var(--dim);font-size:13.5px;margin:10px 0 0}
.post{padding:22px 0;border-bottom:1px solid var(--border)} .post.posted{opacity:.55}
.post-header{display:flex;align-items:center;gap:12px;flex-wrap:wrap} .post-header h2{max-width:none}
.status-tag{font-size:12.5px;color:var(--accent);border:1px solid var(--accent);border-radius:999px;padding:2px 10px} .status-tag.posted{color:#2e9e5b;border-color:#2e9e5b}
.filter-tag{font-size:12px;color:#7fc8a9;border:1px solid #2f5f4c;border-radius:999px;padding:2px 10px;max-width:52ch;overflow:hidden;text-overflow:ellipsis;white-space:nowrap} .filter-tag.unfiltered{color:var(--dim);border-color:var(--border)}
.post-title{color:var(--dim);font-size:13px;margin:6px 0 14px}
.post-body{display:flex;gap:20px;align-items:flex-start;flex-wrap:wrap}
.post-media{flex:none;display:flex;flex-direction:column;gap:8px;align-items:flex-start}
.post-media img,.post-media video{width:300px;max-width:86vw;border-radius:10px;background:#000;display:block;cursor:zoom-in}
.post-media.pending div{width:300px;height:200px} .post-media .file-button{text-decoration:none}
.post-content{flex:1;min-width:260px} .post-text{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:14px 16px;margin:0 0 10px;font:15px/1.6 -apple-system,system-ui,sans-serif;max-height:460px;overflow:auto}
.copy-post{background:var(--accent);color:#fff;border:0;border-radius:8px;padding:8px 18px;font-size:14px;font-weight:600;cursor:pointer} .copy-post.ok{background:#2e9e5b}
details{margin-top:10px;color:var(--dim);font-size:12.5px} summary{cursor:pointer}
.group-heading{color:var(--dim);margin:30px 0 0;font-size:15px}
"""
JS_POSTS = r"""
const dialogElement=document.getElementById('dialog'),dialogTitle=document.getElementById('dialog-title'),dialogBody=document.getElementById('dialog-body');
function viewImage(address){dialogTitle.textContent='Ảnh';dialogBody.innerHTML='<img src="'+address+'">';dialogElement.showModal()}
dialogElement.addEventListener('click',event=>{if(event.target===dialogElement)dialogElement.close()});
function copyPost(anchorId,button){const text=document.getElementById('post-text-'+anchorId).innerText;
 const done=()=>{button.textContent='Đã chép';button.classList.add('ok');setTimeout(()=>{button.textContent='Chép bài';button.classList.remove('ok')},1500)};
 if(navigator.clipboard)navigator.clipboard.writeText(text).then(done);else{const area=document.createElement('textarea');area.value=text;document.body.appendChild(area);area.select();document.execCommand('copy');area.remove();done()}}
function togglePosted(postId,button){fetch('/posted/'+postId,{method:'POST'}).then(response=>{if(response.ok)location.reload()})}
"""

# ---------- máy chủ ----------
CACHE = os.path.join(HOME_DIRECTORY, "Library/Caches/results-viewer")

def poster(path):
    """Khung hình đại diện cho video (ffmpeg, giây 3), lưu đệm theo tên + dung lượng + giờ sửa."""
    import hashlib, subprocess
    file_stat = os.stat(path); cache_file = os.path.join(CACHE, hashlib.md5(f"{path}{file_stat.st_size}{file_stat.st_mtime}".encode()).hexdigest() + ".jpg")
    if not is_file(cache_file):
        os.makedirs(CACHE, exist_ok=True)
        for seek_second in ("3", "0"):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", seek_second, "-i", path, "-frames:v", "1", "-vf", "scale=640:-2", cache_file], timeout=120)
            if is_file(cache_file): break
    return cache_file if is_file(cache_file) else path
class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *arguments): pass
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path.startswith("/?") or (parsed.path == "/" and "tap=" in parsed.query):   # link cũ ?tap=x → neo #episode-x (keep-old-name: đường dẫn cũ trong tin nhắn đã gửi)
            episode = urllib.parse.parse_qs(parsed.query).get("tap", [""])[0]   # keep-old-name: khoá tap của đường dẫn cũ
            self.send_response(302); self.send_header("Location", f"/#episode-{urllib.parse.quote(episode)}"); self.end_headers(); return
        if parsed.path.rstrip("/") == "/mac":
            try: body = page_mac().encode()
            except Exception as error: body = f"<pre>Lỗi kiểm video trên Mac: {esc(error)}</pre>".encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", len(body)); self.end_headers()
            return self.wfile.write(body)
        if parsed.path.rstrip("/") == "/post":
            try: body = page_posts().encode()
            except Exception as error: body = f"<pre>Lỗi đọc bài đăng: {esc(error)}</pre>".encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", len(body)); self.end_headers()
            return self.wfile.write(body)
        if parsed.path.startswith("/post-video/"):   # /post-video/<ngày> hoặc /post-video/ready-video/<tên>   # video của bài: đường dẫn lấy từ dòng "Tệp:" trong post.md, không nhận đường dẫn từ ngoài
            post_id = urllib.parse.unquote(parsed.path[len("/post-video/"):])
            if not re.fullmatch(POST_ID_PATTERN, post_id): return self.send_error(404)
            video_file = read_post(post_id)["video"]
            return self.send_file(video_file) if video_file else self.send_error(404)
        if parsed.path.startswith(("/file/", "/poster/", "/document/")):
            kind, root_id, relative_path = parsed.path[1:].split("/", 2) if parsed.path.count("/") > 2 else ("", "", "")
            if root_id not in ROOTS: return self.send_error(404)
            base = os.path.realpath(ROOTS[root_id][0]); path = os.path.realpath(os.path.join(base, urllib.parse.unquote(relative_path)))
            if not path.startswith(base + os.sep) or not os.path.isfile(path): return self.send_error(404)
            if kind == "document":
                body = document_html(root_id, os.path.relpath(path, base)).encode()
                self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", len(body)); self.end_headers()
                return self.wfile.write(body)
            return self.send_file(poster(path) if kind == "poster" else path)
        try: body = page(urllib.parse.parse_qs(parsed.query).get("episode", [""])[0]).encode()
        except Exception as error: body = f"<pre>Lỗi đọc kết quả: {esc(error)}</pre>".encode()
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", len(body)); self.end_headers()
        self.wfile.write(body)
    def do_POST(self):   # nút "Finder": hiện file trong Finder (máy chủ chỉ nghe 127.0.0.1)
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path.startswith("/posted/"):   # bật / tắt dấu đã đăng của một bài
            post_id = urllib.parse.unquote(parsed.path[len("/posted/"):]); post_folder = os.path.join(ROOTS["post"][0], post_id)
            if not re.fullmatch(POST_ID_PATTERN, post_id) or not os.path.isdir(post_folder): return self.send_error(404)
            marker = os.path.join(post_folder, ".posted")
            if is_file(marker): os.remove(marker)
            else: open(marker, "w").write(time.strftime("%Y-%m-%d %H:%M\n"))
            self.send_response(204); self.end_headers(); return
        if not parsed.path.startswith("/finder/"): return self.send_error(404)
        root_id, _, relative_path = parsed.path[8:].partition("/")
        if root_id not in ROOTS: return self.send_error(404)
        base = os.path.realpath(ROOTS[root_id][0]); path = os.path.realpath(os.path.join(base, urllib.parse.unquote(relative_path)))
        if not path.startswith(base + os.sep) or not os.path.exists(path): return self.send_error(404)
        import subprocess; subprocess.run(["open", "-R", path])
        self.send_response(204); self.end_headers()
    def send_file(self, path):   # có Range để tua video (Safari bắt buộc)
        size = os.path.getsize(path); start, end = 0, size - 1
        match = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        if match:
            if match.group(1): start = int(match.group(1)); end = min(int(match.group(2)), size - 1) if match.group(2) else size - 1
            else: start = max(0, size - int(match.group(2)))
            self.send_response(206); self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else: self.send_response(200)
        self.send_header("Content-Type", self.guess_type(path)); self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Length", end - start + 1)
        self.end_headers()
        with open(path, "rb") as file:
            file.seek(start); remaining = end - start + 1
            try:
                while remaining > 0:
                    chunk = file.read(min(1 << 20, remaining))
                    if not chunk: break
                    self.wfile.write(chunk); remaining -= len(chunk)
            except (BrokenPipeError, ConnectionResetError): pass

class ThreadedServer(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True; allow_reuse_address = True

if __name__ == "__main__":
    server = ThreadedServer(("127.0.0.1", PORT), RequestHandler)
    print(f"Trang xem kết quả: http://localhost:{PORT}")
    if "--not-opened" not in sys.argv: webbrowser.open(f"http://localhost:{PORT}")
    server.serve_forever()
