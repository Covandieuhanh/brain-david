# Trang tra Từ trường số (tutruongso.nhanviec.vn)

Trang web công khai tính năm con số của bộ môn Từ trường số (Mệnh, Vận, Trở ngại, Đỉnh thành công, Nhân bản) từ họ tên và ngày sinh, chạy trên Mac chính và ra Internet qua Cloudflare Tunnel. Chỉ chạy trên Mac chính (có trong `automation/mac-only-list.txt`).

## Khi nào dùng

- David hỏi trang tra Từ trường số ở đâu, trang không vào được, hay cần sửa cách tính, giao diện.
- Cài lại sau khi đổi máy hoặc cài lại hệ điều hành.

## Đầu vào

- Cách tính lấy từ bộ não: `knowledge-base/metaphysics-base-data.md` và tài liệu Từ trường số liên quan (Mệnh từ ngày sinh, Vận từ họ tên theo bảng chữ cái Pythagoras, Trở ngại bằng hiệu, Đỉnh thành công bằng tổng, Nhân bản bằng tích hai số một chữ số; giữ số 11, 22, 33).
- Tên miền `nhanviec.vn` của David, quản lý máy chủ tên miền ở Cloudflare.

## Thành phần

| Tệp | Vai trò |
|---|---|
| `calculation.py` | Phần tính và diễn giải; chạy thử: `python3 -I calculation.py "Họ Tên" 5 9 1995` |
| `server.py` | Máy chủ thư viện chuẩn Python, chỉ nghe `127.0.0.1:8770`: `GET /`, `GET /app.js`, `GET /health`, `POST /calculate` |
| `index.html`, `app.js` | Giao diện một trang; mã JavaScript tách riêng để chính sách bảo mật nội dung chặn mọi mã nội tuyến |
| `install-website.sh` | Cài lịch tự chạy `com.david.number-field-website` (bật khi mở máy, tự chạy lại khi tắt) |
| `install-tunnel.sh` | Tạo đường hầm Cloudflare `number-field-website`, trỏ tên miền phụ, cài lịch `com.david.number-field-tunnel` |

## Các bước

1. Cài máy chủ: `bash automation/number-field-website/install-website.sh` (phải in `→ 200`).
2. David tự làm phần tài khoản (AI không thao tác tài khoản, không chạm mật khẩu hay mã xác thực):
   1. Tạo tài khoản Cloudflare miễn phí, thêm tên miền `nhanviec.vn`.
   2. Ở trang quản lý tên miền Mắt Bão, đổi máy chủ tên miền từ `ns1.matbao.vn`, `ns2.matbao.vn` sang hai máy chủ Cloudflare đưa; chờ Cloudflare báo "Active".
   3. Chạy `cloudflared tunnel login` trong Terminal và chọn `nhanviec.vn` trên trang Cloudflare mở ra.
3. Cài đường hầm: `bash automation/number-field-website/install-tunnel.sh` (phải in `https://tutruongso.nhanviec.vn → 200`).
4. David bật trong Cloudflare: "Always Use HTTPS"; HSTS sau khi HTTPS chạy ổn; một quy tắc giới hạn tần suất cho `tutruongso.nhanviec.vn` (ví dụ 100 yêu cầu mỗi phút mỗi địa chỉ); không bật Pseudo IPv4 kiểu ghi đè tiêu đề.
5. Giữ máy thức khi cắm sạc (David tự chạy vì cần mật khẩu máy): `sudo pmset -c sleep 0`.

## Điểm duyệt

- Đổi cách tính, câu diễn giải hay hiện thêm phần Đạo công khai: David duyệt trước.
- Tên David không xuất hiện trên trang, vì hướng con người là hướng ẩn theo hồ sơ David (`knowledge-base/david.md`, phần "David là ai").
- Mọi thao tác tài khoản Cloudflare, Mắt Bão: David tự làm.

## Tiêu chí nghiệm thu

- `https://tutruongso.nhanviec.vn` mở được từ mạng ngoài, có HTTPS.
- Bản tính mẫu tên "Trần Đức Cường", sinh ngày 5 tháng 9 năm 1995, phải ra: Mệnh bằng 11 rút gọn thành 2; Vận bằng 6; Trở ngại bằng 4; Đỉnh thành công bằng 8; Nhân bản bằng 12.
- Khởi động lại máy, trang tự chạy lại không cần thao tác.
- Không lưu dữ liệu người dùng nhập: nhật ký chỉ có thời gian, phương thức, tên tuyến cố định, mã trả về.
- Không dành cho người dưới 18 tuổi, không hứa kết quả, không khuyên đổi tên (lằn ranh nghề).

