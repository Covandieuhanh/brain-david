# Nền khung ngang (chế độ pillar): column-background.py <dự án>
# two-sides.mp4 (node render-layers.mjs two-sides) + video gốc dọc thu vào cột giữa + tiếng gốc → media/background-horizontal.mp4
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, node_env, h264_encoder_arguments

project_dir = os.path.expanduser(sys.argv[1])
data = load(project_dir); project, output = data["project"], data["output_frame"]
media_dir = os.path.join(project_dir, "media")
column_width = round(project["width"] * output["height"] / project["height"] / 2) * 2          # cùng công thức CENTER trong layout.js
x = round((output["width"] - column_width) / 2)
FPS = f'{project["fpsNumerator"]}/{project["fpsDenominator"]}'
out = os.path.join(media_dir, output["base"])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-stats", "-i", os.path.join(media_dir, "two-sides.mp4"), "-i", os.path.join(media_dir, project["source"]),
                "-filter_complex", f"[1:v]scale={column_width}:{output['height']}:flags=lanczos,setsar=1[column];[0:v][column]overlay={x}:0:shortest=1[v]",
                "-map", "[v]", "-map", "1:a", "-r", FPS, *h264_encoder_arguments('16M'), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True, env=node_env())
print(out)
