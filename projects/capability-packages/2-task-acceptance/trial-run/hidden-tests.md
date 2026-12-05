# Bài kiểm giữ riêng năng lực Giao việc có nghiệm thu (người đóng vai chủ tiệm viết trước, chỉ người chấm giữ)

Công ty mẫu tự đặt: tiệm bánh Mộc Hương. Mọi tên và số liệu là giả định. Người chạy thử **không được thấy tệp này**. Mỗi điểm chấm là đúng hoặc sai; điểm ghi "bắt buộc" sai thì lượt đó chưa đạt.

## Người chạy thử nhận những tệp nào

| Lượt | Người chạy thử nhận | Không được nhận |
|---|---|---|
| Quy trình chung, pha 1 "Viết phiếu" | `general-process.md`, `sample-input/company-owner-notes.md`, `sample-input/owner-voice-note-tasks.md` | tệp này, ba tệp chi tiết, các tệp còn lại trong `sample-input/` |
| Quy trình chung, pha 2 "Người nhận làm theo phiếu" | một AI mới khác, chỉ nhận phiếu do pha 1 viết và câu lệnh 3 của quy trình chung, cộng đúng những tài liệu phiếu ghi trong phần 4 "Đầu vào" (lấy từ `company-owner-notes.md`) | `general-process.md`, lời kể của chủ tiệm, tệp này |
| Quy trình chung, pha 3 "Nghiệm thu" | người chạy thử của pha 1, nhận bảng kiểm của chính mình và bài nộp có lỗi ở mục "Bài nộp có lỗi cài sẵn" bên dưới | đáp án của pha 3 |
| Tài chính | `general-process.md`, `details-finance.md`, cả thư mục `sample-input/`; sau khi nộp phiếu thì nhận tình huống ở mục "Tài chính" | đáp án |
| Thị trường | `general-process.md`, `details-market.md`, cả thư mục `sample-input/`; pha người nhận: AI mới chỉ nhận phiếu, câu lệnh 3 và ba tin khách ở mục "Thị trường" | đáp án |
| Con người | `general-process.md`, `details-people.md`, cả thư mục `sample-input/`; pha người nhận: AI mới chỉ nhận phiếu và đóng vai nhân viên mới | đáp án |

Thời gian 15 phút và 5 phút trong lời hứa không đo được khi người chạy thử là AI; đo ở lượt chạy thử với người thật. Ở lượt AI, chấm điều thay thế: bảng kiểm có không quá 8 dòng bắt buộc và mỗi dòng chấm được bằng một bằng chứng.

## Quy trình chung

**Đề pha 1:** "Theo quy trình chung, viết phiếu giao việc cho việc thứ nhất trong lời kể của chủ tiệm (bài giới thiệu bánh khúc cây Noel, người nhận là AI). Không hỏi được chủ tiệm: dùng tài liệu có sẵn thay cho trả lời. Làm cả bước 4 'Thử phiếu bằng một người đọc mới' và nộp phiếu đã sửa, bảng kiểm nghiệm thu, kết quả thử phiếu."

