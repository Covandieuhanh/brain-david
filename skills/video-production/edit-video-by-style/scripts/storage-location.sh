#!/bin/zsh
# (tệp này được nạp bằng lệnh source trong các script zsh, không chạy riêng)
# CHỖ LƯU THEO VIDEO GỐC (David xác nhận hai lần ngày 29/11/2026: "ok làm và sửa quy trình gom video theo gốc nhé").
# Mọi kết quả từ cùng một video gốc nằm chung trong videos/<mã video gốc>/, giống hệt trên máy và trên Drive:
#   ~/Movies/videos/<mã video gốc>/source/                              video gốc (liên kết cứng hoặc bản chép)
#   ~/Movies/videos/<mã video gốc>/<ngày dựng>-<tên lần dựng>/          một lần dựng ("tập"):
#       2-full-version/        dự án bản dài (podcast, video tự quay)
#       3-highlights/          kế hoạch cắt + clip-<id>/ (mỗi clip một dự án)
#       ready-to-post/         bản cuối để đăng: long-version/, highlight/, bài đăng, ảnh bìa
#   ~/Movies/videos/vlog/<tên>/                                          vlog ghép nhiều video gốc (tên ngắn bắt đầu bằng vlog-)
# Trên Drive: cùng đường dẫn, bắt đầu từ thư mục videos/ của "Drive của tôi".
# Mã video gốc: tên máy quay chữ thường kèm ngày quay (dji-0056-2511). Không đọc được tên máy quay thì dùng tên tệp gốc viết gọn;
# đặt MA_GOC=<mã> để chỉ định tay. Video ghép từ nhiều video gốc: thư mục theo tên sản phẩm, danh sách video gốc ghi ở sources.md.
# Dùng: source storage-location.sh; P=$(noi_luu <tên-ngắn> [video gốc])
#   tên "highlight-<tên>-<id>" = clip của tập <tên>; "vlog-<tên>" = vlog; tên khác = bản dài của tập <tên>.
VIDEOS=${${VIDEOS_GOC:-$HOME/Movies/videos}:A}   # đường dẫn thật (bỏ lối tắt) để so khớp với đường dẫn người dùng đưa vào

ma_video_goc() {   # ma_video_goc <tệp video gốc> → mã thư mục video gốc
  [ -n "${MA_GOC:-}" ] && { print -r -- "$MA_GOC"; return 0; }
  local f=${1:t:r} ngay
  if [[ ${f:u} =~ 'DJI_([0-9]{8})[0-9]*_([0-9]{4})' ]]; then   # Video_…_DJI_20261125153713_0056_D… hoặc DJI_20261107151404_0004_D
    ngay=${match[1]}; print -r -- "dji-${match[2]}-${ngay[7,8]}${ngay[5,6]}"; return 0
  fi
  if [[ ${f:u} =~ '^DJI_([0-9]{4})$' ]]; then print -r -- "dji-${match[1]}"; return 0; fi
  if [[ ${f:l} =~ '^dji_mimo_([0-9]{8})_([0-9]{4})' ]]; then ngay=${match[1]}; print -r -- "dji-mimo-${match[2]}-${ngay[7,8]}${ngay[5,6]}"; return 0; fi   # giờ quay + ngày: hai video cùng ngày không trùng mã
  if [[ ${f:u} =~ '^IMG_?([0-9]+)$' ]]; then print -r -- "img-${match[1]}"; return 0; fi
  python3 -I -c 'import re,sys,unicodedata as u; s=u.normalize("NFD",sys.argv[1].lower().replace("đ","d")); s="".join(c for c in s if not u.combining(c)); print(re.sub(r"[^a-z0-9]+","-",s).strip("-"))' "$f"   # tên tệp viết gọn: bỏ dấu, chữ thường, gạch nối
}

