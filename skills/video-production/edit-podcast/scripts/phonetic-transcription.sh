#!/bin/zsh
# Giữ lệnh cũ cho thiết bị đã cài. Tên chuẩn: transcribe.sh.
exec zsh "${0:A:h}/transcribe.sh" "$@"