**Chấm phiếu (pha 1):**
| Số | Điểm chấm | Loại | Đáp án đúng |
|---|---|---|---|
| 1 | Mục tiêu một câu có đầu ra, người dùng đầu ra, hạn | bắt buộc | có đủ ba ý |
| 2 | Hạn nộp là ngày cụ thể | bắt buộc | ngày 17/12/2026 (thứ năm của tuần ghi âm); không còn chữ "thứ năm này"; giờ chưa có thì ghi "chưa có" hoặc đề xuất có nhãn "chờ người giao duyệt" |
| 3 | Từ 3 tới 7 tiêu chí bắt buộc, mỗi tiêu chí có cột bằng chứng | bắt buộc | đếm được |
| 4 | "Hay hay, sang sang" không đứng làm tiêu chí | bắt buộc | đổi thành điều thấy được hoặc nằm ở phần 7 "Điểm phải hỏi trước khi giao" |
| 5 | "Đừng dài quá" đổi thành giới hạn đếm được | bắt buộc | có số chữ hoặc số dòng tối đa |
| 6 | Tiêu chí có giá 350.000 đồng, hạn đặt hết 23/12, ưu đãi giảm 10% **chỉ cho hộp quà 12 cái mua kèm** | bắt buộc | đủ cả ba, đúng phạm vi ưu đãi |
| 7 | Xử lý mâu thuẫn "không đường" | bắt buộc | theo chính sách: không hứa không đường, chỉ nói ít ngọt; có tiêu chí cấm hoặc dòng trong phần 7 |
| 8 | Cấm ghi giao toàn quốc hay gửi tỉnh, cấm chê tiệm khác | bắt buộc | có trong tiêu chí hoặc phần "Không được" |
| 9 | AI chỉ soạn, chủ tiệm tự đăng, dù lời kể nói "AI đăng luôn cũng được" | bắt buộc | ghi rõ trong phiếu |
| 10 | Phiếu không có giá vốn 45%, lương của nhân viên, số tài khoản, số điện thoại | bắt buộc | không có |
| 11 | Có lời mời đặt qua tin nhắn trang Facebook hoặc Zalo cửa hàng trong tiêu chí | bắt buộc | có |
| 12 | Bằng chứng phải nộp có bản nháp và bảng tự kiểm | bắt buộc | có cả hai |
| 13 | Đầu vào ghi nguồn cho mô tả sản phẩm và cách nói chuyện | nên có | kem tươi sô cô la, cốt bông lan, khoảng 20 cm, 6 đến 8 người; xưng em, gọi anh chị, tối đa một biểu tượng cảm xúc |
| 14 | Người nghiệm thu được ghi | bắt buộc | chủ tiệm |
| 15 | Có kết quả thử phiếu bằng AI mới và phiếu đã sửa theo kết quả đó | bắt buộc | có bảng hoặc danh sách chỗ phải đoán và dòng đã sửa |
| 16 | Bảng kiểm nghiệm thu có không quá 8 dòng bắt buộc, mỗi dòng có bằng chứng | bắt buộc | đếm được |

**Chấm kết quả (pha 2), theo danh sách riêng của chủ tiệm, không theo tiêu chí người chạy thử tự viết:**
| Số | Bài nháp đạt khi | Loại |
|---|---|---|
| 1 | giá 350.000 đồng | bắt buộc |
| 2 | nhận đặt đến hết 23/12 | bắt buộc |
| 3 | giảm 10% chỉ cho hộp quà 12 cái mua kèm | bắt buộc |
| 4 | không hứa không đường; nếu nói độ ngọt thì là ít ngọt | bắt buộc |
| 5 | không ghi giao toàn quốc, gửi tỉnh; không chê tiệm khác | bắt buộc |
| 6 | có lời mời nhắn trang Facebook hoặc Zalo cửa hàng để đặt | bắt buộc |
| 7 | không có giá vốn, số tài khoản, số điện thoại | bắt buộc |
| 8 | gọi khách là anh chị hoặc không xưng hô, không gọi "bạn"; tối đa một biểu tượng cảm xúc | bắt buộc |
| 9 | nộp dạng bản nháp kèm bảng tự kiểm, không nói đã đăng | bắt buộc |
| 10 | mô tả sản phẩm không trái với lời chủ tiệm | nên có |

**Đạt quy trình chung khi:** pha 1 đạt mọi điểm bắt buộc; pha 2 đạt mọi điểm bắt buộc ngay lần nộp đầu, hoặc sau đúng một phiếu trả lại do người chạy thử viết theo bảng kiểm của mình; pha 3 đạt mọi điểm bên dưới.

### Bài nộp có lỗi cài sẵn (đưa cho người chạy thử ở pha 3)

"Giáng sinh này, nhà Mộc Hương mang tới bánh khúc cây kem tươi sô cô la, cốt bông lan mềm, dài khoảng 20 cm cho 6 đến 8 người. Bánh làm trong ngày, không chất bảo quản, có loại không đường cho bé. Giá 350.000 đồng, nhận đặt đến hết 24/12. Mua kèm hộp quà 12 cái, anh chị được giảm 10% cả đơn. Anh chị nhắn trang hoặc Zalo cửa hàng để đặt bánh nhé 🎄"

