---
description: "Quy trình xây một ứng dụng web chạy trên máy theo đúng lõi David yêu cầu (mã C5): chốt lõi trước, bốn lớp mã, bài chạy thử trọn vòng, ảnh hai khung, soát độc lập tới Đạt."
---

# Xây ứng dụng web theo đúng lõi David yêu cầu (mã C5)

Quy trình này thành quy trình sau hai lần làm đạt phiếu chấm ngày 05/12/2026: nền tảng quy trình vận hành bản đầy đủ (`~/Documents/1-career/operations-system`) và bản gọn sáu phần (`~/Documents/1-career/four-steps-work`). Lần đầu David góp ý "quá thừa": bài học lớn nhất là chỉ xây đúng lõi David nói, không tự thêm chức năng.

## Khi nào dùng

David yêu cầu "tạo nền tảng", "làm app", "làm phần mềm" cho một cách làm việc cụ thể, và sản phẩm là ứng dụng web có đăng nhập, có dữ liệu.

## Đầu vào

Câu David mô tả lõi của ứng dụng; các luật trong bộ não liên quan tới lõi đó; ảnh chụp sản phẩm thật của hình mẫu cùng loại.

## Các bước

1. **Chốt lõi bằng lời David.** Viết lại lõi thành một danh sách luật đánh số, mỗi luật một câu. Chỉ đưa vào điều David đã nói; điều bộ não có mà David không nhắc trong yêu cầu này thì ghi vào mục "có thể thêm sau", không xây. Màn hình ngoài lõi chỉ được có đăng nhập, đăng ký, danh sách người và đổi mật khẩu.
2. **Mở trang theo dõi tiến độ chạy trên máy** để David xem trong lúc làm (`progress-viewer.py` của dự án mẫu).
3. **Chụp sản phẩm thật của hình mẫu** và ghi điều học được về bố cục.
4. **Viết mã thành bốn lớp:** dữ liệu, luật, máy chủ, giao diện. Mọi thay đổi dữ liệu đi qua lớp luật; lớp luật kiểm quyền và trạng thái rồi mới ghi. Dùng Python thư viện chuẩn và SQLite, không cài thêm gói. Mọi bảng có cột công ty và mọi truy vấn lọc theo công ty của người đang đăng nhập.
5. **Bảo mật nền:** mật khẩu băm có muối riêng; phiên trong cookie HttpOnly, SameSite=Lax; mọi biểu mẫu có mã chống giả mạo yêu cầu; mọi chữ người dùng nhập được thoát ký tự trước khi đưa vào trang; chỉ yêu cầu ghi mới mở giao dịch.
6. **Giao diện** theo nền thẩm mỹ của skill trang cuộn (`skills/scroll-page-design/references/design-taste.md`: sáu vai màu, một màu nhấn, thang khoảng cách gốc 4); tiếng Việt đủ dấu; có bố cục riêng cho điện thoại.
7. **Nạp công ty mẫu bằng chính các hàm luật**, mỗi trạng thái chính có một ví dụ. Mật khẩu mẫu sinh ngẫu nhiên, ghi vào tệp trong thư mục dữ liệu của dự án, không ghi vào khung trò chuyện.
8. **Viết bài chạy thử trọn vòng** đóng vai từng người qua giao diện web thật trên cơ sở dữ liệu tạm và cổng trống: mỗi luật ít nhất một điểm kiểm cho đường đúng và một điểm kiểm cho đường bị từ chối; thêm điểm kiểm cho đường "làm lại sau khi bị trả về", bấm lặp nút, công ty khác, người không có quyền.
9. **Chụp ảnh hai khung.** Chrome không giao diện có bề rộng tối thiểu 500 điểm ảnh, nên khung điện thoại chụp qua khung lồng rộng 390; kiểm thêm bằng trình duyệt thật rằng trang không tràn ngang.
10. **Soát độc lập** bằng Codex; Codex hết hạn mức thì giao một tác tử Claude độc lập cùng tệp yêu cầu. Tệp yêu cầu có định nghĩa lỗi nghiêm trọng, mục "điểm đã biết", và câu hỏi "có chức năng nào nằm ngoài lõi không". Sửa rồi soát lại tới khi lượt sau lần sửa cuối trả "Đạt".
11. **Bàn giao:** địa chỉ chạy trên máy, lệnh xem tài khoản mẫu, ảnh chụp, danh sách điều chưa có.

## Điểm duyệt

Không có điểm duyệt kế hoạch bốn phần. Điểm chặn gửi tin, tài khoản và xoá giữ nguyên: đưa ứng dụng lên máy chủ, mua tên miền, tạo tài khoản dịch vụ thì hỏi David trước. Tên sản phẩm và màu nhận diện của sản phẩm do David chốt.

## Tiêu chí nghiệm thu

- Mỗi luật của lõi có điểm kiểm trong bài chạy thử, và bài chạy thử đạt hết.
- Không có màn hình hay chức năng nào ngoài lõi, trừ đăng nhập, đăng ký, danh sách người, đổi mật khẩu.
- Có ảnh khung máy tính và khung điện thoại; trang không tràn ngang ở bề rộng 375.
- Lượt soát độc lập sau lần sửa cuối trả "Đạt".
- Mã sản phẩm, dữ liệu và mật khẩu mẫu không đưa lên GitHub của bộ não.

