#!/usr/bin/env python3
"""Nền video podcast: podcast-background.py <dự án> — media/background.mp4 (node render-layers.mjs background) + audio.m4a → source-video.mp4.
Từ đây mọi bước của skill gốc dùng source-video.mp4 như "video gốc" (export-final.py, check-frames.sh, pillar_base)."""
import os, subprocess, sys
import shutil
FFMPEG = "/opt/homebrew/bin/ffmpeg" if os.path.exists("/opt/homebrew/bin/ffmpeg") else shutil.which("ffmpeg")   # Mac: Homebrew; máy khác: ffmpeg trong PATH
project_dir = os.path.expanduser(sys.argv[1]); media_dir = os.path.join(project_dir, "media")
output_path = os.path.join(media_dir, "source-video.mp4")
subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(media_dir, "background.mp4"), "-i", os.path.join(media_dir, "audio.m4a"),
                "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", "-movflags", "+faststart", output_path], check=True)
print(output_path)
