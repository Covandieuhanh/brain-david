---
description: "Quy trình vận hành phễu hướng A (Zoom chẩn đoán dẫn tới hợp đồng giải pháp Veltrix), David chọn 05/12/2026: giai đoạn chuẩn bị một lần, vòng tuần (danh sách quay, câu trả lời soạn sẵn cho người nhắn số hoá, bảng chỉ số thứ 6), vòng Zoom hai tuần một lần, vòng chẩn đoán và báo giá; mỗi bước ghi ai làm, giờ chạy, đầu ra, điều kiện xong; bước của AI chạy bằng phiên lịch tự chạy, bước của David nhắc qua bot."
---

# Quy trình vận hành phễu hướng A: Zoom chẩn đoán dẫn tới hợp đồng giải pháp

David chọn hướng A ngày 05/12/2026: *"làm hướng a chuẩn đấy"*. Kế hoạch và lý do: [kế hoạch sửa điểm yếu và phễu ra tiền](channel-sales-funnel-plan.md). Quy trình này là lần chạy đầu tiên, ghi ở [sổ việc phát sinh](new-task-log.md); chạy trọn một vòng Zoom mà phiếu chấm đạt thì đưa vào cây quy trình `process-tree.md`.

## Khi nào dùng

- Mọi việc vận hành phễu từ nội dung tới hợp đồng giải pháp Veltrix: soạn danh sách quay, soạn câu trả lời cho người nhắn "số hoá", chuẩn bị và tổng kết buổi Zoom, chuẩn bị buổi tư vấn thiết kế giải pháp, theo dõi báo giá, bảng chỉ số.
- Phiên lịch tự chạy có tên bắt đầu bằng `funnel-` làm đúng bước của quy trình này.

## Đầu vào

- Kế hoạch đã duyệt: `projects/channel-sales-funnel-plan.md`.
- Tin nhắn đã tổng hợp mỗi sáng: `~/Documents/2-personal/notebook-bot/messages/digest-YYYY-MM-DD.md` (quy trình tổng hợp tin, mã E1).
- Bình luận trang Facebook chuyển cho David (quy trình quản lý trang Facebook, mã E4).
- Thư mục làm việc của phễu, ngoài repo vì có dữ liệu khách: `~/Documents/1-career/channel-funnel/`:
  - `funnel-metrics.md`: bảng chỉ số tuần và danh sách khách (tên, nguồn đầu tiên, tầng đang đứng, việc tiếp theo, hạn).
  - `materials/`: cách gửi phiếu tư vấn thiết kế giải pháp, bản quà "Hồ sơ vận hành số", câu trả lời mẫu, phiếu 5 câu hỏi, mẫu bài, hồ sơ TikTok.
  - `weekly/YYYY-MM-DD/`: danh sách quay, câu trả lời soạn sẵn, báo cáo chỉ số của tuần.
  - `session/YYYY-MM-DD/`: buổi Zoom, gồm kịch bản, slide, câu mời, tin nhắc, tổng kết buổi.
  - `diagnosis/<tên khách>/`: phiếu tư vấn thiết kế giải pháp khách gửi, phiếu chuẩn bị, tóm tắt vấn đề, mẫu đề xuất.

## Các bước

### Giai đoạn chuẩn bị (một lần, 06/12 – 20/12/2026)