## Kiểm gì

Chạy `python3 -I tests/test_full_cycle.py` và `python3 -I tests/capture_screens.py` trong thư mục dự án; xem ảnh; đọc báo cáo của lượt soát độc lập.

## Lỗi hay gặp

- Tự thêm chức năng từ những luật khác trong bộ não mà David không nhắc: David trả lại vì "quá thừa".
- Bài thử tự viết chỉ đi đường thẳng, bỏ sót đường "bị trả lại rồi nộp lại" và bấm lặp nút.
- Kiểm mật khẩu và chờ bên trong giao dịch ghi làm khoá cơ sở dữ liệu khi nhiều người đăng nhập sai cùng lúc.
- Vòng lặp tạo ô nhập dùng điều kiện tự tăng, làm treo trang.
- Kiểm quyền theo tên chặng thay cho theo dữ liệu: một việc quay về chặng cũ (bị trả lại, mở vòng mới) vẫn mang dữ liệu của chặng sau, nên điều kiện "đang ở chặng đầu" mở ra đường vòng bỏ qua duyệt và nghiệm thu. Điều kiện phải hỏi thẳng dữ liệu (đã có kế hoạch chưa, vòng thứ mấy).
- Phần mềm có hai vai chuyển tay nhau: bài thử phải có điểm kiểm cho từng vai cố làm phần của vai kia ở từng chặng, và cho việc đổi người giữa chừng.
- Nhiều người cùng sửa một bản ghi: đặt một số phiên bản tăng sau mọi thay đổi (dùng trigger của cơ sở dữ liệu) và bắt mọi biểu mẫu của bản ghi đó mang số phiên bản ngay từ bản đầu. Dấu băm theo từng trường luôn sót ca (trùng dấu, nội dung quay về như cũ).
- Danh sách con sửa được (các bước của một việc): ghép theo mã của từng dòng, không ghép theo tên hay theo vị trí; hai dòng trùng tên hoặc đổi thứ tự sẽ nhận nhầm tiến độ của nhau.
- Máy chủ gửi phản hồi trước khi ghi xong cơ sở dữ liệu: giữ phản hồi lại và chỉ gửi sau khi giao dịch ghi hoàn tất; lấy khoá ghi trước rồi mới đọc phiên và quyền.
- Soát chéo nhiều lượt bằng hai AI: ghi các quy ước đã chốt và giới hạn của bản chạy trên máy vào mục "Điểm đã biết" của tệp yêu cầu soát. Thiếu mục này thì các lượt soát đề xuất hai hướng ngược nhau cho cùng một điểm và vòng sửa không dừng.
- Giao diện bản đầu chỉ đổi màu và phông nên David trả lại vì "quá cơ bản" (06/12/2026: "ứng dụng làm việc thì ít hiệu ứng là đúng, nhưng vẫn cần có thẩm mỹ đẹp"). Ứng dụng làm việc đẹp nhờ chi tiết, không nhờ hiệu ứng. Trước khi viết kiểu dáng, ghi một câu ý đồ (ai dùng, họ cần làm gì, cảm giác gì) và làm đủ các điểm sau:
  - Biểu tượng vẽ bằng nét cùng một độ dày cho điều hướng, nút và dấu trạng thái; không dùng ký tự thay biểu tượng.
  - Ảnh đại diện bằng chữ cái cho mọi chỗ hiện tên người.
  - Số liệu có sẵn thì hiện bằng hình: ô lọc có số đếm, vạch tiến độ trong danh sách, thanh tiến độ ở trang chi tiết.
  - Trang chi tiết chia hai cột: cột chính là nội dung, cột bên là người, hạn, tiến độ; phần đang cần làm được đánh dấu bằng màu nhấn.
  - Một màu chính, một màu nhấn chỉ cho điều đang chờ xử lý, màu trạng thái tách riêng; chiều sâu chỉ chọn một cách (đường viền mảnh hoặc bóng), không dùng cả hai.
  - Tiêu đề trang dùng chữ có chân của hệ thống, phần còn lại dùng chữ không chân; thang khoảng cách gốc 4 điểm ảnh.
  - Thẻ chỉ chứa biểu mẫu rộng tối đa khoảng 760 điểm ảnh; ô nhập cùng chiều cao.
  - Trên khung hẹp không ẩn nhãn của thanh tiến trình: chuyển nhãn xuống dưới vòng tròn.
  - Tên lớp trạng thái (`problem`, `result`, `current`, `done`) luôn viết kèm thành phần chứa nó, vì lớp dùng chung tên sẽ tô màu nhầm ở thành phần khác.
  - Nguồn nguyên tắc đã đọc: skill `interface-design` (kho GitHub `Dammyjay93/interface-design`) và `Impeccable` (kho GitHub `pbakaus/impeccable`). Hai skill này chưa cài vào bộ não, chờ David đồng ý.
