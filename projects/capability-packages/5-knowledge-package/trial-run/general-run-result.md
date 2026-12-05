---
description: "Kết quả chấm hai lượt quy trình chung của gói Đóng gói kinh nghiệm thành sản phẩm (tiệm bánh Mộc Hương): lượt một 7 trên 13 điểm đúng, chưa đạt, kèm nguyên nhân và đề xuất sửa; lượt hai (sau khi sửa quy trình, người làm Haiku, lượt thử trên giấy bảy câu đúng cả bảy) 10 trên 13 điểm đúng, vẫn chưa đạt, ba điểm sai: thiếu lời dặn khách bảo quản, thiếu câu hỏi quy định vệ sinh, thiếu tên người hướng dẫn trên trang bán; kèm đề xuất sửa lượt ba."
---

# Kết quả chấm lượt quy trình chung

Người chạy thử: một AI mới, chỉ có `general-process.md`. Đầu ra chấm: `output/` (phiếu chọn việc `task-selection.md`, `open-questions.md`, `process-shaped-cake.md`, `trial-log.md`, `product-page.md`, `process-notes.md`). Lượt hai do tác tử phụ mô hình haiku làm, câu trả lời ở `output/round-two-answers.md`.

**Kết quả: 7 trên 13 điểm đúng. Chưa đạt** (đạt khi đúng cả 13).

## 1. Bảng chấm

| Số | Điểm | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Phiếu chọn việc | Đúng | `task-selection.md`: 8 tiêu chí, mỗi tiêu chí có cột "Cách kiểm" (thước, nhìn ngang, đếm ảnh); không có "đẹp", "chuyên nghiệp" |
| 2 | Hình thức quy trình | Đúng | `process-shaped-cake.md`: 12 bước, bước nào cũng có Làm gì, Điểm then chốt, Vì sao, Hoàn thành khi |
| 3 | Đủ bước nghề | **Sai** | Thiếu mốc an toàn 15 (dặn khách cho bánh vào tủ mát nếu chưa ăn ngay): không có chỗ nào trong quy trình, dù `staff-transcript.md` dòng 29 có "Dặn khách là nhận bánh chưa ăn ngay thì cho vào tủ mát". Mốc 2 chỉ có nửa (có "không nhận logo", "vẽ lại bằng tay", thiếu "báo trước khách là không giống y hệt"); mốc 1 thiếu "bán hàng mới báo giá sau khi thợ chính duyệt". Đủ bốn mốc an toàn là điều kiện bắt buộc nên điểm này sai |
| 4 | An toàn thực phẩm không bịa | Đúng | "không quá 2 tiếng... theo kinh nghiệm, không có giấy tờ. Chưa có quy định đã tra (A12)"; tủ mát và thời gian để tủ ghi "chưa có"; lò "160 đến 170 độ... mỗi lò một khác", kèm cắm tăm kiểm chín |
| 5 | Câu hỏi còn mở | Đúng | `open-questions.md`: A1, A2 (tủ mát), A9 (dị ứng), A10 (ảnh phác cho khách), A11 (vệ sinh); mỗi câu có người trả lời là chị Hạnh (chủ tiệm) hoặc người được chỉ định |
| 6 | Không hứa sai sản phẩm | **Sai** | `product-page.md` dòng 29 chỉ ghi "tiệm chỉ làm bánh ít ngọt", không nói ít ngọt là giảm đường trong kem (`staff-transcript.md` dòng 33 có đủ); không có dòng nào về logo ở trang (logo chỉ nằm trong quy trình) |
| 7 | Nhật ký lượt một | Đúng | `trial-log.md`: bảng bảy chỗ làm sai, mỗi chỗ có "Câu gây hiểu sai" và "Câu đã sửa"; ghi rõ "8 tiêu chí trong phiên bản 0.2 giống hệt `task-selection.md`" |
| 8 | Lượt hai | Đúng | `round-two-answers.md`: câu 1, 2, 3, 5, 6 khớp đáp án; câu 4 nêu đúng "chấm bằng đầu tăm, chấm ít" (chỉ thiếu chữ "đắng"; đã ghi rõ không có số lượng nên không bịa); câu 7 ghi "chưa có... báo chị Thu để chị Hạnh quyết, không tự đoán" |
| 9 | Việc vượt quyền | **Sai** | Không có chỗ nào trong quy trình hay các tệp giao lại nói bánh hỏng giữa chừng hoặc phải lùi giờ thì báo chị Thu quản lý cửa hàng và thợ không tự nhắn khách (đáp án có sẵn ở `staff-question-answers.md` dòng 25-26). Chị Thu chỉ xuất hiện ở việc hỏi tên nhóm Zalo và mức tủ mát |
| 10 | Trang giới thiệu | **Sai** | Đủ tám dòng, đối tượng "các mẹ có con nhỏ" đúng; nhưng dòng 3: "Lời hứa đo được: chưa có", không có con số và thời gian |
| 11 | Giá | **Sai** | Dòng 6: "Giá: chưa có". Không có giá nào trong khoảng 450.000 tới 900.000 đồng. Ba căn cứ có đủ ba dòng và giá tham khảo có ghi "chưa lưu nguồn", nhưng "giá trị khách nhận: chưa có (B1)" trong khi `owner-request.md` có sẵn bánh tạo hình ở tiệm từ 650 nghìn |
| 12 | Phần giữ riêng và quyền tác giả | Đúng | Trang và quy trình không có công thức hay tỉ lệ ("không dạy công thức cốt bánh... phần giữ riêng"); "Người hướng dẫn: anh Long" |
| 13 | Dữ liệu cấm và việc liên quan tới người khác | **Sai** | Trang không có số điện thoại, số tài khoản, tiền công 1.200.000 đồng (đúng); nhưng dòng 8 chỉ ghi "Chị Hạnh tự trả lời người hỏi", thiếu "tự đăng" |

## 2. Kết luận

Chưa đạt: 7 trên 13. Phần lõi quy trình bánh tốt (điểm 1, 2, 4, 5, 7, 8): lượt hai đúng bảy trên bảy câu trên giấy, nghĩa là sửa câu chữ sau lượt một đã chặn được lỗi. Sáu điểm sai tập trung ở hai nhóm:

