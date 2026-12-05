---
description: "Quy trình chung của giải pháp Bán hàng (số 4, phạm trù Tài chính, tầng Thấu hiểu): tám bước đưa ghi chép bán hàng rời rạc thành một sổ khách theo giai đoạn phễu có người phụ trách và hành động tiếp theo, sổ cọc và tiền phải thu, kịch bản chốt đơn soạn sẵn, dự báo doanh thu theo xác suất chủ tự đặt, bảng chia khách và chỉ tiêu, bài đào tạo nhân viên bán hàng mới; AI chỉ soạn, chủ và nhân viên tự gửi, tự quyết giá."
---

# Giải pháp Bán hàng — quy trình chung

Giải pháp số 4, phạm trù Tài chính, tầng Thấu hiểu, công năng: dòng tiền đều và một nền tảng bán chủ động, không phụ thuộc kênh của người khác.

Ngoài thị trường gọi là: "chốt đơn", "lên đơn", "phễu bán hàng" (tên chuẩn: phễu bán hàng và quản lý bán hàng, Sales Pipeline và Sales Management).

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, người phụ trách bán hàng, hoặc một AI được giao giúp họ.

## 1. Lời hứa

Sau lần chuẩn bị đầu khoảng 90 phút, rồi mỗi tuần khoảng 45 phút, chủ có năm tệp:
- **một sổ bán hàng** (`sales-sheet.md`) mà mỗi khách và mỗi đơn có đúng một dòng, một giai đoạn phễu, một người phụ trách và một hành động tiếp theo có hạn; 0 khách trùng; việc im lặng quá hạn đã được gắn cờ;
- **sổ cọc và tiền phải thu** trong cùng tệp: mọi khoản có số tiền, hạn và trạng thái "đã đối chiếu" hoặc "chưa đối chiếu"; khoản quá hạn đứng đầu;
- **kịch bản chốt đơn** (`scripts.md`): mỗi khách đang chờ có một câu soạn sẵn, gửi được sau khi sửa nhiều nhất một chỗ;
- **báo cáo tuần** (`weekly-sheet.md`): dự báo doanh thu tính đúng từ xác suất do chủ đặt, và bảng chỉ tiêu từng nhân viên so với tiến độ ngày;
- **một bài đào tạo một trang** (`training-lesson.md`) cho nhân viên bán hàng mới.

AI không gửi tin nào, không quyết giảm giá, không tự đoán số còn thiếu.

## 2. Khi nào dùng

- Khách hỏi giá rồi biến mất, không ai nhớ ai đang giữ khách nào hay đã báo giá chưa.
- Chủ không biết tháng này sẽ thu được bao nhiêu, chỉ biết "có vẻ ổn".
- Tiền cọc và tiền còn nợ nằm trong tin nhắn, trong đầu nhân viên, trong vài bảng khác nhau.
- Nhân viên mới vào, mỗi người bán một kiểu, chủ không có tài liệu để dạy.

## 3. Đầu vào

- **Người:** chủ (hoặc người phụ trách bán hàng) khoảng 90 phút lần đầu, rồi khoảng 45 phút mỗi tuần vào một giờ cố định, tốt nhất sáng thứ Hai.
- **Tài liệu có sẵn:** bảng giá và chính sách (giảm giá, cọc, giao hàng), ghi chép khách (bảng tính hoặc sổ tay, được phép lộn xộn), tin nhắn trong tuần với khách và trong nhóm nhân viên, danh sách nhân viên cùng chỉ tiêu kỳ này.
- **Công cụ:** AI trò chuyện bản miễn phí (ChatGPT, Gemini hoặc Claude); Google Sheets hoặc Excel; Google Docs.

## 4. Năm tệp và đầu ra của ba nhánh

| Tệp | Chứa | Nhánh |
|---|---|---|
| `sales-setup.md` | giai đoạn phễu, xác suất, chính sách, nhân viên, chỉ tiêu, luật bán hàng | dùng chung, làm một lần |
| `sales-sheet.md` | bảng khách theo giai đoạn; bảng cọc và tiền phải thu | Bán hàng thị trường; Bán hàng tài chính |
| `scripts.md` | câu chốt đơn soạn sẵn | Bán hàng thị trường |
| `weekly-sheet.md` | dự báo doanh thu; chia khách; chỉ tiêu và thành tích | Bán hàng tài chính; Bán hàng con người |
| `training-lesson.md` | bài đào tạo nhân viên mới | Bán hàng con người |

