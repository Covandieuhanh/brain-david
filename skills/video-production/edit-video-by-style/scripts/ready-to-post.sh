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
V=$1 TAP=${2:t}
[ -n "$V" ] && [ -n "$TAP" ] || { echo "cách dùng: ready-to-post.sh get|send|session|done <tập>"; exit 2; }
BO_NAO=${0:A:h}/../../../..
source ${0:A:h}/drive-shared.sh || exit 1   # $G, da_len (Mac và Windows/WSL2)
# Máy Windows chép qua ổ Google Drive từ phía Windows; Drive chưa chạy thì vẫn làm đủ bản trên máy và báo chưa lên
KHONG_DRIVE=0 QUA_WIN=0
if ! tim_drive; then
  [[ $OSTYPE == darwin* ]] && { echo "✗ Không thấy Google Drive: $DRIVE_HUONG_DAN"; exit 1; }
  G=/khong-co-drive
  if tim_drive_windows; then QUA_WIN=1; else KHONG_DRIVE=1; fi
  [ $V = get ] && [ $QUA_WIN = 0 ] && { echo "✗ get cần Drive: $DRIVE_HUONG_DAN"; exit 1; }
fi
# đường dẫn để David mở bằng Windows Explorer
o_dau() { command -v wslpath >/dev/null && wslpath -w "$(realpath "$1")" || echo "$1"; }
source ${0:A:h}/storage-location.sh   # $VIDEOS, tim_tap, duong_drive (gom theo video gốc)
if ! B=$(tim_tap "$2"); then
  if [[ ${2:A} == $VIDEOS/* ]]; then B=${2:A}   # get với đường dẫn đầy đủ của tập đã dọn khỏi máy
  else
    kq=( "$G"/videos/*/<->-<->-<->-${TAP#episode-}(N/) "$G"/videos/vlog/${TAP}(N/) )   # get: tập chỉ còn trên Drive (máy Windows: ghi đường dẫn đầy đủ)
    [ $V = get ] && (( ${#kq} == 1 )) && B=$VIDEOS/${kq[1]#$G/videos/} || { echo "✗ không thấy tập \"$TAP\" trong $VIDEOS (trùng tên thì ghi đường dẫn đầy đủ)"; exit 1; }
  fi
fi
TAP=${B:t} DD=$(duong_drive "$B")/ready-to-post
TP="$G/$DD" CD="$B/ready-to-post"
EX=(--exclude .DS_Store --exclude posted.txt)
[[ $OSTYPE == darwin* ]] || EX+=(--no-perms --modify-window=2)   # ổ Drive trên Windows không giữ quyền tệp Linux, giờ chỉ tới giây
khop() { [ -z "$(rsync -a --dry-run -i $EX "$1/" "$2/" | grep -v '^\.d')" ]; }   # mọi file nguồn đã có y hệt ở đích
cho_len() { for i in {1..480}; do o=$(da_len "$1"); [[ $o == *"chua_len=0 "* ]] && return 0; sleep 15; done; echo "✗ quá 2 giờ chưa lên mây ($o)"; return 1; }
# Bản xem nhẹ cho điện thoại (< 30 MB với video 10 phút): 854 px, 250 kbit/s; làm cho mỗi bản dài chưa có
xem_nhe() { local v x; for v in "$1"/long-version/*.mp4; do x="$1/preview-${v:t:r}.mp4"; [ "$x" -nt "$v" ] && continue
  ffmpeg -v error -y -i "$v" -vf scale=854:-2 -c:v libx264 -preset veryfast -b:v 250k -maxrate 300k -bufsize 600k \
    -c:a aac -b:a 64k -movflags +faststart "$x" || { echo "✗ không làm được bản xem nhẹ ${x:t}"; return 1; }
  # ffmpeg có lúc báo lỗi đọc (thiếu bộ nhớ trên ổ Windows gắn vào WSL) mà vẫn thoát 0 → bản nhẹ bị cụt; so thời lượng, lệch quá 1 giây thì xoá và báo
  local a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v") b=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$x")
  (( ${a:-0} - ${b:-0} < 1 && ${b:-0} - ${a:-0} < 1 )) || { rm -f "$x"; echo "✗ bản xem nhẹ ${x:t} cụt (${b%.*}s / ${a%.*}s): chạy lại, hoặc làm bằng ffmpeg trên Windows"; return 1; }; done; }
LEN="đã lên mây"; [ $DRIVE_KIEM_DUOC = 1 ] || LEN="đã vào ổ Drive (lên mây: xem biểu tượng Google Drive trên Windows)"
gui_drive() { [ $KHONG_DRIVE = 1 ] && return 0
  [ $QUA_WIN = 1 ] && { tai_len "$CD" "$DD" /XF .DS_Store posted.txt || exit 1; return 0; }
  mkdir -p "$TP"; rsync -a $EX "$CD/" "$TP/" || exit 1; cho_len "$TP" || exit 1
  khop "$CD" "$TP" || { echo "✗ Drive chưa khớp bản trên máy"; exit 1; }; }
ten_anh() {   # HAI LỚP NGÔN NGỮ (quy trình đặt tên và đổi tên, mã A11): tên tệp giao lên Drive là tiếng Anh đủ chữ; tên riêng (địa danh, người) thì chạy lại với ALLOW_PROPER_NAMES=1
  [ "${ALLOW_PROPER_NAMES:-}" = 1 ] && return 0
  python3 -I "$BO_NAO/automation/rename/find-old-names.py" "$1" >/dev/null && return 0
  python3 -I "$BO_NAO/automation/rename/find-old-names.py" "$1" | sed 's/^/  /'
  echo "✗ còn tên tiếng Việt: đổi sang tiếng Anh đủ chữ (automation/rename/README.md) rồi gửi lại; nếu chỉ là tên riêng thì thêm ALLOW_PROPER_NAMES=1"
  return 1
}
case $V in
  get)
    [ $QUA_WIN = 1 ] && { tai_ve "$DD" "$CD" /XF posted.txt || { echo "✗ chép về chưa khớp"; exit 1; }; echo "✓ $TAP: bản cuối đã ở $CD"; exit 0; }
    [ -d "$TP" ] || { echo "✗ không có $TP"; exit 1; }
    mkdir -p "$CD"; rsync -a $EX "$TP/" "$CD/" && khop "$TP" "$CD" || { echo "✗ chép về chưa khớp"; exit 1; }
    echo "✓ $TAP: bản cuối đã ở $CD ($(du -sh "$CD" | cut -f1))";;
  send)
    [ -d "$CD" ] || { echo "✗ không có $CD"; exit 1; }
    # CỔNG GIAO (quy trình phiếu việc, mã A10): mọi video trong nơi giao phải là đầu ra của một phiếu việc đã đạt (đủ bước, đúng file đã kiểm)
    python3 -I "$BO_NAO/automation/work-ticket/work-ticket.py" delivery-check "$CD" || exit 1
    ten_anh "$CD" || exit 1
    xem_nhe "$CD" || exit 1
    gui_drive
    [ $QUA_WIN = 1 ] && { echo "✓ $TAP: đã đưa lên Drive $DD ($LUU_Y_MAY)"; exit 0; }
    [ $KHONG_DRIVE = 1 ] && { print -r -- "✓ $TAP: bản cuối ở $(o_dau "$CD") — CHƯA lên Drive (Google Drive chưa chạy)"; exit 0; }
    echo "✓ $TAP: bản trên Drive ($DD) khớp bản trên máy ($(ls -R "$CD" | grep -c '\.') tệp), $LEN";;
  session)
    for f in read-first.md direction-split.md; do [ -f $B/$f ] || { echo "✗ thiếu $B/$f (viết theo edit-video-by-style/references/split-by-direction.md mục Giao)"; exit 1; }; done
    mkdir -p "$CD"; cp $B/read-first.md $CD/; cp $B/direction-split.md $CD/direction-split-3-directions.md
    for l in $B/checks/skill-errors.md $B/2-full-version/checks/skill-errors.md; do [ -f $l ] && { cp $l $CD/; break; }; done   # lỗi kỹ năng ở checks/ của buổi hoặc của bản đầy đủ
    for n in $BO_NAO/projects/content-log/direction-*.md; do cp $n $CD/work-log-${n:t}; done
    PD=$B/2-full-version/motion/src/captions.js SRT=$B/2-full-version/checks/cleanup/transcript.srt
    if [ -f $PD ]; then   # bản lời đã sửa (phụ đề cả buổi) → văn bản có mốc giờ
      node --no-warnings -e 'import(process.argv[1]).then(m=>{const f=s=>[s/3600,s%3600/60,s%60].map(x=>String(Math.floor(x)).padStart(2,"0")).join(":");
        require("fs").writeFileSync(process.argv[2],"# Bản chép lời cả buổi (nội bộ, không đăng)\n\n"+m.default.map(c=>`[${f(c.start)}] ${c.text.replace(/\n/g," ")}`).join("\n")+"\n")})' $PD $CD/session-transcript.txt || exit 1
    elif [ -f $SRT ]; then cp $SRT $CD/session-transcript.srt; fi
    ten_anh "$CD" || exit 1
    gui_drive
    [ $QUA_WIN = 1 ] && { echo "✓ $TAP: kết quả chung của buổi đã đưa lên Drive $DD ($LUU_Y_MAY)"; exit 0; }
    [ $KHONG_DRIVE = 1 ] && { print -r -- "✓ $TAP: kết quả chung ở $(o_dau "$CD") — CHƯA lên Drive (Google Drive chưa chạy)"; exit 0; }
    echo "✓ $TAP: kết quả chung của buổi trên Drive khớp bản trên máy ($(ls "$CD" | wc -l | tr -d ' ') tệp), $LEN";;
  done)
    [ -d "$CD" ] || { echo "✓ $TAP: Mac không còn bản chờ đăng"; exit 0; }
    [ $QUA_WIN = 1 ] && { date "+đã đăng %d/%m/%Y %H:%M" > "$CD/posted.txt"; tai_len "$CD" "$DD" /XF .DS_Store || exit 1; print -r -- "✓ $TAP: đã ghi đã đăng trên Drive; vẫn giữ bản ở $(o_dau "$CD")"; exit 0; }
    [ $KHONG_DRIVE = 1 ] && { date "+đã đăng %d/%m/%Y %H:%M" > "$CD/posted.txt"; print -r -- "✓ $TAP: đã ghi posted.txt, giữ bản ở $(o_dau "$CD") (Google Drive chưa chạy nên chưa ghi lên Drive)"; exit 0; }
    # có file mới chưa lên Drive thì file đó cũng phải qua cổng giao (quy trình phiếu việc, mã A10); bản đã giao từ trước thì không kiểm lại
    khop "$CD" "$TP" || python3 -I "$BO_NAO/automation/work-ticket/work-ticket.py" delivery-check "$CD" || exit 1
    rsync -a $EX "$CD/" "$TP/" || exit 1; cho_len "$TP" || exit 1   # thiếu gì trên Drive thì bổ sung trước
    khop "$CD" "$TP" || { echo "✗ Drive chưa khớp, giữ bản Mac"; exit 1; }
    date "+đã đăng %d/%m/%Y %H:%M" > "$TP/posted.txt"
    [ $DRIVE_KIEM_DUOC = 1 ] || { echo "✓ $TAP: đã ghi posted.txt. Máy này không hỏi được Drive → giữ bản trên máy; Drive báo xong thì xoá tay: rm -rf \"$CD\""; exit 0; }
    rm -rf "${CD:?}"
    echo "✓ $TAP: đã đăng, bản cuối vẫn ở Drive $DD, đã xoá trên Mac";;
  *) echo "cách dùng: ready-to-post.sh get|send|session|done <tập>"; exit 2;;
esac
