# Nền khung ngang (chế độ pillar): column-background.py <dự án>
# two-sides.mp4 (node render-layers.mjs two-sides) + video gốc dọc thu vào cột giữa + tiếng gốc → media/background-horizontal.mp4
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import load, node_env, h264_encoder_arguments

project_dir = os.path.expanduser(sys.argv[1])
data = load(project_dir); project, output = data["project"], data["output_frame"]
media_dir = os.path.join(project_dir, "media")
# Cột giữa trong khung bo tròn góc, cách mép trên dưới một lề: cùng công thức CENTER và COLUMN_MARGIN trong layout.js.
margin = radius = round(output["height"] * 0.03)
column_height = output["height"] - 2 * margin
column_width = round(project["width"] * column_height / project["height"] / 2) * 2
# vị trí cột theo khoá column trong output.js (cùng công thức columnX trong layout.js)
padding = round(output["width"] * 0.05)
x = padding if output["column"] == "left" else output["width"] - padding - column_width if output["column"] == "right" else round((output["width"] - column_width) / 2)
# Mặt nạ bo góc: điểm nằm ngoài cung tròn ở bốn góc thì trong suốt.
corner = f"if(gt(abs(W/2-X),W/2-{radius})*gt(abs(H/2-Y),H/2-{radius}),if(lte(hypot({radius}-(W/2-abs(W/2-X)),{radius}-(H/2-abs(H/2-Y))),{radius}),255,0),255)"
FPS = f'{project["fpsNumerator"]}/{project["fpsDenominator"]}'
out = os.path.join(media_dir, output["base"])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-stats", "-i", os.path.join(media_dir, "two-sides.mp4"), "-i", os.path.join(media_dir, project["source"]),
                "-filter_complex", f"[1:v]scale={column_width}:{column_height}:flags=lanczos,setsar=1,format=yuva420p[scaled];"
                f"color=black:s={column_width}x{column_height}:r={FPS}:d=1,format=gray,geq=lum='{corner}',loop=loop=-1:size=1[mask];"   # tính mặt nạ một lần rồi lặp
                f"[scaled][mask]alphamerge[column];[0:v][column]overlay={x}:{margin}:shortest=1[v]",
                "-map", "[v]", "-map", "1:a", "-r", FPS, *h264_encoder_arguments('16M'), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True, env=node_env())
print(out)
