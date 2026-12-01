#!/usr/bin/env python3
"""Chép lời theo từng phân đoạn ngắn rồi hợp nhất (chính xác hơn chép cả file nơi ồn).
Dùng: python3 -I transcribe-by-chunks.py <video|audio> <thư-mục-ra> [độ-dài-khúc-giây]
Ra: <thư-mục-ra>/chunk-NNNN.json (kết quả whisper) và merged-transcript.txt (mốc giờ + chữ).
Lưu ý: cuối mỗi khúc whisper hay bịa câu kêu gọi đăng ký; script lọc các câu đó, người làm vẫn phải soát tay chỗ nghi ngờ."""
import json, os, subprocess, sys, glob
source_path, output_dir = sys.argv[1], sys.argv[2]
chunk_length = float(sys.argv[3]) if len(sys.argv) > 3 else 30.0
os.makedirs(output_dir, exist_ok=True)
local_bin = os.path.expanduser('~/.local/bin')
os.environ['PATH'] = local_bin + os.pathsep + os.environ['PATH']
duration = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', source_path]).decode().strip())
MODEL = os.environ.get('WHISPER_MODEL') or next(iter(glob.glob(os.path.expanduser('~/.local/share/whisper/*large-v3-turbo*.bin')) + glob.glob(os.path.expanduser('~/**/ggml-large-v3-turbo*.bin'), recursive=True)), None)
if not MODEL: sys.exit('Không thấy mô hình whisper; đặt biến WHISPER_MODEL')
FABRICATED_PHRASES = ('subscribe', 'đăng ký kênh', 'ghiền mì gõ', 'cảm ơn các bạn đã theo dõi')
chunk_start, i, rows = 0.0, 0, []
while chunk_start < duration:
    wav_path = f'{output_dir}/chunk-{i:04d}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(chunk_start), '-t', str(chunk_length), '-i', source_path, '-ac', '1', '-ar', '16000',
                    '-af', 'highpass=f=80,lowpass=f=7500,loudnorm', wav_path], check=True)
    base_path = f'{output_dir}/chunk-{i:04d}'
    subprocess.run(['whisper-cli', '-m', MODEL, '-f', wav_path, '-l', 'vi', '-mc', '0', '-bs', '8', '-bo', '8', '-oj', '-of', base_path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for segment in json.load(open(base_path + '.json', encoding='utf-8'))['transcription']:
            text = segment['text'].strip(); start = segment['offsets']['from'] / 1000 + chunk_start; end = segment['offsets']['to'] / 1000 + chunk_start
            if text and not any(phrase in text.lower() for phrase in FABRICATED_PHRASES): rows.append((start, end, text))
    except Exception as error:
        print('lỗi phân đoạn', i, error)
    os.remove(wav_path); chunk_start += chunk_length; i += 1
with open(f'{output_dir}/merged-transcript.txt', 'w', encoding='utf-8') as file:
    for start, end, text in rows: file.write(f'[{start:8.2f} → {end:8.2f}] {text}\n')
print('Đã chép lời xong', len(rows), 'câu, lưu ở', f'{output_dir}/merged-transcript.txt')
