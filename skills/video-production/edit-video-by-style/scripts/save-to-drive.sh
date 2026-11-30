#!/bin/zsh
# Đưa một tập đã dọn lên Drive rồi xoá trên Mac (luật: ghi nhớ video-transfer-via-drive — Mac chỉ giữ việc đang làm).
#   zsh save-to-drive.sh <tập>      (tên tập hoặc ~/Movies/videos/<mã video gốc>/<ngày>-<tên>, hoặc ~/Movies/videos/vlog/<tên>; chạy nền vì chờ Drive tải lên)
# Chép vào Drive videos/<mã video gốc>/<ngày>-<tên> (cùng đường dẫn với máy, gom theo video gốc), cùng thư mục source/ của video gốc,
# bỏ node_modules/.remotion/.cache/.DS_Store, chờ mọi file lên mây xong, so khớp từng file, giải phóng bản cache Drive, rồi mới xoá dự án trên Mac.
# Bản cuối chưa đăng (<tập>/ready-to-post/) vẫn giữ trên Mac tới khi chạy ready-to-post.sh done (đã lên Drive cùng lúc).
# Video gốc trên máy chỉ xoá khi thư mục video gốc không còn tập nào khác đang làm.
# Không khớp / quá giờ → giữ nguyên bản Mac, báo lỗi (Claude báo David).
setopt nullglob
source ${0:A:h}/storage-location.sh   # $VIDEOS, find_episode, drive_path
EPISODE_DIR=$(find_episode "$1") || { echo "✗ không thấy tập $1 trong $VIDEOS (trùng tên thì ghi đường dẫn đầy đủ)"; exit 1; }
[[ $EPISODE_DIR == $VIDEOS/*/<->-<->-<->-* || $EPISODE_DIR == $VIDEOS/vlog/* ]] && [[ ${EPISODE_DIR:t} != source ]] || { echo "✗ chỉ nhận thư mục tập $VIDEOS/<mã video gốc>/<ngày>-<tên> hoặc $VIDEOS/vlog/<tên>"; exit 1; }
SOURCE_DIR=${EPISODE_DIR:h}/source   # video gốc của cả thư mục video gốc (vlog không có)
source ${0:A:h}/drive-shared.sh || exit 1   # $DRIVE_DIR, check_uploaded, free_local_copy (Mac và Windows/WSL2)
if ! find_drive; then
  { [[ $OSTYPE != darwin* ]] && find_drive_windows; } || { echo "✗ Không thấy Google Drive: $DRIVE_INSTRUCTIONS"; exit 1; }
  DRIVE_SUBPATH=$(drive_path "$EPISODE_DIR")
  [ -d "$SOURCE_DIR" ] && { drive_upload "$SOURCE_DIR" "$(drive_path "$SOURCE_DIR")" /XF .DS_Store || exit 1; }
  drive_upload "$EPISODE_DIR" "$DRIVE_SUBPATH" /XD node_modules .remotion .cache /XF .DS_Store || exit 1
  echo "✓ dự án đã đưa lên Drive $DRIVE_SUBPATH ($CLOUD_CHECK_NOTE); giữ nguyên bản trên máy"; exit 0
fi
DRIVE_SUBPATH=$(drive_path "$EPISODE_DIR"); DRIVE_PARENT="$DRIVE_DIR/${DRIVE_SUBPATH:h}"
RSYNC_EXCLUDES=(--exclude node_modules --exclude .remotion --exclude .cache --exclude .DS_Store)
mkdir -p "$DRIVE_PARENT"; echo "$(date +%T) tải ${EPISODE_DIR:t} → $DRIVE_SUBPATH"
if [ -d "$SOURCE_DIR" ]; then   # video gốc lên videos/<mã video gốc>/source/ (đã có y hệt thì rsync bỏ qua)
  rsync -a --exclude .DS_Store "$SOURCE_DIR" "$DRIVE_PARENT/" || { echo "✗ lỗi chép video gốc, giữ bản Mac"; exit 1; }
fi
rsync -a $RSYNC_EXCLUDES "$EPISODE_DIR" "$DRIVE_PARENT/" || { echo "✗ lỗi chép, giữ bản Mac"; exit 1; }
for i in {1..960}; do upload_status=$(check_uploaded "$DRIVE_PARENT"); [[ $upload_status == *"pending=0 "* ]] && break; sleep 15; done
[[ $upload_status == *"pending=0 "* ]] || { echo "✗ quá 4 giờ chưa lên mây hết ($upload_status), giữ bản Mac"; exit 1; }
differences=$( { rsync -a --dry-run -i $RSYNC_EXCLUDES "$EPISODE_DIR" "$DRIVE_PARENT/"; [ -d "$SOURCE_DIR" ] && rsync -a --dry-run -i --exclude .DS_Store "$SOURCE_DIR" "$DRIVE_PARENT/"; } | grep -v '^\.d' | head -3)
[ -n "$differences" ] && { echo "✗ không khớp, giữ bản Mac: $differences"; exit 1; }
[ $DRIVE_CHECKABLE = 1 ] || { echo "✓ đã chép lên thư mục Drive và khớp từng file. Máy này không hỏi được Drive đã tải lên mây chưa → GIỮ bản trên máy; khi biểu tượng Google Drive báo xong, xoá tay: rm -rf \"$EPISODE_DIR\""; exit 0; }
free_local_copy "$DRIVE_PARENT" >/dev/null
for entry in "$EPISODE_DIR"/*(ND); do [ "${entry:t}" = ready-to-post ] || rm -rf "$entry"; done   # bản cuối chưa đăng ở lại tới khi ready-to-post.sh done
rmdir "$EPISODE_DIR" 2>/dev/null
remaining_episodes=( "${EPISODE_DIR:h}"/<->-<->-<->-*(N/) )
(( ${#remaining_episodes} == 0 )) && [ -d "$SOURCE_DIR" ] && rm -rf "$SOURCE_DIR" && rmdir "${EPISODE_DIR:h}" 2>/dev/null
echo "✓ đã lên Drive $DRIVE_SUBPATH ($upload_status), đã xoá dự án trên Mac$([ -d "$EPISODE_DIR/ready-to-post" ] && echo " (giữ ready-to-post/ chờ đăng)"). Ghi loại tập vào projects/drive-storage.md"
