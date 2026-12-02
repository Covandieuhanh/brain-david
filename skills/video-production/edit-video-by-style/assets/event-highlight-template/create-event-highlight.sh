#!/bin/zsh
# Tạo hoặc làm mới phần dựng của một clip sự kiện: create-event-highlight.sh <thư mục dự án>
# Chép mã khuôn (src), bộ màu và font của bộ nhận diện chung vào <dự án>/motion, nối thư viện node của khuôn dựng chung.
# plan.json (kế hoạch cảnh theo phách) và tư liệu trong motion/public do AI viết cho từng clip; mẫu: plan-example.json.
set -e
TEMPLATE_DIR=${0:A:h}
PROJECT_DIR=${1:?Thiếu thư mục dự án.}; PROJECT_DIR=${PROJECT_DIR:A}
REMOTION_DIR=$TEMPLATE_DIR/../remotion-template
mkdir -p "$PROJECT_DIR/motion/src" "$PROJECT_DIR/motion/public"
cp "$TEMPLATE_DIR/src/event-highlight.jsx" "$TEMPLATE_DIR/src/entry.jsx" "$TEMPLATE_DIR/src/event-fonts.js" "$PROJECT_DIR/motion/src/"
cp "$REMOTION_DIR/src/library/design-tokens.js" "$REMOTION_DIR/src/fonts.js" "$PROJECT_DIR/motion/src/"
cp "$TEMPLATE_DIR/package.json" "$PROJECT_DIR/motion/package.json"   # thêm font Playfair Display cho tiêu đề
[ -f "$PROJECT_DIR/motion/src/plan.json" ] || cp "$TEMPLATE_DIR/plan-example.json" "$PROJECT_DIR/motion/src/plan.json"
if [ ! -e "$PROJECT_DIR/motion/node_modules" ]; then
  (cd "$PROJECT_DIR/motion" && npm install --silent)
fi
echo "Đã chuẩn bị $PROJECT_DIR/motion. Xuất: cd $PROJECT_DIR/motion && npx remotion render src/entry.jsx event-highlight ../final-video.mp4"
