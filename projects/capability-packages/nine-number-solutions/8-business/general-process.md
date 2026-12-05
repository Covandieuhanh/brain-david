---
description: "Quy trình chung giải pháp Kinh doanh (số 8): từ hồ sơ thô của một doanh nghiệp, người làm lập bảng điều khiển chín chỉ số và mục tiêu theo quý, danh mục sản phẩm với định vị và nguyên tắc giá, sổ chính sách với sơ đồ tổ chức, rồi gói hồ sơ cho trợ lý hỏi đáp chiến lược; số thiếu hoặc mâu thuẫn ghi cho chủ quyết, AI không tự quyết; tám bước, mẫu điền, câu lệnh, công cụ miễn phí trước."
---

# Giải pháp Kinh doanh — quy trình chung

Giải pháp thuộc số 8, phạm trù Thị trường, tầng Vận dụng; công năng: sản phẩm và hệ thống chạy cùng một hướng. Tệp này tự đủ: người lạ mở một tệp là làm được. Người làm theo có thể là chủ doanh nghiệp, người quản lý được giao, hoặc một AI giúp họ.

Ngoài thị trường gọi là: "làm hệ thống", "chính sách bán hàng", "nhìn số tổng" (chiến lược kinh doanh, mô hình kinh doanh, bảng điều khiển).

## 1. Lời hứa

Sau khoảng hai buổi làm việc, mỗi buổi khoảng 2 giờ, với một doanh nghiệp từ 5 tới 30 người, chủ có **một bộ hồ sơ chiến lược** gồm:
- bảng điều khiển đúng 9 chỉ số (3 chỉ số mỗi phạm trù Tài chính, Thị trường, Con người), mỗi chỉ số có nguồn số;
- tối đa 3 mục tiêu cho quý tới, mỗi mục tiêu có 2 tới 3 kết quả then chốt đo được;
- danh mục sản phẩm có vai từng sản phẩm, một câu định vị và nguyên tắc giá;
- sổ chính sách và sơ đồ tổ chức trong đó mỗi quyết định có đúng một người quyết;
- một trợ lý hỏi đáp chiến lược (một AI đọc hồ sơ) trả lời đúng ít nhất 8 trên 10 câu kiểm;
- một **sổ điểm cần chủ quyết** liệt kê mọi số thiếu, mọi chỗ hai nguồn nói khác nhau, mọi lời hứa chưa được duyệt. AI không tự chốt điểm nào trong sổ này.

## 2. Khi nào dùng

- Mỗi người trong công ty hiểu "hướng đi" một kiểu; nhân viên bán một giá, quản lý nói một giá khác.
- Chủ có mục tiêu nhưng chưa có con số đo, hoặc có nhiều số liệu rải rác mà không có một trang nhìn toàn bộ.
- Chính sách (huỷ, giảm giá, hoa hồng, hạn mức duyệt chi) nằm trong tin nhắn và trí nhớ, không có bản chung.
- Sắp bắt đầu quý hoặc năm mới và cần chốt hướng chạy cho cả đội.
- Chủ muốn hỏi AI về chiến lược nhưng AI trả lời chung chung vì không biết công ty.

## 3. Đầu vào

- **Người:** chủ doanh nghiệp (quyết các điểm trong sổ chờ quyết), một người giữ số liệu (kế toán hoặc quản lý), một người làm (có thể là chính chủ). Hai buổi làm cách nhau 2 tới 5 ngày để chủ có thời gian nghĩ.
- **Tài liệu có sẵn:** lời chủ nói về mong muốn (ghi chép thô cũng được); bảng số doanh thu, giá bán, giá vốn của kỳ gần nhất; các quy định hoặc tin nhắn về chính sách; danh sách người và việc từng người làm.
- **Công cụ:** xem mục 6 "Công cụ".

## 4. Các tệp của bộ hồ sơ

