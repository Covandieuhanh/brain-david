# Tờ duyệt liên kết (chế độ ghép): link-table.py <dự án>
# Mỗi đoạn trích dẫn trong cut-list.js thành 1 hàng: [người nói lúc bắt đầu câu | khung trích dẫn đúng như sẽ render]
# → checks/links.jpg, đánh số hàng theo thứ tự trong video (khớp bảng liên kết trong montage-plan.md).
# Chạy SAU khi viết cut-list.js, TRƯỚC khi render — người dùng duyệt tờ này + kế hoạch rồi mới render.
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../scripts"))
from _shared import node_env

project_dir = os.path.expanduser(sys.argv[1])
motion_dir = os.path.join(project_dir, "motion")
NODE_ENVIRONMENT = node_env()
# Khoá SEGS, cite, start, dur, audio, clip, from, to, label là lược đồ cut-list.js của khuôn dựng (JavaScript đọc) nên giữ nguyên.
citations = json.loads(subprocess.check_output(["node", "-e",
    "import('./src/cut-list.js').then(m=>console.log(JSON.stringify(m.SEGS.filter(s=>s.cite))))"],
    cwd=motion_dir, env=NODE_ENVIRONMENT, stderr=subprocess.DEVNULL))
if not citations:
    sys.exit("Chưa có đoạn trích dẫn nào trong cut-list.js")
midpoints = [f"{segment['start'] + segment['duration'] / 2:.2f}" for segment in citations]
subprocess.run(["node", "stills.mjs", *midpoints], cwd=motion_dir, env=NODE_ENVIRONMENT, check=True, capture_output=True)
temporary_dir = os.path.join(project_dir, "checks", "links-temporary"); shutil.rmtree(temporary_dir, ignore_errors=True); os.makedirs(temporary_dir)
for index, (segment, midpoint) in enumerate(zip(citations, midpoints)):
    face_path = os.path.join(temporary_dir, f"a{index}.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{segment['audio']['from'] + 0.3:.2f}", "-i",
                    os.path.join(motion_dir, "public", "video-segments", segment["audio"]["clip"] + ".mp4"), "-frames:v", "1",
                    "-vf", "scale=360:-2", "-update", "1", face_path], check=True, env=NODE_ENVIRONMENT)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", face_path, "-i", os.path.join(project_dir, "checks", "stills", f"{midpoint}.jpg"),
                    "-filter_complex", "[1:v]scale=360:-2[right_side];[0:v][right_side]hstack=2,pad=iw+20:ih+20:10:10:white",
                    "-update", "1", os.path.join(temporary_dir, f"r{index:02d}.jpg")], check=True, env=NODE_ENVIRONMENT)
columns = 1 if len(citations) < 3 else 2
subprocess.run(["ffmpeg", "-v", "error", "-y", "-pattern_type", "glob", "-i", os.path.join(temporary_dir, "r*.jpg"), "-vf",
                f"tile={columns}x{-(-len(citations) // columns)}:color=white", "-update", "1", os.path.join(project_dir, "checks", "links.jpg")],
               check=True, env=NODE_ENVIRONMENT)
for number, segment in enumerate(citations, 1):
    print(f"{number}. {segment['audio']['clip']} {segment['audio']['from']:.1f}s → {segment['clip']} {segment['from']:.1f}–{segment['to']:.1f}s"
          f" ({segment['duration']:.1f}s){'  «' + segment['cite']['label'] + '»' if segment['cite'].get('label') else ''}")
print(os.path.join(project_dir, "checks", "links.jpg"))
