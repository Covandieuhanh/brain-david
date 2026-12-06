#!/bin/bash
# Bộ cài đường hầm Cloudflare cho Mac chính: mở các trang chạy trên máy ra tên miền david.vn (tên miền chính từ 06/12/2026).
# Mọi địa chỉ đều nằm sau cổng đăng nhập Cloudflare Access (ứng dụng mac-main-pages, chỉ email của David).
# Cách dùng: bash automation/remote-access/install-tunnel.sh
# Điều kiện: đã có cloudflared, đã đăng nhập (tệp ~/.cloudflared/cert.pem), đã tạo đường hầm mac-main.
# Bộ cài không đọc, không in nội dung tệp chứng chỉ hay tệp khoá của đường hầm.
set -euo pipefail

TUNNEL_NAME="mac-main"
# Tên miền: david.vn là tên miền chính. nhanviec.vn là tên miền cũ, còn chạy song song tới khi David đồng ý bỏ;
# khi bỏ thì xoá nhanviec.vn khỏi danh sách, chạy lại bộ cài, rồi xoá bản ghi trên Cloudflare (hỏi David trước).
DOMAINS=("david.vn" "nhanviec.vn")
# Tệp đăng nhập ~/.cloudflared/cert.pem chỉ gắn với một vùng tên miền, nên lệnh gắn địa chỉ chỉ chạy cho vùng đó.
# Vùng khác (david.vn) thì tạo bản ghi CNAME trên trang Cloudflare: tên miền con trỏ <mã đường hầm>.cfargotunnel.com, bật Proxied.
CERTIFICATE_ZONE="nhanviec.vn"
# Danh sách địa chỉ: tên miền con, cổng trang chạy trên máy, và tên máy gửi kèm yêu cầu.
# Tên miền con của trang là sản phẩm thì dùng đúng tên sản phẩm David chốt, viết liền không dấu (tên riêng, David chốt 06/12/2026):
# thuky là trang tổng ba phạm trù của bot Thư ký, quantri4buoc là nền tảng Quản trị 4 bước, thietkegiaiphap là trang thiết kế giải pháp.
# "localhost": trang chỉ nhận tên máy localhost. "keep": giữ nguyên tên miền công khai, vì trang đó so tên miền với trường Origin
# khi nhận biểu mẫu: trang thiết kế giải pháp được cài cờ --allowed-host thietkegiaiphap trên từng tên miền (automation/solution-designer/install-website.sh),
# Quản trị 4 bước được cài cờ --allowed-host quantri4buoc trên từng tên miền (automation/remote-access/install-four-steps-service.sh).
# Luôn trỏ 127.0.0.1, không dùng localhost, vì localhost có thể phân giải thành ::1.
ROUTES=(
  "thuky 8780 localhost"
  "quantri4buoc 8792 keep"
  "thietkegiaiphap 8794 keep"
  "videos 8765 localhost"
)
# Cổng đăng nhập Cloudflare Access: tên nhóm Zero Trust và mã ứng dụng mac-main-pages (Application Audience Tag).
# Đường hầm tự kiểm phiên đăng nhập này trước khi chuyển yêu cầu vào máy, nên không vượt được cổng bằng đường khác.
ACCESS_TEAM_NAME="still-grass-c7f6"
ACCESS_AUDIENCE_TAG="37887875b8414fada3e5d7b29b050d832c3df55ae2a30b6aaa044f7662efa443"
CLOUDFLARED="$(command -v cloudflared || echo /opt/homebrew/bin/cloudflared)"
CONFIG_DIR="$HOME/.cloudflared"
LABEL="com.david.cloudflare-tunnel"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"

TUNNEL_ID="$("$CLOUDFLARED" tunnel list --output json | python3 -I -c 'import json,sys; t=[x for x in json.load(sys.stdin) if x["name"]==sys.argv[1]]; print(t[0]["id"] if t else "")' "$TUNNEL_NAME")"
if [ -z "$TUNNEL_ID" ]; then
  "$CLOUDFLARED" tunnel create "$TUNNEL_NAME" >/dev/null
  TUNNEL_ID="$("$CLOUDFLARED" tunnel list --output json | python3 -I -c 'import json,sys; print([x for x in json.load(sys.stdin) if x["name"]==sys.argv[1]][0]["id"])' "$TUNNEL_NAME")"
fi

{
  echo "tunnel: $TUNNEL_ID"
  echo "credentials-file: $CONFIG_DIR/$TUNNEL_ID.json"
  echo "ingress:"
  for domain in "${DOMAINS[@]}"; do
  for route in "${ROUTES[@]}"; do
    set -- $route
    echo "  - hostname: $1.$domain"
    echo "    service: http://127.0.0.1:$2"
    echo "    originRequest:"
    [ "$3" = "localhost" ] && echo "      httpHostHeader: localhost"
    echo "      access:"
    echo "        required: true"
    echo "        teamName: $ACCESS_TEAM_NAME"
    echo "        audTag: [$ACCESS_AUDIENCE_TAG]"
  done
  done
  echo "  - service: http_status:404"
} > "$CONFIG_DIR/config.yml"
"$CLOUDFLARED" tunnel --config "$CONFIG_DIR/config.yml" ingress validate

# Gắn địa chỉ: chỉ chạy sau khi cổng đăng nhập Access cho tên miền đó đã bật (ứng dụng mac-main-pages có *.<tên miền>).
for route in "${ROUTES[@]}"; do
  set -- $route
  "$CLOUDFLARED" tunnel route dns --overwrite-dns "$TUNNEL_NAME" "$1.$CERTIFICATE_ZONE" 2>&1 | tail -1
done

cat > "$PLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$CLOUDFLARED</string><string>tunnel</string><string>--config</string><string>$CONFIG_DIR/config.yml</string><string>--no-autoupdate</string><string>run</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$HOME/Library/Logs/cloudflare-tunnel.log</string>
  <key>StandardErrorPath</key><string>$HOME/Library/Logs/cloudflare-tunnel.log</string>
</dict></plist>
PLIST
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
# Chờ bản cũ tắt hẳn rồi mới nạp lại, nếu không launchctl báo lỗi nhập xuất.
for attempt in 1 2 3 4 5; do
  sleep 2
  launchctl bootstrap "gui/$(id -u)" "$PLIST" 2>/dev/null && break
  [ "$attempt" = 5 ] && { echo "Chưa nạp được dịch vụ $LABEL."; exit 1; }
done
echo "Đã chạy đường hầm $TUNNEL_NAME như dịch vụ tự khởi động ($LABEL)."
