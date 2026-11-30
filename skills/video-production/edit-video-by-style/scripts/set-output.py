# Đổi khung xuất: set-output.py <dự án> pillar|same
#   pillar: gốc dọc → xuất ngang 1920×1080 (video giữa, hai bên chữ) — ghi motion/src/output.js
#   same:   xuất cùng khung video gốc (mặc định)
# Gốc ngang → xuất dọc KHÔNG dùng file này: chạy analyze-reframe.sh + reframe-plan.py (biến video gốc thành dọc).
import os, sys

project_dir, mode = os.path.expanduser(sys.argv[1]), sys.argv[2]
value = "{layout: 'pillar', width: 1920, height: 1080, base: 'background-horizontal.mp4'}" if mode == "pillar" else "null"
open(os.path.join(project_dir, "motion", "src", "output.js"), "w").write(
    "// Khung xuất khi KHÁC khung video gốc — scripts/set-output.py tự điền. null = xuất cùng khung với video gốc.\n"
    f"export default {value};\n")
print("output:", value)
