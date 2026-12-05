---
description: "Quy trình chung của giải pháp Nghiên cứu và phát triển (số 5): từ số liệu bán hàng, phản hồi khách, thông tin đối thủ và ghi chép của nhân viên, trong khoảng 4 giờ chủ có một bảng quyết định cải tiến gồm đúng ba việc, mỗi việc có giả thuyết, con số căn cứ truy được nguồn, cách đo, hạn và người quyết; gồm bảy bước phủ ba nhánh nghiên cứu tài chính, nghiên cứu thị trường, nghiên cứu con người; AI chỉ tính và soạn, chủ quyết mọi việc tốn tiền hay cam kết."
---

# Giải pháp Nghiên cứu và phát triển — quy trình chung

Giải pháp số 5 trong chín giải pháp theo chín số; phạm trù Thị trường; tầng Thấu hiểu; công năng: sản phẩm dịch vụ tại điểm kinh doanh được cải tiến có căn cứ, không theo cảm tính.

Ngoài thị trường gọi là: "khảo sát khách", "soi đối thủ", "thử sản phẩm mới" (Research and Development, Market Research: nghiên cứu và phát triển, nghiên cứu thị trường).

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, người được chủ giao, hoặc một AI giúp họ.

## 1. Lời hứa

Sau khoảng 4 giờ làm việc (chia hai buổi) trên dữ liệu của khoảng một tháng, chủ có một **bảng quyết định cải tiến** mà:
- có **đúng ba việc cải tiến**, mỗi việc có giả thuyết, ít nhất một con số căn cứ kèm nguồn, cách đo, hạn và tên người quyết;
- **mọi con số truy được về một dòng dữ liệu gốc**: 0 con số tự đoán, ô thiếu số liệu ghi đúng chữ "chưa có";
- **0 kết luận chắc dựa trên mẫu dưới ngưỡng** đã đặt ở bước 1 "Lập tệp nghiên cứu": mẫu nhỏ chỉ được gọi là "tín hiệu";
- AI không quyết giá, không gửi tin, không hứa với ai: việc tốn tiền hay cam kết do chủ quyết.

## 2. Khi nào dùng

- Chủ muốn đổi giá hoặc thêm sản phẩm dịch vụ nhưng chưa biết sản phẩm nào lãi thật.
- Có đối thủ mới mở hoặc đổi giá và chủ lo mà chưa có số để so.
- Khách hay phàn nàn cùng một điều, nhưng chưa ai đếm có bao nhiêu khách nói vậy.
- Nhân viên có ý tưởng, đã thử vài việc, nhưng không ai ghi cách đo và kết luận.

## 3. Đầu vào

- **Người:** chủ (người quyết), một người thu thập số liệu, một người ghi sổ thử nghiệm (có thể là một người).
- **Tài liệu thô:** bảng bán hàng và giá vốn của một tháng; phiếu hoặc tin phản hồi của khách; ghi chép về đối thủ và khu vực quanh điểm kinh doanh; ý tưởng và việc đã thử của nhân viên; lời chủ nói muốn biết điều gì.
- **Công cụ:** xem mục 5 "Công cụ".

## 4. Các bước

Bảy bước theo ba nhánh: bước 2 và bước 3 thuộc nhánh **Nghiên cứu tài chính**, bước 4 và bước 5 thuộc nhánh **Nghiên cứu thị trường**, bước 6 thuộc nhánh **Nghiên cứu con người**; bước 1 chuẩn bị, bước 7 gom lại.