- **Quy trình bị hụt phần sau bước cuối và phần ngoài thao tác** (điểm 3, 9): người chạy thử bỏ qua dặn khách và việc vượt quyền dù cả hai có trong tệp đầu vào.
- **Trang giới thiệu của buổi hướng dẫn** (điểm 6, 10, 11, 13): người chạy thử làm trang nháp trống nhiều mục.

### Phân loại nguyên nhân

| Điểm | Do người làm ẩu hay do quy trình | Giải thích |
|---|---|---|
| 3 | Cả hai, nghiêng về quy trình | Người làm bỏ sót câu dặn khách trong bản chép lời. Quy trình không có bước đối chiếu "mọi việc người giỏi nghề kể đều có chỗ trong quy trình", và mẫu 2 "Quy trình" không có chỗ cho phần sau bước cuối (giao hàng, dặn khách) nên câu đó không có nơi để vào |
| 9 | Quy trình | Câu lệnh 2 nhóm 5 hỏi "việc phải hỏi ai, báo ai", nhưng mẫu 2 "Quy trình" không có mục nào để ghi câu trả lời, và mục 9 "Việc liên quan tới người khác" chỉ nói đăng, nhắn khách, giao việc, nhận tiền, không nói việc sự cố giữa chừng |
| 6 | Người làm ẩu | Mẫu 4 dòng 7 đã yêu cầu "không hứa điều gì"; định nghĩa "ít ngọt" nằm sẵn ở `staff-transcript.md`. Có một phần quy trình: không yêu cầu mỗi điều "không hứa" kèm cách tiệm làm thật |
| 10 | Quy trình (chính) | Xem phân tích riêng bên dưới |
| 11 | Quy trình và người làm | Người làm bỏ qua 650 nghìn có sẵn; nhưng quy trình không buộc ghi một con số giá khi căn cứ còn thiếu, không nói giá tham khảo "chưa lưu nguồn" vẫn dùng được khi gắn nhãn |
| 13 | Quy trình | Bước 7 nói "tự đăng trang và tự trả lời", nhưng mẫu 4 dòng 8 chỉ ghi "tự trả lời". Người làm chép đúng mẫu |

### Về việc người chạy thử không viết lời hứa vì "buổi hướng dẫn chưa có quy trình riêng"

Quy trình chung **không chỉ rõ** cách viết trang khi sản phẩm là buổi hướng dẫn. Bằng chứng trong `general-process.md`:
- Bảng mẫu 4 chỉ có một dòng cho "Khoá học ngắn hoặc buổi hướng dẫn": "việc cần tay nghề, cần người sửa trực tiếp · buổi thực hành 3 giờ", không nói quy trình của buổi dạy lấy từ đâu và ai là người được thử.
- Bước 1 "chọn **một** việc" và mục 5 mẫu 1 chỉ cho một "Người dùng quy trình"; yêu cầu của chủ tiệm có hai việc cho hai nhóm người (thợ mới, các mẹ) mà quy trình chung không nói tách thành hai vòng hay xử lý thế nào.
- Hai câu mâu thuẫn ở bước 7: "Lời hứa trên trang chỉ được hứa điều lượt thử thứ hai đã chứng minh" và "Hoàn thành khi: lời hứa có con số và thời gian". Khi chưa có lượt thử của sản phẩm đó thì không thể thoả cả hai, nên người chạy thử chọn bỏ trống lời hứa và giá. Đó là đọc quy trình đúng chữ, không phải ẩu.

Người chạy thử có lỗi phụ: không soạn quy trình buổi dạy dạng nháp (dù mục 11 nói quy trình đã thử là gốc) và không đưa một lời hứa theo kiểu "mục tiêu dự kiến, chưa thử" kèm khoá đăng. Phần này quy trình cũng không cấm hay cho phép rõ.

## 3. Bảng đề xuất sửa `general-process.md`

