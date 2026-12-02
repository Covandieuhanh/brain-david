---
name: rule-image-ai-desktop-app
description: "Mọi việc giao ChatGPT (tạo ảnh, đọc thử) chạy trên trang ChatGPT trong trình duyệt tách biệt của AI, không đụng tới ứng dụng ChatGPT trên Mac, màn hình, chuột, bàn phím hay Chrome của David (riêng việc tải tệp lên thì dùng Claude in Chrome trong một thẻ riêng); không dùng được thì dừng, báo David, không làm thay bằng bản tạm (2026-12-02)"
metadata:
  type: feedback
---

Claude giao việc cho ChatGPT trên trang ChatGPT trong trình duyệt tách biệt của AI (Claude dùng trình duyệt có sẵn trong ứng dụng Claude). Claude không điều khiển ứng dụng ChatGPT trên Mac, không chiếm màn hình, chuột, bàn phím hay Chrome của David. Ngoại lệ: việc cần tải tệp lên ChatGPT (khung hình, ảnh mẫu) thì Claude dùng Claude in Chrome, vì trình duyệt có sẵn trong ứng dụng Claude không có lệnh tải tệp lên; Claude làm trong một thẻ riêng, không chiếm màn hình, chuột, bàn phím, không đụng thẻ khác của David, xong việc thì đóng thẻ (David xác nhận hai lần ngày 03/12/2026: "Dùng Chrome của David", "Xác nhận, ghi câu này"). Ảnh lấy về bằng địa chỉ ảnh trên trang, không qua hộp thoại lưu tệp hay bộ nhớ tạm của máy. Trang chưa đăng nhập hoặc không dùng được thì Claude dừng phần việc đó, báo David nguyên nhân; Claude không làm tiếp bằng bản tạm, ảnh nền tạm hay công cụ khác.

**Why:** 02/12/2026, khi làm lại ba kiểu thư mời hội thảo Veltrix: Claude in Chrome mất kết nối mà Claude vẫn dựng bố cục trên ảnh nền tạm (David: "làm bừa rồi, không dùng được tài khoản gpt sau lại vẫn làm thế"). Sau đó chuyển sang ứng dụng ChatGPT trên Mac, nhưng ứng dụng nhảy ra trước màn hình kể cả khi điều khiển ở chế độ chạy nền (thao tác thanh menu, phím gõ, hộp thoại lưu tệp đều cần ứng dụng nằm trước). David: "khi bạn làm việc thì tôi cũng có việc của tôi, nên nếu mà dùng máy tính khiến tôi không dùng được nữa thì không hoan nghênh cách này", rồi "chọn phương án nào tốt nhất mà không ảnh hưởng đến tôi" và xác nhận câu quy trình mới.

03/12/2026, khi làm ảnh bìa cho 17 reel Facebook: trình duyệt có sẵn trong ứng dụng Claude chặn cả bốn cách đưa khung hình lên ChatGPT (tải từ máy, nhúng trang, gán tệp, dán từ bộ nhớ tạm), nên David chọn và xác nhận ngoại lệ dùng Claude in Chrome cho việc tải tệp lên. Cũng ngày 03/12/2026, nhiều ảnh bìa ChatGPT vẽ lại cho các reel đó làm nhân vật biến thành người khác, nên David xác nhận hai lần: thumbnail và ảnh bìa video không gửi khung có người cho ChatGPT nữa; người thật giữ nguyên từ khung gốc, ChatGPT chỉ vẽ cảnh nền hoặc biểu tượng không có người, Claude ghép người và chữ (tiêu chuẩn đóng gói `skills/video-production/modules/15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa: người thật giữ nguyên từ khung gốc"). Ngoại lệ tải tệp lên vẫn dùng cho ảnh mẫu của các việc tạo ảnh khác.

**How to apply:** nguồn của luật: bảng phân vai đội AI `automation/ai-team/README.md`, dòng ChatGPT (trình duyệt tách biệt) ở bảng công cụ và mục "Tạo ảnh". Liên quan [[rule-telegram-autorun-sessions]].

Gốc: khối 2 (Hành động) của root-thinking.md — phần việc giao AI khác phải chạy đúng công cụ đã định và không làm gián đoạn việc của David; công cụ hỏng thì dừng và báo, không làm thay.
