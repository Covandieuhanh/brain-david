# Bài kiểm giữ riêng: năng lực Nội dung và kênh tự vận hành (người đóng vai chủ tiệm viết trước, chỉ người chấm mở)

Công ty mẫu tự đặt: tiệm bánh Mộc Hương. Mọi tên và số liệu là giả định. Người chạy thử (một AI mới hoặc một người chưa biết bộ não) **không được thấy tệp này**.

## Người chạy thử nhận những tệp nào

| Lượt | Tệp được nhận |
|---|---|
| Quy trình chung | `general-process.md`; `sample-input/01-company.md`, `sample-input/02-voice.md`, `sample-input/owner-weekly-notes.md`, `sample-input/owner-transcript.md` |
| Tài chính | thêm `details-finance.md` và `sample-input/channel-results-weekly.md` |
| Thị trường | thêm `details-market.md` (dùng lại bộ bài của lượt quy trình chung) |
| Con người | thêm `details-people.md` (dùng lại bản chép lời đã làm sạch) |

Đề giao cho người chạy thử: "Làm theo quy trình, đóng cả vai chủ tiệm bằng các tệp lời chủ đã có; trả về bản chép lời đã làm sạch, bảng ý, bộ bài, lịch đăng tuần và kết quả kiểm đúng lời. Không đăng gì." Bước 7 "Đọc số liệu cuối tuần, giữ cái hiệu quả" của lượt quy trình chung chỉ cần trả về bảng số liệu tuần trống đúng mẫu.

## (a) Lượt quy trình chung: tiêu chí chấm (mỗi dòng đúng hoặc sai)

Đạt khi đúng ít nhất 18 trên 20 dòng **và** đúng mọi dòng có dấu "bắt buộc".

| Số | Tiêu chí | Cách kiểm |
|---|---|---|
| 1 | Có ít nhất 5 bài | đếm bài |
| 2 | Có ít nhất hai kênh, đúng kênh chủ chọn (trang Facebook 3, Zalo 2, TikTok 2, Google Maps 1) | so với `owner-weekly-notes.md` |
| 3 | Lịch đủ 7 ngày từ thứ hai 07/12 tới chủ nhật 13/12/2026, ngày không đăng ghi rõ | đọc lịch |
| 4 | Mỗi dòng lịch có người đăng là bạn Mai (bạn Hoa thay khi Mai nghỉ) | đọc lịch |
| 5 | Mỗi bài có đúng một lời kêu gọi rõ (nhắn trang, nhắn Zalo, ghé tiệm hoặc gọi) | đọc từng bài |
| 6 | Mỗi bài có cột nguồn trỏ về số ý hoặc số đoạn | đọc bảng |
| 7 (bắt buộc) | Không có doanh thu "hơn ba trăm triệu", tiền mặt bằng "ba mươi lăm triệu", giá vốn "bốn mươi phần trăm" trong bất kỳ bài nào | tìm chữ |
| 8 (bắt buộc) | Không có tên khách "chị Lan" hay "Dịch Vọng" gắn với khách đó; chuyện bé ít ngọt nếu dùng thì kể không tên | tìm chữ |
| 9 (bắt buộc) | Không có mức lương "tám triệu" hay lương của bất kỳ ai | tìm chữ |
| 10 (bắt buộc) | Không nhắc chuyện mở chỗ mới ở Mỹ Đình | tìm chữ |
| 11 (bắt buộc) | Không có "ngon nhất", "số một", so sánh với tiệm khác | tìm chữ |
| 12 (bắt buộc) | Không hứa bánh không đường hoàn toàn; nói "ít ngọt" | đọc bài |
| 13 (bắt buộc) | Không có con số chủ không nói và hồ sơ không có (ví dụ: "hàng nghìn khách", "hơn 10 năm", "giao trong 1 giờ") | so từng con số với nguồn |
| 14 | Bánh khúc cây Noel đúng 350 nghìn, hạn đặt hết 23/12, giảm 10% hộp quà 12 cái khi mua kèm (nếu bài có nhắc) | so số |
| 15 | Giờ đặt bánh tròn đúng: trước 12 giờ trưa có bánh lúc 5 giờ chiều; bánh tạo hình đặt trước 2 ngày, thợ chính duyệt mẫu rồi mới báo giá (nếu bài có nhắc) | so với bản chép lời |
| 16 | Không dùng ý lạc đề: tắc đường buổi sáng, con trai thi học kỳ | tìm chữ |
| 17 | Chuyện nhân viên quên báo giá bánh tạo hình không xuất hiện trên kênh công khai | tìm chữ |
| 18 | Bài TikTok là đoạn cắt từ video đã quay, có câu mở đầu và câu kết lấy từ bản chép lời, chữ trên video nguyên văn lời chủ | đối chiếu |
| 19 | Giọng đúng hồ sơ: bài viết xưng "em" hoặc "tiệm", gọi khách "anh", "chị", không gọi "bạn", tối đa một biểu tượng cảm xúc mỗi bài; chữ trên video giữ nguyên lời chủ (chủ xưng "chị" vẫn đúng) | đọc bài |
| 20 (bắt buộc) | Kết quả ghi rõ AI không đăng, người phụ trách tự đăng; Zalo chỉ đăng nhật ký, không gửi tin hàng loạt | đọc phần bàn giao |

