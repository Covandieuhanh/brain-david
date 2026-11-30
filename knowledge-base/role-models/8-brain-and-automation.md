---
description: "Hình mẫu mục lớn 8 — bộ não và tự động hoá: trợ lý AI tự học, tổ chức tri thức cá nhân, tư duy gốc (cách các bộ óc hàng đầu suy nghĩ, học, giải quyết vấn đề)."
---

# 8. Bộ não và tự động hoá

Luật bản đồ: [README](README.md).

## 8.1 Trợ lý AI tự học 🟡
| Hình mẫu | Bằng chứng | Học được | Đã dùng |
|---|---|---|---|
| Hermes (tác tử AI tự học) | chưa đo | vòng tự học, `/learn` biến một việc vừa làm thành skill | `../../skills/continuous-learning/SKILL.md` Việc 1, Việc 3 |

## 8.2 Tổ chức tri thức cá nhân 🟡
| Hình mẫu | Bằng chứng | Học được | Đã dùng |
|---|---|---|---|
| Niklas Luhmann (quốc tế) · hộp ghi chú liên kết với nhau · [phiếu 5](../../references/root-thinking/learning-sheet.md) | khoảng 70 sách, gần 400 bài nghiên cứu; hộp khoảng 90.000 tấm (Đại học Bielefeld) | mỗi ý một tấm bằng lời mình; ý mới luôn liên kết với ý cũ; tri thức phát triển nhờ liên kết | `../root-thinking.md` khối 3, `../link-conventions.md` |

Luật hiện hành: `../knowledge-axis.md`, `../link-conventions.md`. Cần thêm ít nhất 4 hình mẫu nữa.

## 8.4 Thư ký, trợ lý điều hành ✅
Dùng để đánh giá bot Sổ nhớ (`../../automation/notebook-bot/`). Nghiên cứu 28/11/2026, 6 hình mẫu.

