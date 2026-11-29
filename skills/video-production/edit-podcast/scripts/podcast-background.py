#!/usr/bin/env python3
"""Nền video podcast: podcast-background.py <dự án> — media/background.mp4 (node render-layers.mjs nen) + audio.m4a → source-video.mp4.
Từ đây mọi bước của skill gốc dùng source-video.mp4 như "video gốc" (export-final.py, check-frames.sh, pillar_base)."""
import os, subprocess, sys
import shutil
FF = "/opt/homebrew/bin/ffmpeg" if os.path.exists("/opt/homebrew/bin/ffmpeg") else shutil.which("ffmpeg")   # Mac: Homebrew; máy khác: ffmpeg trong PATH
P = os.path.expanduser(sys.argv[1]); M = os.path.join(P, "media")
out = os.path.join(M, "source-video.mp4")
subprocess.run([FF, "-y", "-v", "error", "-i", os.path.join(M, "background.mp4"), "-i", os.path.join(M, "audio.m4a"),
                "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", "-movflags", "+faststart", out], check=True)
print(out)