## 5. Tám bước

### Bước 1. Chuẩn bị một lần: tệp thiết lập bán hàng
- **Làm gì:** điền `sales-setup.md` từ lời chủ và hồ sơ công ty: các giai đoạn phễu với điều kiện vào kiểm được, xác suất chốt **do chủ nói** cho từng giai đoạn, chính sách cọc, giảm giá, giao hàng, danh sách nhân viên với hạn mức giảm, chỉ tiêu kỳ này, quy tắc chia khách. Chỗ chủ chưa nói thì ghi "chủ chưa nói", không điền thay.
- **Vì sao:** mọi bước sau chỉ chạy đúng khi mọi người cùng hiểu một giai đoạn nghĩa là gì và ai được quyết điều gì. Xác suất là phán đoán của chủ, AI không có căn cứ để đặt.
- **Câu lệnh hoặc mẫu:** dán tài liệu của công ty rồi dán câu lệnh sau.
```
Hãy điền tệp sales-setup.md theo mẫu bên dưới, chỉ từ tài liệu tôi đưa.
Chỗ tài liệu không nói thì ghi "chủ chưa nói", không tự đoán số nào.
Hai nguồn nói khác nhau về cùng một số thì liệt kê cả hai ở mục "Chủ cần xác nhận".
Mẫu:
# Thiết lập bán hàng <công ty> · kỳ <từ ngày> đến <đến ngày> (<số ngày của kỳ> ngày)
## Giai đoạn phễu (điều kiện vào kiểm được từ ghi chép · xác suất chủ đặt)
1. Mới hỏi: khách hỏi, chưa nhận báo giá có số tiền · <xác suất>
2. Đã báo giá: khách đã nhận báo giá có số tiền, không phản hồi về giá hay điều kiện trong <số> ngày gần nhất · <xác suất>
3. Đang thương lượng: khách trả lời lại về giá hoặc điều kiện trong <số> ngày gần nhất · <xác suất hoặc "chủ chưa nói">
4. Đã cọc: người giữ tiền xác nhận đã thấy tiền cọc, hoặc đơn dưới ngưỡng cọc khách đã xác nhận mua · <xác suất>
5. Đã giao và thu đủ · không nhân xác suất
6. Mất hoặc ngưng: chỉ chủ được chuyển vào · không nhân xác suất
## Luật cờ
- Im lặng quá <số> ngày ở giai đoạn 2 hoặc 3: cờ "cần hỏi lại".
- Im lặng quá <số> ngày: cờ "chờ chủ quyết", không tính vào dự báo chính.
## Chính sách: cọc <tỷ lệ> cho đơn từ <ngưỡng> · giảm giá · giao hàng · hàng không bán
## Nhân viên: tên · việc · hạn mức giảm · chỉ tiêu kỳ này · đã chốt tới hôm nay · ghi chú
## Quy tắc chia khách (theo thứ tự ưu tiên; chưa nói thứ tự thì ghi "chủ chưa nói")
## Người quyết: giảm vượt hạn mức · cọc · tiền · ngưng khách
## Chủ cần xác nhận
```
- **Hoàn thành khi:** mọi dòng của mẫu có nội dung hoặc chữ "chủ chưa nói"; không ô nào có số mà tài liệu không chứa; mục "Chủ cần xác nhận" liệt kê đủ mọi chỗ hai nguồn lệch nhau.

