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

# Viết cấu hình vào tệp tạm, kiểm tra xong mới thay tệp thật; giữ bản cũ để khôi phục nếu đường hầm không nối được.
NEW_CONFIG="$(mktemp "$CONFIG_DIR/config.yml.new.XXXXXX")"
trap 'rm -f "$NEW_CONFIG"' EXIT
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
} > "$NEW_CONFIG"
"$CLOUDFLARED" tunnel --config "$NEW_CONFIG" ingress validate

# Tệp dịch vụ cũng viết vào tệp tạm và kiểm tra trước khi thay cấu hình, để lỗi ghi tệp dịch vụ không để cấu hình mới nằm lại.
LOG_FILE="$HOME/Library/Logs/cloudflare-tunnel.log"
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
NEW_PLIST="$(mktemp "$PLIST.new.XXXXXX")"
trap 'rm -f "$NEW_CONFIG" "$NEW_PLIST"' EXIT
cat > "$NEW_PLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$CLOUDFLARED</string><string>tunnel</string><string>--config</string><string>$CONFIG_DIR/config.yml</string><string>--no-autoupdate</string><string>run</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG_FILE</string>
  <key>StandardErrorPath</key><string>$LOG_FILE</string>
</dict></plist>
PLIST
plutil -lint "$NEW_PLIST" >/dev/null

# Sao lưu cấu hình và tệp dịch vụ đang chạy do chính lượt cài này tạo; ghi nhớ tệp nào chưa có trước lượt cài.
BACKUP_FILE=""
PLIST_BACKUP_FILE=""
if [ -f "$CONFIG_DIR/config.yml" ]; then
  BACKUP_FILE="$(mktemp "$CONFIG_DIR/config.yml.previous.XXXXXX")"
  cp -p "$CONFIG_DIR/config.yml" "$BACKUP_FILE"
fi
if [ -f "$PLIST" ]; then
  PLIST_BACKUP_FILE="$(mktemp "$PLIST.previous.XXXXXX")"
  cp -p "$PLIST" "$PLIST_BACKUP_FILE"
fi

# Đưa một tệp về trạng thái trước lượt cài: có bản sao lưu thì chép lại, chưa từng có thì xoá. Lỗi thì giữ bản sao lưu và báo.
restore_file() {
  local backup="$1" target="$2"
  if [ -n "$backup" ]; then
    mv -f "$backup" "$target" || { echo "Chưa khôi phục được $target; bản sao lưu còn ở $backup." >&2; return 1; }
  else
    rm -f "$target" || { echo "Chưa xoá được $target." >&2; return 1; }
  fi
}

# Nạp dịch vụ rồi chờ tiến trình mới báo đã nối với Cloudflare (dòng "Registered tunnel connection" mới trong nhật ký).
start_tunnel() {
  local log_start attempt waited
  launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
  log_start=$(( $(wc -c < "$LOG_FILE" 2>/dev/null || echo 0) + 1 ))
  for attempt in 1 2 3 4 5; do
    sleep 2
    launchctl bootstrap "gui/$(id -u)" "$PLIST" 2>/dev/null && break
    [ "$attempt" = 5 ] && return 1
  done
  for waited in $(seq 1 30); do
    # grep đọc hết luồng (không dùng -q) để tail không bị ngắt ống dẫn khi có pipefail.
    tail -c +"$log_start" "$LOG_FILE" 2>/dev/null | grep "Registered tunnel connection" >/dev/null && return 0
    sleep 1
  done
  return 1
}

# Thay hai tệp và chạy thử trong cùng một nhánh xử lý lỗi; chỉ khôi phục tệp đã thay được,
# và chỉ đụng tới dịch vụ khi lượt cài đã dỡ, nạp lại dịch vụ (lỗi trước bước đó thì đường hầm cũ vẫn chạy nguyên).
config_replaced=false
plist_replaced=false
service_touched=false