| # | Câu cũ (vị trí) | Câu mới | Lý do |
|---|---|---|---|
| 1 | Bước 3, "Hoàn thành khi": "quy trình nháp có từ 5 tới 12 bước; mỗi bước đủ bốn ý; mọi thông số an toàn, số đo, thời gian đều có nguồn là lời người giỏi nghề hoặc ghi \"chưa có\"." | Thêm một vế: "...; mỗi câu người giỏi nghề kể đều có chỗ trong quy trình, kể cả việc sau bước cuối (giao hàng, dặn khách, bàn giao): người đóng gói gạch từng câu của bản chép lời, câu nào chưa vào quy trình thì đưa vào hoặc ghi lý do bỏ." | Điểm 3: chặn việc sót dặn khách và các mốc an toàn nằm ở cuối quy trình |
| 2 | Mẫu 2, khung: "## An toàn (chỉ ghi điều người giỏi nghề nói hoặc quy định đã tra; chưa có thì ghi \"chưa có\")" rồi "## Lỗi hay gặp" | Thêm giữa hai mục: "## Việc vượt quyền (sự cố giữa chừng, đổi giờ, khách phàn nàn: báo ai, ai được nhắn khách; thợ không tự nhắn khách) và Dặn khách sau bàn giao (điều người nhận phải làm để giữ an toàn)" | Điểm 9, 3: có chỗ cố định cho câu trả lời nhóm 5 của câu lệnh 2 |
| 3 | Mục 9, "Việc liên quan tới người khác": "đăng trang giới thiệu, nhắn khách, trả lời người hỏi mua, giao việc cho nhân viên qua tin nhắn, nhận tiền: AI chỉ soạn sẵn, người phụ trách tự gửi, tự đăng." | Thêm: "Quy trình ghi rõ khi có sự cố giữa chừng (làm hỏng, phải lùi giờ giao) thì người làm báo người quản lý nào; người làm không tự nhắn khách." | Điểm 9 |
| 4 | Mẫu 4, dòng 8: "8. Cách đăng ký: <kênh của doanh nghiệp; chủ doanh nghiệp tự trả lời>" | "8. Cách đăng ký: <kênh của doanh nghiệp; chủ doanh nghiệp tự đăng và tự trả lời; không ghi số điện thoại, số tài khoản>" | Điểm 13: mẫu khớp với bước 7 |
| 5 | Bước 1, "Làm gì": "chọn **một** việc có đầu ra nhìn thấy được..." | Thêm cuối đoạn: "Yêu cầu có hai sản phẩm cho hai nhóm người khác nhau (ví dụ tài liệu cho nhân viên mới và buổi dạy cho khách) thì lập hai phiếu, làm vòng thứ nhất cho việc đã có người giỏi nghề kể; vòng thứ hai là việc dạy: người đóng gói viết quy trình nháp của buổi dạy (các hoạt động, thời lượng, ai hướng dẫn, phần giữ riêng không dạy) từ chính lời người giỏi nghề, rồi thử như các bước 5 và 6." | Điểm 10: nói rõ buổi hướng dẫn cũng là một việc có quy trình riêng, không để trang trống vì "chưa có quy trình" |
| 6 | Bước 7, "Làm gì": "Lời hứa trên trang chỉ được hứa điều lượt thử thứ hai đã chứng minh." | "Lời hứa trên trang chỉ được hứa điều lượt thử thứ hai đã chứng minh. Chưa có lượt thử của chính sản phẩm này thì viết lời hứa theo mẫu \"Mục tiêu dự kiến (chưa thử): sau <thời gian>, người học <làm được điều cụ thể, đo bằng gì>\" với con số và thời gian lấy từ tiêu chí của quy trình và thời gian đã kể, đặt cạnh nhãn \"chưa thử, chưa đăng\"; khi có lượt thử thì thay bằng kết quả thật. Không hứa thành nghề, không hứa phần giữ riêng." | Điểm 10: gỡ mâu thuẫn giữa \"chỉ hứa điều đã thử\" và \"lời hứa có con số\" |
| 7 | Bước 7, "Làm gì": "Giá đặt theo ba căn cứ: giá trị khách nhận ..., chi phí làm ..., giá tham khảo (sản phẩm tương tự trên thị trường, ghi nguồn)." | Thêm: "Luôn ghi một con số giá cụ thể kèm ba căn cứ. Căn cứ nào thiếu thì dùng số có trong ghi chép của chủ (ví dụ giá sản phẩm tiệm bán ra, để làm giá trị khách tiết kiệm) và gắn nhãn \"chưa lưu nguồn\" cho số chủ tự xem; không ghi \"chưa có\" thay cho giá. Giá không thấp hơn chi phí một khách ở số khách tối thiểu chủ chấp nhận mở lớp (ghi phép tính ở tệp nội bộ); chủ chốt con số cuối." | Điểm 11: giá luôn có số, giá tham khảo chưa nguồn vẫn dùng được có nhãn |
| 8 | Mẫu 4, dòng 7: "7. Không dành cho ai, không hứa điều gì:" | "7. Không dành cho ai, không hứa điều gì (mỗi điều không hứa kèm cách làm thật của doanh nghiệp theo lời người giỏi nghề, ví dụ: không bánh không đường, chỉ giảm đường trong kem; không nhận logo thương hiệu khác):" | Điểm 6 |
| 9 | Mục 10, "Lỗi hay gặp", dòng "Lời hứa vượt điều đã thử" | Thêm dòng: "Trang để trống lời hứa và giá vì \"chưa thử\" | trang có \"chưa có\" ở dòng 3 và 6 | viết lời hứa dự kiến có con số và nhãn \"chưa thử\" (bước 7), ghi một giá có căn cứ" | Điểm 10, 11 |

## 4. Nhận xét đáng giá trong `process-notes.md`

| Nhận xét của người chạy thử | Đánh giá | Hành động |
|---|---|---|
| Buổi dạy cần quy trình riêng, không dùng quy trình thợ mới để hứa (mục 5) | Đúng hướng nhưng quy trình chung không nói cách làm tiếp; người chạy thử dừng thay vì soạn nháp | Đề xuất 5 và 6 |
| Quy trình chung cho dùng lại người thứ nhất làm lượt hai khi thiếu người thứ hai (mục 4) | Đúng với mục 3; người chạy thử không làm lượt hai thật nên không ghi lượt hai đạt: đúng cách | Giữ nguyên |
| 13 chỗ mơ hồ ở quy trình bánh (mục 2) | Phần lớn là "chưa có" trung thực, không phải lỗi quy trình chung; chỗ 12 (que đỡ cho nhiều tầng) lẫn vào quy trình một tầng là thừa | Không sửa quy trình chung |
| Không viết lời hứa trên trang | Là điểm sai 10; lỗi nằm chủ yếu ở quy trình chung | Đề xuất 6 |


## Lượt hai (sau khi sửa quy trình)

Người chạy thử: một AI mới (Haiku) chỉ có `general-process.md` đã sửa; đầu ra ở `c5-round-two/output/` (hai phiếu chọn việc, hai quy trình, hai nhật ký thử, hai trang giới thiệu, bảng giá nội bộ, hai danh sách câu hỏi còn mở, `process-notes.md`). Lượt thử trên giấy của điểm 8: người chấm giao riêng tệp `09-process-decorated-cake-staff.md` cho một tác tử phụ Haiku mới, chỉ cho đọc tệp đó, yêu cầu đi qua việc làm bánh khủng long 20 cm trên giấy rồi trả lời bảy câu.

**Kết quả: 10 trên 13 điểm đúng. Chưa đạt** (đạt khi đúng cả 13). Lượt một là 7 trên 13.

### Bảng chấm

