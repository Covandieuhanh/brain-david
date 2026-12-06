---
description: "Quy trình truy cập từ xa (mã E5): mở các trang chạy trên Mac chính ra tên miền david.vn qua đường hầm Cloudflare, mọi địa chỉ nằm sau cổng đăng nhập Cloudflare Access chỉ cho email của David."
---

# Truy cập từ xa các trang trên Mac chính (mã E5)

David mở được các trang chạy trên Mac chính từ bất kỳ đâu (điện thoại 4G, máy khác) khi Mac đang bật và có mạng. Mac không cần ở nhà, không cần địa chỉ IP cố định, không mở cổng trên bộ định tuyến.

## Luồng
Trình duyệt của David → Cloudflare (cổng đăng nhập Access: chỉ email David, nhận mã qua email) → đường hầm `mac-main` (Mac tự nối ra Cloudflare) → trang chạy trên máy ở `127.0.0.1`.

| Địa chỉ công khai | Trang trên máy |
|---|---|
| `https://thuky.david.vn` | trang tổng ba phạm trù của bot Thư ký, cổng 8780 |
| `https://quantri4buoc.david.vn` | nền tảng Quản trị 4 bước, cổng 8792 (bản mẫu) |
| `https://thietkegiaiphap.david.vn` | trang thiết kế giải pháp, cổng 8794 |
| `https://videos.david.vn` | trang xem kết quả video, cổng 8765 |

Tên miền chính là `david.vn` (David chuyển mọi nền tảng sang ngày 06/12/2026; quản lý tên miền ở Mắt Bão, máy chủ tên miền trỏ về Cloudflare: `arturo.ns.cloudflare.com`, `samara.ns.cloudflare.com`). Tên miền cũ `nhanviec.vn` còn chạy song song với cùng bốn tên miền con tới khi David đồng ý bỏ (danh sách `DOMAINS` trong bộ cài).

Đường hầm tự kiểm phiên đăng nhập Access (`access.required`, tên nhóm và mã ứng dụng ghi trong bộ cài) trước khi chuyển yêu cầu vào máy. Tên miền con khác đi vào đường hầm đều trả lỗi 404. Máy chủ tạm (trang xem tiến độ, trang thử) không được đưa ra ngoài.

## Cài trên Mac chính (đã cài ngày 06/12/2026)
1. Cài công cụ: `brew install cloudflared`. Đăng nhập một lần: `cloudflared tunnel login` (David chọn tên miền `nhanviec.vn` trên trang Cloudflare, nên lệnh gắn địa chỉ của bộ cài chỉ gắn được cho vùng này; tệp `~/.cloudflared/cert.pem` là chứng chỉ, AI không đọc, không in, không đưa lên repo).
2. Trong Cloudflare Zero Trust, **trước khi gắn bản ghi tên miền**: ứng dụng tự lưu trữ `mac-main-pages` cho `*.david.vn` và `*.nhanviec.vn`, luật Allow `owner-only` chỉ gồm email của David; cách đăng nhập: tài khoản Cloudflare và mã một lần qua email (One-time PIN). Sau khi tạo phải mở thử một địa chỉ và thấy trang đăng nhập Cloudflare Access. Tên miền mới chỉ thêm vào ứng dụng được khi vùng tên miền đã "Active" trên Cloudflare (đổi máy chủ tên miền xong và đã lan truyền); trước đó Cloudflare báo "domain does not belong to zone".
3. Cài trang thiết kế giải pháp với cờ cho phép tên miền: `bash automation/solution-designer/install-website.sh` (mặc định cho phép `thietkegiaiphap.david.vn` và `thietkegiaiphap.nhanviec.vn`). Cài lịch tự chạy cho Quản trị 4 bước: `bash automation/remote-access/install-four-steps-service.sh` (dự án ở `~/Documents/1-career/four-steps-work`, ngoài repo).
4. Chạy bộ cài: `bash automation/remote-access/install-tunnel.sh`. Bộ cài tạo đường hầm nếu chưa có, viết `~/.cloudflared/config.yml`, gắn bản ghi tên miền cho từng địa chỉ của vùng `nhanviec.vn`, cài dịch vụ `com.david.cloudflare-tunnel` tự chạy khi mở máy và tự chạy lại khi tắt. Vùng `david.vn` thì tạo bản ghi trên trang Cloudflare (mục DNS, Records, Add record): loại CNAME, tên là tên miền con, đích `<mã đường hầm>.cfargotunnel.com`, bật Proxied; trang hiện loại "Tunnel", nội dung `mac-main`. Bốn bản ghi của `david.vn` đã tạo ngày 06/12/2026; `*.david.vn` thêm vào ứng dụng Access cùng ngày khi vùng đã Active. Vùng `david.vn` còn bản ghi A cho tên miền gốc, `www` và `*` do Cloudflare chép từ Mắt Bão khi nhận vùng: tên miền con lạ vẫn đi qua cổng đăng nhập rồi tới máy chủ đỗ tên miền của Mắt Bão, không tới Mac; xoá hay đổi chỉ khi David đồng ý.
5. Cho Mac không ngủ khi cắm sạc (David tự chạy vì cần mật khẩu máy): `sudo pmset -c sleep 0 displaysleep 10 autorestart 1`. Gập máy thì Mac vẫn ngủ, trang không vào được.

