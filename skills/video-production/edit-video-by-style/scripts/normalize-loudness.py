#!/usr/bin/env python3
"""CHUẨN ÂM LƯỢNG ĐẦU RA (khối 09, David chốt 2026-11-06): normalize-loudness.py <video> [--measure-only]
Đo độ to + đỉnh thật cả video. Lệch mục tiêu trong hồ sơ chung (`music.final_loudness_LUFS`) quá `music.tolerance_LU`, HOẶC đỉnh thật vượt
`music.true_peak_dB` thì chỉnh cả bài cùng một mức (giữ tương quan giọng và nhạc) và chặn đỉnh ở mẫu 192 kHz (≈ đỉnh thật), không can thiệp vào hình.
Trước 10/11/2026 độ to đạt thì bỏ qua đỉnh → podcast thử ra đỉnh −1,0 dB. Chặn đỉnh làm bài nhỏ đi nên đo lại và bù, tối đa 3 lượt, luôn xuất từ bản trước khi chỉnh. --measure-only: chỉ đo, không sửa."""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.realpath(__file__))
MUSIC_PROFILE = json.load(open(os.path.join(HERE, "../../brand-profiles/shared.json"), encoding="utf-8"))["music"]
TARGET_LOUDNESS, TOLERANCE = MUSIC_PROFILE["final_loudness_LUFS"], MUSIC_PROFILE["tolerance_LU"]
PEAK_LIMIT_LINEAR = 10 ** (MUSIC_PROFILE["true_peak_dB"] / 20)


def measure(video_path):
    stderr_text = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", video_path, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    true_peak = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", stderr_text)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", stderr_text)[-1]), (-120.0 if not true_peak or true_peak[-1] == "-inf" else float(true_peak[-1]))


video_path = os.path.expanduser(sys.argv[1])
loudness, true_peak = measure(video_path)
deviation = TARGET_LOUDNESS - loudness
peak_exceeded = true_peak > MUSIC_PROFILE["true_peak_dB"]
if "--measure-only" in sys.argv or (abs(deviation) <= TOLERANCE and not peak_exceeded):
    print(f"âm lượng {loudness:.1f} LUFS (chuẩn {TARGET_LOUDNESS}) · đỉnh {true_peak:.1f} dBTP: {'đạt' if abs(deviation) <= TOLERANCE and not peak_exceeded else 'chưa đạt'}")
    sys.exit(0)
adjusted_path, original_path = video_path + ".loudness-adjust.mp4", video_path + ".before-adjust.mp4"
os.replace(video_path, original_path)                                  # giữ bản trước khi chỉnh: mỗi lượt xuất lại TỪ BẢN NÀY, không nén AAC chồng
limit_decibel = MUSIC_PROFILE["true_peak_dB"] - 0.5                       # chặn thấp hơn chuẩn 0,5 dB: AAC đẩy đỉnh lên lại một chút
gain = deviation if abs(deviation) > TOLERANCE else 0.0
new_loudness, new_peak = loudness, true_peak
for attempt in range(1, 7):                            # bộ chặn đỉnh làm bài nhỏ đi (10/11/2026 ra −14,8) → đo lại, bù phần thiếu, tối đa 6 lượt
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", original_path, "-map", "0:v", "-map", "0:a", "-c:v", "copy",
                    "-af", f"volume={gain:.2f}dB,aresample=192000,alimiter=limit={10 ** (limit_decibel / 20):.4f}:level=disabled:attack=5:release=60,aresample=48000",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", adjusted_path], check=True)
    new_loudness, new_peak = measure(adjusted_path)
    if abs(TARGET_LOUDNESS - new_loudness) <= TOLERANCE and new_peak <= MUSIC_PROFILE["true_peak_dB"]:
        break
    gain += TARGET_LOUDNESS - new_loudness
    # AAC đẩy đỉnh vượt ngưỡng chặn (11/11/2026: chặn −2,0 ra −1,0 sau AAC, 3 lượt không đạt) → hạ ngưỡng đúng phần vượt
    if new_peak > MUSIC_PROFILE["true_peak_dB"]: limit_decibel -= new_peak - MUSIC_PROFILE["true_peak_dB"] + 0.1
os.replace(adjusted_path, video_path)
os.remove(original_path)
passed = abs(TARGET_LOUDNESS - new_loudness) <= TOLERANCE and new_peak <= MUSIC_PROFILE["true_peak_dB"]
print(f"âm lượng {loudness:.1f} → {new_loudness:.1f} LUFS (chuẩn {TARGET_LOUDNESS}) · đỉnh {true_peak:.1f} → {new_peak:.1f} dBTP (chuẩn ≤ {MUSIC_PROFILE['true_peak_dB']}) · {attempt} lượt: {'đạt' if passed else 'CHƯA ĐẠT'}")