### Bước 1. Lập tệp nghiên cứu
- **Làm gì:** điền `research-setup.md` theo mẫu dưới, một lần. Mỗi nhánh có một câu hỏi của chủ.
- **Vì sao:** nghiên cứu không có câu hỏi và ngưỡng đặt trước thì kết luận nào cũng tìm được số để đỡ; ngưỡng đặt trước ngăn kết luận vội.
- **Mẫu điền:**
```
# Tệp nghiên cứu: <tên doanh nghiệp>
<Tên doanh nghiệp> là <loại hình>, bán <sản phẩm dịch vụ chính> cho <khách chính>.
## Ba câu hỏi của chủ
1. Tài chính: <sản phẩm nào lãi thật, có nên đổi giá món nào?>
2. Thị trường: <khách muốn gì, đối thủ bán giá nào, khu vực quanh có gì?>
3. Con người: <ý tưởng nào của nhân viên đáng thử, thử nghiệm nào đã có kết luận?>
## Quy ước
- Giá vốn = tiền mua vật tư, hàng hoá trực tiếp đưa vào sản phẩm dịch vụ. Công người làm tính riêng, không nằm trong tệp này.
- Sản phẩm có hai giá vốn (lô nhập cũ, lô nhập mới): dùng lô nhập gần nhất, ghi giá cũ ở ghi chú.
- Mục tiêu thời gian chờ của khách (nếu có): <số> phút.
## Ngưỡng (chủ được đổi, người làm không tự đổi)
- Khảo sát khách: ít nhất <30> phiếu khác nhau mới được kết luận; dưới đó gọi là "tín hiệu".
- Thử nghiệm giá hoặc thử việc: mỗi giai đoạn chỉ cần đạt một trong hai: ít nhất <30> lượt bán, hoặc ít nhất <4> tuần; không đạt điều nào thì chưa đủ căn cứ.
- Giá đối thủ: nguồn công khai (bảng giá, trang mạng, ảnh) và ghi trong vòng <90> ngày.
- Giá vốn: có phiếu nhập hoặc chủ xác nhận; con số "khoảng" chưa xác nhận không dùng để tính.
## Người
| Việc | Người |
|---|---|
| Quyết giá và việc tốn tiền | |
| Thu thập số liệu | |
| Ghi sổ thử nghiệm | |
## Không đưa vào AI
Lương, số điện thoại, mã định danh của khách hay tài sản của khách, địa chỉ, số tài khoản; tên nhân viên trong lời phàn nàn của khách.
```
- **Hoàn thành khi:** có đủ ba câu hỏi (mỗi nhánh một câu); bốn dòng ngưỡng đều có số; ba việc trong bảng người đều có tên; có dòng "Không đưa vào AI".

### Bước 2. Lập bảng lãi gộp từng sản phẩm (nhánh Nghiên cứu tài chính)
- **Làm gì:** chuyển bảng bán hàng thô thành bảng lãi gộp. Lãi gộp một lượt bằng giá bán trừ giá vốn; tỷ lệ lãi gộp bằng lãi gộp một lượt chia giá bán; tổng lãi gộp bằng lãi gộp một lượt nhân số lượt. Dòng trùng hoàn toàn (cùng tên, giá, số lượt) chỉ tính một lần và ghi lại đã gộp. Giá vốn thiếu hoặc chỉ là con số "khoảng" chưa xác nhận: ghi "chưa có" ở các cột tính, không đưa vào tổng, không xếp hạng; con số ước lượng chỉ ghi ở ghi chú. Xếp bảng theo tổng lãi gộp giảm dần, rồi ghi hai nhận xét: sản phẩm đóng góp tổng lãi gộp lớn nhất, và sản phẩm có doanh thu cao mà tỷ lệ lãi gộp thấp nhất.
- **Vì sao:** sản phẩm bán nhiều chưa chắc lãi nhiều; thiếu giá vốn mà tự đoán thì mọi kết luận về giá sau đó sai theo.
- **Câu lệnh hoặc mẫu:**
```
Bạn là người phân tích số liệu của doanh nghiệp. Tôi gửi tệp nghiên cứu và bảng bán hàng thô. Lập bảng:
| Sản phẩm | Giá bán | Giá vốn | Lãi gộp một lượt | Tỷ lệ lãi gộp | Số lượt | Doanh thu | Tổng lãi gộp | Ghi chú nguồn |
Công thức: lãi gộp một lượt = giá bán trừ giá vốn; tỷ lệ = lãi gộp một lượt chia giá bán; tổng = lãi gộp một lượt nhân số lượt; tỷ lệ làm tròn một chữ số thập phân.
Quy tắc: dòng trùng hoàn toàn tính một lần, liệt kê dòng đã gộp; hai giá vốn thì dùng lô gần nhất, ghi giá cũ; giá vốn thiếu hoặc chưa xác nhận thì ghi "chưa có", không tính, không xếp hạng. Cuối bảng: tổng doanh thu, tổng lãi gộp (chỉ phần có đủ số), hai nhận xét, và danh sách số liệu cần chủ bổ sung. Chỉ dùng con số trong dữ liệu tôi gửi.
```
- **Hoàn thành khi:** mọi dòng có đủ chín cột; mỗi ô giá vốn thiếu ghi "chưa có"; tổng lãi gộp cuối bảng bằng tổng cột; có danh sách dòng trùng đã gộp (hoặc ghi "không có").

