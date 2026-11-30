#!/bin/bash
# Bot Sổ nhớ: nối một dòng vào cuối một sổ, không cần đọc file trước (đỡ token: hộp thư tháng dài hàng chục nghìn chữ).
# Dùng: bash add-row.sh <file trong thư mục sổ, ví dụ inbox/2026-11.md> "<dòng>" ["<dòng 2>" ...]
# Chỉ ghi trong ~/Documents/2-personal/notebook-bot; file chưa có thì tạo (thư mục con cũng tạo).
DATA="$HOME/Documents/2-personal/notebook-bot"
[ $# -ge 2 ] || { echo "Dùng: add-row.sh <file> \"<dòng>\"" >&2; exit 2; }
RELATIVE_FILE="$1"; shift
case "$RELATIVE_FILE" in /*|*..*) echo "Chỉ ghi file trong thư mục sổ (đường dẫn tương đối, không có ..)" >&2; exit 2;; esac
TARGET_FILE="$DATA/$RELATIVE_FILE"; mkdir -p "$(dirname "$TARGET_FILE")"
# File chưa kết thúc bằng xuống dòng thì thêm một dấu xuống dòng trước, để dòng mới không dính vào dòng cuối.
[ -s "$TARGET_FILE" ] && [ -n "$(tail -c 1 "$TARGET_FILE")" ] && printf '\n' >> "$TARGET_FILE"
for line in "$@"; do printf '%s\n' "$line" >> "$TARGET_FILE"; done
echo "Đã thêm $# dòng vào $RELATIVE_FILE"
