"""CHỈ CHẠY TRÊN MAC: đo hệ số quy đổi để cách dò mặt của máy khác (face-recognition.py) ra khung giống Vision của Mac.
  ~/.cache/edit-video-by-style/face-venv/bin/python measure-face-coefficients.py <video> [video …]
Lấy 1 khung / 15 giây (360 px như lúc dựng), dò bằng cả hai cách, ghép từng cặp mặt, lấy trung vị độ lệch tâm, tỉ lệ rộng/cao,
tỉ lệ độ mở miệng → ghi face-coefficients.json cạnh file này (đẩy GitHub là mọi máy dùng). Giữ nguyên ngưỡng đang có."""
import json, os, shutil, statistics, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
COEFFICIENTS_PATH = os.path.join(HERE, "face-coefficients.json")
VISION = os.path.expanduser("~/.cache/edit-video-by-style/faces")
ENV = dict(os.environ, PATH="/opt/homebrew/bin:" + os.environ.get("PATH", ""))
if sys.platform != "darwin":
    sys.exit("Chỉ đo được trên Mac (cần Vision).")
if not os.path.exists(VISION) or os.path.getmtime(os.path.join(HERE, "face-recognition.swift")) > os.path.getmtime(VISION):
    subprocess.run(["swiftc", "-O", os.path.join(HERE, "face-recognition.swift"), "-o", VISION], check=True, env=ENV)
old = json.load(open(COEFFICIENTS_PATH, encoding="utf-8")) if os.path.exists(COEFFICIENTS_PATH) else {}
temporary_dir = tempfile.mkdtemp(prefix="face-coefficients-")
frames_dir = os.path.join(temporary_dir, "f"); os.makedirs(frames_dir)
for i, video_path in enumerate(sys.argv[1:]):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video_path, "-vf", "fps=1/15,scale=360:-2", "-q:v", "5", os.path.join(frames_dir, f"f_{i}_%05d.jpg")], check=True, env=ENV)
subprocess.run([VISION, frames_dir, os.path.join(temporary_dir, "v.json")], check=True, env=ENV, capture_output=True)
# chạy cách máy khác với hệ số trung tính
neutral = {"center_x_offset": 0, "center_y_offset": 0, "width_scale": 1, "height_scale": 1, "mouth_scale": 1, "threshold": old.get("threshold", 0.9)}
json.dump(neutral, open(COEFFICIENTS_PATH, "w"))
try:
    subprocess.run([sys.executable, os.path.join(HERE, "face-recognition.py"), frames_dir, os.path.join(temporary_dir, "y.json")], check=True, capture_output=True)
finally:
    json.dump(old or neutral, open(COEFFICIENTS_PATH, "w"))
vision_faces = json.load(open(os.path.join(temporary_dir, "v.json"))); other_faces = json.load(open(os.path.join(temporary_dir, "y.json")))
pairs, missing = [], 0
for vision_frame, other_frame in zip(vision_faces, other_faces):
    used = set()
    for vision_face in vision_frame:
        vision_center = (vision_face["x"] + vision_face["width"] / 2, vision_face["y"] + vision_face["height"] / 2)
        j = next((j for j, other_face in enumerate(other_frame) if j not in used and abs(vision_center[0] - other_face["x"] - other_face["width"] / 2) < vision_face["width"] and abs(vision_center[1] - other_face["y"] - other_face["height"] / 2) < vision_face["height"]), None)
        if j is None: missing += 1
        else: used.add(j); pairs.append((vision_face, other_frame[j]))
extra = sum(map(len, other_faces)) - len(pairs)
if len(pairs) < 20:
    shutil.rmtree(temporary_dir); sys.exit(f"Quá ít mặt ghép được ({len(pairs)}) — chọn video có người nói rõ mặt.")
median = statistics.median
mouth_pairs = [(vision_face["mouthOpening"], other_face["mouthOpening"]) for vision_face, other_face in pairs if other_face["mouthOpening"] > 0.005 and vision_face["mouthOpening"] > 0.005]
coefficients = {"center_x_offset": round(median([(vision_face["x"] + vision_face["width"] / 2 - other_face["x"] - other_face["width"] / 2) / other_face["width"] for vision_face, other_face in pairs]), 4),
      "center_y_offset": round(median([(vision_face["y"] + vision_face["height"] / 2 - other_face["y"] - other_face["height"] / 2) / other_face["height"] for vision_face, other_face in pairs]), 4),
      "width_scale": round(median([vision_face["width"] / other_face["width"] for vision_face, other_face in pairs]), 4), "height_scale": round(median([vision_face["height"] / other_face["height"] for vision_face, other_face in pairs]), 4),
      "mouth_scale": round(median([vision_mouth / other_mouth for vision_mouth, other_mouth in mouth_pairs]), 4) if mouth_pairs else 1.0, "threshold": neutral["threshold"],
      "measured_on": f"{len(vision_faces)} khung, {len(pairs)} cặp mặt; Vision có mà máy khác thiếu {missing}, máy khác thêm {extra}"}
json.dump(coefficients, open(COEFFICIENTS_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
shutil.rmtree(temporary_dir)
print(json.dumps(coefficients, ensure_ascii=False))