### Bước 2. Gom khách vào một sổ, che dữ liệu, bỏ trùng (nhánh Bán hàng thị trường)
- **Làm gì:** đưa mọi ghi chép khách và tin nhắn trong kỳ cho AI, mỗi khách và mỗi đơn **một dòng** trong `sales-sheet.md`. Che trước khi đưa vào AI: số điện thoại thành `09xx xxx xxx`, số tài khoản, số căn cước và giấy tờ thành `[đã che]`, địa chỉ nhà thành `[địa chỉ đã che]`. Hai dòng cùng khách và cùng nội dung thì gộp thành một, giữ ngày tin mới nhất, ghi mã các dòng đã gộp.
- **Vì sao:** một khách nằm hai dòng thì giá trị đếm đôi, dự báo sai; dữ liệu nhạy cảm đưa lên dịch vụ AI bên ngoài thì không lấy lại được.
- **Câu lệnh hoặc mẫu:**
```
Đây là sales-setup.md, ghi chép khách và tin nhắn tuần <từ ngày> đến <đến ngày>. Hôm nay là <ngày>.
1. Nhắc lại dữ liệu nhạy cảm bạn thấy (chỉ nói loại và vị trí, không chép lại số).
2. Lập bảng, mỗi khách hoặc đơn một dòng, cột: Mã | Khách | Nội dung | Giá trị (đồng) | Ngày tin cuối | Người phụ trách hiện có | Nguồn (số tin hoặc mã dòng).
3. Khách xuất hiện hai lần: gộp, ghi "gộp <mã>".
4. Giá trị: lấy đúng số khách đã nhận trong báo giá. Chưa báo giá thì tính theo bảng giá, ghi "tính theo bảng giá, chưa báo". Thiếu số lượng hoặc đơn giá thì chỉ ghi phần có số và ghi "thiếu: <phần nào>"; không đoán. Khách hỏi giá riêng (giá sỉ, giá đơn lớn) mà chủ chưa nói giá đó: vẫn tính theo bảng giá niêm yết và ghi "tính theo bảng giá, chưa báo; giá riêng chờ chủ"; đó không phải "thiếu".
5. Khách hỏi hàng ngoài danh mục thì lập dòng riêng "ngoài danh mục", không giá trị.
```
- **Hoàn thành khi:** không còn khách nào có hai dòng; mỗi dòng có mã nguồn; tìm trong tệp không còn dãy từ 9 chữ số trở lên chưa che; mọi ô giá trị là số có trong tài liệu, hoặc có ghi "tính theo bảng giá", hoặc ghi "thiếu".

### Bước 3. Xếp giai đoạn phễu và hành động tiếp theo (nhánh Bán hàng thị trường)
- **Làm gì:** xếp mỗi dòng vào đúng một giai đoạn theo **điều kiện vào** ở `sales-setup.md`, chỉ dựa vào bằng chứng trong ghi chép; tính số ngày im lặng từ ngày tin cuối tới hôm nay; gắn cờ theo luật cờ; mỗi dòng có đúng một hành động tiếp theo, một hạn, một người làm. Lời hứa của nhân viên với khách mà chưa có bằng chứng đã làm thì thành hành động có hạn là chính hôm nay. Mỗi tin của khách thuộc một trong bốn loại: hỏi mới, hỏi hoặc đòi về giá, hỏi về hạn giao hoặc điều kiện giao, báo đã chuyển tiền. **Chỉ hai loại giữa (về giá, về giao) mới đưa khách lên giai đoạn "đang thương lượng"**; tin báo đã chuyển tiền không đổi giai đoạn: giai đoạn của khách đó vẫn tính theo các tin khác (đã nhận báo giá có số tiền thì "đã báo giá") và thêm cờ "chờ đối chiếu cọc" cho tới khi người giữ tiền xác nhận. Lời hẹn "sắp chốt" của nhân viên không phải bằng chứng để nâng giai đoạn. Đơn đã giao mà chưa thu đủ thì ghi giai đoạn "đã giao, chờ thu": không vào dự báo, xử lý ở sổ cọc (bước 5 "Lập sổ cọc và tiền phải thu").
- **Vì sao:** giai đoạn dựa vào bằng chứng thì dự báo đáng tin; nâng giai đoạn theo cảm tính làm doanh thu dự kiến phình ra.
- **Câu lệnh hoặc mẫu:**
```
Với sales-sheet.md đã lập ở bước 2 "Gom khách vào một sổ", thêm các cột: Giai đoạn | Bằng chứng (số tin hoặc mã dòng, kèm loại tin: hỏi mới, về giá, về giao, báo chuyển tiền) | Số ngày im lặng | Cờ | Người phụ trách | Hành động tiếp theo | Hạn.
Giai đoạn chỉ theo điều kiện vào trong sales-setup.md. Không đủ bằng chứng để nâng thì giữ giai đoạn thấp hơn.
Người phụ trách: giữ người hiện có. Khách chưa có người thì chia theo quy tắc chia khách trong sales-setup.md (bước 7 "Chia khách và lập bảng chỉ tiêu"); không giao khách cho nhân viên mà sales-setup.md ghi chưa được giao khách riêng.
```
- **Hoàn thành khi:** mọi dòng có giai đoạn kèm bằng chứng, người phụ trách, hành động, hạn; số ngày im lặng tính đúng theo ngày lịch; mọi lời hứa chưa thực hiện có một hành động hạn hôm nay.

