# Dò đoạn HỎNG trong các clip của dự án ghép: speech-frame.py <dự án> [c1 c2 …]
# Mỗi 0,5 s đo độ sáng (YAVG) và độ tương phản (YHIGH − YLOW) trên bản thu nhỏ.
#   TÚI/CHE  tương phản < 60 (khung một màu: trong túi, ngón tay che ống kính, áp vào người). Ngưỡng 30 cũ bỏ sót túi màu hồng
#            (c13 vlog leo núi: 20–39); clip quay thường không khung nào dưới 60 (đo 10 clip 2026-11-04).
#   Khoảng hỏng cách nhau < 1 s gộp làm một.
#   TỐI      YAVG < 28
#   (Không dò RUNG theo YDIF: selfie vừa đi vừa quay thì 2 khung cách 0,5 s luôn khác nhau → gắn nhầm ~90% clip — vlog leo núi
#   2026-11-03. Rung/nhoè soát bằng mắt trên half_XX.jpg.)
# Ghi checks/cN/speech-frame.txt (từng khoảng ≥ 1 s + lý do) và in bảng tổng. Chỉ là gợi ý: đoạn có lời/cảm xúc vẫn giữ (multi-segment-video.md 2c) —
# đối chiếu loudness.txt + transcript + half_XX.jpg trước khi bỏ. KHÔNG dò được hình lật ngang/lộn ngược/quay loạn (vừa rút máy khỏi
# túi) → tờ soát checks/segments/ của vlog-cut-list.py. Hình hỏng thì bỏ kể cả có lời.
import os, re, subprocess, sys

project_dir = os.path.expanduser(sys.argv[1])
clip_ids = sys.argv[2:] or sorted((name for name in os.listdir(os.path.join(project_dir, 'checks')) if re.fullmatch(r'c\d+', name)), key=lambda name: int(name[1:]))
STEP = 0.5

def stats(clip):
    output = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', 'fps=2,scale=270:-2,signalstats,metadata=print:file=-',
                          '-f', 'null', '-'], capture_output=True, text=True).stdout
    rows, current = [], {}
    for line in output.splitlines():
        if line.startswith('frame:'):
            if current: rows.append(current)
            current = {}
        match = re.match(r'lavfi\.signalstats\.(YAVG|YLOW|YHIGH|YDIF)=([\d.]+)', line)
        if match: current[match.group(1)] = float(match.group(2))
    if current: rows.append(current)
    return rows

def tag(row):
    if row.get('YHIGH', 255) - row.get('YLOW', 0) < 60: return 'TÚI/CHE'
    if row.get('YAVG', 255) < 28: return 'TỐI'
    return None

total_bad = 0.0
print(f"{'clip':5} {'dài':>6}  đoạn hỏng (≥ 1 s)")
for clip_id in clip_ids:
    clip = os.path.join(project_dir, 'motion/public/video-segments', clip_id + '.mp4')
    rows = stats(clip)
    tags = [tag(row) for row in rows]
    runs, i = [], 0
    while i < len(tags):
        if tags[i]:
            j = i
            while j + 1 < len(tags) and tags[j + 1]: j += 1
            start, end = i * STEP, (j + 1) * STEP
            if end - start >= 1.0:
                reason = max(set(tag_value for tag_value in tags[i:j + 1] if tag_value), key=tags[i:j + 1].count)
                runs.append((start, end, reason))
            i = j + 1
        else: i += 1
    merged = []
    for run in runs:
        if merged and run[0] - merged[-1][1] < 1.0: merged[-1] = (merged[-1][0], run[1], merged[-1][2])
        else: merged.append(run)
    runs = merged
    duration = len(rows) * STEP
    bad_seconds = sum(end - start for start, end, _ in runs); total_bad += bad_seconds
    with open(os.path.join(project_dir, 'checks', clip_id, 'speech-frame.txt'), 'w') as file:
        for start, end, reason in runs: file.write(f'{start:.1f}-{end:.1f} {reason}\n')
    summary = ' · '.join(f'{start:.1f}–{end:.1f} {reason}' for start, end, reason in runs) or '—'
    print(f'{clip_id:5} {duration:6.1f}  {summary}' + (f'   ({bad_seconds / duration:.0%})' if runs else ''))
print(f'Tổng hỏng gợi ý: {total_bad:.0f} s')
