"""So kết quả dựng thử của máy này với bản chuẩn Mac chính (check-device.sh gọi). Không cần thư viện ngoài.
  python3 -I comparison.py transcript <standard.srt> <new.srt>          → tỉ lệ chữ trùng (ĐẠT ≥ 0,90)
  python3 -I comparison.py faces <standard.json> <new.json>        → tỉ lệ mặt khớp + độ trùng khung trung vị (ĐẠT ≥ 0,80 và ≥ 0,70)
  python3 -I comparison.py frame <standard.png> <new.png>         → SSIM qua ffmpeg (ĐẠT ≥ 0,98)
In một dòng: ĐẠT|LỆCH <tên> <số đo>; mã thoát 0 = đạt, 1 = lệch."""
import difflib, json, re, statistics, subprocess, sys

kind, standard_path, new_path = sys.argv[1:4]


def words_of(standard_face):
    text = open(standard_face, encoding="utf-8").read()
    text = "\n".join(line for line in text.splitlines() if line.strip() and "-->" not in line and not line.strip().isdigit())
    return re.findall(r"\w+", text.lower())


def report(passed, name, measure):
    print(("ĐẠT " if passed else "LỆCH") + f" {name}: {measure}")
    sys.exit(0 if passed else 1)


if kind == "transcript":
    x, y = words_of(standard_path), words_of(new_path)
    ratio = difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
    report(ratio >= 0.90, "chép lời", f"trùng {ratio:.1%} ({len(x)} / {len(y)} chữ)")
elif kind == "faces":
    standard_faces, new_faces = json.load(open(standard_path)), json.load(open(new_path))
    matched, overlaps = 0, []
    for standard_frame, new_frame in zip(standard_faces, new_faces):
        for standard_face in standard_frame:
            for new_face in new_frame:
                if abs(standard_face["x"] + standard_face["width"] / 2 - new_face["x"] - new_face["width"] / 2) < standard_face["width"] and abs(standard_face["y"] + standard_face["height"] / 2 - new_face["y"] - new_face["height"] / 2) < standard_face["height"]:
                    x0, y0 = max(standard_face["x"], new_face["x"]), max(standard_face["y"], new_face["y"])
                    x1, y1 = min(standard_face["x"] + standard_face["width"], new_face["x"] + new_face["width"]), min(standard_face["y"] + standard_face["height"], new_face["y"] + new_face["height"])
                    i = max(0, x1 - x0) * max(0, y1 - y0)
                    overlaps.append(i / (standard_face["width"] * standard_face["height"] + new_face["width"] * new_face["height"] - i)); matched += 1
                    break
    n = sum(map(len, standard_faces))
    match_ratio = matched / n if n else 1.0
    median_overlap = statistics.median(overlaps) if overlaps else (1.0 if n == 0 else 0.0)
    report(match_ratio >= 0.80 and median_overlap >= 0.70, "dò mặt", f"khớp {matched}/{n} mặt ({match_ratio:.0%}), độ trùng khung {median_overlap:.2f}; máy này thấy {sum(map(len, new_faces))} mặt")
elif kind == "frame":
    ratio = subprocess.run(["ffmpeg", "-v", "info", "-i", standard_path, "-i", new_path, "-lavfi", "[0:v]format=rgba[x];[1:v]format=rgba[y];[x][y]ssim", "-f", "null", "-"],
                       capture_output=True, text=True)
    match = re.search(r"All:([0-9.]+)", ratio.stderr)
    ssim = float(match.group(1)) if match else 0.0
    report(ssim >= 0.98, "khung " + standard_path.rsplit("/", 1)[-1], f"SSIM {ssim:.4f}")