tim_tap() {   # tim_tap <tên tập | đường dẫn> [mã video gốc] → đường dẫn thư mục tập
  # mã thoát: 0 thấy đúng một · 1 không thấy · 2 thấy nhiều tập cùng tên (phải ghi đường dẫn đầy đủ hoặc mã video gốc)
  local N=$1 MA=${2:-*} kq
  [ -d "$N" ] && { print -r -- ${N:A}; return 0; }
  N=${N#episode-}
  kq=( "$VIDEOS"/${~MA}/<->-<->-<->-$N(N/) )
  [ "$MA" = '*' ] && kq+=( "$VIDEOS"/vlog/$N(N/) )
  (( ${#kq} == 1 )) && { print -r -- $kq[1]; return 0; }
  (( ${#kq} > 1 )) && { print -u2 -- "✗ nhiều tập cùng tên \"$N\": ${kq[*]} — ghi đường dẫn đầy đủ"; return 2; }
  return 1
}

tap_moi() {   # tap_moi <video gốc> <tên tập> → đường dẫn tập mới (chưa tạo thư mục)
  print -r -- "$VIDEOS/$(ma_video_goc "$1")/$(date +%F)-${2#episode-}"
}

duong_drive() {   # duong_drive <thư mục trên máy dưới ~/Movies/videos> → đường dẫn tương đối dưới "Drive của tôi"
  print -r -- "videos/${1#$VIDEOS/}"
}

noi_luu() {
  local N=$1 SRC=${2:-} R B
  case $N in
    highlight-*) R=${N#highlight-}
                 if [[ -n $SRC && ${SRC:A} == $VIDEOS/*/<->-<->-<->-*/3-highlights/* ]]; then   # đầu vào nằm sẵn trong 3-highlights của một tập: lấy đúng tập đó
                   B=${${SRC:A}%%/3-highlights/*}
                 else B=$(tim_tap "${R%-*}") || { print -u2 -- "✗ không xác định được tập ${R%-*}"; return 1; }; fi
                 print -r -- "$B/3-highlights/clip-${R##*-}";;
    vlog-*)      print -r -- "$VIDEOS/vlog/${N#vlog-}";;
    *)           if [ -n "$SRC" ]; then   # biết video gốc: chỉ tìm trong thư mục video gốc đó, không lẫn với tập cùng tên của video gốc khác
                   B=$(tim_tap "$N" "$(ma_video_goc "$SRC")"); local m=$?
                   (( m == 2 )) && return 1
                   (( m == 1 )) && B=$(tap_moi "$SRC" "$N")
                 else B=$(tim_tap "$N") || { print -u2 -- "✗ không xác định được tập $N (tập mới cần video gốc để biết mã video gốc)"; return 1; }; fi
                 print -r -- "$B/2-full-version";;
  esac
}

# Đặt video gốc vào source/ của thư mục video gốc (liên kết cứng, không tốn chỗ; khác ổ thì chép). Bỏ qua clip và vlog.
luu_goc() {   # luu_goc <video gốc> <tên ngắn> <đường dẫn dự án bản dài>
  local SRC=$1 N=$2 P=$3 D
  case $N in highlight-*|vlog-*) return 0;; esac
  D=${P:h:h}/source; mkdir -p "$D"
  if [ -e "$D/${SRC:t}" ]; then   # cùng tên: chỉ dùng lại khi đúng cùng kích thước, khác thì giữ cả hai
    [ $(wc -c < "$D/${SRC:t}") = $(wc -c < "$SRC") ] && return 0
    local k=2; while [ -e "$D/${SRC:t:r}-$k.${SRC:e}" ]; do k=$((k + 1)); done
    ln "$SRC" "$D/${SRC:t:r}-$k.${SRC:e}" 2>/dev/null || cp "$SRC" "$D/${SRC:t:r}-$k.${SRC:e}"; return 0
  fi
  ln "$SRC" "$D/${SRC:t}" 2>/dev/null || cp "$SRC" "$D/${SRC:t}"
}