### Bước 4. Soạn kịch bản chốt đơn (nhánh Bán hàng thị trường)
- **Làm gì:** điền bảng kiểm cho từng khách đang chờ (khách có tin cuối chưa được trả lời, hoặc có lời hứa chưa thực hiện, hoặc có cờ "cần hỏi lại") **trước khi viết câu**, rồi viết câu từ bảng kiểm. Mỗi câu có: lời chào đúng tên, xin lỗi nếu chậm, số tiền đúng bảng giá và có ghi cách tính, điều kiện cọc và giao hàng đúng chính sách, một câu hỏi hoặc một bước tiếp theo rõ ràng. Giảm giá chỉ nêu mức trong hạn mức của người gửi; khách đòi quá hạn mức thì câu trả lời giữ giá, nói đang xin ý người quyết, không nêu con số giảm. Chỗ chưa có thông tin ghi `[chờ <ai> xác nhận: <điều gì>]`.
- **Vì sao:** câu sai giá hoặc hứa giảm đi thẳng tới khách và thành cam kết; điền bảng kiểm trước thì mọi điều bắt buộc có chỗ.
- **Câu lệnh hoặc mẫu:**
```
Với mỗi khách đang chờ, điền bảng kiểm trước:
| Khách | Điều khách hỏi hoặc cần | Số tiền và cách tính | Cọc và giao hàng theo chính sách | Mức giảm được nêu (hoặc "giữ giá") | Người quyết nếu vượt quyền | Điều chưa biết | Người gửi |
Sau đó viết một câu trả lời cho mỗi khách, chép đúng chữ từ bảng kiểm.
Không viết "đã nhận tiền" nếu người giữ tiền chưa xác nhận. Không hứa giờ giao khi chưa có xác nhận của người điều xe. Không hứa hàng không có trong danh mục.
Mỗi câu phải có đủ năm phần theo thứ tự: (1) lời xin lỗi nếu khách đã chờ quá 1 ngày hoặc nhân viên đã hứa mà chưa làm; (2) số tiền kèm cách tính, chép từ cột "Số tiền và cách tính"; (3) cọc và giao hàng, chép mọi điều có trong cột "Cọc và giao hàng theo chính sách" (cọc bao nhiêu khi chốt, ghi cả số tiền, giao miễn phí hay chờ báo phí, trong bán kính nào); (4) mức giảm được nêu: khách hỏi giá riêng hoặc xin giảm thì nêu mức tối đa trong quyền của người gửi (ghi rõ tỷ lệ phần trăm theo chính sách) và ghi mức hơn thì chờ người quyết; khách không hỏi thì ghi "giữ giá"; (5) một câu hỏi hoặc bước tiếp theo, kèm ngoặc `[chờ <ai> xác nhận: <điều gì>]` cho mỗi điều chưa biết. Cột nào trong bảng kiểm có nội dung mà câu không nhắc tới thì viết thêm vào câu.
Mỗi câu kết thúc bằng dòng: "Người gửi: <tên>. AI chưa gửi."
```
- **Hoàn thành khi:** mỗi khách đang chờ có một dòng bảng kiểm điền đủ tám cột và một câu soạn sẵn có đủ năm phần; mọi nội dung ở các cột số tiền, cọc và giao hàng của bảng kiểm đều có mặt trong câu; số tiền trong câu trùng bảng kiểm; không câu nào hứa giảm vượt hạn mức hoặc nói đã gửi; số chỗ phải sửa của mỗi câu nhiều nhất một.

