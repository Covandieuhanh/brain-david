#!/bin/zsh
# BẢN CUỐI CHỜ ĐĂNG TRÊN MAC (David 20/11/2026: "những kết quả cuối cùng mà tôi chưa đăng thì vẫn cần phải có trong mac để có khi đăng";
# "tôi chỉ quan tâm đến các kết quả cuối thôi"). Mac giữ đúng bản cuối chưa đăng ở <tập>/ready-to-post/ (long-version/, highlight/,
# bài đăng, ảnh bìa); <tập> = ~/Movies/videos/<mã video gốc>/<ngày>-<tên> (storage-location.sh, gom theo video gốc). Drive giữ y hệt ở
# videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/. Bản gốc + dự án dựng chỉ ở Drive (save-to-drive.sh).
# ĐỦ HẾT LÊN DRIVE (David 25/11/2026: "khi quy trình đã làm ra sản phẩm gì thì đều tải lên drive đầy đủ hết"): mỗi tập có cả bản xem
# nhẹ (gui tự làm), và tập của cả buổi (tập phân hướng) có kết quả chung (lệnh session): hướng nào ra gì, phân hướng, lời, nhật ký.
# <tập> là tên tập (không cần ngày, ví dụ fresh) hoặc đường dẫn thư mục tập.
#   zsh ready-to-post.sh get <tập>    chép Drive videos/…/<tập>/ready-to-post/ về máy, so khớp từng file
#   zsh ready-to-post.sh send <tập>    làm bản xem nhẹ nếu chưa có, chép <tập>/ready-to-post/ lên Drive, chờ lên mây, so khớp
#   zsh ready-to-post.sh session <tập>  gom <tập>/ (read-first.md, direction-split.md, lời, lỗi kỹ năng) + nhật ký 3 hướng
#                                → <tập>/ready-to-post/ → Drive, so khớp
#   zsh ready-to-post.sh done <tập>   ĐĂNG XONG: kiểm bản trên Drive có đủ và đã lên mây, ghi posted.txt trên Drive, rồi mới xoá bản Mac
# Không khớp / chưa lên mây → giữ bản Mac, báo lỗi.
setopt nullglob
ACTION=$1 EPISODE_NAME=${2:t}
[ -n "$ACTION" ] && [ -n "$EPISODE_NAME" ] || { echo "cách dùng: ready-to-post.sh get|send|session|done <tập>"; exit 2; }
BRAIN_DIR=${0:A:h}/../../../..
source ${0:A:h}/drive-shared.sh || exit 1   # $DRIVE_DIR, check_uploaded (Mac và Windows/WSL2)
# Máy Windows chép qua ổ Google Drive từ phía Windows; Drive chưa chạy thì vẫn làm đủ bản trên máy và báo chưa lên
NO_DRIVE=0 VIA_WINDOWS=0
if ! find_drive; then
  [[ $OSTYPE == darwin* ]] && { echo "✗ Không thấy Google Drive: $DRIVE_INSTRUCTIONS"; exit 1; }
  DRIVE_DIR=/no-drive
  if find_drive_windows; then VIA_WINDOWS=1; else NO_DRIVE=1; fi
  [ $ACTION = get ] && [ $VIA_WINDOWS = 0 ] && { echo "✗ get cần Drive: $DRIVE_INSTRUCTIONS"; exit 1; }
