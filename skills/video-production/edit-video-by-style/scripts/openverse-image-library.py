# Tìm và tải ảnh giấy phép mở từ Openverse (không cần khoá truy cập).
#   search <thư mục dự án> <search-keywords.json>   search-keywords.json = [{"key": "02", "query": "waiter restaurant"}, ...]
#       → images/candidates.json, images/small-images/<key>_<số thứ tự>.jpg, images/contact-sheet/<key>.jpg (8 ảnh mỗi hàng, đánh số 0–7 từ trái)
#   fetch <thư mục dự án> <chosen-images.json>       chosen-images.json = {"02": 5, "05": 0, ...}  (key → số thứ tự ảnh trong hàng)
#       → motion/public/images/<key>.jpg và images/credits.tsv
# Openverse chậm (10–30 giây mỗi lượt) nên chạy tuần tự; lượt lỗi tự thử lại. Openverse không trả lời (đã gặp: quá giờ cả
# loạt) thì tự chuyển sang tìm thẳng trên Wikimedia Commons (chỉ giữ CC0 / PD / CC BY / CC BY-SA — dùng thương mại được).
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import USER_AGENT, curl, node_env, wikimedia_thumbnail

def wikimedia(query):
    parameters = urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": query + " filetype:bitmap",
        "gsrnamespace": 6, "gsrlimit": 20, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "format": "json"})
    output = subprocess.run(["curl", "-s", "-f", "-m", "60", "-A", USER_AGENT, "https://commons.wikimedia.org/w/api.php?" + parameters],
                            capture_output=True).stdout
    pages = sorted(json.loads(output)["query"]["pages"].values(), key=lambda page: page.get("index", 0))
    items = []
    for page in pages:
        image_info = page["imageinfo"][0]; metadata = image_info.get("extmetadata", {})
        license_name = metadata.get("LicenseShortName", {}).get("value", "")
        if re.search(r"NC|ND", license_name) or not re.match(r"(CC0|CC BY|Public domain|PD)", license_name, re.I): continue
        if image_info.get("width", 0) < 1000: continue
        name, version = (("cc0", "1.0") if license_name.upper().startswith("CC0")
                         else ("pdm", "") if license_name.lower().startswith(("public", "pd"))
                         else (license_name[3:].split()[0].lower(), (license_name.split()[-1] if re.search(r"\d", license_name) else "")))
        items.append({"id": page["pageid"], "title": re.sub(r"^File:|\.\w+$", "", page["title"]), "url": image_info["url"],
                      "creator": re.sub(r"<[^>]+>", "", metadata.get("Artist", {}).get("value", "")).strip()[:60] or None,
                      "license": name, "license_version": version, "foreign_landing_url": image_info["descriptionurl"],
                      "width": image_info["width"], "height": image_info["height"], "source": "wikimedia"})
        if len(items) == 8: break
    return items