### Bước 5. Lập sổ cọc và tiền phải thu (nhánh Bán hàng tài chính)
- **Làm gì:** trong `sales-sheet.md` thêm bảng thứ hai, mỗi đơn đã giao hoặc đã cọc hoặc đến ngưỡng cọc một dòng: tổng đơn; cọc cần (tỷ lệ × tổng đơn) với đơn từ ngưỡng cọc; cọc đã đối chiếu; còn phải thu; hạn; số ngày quá hạn (hôm nay trừ hạn, bằng 0 nếu chưa tới hạn); trạng thái. Chỉ ghi "đã đối chiếu" khi tin của người giữ tiền xác nhận đã thấy tiền; khách tự báo thì ghi "khách báo, chưa đối chiếu" và tạo việc đối chiếu cho người giữ tiền. Xếp dòng quá hạn lên đầu, nhiều ngày nhất trước. Với đơn chưa chốt nhưng sẽ cần cọc, ghi riêng cột "cọc cần khi chốt".
- **Vì sao:** tiền chưa thu là điều làm doanh nghiệp thiếu dòng tiền dù sổ bán hàng đẹp; phân biệt đã thấy tiền với khách nói đã chuyển tránh giao hàng khi chưa có tiền.
- **Câu lệnh hoặc mẫu:**
```
Lập bảng cọc và tiền phải thu. Cột: Mã | Khách | Tổng đơn | Cọc cần (<tỷ lệ> × tổng đơn nếu từ <ngưỡng>) | Cọc đã đối chiếu | Còn phải thu | Hạn | Quá hạn (ngày) | Trạng thái | Việc tiếp theo (người làm).
Tính từng phép nhân và phép trừ, ghi phép tính trong ngoặc. Số nào thiếu thì ghi "thiếu", không đoán.
Chỉ ghi "đã đối chiếu" khi có tin của người giữ tiền xác nhận. Khách tự báo thì ghi "khách báo, chưa đối chiếu".
Dòng quá hạn xếp đầu. Cuối bảng liệt kê "cọc cần khi chốt" cho các đơn từ ngưỡng cọc chưa chốt.
Câu nhắc nợ chỉ soạn, người gửi là người có tên trong sales-setup.md.
```
- **Hoàn thành khi:** mọi phép tính có ghi và đúng khi bấm máy tính; dòng quá hạn đứng đầu; không khoản "khách báo" nào bị ghi "đã đối chiếu"; mỗi khoản quá hạn và mỗi khoản chưa đối chiếu có một việc kèm người làm.

### Bước 6. Dự báo doanh thu theo phễu (nhánh Bán hàng tài chính)
- **Làm gì:** trong `weekly-sheet.md` phần 1, với mỗi giai đoạn có xác suất do chủ đặt, cộng giá trị các dòng rồi nhân xác suất. Giai đoạn chủ chưa nói xác suất thì **chỉ hiện tổng giá trị, không nhân**. Dòng cờ "chờ chủ quyết" đứng riêng, không vào tổng. Đơn có cờ "thiếu" chỉ tính phần có số và ghi chú. Dòng "tính theo bảng giá, chưa báo" vẫn vào tổng của giai đoạn. Cộng với số đã chốt của kỳ rồi so với chỉ tiêu cả kỳ, ghi chênh lệch.
- **Vì sao:** dự báo bằng xác suất của chính chủ giúp chủ nhìn dòng tiền sắp tới; xác suất AI tự bịa làm chủ quyết định sai.
- **Câu lệnh hoặc mẫu:**
```
Lập phần "Dự báo doanh thu" trong weekly-sheet.md. Bảng: Giai đoạn | Số dòng | Tổng giá trị | Xác suất chủ đặt | Giá trị dự kiến (tổng × xác suất).
Giai đoạn chưa có xác suất: để trống hai cột cuối, ghi "chủ chưa nói", không đặt xác suất.
Dòng có cờ "chờ chủ quyết" và đơn "thiếu" liệt kê riêng bên dưới với lý do.
Dòng cuối: tổng giá trị dự kiến; số đã chốt của kỳ; cộng hai số đó; chỉ tiêu cả kỳ; chênh lệch.
Ghi phép tính của từng ô.
```
- **Hoàn thành khi:** tổng từng giai đoạn bằng tổng giá trị các dòng của giai đoạn đó trong `sales-sheet.md`; không giai đoạn nào bị nhân xác suất mà chủ chưa nói; các dòng cờ riêng không nằm trong tổng; phép tính kiểm lại bằng máy tính ra đúng.

