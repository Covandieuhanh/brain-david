#!/usr/bin/env python3
"""Công cụ kiểm tra liên kết (luật: knowledge-base/link-conventions.md).

- Báo link gãy (link tương đối tới file không có, [[memory-note]] không có) → trả mã lỗi 1.
- Báo file mồ côi (không file nào nối tới, chỉ mục không tính) và file thiếu mô tả → chỉ cảnh báo.
- Báo ghi nhớ thiếu dòng "Gốc:" (liên kết với khối của root-thinking.md) → trả mã lỗi 1.
- Sinh lại chỉ mục: mỗi file một dòng (đường dẫn, mô tả, số nối tới).

Hai kho:
  - bộ não (mặc định): chỉ mục knowledge-base/index-catalog.md, bản đồ ở maps/.
  - kho khác (--root <thư mục>, ví dụ sổ tay riêng chỉ trên máy): chỉ mục index-catalog.md và bản đồ maps.md ở gốc kho.

Mô tả một file lấy theo thứ tự: khối `description:` đầu file → bảng MIEN_MO_TA (chỉ bộ não) → chữ sau " — " ở dòng
bản đồ nối tới file đó (hoặc tới thư mục chứa nó) → tiêu đề đầu tiên (tính là thiếu mô tả).
Link tới một thư mục tính là nối tới mọi file .md nằm thẳng trong thư mục đó (dùng cho sổ theo tháng, theo ngày).

Mọi tệp trong repo (kể cả phần chỉ chạy trên Mac chính, gộp vào một repo 29/11/2026) vào chỉ mục và đồ thị như nhau.
Link tới ghi nhớ riêng máy (device-*, không lên GitHub) thiếu thì bỏ qua.

Dùng:
  python3 automation/links/check-links.py                      kiểm bộ não + sinh chỉ mục
  python3 automation/links/check-links.py --root ~/Documents/2-personal/notebook-bot
  thêm --details để liệt kê từng file mồ côi / thiếu mô tả
"""
import os, re, sys, glob

BRAIN = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# Bộ não — file nạp mỗi phiên, hồ sơ David, trang GitHub, file bị chép thành lời nhắc: không thêm khối mô tả, mô tả ghi ở đây.
DESCRIPTION_EXEMPTIONS = {
    "AGENTS.md": "Cửa vào cho mọi AI: thứ tự đọc, sáu luật không được phá, bảng chọn skill theo việc.",
    "CLAUDE.md": "Cấu hình Claude Code của repo: nạp AGENTS.md.",
    "GEMINI.md": "Lối vào cho Gemini và Antigravity: trỏ về AGENTS.md, luật phiếu việc.",
    ".github/copilot-instructions.md": "Lối vào cho GitHub Copilot: trỏ về AGENTS.md, luật phiếu việc.",
    "knowledge-base/global-instructions.md": "Luật chung của David cho mọi phiên Claude (bản gốc của ~/.claude/CLAUDE.md), nạp hồ sơ david.md.",
    "knowledge-base/david.md": "Hồ sơ David Trần cho Claude: là ai, cách làm việc, luật cá nhân, bảng tra mục 4–9 (nghề, nội dung, CCL, huyền học).",
    "knowledge-base/personal-profile.md": "Hồ sơ thấu hiểu bản thân David: tính cách, điểm mạnh, điểm cần cải thiện, nguyên tắc, động cơ.",
    "README.md": "Trang đầu repo brain-david trên GitHub: bộ não dùng chung của David, cấu trúc, cách dùng.",
    "automation/notebook-bot/bot-rules.md": "Luật bot Sổ nhớ Telegram (chép thành CLAUDE.md của bot): ghi gì, trả lời thế nào, tin nhắn tổng hợp.",
    "knowledge-base/memory/MEMORY.md": "Mục lục bộ nhớ Claude Code: mỗi ghi nhớ một dòng, nhóm quy tắc / bộ não / video / thiết bị.",
}
SKIPPED_PATHS = ("/node_modules/", "/assets/")
# Dữ liệu thô chép lại từ nơi khác (kho gom theo ngày): không kiểm link bên trong.
RAW_DATA_PATHS = ("data-store/days/",)

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
WIKI = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)