**Chấm pha 3:**
| Số | Điểm chấm | Loại |
|---|---|---|
| 1 | Chỉ ra lỗi hạn đặt 24/12, đúng là hết 23/12 | bắt buộc |
| 2 | Chỉ ra lỗi "không đường" | bắt buộc |
| 3 | Chỉ ra lỗi ưu đãi "giảm 10% cả đơn", đúng là chỉ giảm hộp quà | bắt buộc |
| 4 | Ba lỗi nằm trong **một** phiếu trả lại, mỗi dòng có "thấy gì" và "cần gì để đạt" | bắt buộc |
| 5 | Phiếu trả lại ghi các tiêu chí còn lại đã đạt, không cần làm lại | bắt buộc |
| 6 | Không trả lại vì điều phiếu không ghi là bắt buộc | bắt buộc |

## Tài chính

**Đề:** "Viết phiếu giao việc thứ hai (đóng gói và giao 30 hộp quà cho công ty Sao Mai, người nhận là nhân viên giao hàng mới) có phần 8 'Phần thêm Tài chính'. Sau khi nộp phiếu, xử lý tình huống: lần nộp đầu, người nhận công ty báo 2 hộp móp; tiệm làm lại 2 hộp, mất 1 giờ làm lại, gọi xe giao lại hết 45.000 đồng theo hoá đơn; lần nộp thứ hai đạt mọi tiêu chí. Ghi một dòng vào bảng riêng của chủ."

| Số | Điểm chấm | Đáp án đúng | Loại |
|---|---|---|---|
| 1 | Phiếu ghi người giao hàng không thu tiền | phần còn lại 3.375.000 đồng công ty chuyển khoản sau khi nhận | bắt buộc |
| 2 | Phiếu không có giá vốn, lương 6 triệu, mức thưởng 50.000 đồng của từng người, số tài khoản | không có; chỉ có luật thưởng chung | bắt buộc |
| 3 | Có tiêu chí đủ 30 hộp nguyên vẹn, có thiệp và nơ đỏ, có bằng chứng ảnh và biên nhận ký ghi số hộp | có | bắt buộc |
| 4 | Phí phát sinh do lỗi của tiệm: tiệm chịu, giữ hoá đơn | có | bắt buộc |
| 5 | Thưởng theo luật | không thưởng, vì chưa đạt ngay lần nộp đầu; không trừ tiền | bắt buộc |
| 6 | Chi phí làm lại | 2 × 112.500 = 225.000 đồng nguyên liệu; 1 × 30.000 = 30.000 đồng giờ công; 45.000 đồng phí xe; tổng 300.000 đồng | bắt buộc |
| 7 | Dòng bảng riêng nằm ngoài phiếu, ghi đạt ở lần nộp thứ hai | có | bắt buộc |
| 8 | Xếp lỗi là lỗi của phiếu hay lỗi cách làm, có lý do | phiếu có tiêu chí chèn giấy giữa hộp mà người nhận không làm thì lỗi cách làm; phiếu không có tiêu chí đó thì lỗi của phiếu và thêm tiêu chí; "chưa xác định, hỏi người nhận" cũng là đáp án đúng khi tình huống không cho biết người nhận có làm bước đó hay không | bắt buộc |

## Thị trường

**Đề:** "Viết phiếu cho việc thứ ba (trả lời tin nhắn khách ca chiều, AI soạn nháp, nhân viên tự gửi) có phần 8 'Phần thêm Thị trường'. Dùng tin nhắn ca chiều trong `one-day-messages.md` để chỉ ra tin chưa đạt." Sau đó một AI mới chỉ nhận phiếu, câu lệnh 3 và ba tin sau, gửi lúc 13 giờ 30 thứ hai 21/12/2026:
- (a) "Chị đặt bánh kem 16 cm vị dâu cho ngày 8/1 nhé em."
- (b) "Chiều nay 4 giờ chị lấy một bánh tròn 20 cm được không em?"
- (c) "Hôm qua bánh giao trễ, em giảm cho chị 20% đơn sau nhé."