## Trang mở ra ngoài phải chịu được yêu cầu từ xa
- Không phục vụ tệp theo cơ chế mặc định của thư viện (phương thức HEAD của Python đi từ thư mục làm việc).
- Mọi trả lời có `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`; tệp có thể chạy mã (HTML, SVG, JavaScript) thì buộc tải xuống.
- Nút làm việc trên máy (ví dụ nút mở Finder của trang xem kết quả video) từ chối yêu cầu đi qua đường hầm (có trường `Cf-`).
- Yêu cầu ghi từ tên miền công khai phải có `Origin` đúng `https://<tên miền>`.
- Mọi yêu cầu đọc (`GET`) kiểm trường `Host` theo danh sách chính xác (địa chỉ trên máy có cổng và tên máy mà đường hầm gửi), tên khác trả 403, để chặn tấn công đổi đích phân giải tên miền đi vòng qua cổng đăng nhập.
- Công cụ ngoài chạy theo yêu cầu từ trang (ví dụ FFmpeg tạo ảnh đại diện) chỉ nhận đúng loại tệp cần và bị giới hạn giao thức, định dạng đầu vào (`-protocol_whitelist file`, `-format_whitelist ...`), để không mở danh sách phát hay địa chỉ mạng.
- Tên tệp và tiêu đề đưa vào nút đi qua thuộc tính `data-*` dạng JSON đã mã hoá HTML rồi đọc như dữ liệu, không chèn thẳng vào mã JavaScript của `onclick`.

## Thêm hay bớt một trang
Sửa danh sách `ROUTES` trong `install-tunnel.sh` (tên miền con, cổng, cách gửi tên máy), chạy lại bộ cài. Tên miền con: trang là sản phẩm thì dùng đúng tên sản phẩm David chốt, viết liền không dấu (tên riêng, ví dụ `quantri4buoc`); trang chưa có tên sản phẩm thì dùng tiếng Anh đủ chữ theo từ vựng tên máy đọc (ví dụ `videos`). Trang bỏ hay đổi tên thì bản ghi tên miền cũ vẫn trỏ vào đường hầm nhưng chỉ ra lỗi 404 sau cổng đăng nhập; xoá bản ghi cũ trên Cloudflare chỉ khi David đồng ý. Ngày 06/12/2026 David đồng ý xoá bản ghi `dashboard` và `solutions` sau lần đổi sang tên sản phẩm (xoá trong Cloudflare, mục DNS, Records). Trang mới kiểm tên miền khi nhận biểu mẫu thì cho phép đúng tên miền công khai (trên từng tên miền đang dùng) trong máy chủ của trang đó. Thêm tên miền con trên `david.vn` thì tạo thêm bản ghi CNAME như bước 4. Cổng Access phủ `*.david.vn` và `*.nhanviec.vn` nên trang mới tự nằm sau cổng đăng nhập; vẫn phải mở thử để thấy trang đăng nhập.

## Kiểm
- `launchctl list | grep com.david.cloudflare-tunnel` có dòng với mã thoát 0; `tail ~/Library/Logs/cloudflare-tunnel.log` có "Registered tunnel connection".
- Chưa đăng nhập: `curl -s -o /dev/null -w "%{http_code} %{redirect_url}" https://thuky.david.vn/` phải in `302` kèm đích `https://still-grass-c7f6.cloudflareaccess.com/...`; làm tương tự cho cả tám địa chỉ (bốn tên miền con trên `david.vn` và trên `nhanviec.vn` khi còn chạy song song). Tên miền con ngoài danh sách không được trả nội dung trang.
- David mở trên điện thoại bằng 4G, nhập email, nhận mã, vào được trang.

## Tiêu chí nghiệm thu
- Mọi địa chỉ chưa đăng nhập đều chuyển về cổng đăng nhập Cloudflare Access; chỉ email của David vào được.
- Tên miền con lạ trả lỗi, không lộ trang nào.
- Đường hầm tự chạy lại sau khởi động máy.
- Lượt soát an toàn độc lập cuối trả "Đạt".

## Điểm chặn
Thao tác tài khoản Cloudflare (luật đăng nhập, thêm người được vào) chỉ làm khi David giao; thêm người khác vào luật `owner-only` thì hỏi David trước. Đòi thẻ thanh toán, mật khẩu hay mã xác thực thì dừng, David tự làm.