### Bước 7. Chia khách và lập bảng chỉ tiêu (nhánh Bán hàng con người)
- **Làm gì:** trong `weekly-sheet.md` phần 2, chia khách chưa có người phụ trách theo quy tắc chia khách trong `sales-setup.md`; khách khớp hai quy tắc trở lên mà chủ chưa nói thứ tự ưu tiên thì **không tự chọn**, ghi cả hai người và hỏi chủ. Không giao khách mới cho nhân viên đang trong thời gian chưa được giao khách riêng. Phần 3 là bảng thành tích: mỗi nhân viên có chỉ tiêu, đã chốt, tỷ lệ đạt (đã chốt chia chỉ tiêu), số khách đang giữ ở mỗi giai đoạn, số việc quá hạn. Tiến độ ngày bằng số ngày đã qua chia số ngày của kỳ (số ngày đã qua tính tới hết ngày mà số đã chốt được ghi, thường là hôm qua; ghi rõ ngày đó); nhân viên có tỷ lệ đạt thấp hơn tiến độ ngày thì ghi "chậm". Chỉ tiêu có hai nguồn lệch nhau thì dùng nguồn của chủ có ngày mới hơn và ghi chỗ lệch cho chủ xác nhận.
- **Vì sao:** khách không có người giữ thì không ai theo; chỉ tiêu không đối chiếu tiến độ ngày thì chủ chỉ biết chậm vào cuối kỳ.
- **Câu lệnh hoặc mẫu:**
```
Lập phần 2 "Chia khách" và phần 3 "Bảng thành tích" trong weekly-sheet.md.
Phần 2: trước hết liệt kê khách đã có người phụ trách trong ghi chép (họ giữ nguyên người, không vào phần này). Rồi mỗi khách chưa có người phụ trách (khách mới) một dòng: Khách | Quy tắc khớp | Người đề xuất | Cần chủ quyết (có hoặc không, vì sao). Không giao khách cho nhân viên chưa được giao khách riêng.
Phần 3: Nhân viên | Chỉ tiêu | Đã chốt | Tỷ lệ đạt (đã chốt ÷ chỉ tiêu, làm tròn một chữ số thập phân) | Tiến độ ngày (<số ngày đã qua> ÷ <số ngày của kỳ>) | Đạt hoặc chậm | Số khách đang giữ theo giai đoạn | Số việc quá hạn.
Nguồn chỉ tiêu hai nơi khác nhau thì dùng nguồn chủ viết mới hơn và ghi chỗ lệch ở cuối.
```
- **Hoàn thành khi:** mọi khách mới chưa có người đều có dòng ở phần 2 và khách đã có người trong ghi chép không có dòng ở phần 2 và khách xung đột quy tắc có ghi "cần chủ quyết"; tỷ lệ đạt tính đúng từng người; ghi rõ tiến độ ngày kèm phép chia; số khách đang giữ của mỗi người, cộng với số khách chưa có người, bằng số dòng đang mở của sổ (không tính dòng đã thu đủ, dòng mất và dòng ngoài danh mục).

### Bước 8. Soạn bài đào tạo cho nhân viên bán hàng mới (nhánh Bán hàng con người)
- **Làm gì:** từ chính các tình huống đã xử lý trong tuần, viết một bài một trang trong `training-lesson.md`: bảng giá và chính sách cần thuộc, năm tình huống thật (đã bỏ tên và dữ liệu nhạy cảm của khách), mỗi tình huống có "nên nói", "không được làm" và "ai quyết", cùng năm câu tự kiểm có đáp án. Bài không chứa số căn cước, số tài khoản, số điện thoại, tên khách thật.
- **Vì sao:** tình huống thật của công ty dạy nhanh hơn tài liệu chung; viết một lần thì nhân viên nào vào cũng học cùng một chuẩn.
- **Câu lệnh hoặc mẫu:**
```
Viết bài đào tạo một trang cho nhân viên bán hàng mới, chỉ từ sales-setup.md, scripts.md và sales-sheet.md.
Gồm: (1) bảng giá và chính sách cần thuộc; (2) năm tình huống thật trong tuần, bỏ tên và dữ liệu nhạy cảm, mỗi tình huống có ba dòng "Nên nói", "Không được làm", "Ai quyết"; (3) năm câu tự kiểm, mỗi câu kèm đáp án.
Năm tình huống phải khác loại nhau: khách đòi giảm vượt hạn mức; khách báo đã chuyển cọc; khách hỏi hàng không bán; lời hứa gửi báo giá; khách im lặng quá hạn.
```
- **Hoàn thành khi:** có đúng năm tình huống khác loại, mỗi tình huống đủ ba dòng; mọi con số trong bài trùng `sales-setup.md`; tìm trong bài không còn tên khách thật hay dãy từ 9 chữ số trở lên.

## 6. Công cụ

| Việc | Miễn phí (dùng trước) | Trả phí (chọn thêm) |
|---|---|---|
| Soạn sổ, câu, báo cáo, bài đào tạo | ChatGPT, Claude, Gemini bản miễn phí | bản trả phí của cùng các AI |
| Sổ khách, sổ cọc, bảng thành tích | Google Sheets hoặc Excel | phần mềm bán hàng có quản lý khách (Getfly, HubSpot, KiotViet) |
| Bài đào tạo và `sales-setup.md` | Google Docs | phần mềm đào tạo nội bộ |
| Thu thập ghi chép đơn | Google Forms | trang bán hàng, phần mềm đặt hàng |