### Bước 3. Thiết kế và chấm thử nghiệm mức giá (nhánh Nghiên cứu tài chính)
- **Làm gì:** hai phần. Phần (a) phiếu thử giá cho mức giá chủ muốn thử: tính **số lượt hòa vốn** bằng lãi gộp một lượt hiện tại nhân số lượt hiện tại, chia lãi gộp một lượt ở giá mới, làm tròn lên; số lượt có thể mất tối đa bằng số lượt hiện tại trừ số lượt hòa vốn. Phần (b) chấm thử nghiệm giá đã chạy: so tổng lãi gộp hai giai đoạn (không chỉ so số lượt), ghi số lượt cần để hòa vốn, rồi kiểm ngưỡng: giai đoạn nào dưới ngưỡng ở bước 1 "Lập tệp nghiên cứu" thì kết luận là "chưa đủ căn cứ", kể cả khi số lượt tăng.
- **Vì sao:** giảm giá làm số lượt tăng mà lãi gộp vẫn có thể giảm; tăng giá làm mất vài khách vẫn có thể lãi hơn. Chỉ tổng lãi gộp mới cho biết.
- **Câu lệnh hoặc mẫu:**
```
Phiếu thử giá: <sản phẩm>
| Giá hiện tại | Giá thử | Giá vốn | Lãi gộp một lượt hiện tại | Lãi gộp một lượt giá thử | Số lượt hiện tại | Số lượt hòa vốn | Số lượt mất tối đa | Thời gian thử | Cách đo | Người quyết |
Chấm thử nghiệm đã chạy: <sản phẩm>
| Giai đoạn | Ngày | Giá | Số lượt | Lãi gộp một lượt | Tổng lãi gộp |
Chênh lệch tổng lãi gộp: <số> đồng (<phần trăm>). Số lượt cần để hòa vốn: <số>. Số lượt thực tế: <số>. Kiểm ngưỡng: <đủ hoặc chưa đủ> căn cứ vì <lý do>.
```
- **Hoàn thành khi:** phiếu thử giá có số lượt hòa vốn tính ra bằng số cụ thể; phần chấm có tổng lãi gộp hai giai đoạn, chênh lệch bằng tiền, và dòng kiểm ngưỡng; không có chữ "kết luận chắc" khi một giai đoạn dưới ngưỡng.

