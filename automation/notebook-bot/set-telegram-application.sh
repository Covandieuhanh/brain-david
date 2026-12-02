#!/bin/bash
# David tự chạy một lần trong Terminal để bot Thư ký tải được tệp trên 20 MB (find-large-file.py, tải qua giao thức gốc MTProto).
# Script hỏi mã ứng dụng Telegram (api_id, api_hash) mà David lấy ở https://my.telegram.org mục "API development tools",
# rồi ghi vào ~/.claude/channels/so-tay/.env. AI không đọc, không nhập hai mã này (luật không chạm mật khẩu, token).
# Dùng: bash set-telegram-application.sh
set -e
ENVIRONMENT_FILE="$HOME/.claude/channels/so-tay/.env"
[ -f "$ENVIRONMENT_FILE" ] || { echo "Không thấy $ENVIRONMENT_FILE (bot chưa cài)"; exit 1; }
printf 'Dán api_id (một dãy số): '; read -r APPLICATION_ID
printf 'Dán api_hash (32 ký tự, không hiện khi gõ): '; read -rs APPLICATION_HASH; echo
case "$APPLICATION_ID" in ''|*[!0-9]*) echo "api_id phải là dãy số"; exit 1;; esac
[ ${#APPLICATION_HASH} -eq 32 ] || { echo "api_hash phải đủ 32 ký tự"; exit 1; }
TEMPORARY_FILE=$(mktemp)
grep -v '^TELEGRAM_API_ID=\|^TELEGRAM_API_HASH=' "$ENVIRONMENT_FILE" > "$TEMPORARY_FILE" || true
printf 'TELEGRAM_API_ID=%s\nTELEGRAM_API_HASH=%s\n' "$APPLICATION_ID" "$APPLICATION_HASH" >> "$TEMPORARY_FILE"
cat "$TEMPORARY_FILE" > "$ENVIRONMENT_FILE"; rm -f "$TEMPORARY_FILE"; chmod 600 "$ENVIRONMENT_FILE"
# Môi trường Python riêng có thư viện Telethon (tạo nếu chưa có).
ENVIRONMENT_DIRECTORY="$HOME/.local/share/notebook-bot-environment"
[ -x "$ENVIRONMENT_DIRECTORY/bin/python" ] || { python3 -m venv "$ENVIRONMENT_DIRECTORY" && "$ENVIRONMENT_DIRECTORY/bin/pip" install -q telethon cryptg; }
echo "Đã lưu. Thử tải: bot sẽ tự dùng khi anh gửi tệp trên 20 MB."
