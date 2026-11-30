#!/bin/bash
# Chuyển tin nhắn thoại (Telegram .oga/.ogg, hay file tiếng bất kỳ) thành chữ tiếng Việt, chạy hoàn toàn trên Mac (không tốn token).
# Dùng: bash voice-messages.sh <đường dẫn file>   → in ra lời nói.
# Cần: ffmpeg, whisper-cli (brew install ffmpeg whisper-cpp) và mô hình ~/whisper-models/ggml-large-v3-turbo.bin
#   (tải: curl -L -o ~/whisper-models/ggml-large-v3-turbo.bin https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo.bin).
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
VAO="$1"; MH="${WHISPER_MODEL:-$HOME/whisper-models/ggml-large-v3-turbo.bin}"
[ -f "$VAO" ] || { echo "LOI: không thấy file $VAO"; exit 1; }
[ -f "$MH" ] || { echo "LOI: chưa có mô hình whisper ($MH)"; exit 1; }
# Chuẩn hoá âm lượng (loudnorm): tin nói nhỏ (13/11, mức trung bình -28 dB) mới chép được.
TAM=$(mktemp -d); trap 'rm -rf "$TAM"' EXIT
ffmpeg -nostdin -loglevel error -i "$VAO" -af loudnorm -ar 16000 -ac 1 "$TAM/a.wav" || { echo "LOI: không đọc được file tiếng"; exit 1; }
# Không dùng cờ -nt (bỏ mốc thời gian): với cờ đó mô hình bịa câu "Hãy subscribe cho kênh Ghiền Mì Gõ…" thay cho lời thật
# (gặp 15/11, 22/11, 30/11: tin thoại rõ tiếng mà bot ghi sai). Giữ mốc thời gian rồi cắt bỏ khi in.
BIA="subscribe|Ghiền Mì Gõ|La La School|đăng ký kênh|không bỏ lỡ những video|cảm ơn các bạn đã (theo dõi|xem)"
# Câu bịa quen thuộc của whisper (thường dính ở cuối tin, hoặc cả tin khi đọc hỏng): bỏ riêng từng đoạn bịa, giữ lời thật.
CHU=$(whisper-cli -m "$MH" -l vi -np -t 8 -f "$TAM/a.wav" 2>/dev/null | sed -E 's/^\[[^]]*\] *//; s/^ *//' | grep -viE "$BIA" | tr '\n' ' ' | sed 's/  */ /g; s/^ *//; s/ *$//')
if [ -z "$CHU" ]; then echo "LOI: chép lời không tin được (máy chỉ nghe ra câu bịa hoặc im lặng). Hỏi David nhắn lại bằng chữ."; exit 1; fi
echo "$CHU" | grep -qiE "subscribe|Ghiền Mì Gõ|đăng ký kênh|cảm ơn các bạn đã (theo dõi|xem)"; then
  echo "LOI: chép lời không tin được (máy nghe ra: ${CHU:-trống}). Hỏi David nhắn lại bằng chữ."; exit 1
fi
echo "$CHU"
