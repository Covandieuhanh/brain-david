---
description: "Quy trình góp ý một ứng dụng web theo quy trình bốn bước của David (mã C4): khảo sát mọi trang ở khung máy tính và điện thoại, đối chiếu bốn bước, bảng lỗi có cách tái hiện, đề xuất tinh gọn, hướng dẫn dùng theo vai, Codex soát, PDF khổ giấy 210 × 297 milimét; dùng lại cho lượt khảo sát lại sau mỗi bản cập nhật."
---

# Góp ý ứng dụng web theo quy trình bốn bước (mã C4)

Quy trình này thành quy trình sau hai lần làm đạt phiếu chấm: bản góp ý ứng dụng VELTRIX WORK ngày 30/11/2026 và lượt khảo sát lại sau bản cập nhật ngày 03/12/2026. Dự án mẫu và bài học chi tiết nằm ở bộ não công ty: `brain-veltrix/projects/work-app-review/README.md`. Ứng dụng của công ty Veltrix thì kết quả ghi vào bộ não công ty, không ghi vào bộ não này.

Mục tiêu: ứng dụng chạy đúng quy trình bốn bước của David (Dự án là Mục tiêu, Công việc là Kế hoạch, Các bước là Quy trình, Thực thi là nộp kết quả, báo vấn đề, nghiệm thu), đơn giản tới mức người mới không cần hướng dẫn vẫn dùng được.

## Các bước

1. Mở phiếu việc của quy trình góp ý ứng dụng web (mã C4) trong thư mục dự án: `python3 -I automation/work-ticket/work-ticket.py open C4 <thư mục>`.
2. Đọc quy ước đã chốt và bản góp ý trước (nếu có) để biết chuẩn đối chiếu.
3. (Thử chéo hai tài khoản: xem mục biến thể bên dưới.) Dùng trình duyệt đã đăng nhập (quy trình điều khiển trình duyệt, mã C2), đi hết mọi trang ở khung máy tính 1440 điểm ảnh và khung điện thoại 375 điểm ảnh; chụp ảnh sau khi trang tải xong 2 đến 3 giây. Không gửi biểu mẫu, không sửa dữ liệu thật. Lấy đường dẫn liên kết bằng đọc cây trang rồi mở trực tiếp, không bấm theo toạ độ đoán.
4. Kiểm lỗi kỹ thuật: ảnh và tệp đính kèm có tải được không (đọc đường dẫn ảnh, kích thước ảnh thật), số liệu cùng một chỉ tiêu ở các trang có khớp nhau không, ai thấy nút duyệt của khoản do chính mình tạo.
5. Viết báo cáo HTML gồm: (a) bảng "đề xuất cũ · hiện trạng · đã sửa / sửa một phần / chưa sửa", con số tóm tắt khớp số dòng; (b) bảng đối chiếu bốn bước; (c) bảng lỗi xếp mức Nặng, Vừa, Nhẹ, mỗi lỗi có cách tái hiện và cách sửa; (d) đề xuất tinh gọn, tách rõ phần sửa cho đúng quy ước đã chốt và phần đề xuất mới ghi "Đề xuất mới, David chốt"; (e) hướng dẫn dùng ngắn theo vai, chỉ dùng nút ứng dụng đang có; (f) ảnh khảo sát. Ẩn tên thành viên trong chữ.
6. Nhờ Codex soát chỉ đọc bằng `automation/ai-team/codex-review.sh`, yêu cầu đối chiếu quy ước và bản cũ; kiểm từng phát hiện, sửa, lặp tới khi Codex trả "Đạt".
7. Xuất PDF khổ giấy 210 × 297 milimét bằng Chrome chạy ngầm với `--print-to-pdf`. Luật giao diện hẹp phải viết `@media screen and (max-width:…)`, nếu không khung in khổ giấy 210 × 297 milimét bị nhận là khung điện thoại và số trang tăng gấp đôi. Kiểm số trang và chụp tài liệu ở khung rộng.
8. Gửi PDF cho David; David tự chuyển cho đối tác phát triển và đội. AI không gửi đối tác, không sửa mã nguồn của ứng dụng.
9. Trước khi đẩy GitHub, chạy `git check-ignore -v` cho mọi ảnh và PDF mới, kể cả trong thư mục con (mẫu bỏ qua `**/*.pdf` và `**/screenshots/`); ghi dòng vào README dự án, báo cáo trạng thái, rồi đẩy.