| Bước | Ai làm | Khi nào | Làm gì | Xong khi |
|---|---|---|---|---|
| Chuẩn bị 1 | David | 06/12 – 09/12 | Chọn 3 ngành, chốt màu nhận diện, hỏi anh Mạnh về báo giá, hợp đồng, thu tiền và phí của David, tạo tài khoản TikTok, chốt giờ buổi Zoom đầu | đủ năm việc trong sổ việc của bot được đánh dấu xong |
| Chuẩn bị 2 | AI (phiên lịch `funnel-setup-materials`) | 07/12 07:40 | Soạn vào `materials/`: hồ sơ tài khoản TikTok (tên, giới thiệu, ảnh đại diện), cách gửi phiếu tư vấn thiết kế giải pháp cho khách (phiếu là trang thiết kế giải pháp `automation/solution-designer/`, không soạn phiếu mới; khi trang chưa mở ra Internet thì David gửi khách đúng các câu hỏi của trang qua Zalo, AI nhập câu trả lời vào trang trên máy để lấy gợi ý), bản quà "Hồ sơ vận hành số" từ quy trình năng lực Hồ sơ vận hành số (`projects/capability-packages/1-operations-profile/`), câu trả lời mẫu cho người nhắn "số hoá" (bình luận TikTok, tin nhắn trang, Zalo), phiếu 5 câu hỏi nghiên cứu khách cho hội thảo, mẫu bài trang Facebook có lời mời "số hoá", bảng `funnel-metrics.md` trống. David chưa chọn 3 ngành thì dùng 3 ngành đề xuất | đủ các tệp kể trên có trong `materials/`, gồm bản quà, báo David qua bot |
| Chuẩn bị 3 | David | 10/12 và 12/12 | Duyệt cách gửi phiếu tư vấn thiết kế giải pháp, mẫu bài, phiếu 5 câu hỏi | David nói duyệt hoặc góp ý; góp ý thì AI sửa trong ngày |
| Chuẩn bị 4 | David | 13/12 | Hội thảo: phát phiếu 5 câu hỏi, quay lại buổi, xin người dự đồng ý cho liên hệ lại | có video và phiếu trả lời |
| Chuẩn bị 5 | AI (khi David gửi video hội thảo) | từ 14/12 | Cắt clip theo quy trình cắt clip nổi bật (mã B8), tổng hợp câu trả lời phiếu 5 câu hỏi thành danh sách nỗi đau theo lời khách vào `materials/pain-list.md` | clip có gói đăng; danh sách nỗi đau có ít nhất 5 dòng lời khách |

### Vòng tuần (lịch chạy từ 06/12/2026; báo cáo chỉ số đầu tiên 11/12 là mốc số 0)

| Bước | Ai làm | Khi nào | Làm gì | Xong khi |
|---|---|---|---|---|
| Tuần 1 | AI (phiên lịch `funnel-weekly-shot-list`) | Chủ nhật 20:00 | Đọc danh sách nỗi đau, việc thật của Veltrix trong tuần (bộ não công ty), số liệu tuần trước; soạn 1–2 việc thật nên quay (cảnh, câu hỏi gợi ý, độ dài) và lịch đăng tuần cho TikTok 3–5 clip, Reels 3 clip, trang Facebook theo lô bài; lưu `weekly/<ngày thứ 2>/shot-list.md`, gửi David qua bot | David nhận danh sách trước 21:00 Chủ nhật |
| Tuần 2 | David | thứ 2 09:00 | Quay 1–2 việc thật theo danh sách, bỏ tệp vào thư mục video gốc | có tệp video gốc |
| Tuần 3 | AI | trong tuần | Dựng clip theo quy trình dựng video (mã B6) và quy trình cắt clip nổi bật (mã B8), mỗi clip kết bằng lời mời "số hoá"; hẹn giờ trang Facebook theo quy trình quản lý trang Facebook (mã E4); TikTok: AI tự tải lên rồi đăng hoặc hẹn giờ qua TikTok Studio theo luật đăng kênh TikTok @giaiphapchodoanhnhan (David xác nhận hai lần 05/12/2026), chỉ sau khi David xem bản cuối và nói đồng ý cho đúng video đó | clip đạt phiếu, có gói đăng |
| Tuần 4 | AI (phiên lịch `funnel-reply-draft`) | mỗi ngày 11:30 | Đọc bản tổng hợp tin sáng nay và bình luận trang đã chuyển David; lọc người nhắn hoặc bình luận "số hoá", người hỏi giá, người hỏi dịch vụ; với mỗi người soạn một câu trả lời theo câu mẫu (gửi số Zalo và quà "Hồ sơ vận hành số", mời làm phiếu tư vấn thiết kế giải pháp, mời Zoom gần nhất, hẹn buổi tư vấn thiết kế giải pháp khi đã gửi phiếu); thêm người mới vào danh sách khách trong `funnel-metrics.md`; gửi David một tin gọn qua bot. Không có ai thì không gửi tin | tin gửi David trước 12:00, danh sách khách cập nhật |
| Tuần 5 | David | mỗi ngày 12:00 | Tự gửi câu trả lời, quà "Hồ sơ vận hành số", phiếu tư vấn thiết kế giải pháp, lời mời; hẹn buổi tư vấn thiết kế giải pháp | David trả lời bot "đã gửi" hoặc sửa câu |
| Tuần 6 | AI (phiên lịch `funnel-weekly-metrics`) | thứ 6 08:00 | Đếm năm tầng của tuần (người nhắn "số hoá", người dự Zoom, buổi tư vấn thiết kế giải pháp, hợp đồng đã ký, tiền đã thu) theo nguồn khách; so với mục tiêu ít nhất 3 người nhắn mỗi tuần từ 21/12; chỉ ra một nút nghẽn và một việc sửa cho tuần sau; lưu `weekly/<ngày>/metrics-report.md`, cập nhật bảng, gửi David | báo cáo có đủ năm tầng và một việc sửa |
| Tuần 7 | David | thứ 6 09:00 | Xem bảng chỉ số trong buổi tổng kết tuần, chọn giữ hay đổi việc sửa | David trả lời bot |

