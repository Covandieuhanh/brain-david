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
# đặt SOURCE_VIDEO_ID=<mã> để chỉ định tay. Video ghép từ nhiều video gốc: thư mục theo tên sản phẩm, danh sách video gốc ghi ở sources.md.
# Dùng: source storage-location.sh; PROJECT_DIR=$(storage_path <tên-ngắn> [video gốc])
#   tên "highlight-<tên>-<id>" = clip của tập <tên>; "vlog-<tên>" = vlog; tên khác = bản dài của tập <tên>.
VIDEOS=${${VIDEOS_ROOT:-$HOME/Movies/videos}:A}   # đường dẫn thật (bỏ lối tắt) để so khớp với đường dẫn người dùng đưa vào

source_video_id() {   # source_video_id <tệp video gốc> → mã thư mục video gốc
  [ -n "${SOURCE_VIDEO_ID:-}" ] && { print -r -- "$SOURCE_VIDEO_ID"; return 0; }
  local file_stem=${1:t:r} date_digits
  if [[ ${file_stem:u} =~ 'DJI_([0-9]{8})[0-9]*_([0-9]{4})' ]]; then   # Video_…_DJI_20261125153713_0056_D… hoặc DJI_20261107151404_0004_D
    date_digits=${match[1]}; print -r -- "dji-${match[2]}-${date_digits[7,8]}${date_digits[5,6]}"; return 0
  fi
  if [[ ${file_stem:u} =~ '^DJI_([0-9]{4})$' ]]; then print -r -- "dji-${match[1]}"; return 0; fi
  if [[ ${file_stem:l} =~ '^dji_mimo_([0-9]{8})_([0-9]{4})' ]]; then date_digits=${match[1]}; print -r -- "dji-mimo-${match[2]}-${date_digits[7,8]}${date_digits[5,6]}"; return 0; fi   # giờ quay + ngày: hai video cùng ngày không trùng mã
  if [[ ${file_stem:u} =~ '^IMG_?([0-9]+)$' ]]; then print -r -- "img-${match[1]}"; return 0; fi
  python3 -I -c 'import re, sys, unicodedata; text = unicodedata.normalize("NFD", sys.argv[1].lower().replace("đ", "d")); text = "".join(character for character in text if not unicodedata.combining(character)); print(re.sub(r"[^a-z0-9]+", "-", text).strip("-"))' "$file_stem"   # tên tệp viết gọn: bỏ dấu, chữ thường, gạch nối
}

find_episode() {   # find_episode <tên tập | đường dẫn> [mã video gốc] → đường dẫn thư mục tập
  # mã thoát: 0 thấy đúng một · 1 không thấy · 2 thấy nhiều tập cùng tên (phải ghi đường dẫn đầy đủ hoặc mã video gốc)
  local name=$1 video_id=${2:-*} matches
  [ -d "$name" ] && { print -r -- ${name:A}; return 0; }
  name=${name#episode-}
  matches=( "$VIDEOS"/${~video_id}/<->-<->-<->-$name(N/) )
  [ "$video_id" = '*' ] && matches+=( "$VIDEOS"/vlog/$name(N/) )
  (( ${#matches} == 1 )) && { print -r -- $matches[1]; return 0; }
  (( ${#matches} > 1 )) && { print -u2 -- "✗ nhiều tập cùng tên \"$name\": ${matches[*]} — ghi đường dẫn đầy đủ"; return 2; }
  return 1
}

new_episode_path() {   # new_episode_path <video gốc> <tên tập> → đường dẫn tập mới (chưa tạo thư mục)
  print -r -- "$VIDEOS/$(source_video_id "$1")/$(date +%F)-${2#episode-}"
}

drive_path() {   # drive_path <thư mục trên máy dưới ~/Movies/videos> → đường dẫn tương đối dưới "Drive của tôi"
  print -r -- "videos/${1#$VIDEOS/}"
}

storage_path() {
  local name=$1 source=${2:-} rest episode_dir
  case $name in
    highlight-*) rest=${name#highlight-}
                 if [[ -n $source && ${source:A} == $VIDEOS/*/<->-<->-<->-*/3-highlights/* ]]; then   # đầu vào nằm sẵn trong 3-highlights của một tập: lấy đúng tập đó
                   episode_dir=${${source:A}%%/3-highlights/*}
                 else episode_dir=$(find_episode "${rest%-*}") || { print -u2 -- "✗ không xác định được tập ${rest%-*}"; return 1; }; fi
                 print -r -- "$episode_dir/3-highlights/clip-${rest##*-}";;
    vlog-*)      print -r -- "$VIDEOS/vlog/${name#vlog-}";;
    *)           if [ -n "$source" ]; then   # biết video gốc: chỉ tìm trong thư mục video gốc đó, không lẫn với tập cùng tên của video gốc khác
                   episode_dir=$(find_episode "$name" "$(source_video_id "$source")"); local find_status=$?
                   (( find_status == 2 )) && return 1
                   (( find_status == 1 )) && episode_dir=$(new_episode_path "$source" "$name")
                 else episode_dir=$(find_episode "$name") || { print -u2 -- "✗ không xác định được tập $name (tập mới cần video gốc để biết mã video gốc)"; return 1; }; fi
                 print -r -- "$episode_dir/2-full-version";;
  esac
}

# Đặt video gốc vào source/ của thư mục video gốc (liên kết cứng, không tốn chỗ; khác ổ thì chép). Bỏ qua clip và vlog.
store_source_video() {   # store_source_video <video gốc> <tên ngắn> <đường dẫn dự án bản dài>
  local source=$1 name=$2 project_dir=$3 source_dir
  case $name in highlight-*|vlog-*) return 0;; esac
  source_dir=${project_dir:h:h}/source; mkdir -p "$source_dir"
  if [ -e "$source_dir/${source:t}" ]; then   # cùng tên: chỉ dùng lại khi đúng cùng kích thước, khác thì giữ cả hai
    [ $(wc -c < "$source_dir/${source:t}") = $(wc -c < "$source") ] && return 0
    local suffix=2; while [ -e "$source_dir/${source:t:r}-$suffix.${source:e}" ]; do suffix=$((suffix + 1)); done
    ln "$source" "$source_dir/${source:t:r}-$suffix.${source:e}" 2>/dev/null || cp "$source" "$source_dir/${source:t:r}-$suffix.${source:e}"; return 0
  fi
  ln "$source" "$source_dir/${source:t}" 2>/dev/null || cp "$source" "$source_dir/${source:t}"
}
