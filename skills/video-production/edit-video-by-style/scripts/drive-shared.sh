#!/bin/zsh
# Dùng chung cho save-to-drive.sh, ready-to-post.sh: tìm thư mục Google Drive và kiểm file đã lên mây, trên mọi máy.
#   source drive-shared.sh  → $DRIVE_DIR (gốc "Drive của tôi"), find_drive, check_uploaded <thư mục>, free_local_copy <thư mục>, $DRIVE_CHECKABLE (1/0)
# Mac: Google Drive cho máy tính (~/Library/CloudStorage), kiểm lên mây bằng check-drive-upload.swift.
# Windows (WSL2): giữ đăng nhập Google Drive cho máy tính ở chế độ để tệp trên mây, KHÔNG đồng bộ thư mục nào của máy và
# KHÔNG gắn ổ đó vào Ubuntu (David 26/11/2026, projects/drive-storage.md mục "Máy Windows"). Chép lên / xuống bằng robocopy phía
# Windows (hàm drive_upload, drive_download). Không hỏi được từng tệp đã lên mây chưa → không tự xoá bản trên máy.
# Đặt DRIVE_ROOT=<đường dẫn> để chỉ định tay.
_DRIVE_SCRIPT_DIR=${${(%):-%x}:A:h}
find_drive() {
  local candidate
  if [ -n "$DRIVE_ROOT" ]; then DRIVE_DIR=$DRIVE_ROOT; return 0; fi
  [[ $OSTYPE == darwin* ]] || return 1
  for candidate in "$HOME/Library/CloudStorage/GoogleDrive-covandieuhanh@gmail.com/Drive của tôi" "$HOME"/Library/CloudStorage/GoogleDrive-*/"Drive của tôi"(N) "$HOME"/Library/CloudStorage/GoogleDrive-*/"My Drive"(N); do
    [ -d "$candidate" ] && { DRIVE_DIR=$candidate; return 0; }
  done
  return 1
}
# Câu báo khi không thấy Drive (ready-to-post.sh, save-to-drive.sh, check-environment.sh dùng chung)
if [[ $OSTYPE == darwin* ]]; then
  DRIVE_INSTRUCTIONS="mở ứng dụng Google Drive cho máy tính; thư mục ở chỗ khác thì đặt DRIVE_ROOT=<đường dẫn>"
else
  DRIVE_INSTRUCTIONS="mở Google Drive cho máy tính (đang đăng nhập sẵn, projects/drive-storage.md mục Máy Windows), chờ ổ Drive hiện ra rồi chạy lại"
fi
if [[ $OSTYPE == darwin* ]]; then
  DRIVE_CHECKABLE=1
  _DRIVE_BINARY_DIR=~/.cache/edit-video-by-style/drive; mkdir -p $_DRIVE_BINARY_DIR
  for _drive_tool in check-drive-upload free-drive-space; do [ $_DRIVE_BINARY_DIR/$_drive_tool -nt $_DRIVE_SCRIPT_DIR/$_drive_tool.swift ] || swiftc -O $_DRIVE_SCRIPT_DIR/$_drive_tool.swift -o $_DRIVE_BINARY_DIR/$_drive_tool || return 1; done
  # check-drive-upload in dòng "total=<số tệp> pending=<số tệp chưa lên mây> …" (tên khoá do check-drive-upload.swift quy định)
  check_uploaded() { $_DRIVE_BINARY_DIR/check-drive-upload "$1"; }
  free_local_copy() { $_DRIVE_BINARY_DIR/free-drive-space "$1"; }
else
  DRIVE_CHECKABLE=0
  check_uploaded() { echo "pending=0 (máy này không hỏi được Drive — xem biểu tượng Google Drive trên Windows) "; }
  free_local_copy() { :; }