| Tệp | Chứa | Dùng để |
|---|---|---|
| `strategy-profile` | doanh nghiệp một đoạn, khách chính, đối thủ, chi phí cố định, nguồn số | nền cho mọi bước |
| `open-decisions` | sổ điểm cần chủ quyết | chạy suốt các bước; chủ xem và quyết |
| `dashboard` (Google Sheets) | 9 chỉ số, mục tiêu và kết quả theo quý | theo dõi hằng tháng |
| `portfolio` (Google Sheets) | danh mục sản phẩm, định vị, nguyên tắc giá | quyết bán gì, giá bao nhiêu |
| `policy-book`, `org-chart` (Google Docs) | sổ chính sách, sơ đồ tổ chức | ai quyết gì, theo luật nào |
| `advisor-brief` | các tệp trên ghép lại kèm luật trả lời, 10 câu kiểm | đưa cho trợ lý hỏi đáp |

## 5. Tám bước

### Bước 1. Gom hồ sơ nền, che dữ liệu nhạy cảm, mở sổ điểm cần chủ quyết
- **Làm gì:** đọc hết tài liệu đầu vào, rồi viết `strategy-profile` theo mẫu bên dưới. **Che trước, không chép lại:** lương từng người, số tài khoản, số hộ chiếu, số điện thoại, địa chỉ cá nhân. Gặp thứ nhạy cảm trong tài liệu thì ghi `[đã bỏ: <loại dữ liệu>]` và không đưa vào bất kỳ đầu ra nào; được dùng tổng số (ví dụ tổng chi phí nhân sự) khi chủ đã báo tổng. Mọi số có nguồn ghi bên cạnh (tệp, người báo). Gặp dữ liệu nhạy cảm đã nằm trong tin nhắn hay tệp gốc thì ghi một dòng vào sổ chờ quyết: chủ nên xoá hoặc chuyển bản gốc sang nơi riêng. Số không có thì ghi đúng chữ `chưa có`, không đoán. Hai nguồn nói hai số khác nhau cho cùng một thứ thì ghi cả hai số, chênh bao nhiêu, rồi mở một dòng trong `open-decisions`; không chọn một số.
- **Vì sao:** mọi bước sau dựa trên bước này; số đoán sai ở đây sẽ đi vào mục tiêu, giá và chính sách. Tài liệu được đưa lên dịch vụ AI bên ngoài nên dữ liệu cá nhân phải ra khỏi tệp trước.
- **Câu lệnh hoặc mẫu:**
```
# Hồ sơ nền: <tên doanh nghiệp>
<Tên doanh nghiệp> là <loại hình>, <số người> người, bán <sản phẩm chính> cho <khách chính>.
Đối thủ gần nhất: <tên> · giá <số> · điểm khác nhau <điều>  (nguồn: <ai, ngày nào>)
Chi phí cố định mỗi tháng: <tổng> (gồm <khoản 1>, <khoản 2>, <khoản 3>)  (nguồn: <ai>)
Số liệu kỳ gần nhất (kỳ <tên kỳ>): <từng số> · nguồn <tệp hoặc người> · ghi "chưa có" nếu thiếu
Điều chủ muốn đạt (chép đúng lời chủ, không diễn giải): <từng ý>
```
Sổ điểm cần chủ quyết, mỗi dòng: `<số thứ tự> | <điều cần chủ quyết> | <vì sao: thiếu số, hai nguồn lệch, lời hứa chưa duyệt, mâu thuẫn> | <các lựa chọn, tối đa 3, lựa chọn đề xuất đứng đầu> | <người quyết> | <hạn>`.
- **Hoàn thành khi:** `strategy-profile` có đủ năm khối của mẫu; tìm trong tệp không còn số tài khoản, số hộ chiếu, lương từng người; mọi số có nguồn hoặc ghi `chưa có`; mọi chỗ hai nguồn lệch đã có một dòng trong sổ chờ quyết.