## Biến thể thử chéo hai tài khoản (dùng lần đầu 04/12/2026)

Dùng khi David muốn kiểm cả luồng làm việc thật giữa cấp trên và cấp dưới, không chỉ xem giao diện. Khác các bước trên ở chỗ:

- Hai trình duyệt, mỗi trình duyệt một tài khoản: tài khoản cấp lãnh đạo ở Chrome của David, tài khoản cấp nhân viên ở trình duyệt trong app; David tự đăng nhập, AI không gõ mật khẩu.
- Luồng Công việc giữa hai tài khoản: AI được tạo dữ liệu thử có tên bắt đầu bằng chữ "Thử" và bấm gửi, duyệt, nghiệm thu giữa hai tài khoản. Các tính năng phụ (ví dụ Đi thị trường, khoản chi, gặp đột xuất): AI chỉ mở từng màn hình, đọc nút và luồng, không bấm gửi, không nhập dữ liệu thử hay dữ liệu thật (David xác nhận hai lần 04/12/2026). AI không sửa hay xoá dữ liệu thật của người khác, không cấp quyền cho tài khoản (cấp quyền là thao tác tài khoản, phải hỏi David).
- Mỗi luồng ghi vào `checks/test-log.md` theo thứ tự: ai bấm gì, trạng thái trước và sau, ảnh minh chứng; đủ bốn luồng: cấp trên giao việc, nhân viên tự tạo việc lẻ, cấp trên tự giao cho mình, nghiệm thu dự án; cộng phần xem luồng của các tính năng phụ (ví dụ đi thị trường, khoản chi).
- Báo cáo có thêm mục danh sách dữ liệu thử và mục "điểm nhờ lãnh đạo kiểm bằng tài khoản khác" cho phần hai tài khoản không thấy được.
- Sau báo cáo đầy đủ, làm hai bản rút gọn mỗi bản khoảng hai trang giấy in trong thư mục `short-versions/`: bản góp ý gửi cấp trên chỉ gồm chỗ chưa đúng (quy trình bốn bước đứng đầu, quy tắc mới ghi "Đề xuất thêm", phần chưa thử được ghi thành điểm nhờ cấp trên kiểm), và bản hướng dẫn nhân viên chỉ dùng nút đã thấy trong lượt thử, viết theo quy ước đã chốt, nhãn dễ hiểu nhầm có bảng giải nghĩa. Codex soát cả hai tới "Đạt".
- Bản góp ý gửi cấp trên viết thành thẻ để bên làm ứng dụng chỉ việc làm, không phải hỏi lại David (David 04/12/2026): mỗi thẻ ghi bước trong quy trình bốn bước, hiện trạng, sửa ở đâu (trang, khối, nút), sửa thành, cách kiểm (đúng tài khoản, đúng vai, cả trường hợp huỷ và trường hợp bị chặn), kèm hình chụp đúng chỗ cần sửa. Điểm thuộc quy trình bốn bước chỉ viết theo quy ước đã chốt; lỗi khác chỉ ghi kết quả cần đạt, cách làm do bên làm ứng dụng chọn; điểm cần tài khoản khác để kiểm đưa vào mục "Nhờ anh kiểm thêm" và chỉ yêu cầu ghi lại kết quả, không viết câu chờ David chốt. Bản in cho thẻ được ngắt giữa trang (`break-inside:auto`), chỉ giữ liền từng mục và hình, nếu không số trang tăng gấp rưỡi.
- Cuối việc hỏi David giữ hay xoá dữ liệu thử; chưa có lời David thì giữ nguyên.

## Tiêu chí nghiệm thu

- Đi đủ mọi trang ở hai khung, có ảnh cho mỗi kết luận quan trọng.
- Mỗi lỗi có cách tái hiện; con số tóm tắt khớp số dòng của bảng.
- Không câu nào mâu thuẫn quy ước đã chốt; đề xuất mới có nhãn chờ David chốt.
- Codex lượt cuối "Đạt"; PDF đủ ảnh, không trang trắng, không ảnh phóng sai cỡ.
- Ảnh và PDF có tên thành viên không lên GitHub.