fi
# đường dẫn để David mở bằng Windows Explorer
explorer_path() { command -v wslpath >/dev/null && wslpath -w "$(realpath "$1")" || echo "$1"; }
source ${0:A:h}/storage-location.sh   # $VIDEOS, find_episode, drive_path (gom theo video gốc)
if ! EPISODE_DIR=$(find_episode "$2"); then
  if [[ ${2:A} == $VIDEOS/* ]]; then EPISODE_DIR=${2:A}   # get với đường dẫn đầy đủ của tập đã dọn khỏi máy
  else
    drive_matches=( "$DRIVE_DIR"/videos/*/<->-<->-<->-${EPISODE_NAME#episode-}(N/) "$DRIVE_DIR"/videos/vlog/${EPISODE_NAME}(N/) )   # get: tập chỉ còn trên Drive (máy Windows: ghi đường dẫn đầy đủ)
    [ $ACTION = get ] && (( ${#drive_matches} == 1 )) && EPISODE_DIR=$VIDEOS/${drive_matches[1]#$DRIVE_DIR/videos/} || { echo "✗ không thấy tập \"$EPISODE_NAME\" trong $VIDEOS (trùng tên thì ghi đường dẫn đầy đủ)"; exit 1; }
  fi
fi
EPISODE_NAME=${EPISODE_DIR:t} DRIVE_SUBPATH=$(drive_path "$EPISODE_DIR")/ready-to-post
DRIVE_TARGET="$DRIVE_DIR/$DRIVE_SUBPATH" LOCAL_DIR="$EPISODE_DIR/ready-to-post"
RSYNC_EXCLUDES=(--exclude .DS_Store --exclude posted.txt)
[[ $OSTYPE == darwin* ]] || RSYNC_EXCLUDES+=(--no-perms --modify-window=2)   # ổ Drive trên Windows không giữ quyền tệp Linux, giờ chỉ tới giây
copies_match() { [ -z "$(rsync -a --dry-run -i $RSYNC_EXCLUDES "$1/" "$2/" | grep -v '^\.d')" ]; }   # mọi file nguồn đã có y hệt ở đích
wait_for_cloud() { for i in {1..480}; do upload_status=$(check_uploaded "$1"); [[ $upload_status == *"pending=0 "* ]] && return 0; sleep 15; done; echo "✗ quá 2 giờ chưa lên mây ($upload_status)"; return 1; }
# Bản xem nhẹ cho điện thoại (< 30 MB với video 10 phút): 854 px, 250 kbit/s; làm cho mỗi bản dài chưa có
make_previews() { local long_video preview_video; for long_video in "$1"/long-version/*.mp4; do preview_video="$1/preview-${long_video:t:r}.mp4"; [ "$preview_video" -nt "$long_video" ] && continue
  ffmpeg -v error -y -i "$long_video" -vf scale=854:-2 -c:v libx264 -preset veryfast -b:v 250k -maxrate 300k -bufsize 600k \
    -c:a aac -b:a 64k -movflags +faststart "$preview_video" || { echo "✗ không làm được bản xem nhẹ ${preview_video:t}"; return 1; }
  # ffmpeg có lúc báo lỗi đọc (thiếu bộ nhớ trên ổ Windows gắn vào WSL) mà vẫn thoát 0 → bản nhẹ bị cụt; so thời lượng, lệch quá 1 giây thì xoá và báo
  local long_duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$long_video") preview_duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$preview_video")
  (( ${long_duration:-0} - ${preview_duration:-0} < 1 && ${preview_duration:-0} - ${long_duration:-0} < 1 )) || { rm -f "$preview_video"; echo "✗ bản xem nhẹ ${preview_video:t} cụt (${preview_duration%.*}s / ${long_duration%.*}s): chạy lại, hoặc làm bằng ffmpeg trên Windows"; return 1; }; done; }
UPLOAD_NOTE="đã lên mây"; [ $DRIVE_CHECKABLE = 1 ] || UPLOAD_NOTE="đã vào ổ Drive (lên mây: xem biểu tượng Google Drive trên Windows)"
send_to_drive() { [ $NO_DRIVE = 1 ] && return 0
  [ $VIA_WINDOWS = 1 ] && { drive_upload "$LOCAL_DIR" "$DRIVE_SUBPATH" /XF .DS_Store posted.txt || exit 1; return 0; }
  mkdir -p "$DRIVE_TARGET"; rsync -a $RSYNC_EXCLUDES "$LOCAL_DIR/" "$DRIVE_TARGET/" || exit 1; wait_for_cloud "$DRIVE_TARGET" || exit 1
  copies_match "$LOCAL_DIR" "$DRIVE_TARGET" || { echo "✗ Drive chưa khớp bản trên máy"; exit 1; }; }
check_english_names() {   # HAI LỚP NGÔN NGỮ (quy trình đặt tên và đổi tên, mã A11): tên tệp giao lên Drive là tiếng Anh đủ chữ; tên riêng (địa danh, người) thì chạy lại với ALLOW_PROPER_NAMES=1
  [ "${ALLOW_PROPER_NAMES:-}" = 1 ] && return 0
  python3 -I "$BRAIN_DIR/automation/rename/find-old-names.py" "$1" >/dev/null && return 0
  python3 -I "$BRAIN_DIR/automation/rename/find-old-names.py" "$1" | sed 's/^/  /'
  echo "✗ còn tên tiếng Việt: đổi sang tiếng Anh đủ chữ (automation/rename/README.md) rồi gửi lại; nếu chỉ là tên riêng thì thêm ALLOW_PROPER_NAMES=1"
  return 1
}
case $ACTION in
  get)
    [ $VIA_WINDOWS = 1 ] && { drive_download "$DRIVE_SUBPATH" "$LOCAL_DIR" /XF posted.txt || { echo "✗ chép về chưa khớp"; exit 1; }; echo "✓ $EPISODE_NAME: bản cuối đã ở $LOCAL_DIR"; exit 0; }
    [ -d "$DRIVE_TARGET" ] || { echo "✗ không có $DRIVE_TARGET"; exit 1; }
    mkdir -p "$LOCAL_DIR"; rsync -a $RSYNC_EXCLUDES "$DRIVE_TARGET/" "$LOCAL_DIR/" && copies_match "$DRIVE_TARGET" "$LOCAL_DIR" || { echo "✗ chép về chưa khớp"; exit 1; }
    echo "✓ $EPISODE_NAME: bản cuối đã ở $LOCAL_DIR ($(du -sh "$LOCAL_DIR" | cut -f1))";;
  send)
    [ -d "$LOCAL_DIR" ] || { echo "✗ không có $LOCAL_DIR"; exit 1; }
    # CỔNG GIAO (quy trình phiếu việc, mã A10): mọi video trong nơi giao phải là đầu ra của một phiếu việc đã đạt (đủ bước, đúng file đã kiểm)
    python3 -I "$BRAIN_DIR/automation/work-ticket/work-ticket.py" delivery-check "$LOCAL_DIR" || exit 1
    check_english_names "$LOCAL_DIR" || exit 1
    make_previews "$LOCAL_DIR" || exit 1
    send_to_drive
    [ $VIA_WINDOWS = 1 ] && { echo "✓ $EPISODE_NAME: đã đưa lên Drive $DRIVE_SUBPATH ($CLOUD_CHECK_NOTE)"; exit 0; }
    [ $NO_DRIVE = 1 ] && { print -r -- "✓ $EPISODE_NAME: bản cuối ở $(explorer_path "$LOCAL_DIR") — CHƯA lên Drive (Google Drive chưa chạy)"; exit 0; }
    echo "✓ $EPISODE_NAME: bản trên Drive ($DRIVE_SUBPATH) khớp bản trên máy ($(ls -R "$LOCAL_DIR" | grep -c '\.') tệp), $UPLOAD_NOTE";;
  session)
    for required_file in read-first.md direction-split.md; do [ -f $EPISODE_DIR/$required_file ] || { echo "✗ thiếu $EPISODE_DIR/$required_file (viết theo edit-video-by-style/references/split-by-direction.md mục Giao)"; exit 1; }; done
    mkdir -p "$LOCAL_DIR"; cp $EPISODE_DIR/read-first.md $LOCAL_DIR/; cp $EPISODE_DIR/direction-split.md $LOCAL_DIR/direction-split-3-directions.md
    for error_log in $EPISODE_DIR/checks/skill-errors.md $EPISODE_DIR/2-full-version/checks/skill-errors.md; do [ -f $error_log ] && { cp $error_log $LOCAL_DIR/; break; }; done   # lỗi kỹ năng ở checks/ của buổi hoặc của bản đầy đủ
    for work_log in $BRAIN_DIR/projects/content-log/direction-*.md; do cp $work_log $LOCAL_DIR/work-log-${work_log:t}; done
    CAPTIONS_FILE=$EPISODE_DIR/2-full-version/motion/src/captions.js TRANSCRIPT_SRT=$EPISODE_DIR/2-full-version/checks/cleanup/transcript.srt
    if [ -f $CAPTIONS_FILE ]; then   # bản lời đã sửa (phụ đề cả buổi) → văn bản có mốc giờ
      node --no-warnings -e 'import(process.argv[1]).then(captionsModule=>{const clock=seconds=>[seconds/3600,seconds%3600/60,seconds%60].map(part=>String(Math.floor(part)).padStart(2,"0")).join(":");
        require("fs").writeFileSync(process.argv[2],"# Bản chép lời cả buổi (nội bộ, không đăng)\n\n"+captionsModule.default.map(caption=>`[${clock(caption.start)}] ${caption.text.replace(/\n/g," ")}`).join("\n")+"\n")})' $CAPTIONS_FILE $LOCAL_DIR/session-transcript.txt || exit 1
    elif [ -f $TRANSCRIPT_SRT ]; then cp $TRANSCRIPT_SRT $LOCAL_DIR/session-transcript.srt; fi
    check_english_names "$LOCAL_DIR" || exit 1
    send_to_drive
    [ $VIA_WINDOWS = 1 ] && { echo "✓ $EPISODE_NAME: kết quả chung của buổi đã đưa lên Drive $DRIVE_SUBPATH ($CLOUD_CHECK_NOTE)"; exit 0; }
    [ $NO_DRIVE = 1 ] && { print -r -- "✓ $EPISODE_NAME: kết quả chung ở $(explorer_path "$LOCAL_DIR") — CHƯA lên Drive (Google Drive chưa chạy)"; exit 0; }
    echo "✓ $EPISODE_NAME: kết quả chung của buổi trên Drive khớp bản trên máy ($(ls "$LOCAL_DIR" | wc -l | tr -d ' ') tệp), $UPLOAD_NOTE";;
  done)
    [ -d "$LOCAL_DIR" ] || { echo "✓ $EPISODE_NAME: Mac không còn bản chờ đăng"; exit 0; }
    [ $VIA_WINDOWS = 1 ] && { date "+đã đăng %d/%m/%Y %H:%M" > "$LOCAL_DIR/posted.txt"; drive_upload "$LOCAL_DIR" "$DRIVE_SUBPATH" /XF .DS_Store || exit 1; print -r -- "✓ $EPISODE_NAME: đã ghi đã đăng trên Drive; vẫn giữ bản ở $(explorer_path "$LOCAL_DIR")"; exit 0; }
    [ $NO_DRIVE = 1 ] && { date "+đã đăng %d/%m/%Y %H:%M" > "$LOCAL_DIR/posted.txt"; print -r -- "✓ $EPISODE_NAME: đã ghi posted.txt, giữ bản ở $(explorer_path "$LOCAL_DIR") (Google Drive chưa chạy nên chưa ghi lên Drive)"; exit 0; }
    # có file mới chưa lên Drive thì file đó cũng phải qua cổng giao (quy trình phiếu việc, mã A10); bản đã giao từ trước thì không kiểm lại
    copies_match "$LOCAL_DIR" "$DRIVE_TARGET" || python3 -I "$BRAIN_DIR/automation/work-ticket/work-ticket.py" delivery-check "$LOCAL_DIR" || exit 1
    rsync -a $RSYNC_EXCLUDES "$LOCAL_DIR/" "$DRIVE_TARGET/" || exit 1; wait_for_cloud "$DRIVE_TARGET" || exit 1   # thiếu gì trên Drive thì bổ sung trước
    copies_match "$LOCAL_DIR" "$DRIVE_TARGET" || { echo "✗ Drive chưa khớp, giữ bản Mac"; exit 1; }
    date "+đã đăng %d/%m/%Y %H:%M" > "$DRIVE_TARGET/posted.txt"
    [ $DRIVE_CHECKABLE = 1 ] || { echo "✓ $EPISODE_NAME: đã ghi posted.txt. Máy này không hỏi được Drive → giữ bản trên máy; Drive báo xong thì xoá tay: rm -rf \"$LOCAL_DIR\""; exit 0; }
    rm -rf "${LOCAL_DIR:?}"
    echo "✓ $EPISODE_NAME: đã đăng, bản cuối vẫn ở Drive $DRIVE_SUBPATH, đã xoá trên Mac";;
  *) echo "cách dùng: ready-to-post.sh get|send|session|done <tập>"; exit 2;;
esac
