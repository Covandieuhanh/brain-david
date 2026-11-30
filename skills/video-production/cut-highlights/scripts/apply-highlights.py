# Đưa mốc nhảy đoạn + thanh tập gốc vào dự án dựng: apply-highlights.py <dự án highlight $P> <mã phương án> <dự án dựng $E>
# Đọc $P/cuts/<id>-map.json (cut-highlights.py) → ghi $E/motion/src/highlights.js: hiệu ứng tua (transition.jsx) ở mỗi mối nhảy, thanh
# thời gian của CẢ tập gốc (timeline.jsx), tiếng "vút tua" (export-final.py). Chạy sau bước làm sạch / create-podcast.sh vì mốc
# của $E có thể lệch so với clip cắt:
#   - podcast ($E/checks/source-trim.txt "Cắt thừa: đầu Xs") → trừ X
#   - người nói ($E/checks/cleanup/segments.json của apply-cleanup.py) → quy đổi mốc thô → mốc sạch
# Chạy lại mỗi khi làm sạch lại. In bảng mốc nhảy để đặt cảnh không đè khoảng chuyển.
import json, os, re, sys

P, ID, E = (os.path.expanduser(a) for a in sys.argv[1:4])
m = json.load(open(os.path.join(P, "cuts", f"{ID}-map.json")))
tr = os.path.join(E, "checks/source-trim.txt")
segf = os.path.join(E, "checks/cleanup/segments.json")
if os.path.exists(segf):
    cs = json.load(open(segf))
    def conv(t):
        for s in cs:
            if s["raw_start"] <= t <= s["raw_end"]: return s["clean_start"] + t - s["raw_start"]
        nxt = [s for s in cs if s["raw_start"] > t]           # rơi vào đoạn bị cắt → mép đoạn giữ kế tiếp
        return nxt[0]["clean_start"] if nxt else cs[-1]["clean_start"] + cs[-1]["raw_end"] - cs[-1]["raw_start"]
else:
    off = float(re.search(r"đầu ([\d.]+)s", open(tr, encoding="utf-8").read()).group(1)) if os.path.exists(tr) else 0.0
    conv = lambda t: max(0.0, t - off)
r3 = lambda x: round(x, 3)
hl = dict(src_duration=m["src_duration"],
          segs=[dict(s, clip_start=r3(conv(s["clip_start"])), clip_end=r3(conv(s["clip_end"]))) for s in m["segs"]],   # khoá "segs" do cut-highlights.py ghi; khuôn đọc HL.segs
          jumps=[dict(j, at=r3(conv(j["at"]))) for j in m["jumps"]])
# Thanh của cả tập gốc chỉ khi cắt kiểu cũ có chuyển cảnh tua (--jump-style); mặc định (2026-11-04) cắt cứng → thanh thường của clip
hl["bar"] = bool(m["jumps"])
# Podcast đồ hoạ dọc: chữ đang nói LÀ đồ hoạ, không dải phụ đề, không dòng chủ đề (David chốt 2026-11-06)
_pj = os.path.join(E, "motion/src/projects.js")
hl["chu_chinh"] = os.path.exists(_pj) and "podcast: true" in open(_pj, encoding="utf-8").read()   # chỉ podcast; clip người nói giữ dải phụ đề (khuôn dựng duy nhất 30/11/2026)
_hs = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../brand-profiles/highlights.json"), encoding="utf-8"))
hl["nhac_thong_so"] = {k: v for k, v in _hs["nhac_chu_chinh"].items() if k != "_"}   # thông số nén nhạc; "nhac" (dưới) là danh sách bài
# Tông từng đoạn (options.json "tone": lang | soi, mặc định soi) → chuyển cảnh lắng không vệt quét/tiếng vút + nhạc nền đổi theo tông
pcs = next(o for o in json.load(open(os.path.join(P, "options.json"), encoding="utf-8"))["options"] if o["id"] == ID)["pieces"]
tone_of = lambda src: next((p.get("tone", "soi") for p in pcs if p["start"] - 0.5 <= src <= p["end"] + 0.5), "soi")
for s in hl["segs"]: s["tone"] = tone_of(s["src_start"])
for j in hl["jumps"]: j["tone"] = tone_of(j["src_to"])
MUS = {"soi": "lively-1", "lang": "calm-1"}
mus = []
for s in hl["segs"]:
    if mus and mus[-1]["k"] == s["tone"]: mus[-1]["b"] = s["clip_end"]
    else: mus.append(dict(k=s["tone"], a=0.0 if not mus else mus[-1]["b"], b=s["clip_end"]))
GAIN = json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../brand-profiles/shared.json'), encoding='utf-8'))['nhac']['muc']   # mức cân từng bài: MỘT nguồn ở hồ sơ chung
hl["nhac"] = [dict(f=MUS[x["k"]], a=x["a"], b=x["b"], gain=GAIN[MUS[x["k"]]]) for x in mus]
# Thẻ cuối dẫn về bản đầy đủ (luật 13): options.json "endcard": {"title"?, "speaker"?} — trống thì end-screen.jsx lấy STAGE
# (tên tập + người nói gốc). Không có khoá "endcard" (vd. kiểu vòng lặp) → không thẻ cuối.
_plan = json.load(open(os.path.join(P, "options.json"), encoding="utf-8"))
if isinstance(_plan.get("endcard"), dict):
    hl["endcard"] = dict({k: v for k, v in _plan["endcard"].items() if k in ("title", "speaker", "schedule") and v}, len=1.8)
    hl["endcard"]["kenh"] = _hs.get("man_cuoi_kenh", "")   # "Bản đầy đủ trên kênh …" (luật 11, 08/11) — đã bỏ câu gợi tò mò `tease`
out = os.path.join(E, "motion/src/highlights.js")
head = open(out, encoding="utf-8").read().split("export default", 1)[0] if os.path.exists(out) else ""
open(out, "w", encoding="utf-8").write(head + "export default " + json.dumps(hl, ensure_ascii=False) + ";\n")
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
print(f"{out} · tập gốc {mm(hl['src_duration'])} · {len(hl['jumps'])} mối nhảy (đặt cảnh tránh các khoảng này):")
for j in hl["jumps"]: print(f"  {j['at']:6.2f}–{j['at'] + j['dur']:.2f} s → tới {mm(j['src_to'])} tập gốc")