### Vòng Zoom (hai tuần một lần, buổi đầu 23/12/2026 lúc 20:30 nếu David chốt giờ này)

| Bước | Ai làm | Khi nào | Làm gì | Xong khi |
|---|---|---|---|---|
| Zoom 1 | AI (phiên lịch `funnel-session-plan`) | 7 ngày trước buổi | Soạn kịch bản 60 phút từ slide hội thảo Veltrix (vấn đề thật, khung ba phạm trù, làm mẫu chẩn đoán một doanh nghiệp, mời đặt buổi tư vấn thiết kế giải pháp), slide, câu mời cho người quen và người dự hội thảo, câu đăng trên trang, tin nhắc trước một ngày và trước một giờ; lưu `session/<ngày buổi>/`, gửi David | đủ năm tệp trong thư mục buổi |
| Zoom 2 | David | 3–7 ngày trước buổi | Tạo phòng Zoom, tự gửi lời mời | David báo số người đã mời |
| Zoom 3 | David | trước một ngày và trước một giờ | Tự gửi tin nhắc (AI đã soạn sẵn) | tin đã gửi |
| Zoom 4 | David | giờ buổi | Dẫn buổi, ghi hình, cuối buổi mời đặt buổi tư vấn thiết kế giải pháp 30 phút | có bản ghi hình |
| Zoom 5 | AI | sáng hôm sau, trong phiên `funnel-reply-draft` | Ghi số người dự, người muốn đặt buổi tư vấn thiết kế giải pháp vào bảng; soạn câu cảm ơn và câu hẹn buổi tư vấn thiết kế giải pháp cho từng người; cắt 2–3 clip từ bản ghi hình nếu David gửi | câu soạn sẵn gửi David trước 12:00 |

### Vòng chẩn đoán và báo giá (theo từng khách)

| Bước | Ai làm | Khi nào | Làm gì | Xong khi |
|---|---|---|---|---|
| Chẩn đoán 1 | AI | ngay khi khách gửi phiếu tư vấn thiết kế giải pháp (phát hiện trong phiên `funnel-reply-draft`) | Soạn phiếu chuẩn bị buổi tư vấn thiết kế giải pháp: điểm yếu nhất theo ba phạm trù, ba câu hỏi đào sâu, giải pháp khớp trong chín giải pháp, kèm giải pháp đi kèm theo cặp hình và bóng (`projects/capability-packages/nine-number-solutions/README.md`); lưu `diagnosis/<tên khách>/` | phiếu có trước buổi ít nhất một ngày |
| Chẩn đoán 2 | David | giờ hẹn | Làm buổi tư vấn thiết kế giải pháp 30 phút | David ghi vài dòng hoặc gửi ghi âm |
| Chẩn đoán 3 | AI | trong ngày sau buổi | Viết tóm tắt vấn đề và mẫu đề xuất (vấn đề, giải pháp, phạm vi, người Veltrix phụ trách) để David chuyển người Veltrix phụ trách báo giá; ghi hạn báo giá 3 ngày vào bảng | mẫu đề xuất có trong thư mục khách |
| Chẩn đoán 4 | David và người Veltrix phụ trách | trong 3 ngày | Gửi báo giá, chốt hợp đồng, thu khoản đầu tiên; Veltrix chuyển phí cho David | bảng ghi hợp đồng đã ký, tiền khách đã trả, phí David đã nhận |
| Chẩn đoán 5 | AI | trong phiên `funnel-weekly-metrics` | Khách quá hạn phản hồi thì soạn câu hỏi thăm để David tự gửi; khách chưa sẵn sàng thì đề xuất gói đóng sẵn dùng thử (hướng B) nếu Veltrix đã có bảng giá | mỗi khách đang mở có việc tiếp theo và hạn |

### Bàn giao theo sự kiện (bước không có giờ cố định)