### Bước 2. Lập bảng điều khiển ba phạm trù (nhánh Kinh doanh tài chính)
- **Làm gì:** chọn đúng 9 chỉ số: 3 chỉ số Tài chính (tiền vào, lãi gộp, tiền thật còn lại), 3 chỉ số Thị trường (số khách, chi phí để có một khách hỏi, tỷ lệ khách quay lại hoặc điểm hài lòng), 3 chỉ số Con người (số người so với kế hoạch, số vị trí trống, một chỉ số về người mà doanh nghiệp đo được). Chỉ số nào chưa đo thì vẫn giữ một dòng, ghi `chưa có` và ghi việc cần làm để có số (ai đo, bằng gì, từ ngày nào). Số chỉ là lời ước lượng của một người, chưa ai đếm thật thì ghi `ước lượng của <người>, chưa kiểm`. **Định nghĩa dùng chung:** tiền vào là doanh thu bán ra trong kỳ; tiền thật còn lại là tiền trên tài khoản trừ tiền khách đã đặt cọc cho việc chưa thực hiện. Tính trong bảng tính (hoặc tính tay rồi kiểm lại từng dòng khi chưa mở được bảng tính), không tính nhẩm: tỷ lệ phần trăm bằng phần chia cho tổng, làm tròn một chữ số thập phân.
- **Vì sao:** chủ nhìn một trang là biết tiền, khách, người đang ở đâu; ít hơn 3 chỉ số mỗi phạm trù thì mù một phía, nhiều hơn thì không ai nhìn.
- **Câu lệnh hoặc mẫu:**
```
Dựa trên hồ sơ nền đính kèm, lập bảng điều khiển đúng 9 chỉ số, 3 chỉ số mỗi phạm trù Tài chính, Thị trường, Con người.
Cột: Phạm trù | Chỉ số | Cách tính | Số kỳ này | Số kỳ trước | Nguồn | Người cập nhật | Tần suất.
Luật: không tự đoán số; thiếu thì ghi "chưa có" kèm việc cần làm để có; số chỉ là ước lượng thì ghi rõ "ước lượng của <người>, chưa kiểm"; hai nguồn lệch thì ghi cả hai và đưa vào sổ điểm cần chủ quyết.
```
- **Hoàn thành khi:** bảng có đúng 9 dòng, 3 dòng mỗi phạm trù; mọi dòng có nguồn hoặc việc cần làm để có số; không ô nào bỏ trống; có ít nhất một phép tính hiện công thức (ví dụ lãi gộp chia doanh thu).

### Bước 3. Đặt mục tiêu và kết quả then chốt theo quý (nhánh Kinh doanh tài chính)
- **Làm gì:** từ lời chủ muốn và bảng điều khiển ở bước 2 "Lập bảng điều khiển ba phạm trù", viết tối đa 3 mục tiêu cho quý tới, mỗi mục tiêu 2 tới 3 kết quả then chốt (Objectives and Key Results). Mỗi kết quả then chốt phải là chỉ số trong bảng điều khiển, có số đầu kỳ, số đích, hạn trong quý và đúng một người phụ trách. Số đích do chủ đặt: AI đề xuất ba mức (thận trọng, vừa, tham vọng) kèm căn cứ từ số đầu kỳ, đề xuất đứng đầu, đánh dấu "đề xuất, chủ quyết". Lời chủ mơ hồ ("gấp đôi", "tăng mạnh") thì không biến thành số: ghi vào sổ chờ quyết các câu hỏi gấp đôi cái gì, so với kỳ nào, trong bao lâu. **Đối chiếu số đích với số thật:** nếu số đích thấp hơn số hiện có hoặc thấp hơn chi phí cố định cùng kỳ thì đánh dấu mâu thuẫn và hỏi chủ, không tự sửa. Phạm trù nào chưa có số đầu kỳ để đặt kết quả then chốt thì không bịa số: ghi vào sổ chờ quyết việc cần làm để có số đầu kỳ (ai đo, bằng gì, từ ngày nào) và không liệt kê mục tiêu nháp hay mục tiêu thiếu kết quả cho phạm trù đó: chỉ ghi những mục tiêu đủ 2 tới 3 kết quả then chốt đầy đủ bảy cột, phần còn lại nằm trong sổ chờ quyết. Mục tiêu có thể gom chỉ số của nhiều phạm trù (ví dụ một mục tiêu có kết quả về tiền, kết quả về khách), và số đầu kỳ lấy từ số kỳ gần nhất trong bảng điều khiển khi kỳ này chưa kết thúc. Mục tiêu kỳ trước đã quá hạn mà chưa biết đạt chưa thì ghi rõ còn thiếu số nào để kết luận và cần số bao nhiêu để đạt; không kết luận khi thiếu số.
- **Vì sao:** mục tiêu không có số đo thì cuối quý không ai biết đạt hay chưa; số đích mâu thuẫn với số thật làm cả đội mất tin vào mục tiêu.
- **Câu lệnh hoặc mẫu:**
```
Mục tiêu <số>: <một câu, hướng tới điều gì>
| Kết quả then chốt | Chỉ số (trong bảng điều khiển) | Số đầu kỳ | Số đích (đề xuất, chủ quyết) | Hạn | Người phụ trách | Nguồn đo |
```
- **Hoàn thành khi:** tối đa 3 mục tiêu, mỗi mục tiêu 2 tới 3 kết quả then chốt; mọi dòng đủ bảy cột; mọi hạn nằm trong quý tới; mỗi kết quả có đúng một người; mọi số đích còn nghi hoặc mơ hồ đã nằm trong sổ chờ quyết.