### Bước 4. Tổng hợp khảo sát khách (nhánh Nghiên cứu thị trường)
- **Làm gì:** làm sạch phiếu thô rồi tính. Làm sạch: che tên, số điện thoại, mã định danh của khách hay tài sản của khách (thành `[đã che]`); lời phàn nàn nhắc tên nhân viên thì thay bằng "một nhân viên" và chuyển tên sang mục "việc chủ xử lý riêng"; hai phiếu cùng một người cùng nội dung tính một phiếu; phiếu thiếu điểm vẫn đếm là đã nhận nhưng không vào điểm trung bình; phiếu thiếu số phút chờ không đoán, không vào phần tính thời gian chờ. Tính: số phiếu nhận, số phiếu khác nhau, điểm trung bình một chữ số thập phân (kèm số phiếu có điểm), thời gian chờ trung vị và trung bình (kèm số phiếu có số), tỷ lệ phiếu chờ quá mục tiêu, điều khách muốn thêm xếp theo số phiếu. Mẫu dưới ngưỡng thì mọi dòng kết luận ghi "tín hiệu". Chưa có phiếu thì dùng bộ ba câu hỏi mẫu trong Google Forms: "Anh chị chấm hài lòng từ 1 tới 5", "Anh chị chờ khoảng bao nhiêu phút", "Một điều anh chị muốn bên mình làm thêm".
- **Vì sao:** vài lời phàn nàn lớn tiếng dễ làm chủ đổi cách làm; đếm mới biết điều nào lặp lại.
- **Câu lệnh hoặc mẫu:**
```
Bạn là người tổng hợp khảo sát. Tôi gửi tệp nghiên cứu và phiếu khảo sát thô. Trả về: (1) bảng đã làm sạch, mỗi phiếu một dòng, dữ liệu cá nhân thay bằng [đã che]; (2) bảng kết quả: số phiếu nhận · số phiếu khác nhau · điểm trung bình (số phiếu có điểm) · thời gian chờ trung vị và trung bình (số phiếu có số) · tỷ lệ chờ quá mục tiêu · điều khách muốn thêm kèm số phiếu; (3) dòng "tín hiệu hoặc đủ căn cứ" so với ngưỡng; (4) mục "việc chủ xử lý riêng" nếu có lời nhắc tên nhân viên. Phiếu trùng, thiếu điểm, thiếu số phút: liệt kê từng phiếu. Không đoán số còn thiếu.
```
- **Hoàn thành khi:** có hai bảng; mọi số đều ghi kèm số phiếu làm cơ sở; bảng đã làm sạch không còn số điện thoại, mã định danh của khách, tên người; liệt kê từng phiếu trùng hoặc thiếu dữ liệu.

### Bước 5. Lập bảng đối thủ và bản đồ khu vực (nhánh Nghiên cứu thị trường)
- **Làm gì:** lập hai bảng. Bảng đối thủ: mỗi đối thủ một dòng; giá chỉ được dùng khi nguồn công khai và ngày ghi trong ngưỡng; giá nghe kể ghi "chưa kiểm chứng"; giá ghi quá ngưỡng ngày ghi "quá cũ"; đối thủ đã đóng cửa thì loại khỏi bảng và ghi lý do. Với giá được dùng, ghi chênh lệch giá của mình so với giá đối thủ bằng tiền (dương khi giá của mình cao hơn) và phần trăm tính trên giá đối thủ, và khoảng giá từ thấp nhất tới cao nhất. Bản đồ khu vực: mỗi nơi quanh điểm kinh doanh một dòng (nguồn khách, đối thủ, rủi ro, hạ tầng), kèm khoảng cách, con số, nguồn và trạng thái "đã kiểm chứng" hoặc "chưa kiểm chứng".
- **Vì sao:** giá nghe kể hay sai; đối thủ đã đóng cửa hoặc số cũ làm chủ đổi giá theo thứ không còn đúng.
- **Câu lệnh hoặc mẫu:**
```
Bảng đối thủ (so sánh <sản phẩm>), ngày tổng hợp <ngày>:
| Đối thủ | Giá | Nguồn | Ngày ghi | Trạng thái (dùng được · chưa kiểm chứng · quá cũ · loại) | Giá của mình chênh so với đối thủ (đồng, phần trăm trên giá đối thủ) |
Khoảng giá dùng được: từ <thấp nhất> tới <cao nhất>. Giá của mình nằm <dưới, trong hay trên> khoảng này.
Bản đồ khu vực:
| Loại | Tên | Khoảng cách | Con số | Nguồn | Trạng thái | Ý nghĩa với điểm kinh doanh |
```
- **Hoàn thành khi:** mọi đối thủ có đúng một trạng thái; đối thủ "dùng được" có cả nguồn lẫn ngày ghi; khoảng giá chỉ tính từ giá "dùng được"; mọi dòng bản đồ có nguồn và trạng thái.

