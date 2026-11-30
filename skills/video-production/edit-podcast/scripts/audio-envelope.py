#!/usr/bin/env python3
"""Sóng âm: audio-envelope.py <dự án> → motion/src/audio-envelope.js {fps, values: [0–1 mỗi khung]} (độ lớn tiếng theo khung video, đã làm mượt)."""
import json, os, subprocess, sys
import shutil
FFMPEG = "/opt/homebrew/bin/ffmpeg" if os.path.exists("/opt/homebrew/bin/ffmpeg") else shutil.which("ffmpeg")   # Mac: Homebrew; máy khác: ffmpeg trong PATH
import numpy
project_dir = os.path.expanduser(sys.argv[1]); FPS = 30; SAMPLE_RATE = 48000
raw = subprocess.run([FFMPEG, "-v", "error", "-i", os.path.join(project_dir, "media/audio.wav"), "-ac", "1", "-ar", str(SAMPLE_RATE),
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
samples = numpy.frombuffer(raw, numpy.float32); samples_per_frame = SAMPLE_RATE // FPS
frame_count = len(samples) // samples_per_frame
rms = numpy.sqrt((samples[:frame_count * samples_per_frame].reshape(frame_count, samples_per_frame) ** 2).mean(1) + 1e-12)
decibels = 20 * numpy.log10(rms)
low, high = numpy.percentile(decibels, 10), numpy.percentile(decibels, 97)
levels = numpy.clip((decibels - low) / max(1e-6, high - low), 0, 1) ** 1.4
smoothed = numpy.zeros_like(levels); current = 0.0
for i, level in enumerate(levels):            # lên nhanh, xuống chậm — sóng không giật
    current = level if level > current else current * 0.82 + level * 0.18
    smoothed[i] = current
open(os.path.join(project_dir, "motion/src/audio-envelope.js"), "w").write(
    "// Độ lớn tiếng theo khung (podcast, sóng âm) — tự sinh bởi edit-podcast/scripts/audio-envelope.py\n"
    f"export default {{fps: {FPS}, values: {json.dumps([round(float(level), 2) for level in smoothed], separators=(',', ':'))}}};\n")
print(f"audio-envelope.js {len(smoothed)} khung")