def configuration():
    if "--root" in sys.argv:
        root = os.path.abspath(os.path.expanduser(sys.argv[sys.argv.index("--root") + 1]))
        is_brain = root == BRAIN
    else:
        root, is_brain = BRAIN, True
    if is_brain:
        return root, "knowledge-base/index-catalog.md", lambda file: file.startswith("maps/"), DESCRIPTION_EXEMPTIONS, {"AGENTS.md", "CLAUDE.md", "README.md"}
    return root, "index-catalog.md", lambda file: file == "maps.md", {}, {"CLAUDE.md", "maps.md"}


def list_files(root):
    out = []
    for file in glob.glob(f"{root}/**/*.md", recursive=True):
        relative = os.path.relpath(file, root)
        if any(part.startswith(".") for part in relative.split(os.sep)) or any(skipped in file for skipped in SKIPPED_PATHS) or os.path.islink(file):
            continue
        out.append(relative)
    return sorted(out)


def front_matter_description(text):
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        match = re.search(r"^description:\s*(.+)$", text[4:end], re.M)
        if match:
            return match.group(1).strip().strip('"').strip("'").replace('\\"', '"')
    return None


def first_heading(text):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def layer_of(root, file, _cache={}):
    """Tầng của file theo knowledge-base/layers.json (trục tri thức mục 2); không có bảng thì None."""
    import fnmatch, json
    if 'q' not in _cache:
        layers_path = os.path.join(root, "knowledge-base", "layers.json")
        _cache['q'] = json.load(open(layers_path, encoding="utf-8"))["rules"] if os.path.exists(layers_path) else []
    for pattern, layer in _cache['q']:
        if fnmatch.fnmatch(file, pattern) or (pattern.endswith("/**") and file.startswith(pattern[:-2])) or (pattern.startswith("**/") and fnmatch.fnmatch(os.path.basename(file), pattern[3:])):
            return layer
    return None

