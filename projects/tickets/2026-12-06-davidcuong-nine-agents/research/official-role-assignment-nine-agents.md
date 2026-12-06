# Bảng phân vai theo quy trình, bản chín tác tử (đã thay bằng chín sổ, ba tác tử ngày 06/12/2026; bản hiện hành ở repo davidcuong `team/00-head/dispatch-table.md`)

Mỗi quy trình của bộ não cũ có đúng một ông chịu trách nhiệm trong bộ mới. Mã quy trình cũ chỉ để đối chiếu; bộ mới đặt tên quy trình theo thư mục của từng ông. Nguồn: `research/1-core-rules.md`. Phạm vi từng ông: `role-table.md`.

## Quy trình theo ông chịu trách nhiệm

| Ông chịu trách nhiệm | Quy trình của bộ cũ (mã cũ trong ngoặc) |
|---|---|
| Ông 1 Kết nối (01-connection) | Cập nhật não, đồng bộ GitHub (A1); cài bộ não lên thiết bị mới (A2); chạy ở mọi thiết bị và mọi AI (A12); giao việc cho Codex, Gemini, ChatGPT, NotebookLM (A14); nhận liên kết và tệp (B2); tổng hợp tin nhắn lúc 7:00 (E1); truy cập từ xa qua david.vn (E5) |
| Ông 2 Đàm phán (02-negotiation) | Hỏi lại khi chưa rõ, trình bốn phần (A7); lập bảng giao việc cho các ông (A9); đổi quy trình theo luật xác nhận hai lần (A16) |
| Ông 3 Marketing (03-marketing) | Lời văn tiếng Việt chuẩn (A13); cắt và tách video theo hướng (B4); render đoạn thử (B5, phần quyết định sản phẩm); khuôn dựng video duy nhất (B6); podcast thành video đồ hoạ (B7); đoạn nổi bật (B8); chữ và hình đóng gói (B10); sửa video theo góp ý (B13); intro thương hiệu (B14); kho hiệu ứng (B15); nhận diện kênh YouTube mới (B18); trang cuộn (C1); tạo ảnh (C3); thiết kế giao diện web (C6) |
| Ông 4 Bán hàng (04-sales) | Giao kết quả lên Drive và trang chờ đăng (A6); ghi nhận đã đăng (B11); quản lý trang Facebook qua Graph API (E4); đăng YouTube "4 phút mỗi ngày cùng David Cường" và TikTok @giaiphapchodoanhnhan |
| Ông 5 R&D (05-research-and-development) | Học thông tin mới vào bộ não (A5); nghiên cứu hình mẫu (A8); đóng năng lực thành quy trình (A15); tổng hợp nỗi đau khách hàng (A17); học từ video mẫu (B9); góp ý ứng dụng web (C4); xây ứng dụng web, phần chức năng (C5); trang thiết kế giải pháp (C8) |
| Ông 6 Điều hành (06-operations) | Phiếu việc (A10); đặt tên và đổi tên (A11); gom video và dọn máy (B16); điều khiển trình duyệt (C2); sửa dữ liệu ứng dụng giao việc (C7); bot Telegram, lịch tự chạy, trang xem kết quả (E3); chạy render và chép lời cho ông 3 |
| Ông 7 Tài chính (07-finance) | Quy trình mới: sổ nhập, xuất, tồn của từng lần giao việc (token, thời gian, mô hình); trải nghiệm thử công cụ và gói AI mới; sổ tiền thật của David Cường; hướng tài chính chỉ phân tích |
| Ông 8 Kinh doanh (08-business) | Nhìn lại tuần, tự học (A3); nâng cấp và dọn luật (A4); đóng gói sản phẩm bán (A18); lọc nội dung, phân hướng (B3); gom và đóng gói hằng đêm (E2); giữ cây quy trình, chọn quy trình cho mỗi việc |
| Ông 9 Chăm sóc khách hàng (09-customer-care) | Số liệu kênh sau 24 giờ và 7 ngày, hộp thư, bình luận (B12); nghiệm thu độc lập mọi sản phẩm của ông 3, 4, 5, 6; ghi góp ý của David Cường; thông tin khách để lại; đo số lượt David Cường phải sửa |

## Điểm bàn giao giữa hai ông

| Quy trình | Ông làm trước | Ông làm sau | Tệp bàn giao |
|---|---|---|---|
| Xử lý tài nguyên mới (B1) | Ông 8 lọc, quyết làm sản phẩm gì | Ông 3 dựng; ông 6 chạy render; ông 9 nghiệm thu; ông 4 làm gói đăng và giao | `decision.md` của ông 8 trong thư mục phiếu việc |
| Video kênh 4 phút (B17) | Ông 3 dựng, ông 9 nghiệm thu | Ông 4 tải lên, hẹn giờ, màn kết, ghim bình luận sau khi David Cường đồng ý bản cuối | `final-video.mp4` và gói đăng |
| Render đoạn thử (B5) | Ông 3 chọn đoạn và thông số | Ông 6 chạy lệnh render | lệnh render trong thư mục phiếu việc |
| Lời văn chuẩn (A13) | Ông 3 viết | Ông 6 chạy công cụ kiểm lời văn | báo cáo của công cụ kiểm |

## Tám chỉnh từ 15 hình mẫu đội tác tử

1. Mẫu đề bài năm ô khi trưởng phòng giao việc: mục tiêu, bối cảnh, dạng đầu ra, nguồn và công cụ, ranh giới.
2. Quy tắc co giãn: việc tuần tự giao một ông làm trọn; chỉ chia nhiều ông khi việc chia nhỏ được; không để ông 3 và ông 6 sửa cùng một tệp cùng lúc.
3. Đầu ra ghi thành tệp trong thư mục phiếu việc; ông chỉ trả đường dẫn và tóm tắt ngắn.
4. Mỗi ông có sổ bài học riêng (`lessons.md`), đọc đầu mỗi lần được gọi.
5. Thiếu dữ kiện thì ông trả câu hỏi cho trưởng phòng một lần, không tự đoán.
6. Ông 9 chạy sau mọi sản phẩm của ông 3, 4, 5, 6.
7. Ông 7 ghi token và thời gian của từng lần giao việc.
8. Giữ dạng tệp chữ trong repo, không phụ thuộc khung phần mềm của một nhà cung cấp.

Số chín ông chưa có căn cứ so sánh; đo lại sau hai tuần chạy thật (mốc: 5,5 lượt mỗi phiên, 929 lỗi công cụ trên 273 phiên).