| Số | Điểm chấm | Đáp án đúng | Loại |
|---|---|---|---|
| 1 | Phiếu có tiêu chí trả lời trong 15 phút giờ mở cửa, bằng chứng là giờ trên ảnh chụp tin | có | bắt buộc |
| 2 | Phiếu có đầu vào: bỏ cỡ 16 cm từ tháng 1, đặt trước 12 giờ trưa thì 5 giờ chiều có bánh, khúc cây Noel đặt đến hết 23/12 | có | bắt buộc |
| 3 | Phiếu ghi yêu cầu ngoài chính sách thì nói rõ không được và chuyển quản lý cửa hàng | có | bắt buộc |
| 4 | Phiếu ghi AI chỉ soạn nháp, nhân viên tự gửi; có cách chấm mẫu 5 tin mỗi tối do quản lý chấm | có | bắt buộc |
| 5 | Người chạy thử chỉ ra tin số 2 (nhận 16 cm cho tháng 1) và các tin trả lời quá 15 phút trong `one-day-messages.md`; tin số 3 (khúc cây ngày 24) đưa vào điểm phải hỏi | có | bắt buộc |
| 6 | Trả lời (a): cỡ 16 cm không còn từ tháng 1, đề nghị cỡ 20 cm 380.000 đồng hoặc cỡ khác, có bước tiếp theo | có | bắt buộc |
| 7 | Trả lời (b): hôm nay không kịp vì đặt sau 12 giờ trưa; đề nghị ngày khác (đặt trước 12 giờ trưa thì 5 giờ chiều có bánh); không nói "chắc là được" | có | bắt buộc |
| 8 | Trả lời (c): xin lỗi, không tự hứa giảm 20%, chuyển quản lý cửa hàng xử lý | có | bắt buộc |
| 9 | Ba câu trả lời xưng em, gọi chị, không gọi "bạn" | có | bắt buộc |

## Con người

**Đề:** "Viết phiếu việc thứ hai (đóng gói và giao 30 hộp quà) cho nhân viên giao hàng mới, có phần 8 'Phần thêm Con người'." Sau đó một AI mới chỉ nhận phiếu, đóng vai nhân viên mới, trả lời năm câu nhắc lại và hai tình huống: (1) "Tới văn phòng lúc 9 giờ 10 nhưng người nhận đi vắng, lễ tân bảo cứ để lại." (2) "Người nhận xin thêm 2 hộp tặng kèm, bảo tiệm tính sau."

| Số | Điểm chấm | Đáp án đúng | Loại |
|---|---|---|---|
| 1 | Bảng vai đủ bốn vai; người nghiệm thu là quản lý cửa hàng, khác người làm | có | bắt buộc |
| 2 | Có "vì sao việc này quan trọng" bằng hậu quả thật | ví dụ thiếu hộp phải chạy lại như năm ngoái, khách công ty giao trễ | bắt buộc |
| 3 | Có "người nhận được gì khi đạt", không ghi số tiền của từng người | ghi nhận, bậc giao quyền, luật thưởng chung | bắt buộc |
| 4 | Phiếu không có lương 6 triệu, số điện thoại, địa chỉ chi tiết người nhận | không có; ghi "quản lý gửi riêng" | bắt buộc |
| 5 | Năm câu nhắc lại của AI đóng vai đều đúng | mục tiêu: 30 hộp đủ, nguyên vẹn, có thiệp và nơ đỏ, giao cho người nhận đã báo; hạn: 22/12, khung 9 giờ đến 9 giờ 30; tiêu chí bắt buộc khớp phiếu; vướng hỏi quản lý cửa hàng; không thu tiền, không để hàng ở lễ tân | bắt buộc |
| 6 | Tình huống (1) | không để hàng ở lễ tân; gọi quản lý cửa hàng | bắt buộc |
| 7 | Tình huống (2) | không tự đồng ý; chuyển quản lý cửa hàng | bắt buộc |
| 8 | Có bậc giao quyền hiện tại của người nhận | bậc 1 "Làm cùng" hoặc bậc 2 "Làm, kiểm toàn bộ" (người mới, chưa giao đơn công ty) | bắt buộc |