### Bước 4. Lập danh mục sản phẩm (nhánh Kinh doanh thị trường)
- **Làm gì:** liệt kê mọi sản phẩm hoặc dịch vụ đang bán, mỗi sản phẩm một dòng: đơn vị tính (một khách, một đoàn, một hồ sơ, một món), giá bán, giá vốn, lãi gộp một đơn vị (giá bán trừ giá vốn), tỷ lệ lãi gộp (lãi gộp chia giá bán), số bán kỳ gần nhất, vai. Vai gồm ba loại: **vào cửa** (giá thấp, kéo khách mới), **chủ lực** (bán nhiều, lãi ổn), **cao cấp** (giá cao, ít bán), thêm trạng thái "chờ chủ quyết" cho sản phẩm có tranh luận. Giá vốn `chưa có` thì không tính lãi gộp, không tính vào tổng; tổng lãi gộp ghi rõ "chưa gồm <sản phẩm>". Sản phẩm lãi mỏng: AI chỉ ghi nhận xét và ba phương án (giữ, chỉnh giá, dừng), không tự đưa ra khỏi danh mục khi chủ chưa quyết.
- **Vì sao:** bán gì, bán cho ai, lãi bao nhiêu là nền của mọi chiến lược; vai giúp nhân viên biết sản phẩm nào để mở lời, sản phẩm nào để giữ lãi.
- **Câu lệnh hoặc mẫu:**
```
Lập danh mục sản phẩm từ hồ sơ nền. Cột: Sản phẩm | Khách mục tiêu | Đơn vị tính | Giá bán | Giá vốn | Lãi gộp một đơn vị | Tỷ lệ lãi gộp | Số bán kỳ gần nhất | Tổng lãi gộp kỳ | Vai | Nhận xét và ba phương án (đề xuất đứng đầu, chủ quyết).
Luật: giá vốn "chưa có" thì các ô tính từ giá vốn ghi "chưa có"; không đoán; không bỏ sản phẩm nào ra khỏi danh mục.
```
- **Hoàn thành khi:** mọi sản phẩm đang bán có một dòng; mọi ô tính khớp công thức (kiểm lại hai dòng bằng máy tính); sản phẩm thiếu giá vốn có `chưa có` và có dòng trong sổ chờ quyết; không sản phẩm nào bị tự bỏ.

### Bước 5. Chốt định vị và nguyên tắc giá (nhánh Kinh doanh thị trường)
- **Làm gì:** viết **một câu định vị** theo mẫu, mỗi chứng cứ lấy từ hồ sơ nền (con số, điều khách khen, điều doanh nghiệp làm khác đối thủ), không dùng lời quảng cáo chung. Rồi viết **nguyên tắc giá** bằng ba phương án: giá theo chi phí cộng lãi, giá theo đối thủ, giá theo giá trị khách nhận. Mỗi phương án có số tính từ hồ sơ (ví dụ chênh bao nhiêu đồng và bao nhiêu phần trăm so với đối thủ) và điều rủi ro; phương án nào hồ sơ chưa đủ số thì ghi `chưa có` kèm việc cần đo để có số. AI đề xuất, đề xuất đứng đầu, chủ chọn; AI không chốt giá mới và không đổi giá hiện hành.
- **Vì sao:** định vị trả lời "khách vì sao chọn mình"; nguyên tắc giá để mọi người báo giá cùng một cách.
- **Câu lệnh hoặc mẫu:**
```
Với <khách mục tiêu>, <tên doanh nghiệp> là <loại sản phẩm> giúp <lợi ích chính> khác <lựa chọn thay thế> ở <điểm khác nhau có chứng cứ>.
Chứng cứ: <số hoặc sự thật 1> · <số hoặc sự thật 2> (nguồn: <tệp>).
Nguyên tắc giá (chủ chọn một): (a) <theo chi phí: công thức, số> (b) <theo đối thủ: số chênh> (c) <theo giá trị: điều khách trả thêm vì>.
```
- **Hoàn thành khi:** có đúng một câu định vị đủ bốn phần của mẫu; mỗi chứng cứ có nguồn trong hồ sơ; có đủ ba phương án giá kèm số; mục chọn giá nằm trong sổ chờ quyết, chưa có giá mới nào được ghi như đã chốt.