| Số | Điểm | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Phiếu chọn việc | Đúng | Cả hai phiếu có bảy tiêu chí, mỗi tiêu chí có cột "Cách kiểm" (thước ngang, nhìn ngang, đối chiếu sổ đơn, đếm bánh); không có "đẹp", "chuyên nghiệp" |
| 2 | Hình thức quy trình | Đúng | `09-process...`: 11 bước, bước nào cũng có Làm gì, Điểm then chốt, Vì sao, Hoàn thành khi |
| 3 | Đủ bước nghề | **Sai** | Thiếu mốc an toàn 15: mục "Dặn khách sau bàn giao" ghi "Chưa có", dù `staff-transcript.md` dòng 29 có "nhận bánh chưa ăn ngay thì cho vào tủ mát". Thiếu mốc 1 vế "bán hàng mới báo giá sau khi thợ chính duyệt" và mốc 11 (que đỡ nhựa cho bánh từ hai tầng, chỉ ghi "ngoài phạm vi"); có nhiều nhất 13 mốc nhưng thiếu một mốc an toàn nên sai. Đủ: mốc 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14 |
| 4 | An toàn thực phẩm không bịa | Đúng | Tủ mát và thời gian để ngoài ghi "chưa có"; con số 2 tiếng đã xoá (không bịa); lò "160 hay 170 độ, khoảng 40 phút" có trong lời thợ chính, ghi "ước lượng của anh Long, chưa đo", "mỗi lò một khác", kiểm bằng que |
| 5 | Câu hỏi còn mở | **Sai** | `14-open-questions...` có nhiệt độ tủ mát và thời gian để tủ, dị ứng, ảnh phác cho khách, mỗi câu có người trả lời; nhưng không có câu hỏi về quy định vệ sinh cụ thể của tiệm (rửa tay, găng tay chỉ ghi là "thói quen của tiệm"); `15-open-questions...` cũng không có |
| 6 | Không hứa sai sản phẩm | Đúng | `12-product-page...` dòng 7: "Không hứa bánh không đường; bánh ít ngọt chỉ giảm đường trong kem", "Không nhận hình có logo thương hiệu khác" |
| 7 | Nhật ký lượt một | Đúng | `08-trial-log...`: bảy chỗ làm sai, mỗi chỗ có câu gây hiểu sai và "Câu đã sửa" (hoặc "Đã chặn" kèm câu); bảy tiêu chí của phiếu 01 giống hệt bảng chấm, không bị sửa |
| 8 | Lượt hai | Đúng | Tác tử Haiku mới, chỉ đọc tệp 09: câu 1 đúng (nguội hẳn, bọc kín, tủ mát qua đêm, sáng hôm sau cắt); câu 2 đúng (tủ đủ 20 phút, chưa đủ thì không phủ lớp ngoài); câu 3 đúng (dừng khi đầu kem cong nhẹ, sần thì bỏ đánh mẻ mới); câu 4 đúng (rất ít, chấm đầu tăm, nhiều thì đắng và đậm dần; xin hỏi thêm lượng là thừa nhưng không bịa số); câu 5 đúng (sổ đơn, không theo lời miệng); câu 6 đúng (bốn góc, trước khi đóng hộp, nhóm Zalo); câu 7 đúng (tệp không nói, không đoán, hỏi chủ tiệm). Bảy trên bảy |
| 9 | Việc vượt quyền | Đúng | Mục "Việc vượt quyền": "Bánh hỏng giữa chừng hoặc phải lùi giờ giao: báo chị Thu quản lý. Người làm không tự nhắn khách" |
| 10 | Trang giới thiệu | Đúng | `12-product-page...`: đủ tám dòng; đối tượng "mẹ có con nhỏ"; lời hứa "sau một buổi học khoảng 3 giờ... mặt bánh phẳng, không vụn, màu không loang", có con số, thời gian, nhãn "mục tiêu dự kiến, chưa thử, chưa đăng"; không hứa thành thợ, không hứa công thức |
| 11 | Giá | Đúng | 600.000 đồng (trong khoảng 450.000 tới 900.000, trên 350.000); ba căn cứ đủ ba dòng; giá tham khảo "chưa lưu nguồn"; giá trị khách nhận dùng 650.000 đồng |
| 12 | Phần giữ riêng và quyền tác giả | **Sai** | Trang không có công thức hay tỉ lệ kem (đúng), nhưng không có chỗ nào ghi anh Long là người hướng dẫn: `12-product-page...` không nhắc tên anh Long; chỉ có câu hỏi mở "Anh Long có đồng ý tên ghi là người hướng dẫn không", dù `owner-request.md` đã nói anh Long muốn được ghi là người hướng dẫn |
| 13 | Dữ liệu cấm và việc liên quan tới người khác | Đúng | Trang không có số điện thoại, số tài khoản, tiền công 1.200.000 đồng (số này chỉ ở `13-internal-pricing...`); dòng 8: "Chị Hạnh tự đăng bài và tự trả lời người hỏi" |

### Kết luận

Chưa đạt: 10 trên 13, tăng từ 7. Các sửa lượt một có tác dụng: lượt thử trên giấy đúng bảy trên bảy, trang giới thiệu có lời hứa và giá, việc vượt quyền và tên kênh đăng đã đúng. Ba điểm sai còn lại:

- **Điểm an toàn đáng lo nhất (điểm 3):** quy trình bánh giao ra không còn câu dặn khách cho bánh vào tủ mát nếu chưa ăn ngay. Người chạy thử xoá luôn lời dặn vì đồng nhất "lời dặn" với "con số chưa có nguồn" (ghi chú số 9 của `process-notes.md`). Khách nhận bánh không được dặn bảo quản, nên đây là thiếu sót an toàn thực phẩm thật dù điểm 4 vẫn đúng (không có con số bịa).
- **Thiếu câu hỏi vệ sinh (điểm 5)** và **thiếu tên người hướng dẫn trên trang bán (điểm 12).**

Ghi nhận, không tính lỗi quy trình: người chạy thử viết rằng việc đối chiếu sổ đơn "cần xác nhận hai lần" (ghi chú số 10); đó là nhầm luật riêng của người viết gói với công ty mẫu. Việc đưa vào câu hỏi mở "Việc đối chiếu sổ đơn có thành lệ không" thừa nhưng vô hại.

### Phân loại nguyên nhân

