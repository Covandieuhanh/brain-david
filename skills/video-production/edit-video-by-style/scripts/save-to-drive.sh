#!/bin/zsh
# Đưa một tập đã dọn lên Drive rồi xoá trên Mac (luật: ghi nhớ video-transfer-via-drive — Mac chỉ giữ việc đang làm).
#   zsh save-to-drive.sh <tập>      (tên tập hoặc ~/Movies/videos/<mã video gốc>/<ngày>-<tên>, hoặc ~/Movies/videos/vlog/<tên>; chạy nền vì chờ Drive tải lên)
# Chép vào Drive videos/<mã video gốc>/<ngày>-<tên> (cùng đường dẫn với máy, gom theo video gốc), cùng thư mục source/ của video gốc,
# bỏ node_modules/.remotion/.cache/.DS_Store, chờ mọi file lên mây xong, so khớp từng file, giải phóng bản cache Drive, rồi mới xoá dự án trên Mac.
# Bản cuối chưa đăng (<tập>/ready-to-post/) vẫn giữ trên Mac tới khi chạy ready-to-post.sh done (đã lên Drive cùng lúc).
# Video gốc trên máy chỉ xoá khi thư mục video gốc không còn tập nào khác đang làm.
# Không khớp / quá giờ → giữ nguyên bản Mac, báo lỗi (Claude báo David).
setopt nullglob
source ${0:A:h}/storage-location.sh   # $VIDEOS, tim_tap, duong_drive
T=$(tim_tap "$1") || { echo "✗ không thấy tập $1 trong $VIDEOS (trùng tên thì ghi đường dẫn đầy đủ)"; exit 1; }
[[ $T == $VIDEOS/*/<->-<->-<->-* || $T == $VIDEOS/vlog/* ]] && [[ ${T:t} != source ]] || { echo "✗ chỉ nhận thư mục tập $VIDEOS/<mã video gốc>/<ngày>-<tên> hoặc $VIDEOS/vlog/<tên>"; exit 1; }
GOC=${T:h}/source   # video gốc của cả thư mục video gốc (vlog không có)
source ${0:A:h}/drive-shared.sh || exit 1   # $G, da_len, giai_phong (Mac và Windows/WSL2)
if ! tim_drive; then
  { [[ $OSTYPE != darwin* ]] && tim_drive_windows; } || { echo "✗ Không thấy Google Drive: $DRIVE_HUONG_DAN"; exit 1; }
  REL=$(duong_drive "$T")
  [ -d "$GOC" ] && { tai_len "$GOC" "$(duong_drive "$GOC")" /XF .DS_Store || exit 1; }
  tai_len "$T" "$REL" /XD node_modules .remotion .cache /XF .DS_Store || exit 1
  echo "✓ dự án đã đưa lên Drive $REL ($LUU_Y_MAY); giữ nguyên bản trên máy"; exit 0
fi
REL=$(duong_drive "$T"); DST="$G/${REL:h}"
EX=(--exclude node_modules --exclude .remotion --exclude .cache --exclude .DS_Store)
mkdir -p "$DST"; echo "$(date +%T) tải ${T:t} → $REL"
if [ -d "$GOC" ]; then   # video gốc lên videos/<mã video gốc>/source/ (đã có y hệt thì rsync bỏ qua)
  rsync -a --exclude .DS_Store "$GOC" "$DST/" || { echo "✗ lỗi chép video gốc, giữ bản Mac"; exit 1; }
fi
rsync -a $EX "$T" "$DST/" || { echo "✗ lỗi chép, giữ bản Mac"; exit 1; }
for i in {1..960}; do o=$(da_len "$DST"); [[ $o == *"chua_len=0 "* ]] && break; sleep 15; done
[[ $o == *"chua_len=0 "* ]] || { echo "✗ quá 4 giờ chưa lên mây hết ($o), giữ bản Mac"; exit 1; }
d=$( { rsync -a --dry-run -i $EX "$T" "$DST/"; [ -d "$GOC" ] && rsync -a --dry-run -i --exclude .DS_Store "$GOC" "$DST/"; } | grep -v '^\.d' | head -3)
[ -n "$d" ] && { echo "✗ không khớp, giữ bản Mac: $d"; exit 1; }
[ $DRIVE_KIEM_DUOC = 1 ] || { echo "✓ đã chép lên thư mục Drive và khớp từng file. Máy này không hỏi được Drive đã tải lên mây chưa → GIỮ bản trên máy; khi biểu tượng Google Drive báo xong, xoá tay: rm -rf \"$T\""; exit 0; }
giai_phong "$DST" >/dev/null
for x in "$T"/*(ND); do [ "${x:t}" = ready-to-post ] || rm -rf "$x"; done   # bản cuối chưa đăng ở lại tới khi ready-to-post.sh done
rmdir "$T" 2>/dev/null
con=( "${T:h}"/<->-<->-<->-*(N/) )
(( ${#con} == 0 )) && [ -d "$GOC" ] && rm -rf "$GOC" && rmdir "${T:h}" 2>/dev/null
echo "✓ đã lên Drive $REL ($o), đã xoá dự án trên Mac$([ -d "$T/ready-to-post" ] && echo " (giữ ready-to-post/ chờ đăng)"). Ghi loại tập vào projects/drive-storage.md"
