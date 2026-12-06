---
description: "Quy trình tạo lại dự án và công việc trên ứng dụng giao việc của đội bằng tài khoản David (mã C7): kiểm kê từng trang chi tiết, lập bảng bản mới bốn phần cho David duyệt, tạo việc có bước, huỷ việc cũ và dữ liệu thử bằng gõ phím thật, chụp ảnh trước và sau, ghi nhật ký thực thi; tách khỏi quy trình góp ý ứng dụng vì ở đây có gửi biểu mẫu thật."
---

# Tạo lại dự án và công việc trên ứng dụng giao việc (quy trình sửa dữ liệu ứng dụng giao việc, mã C7)

Viết thành quy trình ngày 06/12/2026 từ lần làm có phiếu chấm đạt ngày 04/12/2026 trên ứng dụng giao việc của đội Veltrix (phiếu và nhật ký ở bộ não Veltrix `projects/work-app-review/2026-12-04-rebuild-projects/`: `inventory.md`, `new-version-table.md`, `execution-log.md`). Quy trình góp ý ứng dụng web (mã C4) chỉ khảo sát và không gửi biểu mẫu thật; quy trình này thì thay đổi dữ liệu thật, nên có điểm duyệt bảng bản mới.

## Khi nào dùng

- David nói "tạo lại dự án", "tạo việc có bước cho đội", "huỷ việc cũ", "dọn dữ liệu thử" trên ứng dụng giao việc.
- Ứng dụng đổi luồng (ví dụ thêm bước cho công việc) và dữ liệu cũ cần chuyển sang luồng mới.

## Đầu vào

- Trình duyệt Claude in Chrome đã đăng nhập sẵn tài khoản David trên ứng dụng (AI không đăng nhập, không chạm mật khẩu hay mã xác thực).
- Danh sách việc David muốn giao (tên, người làm, hạn, các bước, dự án) và các việc cần huỷ hay giữ.

## Các bước

1. **Mở phiếu việc** trong bộ não đúng chủ: ứng dụng của công ty thì phiếu và nhật ký nằm ở bộ não Veltrix.
2. **Kiểm kê** mọi dự án và công việc bằng cách mở từng trang chi tiết, không chỉ đọc danh sách (việc đã xong nằm trong mục "Đã xong" của danh sách dự án; việc đã huỷ không hiện trong danh sách nào, nên lưu đường dẫn từng việc). Ghi vào `inventory.md`: mã, tên, người làm, hạn, trạng thái, có bước hay chưa, dự án.
3. **Lập bảng bản mới bốn phần** trong `new-version-table.md`: tạo dự án · tạo việc có bước · huỷ (kèm lý do) · giữ nguyên. Dự án còn việc đang chạy mà giao diện không sửa hay huỷ được dự án thì giữ dự án cũ và đặt việc mới vào đó. Giao David bảng này và chờ lời duyệt.
4. **Chụp ảnh trước** từng trang sẽ đổi vào `screenshots/` (chỉ giữ trên máy, không đẩy lên GitHub).
5. **Tạo dự án và công việc:** ô chữ điền bằng cách bấm vào ô rồi gõ phím thật; ô ngày và ô chọn điền bằng `form_input`. Tệp đính kèm tải từng tệp một, vì chọn nhiều tệp cùng lúc thì ứng dụng chỉ lưu tệp đầu mà không báo lỗi. Sau khi tạo, mở trang chi tiết kiểm các bước đã khoá và người nghiệm thu đúng.
6. **Huỷ việc:** bấm "Huỷ việc", tìm ô lý do bằng `find`, bấm vào ô rồi gõ phím thật (gán giá trị bằng mã trang không được ứng dụng ghi nhận), rồi bấm "Xác nhận huỷ"; tải lại trang để kiểm trạng thái "Đã huỷ".
7. **Việc đã Xong cần huỷ:** trang chỉ có nút "Mở lại". Chỉ làm khi David nói rõ "mở lại rồi huỷ": bấm "Mở lại", gõ lý do vào ô "Lý do mở lại", bấm "Mở lại công việc", tải lại trang, rồi huỷ như bước 6.
8. **Chụp ảnh sau** và ghi `execution-log.md`: bảng đã tạo (loại, tên, người làm, hạn, số bước, dự án), danh sách đã huỷ kèm lý do, phần không làm được và vì sao, điều thấy thêm về ứng dụng để đưa vào lượt góp ý sau theo quy trình góp ý ứng dụng web (mã C4).
9. **Giao David** nhật ký và câu soạn sẵn để David tự báo người làm bấm nhận việc.

## Điểm duyệt

- Bảng bản mới ở bước 3: David duyệt trước khi tạo hay huỷ bất kỳ thứ gì.
- Điểm chặn gửi tin, tài khoản và xoá: mỗi lần gửi biểu mẫu, huỷ việc nằm trong phạm vi bảng đã duyệt; việc ngoài bảng thì hỏi David trước. AI không nhắn người làm, David tự báo.
- Ứng dụng đòi đăng nhập hay mã xác thực thì dừng và báo David.

## Tiêu chí nghiệm thu

- Mọi dòng của bảng đã duyệt có kết quả trên ứng dụng, kiểm bằng trang chi tiết sau khi tải lại: việc mới đủ bước, đúng người làm, hạn, dự án; việc huỷ ở trạng thái "Đã huỷ" kèm lý do.
- Dòng không làm được ghi rõ lý do do giao diện, không bỏ qua im lặng.
- Có ảnh trước và sau cho mỗi trang đã đổi; `execution-log.md` đủ để người khác kiểm lại từng việc.

## Kiểm gì

- Đếm số dòng "Đã tạo" và "Đã huỷ" trong `execution-log.md` khớp số dòng tương ứng trong `new-version-table.md`.
- Mở ngẫu nhiên ba việc mới: thấy các bước đã khoá và người nghiệm thu là David.

## Lỗi hay gặp

- Gán giá trị bằng mã trang trông như đã điền nhưng ứng dụng không ghi nhận: luôn gõ phím thật vào ô chữ.
- Tải nhiều tệp đính kèm một lần chỉ lưu tệp đầu, không báo lỗi.
- Giao diện không sửa và không huỷ được dự án: tên và hạn dự án sai thì ghi vào bản góp ý cho bên làm ứng dụng, không cố sửa bằng cách khác.