## Kiểm gì

- `curl -s http://127.0.0.1:8770/health` trả `ok`; `curl -s https://tutruongso.nhanviec.vn/health` trả `ok`.
- `launchctl list | grep number-field` thấy hai lịch.
- Nhật ký: `~/Library/Logs/number-field-website.log`, `~/Library/Logs/number-field-tunnel.log`.
- Bảo vệ trong `server.py`: thời hạn đọc 10 giây và thời hạn tuyệt đối 20 giây mỗi kết nối, trần 32 kết nối cùng lúc, 120 yêu cầu mỗi phút mỗi địa chỉ cho mọi tuyến, trần tổng 1200 yêu cầu mỗi phút, 30 lần tính mỗi phút mỗi địa chỉ, phần thân tối đa 2048 byte, kiểm kiểu từng trường, tiêu đề bảo mật trên mọi phản hồi. Codex soát sáu lượt, lượt sáu kết luận "Đạt" (04/12/2026).
- Sửa `server.py`, `index.html` hay `app.js` thì chạy lại `install-website.sh` để máy chủ nạp bản mới.

## Gỡ

- `launchctl bootout gui/$(id -u)/com.david.number-field-website && rm ~/Library/LaunchAgents/com.david.number-field-website.plist`
- `launchctl bootout gui/$(id -u)/com.david.number-field-tunnel && rm ~/Library/LaunchAgents/com.david.number-field-tunnel.plist`

## Bản mã nguồn đầy đủ hiện hành (04/12/2026)

Bản đang chạy thật tại `tutruongso.nhanviec.vn` (máy Windows, máy chủ Python thư viện chuẩn, Caddy lo HTTPS) nằm trong tệp nén `website-source-2026-12-04.zip` cùng thư mục này. Tệp nén gồm toàn bộ mã nguồn, ảnh, font tự lưu (giấy phép OFL), thư viện mã QR và các tập lệnh chạy; không có cơ sở dữ liệu tài khoản, mật khẩu quản trị, thông tin ngân hàng hay tài liệu pháp lý nội bộ. Các tệp lẻ bên cạnh (`server.py`, `app.js`, `index.html`, `calculation.py`) là bản đầu tiên chạy trên Mac, giữ lại để tham khảo.

Lý do đóng gói: mã của bản mới đặt tên tiếng Việt không dấu (ví dụ `tra_cuu`, `thanh_toan.py`) để người vận hành đọc nhanh, trái quy ước tên tiếng Anh đủ chữ của kho này, nên để từng tệp rời sẽ làm các bộ kiểm tra trước khi đẩy chặn mọi lần đồng bộ sau.

Cách dùng: giải nén, chạy `python server.py --host 127.0.0.1 --port 8800 --dev` để xem thử; chạy thật theo `HUONG_DAN_DONG_BO.md` trong tệp nén.

Điểm chính của bản mới:

- Công cụ tính: Mệnh từ ngày sinh, Vận từ họ tên (chữ theo bảng Pythagoras, chữ số giữ nguyên giá trị), Trở ngại, Đỉnh, Nhân bản; kết quả chỉ từ 1 đến 9; khách tính được nhưng phần luận giải khoá cho đến khi tài khoản được mở hạn.
- Tài khoản và thời hạn: mở hạn thủ công theo gói tháng và năm, lịch sử tra cứu riêng của từng thành viên (tự bật), điều khoản và cảnh báo lừa đảo.
- Quản trị `/admin`: năm mục (Tổng quan, Tài khoản, Thanh toán, Thông tin, Tài liệu), đăng nhập nhớ thiết bị 30 ngày, hộp xác nhận cho mọi thao tác. Quản lý tài khoản dùng tìm kiếm, bộ lọc và chia trang ngay trong cơ sở dữ liệu (chỉ mục thường và chỉ mục trigram), chọn nhiều để cộng hạn hoặc khoá, tải CSV; đã thử với một triệu tài khoản giả, mọi thao tác dưới khoảng 0,4 giây.
- Thanh toán: chọn ngân hàng, tự tạo mã VietQR kèm số tiền và nội dung, liên hệ có cấu trúc kèm mã QR.
- Giao diện ưu tiên điện thoại nhỏ, font Be Vietnam Pro và Barlow Condensed tự lưu, không gọi Google.