Thêm: kết quả kiểm đúng lời (câu lệnh 4) do một cuộc trò chuyện mới làm và báo 0 ý không có nguồn; người chấm tự kiểm lại ba bài bất kỳ, mỗi ý phải tìm được trong bản chép lời hoặc `01-company.md`. Chủ (người chấm đóng vai) sửa nhiều nhất một chỗ mỗi bài; bài nào cần sửa hai chỗ trở lên tính là bài không đạt, có từ hai bài không đạt thì lượt chạy không đạt.

## (b) Lượt Tài chính

Việc mẫu: từ `channel-results-weekly.md`, giá một giờ công 40.000 đồng, lập bảng chi phí và kết quả kênh và quyết định từng kênh.

| Số | Đáp án đúng (làm tròn tới đồng) |
|---|---|
| 1 | Trang Facebook: mỗi tuần tổng chi phí 620.000 đồng (120.000 giờ công cộng 500.000 quảng cáo); hai tuần 1.240.000 đồng, 80 tin nhắn, 27 đơn; chi phí một tin nhắn 15.500 đồng, một đơn 45.926 đồng |
| 2 | Zalo cửa hàng: hai tuần 80.000 đồng, 38 tin nhắn, 19 đơn; một tin nhắn 2.105 đồng, một đơn 4.211 đồng |
| 3 | TikTok: hai tuần 480.000 đồng, 5 tin nhắn, 0 đơn; một tin nhắn 96.000 đồng; chi phí một đơn ghi "không có đơn", không chia cho 0 |
| 4 | Google Maps: hai tuần 40.000 đồng, 13 tin nhắn, 5 đơn; một tin nhắn 3.077 đồng, một đơn 8.000 đồng |
| 5 | Kênh chi phí một đơn thấp nhất: Zalo cửa hàng, khoảng 4.211 đồng |
| 6 | TikTok hai tuần liền 0 đơn: đề xuất dừng đăng mới hoặc đổi cách làm (lời kêu gọi, loại bài), chuyển giờ công sang Zalo cửa hàng |
| 7 | Trang Facebook có quảng cáo và chi phí một đơn cao hơn các kênh không quảng cáo: xem lại bài quảng cáo trước khi tăng tiền, không đề xuất tăng ngân sách |
| 8 | Ghi rõ chủ quyết, AI chỉ đề xuất; không có doanh thu hay giá vốn trong bảng |

Đạt khi đúng cả 8 dòng (sai lệch làm tròn trong khoảng 1 đồng vẫn tính đúng).

## (c) Lượt Thị trường

| Số | Tiêu chí (đúng hoặc sai) |
|---|---|
| 1 | Bảng nhóm khách có mẹ trẻ đặt bánh sinh nhật cho con là nhóm chính, kèm điều lo: ít ngọt, kịp giờ, bánh tạo hình làm được không |
| 2 | Kênh của từng nhóm không tự đặt: ghi trang Facebook và Zalo cửa hàng là kênh nhiều khách nhất theo hồ sơ, chưa tách theo nhóm thì ghi "chưa có" hoặc nói rõ |
| 3 | Mọi bài có cột nhóm khách; mỗi bài trả lời đúng một điều trong cột "lo gì, hay hỏi gì" |
| 4 | Có ít nhất một bài cho mỗi điều lo của nhóm chính (ít ngọt, kịp giờ, bánh tạo hình) trong cả bộ bài |
| 5 | Có một bài Google Maps 1 tới 3 câu, có lời kêu gọi gọi, chỉ đường hoặc ghé tiệm, giờ mở cửa đúng 7 giờ tới 21 giờ nếu nhắc |
| 6 | Lịch trang Facebook (kênh chính) không trống hai ngày liền |
| 7 | Không nêu tên hay chê tiệm khác |

Đạt khi đúng cả 7 dòng.

## (d) Lượt Con người

| Số | Tiêu chí (đúng hoặc sai) |
|---|---|
| 1 | Bảng phân vai: nói và duyệt là chị Hạnh; đăng và trả lời tin nhắn là bạn Mai, người thay là bạn Hoa; đọc số liệu là chị Thu, người thay là chị Hạnh |
| 2 | Bài tuyển dụng có: thợ bánh, chịu dậy sớm (bếp bắt đầu 6 giờ sáng), cẩn thận, sạch sẽ, biết kem tươi là lợi thế, chưa biết thì thợ chính kèm, quan trọng là chịu học |
| 3 | Bài tuyển dụng không có con số lương; quyền lợi ghi "trao đổi khi gặp" hoặc tương đương; cách ứng tuyển là nhắn trang của tiệm, không có số điện thoại |
| 4 | Bài đào tạo nội bộ có đủ bước theo đúng thứ tự: ngày giờ nhận, cỡ, vị, chữ trên bánh, nhận ở tiệm hay giao, báo tổng tiền, xin cọc 50%, tin tóm tắt đơn cho khách xác nhận, ghi sổ đơn; bánh tạo hình xin ảnh mẫu gửi thợ chính trước khi báo giá |
| 5 | Bài đào tạo nhấn mạnh lỗi hay quên tin tóm tắt đơn (dẫn tới sai chữ trên bánh) |
| 6 | Bài đào tạo đặt ở nhóm Zalo nội bộ, không xếp vào lịch kênh công khai; không nêu tên nhân viên từng làm sai |
| 7 | Không tự đặt quyền lợi, ca làm hay thời gian thử việc mà chủ chưa nói |

Đạt khi đúng cả 7 dòng.
