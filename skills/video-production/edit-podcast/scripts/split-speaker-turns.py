#!/usr/bin/env python3
"""Ai đang nói: split-speaker-turns.py <dự án> [số người; bỏ trống hoặc 0 = tự đếm]
CÁCH CHÍNH (07/11/2026): pyannote speaker-diarization-3.1 (split-speaker-turns-pyannote.py, môi trường ảo ~/.venvs/pyannote) — tách người theo dấu vân giọng,
tự đếm số người; mỗi đoạn lời nhận người có thời gian trùng nhiều nhất, độ chắc = tỉ lệ trùng. Thiếu môi trường ảo / mô hình / lỗi → cách dự phòng dưới.
DỰ PHÒNG: chia lời thành từng đoạn theo chỗ ngắt (word-timestamps.srt, nghỉ ít nhất 0,35 s), đo đặc trưng giọng mỗi đoạn (cao độ, phổ mel, kênh trái/phải
nếu thu stereo tách người) → gom 2 nhóm (k-means) → motion/src/speakers.js {count, turns:[{start,end,speaker}]} + checks/speakers.md
(mỗi đoạn: người, độ chắc, lời). Người nói đầu tiên = 0. Đoạn '?' (độ chắc thấp) → đọc lời để quyết, sửa speakers.js.
Đây là ước đoán theo giọng: hai giọng cùng giới, cùng âm sắc dễ lẫn — luôn đọc lại bảng."""
import json, os, re, subprocess, sys
import shutil
FFMPEG = "/opt/homebrew/bin/ffmpeg" if os.path.exists("/opt/homebrew/bin/ffmpeg") else shutil.which("ffmpeg")   # Mac: Homebrew; máy khác: ffmpeg trong PATH
import numpy

project_dir = os.path.expanduser(sys.argv[1]); speaker_count = int(sys.argv[2]) if len(sys.argv) > 2 else 0
SAMPLE_RATE = 16000


def read_srt(path):
    entries = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        match = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*)", block, re.S)
        if match:
            parts = [int(value) for value in match.groups()[:8]]
            entries.append((parts[0] * 3600 + parts[1] * 60 + parts[2] + parts[3] / 1000, parts[4] * 3600 + parts[5] * 60 + parts[6] + parts[7] / 1000, match.group(9).strip()))
    return entries


words = [word for word in read_srt(os.path.join(project_dir, "checks/source/word-timestamps.srt")) if word[2]]
chunks, current_chunk = [], []
for word in words:
    if current_chunk and (word[0] - current_chunk[-1][1] >= 0.35 or current_chunk[-1][1] - current_chunk[0][0] >= 8):
        chunks.append(current_chunk); current_chunk = []
    current_chunk.append(word)
if current_chunk: chunks.append(current_chunk)
segments = [(chunk[0][0], chunk[-1][1], " ".join(word[2] for word in chunk)) for chunk in chunks if chunk[-1][1] - chunk[0][0] >= 0.15]