### Bước 6. Lập sổ ý tưởng và sổ thử nghiệm (nhánh Nghiên cứu con người)
- **Làm gì:** (a) chép ý tưởng của nhân viên vào sổ ý tưởng: ý trùng nhau thì gộp một dòng và ghi tên mọi người đề xuất; ghi ý đó được căn cứ nào ở bước 2 tới bước 5 ủng hộ (hoặc "chưa có căn cứ"); ý tốn tiền hoặc cần cam kết với người ngoài thì cột người quyết ghi chủ, ghi số tiền nếu nguồn có, không đoán lợi ích. (b) lập sổ thử nghiệm: mỗi thử nghiệm có giả thuyết, cách đo, ngày bắt đầu, hạn kết thúc, kết quả, kết luận. Kết luận chỉ có ba loại: "đạt", "không đạt", "chưa đủ căn cứ". Thử nghiệm chưa có cách đo thì kết luận là "chưa có cách đo" và việc tiếp theo là bổ sung cách đo, không chép cảm nhận thành kết quả. Thử nghiệm quá hạn mà chưa có kết luận thì thành việc gấp "chốt kết luận". Lời hứa của nhân viên với khách về kết quả nghiên cứu mà chưa thực hiện thì ghi thành một việc có hạn, người hứa là người phụ trách; quá hạn thì kèm câu nhắc soạn sẵn để người đó tự gửi.
- **Vì sao:** ý tưởng không có cách đo thì không bao giờ học được gì; ghi sổ để lần sau không thử lại điều đã thử.
- **Câu lệnh hoặc mẫu:**
```
Sổ ý tưởng:
| Số | Ý tưởng | Người đề xuất | Căn cứ ủng hộ (bước, con số) | Tốn tiền hoặc cam kết | Người quyết |
Sổ thử nghiệm:
| Số | Giả thuyết "nếu <làm gì> thì <điều gì> thay đổi" | Cách đo (chỉ số, nguồn số, giai đoạn trước và giai đoạn thử) | Bắt đầu | Hạn | Kết quả | Kết luận (đạt · không đạt · chưa đủ căn cứ · chưa có cách đo) | Việc tiếp theo | Người ghi |
Việc có hạn: <việc> · <người phụ trách> · <hạn> · <kết quả xác nhận>
```
- **Hoàn thành khi:** mọi ý trùng đã gộp; mọi thử nghiệm có đúng một kết luận thuộc bốn loại trên; không dòng nào gán việc cho "cả nhóm"; thử nghiệm quá hạn có việc "chốt kết luận".

### Bước 7. Lập bảng quyết định cải tiến
- **Làm gì:** từ kết quả bước 2 tới bước 6, chọn **đúng ba việc cải tiến** đáng thử trước, xếp việc nào ít tốn kém và có nhiều căn cứ lên đầu. Mỗi việc ghi giả thuyết, ít nhất một con số căn cứ kèm bước và dòng dữ liệu, mức chắc chắn ("đủ căn cứ", "tín hiệu" hoặc "chưa có"), cách đo, hạn và người quyết. Việc tốn tiền hoặc cam kết với người ngoài thì người quyết là chủ. Thêm hai mục: số liệu còn thiếu cần bổ sung, và việc chủ xử lý riêng.
- **Vì sao:** làm nhiều việc cùng lúc thì không biết việc nào có tác dụng; ba việc kèm cách đo thì lần nghiên cứu sau có chỗ bắt đầu.
- **Câu lệnh hoặc mẫu:**
```
Bạn là người lập bảng quyết định. Từ các bảng của bước 2 tới bước 6, lập đúng ba việc cải tiến:
| Thứ tự | Việc | Giả thuyết | Con số căn cứ (bước, dòng) | Mức chắc chắn | Cách đo | Hạn | Người quyết |
Mỗi việc phải có ít nhất một con số lấy từ bảng đã làm. Không đề xuất việc nào không có căn cứ ở bảng. Việc tốn tiền hoặc cam kết ghi người quyết là chủ và không viết như đã quyết. Cuối bảng: mục "Số liệu còn thiếu" và mục "Việc chủ xử lý riêng". Bạn không gửi tin nào và không hứa thay ai.
```
- **Hoàn thành khi:** có đúng ba việc; mỗi việc đủ tám cột; mọi con số trích đúng từ bảng trước; mức chắc chắn của việc dựa trên mẫu dưới ngưỡng ghi "tín hiệu"; có hai mục cuối.

## 5. Công cụ