def search(project, keywords_file):
    images_dir = os.path.join(project, "images")
    os.makedirs(os.path.join(images_dir, "small-images"), exist_ok=True)
    os.makedirs(os.path.join(images_dir, "contact-sheet"), exist_ok=True)
    candidates_path = os.path.join(images_dir, "candidates.json")
    candidates = json.load(open(candidates_path)) if os.path.exists(candidates_path) else {}
    openverse_down = False
    for keyword in json.load(open(keywords_file)):
        # ẢNH CHỈ TẠI VIỆT NAM, NGƯỜI VIỆT (David 13/11/2026): từ khoá chưa có Việt Nam thì tự thêm "Vietnam"
        if not re.search(r"viet ?nam|việt nam|hanoi|hà nội|saigon|sài gòn|ho chi minh", keyword["query"], re.I): keyword["query"] += " Vietnam"
        parameters = urllib.parse.urlencode({"q": keyword["query"], "license_type": "commercial", "page_size": 8, "mature": "false", "size": "large"})
        items = None
        for attempt in range(0 if openverse_down else 2):   # Openverse đã hỏng ở từ khoá trước thì khỏi chờ lại
            try:
                data = json.load(urllib.request.urlopen(urllib.request.Request(
                    "https://api.openverse.org/v1/images/?" + parameters, headers={"User-Agent": USER_AGENT}), timeout=90))
                items = [{field: result.get(field) for field in ("id", "title", "url", "creator", "license", "license_version",
                                                                 "foreign_landing_url", "width", "height", "source")}
                         for result in data.get("results", [])]
                break
            except Exception:
                time.sleep(3)
        if not items:
            openverse_down = True
            try: items = wikimedia(keyword["query"]); print(keyword["key"], "Openverse lỗi → Wikimedia Commons")
            except Exception: items = None
        if not items:
            print(keyword["key"], "LỖI tìm", keyword["query"]); continue
        candidates[keyword["key"]] = {"query": keyword["query"], "items": items}
        json.dump(candidates, open(candidates_path, "w"), ensure_ascii=False, indent=1)
        input_arguments, filter_graph = [], ""
        for index in range(8):
            destination = os.path.join(images_dir, "small-images", f"{keyword['key']}_{index}.jpg")
            if os.path.exists(destination): os.remove(destination)
            if index < len(items):
                curl(wikimedia_thumbnail(items[index]["url"], 500), destination, 60); time.sleep(0.4)
            valid = (os.path.exists(destination)
                     and subprocess.run(["ffprobe", "-v", "error", destination], env=node_env(), capture_output=True).returncode == 0)
            input_arguments += ["-i", destination] if valid else ["-f", "lavfi", "-i", "color=gray:s=240x180"]
            filter_graph += (f"[{index}:v]scale=240:180:force_original_aspect_ratio=decrease,pad=240:180:(ow-iw)/2:(oh-ih)/2:"
                             f"color=white,setsar=1[v{index}];")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *input_arguments, "-filter_complex",
                        filter_graph + "".join(f"[v{index}]" for index in range(8)) + "hstack=inputs=8", "-frames:v", "1",
                        os.path.join(images_dir, "contact-sheet", f"{keyword['key']}.jpg")], env=node_env())
        print(keyword["key"], keyword["query"], len(items), "ảnh")

def fetch(project, chosen_file):
    images_dir = os.path.join(project, "images")
    candidates = json.load(open(os.path.join(images_dir, "candidates.json")))
    photos_dir = os.path.join(project, "motion/public/images")
    os.makedirs(photos_dir, exist_ok=True)
    credits_path = os.path.join(images_dir, "credits.tsv")
    credits = {}
    if os.path.exists(credits_path):
        for line in open(credits_path).read().splitlines():
            if line.strip(): credits[line.split("\t")[0]] = line
    for key, index in json.load(open(chosen_file)).items():
        item = candidates[key]["items"][index]
        raw_path = os.path.join(images_dir, f"{key}.raw")
        url = wikimedia_thumbnail(item["url"], 1280) if (item.get("width") or 0) > 1280 else item["url"]
        if not curl(url, raw_path, 120):
            print(key, "LỖI tải"); continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw_path, "-frames:v", "1", "-vf", "scale='min(1600,iw)':-2",
                        "-q:v", "3", os.path.join(photos_dir, f"{key}.jpg")], env=node_env())
        license_label = (item["license"] or "").upper() + (" " + item["license_version"] if item.get("license_version") else "")
        license_label = ("CC0 1.0" if license_label.startswith("CC0")
                         else ("Public Domain" if license_label.startswith("PDM") else "CC " + license_label))
        credits[key] = f"{key}\t\"{item['title']}\" — {item['creator'] or 'không rõ tác giả'} — {license_label} — {item['foreign_landing_url']}"
        print(key, "đã tải xong, giấy phép:", license_label)
        time.sleep(0.5)
    open(credits_path, "w").write("\n".join(credits[key] for key in sorted(credits)) + "\n")

if __name__ == "__main__":
    {"search": search, "fetch": fetch}[sys.argv[1]](os.path.expanduser(sys.argv[2]), sys.argv[3])
