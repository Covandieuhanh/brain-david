#!/usr/bin/env python3
"""Dò và sửa lời "ảo" của Whisper (2026-11-10).

Whisper chạy cả tệp dài đôi khi kẹt vòng: một đoạn 30 s (hoặc cả bài) chỉ còn câu bịa kiểu
"Hãy subscribe cho kênh … để không bỏ lỡ những video hấp dẫn". Lỗi không cố định — chép lại
riêng đoạn đó thường ra đúng lời.

  hallucinated-transcript.py check <transcript.srt>                 → in các đoạn ảo; mã thoát 1 nếu còn ảo
  hallucinated-transcript.py fix <audio-16k.wav> <thư mục> [ngôn ngữ] → chép lại riêng từng đoạn ảo (transcript + word-timestamps)
"""
import os, re, subprocess, sys, tempfile

MODEL = os.path.expanduser("~/whisper-models/ggml-large-v3-turbo.bin")
FABRICATED = re.compile(r"subscribe|đăng ký kênh|ghiền mì gõ|không bỏ lỡ những video", re.I)
ENVIRONMENT = dict(os.environ, PATH="/opt/homebrew/bin:" + os.environ.get("PATH", ""))


def parse_timestamp(text):
    hours, minutes, rest = text.split(":"); return int(hours) * 3600 + int(minutes) * 60 + float(rest.replace(",", "."))


def format_timestamp(seconds):
    seconds = max(0.0, seconds); milliseconds = round(seconds * 1000)
    return f"{milliseconds // 3600000:02d}:{milliseconds // 60000 % 60:02d}:{milliseconds // 1000 % 60:02d},{milliseconds % 1000:03d}"


def read_srt(path):
    if not os.path.exists(path): return []
    entries = []
    for block in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip()):
        lines = block.strip().splitlines()
        i = next((index for index, line in enumerate(lines) if "-->" in line), None)
        if i is None: continue
        start, end = [parse_timestamp(part.strip()) for part in lines[i].split("-->")]
        entries.append([start, end, " ".join(lines[i + 1:]).strip()])
    return entries


def write_srt(path, segments):
    with open(path, "w", encoding="utf-8") as file:
        for number, (start, end, text) in enumerate(segments, 1): file.write(f"{number}\n{format_timestamp(start)} --> {format_timestamp(end)}\n {text}\n\n")


def hallucinated_ranges(segments):
    """Các khoảng [start, end] bị ảo: câu bịa đặt quen thuộc, câu lặp ít nhất 3 lần chiếm hơn 30%, hoặc đoạn ít nhất 25 s mà rất ít chữ."""
    if not segments: return [[0.0, None]]
    texts = [segment[2] for segment in segments]
    repeated = {text for text in set(texts) if text and texts.count(text) >= 3 and texts.count(text) / len(texts) > 0.3}
    bad = [[start, end] for start, end, text in segments
           if FABRICATED.search(text) or text in repeated or (end - start >= 25 and len(text.split()) < (end - start) * 0.8)]
    merged = []
    for start, end in bad:
        if merged and start - merged[-1][1] < 1: merged[-1][1] = end
        else: merged.append([start, end])
    return merged


def retranscribe(audio_path, start, end, language, word_level):
    """Chép lại riêng [start, end]. Whisper không cố định và nhạy với độ dài đoạn (đo 2026-11-10: đoạn dài đúng
    30/60/90 s ra lời đúng, 29,98 s hay 30,5 s lại bịa) — thử các cửa sổ dài bội số 30 s phủ [start, end],
    tiếng gốc rồi tiếng đã lọc; chỉ giữ câu có điểm giữa nằm trong [start, end]."""
    import math
    window_count = max(1, math.ceil((end - start) / 30 - 1e-6))
    with tempfile.TemporaryDirectory() as temporary_dir:
        clip_path = os.path.join(temporary_dir, "clip.wav")
        # lead: bắt đầu sớm hơn đầu phân đoạn ảo vài giây để Whisper có ngữ cảnh (18/11/2026 — bản dài 54 phút: 5 phân đoạn 30 s
        # chép lại từ đúng đầu phân đoạn vẫn ảo, lùi 4 s hoặc 12 s thì ra lời thật)
        for lead in (0, 4, 12):
          clip_start = max(0.0, start - lead)
          for audio_filter in ([], ["-af", "highpass=f=120,dynaudnorm"]):
            for count in (window_count, window_count + 1, window_count + 2):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(clip_start), "-t", str(30 * count), "-i", audio_path, *audio_filter, clip_path],
                               check=True, env=ENVIRONMENT)
                command = ["whisper-cli", "-m", MODEL, "-l", language, "-f", clip_path, "-mc", "0", "-np", "-osrt", "-of", os.path.join(temporary_dir, "output")]
                if word_level: command[-4:-4] = ["-ml", "1", "-sow"]
                subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=ENVIRONMENT)
                result = [[segment_start + clip_start, segment_end + clip_start, text] for segment_start, segment_end, text in read_srt(os.path.join(temporary_dir, "output.srt"))
                          if text and start - 0.05 <= (segment_start + segment_end) / 2 + clip_start <= end + 0.05]
                if result and not hallucinated_ranges([[segment_start - start, segment_end - start, text] for segment_start, segment_end, text in result]
                                                       if not word_level else group_words(result)):
                    return result
    return None


