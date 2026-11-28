# Chỗ lưu dự án theo TẬP (David chốt 2026-11-07): mọi thứ cùng một nội dung gốc nằm chung một thư mục.
#   ~/Movies/episode-<tên>/1-source/            file gốc (liên kết cứng / bản chép)
#   ~/Movies/episode-<tên>/2-full-version/        dự án bản dài (podcast / video tự quay)
#   ~/Movies/episode-<tên>/3-highlights/      kế hoạch cắt + clip-<id>/ (mỗi clip một dự án)
#   ~/Movies/vlog/<tên>/                 vlog (tên ngắn bắt đầu bằng vlog-)
# Dùng: source storage-location.sh; P=$(noi_luu <tên-ngắn>)   — tên "highlight-<tên>-<id>" = clip highlight của tập <tên>.
noi_luu() {
  local N=$1 R
  case $N in
    highlight-*)   R=${N#highlight-}; echo ~/Movies/episode-${R%-*}/3-highlights/clip-${R##*-};;
    vlog-*) echo ~/Movies/vlog/${N#vlog-};;
    *)      echo ~/Movies/episode-$N/2-full-version;;
  esac
}
# Đặt file gốc vào 1-source của tập (liên kết cứng, không tốn chỗ; khác ổ thì chép). Bỏ qua clip highlight và vlog.
luu_goc() {
  local SRC=$1 N=$2 D
  case $N in highlight-*|vlog-*) return 0;; esac
  D=~/Movies/episode-$N/1-source; mkdir -p "$D"
  [ -e "$D/${SRC:t}" ] || ln "$SRC" "$D/${SRC:t}" 2>/dev/null || cp "$SRC" "$D/${SRC:t}"
}
