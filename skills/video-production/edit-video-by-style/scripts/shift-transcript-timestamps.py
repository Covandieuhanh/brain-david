#!/usr/bin/env python3
"""Dời lời đã chép từ bản thô sang bản sạch (không chép lại): shift-transcript-timestamps.py <dự án>
Đọc checks/cleanup/{transcript,word-timestamps}.srt (mốc bản thô) + segments.json → checks/source/{transcript,word-timestamps}.srt (mốc bản sạch).
Từ / câu nằm trong đoạn đã cắt bị bỏ. Dùng khi chỉ cắt vài đoạn (vd. lời chào kênh cũ ở video dài) — nhanh, tốn ít tài nguyên máy hơn
analyze-video.sh và giữ nguyên chữ đã soát. (2026-11-08)"""
import json, os, re, sys
project_dir = os.path.expanduser(sys.argv[1])
segments = json.load(open(os.path.join(project_dir, "checks/cleanup/segments.json")))
to_seconds = lambda hours, minutes, seconds, milliseconds: int(hours) * 3600 + int(minutes) * 60 + int(seconds) + int(milliseconds) / 1000
def format_time(total_seconds):
    total_seconds = max(0, total_seconds); hours = int(total_seconds // 3600); minutes = int(total_seconds % 3600 // 60); seconds = total_seconds % 60
    return f"{hours:02d}:{minutes:02d}:{int(seconds):02d},{int(round((seconds - int(seconds)) * 1000)) % 1000:03d}"
def map_time(time_value):
    for segment in segments:
        if segment["raw_start"] - 0.05 <= time_value <= segment["raw_end"] + 0.05: return segment["clean_start"] + min(max(time_value, segment["raw_start"]), segment["raw_end"]) - segment["raw_start"]
    return None
os.makedirs(os.path.join(project_dir, "checks/source"), exist_ok=True)
for name in ("transcript", "word-timestamps"):
    source_path = os.path.join(project_dir, f"checks/cleanup/{name}.srt")
    if not os.path.exists(source_path): continue
    text = open(source_path, encoding="utf-8").read(); lines = []; count = 0
    for match in re.finditer(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\n([^\n]*)", text):
        start, end = map_time(to_seconds(*match.groups()[:4])), map_time(to_seconds(*match.groups()[4:8]))
        if start is None or end is None or end < start: continue
        count += 1; lines.append(f"{count}\n{format_time(start)} --> {format_time(end)}\n{match.group(9)}\n")
    open(os.path.join(project_dir, f"checks/source/{name}.srt"), "w", encoding="utf-8").write("\n".join(lines))
    print(name, count, "dòng")