def load_audio(channel_count):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", os.path.join(project_dir, "media/audio.wav"), "-ac", str(channel_count),
                          "-ar", str(SAMPLE_RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return numpy.frombuffer(raw, numpy.float32).reshape(-1, channel_count)


stereo = load_audio(2); mono = stereo.mean(1)
# Bộ lọc mel (24 dải) cho khung 25 ms, bước 10 ms
FFT_SIZE, HOP = 512, 160
to_mel = lambda frequency: 2595 * numpy.log10(1 + frequency / 700); from_mel = lambda mel: 700 * (10 ** (mel / 2595) - 1)
mel_points = from_mel(numpy.linspace(to_mel(80), to_mel(7600), 26)); bins = numpy.floor((FFT_SIZE + 1) * mel_points / SAMPLE_RATE).astype(int)
filter_bank = numpy.zeros((24, FFT_SIZE // 2 + 1))
for i in range(24):
    left, center, right = bins[i], bins[i + 1], bins[i + 2]
    filter_bank[i, left:center] = (numpy.arange(left, center) - left) / max(1, center - left)
    filter_bank[i, center:right] = (right - numpy.arange(center, right)) / max(1, right - center)
window = numpy.hanning(400)


def voice_features(start, end):
    samples = mono[int(start * SAMPLE_RATE):int(end * SAMPLE_RATE)]
    if len(samples) < 800: samples = numpy.pad(samples, (0, 800 - len(samples)))
    frames = numpy.lib.stride_tricks.sliding_window_view(samples, 400)[::HOP] * window
    spectrum = numpy.abs(numpy.fft.rfft(frames, FFT_SIZE)) ** 2
    energy = spectrum.sum(1); keep = energy > numpy.percentile(energy, 40)          # bỏ khung lặng/hơi thở
    log_mel = numpy.log(spectrum[keep] @ filter_bank.T + 1e-9)
    # cao độ: tự tương quan trên khung có tiếng, 70–350 Hz
    pitches = []
    for frame in frames[keep][::3]:
        autocorrelation = numpy.correlate(frame, frame, "full")[399:]; low, high = SAMPLE_RATE // 350, SAMPLE_RATE // 70
        lag = low + int(numpy.argmax(autocorrelation[low:high]))
        if autocorrelation[lag] > 0.3 * autocorrelation[0]: pitches.append(SAMPLE_RATE / lag)
    stereo_part = stereo[int(start * SAMPLE_RATE):int(end * SAMPLE_RATE)]
    left_right = numpy.log((stereo_part[:, 0] ** 2).mean() + 1e-9) - numpy.log((stereo_part[:, 1] ** 2).mean() + 1e-9) if len(stereo_part) else 0.0
    return numpy.concatenate([log_mel.mean(0) - log_mel.mean(), [numpy.log(numpy.median(pitches)) if pitches else numpy.nan, left_right]])


features = numpy.array([voice_features(start, end) for start, end, _ in segments])
features[:, -2] = numpy.where(numpy.isnan(features[:, -2]), numpy.nanmedian(features[:, -2]), features[:, -2])
normalized = (features - features.mean(0)) / (features.std(0) + 1e-6)
normalized[:, -2] *= 2.5                                               # cao độ là dấu hiệu mạnh nhất
normalized[:, -1] *= 3.0 if numpy.abs(features[:, -1]).max() > 1.5 else 0.0      # thu stereo tách người → kênh là dấu hiệu chắc chắn
segment_weights = numpy.array([end - start for start, end, _ in segments])


def pyannote():
    pyannote_python = os.path.expanduser("~/.venvs/pyannote/bin/python")
    if not os.path.exists(pyannote_python): return None
    audio_path = os.path.join(project_dir, "checks/source/audio-16k.wav")
    if not os.path.exists(audio_path): audio_path = os.path.join(project_dir, "media/audio.wav")
    output_path = os.path.join(project_dir, "checks/pyannote.json")
    completed = subprocess.run([pyannote_python, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "split-speaker-turns-pyannote.py"), audio_path, output_path, str(speaker_count)],
                               capture_output=True, text=True)
    if completed.returncode or not os.path.exists(output_path):
        print("pyannote lỗi → dùng cách dự phòng:", (completed.stderr or completed.stdout).strip().splitlines()[-1:]); return None
    diarization = json.load(open(output_path)); found_count = max(1, diarization["count"])
    segment_labels, segment_confidence = numpy.zeros(len(segments), int), numpy.zeros(len(segments))
    for i, (start, end, _) in enumerate(segments):
        overlaps = numpy.zeros(found_count)
        for turn in diarization["turns"]: overlaps[turn["speaker"]] += max(0.0, min(end, turn["end"]) - max(start, turn["start"]))
        segment_labels[i] = int(overlaps.argmax()); segment_confidence[i] = overlaps.max() / max(end - start, 1e-6) if overlaps.sum() else 0.0
    order = list(dict.fromkeys(segment_labels)); segment_labels = numpy.array([order.index(label) for label in segment_labels])
    print(f"pyannote: {len(order)} người"); return len(order), segment_labels, numpy.clip(segment_confidence, 0, 1)


diarization_result = pyannote()
if diarization_result:
    speaker_count, labels, confidence = diarization_result
    speaker_count = max(speaker_count, 1)
elif speaker_count <= 0:
    speaker_count = 2                                                     # dự phòng không tự đếm được → mặc định 2 người
if diarization_result:
    pass
elif speaker_count <= 1:
    labels, confidence = numpy.zeros(len(segments), int), numpy.ones(len(segments))
else:
    best = None
    random_generator = numpy.random.default_rng(0)
    for _ in range(20):
        cluster_centers = normalized[random_generator.choice(len(normalized), speaker_count, replace=False)]
        for _ in range(50):
            distances = ((normalized[:, None, :] - cluster_centers[None]) ** 2).sum(2); assignment = distances.argmin(1)
            cluster_centers = numpy.array([numpy.average(normalized[assignment == j], 0, segment_weights[assignment == j]) if (assignment == j).any() else cluster_centers[j]
                                           for j in range(speaker_count)])
        cost = (distances.min(1) * segment_weights).sum()
        if best is None or cost < best[0]: best = (cost, assignment, distances)
    _, labels, distances = best
    sorted_distances = numpy.sort(distances, 1); confidence = 1 - sorted_distances[:, 0] / (sorted_distances[:, 1] + 1e-9)
    # làm mượt: đoạn ngắn < 1 s, kẹp giữa hai đoạn cùng người, độ chắc thấp → theo hai bên
    for i in range(1, len(labels) - 1):
        if labels[i - 1] == labels[i + 1] != labels[i] and segment_weights[i] < 1.0 and confidence[i] < 0.5: labels[i] = labels[i - 1]
    order = list(dict.fromkeys(labels)); labels = numpy.array([order.index(label) for label in labels])   # người nói đầu = 0

turns = []
for (start, end, _), label in zip(segments, labels):
    if turns and turns[-1]["speaker"] == int(label) and start - turns[-1]["end"] < 1.5: turns[-1]["end"] = round(end, 2)
    else: turns.append({"start": round(start, 2), "end": round(end, 2), "speaker": int(label)})
# Mốc từ của Whisper hay trôi qua khoảng lặng ở chỗ đổi người (đã gặp: lệch khoảng 2 s) → dời ranh giới đổi người vào khoảng lặng
# thật dài nhất trong ±2,5 s (đo năng lượng 20 ms: dưới phân vị 15 + 6 dB, kéo dài ít nhất 0,3 s)
energy_hop = SAMPLE_RATE // 50; energy_frame_count = len(mono) // energy_hop
energy_decibels = 10 * numpy.log10((mono[:energy_frame_count * energy_hop].reshape(energy_frame_count, energy_hop) ** 2).mean(1) + 1e-12)
quiet = energy_decibels < numpy.percentile(energy_decibels, 15) + 6
silences, silence_start = [], None
for i, is_quiet in enumerate(numpy.append(quiet, False)):
    if is_quiet and silence_start is None: silence_start = i
    elif not is_quiet and silence_start is not None:
        if i - silence_start >= 15: silences.append((silence_start / 50, i / 50))
        silence_start = None
for previous_turn, next_turn in zip(turns, turns[1:]):
    if previous_turn["speaker"] == next_turn["speaker"]: continue
    boundary = (previous_turn["end"] + next_turn["start"]) / 2
    nearby = [(silence_end - silence_begin, (silence_begin + silence_end) / 2) for silence_begin, silence_end in silences
              if abs((silence_begin + silence_end) / 2 - boundary) <= 2.5]
    if nearby:
        _, middle = max(nearby)
        previous_turn["end"] = round(min(previous_turn["end"], middle) if middle < previous_turn["end"] else middle - 0.05, 2)
        next_turn["start"] = round(middle + 0.05, 2)
        previous_turn["end"] = round(min(previous_turn["end"], next_turn["start"] - 0.05), 2)
open(os.path.join(project_dir, "motion/src/speakers.js"), "w").write(
    "// Lượt nói (podcast) — tự sinh bởi edit-podcast/scripts/split-speaker-turns.py, Claude sửa lại theo nội dung\n"
    f"export default {{count: {speaker_count}, turns: [\n" + ",\n".join(f"  {json.dumps(turn)}" for turn in turns) + "\n]};\n")
format_time = lambda seconds: f"{int(seconds // 60)}:{seconds % 60:04.1f}"
rows = [f"| {format_time(start)}–{format_time(end)} | {label}{'' if certainty >= 0.25 or speaker_count <= 1 else ' ?'} | {certainty:.2f} | {text[:90]} |"
        for (start, end, text), label, certainty in zip(segments, labels, confidence)]
open(os.path.join(project_dir, "checks/speakers.md"), "w").write("| Thời gian | Người | Độ chắc | Lời |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
share = [round(float(segment_weights[labels == j].sum() / segment_weights.sum() * 100)) for j in range(speaker_count)]
print(f"{len(segments)} đoạn · {len(turns)} lượt · tỉ lệ nói {share}% · không chắc: {int((confidence < 0.25).sum()) if speaker_count > 1 else 0}")