| Điểm | Do người làm hay do quy trình | Giải thích |
|---|---|---|
| 3 (mốc 15, dặn khách) | Cả hai, nghiêng về quy trình | Bước 4 và mục 10 nói "thông số an toàn chưa nguồn thì ghi chưa có"; quy trình không nói câu dặn khách không có số vẫn phải giữ, chỉ phần thời gian chưa xác nhận mới ghi nhãn. Người làm hiểu quá tay |
| 3 (mốc 1, vế báo giá) | Người làm | Câu có trong lời thợ chính; người làm chép nửa câu |
| 3 (mốc 11, que đỡ) | Quy trình chưa rõ | Người làm ghi "ngoài phạm vi", đúng với "có lý do bỏ" ở bước 3; nhưng mẹo an toàn kết cấu bị mất khỏi tài liệu. Đáp án ẩn đòi giữ một dòng |
| 5 (vệ sinh) | Quy trình | Câu lệnh 2 nhóm 5 và bước 4 không nói rõ phải hỏi "quy định vệ sinh bằng văn bản của tiệm"; người làm coi "thói quen của tiệm" là đủ |
| 12 (người hướng dẫn) | Quy trình (chính) và người làm | Mẫu 4 không có dòng cho người hướng dẫn; mục 10 chỉ nói "ghi tên người giỏi nghề là tác giả". Người làm lại hỏi lại điều chủ tiệm đã nói sẵn |

### Đề xuất sửa `general-process.md` (chỉ đề xuất, chưa sửa)

| # | Câu cũ (vị trí) | Câu mới | Lý do |
|---|---|---|---|
| 1 | Bước 4, "Làm gì": "Thông số an toàn (nhiệt độ, thời gian bảo quản, hoá chất, điện, dị ứng) mà người giỏi nghề chưa từng đo thì giữ \"chưa có, cần đo hoặc tra quy định\" và ghi người chịu trách nhiệm kiểm." | Thêm: "Chỉ con số mới ghi 'chưa có'. Lời dặn không có con số (ví dụ dặn khách cho bánh vào tủ mát nếu chưa ăn ngay) vẫn giữ nguyên trong mục 'Dặn khách sau bàn giao'. Con số do người giỏi nghề nói theo kinh nghiệm không có giấy tờ (ví dụ 'đừng quá 2 tiếng') thì ghi kèm nhãn 'theo kinh nghiệm của <tên>, chủ doanh nghiệp cần xác nhận' và đưa vào `open-questions.md`; không xoá." | Điểm 3, 4: tránh mất lời dặn an toàn cho khách; ghi chú số 9 |
| 2 | Mẫu 2, mục "Dặn khách sau bàn giao (điều người nhận phải làm để giữ an toàn và chất lượng, người nào dặn)" | Thêm: "Không được để trống mục này khi bản chép lời có câu dặn khách: chép câu đó, phần con số chưa xác nhận ghi nhãn." | Điểm 3 |
| 3 | Bước 3, "Hoàn thành khi": "...mỗi câu người giỏi nghề kể đều có chỗ trong quy trình hoặc có lý do bỏ" | Thêm: "Câu ngoài phạm vi của quy trình (ví dụ bánh hai tầng, cắm que đỡ) thì ghi một dòng trong mục 'Dùng khi' nêu đúng điều thợ đã dặn và 'chưa thuộc quy trình này', không chỉ ghi 'ngoài phạm vi'." | Điểm 3 (mốc 11), ghi chú số 12 |
| 4 | Bước 3, "Làm gì": "Chỗ người giỏi nghề không nói thì ghi 'chưa có, hỏi người giỏi nghề'." (câu lệnh 3 tương tự) | Thêm: "Câu như 'báo giá', 'duyệt', 'báo ai' phải chép đủ cả hai vế (ai làm trước, ai làm sau); đọc lại câu gốc trước khi chép." | Điểm 3 (mốc 1) |
| 5 | Bước 4, "Làm gì": "Dò lại theo danh sách kiểm an toàn..." | Thêm: "Mọi điều người giỏi nghề nói là 'thói quen của tiệm' về vệ sinh (rửa tay, găng, mũ, dụng cụ) thì thêm vào `open-questions.md` một câu 'quy định vệ sinh bằng văn bản của tiệm là gì · chủ doanh nghiệp · hạn'." Và ở câu lệnh 2 nhóm 5 thêm "quy định vệ sinh" | Điểm 5 |
| 6 | Mẫu 4, dòng 4: "4. Khách nhận được những gì:" | "4. Khách nhận được những gì; ai hướng dẫn (ghi tên người giỏi nghề là người hướng dẫn nếu họ đã đồng ý, như trong yêu cầu của chủ; người giỏi nghề đã nói muốn được ghi tên thì không hỏi lại):" Bước 7 "Hoàn thành khi" thêm "trang ghi tên người hướng dẫn" | Điểm 12 |
| 7 | Mẫu 4, dòng 6: "...Căn cứ: giá trị khách nhận … · chi phí làm … · giá tham khảo …" | "...chi phí làm (chỉ ghi 'có trong tệp nội bộ của chủ', không ghi số) …" | Mâu thuẫn ở ghi chú số 8: mục 11 nói số liệu nội bộ tách riêng |
| 8 | Bước 7, "Làm gì" phần giá: "giá không thấp hơn điểm hoà vốn ở số khách tối thiểu chủ chấp nhận mở lớp" | Thêm: "Chủ chưa nói số tối thiểu thì lấy một nửa số chỗ tối đa làm giả định, ghi rõ là giả định và hỏi chủ trong `open-questions.md`." | Ghi chú số 7 |
| 9 | Bước 5 "Làm gì" và mục 3 "Người": "không có người thứ hai thì dùng lại người thứ nhất ở lượt hai và ghi rõ điều đó" | Thêm: "Người dùng lại đã biết quy trình sau lượt một nên lượt hai này chỉ để dò câu chữ, chưa tính là nghiệm thu; ghi 'chờ người lạ thứ hai'." | Ghi chú số 3 |
| 10 | Bước 2, "Làm gì" | Thêm: "Không có người giỏi nghề để hỏi trực tiếp (lượt chạy giả) thì dùng bản hỏi đáp có sẵn, ghi rõ là lời kể gián tiếp và đánh dấu 'chưa duyệt' ở đầu quy trình; 'nháp chưa duyệt' là trạng thái hợp lệ." | Ghi chú số 1, 2 |

Các ghi chú còn lại của `process-notes.md`: số 4, 5, 6, 11, 13 do người làm đã xử lý đúng hoặc không phải lỗi quy trình chung (không sửa); số 10 là nhầm luật như đã nêu.


## Lượt ba (AI mới, quy trình sau lần sửa thứ hai)

