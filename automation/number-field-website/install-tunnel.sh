#!/bin/bash
# Nối trang Từ trường số ra Internet bằng Cloudflare Tunnel: https://tutruongso.nhanviec.vn → http://127.0.0.1:8770
# Không mở cổng router, không cần địa chỉ cố định. Chỉ chạy trên Mac chính.
#
# Trước khi chạy (David tự làm, vì là thao tác tài khoản):
#   1. Tên miền nhanviec.vn đã ở trạng thái "Active" trong tài khoản Cloudflare (đã đổi máy chủ tên miền ở Mắt Bão).
#   2. Đã chạy `cloudflared tunnel login` một lần và chọn nhanviec.vn trên trang Cloudflare (tạo ~/.cloudflared/cert.pem).
# Dùng: bash automation/number-field-website/install-tunnel.sh
# Gỡ:   launchctl bootout gui/$(id -u)/com.david.number-field-tunnel && rm ~/Library/LaunchAgents/com.david.number-field-tunnel.plist
#
# Tệp khoá của đường hầm nằm trong ~/.cloudflared/, ngoài repo. Script không in nội dung tệp khoá.
set -e
TUNNEL_NAME="number-field-website"
PUBLIC_HOST_NAME="tutruongso.nhanviec.vn"
PORT=8770
LABEL="com.david.number-field-tunnel"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
CONFIG="$HOME/.cloudflared/$TUNNEL_NAME.yml"
LOG="$HOME/Library/Logs/number-field-tunnel.log"
CLOUDFLARED="$(command -v cloudflared || true)"

if [ -z "$CLOUDFLARED" ]; then
  echo "Chưa có cloudflared. Cài bằng: brew install cloudflared"; exit 1
fi
if [ ! -f "$HOME/.cloudflared/cert.pem" ]; then
  echo "Chưa đăng nhập Cloudflare. David chạy: cloudflared tunnel login (chọn nhanviec.vn), rồi chạy lại script này."; exit 1
fi

# Tạo đường hầm nếu chưa có
if ! "$CLOUDFLARED" tunnel list --output json 2>/dev/null | grep -q "\"name\":\"$TUNNEL_NAME\""; then
  "$CLOUDFLARED" tunnel create "$TUNNEL_NAME" >/dev/null
  echo "Đã tạo đường hầm $TUNNEL_NAME"
fi
TUNNEL_ID="$("$CLOUDFLARED" tunnel list --output json | python3 -I -c "
import json, sys
for tunnel in json.load(sys.stdin):
    if tunnel.get('name') == '$TUNNEL_NAME':
        print(tunnel['id'])
")"
if [ -z "$TUNNEL_ID" ]; then echo "Không đọc được mã đường hầm $TUNNEL_NAME"; exit 1; fi

cat > "$CONFIG" <<CONFIG_CONTENT
tunnel: $TUNNEL_ID
credentials-file: $HOME/.cloudflared/$TUNNEL_ID.json
ingress:
  - hostname: $PUBLIC_HOST_NAME
    service: http://127.0.0.1:$PORT
  - service: http_status:404
CONFIG_CONTENT

# Trỏ tên miền phụ về đường hầm (tạo bản ghi CNAME trong Cloudflare; đã có thì bỏ qua)
"$CLOUDFLARED" tunnel route dns "$TUNNEL_NAME" "$PUBLIC_HOST_NAME" 2>&1 | grep -v "^$" || true

mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cat > "$PLIST" <<PLIST_CONTENT
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$CLOUDFLARED</string><string>tunnel</string><string>--no-autoupdate</string><string>--config</string><string>$CONFIG</string><string>run</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST_CONTENT
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Đã bật đường hầm. Chờ khoảng 30 giây rồi kiểm:"
sleep 30
curl -s -o /dev/null -w "https://$PUBLIC_HOST_NAME → %{http_code}\n" "https://$PUBLIC_HOST_NAME/health" || echo "Chưa vào được, xem nhật ký: $LOG"