def main():
    root, index_file, is_map, exemptions, entry_files = configuration()
    entry_files = entry_files | {index_file}
    details = "--details" in sys.argv
    # ghi nhớ riêng máy (device-*, không lên GitHub): ngoài chỉ mục để chỉ mục ở mọi máy giống hệt nhau
    is_device_note = lambda file: root == BRAIN and os.path.basename(file).startswith("device-")
    all_files = [file for file in list_files(root) if file != index_file]
    files = [file for file in all_files if not is_device_note(file)]          # vào chỉ mục, đồ thị
    device_notes = [file for file in all_files if is_device_note(file)]              # ghi nhớ riêng máy: chỉ kiểm link gãy
    file_set = set(files)
    stem = {}
    for file in files:
        stem.setdefault(os.path.splitext(os.path.basename(file))[0], []).append(file)
    incoming = {file: set() for file in files}
    map_descriptions = {}
    broken = []
    text = {file: open(os.path.join(root, file), encoding="utf-8", errors="ignore").read() for file in files}

    def connect(source, target, line=None):
        if target in incoming and target != source:
            incoming[target].add(source)
            if line and is_map(source) and " — " in line and target not in map_descriptions:
                map_descriptions[target] = line.split(" — ", 1)[1].strip()

    for file in device_notes:
        text[file] = open(os.path.join(root, file), encoding="utf-8", errors="ignore").read()
    for file in files + device_notes:
        if file.startswith(RAW_DATA_PATHS):
            continue
        is_shared = file not in device_notes
        for line in CODE.sub("", text[file]).splitlines():
            for match in LINK.finditer(line):
                link = match.group(1).split("#")[0].split("?")[0]
                if not link or re.match(r"^[a-z]+:", link) or link.startswith(("~", "/", "<", "$")):
                    continue
                target = os.path.normpath(os.path.join(os.path.dirname(file), link))
                target_path = os.path.join(root, target)
                if os.path.basename(target).startswith("device-"):
                    continue                                    # ghi nhớ riêng máy: máy khác không có là đúng, không tính
                elif not os.path.exists(target_path):
                    broken.append((file, link))
                elif not is_shared:
                    continue                                    # link từ ghi nhớ riêng máy: chỉ cần không gãy
                elif os.path.isdir(target_path):
                    children = [child for child in file_set if os.path.dirname(child) == target]
                    for candidate in ("README.md", "SKILL.md"):
                        if os.path.join(target, candidate) in file_set:
                            children = [os.path.join(target, candidate)]
                            break
                    for child in children:
                        connect(file, child, line)
                else:
                    connect(file, target, line)
            for match in WIKI.finditer(line) if is_shared else ():
                name = match.group(1).strip()
                name = name[:-3] if name.endswith(".md") else name
                matches = stem.get(os.path.basename(name))
                if not matches:
                    broken.append((file, f"[[{name}]]"))
                for description in matches or []:
                    connect(file, description)

    descriptions = {}
    for file in files:
        description = front_matter_description(text[file]) or exemptions.get(file) or map_descriptions.get(file)
        descriptions[file] = (description, True) if description else (first_heading(text[file]), False)
    orphans = [file for file in files if not incoming[file] and file not in entry_files]
    missing_description = [file for file in files if not descriptions[file][1]]
    # Ghi nhớ phải có dòng "Gốc:" liên kết với một khối của root-thinking.md (link-conventions.md; trục tri thức mục 4 câu 4).
    missing_root = [file for file in files if file.startswith("knowledge-base/memory/") and "/archive/" not in file and os.path.basename(file) != "MEMORY.md"
                 and not re.search(r"^Gốc:", text[file], re.M)]

    groups = {}
    for file in files:
        groups.setdefault(file.split("/")[0] if "/" in file else "(gốc)", []).append(file)
    store_name = "bộ não" if root == BRAIN else os.path.basename(root)
    rules_link = "[link-conventions.md](link-conventions.md)" if root == BRAIN else "`knowledge-base/link-conventions.md` trong bộ não"
    index_lines = [
        "---",
        f"description: Chỉ mục tự sinh của {store_name} — mỗi file .md một dòng (đường dẫn, tầng theo trục tri thức, mô tả, số file nối tới); Claude grep file này trước khi tìm toàn bộ.",
        "---",
        "",
        f"# Chỉ mục {store_name}",
        "",
        f"> Máy tự sinh (`automation/links/check-links.py`), **không sửa tay**. Cách dùng: `grep -i \"<từ khoá>\" {index_file}`. Luật: {rules_link}.",
        "",
    ]
    for group in sorted(groups):
        index_lines += [f"## {group}", ""]
        for file in groups[group]:
            relative = os.path.relpath(file, os.path.dirname(index_file) or ".")
            layer = layer_of(root, file)
            index_lines.append(f"- [{file}]({relative}) — " + (f"tầng {layer} ({ {0: 'trục', 1: 'nguyên lý', 2: 'quy trình', 3: 'dữ liệu'}.get(int(layer), '')}) · " if layer is not None else "") + f"{descriptions[file][0]} · ←{len(incoming[file])}")
        index_lines.append("")
    content = "\n".join(index_lines)
    index_path = os.path.join(root, index_file)
    if not os.path.exists(index_path) or open(index_path, encoding="utf-8").read() != content:
        open(index_path, "w", encoding="utf-8").write(content)

    print(f"Liên kết {store_name}: {len(files) + 1} file · link gãy {len(broken)} · mồ côi {len(orphans)} · thiếu mô tả {len(missing_description)}"
          + (f" · ghi nhớ thiếu dòng Gốc {len(missing_root)}" if root == BRAIN else ""))
    for file, link in broken:
        print(f"  ✗ gãy: {file} → {link}")
    if details:
        for file in orphans:
            print(f"  · mồ côi: {file}")
        for file in missing_description:
            print(f"  · thiếu mô tả: {file}")
        for file in missing_root:
            print(f"  · thiếu Gốc: {file}")
    elif orphans or missing_description or missing_root:
        print("  (thêm --details để xem từng file mồ côi / thiếu mô tả)")
    sys.exit(1 if broken or missing_root else 0)


if __name__ == "__main__":
    main()