# Đưa về trạng thái trước lượt cài; dùng cho cả lỗi và khi lượt cài bị ngắt (Ctrl+C, SIGTERM) giữa chừng.
rollback() {
  trap '' INT TERM HUP
  echo "Chưa cài được cấu hình mới (xem thông báo trên và $LOG_FILE); đưa về trạng thái trước lượt cài." >&2
  local restored=true
  if [ "$config_replaced" = true ]; then restore_file "$BACKUP_FILE" "$CONFIG_DIR/config.yml" || restored=false
  else [ -n "$BACKUP_FILE" ] && rm -f "$BACKUP_FILE"; fi
  if [ "$plist_replaced" = true ]; then restore_file "$PLIST_BACKUP_FILE" "$PLIST" || restored=false
  else [ -n "$PLIST_BACKUP_FILE" ] && rm -f "$PLIST_BACKUP_FILE"; fi
  if [ "$service_touched" = false ]; then
    echo "Dịch vụ $LABEL không bị đụng tới; đường hầm đang chạy (nếu có) giữ nguyên." >&2
  elif [ -n "$BACKUP_FILE" ] && [ -n "$PLIST_BACKUP_FILE" ] && [ "$restored" = true ]; then
    if start_tunnel; then echo "Đã khôi phục cấu hình và tệp dịch vụ trước, đường hầm cũ đã nối lại." >&2
    else echo "Đã khôi phục cấu hình và tệp dịch vụ trước nhưng đường hầm vẫn chưa nối được; cần kiểm tra tay." >&2; fi
  else
    # Không đủ bản trước để chạy lại đường hầm cũ: dỡ dịch vụ lỗi để KeepAlive không chạy lại mãi, rồi xác minh đã dỡ.
    launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
    sleep 1
    if launchctl print "gui/$(id -u)/$LABEL" >/dev/null 2>&1; then
      echo "Dịch vụ $LABEL vẫn còn nạp sau khi dỡ; cần dỡ tay: launchctl bootout gui/$(id -u)/$LABEL" >&2
    else
      if [ "$restored" = true ]; then echo "Đã dỡ dịch vụ lỗi; các tệp đã đưa về trạng thái trước lượt cài." >&2
      else echo "Đã dỡ dịch vụ lỗi; có tệp chưa khôi phục được, đọc thông báo bên trên." >&2; fi
    fi
  fi
  exit 1
}

# Bị ngắt từ đây tới khi xong thì vẫn khôi phục.
trap rollback INT TERM HUP
# Cờ bật trước mỗi bước, để bị ngắt giữa bước và lúc gán cờ vẫn khôi phục; khôi phục khi tệp chưa bị thay cũng an toàn
# (chép lại đúng bản đang có, hoặc xoá tệp vốn chưa có trước lượt cài).
if config_replaced=true && mv -f "$NEW_CONFIG" "$CONFIG_DIR/config.yml" \
  && plist_replaced=true && mv -f "$NEW_PLIST" "$PLIST" \
  && service_touched=true && start_tunnel; then
  trap - INT TERM HUP
  [ -n "$BACKUP_FILE" ] && mv -f "$BACKUP_FILE" "$CONFIG_DIR/config.yml.previous"
  [ -n "$PLIST_BACKUP_FILE" ] && rm -f "$PLIST_BACKUP_FILE"
  echo "Đã chạy đường hầm $TUNNEL_NAME như dịch vụ tự khởi động ($LABEL), đã nối với Cloudflare."
else
  rollback
fi

# Gắn địa chỉ sau khi đường hầm đã chạy: chỉ khi cổng đăng nhập Access cho tên miền đó đã bật (ứng dụng mac-main-pages có *.<tên miền>).
for route in "${ROUTES[@]}"; do
  set -- $route
  # Lỗi gắn một bản ghi không làm hỏng đường hầm; bộ cài báo rõ để sửa tay trên Cloudflare.
  if ! output="$("$CLOUDFLARED" tunnel route dns --overwrite-dns "$TUNNEL_NAME" "$1.$CERTIFICATE_ZONE" 2>&1)"; then
    echo "CẢNH BÁO: chưa gắn được bản ghi $1.$CERTIFICATE_ZONE: $(echo "$output" | tail -1)" >&2
  else
    echo "$output" | tail -1
  fi
done