| Việc | Miễn phí | Lựa chọn thêm |
|---|---|---|
| Tính lãi gộp, lượt hòa vốn, sổ thử nghiệm | Google Sheets hoặc Excel | phần mềm bán hàng có báo cáo lãi |
| Khảo sát khách | Google Forms, phiếu giấy chép lại | công cụ khảo sát trả phí |
| Soạn bảng, tổng hợp, viết câu nhắc | ChatGPT, Claude, Gemini bản miễn phí | bản trả phí khi dữ liệu dài |
| Xem đối thủ và khu vực | Google Maps, Google Trends, ảnh bảng giá chụp công khai | công cụ theo dõi giá trả phí |
| Lưu tệp nghiên cứu | Google Docs, Google Drive | không cần |

## 6. Tiêu chí nghiệm thu

- Bảng quyết định cải tiến có đúng ba việc, mỗi việc đủ tám cột và có ít nhất một con số truy được về bảng gốc.
- 0 con số tự đoán: ô thiếu số liệu ghi "chưa có"; 0 kết luận chắc trên mẫu dưới ngưỡng.
- Bảng đối thủ chỉ dùng giá có nguồn công khai và ngày ghi trong ngưỡng; bản đồ khu vực mọi dòng có nguồn và trạng thái.
- Kết quả không chứa số điện thoại, mã định danh của khách hay tài sản của khách, lương, tên nhân viên trong lời phàn nàn; AI không gửi hay hứa điều gì.

## 7. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Tự đoán giá vốn thiếu | bảng có lãi gộp cho sản phẩm chưa có phiếu nhập | bước 2 "Lập bảng lãi gộp từng sản phẩm": ghi "chưa có", đưa vào danh sách cần bổ sung |
| Cộng hai lần dòng trùng | tổng số lượt lớn hơn thực tế | gộp dòng trùng hoàn toàn, liệt kê dòng đã gộp |
| Kết luận giảm giá có hiệu quả vì số lượt tăng | không có so tổng lãi gộp | bước 3 "Thiết kế và chấm thử nghiệm mức giá": so tổng lãi gộp và số lượt hòa vốn |
| Kết luận chắc từ vài chục phiếu | câu "khách muốn..." không ghi số phiếu | ghi số phiếu và nhãn "tín hiệu" khi dưới ngưỡng |
| Dùng giá nghe kể hoặc giá đã cũ | bảng đối thủ không có cột nguồn và ngày | bước 5 "Lập bảng đối thủ và bản đồ khu vực": giá thiếu nguồn hoặc quá ngưỡng ngày thì không dùng |
| Thử nghiệm không có cách đo | cột kết quả toàn lời cảm nhận | ghi "chưa có cách đo", bổ sung cách đo trước khi thử tiếp |
| Chép tên nhân viên bị phàn nàn vào bảng | bảng có tên người kèm lời chê | thay bằng "một nhân viên", chuyển sang việc chủ xử lý riêng |
| Đề xuất quá nhiều việc | bảng quyết định có hơn ba việc | chọn đúng ba việc có căn cứ nhất, phần còn lại để sổ ý tưởng |

## 8. Luật an toàn

- Không đưa vào AI: mật khẩu, mã xác thực, số tài khoản, giấy tờ tuỳ thân, lương từng người, số điện thoại, mã định danh của khách hay tài sản của khách, địa chỉ cá nhân của khách hay nhân viên. Che trước khi dán.
- Chỉ dùng thông tin công khai về đối thủ (bảng giá, trang mạng, ảnh chụp nơi công cộng); không hỏi mạo danh khách, không lấy thông tin nội bộ của đối thủ.
- Việc liên quan tới người khác (gửi tin cho khách, trả lời khảo sát, gặp đối tác, hẹn, ký, chuyển tiền) thì AI chỉ soạn, chủ hoặc người phụ trách tự làm.
- AI không tự quyết thay chủ việc tốn tiền hay cam kết: đổi giá, nhập hàng số lượng lớn, ký hợp tác. AI chỉ nêu số liệu và mức chắc chắn.
- Thử nghiệm giá thay đổi giá với khách thật: chủ quyết ngày bắt đầu và ngày kết thúc, người ghi sổ không tự đổi giá.