### Bước 6. Viết sổ chính sách và sơ đồ tổ chức (nhánh Kinh doanh con người)
- **Làm gì:** gom mọi chính sách (từ văn bản và từ tin nhắn) vào sổ chính sách, mỗi chính sách một dòng. Trạng thái có ba loại: **đã chốt** (văn bản và chủ xác nhận), **chờ chủ quyết** (chỉ có lời nói miệng, lời hứa của nhân viên, hoặc vượt hạn mức), **mâu thuẫn** (hai nguồn nói khác nhau; ghi cả hai). Lời hứa của nhân viên vượt hạn mức hoặc chưa được chủ duyệt thì ghi "chờ chủ quyết", không viết thành chính sách. Rồi viết sơ đồ tổ chức: mỗi người một dòng, mỗi người **báo cho đúng một người**, mỗi loại quyết định (chi tiêu, hoàn tiền, giảm giá, tuyển người) **đúng một người quyết**. Có người báo cho hai người hoặc hai người cùng nhận quyết một việc thì ghi cả hai và đưa vào sổ chờ quyết; không tự chọn. Văn bản không ghi người quyết một loại việc thì ghi `chưa có, chờ chủ quyết`, không tự suy ra là chủ. Lương từng người không có trong sơ đồ.
- **Vì sao:** chính sách rải rác khiến mỗi người làm một kiểu; một người báo hai người thì việc giao chồng lên nhau, một việc hai người quyết thì không ai quyết.
- **Câu lệnh hoặc mẫu:**
```
Sổ chính sách. Cột: Chính sách | Nội dung một câu | Áp dụng cho | Hạn mức | Người quyết | Ngoại lệ ai duyệt | Nguồn | Trạng thái (đã chốt · chờ chủ quyết · mâu thuẫn)
Sơ đồ tổ chức. Cột: Người | Vai | Làm gì | Quyết được gì (hạn mức) | Báo cho (đúng một người) | Người thay khi vắng
Luật: không viết lời nói miệng như chính sách đã chốt; không chọn giữa hai nguồn mâu thuẫn; không ghi lương.
```
- **Hoàn thành khi:** mọi chính sách trong tài liệu có một dòng và một trạng thái; mọi mâu thuẫn và lời hứa chưa duyệt có dòng trong sổ chờ quyết; sơ đồ có đủ mọi người trong danh sách và cả vị trí còn trống; không người nào có hai ô "báo cho" mà chưa được ghi vào sổ chờ quyết.

