# Sổ xử lý sự cố: Từ trường số

Mục tiêu: web luôn mở được ở https://tutruongso.nhanviec.vn. Mỗi sự cố có: dấu hiệu, máy tự xử lý, khi nào cần David, việc duy nhất David làm.
Nhật ký tự động: `D:\caddy\canh-chung.log`. Trạng thái hiện tại (mỗi giờ): `D:\caddy\trang-thai.txt`. <!-- keep-old-name: tên tệp thật trên máy chủ Windows -->

| # | Sự cố | Dấu hiệu | Máy tự xử lý | Cần David khi | Việc David làm |
|---|---|---|---|---|---|
| 1 | Python (cổng 8770) chết | Web báo 502 | Canh chừng 5 phút/lần chạy lại, chờ 30 giây | Sau 30 giây vẫn không lên (log: CANH BAO: Python) | Xem 20 dòng cuối `D:\tutruongso-live\server.log`, gửi cho Claude |
| 2 | Caddy chết hoặc lỗi HTTPS | Trình duyệt báo lỗi bảo mật/không vào được | Canh chừng khởi động lại Caddy | Hai lần liền vẫn lỗi | Gửi `D:\caddy\caddy.err.log` cho Claude |
| 3 | Mất điện / khởi động lại máy | Web tắt | Tác vụ chạy khi đăng nhập Windows | Máy khởi động mà chưa đăng nhập | **Đăng nhập Windows (hoặc bật tự đăng nhập, xem mục 4)** |
| 4 | Máy khởi động lại mà không ai đăng nhập (Windows Update, mất điện lúc vắng) | Web tắt cho tới khi có người đăng nhập | Chưa tự xử lý được: cần quyền quản trị | Luôn | Mở PowerShell **quyền quản trị**, chạy `netplwiz`, bỏ tích "Users must enter a user name and password", nhập mật khẩu một lần. Hoặc nhờ Claude đổi tác vụ sang chạy khi khởi động (cần quyền quản trị) |
| 5 | IP công cộng đổi (nhà mạng cấp IP khác) | Web tắt dù máy chạy; log: CANH BAO IP | Chỉ phát hiện và ghi log mỗi giờ | Luôn khi lệch | Vào nơi quản lý tên miền nhanviec.vn, sửa bản ghi A của `tutruongso` thành IP in trong log. Lâu dài: xin nhà mạng IP tĩnh hoặc dùng DNS động |
| 6 | Router mất chuyển tiếp cổng 80/443 | Từ ngoài không vào, trong máy vẫn vào | Không | Luôn | Vào router, chuyển cổng 80 và 443 tới 192.168.1.11 |
| 7 | Chứng chỉ HTTPS sắp hết | Log: CANH BAO CHUNG CHI (còn dưới 14 ngày) | Caddy tự gia hạn khi còn 30 ngày (cần cổng 80/443 mở) | Còn dưới 14 ngày mà chưa gia hạn | Kiểm tra mục 5 và 6, rồi gửi `caddy.err.log` cho Claude |
| 8 | Đĩa D đầy | Log: CANH BAO DIA (dưới 5 GB) | Nhật ký quá 50 MB tự cắt ngắn; sao lưu cũ quá 30 ngày tự xoá; bản trả về cũ chỉ giữ 10 | Còn dưới 5 GB | Dọn tệp không cần trên D |
| 9 | `users.db` hỏng hoặc mất | Đăng nhập lỗi hàng loạt, server.log có "database" | Mỗi ngày 03:00 sao lưu (kiểm tra toàn vẹn), giữ 30 ngày ở `D:\tutruongso-backup` và 7 bản ở `C:\tutruongso-backup-2` | Luôn | Gửi Claude "khôi phục dữ liệu": Claude dừng web, chép bản sao mới nhất vào `D:\tutruongso-live\users.db`, mở lại web. Thử mỗi tháng: `python D:\tutruongso\thu-khoi-phuc.py` |
| 10 | Cả máy hỏng (ổ cứng chết) | Mất mọi thứ | Không (hai bản sao cùng máy) | Luôn | **Mỗi tuần chép thư mục `D:\tutruongso-backup` và `D:\tutruongso` lên Google Drive hoặc USB** |
| 11 | Triển khai bản lỗi | Web trắng/lỗi ngay sau khi đưa lên | `dua-len-web.bat` chụp bản cũ trước, nếu web không trả lời trong 30 giây thì tự trả bản cũ | Web vẫn lỗi dù trả bản cũ | Chạy `D:\tutruongso\tra-ban-cu.bat` rồi báo Claude |
| 12 | Quên mật khẩu /admin | Không vào được /admin | Không | Luôn | Mật khẩu nằm ở `D:\tutruongso-live\admin-password.txt` trên máy chủ; muốn đổi thì nhờ Claude đặt lại (không gửi mật khẩu qua chat) |
| 13 | Thông tin chuyển khoản sai | Khách chuyển nhầm / mã QR sai | Không | Khi thấy | Vào /admin, mục thanh toán, sửa lại rồi quét thử bằng ứng dụng ngân hàng |
| 14 | Bị truy cập dồn dập / dò mật khẩu | server.log nhiều đăng nhập sai | Mỗi địa chỉ tối đa 10 lần đăng ký/đăng nhập mỗi phút (quản trị 5 lần); mỗi tài khoản sai 8 lần trong 15 phút thì bị khoá 15 phút | Khách báo bị khoá (kẻ xấu cố tình sai để khoá người khác) hoặc web chậm kéo dài | Bảo khách đợi 15 phút hoặc đặt lại mật khẩu; gửi Claude 50 dòng cuối `server.log` |
| 15 | Mất mạng Internet | Web tắt từ ngoài; log: không kiểm tra được IP | Máy tự chạy lại khi có mạng | Mất quá 1 giờ | Gọi nhà mạng |
| 16 | Đẩy GitHub bị từ chối | Lệnh push báo lỗi xác thực | Không | Khi cần đẩy | Chạy `gh auth login` một lần |