fi
# Máy Windows: chép qua ổ Google Drive từ phía Windows. DRIVE_WINDOWS=<thư mục Windows> để chỉ định tay (dùng khi chạy thử).
find_drive_windows() {
  [[ $OSTYPE != darwin* ]] && command -v robocopy.exe >/dev/null || return 1
  [ -n "$DRIVE_WINDOWS" ] && { WINDOWS_DRIVE_DIR=$DRIVE_WINDOWS; return 0; }
  WINDOWS_DRIVE_DIR=$(powershell.exe -NoProfile -Command '[Console]::OutputEncoding=[Text.Encoding]::UTF8; foreach($d in [char[]](68..90)){ foreach($n in "My Drive",("Drive c"+[char]0x1EE7+"a t"+[char]0xF4+"i")){ $p="${d}:\$n"; if(Test-Path -LiteralPath $p){ $p; exit } } }' 2>/dev/null | tr -d '\r')
  [ -n "$WINDOWS_DRIVE_DIR" ]
}
windows_path() { wslpath -w "$(realpath "$1")"; }
# _robocopy <nguồn Windows> <đích Windows> [tham số robocopy ...]; mã thoát của robocopy: bit 1 = có tệp cần/đã chép, bit 2 = đích có tệp thừa, từ 8 = lỗi
_robocopy() { local source=$1 destination=$2; shift 2; robocopy.exe "$source" "$destination" /E /FFT /R:3 /W:10 /NP /NJH /NJS "$@" >/dev/null; }
_compare_copies() {
  _robocopy "$1" "$2" /L "${@:3}"; local exit_code=$? extra_files; (( exit_code < 8 && (exit_code & 1) == 0 )) || return 1
  (( exit_code & 2 )) || return 0
  # desktop.ini là tệp ẩn do chính ứng dụng Drive tạo (cờ /XF của robocopy không lọc tệp thừa ở nơi nhận) → tự lọc ở đây
  extra_files=$(robocopy.exe "$1" "$2" /E /FFT /L /NP /NJH /NJS "${@:3}" 2>/dev/null | tr -d '
' | grep -a '\*EXTRA' | grep -a -i -v 'desktop\.ini')
  [ -z "$extra_files" ] || { echo "⚠ Nơi nhận còn tệp mà nguồn không có (bản cũ đổi tên?), chưa xoá:"; print -r -- "$extra_files"; }
  return 0
}
# drive_upload <thư mục máy> <đường dẫn dưới "My Drive", dùng dấu /> [tham số loại trừ của robocopy ...]
drive_upload() {
  local drive_subpath=$2 source=$(windows_path "$1") destination="$WINDOWS_DRIVE_DIR\\${2//\//\\}"; shift 2
  _robocopy "$source" "$destination" "$@"; (( $? < 8 )) || { echo "✗ chép lên Drive lỗi, chạy lại lệnh này"; return 1; }
  _compare_copies "$source" "$destination" "$@" || { echo "✗ bản trên ổ Drive chưa khớp bản trên máy"; return 1; }
  check_cloud_upload "$source" "$drive_subpath" "$@"
}
# check_cloud_upload <thư mục Windows> <đường dẫn dưới "My Drive"> [tham số loại trừ của robocopy ...]; chờ tối đa DRIVE_WAIT_SECONDS giây (mặc định 2 giờ)
check_cloud_upload() {
  [ -n "$DRIVE_WINDOWS" ] && { echo "(ổ Drive giả khi chạy thử: bỏ bước kiểm trên mây)"; return 0; }
  local source=$1 drive_subpath=$2 argument excluded_names=(); shift 2
  for argument in "$@"; do [[ $argument == /* ]] || excluded_names+=($argument); done   # /XF, /XD là cờ robocopy; phần còn lại là tên cần bỏ qua
  local windows_python=$(powershell.exe -NoProfile -Command '(Get-Command python -ErrorAction SilentlyContinue).Source' 2>/dev/null | tr -d '\r')
  [ -n "$windows_python" ] || { echo "✗ KHÔNG KIỂM ĐƯỢC trên mây: máy Windows chưa có Python"; return 3; }
  "$(wslpath -u "$windows_python")" -I -X utf8 "$(wslpath -w $_DRIVE_SCRIPT_DIR/drive-upload.py)" "$source" "$drive_subpath" --wait ${DRIVE_WAIT_SECONDS:-7200} --exclude $excluded_names
}
# drive_download <đường dẫn dưới "My Drive"> <thư mục máy> [tham số loại trừ ...]
drive_download() {
  mkdir -p "$2"; local source="$WINDOWS_DRIVE_DIR\\${1//\//\\}" destination=$(windows_path "$2"); shift 2
  _robocopy "$source" "$destination" "$@"; (( $? < 8 )) || return 1
  _compare_copies "$source" "$destination" "$@"
}
CLOUD_CHECK_NOTE="đã xác nhận từng tệp trên mây ở dòng trên"
file_size() { wc -c < "$1" | tr -d ' '; }   # thay stat -f %z (chỉ Mac có)
