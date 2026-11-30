# build-viewer.py <thư mục slide-preview>
# Dựng lại lesson-1…8.html (bản xem trên máy, là nguồn để chụp ra pptx) từ mã gốc trong repo:
# slide-interface.css + lesson-N/slide-deck.json (thứ tự) + lesson-N/presentation-pages/*.html. Ảnh /_blob/… được đổi sang images/… theo blob-image.json.
# Lần chạy đầu (chưa có blob-image.json) thì script dò ánh xạ ảnh từ bản xem cũ.
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
OUTPUT_DIRECTORY = os.path.expanduser(sys.argv[1]); BLOB_MAP_PATH = os.path.join(HERE, "blob-image.json")
SECTION_PATTERN = re.compile(r'<section id="([^"]+)".*?</section>', re.S)
SOURCE_PATTERN = re.compile(r'src="([^"]+)"')

def repository_slides(lesson_number):
    deck = json.load(open(f"{ROOT}/lesson-{lesson_number}/slide-deck.json"))
    return deck, [(slide_id, open(f"{ROOT}/lesson-{lesson_number}/presentation-pages/{slide_id}.html").read()) for slide_id in deck["order"]]

if os.path.exists(BLOB_MAP_PATH):
    blob_map = json.load(open(BLOB_MAP_PATH))
else:
    blob_map = {}
    for lesson_number in range(1, 9):
        old_html = open(f"{OUTPUT_DIRECTORY}/lesson-{lesson_number}.html").read()
        old_sections = {match.group(1): match.group(0) for match in SECTION_PATTERN.finditer(old_html)}
        for slide_id, slide_html in repository_slides(lesson_number)[1]:
            if slide_id in old_sections:
                for blob_source, image_source in zip(SOURCE_PATTERN.findall(slide_html), SOURCE_PATTERN.findall(old_sections[slide_id])):
                    if blob_source.startswith("/_blob/"): blob_map[blob_source] = image_source
    json.dump(blob_map, open(BLOB_MAP_PATH, "w"), indent=1, sort_keys=True)

css = open(f"{ROOT}/slide-interface.css").read()
HTML_HEAD = ('<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>{title}</title>\n'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap">\n'
             "<style>body{{margin:0;background:#2b2f36;font-family:'Be Vietnam Pro',Arial,sans-serif}} p,h1,h2,h3{{margin:0}} x-shape,x-icon{{display:block}}\n")
HTML_TAIL = ("\nsection{width:1920px;height:1080px;position:relative;overflow:hidden} .wrap{zoom:.5;margin:40px auto;width:1920px}\n"
             ".trainer-note{font-size:28px;color:#C9D3DC;padding:20px 8px;line-height:1.5}\n"
             "x-shape[kind=ellipse]{border-radius:50%} x-shape[kind=arrow-right]{clip-path:polygon(0 30%,60% 30%,60% 0,100% 50%,60% 100%,60% 70%,0 70%)} x-shape[kind=arrow-down]{clip-path:polygon(30% 0,70% 0,70% 60%,100% 60%,50% 100%,0 60%,30% 60%)}\n"
             "x-icon{background:currentColor;border-radius:8px;opacity:.85}</style></head><body>")
for lesson_number in range(1, 9):
    deck, slides = repository_slides(lesson_number); parts = []
    for slide_id, slide_html in slides:
        match = re.search(r"<aside>(.*?)</aside>", slide_html, re.S); note = match.group(1).strip() if match else ""
        slide_html = re.sub(r"<aside>.*?</aside>\s*", "", slide_html, flags=re.S)
        slide_html = SOURCE_PATTERN.sub(lambda source_match: f'src="{blob_map.get(source_match.group(1), source_match.group(1))}"', slide_html)
        parts.append(f'<div class="wrap">{slide_html.strip()}\n<p class="trainer-note"><b>Ghi chú trainer:</b> {note}</p></div>')
    open(f"{OUTPUT_DIRECTORY}/lesson-{lesson_number}.html", "w").write(HTML_HEAD.format(title=deck["title"]) + css + HTML_TAIL + "".join(parts) + "</body></html>")
    print(lesson_number, len(slides))