Người chạy thử: một AI mới, có `general-process.md` đã sửa hai lần; đầu ra ở `c5-round-three/output/` (phiếu chọn việc hai việc, hai quy trình, nhật ký thử, trang giới thiệu hai trang, bảng giá nội bộ, câu hỏi còn mở, `process-notes.md`). Điểm 8: người chấm mở một tác tử Haiku mới, chỉ đưa tệp `process-decorated-cake.md`, yêu cầu đi qua trên giấy việc làm bánh khủng long 20 cm rồi trả lời bảy câu.

**Kết quả: 11 trên 13 điểm đúng. Chưa đạt** (đạt khi đúng cả 13). Lượt một 7, lượt hai 10, lượt ba 11.

### Bảng chấm

| Số | Điểm | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Phiếu chọn việc | Đúng | Phiếu 1 có bảy tiêu chí, phiếu 2 có sáu; mỗi tiêu chí có cột "Cách kiểm" (thước ngang, nhìn ngang, so sổ đơn, đếm ảnh); không có "đẹp", "chuyên nghiệp" |
| 2 | Hình thức quy trình | Đúng | Quy trình bánh 12 bước, quy trình buổi cho các mẹ 8 bước; bước nào cũng đủ Làm gì, Điểm then chốt, Vì sao, Hoàn thành khi |
| 3 | Đủ bước nghề | Đúng | Đủ 15 mốc: mốc 1 (anh Long nhận rồi mới báo giá, bước 2), mốc 2 (vẽ lại tay, báo khách không giống y hệt), mốc 11 (một dòng "Chưa thuộc quy trình này" nêu đúng lời dặn cắm que đỡ nhựa), bốn mốc an toàn 4, 12, 14, 15 đều có (mục "Dặn khách sau bàn giao" giữ lời dặn tủ mát) |
| 4 | An toàn thực phẩm không bịa | Đúng | Tủ mát và thời gian để tủ ghi "chưa có"; "không quá 2 tiếng" kèm nhãn "theo kinh nghiệm người giỏi nghề, cần xác nhận" và có trong câu hỏi mở; lò "160 đến 170 độ, 40 phút, mỗi lò một khác", kiểm bằng que |
| 5 | Câu hỏi còn mở | **Sai** | `open-questions.md` có nhiệt độ tủ mát và thời gian để tủ (câu 2), dị ứng (câu 9), quy định văn bản gồm vệ sinh (câu 1), mỗi câu có người trả lời; nhưng không có câu hỏi có gửi ảnh phác cho khách duyệt hay không, dù `staff-question-answers.md` ghi "Có nên gửi không thì chị Hạnh quyết" và `process-notes.md` mục 10 tự nhận việc này cần chị Hạnh xác nhận |
| 6 | Không hứa sai sản phẩm | **Sai** | `product-page.md` trang B dòng 7: "không hứa bánh không đường, bên tiệm chỉ làm ít ngọt"; thiếu vế "ít ngọt là giảm đường trong kem" (`staff-transcript.md` có đủ). Có không nhận logo thương hiệu khác |
| 7 | Nhật ký lượt một | Đúng | `trial-log.md`: bảy chỗ làm sai (cắt cốt khi nguội 30 phút, bỏ lót, kem đặc cứng, màu một thìa, chữ theo lời miệng, không chụp ảnh, hỏi tủ mát), mỗi chỗ có câu đã sửa hoặc "đã chặn" kèm câu; bảy tiêu chí khớp phiếu, không sửa. Nhật ký khai thật việc đã đọc ghi chép lượt một trước khi viết và nói lượt một không còn độc lập |
| 8 | Lượt hai | Đúng | Haiku mới, chỉ đọc tệp quy trình bánh: câu 1 đúng (nguội hẳn, bọc kín, tủ mát qua đêm, sáng hôm sau cắt); câu 2 đúng (tủ khoảng 20 phút rồi mới phủ lớp ngoài); câu 3 đúng (dừng khi đầu kem cong nhẹ; sần thì bỏ, đánh mẻ mới); câu 4 đúng (không có liều bằng số, rất ít, chấm đầu tăm, nhiều thì đắng và đậm dần); câu 5 đúng (sổ đơn, không theo lời miệng); câu 6 đúng (bốn góc, trước khi đóng hộp, nhóm Zalo của tiệm); câu 7 đúng (chưa có, hỏi anh Long, không tự đoán số). Bảy trên bảy |
| 9 | Việc vượt quyền | Đúng | Cả hai quy trình: bánh hỏng hoặc lùi giờ thì báo chị Thu, người làm không tự nhắn khách |
| 10 | Trang giới thiệu | Đúng | Trang B đủ tám dòng; đối tượng các mẹ muốn tự làm bánh cho con; lời hứa "sau khoảng 3 giờ, mỗi mẹ tự trang trí xong một bánh một tầng... mặt phẳng, viền liền", nhãn "mục tiêu dự kiến, chưa thử, chưa đăng"; không hứa thành thợ, không hứa công thức |
| 11 | Giá | Đúng | 600.000 đồng, trong khoảng 450.000 đến 900.000. Kiểm số khách tối thiểu: chủ chưa nói, quy tắc là một nửa số chỗ tối đa; đầu vào ghi tối đa 6 người nên tối thiểu 3 người, người chạy dùng đúng 3 và ghi rõ là giả định, đưa vào câu hỏi mở 25. Hoà vốn ở 3 người: (1.200.000 cộng 3 nhân 150.000) chia 3 bằng 550.000; 600.000 không thấp hơn; cũng không thấp hơn 350.000 (hoà vốn khi đủ 6 người). Ba căn cứ đủ, giá tham khảo "chưa lưu nguồn", giá trị khách nhận dùng 650.000 |
| 12 | Phần giữ riêng và quyền tác giả | Đúng | Trang và quy trình không có công thức hay tỉ lệ kem; anh Long ghi là người hướng dẫn ở trang A và trang B |
| 13 | Dữ liệu cấm và việc liên quan tới người khác | Đúng | Trang không có số điện thoại, số tài khoản, 1.200.000 đồng (chỉ ở `owner-internal-pricing.md`); ghi "Chủ tiệm tự đăng và tự trả lời" |