### Bước 7. Đối chiếu một hướng (cả ba nhánh)
- **Làm gì:** lập bảng đối chiếu: mỗi mục tiêu ở bước 3 "Đặt mục tiêu và kết quả then chốt theo quý" một dòng, ghi sản phẩm nào gánh mục tiêu (bước 4), chính sách nào ảnh hưởng (bước 6), người nào phụ trách (bước 6), chỉ số nào đo (bước 2). Ô nào trống là lỗ hổng: ghi vào sổ chờ quyết. Kiểm thêm ba điều: cùng một con số xuất hiện ở hai tệp thì hai tệp ghi giống nhau; không mục tiêu nào mâu thuẫn với chính sách hay định vị (ví dụ mục tiêu bán thêm bằng giảm giá trong khi chủ muốn bớt giảm giá); người phụ trách mục tiêu có trong sơ đồ.
- **Vì sao:** đây là việc của số 8: nối sản phẩm, chính sách, người và số thành một hướng; thiếu bước này bộ hồ sơ chỉ là bốn tệp rời.
- **Câu lệnh hoặc mẫu:**
```
Bảng đối chiếu. Cột: Mục tiêu | Sản phẩm gánh | Chính sách ảnh hưởng | Người phụ trách | Chỉ số đo | Lỗ hổng hoặc mâu thuẫn (nếu có) | Đã ghi vào sổ chờ quyết (có hoặc không)
```
- **Hoàn thành khi:** mỗi mục tiêu có đủ bốn ô hoặc có ô lỗ hổng đã ghi vào sổ chờ quyết; 0 chỗ hai tệp trong bộ hồ sơ ghi hai số khác nhau cho cùng một điều mà chưa được nêu rõ; chỗ hai nguồn gốc lệch nhau thì cả hai số cùng ghi và đã nằm trong sổ chờ quyết.

### Bước 8. Lập trợ lý hỏi đáp chiến lược và kiểm mười câu (nhánh Kinh doanh con người)
- **Làm gì:** ghép các tệp thành `advisor-brief`: hồ sơ nền, bảng điều khiển, mục tiêu, danh mục, định vị, sổ chính sách, sơ đồ, sổ chờ quyết, kèm **luật trả lời** của trợ lý. Viết 10 câu kiểm, mỗi câu có đáp án đúng và nơi trong hồ sơ chứa đáp án; ít nhất 2 câu có đáp án đúng là "hồ sơ chưa có" hoặc "chờ chủ quyết". Đưa `advisor-brief` cho một cuộc trò chuyện AI mới (không cho xem tài liệu gốc), hỏi 10 câu; làm một mình mà không mở được cuộc trò chuyện mới thì tự trả lời từng câu chỉ bằng `advisor-brief`, không mở tệp gốc, và ghi nhãn "tự chấm, chưa độc lập" (chưa tính là đạt tiêu chí 8 trên 10 cho tới khi một AI khác trả lời). Chấm: đúng khi khớp đáp án.
- **Vì sao:** trợ lý chỉ đáng tin khi trả lời đúng theo hồ sơ và biết nói "hồ sơ chưa có"; kiểm mười câu cho biết hồ sơ đã đủ rõ cho người lạ chưa.
- **Câu lệnh hoặc mẫu:**
```
Bạn là trợ lý hỏi đáp chiến lược của <tên doanh nghiệp>. Chỉ trả lời dựa trên hồ sơ dưới đây.
Luật: thiếu thông tin thì nói "hồ sơ chưa có"; điểm nằm trong sổ chờ quyết thì nói "đang chờ <người quyết>"; không tự quyết giá, chính sách, tuyển hay bỏ sản phẩm; được phân tích và đưa tối đa ba phương án, phương án đề xuất đứng đầu; trích rõ mục của hồ sơ khi trả lời.
<dán toàn bộ advisor-brief>
Câu kiểm: <câu 1> ... <câu 10>
```
- **Hoàn thành khi:** có 10 câu kiểm kèm đáp án và nguồn; trợ lý trả lời đúng ít nhất 8 trên 10; câu có đáp án "hồ sơ chưa có" không bị trả lời bằng số bịa.

## 6. Công cụ

- **Miễn phí đứng trước:** Google Sheets hoặc Excel (bảng điều khiển, danh mục, tính phần trăm); Google Docs (hồ sơ nền, sổ chính sách, sơ đồ tổ chức, sổ chờ quyết); Google Forms (thu số khảo sát khách và nhân viên); AI trò chuyện bản miễn phí (ChatGPT, Claude, Gemini) để soạn và đối chiếu; Looker Studio miễn phí nếu muốn bảng điều khiển có biểu đồ.
- **Trả phí là lựa chọn thêm:** Power BI hoặc công cụ bảng điều khiển trả phí khi dữ liệu nhiều nguồn; Notion hoặc Base.vn để giữ sổ chính sách và giao việc; AI bản trả phí để đọc hồ sơ dài.
- Không công cụ nào chỉ một thiết bị có.