def group_words(words):
    """Gộp từ thành câu khoảng mỗi 8 s để dò ảo trên word-timestamps.srt."""
    sentences = []
    for start, end, text in words:
        if sentences and start - sentences[-1][0] < 8: sentences[-1][1] = end; sentences[-1][2] += " " + text
        else: sentences.append([start, end, text])
    return sentences


def mismatched_ranges(segments, words):
    """Khoảng mà word-timestamps.srt không khớp transcript (lời từng từ ảo riêng)."""
    import difflib
    bad = []
    tokens = lambda text: re.sub(r"[^\w ]", "", text.lower()).split()
    for start, end, text in segments:
        word_text = " ".join(word[2] for word in words if start - 0.3 <= (word[0] + word[1]) / 2 <= end + 0.3)
        if difflib.SequenceMatcher(a=tokens(text), b=tokens(word_text), autojunk=False).ratio() < 0.5:
            if bad and start - bad[-1][1] < 1: bad[-1][1] = end
            else: bad.append([start, end])
    return bad


def fix(audio_path, output_dir, language="vi"):
    transcript_path, words_path = os.path.join(output_dir, "transcript.srt"), os.path.join(output_dir, "word-timestamps.srt")
    segments, words = read_srt(transcript_path), read_srt(words_path)
    duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                              "-of", "csv=p=0", audio_path], env=ENVIRONMENT))
    unresolved = []
    for start, end in hallucinated_ranges(segments):
        end = duration if end is None else min(duration, end)
        print(f"Lời ảo {format_timestamp(start)}–{format_timestamp(end)} → chép lại riêng đoạn này")
        result = retranscribe(audio_path, start, end, language, False)
        # đoạn rất ngắn (không quá 1,5 s) chỉ toàn câu bịa đặt quen thuộc = đuôi không lời → bỏ câu đó, không dừng cả quy trình
        inside = [segment for segment in segments if start - 0.05 <= (segment[0] + segment[1]) / 2 <= end + 0.05]
        if result is None and end - start <= 1.5 and end >= duration - 0.8 and inside and all(FABRICATED.search(segment[2]) for segment in inside):
            segments = [segment for segment in segments if segment not in inside]
            print("  → đuôi không lời, bỏ câu bịa đặt"); continue
        if result is None: unresolved.append([start, end]); continue
        segments = sorted([segment for segment in segments if not start - 0.05 <= (segment[0] + segment[1]) / 2 <= end + 0.05] + result)
    for _ in range(3):   # chép lại một khoảng có thể hụt từ ở ranh giới → kiểm lại
        mismatched = mismatched_ranges(segments, words)
        if not mismatched: break
        for start, end in mismatched:
            print(f"Mốc từng từ lệch lời {format_timestamp(start)}–{format_timestamp(end)} → chép lại lời từng từ đoạn này")
            result = retranscribe(audio_path, start, end, language, True)
            if result is None: continue
            words = sorted([word for word in words if not start - 0.3 <= (word[0] + word[1]) / 2 <= end + 0.3] + result)
    unresolved += mismatched_ranges(segments, words)
    # từ nằm ngoài mọi câu của transcript (ví dụ câu bịa đặt ở đuôi bài) → bỏ
    words = [word for word in words if any(start - 0.3 <= (word[0] + word[1]) / 2 <= end + 0.3 for start, end, _ in segments)]
    write_srt(transcript_path, segments); write_srt(words_path, words)
    for start, end in unresolved: print(f"⛔ Vẫn còn lời ảo {format_timestamp(start)}–{format_timestamp(end)}")
    return 1 if unresolved else 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "check":
        remaining = hallucinated_ranges(read_srt(sys.argv[2]))
        for start, end in remaining: print(f"Lời ảo {format_timestamp(start)}–{format_timestamp(end or 0)}")
        sys.exit(1 if remaining else 0)
    if len(sys.argv) >= 4 and sys.argv[1] == "fix":
        sys.exit(fix(sys.argv[2], sys.argv[3], *(sys.argv[4:5])))
    sys.exit(__doc__)