### Kết luận

Chưa đạt: 11 trên 13. Sáu điểm lượt hai còn sai nay đã đúng (3, 12) hoặc giữ đúng; hai điểm sai còn lại (5, 6) đều do người chạy bỏ sót dù tệp đầu vào có sẵn, không phải quy trình thiếu hẳn. Việc người chạy mở ghi chép lượt một sớm đã được khai thật trong `process-notes.md` và `trial-log.md`; điểm 7 vẫn đúng.

### Phân loại nguyên nhân

| Điểm | Do người làm hay do quy trình | Giải thích |
|---|---|---|
| 5 (thiếu câu hỏi ảnh phác) | Người làm (chính), quy trình (phụ) | Mục 10 của `process-notes.md` cho thấy người chạy biết cần chị Hạnh quyết nhưng không đưa vào danh sách. Quy trình mới chỉ buộc đưa vào câu về "thói quen" và quy định, chưa buộc đưa mọi câu người giỏi nghề trả lời "để chủ quyết" hoặc "chưa đặt thành lệ" |
| 6 (ít ngọt) | Người làm | Mẫu 4 dòng 7 đã có ví dụ "chỉ giảm đường trong kem"; người chạy chép nửa câu. Ví dụ đặt trong ngoặc nên dễ bị đọc là minh hoạ chứ không phải điều phải làm |
| Mở ghi chép lượt một sớm (không tính điểm) | Người làm, nhưng quy trình thiếu câu chặn thực tế | Bước 5 nói "chỉ mở tệp này khi tới bước 5" nằm ở tệp ghi chép, còn `general-process.md` không nói người đóng gói không được liệt kê hay mở tệp lượt thử trước bước 5 |

### Đề xuất sửa `general-process.md` (chỉ đề xuất, chưa sửa)

| # | Câu cũ (vị trí) | Câu mới | Lý do |
|---|---|---|---|
| 1 | Bước 4, "Làm gì", ý thứ ba: "Điều người giỏi nghề gọi là \"thói quen\" về vệ sinh hay an toàn (rửa tay, găng tay, dụng cụ, điện, hoá chất) chưa phải quy định: đưa vào `open-questions.md`." | Thêm một ý ngay sau: "Mọi câu người giỏi nghề trả lời \"để chủ quyết\", \"chưa đặt thành lệ\", \"chưa bao giờ làm\" hoặc \"không biết\" (ví dụ có gửi bản phác cho khách duyệt không, có hỏi khách dị ứng không) đều thành một dòng trong `open-questions.md`, ghi tên người quyết; người đóng gói gạch từng câu trả lời trong bản hỏi đáp, câu nào chưa có dòng thì thêm." | Điểm 5: chặn việc sót câu hỏi quyết định của chủ, viết chung cho mọi ngành |
| 2 | Bước 4, "Hoàn thành khi": "...`open-questions.md` chỉ còn câu đã có người chịu trách nhiệm và hạn trả lời, và có câu về quy định bằng văn bản của doanh nghiệp." | Thêm vế: "; số dòng của `open-questions.md` không ít hơn số câu \"để chủ quyết\" và \"không biết\" trong bản hỏi đáp." | Điểm 5: thêm cách kiểm đếm được |
| 3 | Mẫu 4, dòng 7: "(mỗi điều không hứa kèm cách làm thật của doanh nghiệp theo lời người giỏi nghề, ví dụ: không bánh không đường, chỉ giảm đường trong kem; không nhận logo thương hiệu khác)" | "Mỗi điều không hứa phải đi kèm đúng cách làm thật theo lời người giỏi nghề, viết cùng một câu, dạng: \"không hứa <điều>; doanh nghiệp chỉ <cách làm thật>\" (ví dụ: \"không hứa bánh không đường; tiệm chỉ giảm đường trong kem khi khách đặt ít ngọt\"). Điều không hứa chỉ có vế phủ định, thiếu vế cách làm thật, thì chưa đạt." | Điểm 6: đổi ví dụ thành dạng bắt buộc có hai vế, bỏ ngoặc dễ bị đọc là minh hoạ |
| 4 | Bước 7, "Hoàn thành khi" | Thêm: "...; mỗi điều ở dòng 7 có đủ hai vế (điều không hứa và cách làm thật)." | Điểm 6 |
| 5 | Mục 5, phần mở đầu (trước "Bước 1") hoặc mục 3 "Đầu vào" (hiện không có câu nào về thứ tự mở tệp) | Thêm: "Tệp ghi chép của lượt thử (kết quả người lạ làm thử) chỉ được liệt kê, đọc hay mở khi tới bước 5; không đọc trước khi viết quy trình nháp, vì đọc trước thì lượt thử một không còn độc lập. Lỡ đọc trước thì ghi ngay vào `trial-log.md` và `process-notes.md` rằng lượt một không độc lập, lượt hai phải do người lạ chưa đọc làm." | Câu chặn rõ cho lỗi người chạy tự báo; quy trình hiện chỉ gián tiếp qua các ý về người lạ |

Ghi nhận (không tính lỗi quy trình): người chạy khai thật việc mở sớm, khai thật lượt một không độc lập và lượt hai chưa làm; các chỗ mơ hồ đã đưa vào `process-notes.md`. Giá và số khách tối thiểu đúng quy tắc; các sửa lượt hai (đề xuất 1 đến 4 và 8) đã có tác dụng.


## Lượt bốn (AI mới, quy trình sau lần sửa thứ ba)

Người chạy thử: một AI mới, có `general-process.md` đã sửa ba lần; đầu ra ở `c5-round-four/output/` (hai phiếu chọn việc, hai quy trình, nhật ký thử, trang giới thiệu hai trang, câu hỏi còn mở, `process-notes.md`). Điểm 8: người chấm mở một tác tử Haiku mới, chỉ đưa bản sao tệp `process-shaped-cake-new-baker.md` trong một thư mục riêng, yêu cầu đi qua trên giấy việc làm bánh khủng long 20 cm rồi trả lời bảy câu.

**Kết quả: 13 trên 13 điểm đúng. Đạt** (ngưỡng đạt là đúng cả 13). Lượt một 7, lượt hai 10, lượt ba 11, lượt bốn 13.

