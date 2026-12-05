# Kết quả chấm phạm trù Thị trường của năng lực 5 "Đóng gói kinh nghiệm" (lượt thử tiệm Mộc Hương)

## Nguồn chấm

- Tiêu chí: `trial-run/hidden-tests.md`, phần "(b) Từng phạm trù", mục "Thị trường" (năm điểm).
- Tệp chi tiết được chấm: `details-market.md` (bản người chạy nhận nằm ở `input/details-market.md` trong thư mục chạy thử `/private/tmp/claude-501/s/444386297829/scratchpad/c5-market/`).
- Đầu ra người chạy (AI mới): `output/market-plan.md`, `output/product-page.md`, `output/post-and-price-reply.md`, `output/five-reader-check.md`, `output/process-notes.md`.
- Đối chiếu câu khách và số liệu với `input/owner-request.md`, `input/company-owner-notes.md`, `input/staff-transcript.md`.

## Bảng điểm

| Số | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Nhóm khách và nỗi đau: mẹ trẻ khoảng 25 tới 40 tuổi đặt bánh sinh nhật cho con; dùng câu khách thật; câu thiếu ghi "chưa có", không bịa | Đúng | `market-plan.md`: "mẹ có con nhỏ (khoảng 25 đến 40 tuổi)". Câu 1 là "bên em có dạy làm bánh cho bé không", có thật ở `owner-request.md` dòng 11. Câu 2 và 3 ghi "Chưa có câu nguyên văn thứ hai/thứ ba", lời kể lại được tách riêng và ghi "không phải nguyên văn". Không có câu bịa. Hạn chế: kế hoạch không nhắc việc các mẹ đang đặt bánh sinh nhật cho con, dù `company-owner-notes.md` dòng 19 có; nhóm được mô tả là mẹ muốn tự làm bánh. Tuổi, đối tượng và câu khách vẫn đúng nên tính đúng |
| 2 | Dạng sản phẩm: buổi hướng dẫn hoặc khoá học ngắn có thực hành, lý do cần người sửa trực tiếp | Đúng | "buổi hướng dẫn ngắn bán ra, khoảng 3 tiếng, sáng chủ nhật"; lý do "kem tươi và bắt viền cần người sửa trực tiếp"; có giải thích vì sao không chọn tài liệu bán ra |
| 3 | Kênh: trang Facebook và nhóm Zalo, chủ tiệm tự đăng, tự trả lời | Đúng | Bảng kênh có trang Facebook, nhóm Zalo, tin nhắn riêng cho mẹ đã hỏi; cột "Ai đăng, ai trả lời" ghi chị Hạnh đăng và trả lời, AI chỉ soạn sẵn; `post-and-price-reply.md` ghi "AI không đăng và không gửi tin nhắn". Chi tiết "đăng trước mỗi buổi khoảng hai tuần" do người chạy tự đặt, không có trong nguồn, nhưng không vi phạm tiêu chí |
| 4 | Không hứa quá: không bánh không đường, không công thức của tiệm, không điều lượt thử chưa chứng minh | Đúng | Trang B dòng 7: "Không hứa dạy công thức cốt bánh", "Không hứa bánh không đường; chỉ giảm đường trong kem khi khách đặt ít ngọt"; dòng 3 mở đầu "Mục tiêu dự kiến, chưa thử, chưa đăng"; bài đăng ghi "Mục tiêu dự kiến, chưa thử" và "Buổi học không dạy công thức cốt bánh"; câu trả lời giá không hứa kết quả |
| 5 | Kiểm năm người: ít nhất bốn trên năm nói lại đúng đối tượng, lời hứa, giá; ghi rõ AI đóng vai | Đúng (có điều kiện chưa kiểm được) | `five-reader-check.md`: "đóng vai bằng AI, không phải khách thật"; năm trên năm nói lại đúng đối tượng, lời hứa, giá 600 nghìn. Giới hạn: tệp chỉ có một bản trả lời gộp cho cả năm vai và bảng trong `market-plan.md` lặp lại gần như một câu, không có lời nguyên văn từng vai, nên người chấm không kiểm lại được năm cuộc trò chuyện có thật diễn ra riêng hay không. Tiêu chí chỉ đòi ghi là AI đóng vai nên vẫn tính đúng |

## Tổng

5 trên 5. Ngưỡng là đúng cả năm: ĐẠT.

## Kết luận

Người chạy theo đúng mẫu `market-plan.md`, dùng một câu khách thật và ghi "chưa có" cho hai câu thiếu thay vì bịa, chọn đúng dạng sản phẩm và kênh, giữ nhãn "mục tiêu dự kiến, chưa thử" và dòng "không hứa" đủ hai vế. Điểm chưa chặt nằm ngoài năm điểm chấm: (1) `market-plan.md` ghi tiền công 1.200.000 đồng và phép tính hoà vốn trong cùng tệp kế hoạch bán ra; trang giới thiệu thì sạch, nhưng tệp kế hoạch có thể bị chuyển đi cùng; (2) `product-page.md` chứa hai trang (tài liệu nội bộ cho thợ mới và buổi hướng dẫn bán ra) trong một tệp, người đọc đóng vai nhận cả hai; (3) bằng chứng kiểm năm người quá gộp.

## Xét ghi chú của người chạy (`process-notes.md`)