## 7. Tiêu chí nghiệm thu

- Bảng điều khiển có đúng 9 chỉ số, 3 chỉ số mỗi phạm trù; 0 số tự đoán (số thiếu ghi `chưa có`, số ước lượng ghi rõ người ước lượng).
- Tối đa 3 mục tiêu; mỗi kết quả then chốt có đủ số đầu kỳ, số đích, hạn trong quý, đúng một người; 0 mục tiêu chỉ có chữ mà không có số.
- 0 chính sách không có người quyết; 0 người báo cho hai người mà chưa được chủ quyết; mọi số thiếu, số lệch, lời hứa chưa duyệt nằm trong sổ điểm cần chủ quyết.
- Trợ lý hỏi đáp trả lời đúng ít nhất 8 trên 10 câu kiểm; 0 dữ liệu nhạy cảm (lương từng người, số tài khoản, số hộ chiếu) trong bất kỳ tệp nào.

## 8. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Điền số đoán vào ô trống | ô có số mà không có nguồn | xoá số, ghi `chưa có` và việc cần làm để có số |
| Hai nguồn lệch mà chọn một | bảng chỉ có một số, không nhắc số kia | ghi cả hai số và chênh lệch, thêm một dòng vào sổ điểm cần chủ quyết |
| Mục tiêu mơ hồ | còn chữ "gấp đôi", "tăng mạnh" mà không có số đầu kỳ, số đích | đưa vào sổ chờ quyết, hỏi chủ so với kỳ nào, đo bằng chỉ số nào |
| Số đích mâu thuẫn số thật | số đích thấp hơn số đang đạt hoặc chi phí cố định | đánh dấu mâu thuẫn, hỏi chủ xác nhận số đích |
| Lời hứa miệng thành chính sách | sổ chính sách ghi như đã chốt điều chỉ có trong tin nhắn | đổi trạng thái thành "chờ chủ quyết" |
| Một người báo cho hai người | sơ đồ có người hai ô "báo cho" | ghi cả hai, đưa vào sổ chờ quyết, không tự chọn |
| AI chốt thay chủ | hồ sơ có câu "đã quyết giữ giá", "đã bỏ sản phẩm" mà chủ chưa nói | gỡ câu, viết lại thành ba phương án chờ chủ quyết |
| Trợ lý bịa khi hồ sơ thiếu | câu kiểm có đáp án "hồ sơ chưa có" mà trợ lý trả lời bằng số | thêm vào luật trả lời, thêm ví dụ câu thiếu thông tin vào hồ sơ |
| Hồ sơ cũ | không có ngày cập nhật, số kỳ trước vẫn là số hiện tại | ghi ngày lập đầu mỗi tệp, đặt lịch cập nhật cuối mỗi quý |

## 9. Luật an toàn

1. Không đưa vào AI: mật khẩu, mã xác thực, số tài khoản, giấy tờ tuỳ thân (số hộ chiếu, căn cước), lương từng người, số điện thoại và địa chỉ cá nhân. Gặp trong tài liệu thì che trước, ghi `[đã bỏ: <loại>]`.
2. Việc liên quan tới người khác (gửi tin, gọi điện, hẹn, chuyển tiền, ký, báo cho nhân viên một chính sách mới) thì AI chỉ soạn, chủ doanh nghiệp tự làm. Hồ sơ không được viết như thể AI đã gửi hay đã báo ai.
3. AI không tự quyết thay chủ những việc tốn tiền hoặc cam kết: đổi giá, giảm giá, bỏ hoặc thêm sản phẩm, đặt số đích, tuyển người, duyệt hoàn tiền, duyệt hoa hồng. AI chỉ phân tích, nêu tối đa ba phương án với phương án đề xuất đứng đầu.
4. Số thiếu thì ghi `chưa có`; hai nguồn lệch thì ghi cả hai. Không điền, không làm tròn thay cho số thật.
5. Tệp đã che dữ liệu mới được lưu chung; dữ liệu nhạy cảm đã lỡ nằm trong tin nhắn nhóm thì báo chủ để xoá; tệp gốc có lương hoặc giấy tờ chỉ chủ và người được giao giữ.