| Sự kiện | David bàn giao thế nào | Ai làm tiếp |
|---|---|---|
| David góp ý tài liệu phễu | nhắn trong phiên Claude hoặc bot | phiên nhận góp ý sửa trong ngày theo quy trình này |
| Có video hội thảo, việc thật vừa quay, bản ghi hình Zoom | bỏ tệp vào thư mục video gốc hoặc gửi đường dẫn | quy trình xử lý tài nguyên mới (mã B1) rồi quy trình cắt clip nổi bật (mã B8); clip phễu kết bằng lời mời "số hoá" |
| Phiếu 5 câu hỏi của hội thảo | chụp ảnh hoặc gửi tệp vào `materials/workshop-answers/` | phiên `funnel-weekly-metrics` gần nhất cập nhật `materials/pain-list.md` |
| Danh sách người dự Zoom | chép từ Zoom vào `session/<ngày buổi>/attendees.md` hoặc nhắn bot | phiên `funnel-reply-draft` sáng hôm sau |
| Khách gửi phiếu tư vấn thiết kế giải pháp qua Zalo | có trong bản tổng hợp tin sáng; tệp ảnh thì lưu vào `diagnosis/<tên khách>/` | phiên `funnel-reply-draft` làm bước "Chẩn đoán 1" |
| Ghi chú hoặc ghi âm sau buổi tư vấn thiết kế giải pháp | lưu `diagnosis/<tên khách>/notes.md` hoặc tệp ghi âm cùng thư mục | phiên `funnel-reply-draft` hôm sau làm bước "Chẩn đoán 3" (thư mục có ghi chú mà chưa có `proposal.md`) |
| Người bình luận "số hoá" trên TikTok | David tự trả lời ngay bằng câu mẫu trong `materials/`, mời nhắn Zalo để nhận quà "Hồ sơ vận hành số"; AI chưa đọc được TikTok | người đó nhắn Zalo thì vào bản tổng hợp tin |

## Điểm duyệt

- Điểm chặn gửi tin, tài khoản và xoá: AI không nhắn tin, không mời, không trả lời người nhắn, không gửi báo giá thay David; AI chỉ soạn sẵn câu, David tự gửi. AI không tạo tài khoản, không tạo phòng Zoom.
- Trang Facebook: AI hẹn giờ bài và trả lời bình luận thường theo quy trình quản lý trang Facebook (mã E4); bình luận "số hoá", hỏi giá, hỏi dịch vụ thì chuyển David kèm câu soạn sẵn.
- TikTok: AI tự tải lên rồi đăng hoặc hẹn giờ qua TikTok Studio theo luật đăng kênh TikTok @giaiphapchodoanhnhan (David xác nhận hai lần 05/12/2026), chỉ sau khi David xem bản cuối và nói đồng ý cho đúng video đó; AI không trả lời bình luận, không nhắn tin trên TikTok.
- Giá: AI không tự đặt giá giải pháp; giá lấy từ người Veltrix phụ trách báo giá.
- Đổi giờ buổi Zoom: David báo giờ mới thì AI dời các dòng lịch `funnel-session-plan` và lời nhắc của buổi đó.

## Tiêu chí nghiệm thu

- Mỗi tuần có đủ ba đầu ra của AI: danh sách quay (Chủ nhật), câu trả lời soạn sẵn mỗi ngày có người nhắn, báo cáo chỉ số (thứ 6).
- Mỗi buổi Zoom có đủ kịch bản, slide, câu mời, hai tin nhắc trước buổi 7 ngày, và tổng kết sáng hôm sau.
- Mỗi khách trong `funnel-metrics.md` có nguồn đầu tiên, tầng đang đứng, việc tiếp theo và hạn.
- Không có tin nào gửi tới người khác mà không qua tay David.
- Mốc 05/03/2027: có ít nhất một hợp đồng qua phễu mà khách đã trả khoản đầu tiên và David đã nhận phần phí của mình; chưa có thì quay lại kế hoạch theo vòng kết quả hoặc vấn đề.

## Lỗi hay gặp

- Bản tổng hợp tin sáng chưa có (Zalo đòi đăng nhập lại): phiên `funnel-reply-draft` vẫn đọc bình luận trang và ghi trong tin gửi David là thiếu nguồn nào.
- David chưa chốt quyết định ở giai đoạn chuẩn bị: AI dùng phương án đề xuất trong kế hoạch, ghi rõ "đang dùng đề xuất" để David sửa sau.
