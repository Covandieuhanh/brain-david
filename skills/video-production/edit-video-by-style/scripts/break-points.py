#!/usr/bin/env python3
"""ĐIỂM NGẮT TIẾNG (khối 02 + 13, 19/11/2026): break-points.py <video> <giây> [<giây> …]
Với mỗi mốc định cắt, tìm chỗ nhỏ tiếng gần nhất TRƯỚC và SAU (≥ 0,15 s) để cắt không cụt chữ, kèm vạch năng lượng ±2 s
(mỗi ký tự 50 ms: # to · + vừa · . nhỏ). Ngưỡng "nhỏ" tự tính theo nền ồn của chính đoạn (quán cà phê khác phòng kín).

Vì sao: mốc từng từ của whisper lệch 0,5–2 s (tập marketing 19/11: "chị đang cảm thấy" ghi 1140,84 mà nói ở 1141,6) → cắt theo mốc từ
dễ cụt chữ. Cắt ở chỗ ngắt tiếng, rồi chép lời lại đoạn đã ghép để nghe chữ đầu / cuối từng mối (khối 13)."""
import array, math, subprocess, sys, shutil

ffmpeg_path = shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg'
source_path = sys.argv[1]
for argument in sys.argv[2:]:
    cut_time = float(argument); window_start = max(0, cut_time - 2); window_end = cut_time + 2
    raw = subprocess.run([ffmpeg_path, '-v', 'error', '-ss', f'{window_start:.2f}', '-t', f'{window_end - window_start:.2f}', '-i', source_path, '-vn', '-ac', '1', '-ar', '16000',
                          '-af', 'highpass=f=150,lowpass=f=3900', '-f', 's16le', '-'], capture_output=True).stdout
    samples = array.array('h', raw); window_size = 320   # 20 ms
    levels_decibel = [20 * math.log10((math.sqrt(sum(value * value for value in samples[i:i + window_size]) / window_size) + 1) / 32768) for i in range(0, len(samples) - window_size, window_size)]
    if not levels_decibel: print(f'{cut_time}: không đọc được tiếng'); continue
    noise_floor = sorted(levels_decibel)[len(levels_decibel) // 5]; quiet_threshold = noise_floor + 4          # nhỏ = trong 4 dB trên nền ồn
    runs, run_start = [], None
    for i, level in enumerate(levels_decibel + [0]):
        if level <= quiet_threshold and run_start is None: run_start = i
        if (level > quiet_threshold or i == len(levels_decibel)) and run_start is not None:
            if (i - run_start) * 0.02 >= 0.15: runs.append((window_start + run_start * 0.02, window_start + i * 0.02))
            run_start = None
    before = max((run for run in runs if (run[0] + run[1]) / 2 <= cut_time), key=lambda run: run[1], default=None)
    after = min((run for run in runs if (run[0] + run[1]) / 2 > cut_time), key=lambda run: run[0], default=None)
    bar = ''.join('#' if level > quiet_threshold + 8 else '+' if level > quiet_threshold else '.' for level in levels_decibel[::2][:80])
    describe = lambda run: f'{(run[0] + run[1]) / 2:.2f} (lặng {run[1] - run[0]:.2f} s)' if run else 'không có'
    print(f'{cut_time:.2f}: cắt trước → {describe(before)} · cắt sau → {describe(after)}\n   {window_start:.1f} |{bar}| {window_end:.1f}')