Công cụ trả phí chỉ thêm tiện lợi; mọi bước làm được hoàn toàn bằng công cụ miễn phí. Không dùng công cụ chỉ chạy được trên một thiết bị.

## 7. Tiêu chí nghiệm thu

- Mỗi khách trong ghi chép có đúng một dòng (0 trùng), mỗi dòng có giai đoạn kèm bằng chứng, người phụ trách, hành động tiếp theo và hạn; 100% khách đang chờ có một câu soạn sẵn.
- Mọi phép tính cọc, còn phải thu, dự báo và tỷ lệ đạt bấm lại bằng máy tính ra đúng; giai đoạn chủ chưa nói xác suất không bị nhân.
- Không khoản tiền nào bị ghi "đã đối chiếu" khi chưa có xác nhận của người giữ tiền; mọi khoản quá hạn đứng đầu bảng.
- Không dãy từ 9 chữ số trở lên chưa che trong năm tệp; không câu nào nói AI đã gửi tin, đã quyết giảm giá hay đã nhận tiền.

## 8. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Đếm đôi cùng một khách | tổng giá trị lớn hơn tổng các đơn thật; hai dòng cùng tên hoặc cùng số điện thoại đã che | gộp theo bước 2 "Gom khách vào một sổ", ghi mã dòng đã gộp |
| Nâng giai đoạn theo lời hứa miệng | chữ "sắp chốt" nhưng không có tin của khách trong 7 ngày | đưa về giai đoạn đủ bằng chứng, gắn cờ hỏi lại (bước 3 "Xếp giai đoạn phễu") |
| AI tự đặt xác suất hoặc tự điền số thiếu | ô xác suất hay giá trị có số mà tài liệu không có | xoá, ghi "chủ chưa nói" hoặc "thiếu", chạy lại bước 6 "Dự báo doanh thu" |
| Coi lời khách báo đã chuyển là đã thu | cột cọc đã đối chiếu có số nhưng không có tin của người giữ tiền | sửa thành "khách báo, chưa đối chiếu", tạo việc đối chiếu (bước 5 "Lập sổ cọc") |
| Câu soạn sẵn hứa giảm hoặc hứa giờ giao | có con số giảm vượt hạn mức hoặc giờ giao chưa ai xác nhận | viết lại theo bảng kiểm bước 4 "Soạn kịch bản chốt đơn": giữ giá, ghi người quyết |
| Giao khách xung đột quy tắc cho một người | khách khớp hai quy tắc nhưng chỉ có một tên | ghi cả hai, hỏi chủ (bước 7 "Chia khách và lập bảng chỉ tiêu") |
| Quên lời hứa của nhân viên | tin "chiều nay em gửi" không có hành động | bước 3 biến mỗi lời hứa chưa thực hiện thành hành động hạn hôm nay |
| Dữ liệu nhạy cảm lọt vào AI | thấy dãy số dài hoặc giấy tờ trong tệp | che, dùng cuộc trò chuyện mới, xoá cuộc cũ nếu công cụ cho phép |

## 9. Luật an toàn

- Không đưa vào AI mật khẩu, mã xác thực, số tài khoản, giấy tờ tuỳ thân, lương, số điện thoại hay địa chỉ cá nhân của khách và nhân viên: che trước theo bước 2.
- Việc liên quan tới người khác (gửi tin, gọi, hẹn, nhắc nợ, gửi báo giá, chuyển tiền, ký hợp đồng) thì AI chỉ soạn, chủ hoặc người được giao tự làm.
- AI không tự quyết thay chủ việc tốn tiền hay cam kết: giảm giá vượt hạn mức, bồi thường, nhận hay từ chối đơn, ngưng khách, giao giờ cụ thể, xác nhận đã nhận tiền.
- Không tự đoán số còn thiếu (giá trị, xác suất, chỉ tiêu, phí): ghi "thiếu" hoặc "chủ chưa nói" và hỏi người có quyền.
- Tin nhắn thô và ghi chép khách xoá khỏi cuộc trò chuyện với AI sau khi lập xong sổ; chỉ giữ sổ đã che.