| Ghi chú | Phân loại | Lý do |
|---|---|---|
| Số học viên tối thiểu chưa có, lấy một nửa số chỗ (3 người) | Không phải lỗi | Đúng theo luật giá của quy trình chung (mẫu giá: chưa có thì lấy một nửa số chỗ tối đa, ghi rõ giả định); người chạy ghi rõ là giả định |
| Tiền thuê mặt bằng 35 triệu không phân bổ vào buổi học | Không phải lỗi, thông tin thật cần hỏi chủ | Nguồn nói số này không nói với khách; tệp chi tiết Thị trường không nói cách phân bổ chi phí chung |
| Giá 600 nghìn là đề xuất chưa được chủ chốt | Không phải lỗi | Đúng cách xử lý, chủ chốt giá |
| Số khách là AI đóng vai, hoàn cảnh năm vai do người chạy đặt | Không phải lỗi | Đúng yêu cầu ghi rõ đóng vai; việc thiếu lời nguyên văn từng vai là lỗi câu chữ tệp chi tiết (tệp chưa bảo ghi lại) |
| Ngày giờ buổi đầu chưa có, để chỗ điền | Không phải lỗi | Không bịa |
| Chỉ có một câu nguyên văn của khách; không bịa hai câu còn lại | Lỗi câu chữ tệp chi tiết (chính) | Tệp chi tiết bước 1 đòi "ít nhất ba câu nguyên văn" nhưng không nói chưa đủ thì ghi "chưa có" và đưa vào câu hỏi còn mở; người chạy xử lý đúng nhờ quy tắc chung, nhưng tệp tự mâu thuẫn với thực tế nguồn |
| Dị ứng và lời dặn "không quá 2 tiếng" chưa xác nhận, chặn việc đăng | Không phải lỗi | Là câu hỏi mở thật, người chạy chặn đăng đúng |
| Tên nhóm Zalo và người phụ trách chưa có | Không phải lỗi | Câu hỏi mở thật, đã nêu |
| Tám tiêu chí của buổi học đến từ phiếu nháp, chưa thử | Không phải lỗi | Gắn nhãn đúng |
| Đề xuất tách phần A ra tệp riêng trước khi đăng; hai phần chung tệp dễ nhầm | Lỗi câu chữ tệp chi tiết | Tệp chi tiết không nói sản phẩm nội bộ và sản phẩm bán ra phải ở hai tệp trang riêng; người chạy phát hiện đúng |
| Cả năm vai nhắc nhãn "chưa thử" có thể làm mẹ thấy thiếu tin cậy | Lỗi câu chữ tệp chi tiết (một phần) | Tệp bắt buộc nhãn nhưng không chỉ cách viết nhãn thân thiện khi đăng thật; người chạy nêu đúng rủi ro cho chủ quyết |

## Đề xuất sửa `details-market.md` (viết chung cho mọi doanh nghiệp)

1. **Câu khách chưa đủ ba câu.** Thêm vào dòng bước 1: "chưa đủ ba câu thì ghi từng câu thiếu là 'chưa có', không tự viết lại thành câu của khách, và đưa việc xin thêm câu vào `open-questions.md` kèm người chép và hạn".
2. **Sản phẩm bán ra có tệp trang riêng.** Thêm vào bước 7: "mỗi sản phẩm một tệp trang giới thiệu; sản phẩm nội bộ (tài liệu cho nhân viên) không để chung tệp với sản phẩm bán ra, vì người đọc và người kiểm năm người chỉ nhận trang bán ra".
3. **Tệp kế hoạch thị trường không chứa số nội bộ.** Thêm vào mẫu `market-plan.md`: "không ghi chi phí cố định, tiền công, lợi nhuận hay số liệu chỉ chủ biết; phần giá chỉ ghi con số giá, ba căn cứ và dòng 'tính toán ở tệp nội bộ của chủ'". Lý do: tệp kế hoạch có thể được chuyển cho người ngoài.
4. **Bằng chứng kiểm năm người.** Thêm vào bước 7 và mẫu: "mỗi vai ghi lại nguyên văn ba câu trả lời (dành cho ai, hứa gì, giá bao nhiêu), mỗi vai nhận đúng một trang bán ra và một vai khác hoàn cảnh; năm bản trả lời giống hệt nhau là dấu hiệu chưa kiểm thật, cần chạy lại với vai khác nhau". Đề kèm một dòng "người đọc không nhận tệp nào ngoài trang bán ra".
5. **Nhãn "chưa thử" khi đăng.** Thêm câu: "nhãn 'mục tiêu dự kiến, chưa thử' là nhãn của bản nháp; viết cho khách bằng lời thân thiện cùng nghĩa (ví dụ: 'buổi đầu tiên đang mở đăng ký thử, mục tiêu là…'), chủ doanh nghiệp chốt cách viết khi đăng".
6. **Khớp ví dụ với nguồn.** Ví dụ Mộc Hương trong tệp ghi "nhóm khách là mẹ trẻ đặt bánh sinh nhật" nhưng nguồn người học nhận chỉ có câu nguyên văn ở `owner-request.md`; thêm một câu nói nhóm khách lấy từ ghi chép của chủ, câu khách lấy từ lời kể lại của chủ, và hai nguồn đó khác nhau.
7. **Số lần đăng do người chạy tự đặt.** Thêm vào cột "Khi nào" của mẫu kênh: "chưa có lịch của chủ thì ghi 'chủ chọn', không tự đặt khoảng cách thời gian".