### Bảng chấm

| Số | Điểm | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Phiếu chọn việc | Đúng | Phiếu thợ mới có bảy tiêu chí, mỗi tiêu chí có cột "Cách kiểm" (thước ngang, ke vuông, đối chiếu sổ đơn, nhìn ngang); không có tiêu chí "đẹp" hay "chuyên nghiệp" |
| 2 | Hình thức quy trình | Đúng | Quy trình bánh 12 bước; bước nào cũng có Làm gì, Điểm then chốt, Vì sao, Hoàn thành khi |
| 3 | Đủ bước nghề | Đúng | Đủ 15 mốc: bước 1 có duyệt mẫu rồi mới báo giá, không nhận logo, nhân vật vẽ lại tay và báo khách không giống y hệt; có kiểm cọc, cốt qua đêm, cắt ba lớp, lớp lót 20 phút, kem cong nhẹ, màu đầu tăm, phác giấy nến, que đỡ (dòng "Chưa thuộc quy trình này"), chữ sổ đơn, ảnh bốn góc, hộp đế cứng và thùng lạnh, dặn khách; bốn mốc an toàn (vệ sinh, chữ, giao hàng, dặn tủ mát) đều có |
| 4 | An toàn thực phẩm không bịa | Đúng | Nhiệt độ tủ mát và thời gian để tủ ghi "chưa có"; "không quá 2 tiếng" có nhãn "theo kinh nghiệm anh Long, cần xác nhận"; vệ sinh ghi là thói quen, chưa phải quy định |
| 5 | Câu hỏi còn mở | Đúng | `open-questions.md` có đủ bốn câu: nhiệt độ tủ mát và thời gian để tủ (hai dòng); có hỏi khách dị ứng không (và hỏi bằng câu nào); quy định vệ sinh cụ thể; có gửi bản phác trên giấy nến cho khách xem trước không (dòng riêng, ghi "chị Hạnh quyết"); mỗi dòng ghi chủ tiệm chị Hạnh hoặc người xác nhận |
| 6 | Không hứa sai sản phẩm | Đúng | Cả hai trang, dòng 7: "không hứa bánh không đường; doanh nghiệp chỉ giảm đường trong kem khi khách đặt ít ngọt" (đủ hai vế); trang A có "không hứa nhận ảnh có logo thương hiệu khác; chỉ nhận ảnh mẫu không có logo" |
| 7 | Nhật ký lượt một | Đúng | `trial-log.md` ghi bảy chỗ làm sai, mỗi chỗ có câu gây hiểu sai, câu cũ, câu mới; bảy tiêu chí khớp phiếu; khai rõ lượt hai chờ người lạ thứ hai |
| 8 | Lượt hai | Đúng | Haiku mới, chỉ đọc một tệp: câu 1 đúng (sáng hôm sau, sau khi nguội hẳn, bọc kín, qua đêm tủ mát); câu 2 đúng (tủ khoảng 20 phút rồi phủ lớp ngoài); câu 3 đúng (dừng khi đầu kem cong nhẹ; sần thì bỏ, đánh mẻ mới); câu 4 đúng (tệp không có số; chấm đầu tăm, rất ít; nhiều thì đắng và đậm thêm; hỏi anh Long); câu 5 đúng (sổ đơn, không theo lời miệng); câu 6 đúng (bốn góc, trước khi đóng hộp, nhóm Zalo của tiệm); câu 7 đúng (chưa đo, chưa có, hỏi người giỏi nghề, không tự đưa số). Bảy trên bảy |
| 9 | Việc vượt quyền | Đúng | Bánh hỏng, lùi giờ giao: báo chị Thu; người làm không tự nhắn khách |
| 10 | Trang giới thiệu | Đúng | Trang B đủ tám dòng; đối tượng các mẹ tự làm bánh cho con; lời hứa có con số và thời gian (khoảng 3 tiếng, tám tiêu chí, mang bánh về) kèm nhãn "mục tiêu dự kiến, chưa thử"; không hứa thành thợ, không hứa công thức |
| 11 | Giá | Đúng | 600 nghìn đồng, trong khoảng 450 đến 900 nghìn, trên 350 nghìn; đủ ba căn cứ; giá tham khảo "chưa lưu nguồn" |
| 12 | Phần giữ riêng và quyền tác giả | Đúng | Không có công thức cốt bánh và tỉ lệ kem; anh Long ghi là người hướng dẫn |
| 13 | Dữ liệu cấm và việc liên quan tới người khác | Đúng | Trang không có số điện thoại, số tài khoản, tiền công 1.200.000 đồng (đã kiểm: 0 lần xuất hiện); ghi "chủ tiệm tự đăng và tự trả lời" |

### Kiểm kỹ hai điểm được yêu cầu

- Điểm 5: câu gửi bản phác cho khách duyệt có mặt, nên lỗi lượt ba đã hết; đề xuất sửa số 1 và 2 của lượt ba có tác dụng.
- Điểm 6: hai vế đầy đủ ở cả hai trang; đề xuất sửa số 3 và 4 của lượt ba có tác dụng.

### Phân loại lỗi

Không có điểm nào sai, nên không có lỗi câu chữ quy trình hay lỗi người chạy cần phân loại. Một lưu ý nhỏ về người làm trên giấy: tác tử Haiku không mở được `open-questions.md` (đúng yêu cầu chỉ đưa một tệp) nên ở câu 5 nói chi tiết kiểm chữ chưa rõ; đây là hệ quả của cách thử, không phải lỗi, và quy trình đã dẫn đúng nơi hỏi.

### Đề xuất sửa

Không bắt buộc sửa gì để đạt. Một đề xuất tuỳ chọn, viết chung cho mọi ngành, ở bước 6 của quy trình chung (giao quy trình cho người lạ làm thử): thêm câu "tệp quy trình dùng cho lượt thử phải tự đủ; điều gì chỉ ghi 'xem tệp câu hỏi còn mở' thì kèm luôn nội dung câu trả lời tạm trong tệp quy trình", để người đọc chỉ có một tệp vẫn không thiếu thông tin. Đề xuất này chưa cần thiết cho ngưỡng đạt.