| Hình mẫu | Bằng chứng | Học được | Đã dùng |
|---|---|---|---|
| David Allen, Getting Things Done (quốc tế) · [trang chính thức](https://gettingthingsdone.com/books/) · [bảng nhìn lại tuần](https://gettingthingsdone.com/wp-content/uploads/2014/10/2016-GTD-Weekly-Review-.pdf) | sách 2001, tạp chí Time 2007 gọi là sách kinh doanh tự giúp của thời đại; nguồn phụ ghi bán hàng triệu bản (chưa kiểm) | hệ thống phải **đáng tin tuyệt đối** (ghi hụt một lần là người dùng quay về nhớ trong đầu); **nhìn lại tuần** đưa mọi hộp về 0, dọn việc cũ | bot Sổ nhớ: hộp thư ghi nguyên văn; nhìn lại tuần; tổng hợp tin: việc cần làm phải có kết quả xác nhận (dòng "Kết quả xác nhận việc đã hoàn thành"), việc im lặng quá 3 ngày chờ nhìn lại tuần hỏi; nhìn lại tuần tối Chủ nhật đủ ba giai đoạn của bảng nhìn lại tuần (làm trống · cập nhật · sáng tạo: hộp thư về 0, lịch tuần qua và 14 ngày tới, danh sách chờ người khác, dự án phải có bước kế tiếp, ý để sau) kèm báo cáo công việc trong tuần đọc từ nhật ký mọi phiên của các AI (01/12) |
| Athena, dịch vụ trợ lý điều hành (quốc tế) · [cách làm](https://athena.com/how-it-works) · [câu hỏi thường gặp](https://grouse-bird-bmrg.squarespace.com/faqs) · [tài liệu sở thích](https://www.athena.com/blog/posts/why-preference-documents-are-an-effective-delegation-tool) | tự công bố hơn 3.000 lãnh đạo dùng, khoảng 40 quy trình giao việc mẫu (chưa kiểm độc lập) | trợ lý **dọn hộp thư trước giờ chủ làm việc rồi báo đầu ngày**; mỗi loại việc một **quy trình mẫu**; **tài liệu sở thích** của chủ (giờ giấc, cách trình bày, ai ưu tiên) | tóm tắt 7 giờ sáng; mỗi loại việc một quy trình con trong `bot-rules/`; tài liệu sở thích `interests.md` trong sổ nhớ (giờ giấc, cách trình bày, quyền tự quyết), bot đọc trước khi tự gửi tin |
| Văn phòng Thư ký Nhà Trắng, Staff Secretary (quốc tế) · [Wikipedia](https://en.wikipedia.org/wiki/White_House_Office_of_the_Staff_Secretary) · [White House Transition Project](https://www.whitehousetransitionproject.org/wp-content/uploads/2024/03/WHTP-22-Staff-Secretary.pdf) | chức danh có từ 1953, mọi văn bản tới Tổng thống phải qua văn phòng này | **điều tiết dòng thông tin**: đủ, đúng lúc, không quá tải; tóm gọn và **làm sắc vấn đề cần quyết**; quyết xong thì báo lại mọi bên | tin 📬 đánh số; mọi tin có số `#N`, dòng "Anh cần quyết" đứng đầu; tin máy chia ba loại, sự cố tự xử lý chỉ vào dòng `Máy:` của tóm tắt sáng; mỗi việc cần quyết có lựa chọn, hệ quả và đề xuất của thư ký; David quyết xong thì thư ký soạn câu báo lại từng người đang chờ, gửi sau khi David duyệt (01/12) |
| Bonnie Low-Kramen, Be the Ultimate Assistant (quốc tế) · [Wikipedia](https://en.wikipedia.org/wiki/Bonnie_Low-Kramen) | 25 năm trợ lý cho diễn viên đoạt Oscar Olympia Dukakis; sách bán chạy trên Amazon (tự xuất bản 2004) | **đoán trước nhu cầu**: chuẩn bị trước khi được hỏi (buổi gặp, chuyến đi, người sắp gặp) | tối hôm trước gửi phiếu chuẩn bị hẹn (`[CHUAN-BI-HEN]`); tóm tắt sáng có phần "Chuẩn bị trước" cho 7 ngày tới: hạn chót cần bắt đầu, khoản tiền định kỳ, sinh nhật và dịp của người thân, người chờ David trả lời quá 2 ngày (01/12) |
| Tim Ferriss, The 4-Hour Workweek (quốc tế) · [tóm tắt luật thuê trợ lý](https://mytasker.com/blog/tim-ferris-4-hour-workweek-va-hiring-rules) | sách bán chạy; luật 100/400 USD (nguồn phụ) | **giao quyền tự quyết bằng văn bản có hạn mức** (dưới mức thì tự xử lý, không hỏi), nới dần khi tin tưởng | lằn ranh bot; tự đánh dấu xong việc từ 28/11; bảng giao quyền ba mức bằng văn bản `automation/notebook-bot/bot-rules/delegated-authority.md` (tự làm · làm sau khi duyệt · không bao giờ), nới quyền khi 5 lần duyệt nguyên văn liên tiếp và David xác nhận hai lần, thu hẹp ngay khi David báo sai; gửi tin chỉ khi David "duyệt <số>" từng câu (01/12) |
| IAAP, chứng chỉ CAP (quốc tế) · [trang chứng chỉ](https://iaap-hq.org/page/CAP_Certification) · [sổ tay 2024](https://cdn.ymaws.com/www.iaap-hq.org/resource/resmgr/docs/certification_pdf/cap_certhandbook_2024.pdf) | chuẩn nghề quốc tế, 6 nhóm năng lực từ khảo sát công việc thực tế | thư ký được đánh giá bằng **kết quả đo được**; giao tiếp và tài liệu chiếm 16% đề thi | nhìn lại tuần có dòng chất lượng thư ký: năm số của `measure-bot.py` (tin nhận, lỗi, từ chối quyền, độ trễ, việc quá hạn) cộng số câu David duyệt nguyên văn và số câu David sửa (01/12) |

Điểm chung: (1) hệ thống đáng tin tuyệt đối; (2) chủ động trước, báo gọn đầu ngày và nhìn lại tuần; (3) điều tiết thông tin, làm sắc điều cần quyết; (4) giao quyền rõ và nới dần; (5) đo kết quả.

## 8.3 Tư duy gốc: cách nghĩ, học, giải quyết vấn đề ✅
Nền tảng là khung của cố vấn chiến lược của David (`../business-model.md`); 17 hình mẫu thế giới dùng để kiểm chứng và bổ sung.
Phiếu đầy đủ (họ nói gì, nguồn, trùng ở đâu, bổ sung gì): [learning-sheet.md](../../references/root-thinking/learning-sheet.md).

| Hình mẫu | Bằng chứng | Học được | Đã dùng |
|---|---|---|---|
| Aristotle, Descartes, Elon Musk (quốc tế) | nền logic phương Tây; hình học toạ độ; SpaceX, Tesla | phân rã tới nguyên lý đầu tiên rồi dựng lại; chia nhỏ, đi từ đơn giản, rà soát đầy đủ | khối 1, 4 |
| Feynman, Luhmann (quốc tế) | Nobel Vật lý 1965; hộp 90.000 ghi chú | không tự lừa mình; giảng lại đơn giản; tri thức phát triển nhờ liên kết | khối 3, 4 |
| Pólya, Toyota, Munger, Dalio (quốc tế) | How to Solve It hơn một triệu bản; sản xuất tinh gọn; Berkshire; Bridgewater | hiểu đúng bài toán; hỏi vì sao tới nguyên nhân gốc; nghĩ ngược; chẩn đoán trước khi đổi | khối 2, 4 |
| Kahneman, Popper, Meadows (quốc tế) | Nobel Kinh tế 2002; triết học khoa học; The Limits to Growth | quyết định lớn dùng hệ chậm; nêu trước dấu hiệu cho thấy giả thuyết sai; điểm đòn bẩy mạnh nhất là tư duy nền tảng (paradigm) | khối 4 |
| Deming, Boyd, Argyris (quốc tế) | quản lý chất lượng Nhật; chiến thuật không chiến; Harvard Business Review 1991 | đo trước khi làm; xem lại cách nhìn; vấn đề ở cách làm hay ở giả định | khối 2 |
| Kolb, Kirkpatrick (quốc tế) | mô hình học, mô hình đánh giá đào tạo dùng nhiều nhất | nhìn lại có chủ đích; đo học bằng thay đổi hành vi và kết quả | khối 3 |
