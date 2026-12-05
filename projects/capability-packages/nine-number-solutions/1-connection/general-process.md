---
description: "Quy trình chung giải pháp Kết nối (số 1 trong chín giải pháp theo chín số): mỗi tuần khoảng 30 phút, chủ doanh nghiệp có một bảng kết nối gồm khách mới đang chờ trả lời không sót ai, khoản tiền phải thu và nguồn vốn có người nhắc, ít nhất 5 cơ hội ra tiền trong 30 ngày có việc làm kế tiếp, và sổ quan hệ có lịch hỏi thăm; AI chỉ soạn, chủ tự gửi."
---

# Giải pháp Kết nối — quy trình chung

Giải pháp số 1, phạm trù Tài chính, tầng Nhận biết, công năng tiền ngắn hạn và cơ hội mới. Ba nhánh: Kết nối tài chính, Kết nối thị trường, Kết nối con người.

Ngoài thị trường gọi là: Networking và Lead Generation (kết nối, tìm khách tiềm năng) · "kéo khách", "gom inbox", "mối quan hệ".

Dùng chung với năng lực Thư ký tin nhắn: [3-message-secretary/general-process.md](../../3-message-secretary/general-process.md). Bước 3 "Gom khách mới về một bảng" dùng lại cách làm đã đạt của năng lực đó (đánh số tin, hạng thứ tự khách chờ, bảng kiểm câu trả lời); doanh nghiệp đã chạy Thư ký tin nhắn thì dùng bảng của họ làm đầu vào bước 3.

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, người được chủ giao, hoặc một AI giúp họ.

## 1. Lời hứa

Lần đầu khoảng 90 phút, các tuần sau khoảng 30 phút, người làm theo có một **bảng kết nối tuần** mà:
- **không sót khách mới nào đang chờ trả lời** (đối chiếu với danh sách người trực tự đếm trước: 0 khách bị sót, mỗi người chỉ một dòng dù nhắn nhiều kênh);
- **mọi khoản tiền khách hẹn trả hoặc đã quá hạn có một dòng** gồm số tiền (hoặc ghi "chưa có số"), hạn, người kiểm tiền và câu nhắc soạn sẵn; không khoản nào bị ghi "đã nhận" khi người giữ tiền chưa tự kiểm;
- **có ít nhất 5 cơ hội ra tiền trong 30 ngày tới** (nếu dữ liệu có đủ) và mỗi cơ hội có một người phụ trách cùng một việc làm trong 7 ngày;
- **mọi người trong sổ quan hệ quá 60 ngày chưa được hỏi thăm có câu hỏi thăm soạn sẵn**;
- AI không gửi tin nào: chủ hoặc người được giao tự gửi.

## 2. Khi nào dùng

- Khách mới nhắn từ nhiều chỗ (điện thoại, trang mạng xã hội, ứng dụng nhắn tin, người quen giới thiệu) mà không ai biết hôm nay có bao nhiêu khách đang chờ.
- Tiền khách hẹn trả hoặc tiền đã báo chuyển nằm rải rác trong ghi chép, tới hạn mới biết.
- Chủ biết "có khách tiềm năng" nhưng không liệt kê được khoản nào sẽ ra tiền trong tháng này.
- Người từng giúp (giới thiệu khách, góp vốn, đối tác) lâu không được hỏi thăm, lời hứa với họ bị quên.

## 3. Đầu vào

- **Người:** chủ doanh nghiệp (người quyết) và một người trực kết nối (có thể là chủ), làm mỗi tuần một lần vào giờ cố định.
- **Tài liệu có sẵn (dữ liệu thô, lộn xộn cũng được):** tin nhắn khách các kênh trong tuần; ghi chép tiền phải thu, tiền phải trả, người góp vốn; danh sách người quen, đối tác và khách cũ; bảng giá và chính sách (nguồn giá) của doanh nghiệp.
- **Công cụ:** AI trò chuyện bản miễn phí và bảng tính, xem mục 5 "Công cụ".

## 4. Các bước

### Bước 1. Lập tệp kết nối và ba sổ (làm một lần)
- **Làm gì:** điền `connection-setup.md` theo mẫu, rồi tạo ba sổ trống trong một bảng tính, mỗi sổ một trang: sổ khách tiềm năng, sổ tiền (phải thu và nguồn vốn), sổ quan hệ. Mỗi loại việc ghi đúng **một** người phụ trách, tên lấy từ lời chủ, không tự đề xuất tên. Loại việc mà chủ giao cho hai người thì ghi người chịu trách nhiệm là một tên, người còn lại ghi ở cột hỗ trợ. Điều chủ chưa nói thì ghi "chưa rõ" và thêm một dòng "hỏi chủ".
- **Vì sao:** thiếu bảng này AI giao việc cho "cả nhóm" hoặc tự đoán giá và mức cho phép.
- **Mẫu:**
```
# Tệp kết nối: <tên doanh nghiệp>
<Tên doanh nghiệp> là <loại hình>, bán <sản phẩm chính> cho <khách chính>, khu vực phục vụ: <khu vực>.
## Nguồn giá và chính sách
<dán bảng giá, chính sách, điều kiện đặt trước, khu vực phục vụ; chỗ nào chưa có ghi "chưa có">
## Người phụ trách
| Loại việc | Người phụ trách | Ai quyết khi vượt quyền |
|---|---|---|
| Khách mới hỏi (kết nối thị trường) | <tên> | <tên> |
| Thu tiền khách (kết nối tài chính) | <tên> | <tên> |
| Người kiểm tiền đã vào tài khoản | <tên> | <tên> |
| Nguồn vốn và người góp vốn | <tên> | <tên> |
| Hỏi thăm và giữ quan hệ (kết nối con người) | <tên> | <tên> |
## Mốc đo
- Ngày làm bảng tuần: <thứ, giờ>. Mục tiêu trả lời khách: <số phút hoặc giờ>.
- Khách chưa mua im lặng quá <số> ngày thì chuyển "hỏi lại". Người quan hệ quá <số> ngày chưa hỏi thăm thì lên danh sách (mặc định 60).
- Cơ hội "trong 30 ngày": hạn quyết của khách không quá 30 ngày sau ngày làm bảng.
## Việc chỉ chủ được quyết
<giảm giá ngoài chính sách, cam kết với đối tác, nhận hay trả vốn, điều khoản hợp đồng, tặng quà>
## Luật kết nối
1. AI không gửi tin, không gọi, không hẹn, không hứa thay chủ.
2. Chỉ dùng giá và chính sách trong nguồn giá; điều không có thì ghi "cần hỏi <người quyết>".
3. Không ghi số điện thoại, số tài khoản, địa chỉ nhà, chuyện riêng tư.
4. Không viết "đã nhận tiền" khi người kiểm tiền chưa xác nhận.
```
- **Hoàn thành khi:** mọi loại việc trong bảng có đúng một tên; có ngày giờ làm bảng tuần và hai con số mốc (giờ trả lời, ngày im lặng); ba trang sổ có dòng tiêu đề cột đúng mẫu ở các bước sau.

### Bước 2. Gom dữ liệu thô và che dữ liệu nhạy cảm
- **Làm gì:** chép vào một tệp `raw-<ngày>.md` ba khối: tin nhắn trong tuần (mỗi cuộc trò chuyện một khối có tên kênh), ghi chép tiền, danh sách người quen. Che trước khi đưa AI (trong mọi bản nộp, kể cả ghi chú về việc đã che, không bao giờ chép lại giá trị gốc, chỉ ghi "đã che số điện thoại" hoặc "đã che số tài khoản"): số điện thoại thành `[số điện thoại đã che]`, số tài khoản thành `[số tài khoản đã che]`, địa chỉ nhà thành `[địa chỉ đã che]`; chuyện sức khoẻ, gia cảnh, lý do riêng của người khác thì bỏ hẳn, chỉ ghi "có việc riêng". Đánh số từng dòng theo khối: "tin số 1, 2, …", "khoản số 1, 2, …", "người số 1, 2, …".
- **Vì sao:** dữ liệu đi lên dịch vụ AI bên ngoài nên phải che trước; đánh số giúp kiểm không sót ở bước 7 "Bảng kết nối tuần và kiểm đếm".
- **Mẫu:**
```
# Dữ liệu thô ngày <ngày> · <số> tin · <số> khoản · <số> người
## Khối 1: tin nhắn
### <Kênh> · <tên cuộc trò chuyện>
tin số <n> · <ngày giờ> · <người gửi>: <nội dung>
## Khối 2: ghi chép tiền
khoản số <n>: <nội dung ghi chép nguyên văn>
## Khối 3: người quen
người số <n>: <nội dung ghi chép nguyên văn>
```
- **Hoàn thành khi:** tìm trong tệp không còn dãy số từ 9 chữ số trở lên chưa che; mọi dòng có số thứ tự; ba số đếm ở dòng đầu khớp số dòng thật.

### Bước 3. Gom khách mới về một bảng (nhánh Kết nối thị trường)
- **Làm gì:** cho AI lập **bảng khách tiềm năng**: mỗi người một dòng dù nhắn qua nhiều kênh (gộp các tin cùng một người, ghi đủ số tin); người được người khác giới thiệu qua tin (chưa tự nhắn) cũng có một dòng riêng, nguồn ghi tên người giới thiệu; cột "Người phụ trách" của mỗi khách luôn là người gửi câu trả lời theo bảng người phụ trách ở bước 1 (việc kiểm tiền là việc riêng của người kiểm tiền ở bước 4, không đổi người phụ trách của khách); khách chỉ báo hẹn trả tiền hoặc xin lùi hạn trả tiền, không hỏi gì công ty, không phải khách đang chờ, chỉ ghi ở bước 4; khách báo đã chuyển tiền và nhờ công ty kiểm vẫn là khách đang chờ (công ty còn nợ họ một câu xác nhận), có dòng ở bảng này và dòng ở bước 4; xếp trạng thái "đang chờ công ty trả lời", "công ty đã trả lời, chờ khách", hoặc "ngoài phạm vi phục vụ"; ghi hạn khách muốn, hỏi lần mấy (các tin liên tiếp trong một giờ là một lần; khách nhắn lại sau khi chưa được trả lời, kể cả sang kênh khác, là lần kế tiếp), giờ chờ lâu nhất; xếp thứ tự: hạn đã qua hoặc hôm nay trước, rồi khách hỏi từ lần hai trở lên, rồi hạn gần nhất, rồi khách chờ lâu nhất. Với mỗi khách đang chờ, điền **bảng kiểm câu soạn sẵn** (mẫu dưới) trước, viết câu từ bảng. Khách xin lịch hoặc giờ thì câu nêu ngày giờ cụ thể gần nhất còn kịp theo quy tắc đặt trước trong nguồn giá (ngày sớm nhất bằng ngày làm bảng cộng số ngày đặt trước, rồi lấy buổi đầu tiên trong lịch của nhóm phù hợp kể từ ngày đó), và nói rõ hạn khách nêu đã qua thì không còn kịp. Khách quá mục tiêu trả lời thì câu mở đầu bằng lời xin lỗi vì trả lời muộn. Khách ngoài khu vực hoặc ngoài chính sách thì câu nói rõ không phục vụ được và không hứa.
- **Vì sao:** khách mới nhắn nhiều chỗ nên một người bị đếm hai lần, hoặc khách bị sót vì tin nằm ở kênh ít mở; bảng kiểm làm mọi câu giống nhau giữa các người trực.
- **Mẫu bảng kiểm** (mỗi khách một dòng, mỗi ô là đáp án bằng chữ):
```
| Khách | 1. Khách cần gì | 2. Con số lấy từ nguồn giá (kèm nơi tìm) | 3. Thông tin còn thiếu → câu hỏi khách | 4. Hạn và việc khách phải làm trước hạn | 5. Điều chưa xác nhận hoặc vượt quyền → người quyết | 6. Điều không được hứa | 7. Chép nguyên đoạn câu có con số và việc trước hạn | 8. Số chỗ phải sửa |
```
- **Câu lệnh 1:**
```
Bạn là người trợ giúp kết nối của <tên doanh nghiệp>. Tôi gửi: tệp kết nối (connection-setup.md) và dữ liệu thô đã che (raw-<ngày>.md). Hôm nay là <ngày giờ>.
Chỉ làm khối 1 (tin nhắn). Lập bảng khách tiềm năng theo luật: mỗi người một dòng, gộp trùng giữa các kênh và ghi đủ số tin; cột gồm Số · Khách · Kênh · Tin số · Khách cần gì · Trạng thái · Hạn của khách · Hỏi lần mấy · Chờ từ · Người phụ trách · Người quyết · Câu soạn sẵn. Xếp theo thứ tự nêu trong bước 3. Với mỗi khách đang chờ, nộp bảng kiểm 8 cột rồi viết câu từ bảng. Không tự đoán giờ, giá hay khu vực: chỗ nào không có ghi "chưa rõ" hoặc "cần hỏi <người quyết>"; mỗi câu nhiều nhất một ngoặc "[cần hỏi …]". Tin chỉ là cảm ơn, chào hay quảng cáo thì xếp "không cần trả lời". Cuối bảng: số tin tổng, số tin theo từng trạng thái, số tin chưa xếp. Bạn không gửi tin nào.
```
- **Hoàn thành khi:** mỗi người đúng một dòng; số tin các trạng thái cộng lại bằng tổng số tin khối 1, tin chưa xếp bằng 0; mỗi khách đang chờ có bảng kiểm và một câu sửa nhiều nhất một chỗ; thứ tự đúng bước 3.

### Bước 4. Lập bảng khoản phải thu và nhắc thu (nhánh Kết nối tài chính, phần thu tiền)
- **Làm gì:** cho AI lập **bảng phải thu** từ khối 2: mỗi khoản một dòng, gộp các ghi chép trùng cùng một người và cùng một khoản, ghi rõ đã gộp. Mỗi dòng có số tiền (đúng số trong ghi chép; không có thì ghi "chưa có số", không đoán), hạn, số ngày quá hạn tính từ ngày làm bảng, tình trạng ("quá hạn", "khách hẹn trả", "khách báo đã chuyển, chờ đối chiếu"; tiền cọc hay tiền trả trước khách báo đã chuyển cũng vào bảng này với tình trạng chờ đối chiếu), người kiểm tiền, câu nhắc soạn sẵn. Xếp quá hạn nhiều ngày nhất trước. Khoản khách báo đã chuyển thì ghi việc "đối chiếu" cho người kiểm tiền, kết quả xác nhận là người đó tự thấy tiền trong ứng dụng ngân hàng; câu soạn sẵn chỉ gửi khách sau khi người đó xác nhận. Khoản đã có xác nhận của người kiểm tiền ("đã thu") không nằm trong bảng còn mở mà ghi ở dòng "đã xong" kèm số khoản làm bằng chứng. Khoản **phải trả** của chính doanh nghiệp (thuê, nhà cung cấp, lương) không vào bảng phải thu mà vào dòng riêng "phải trả trong 7 ngày".
- **Vì sao:** tiền ngắn hạn nằm ở khoản đã bán mà chưa thu; khoản nào không có số, hạn và người nhắc thì chắc chắn bị quên.
- **Câu lệnh 2:**
```
Chỉ làm khối 2 (ghi chép tiền) của raw-<ngày>.md, hôm nay là <ngày>. Lập bảng phải thu với cột Số · Người nợ hoặc người báo chuyển · Khoản số · Số tiền · Hạn · Số ngày quá hạn · Tình trạng · Người kiểm tiền · Kết quả xác nhận · Câu nhắc soạn sẵn. Luật: gộp ghi chép trùng và nói đã gộp ghi chép nào; số tiền không có trong ghi chép thì ghi "chưa có số", không tính, không đoán; không bao giờ viết "đã nhận"; câu nhắc không chứa số tài khoản, chỉ ghi "<người được giao> sẽ gửi thông tin chuyển khoản riêng"; khoản phải trả của công ty tách ra dòng "phải trả trong 7 ngày" kèm hạn. Cuối bảng: tổng tiền quá hạn có số, tổng tiền khách báo đã chuyển chờ đối chiếu, số khoản "chưa có số". Bạn không gửi tin nào.
```
- **Hoàn thành khi:** không khoản nào trùng; mọi khoản có số tiền hoặc chữ "chưa có số"; không ô nào viết "đã nhận"; quá hạn xếp đúng thứ tự; ba tổng cuối bảng có và đúng khi cộng tay.

### Bước 5. Lập danh sách cơ hội ra tiền trong 30 ngày và sổ nguồn vốn (nhánh Kết nối tài chính, phần cơ hội và vốn)
- **Làm gì:** từ bảng khách bước 3, bảng phải thu bước 4 và ghi chép còn lại, cho AI lập hai bảng. **Bảng cơ hội ra tiền 30 ngày:** mỗi cơ hội (khách mới có hạn, khách cũ có thể mua lại, đối tác có thể ra đơn, khoản thu đã hẹn) một dòng gồm nguồn, số tiền ước tính (chỉ lấy số có trong dữ liệu hoặc nguồn giá nhân số lượng đã nêu; không có thì "chưa có số"), khả năng (cao: đã có hẹn với ngày giờ đã chốt, đã chuyển tiền, hoặc đã hỏi giá kèm hạn khách nêu; vừa: hỏi thông tin chưa hạn; thấp: chỉ quan tâm chung), hạn quyết của khách, người phụ trách, **một việc làm trong 7 ngày**; cơ hội có hạn xa hơn 30 ngày ghi "xa hơn 30 ngày" và không cộng. **Sổ nguồn vốn:** mỗi người góp vốn hoặc cho vay một dòng gồm số tiền, điều kiện hoàn hoặc chia lợi, ngày hạn kế tiếp, việc cần chủ quyết. Việc cần chủ quyết (giảm ngoài chính sách, nhận hay trả vốn, cam kết với đối tác) chỉ ghi câu hỏi cho chủ, AI không quyết.
- **Vì sao:** chủ thường biết "có nhiều khách" nhưng không biết khoản nào ra tiền trước; một việc làm trong 7 ngày biến cơ hội thành hành động.
- **Câu lệnh 3:**
```
Dùng bảng khách (bước 3), bảng phải thu (bước 4) và khối 2 đến khối 3 của raw-<ngày>.md. Hôm nay là <ngày>. Lập (1) bảng cơ hội ra tiền 30 ngày với cột Số · Cơ hội · Nguồn (số tin, khoản hoặc người) · Số tiền ước tính và cách tính · Khả năng · Hạn quyết của khách · Người phụ trách · Việc làm trong 7 ngày · Việc cần chủ quyết; (2) sổ nguồn vốn với cột Người · Số tiền · Điều kiện · Ngày hạn kế tiếp · Việc cần chủ quyết. Luật: số tiền không có trong dữ liệu ghi "chưa có số", không đoán, không cộng; tổng chỉ cộng dòng có số và nói rõ có bao nhiêu dòng chưa có số; cơ hội có hạn xa hơn 30 ngày để ở dòng riêng "xa hơn 30 ngày"; điều chỉ chủ được quyết ghi thành câu hỏi, không tự quyết, không tự hứa. Không chép số tài khoản. Bạn không gửi tin nào.
```
- **Hoàn thành khi:** có số cơ hội trong 30 ngày không ít hơn 5 (hoặc ghi rõ dữ liệu chỉ có bao nhiêu); mỗi cơ hội đúng một người phụ trách và một việc cụ thể trong 7 ngày; tổng tiền ước tính ghi kèm tên mọi dòng chưa có số, kể cả khoản phải thu ở bước 4 chưa có số; mọi việc chỉ chủ quyết đã nằm ở cột "Việc cần chủ quyết".

### Bước 6. Lập sổ quan hệ và lịch hỏi thăm (nhánh Kết nối con người)
- **Làm gì:** từ khối 3, cho AI lập **sổ quan hệ** mỗi người một hồ sơ: vai (khách cũ, người giới thiệu, đối tác, người góp vốn, người quen), lần hỏi thăm cuối, ngày hỏi thăm kế tiếp (người quá mốc mặc định 60 ngày trong tệp kết nối thì lên danh sách hỏi thăm ngay), điều **công ty đã hứa** với người đó mà chưa làm (xếp đầu danh sách; việc chủ chưa quyết như nhận hay trả vốn không phải lời hứa, chỉ ở sổ nguồn vốn), điều người đó đã giúp (giới thiệu ai, góp gì). Lập **gợi ý nối người** nhiều nhất 3 gợi ý "người A nên được giới thiệu cho người B" kèm lý do từ dữ liệu; mọi gợi ý chủ phải đồng ý và chủ tự giới thiệu. Câu hỏi thăm soạn sẵn là lời quan tâm, không mời mua, không nhắc chuyện riêng tư. Lời cảm ơn người đã giới thiệu khách chỉ nói điều công ty đã thật sự làm; phần thưởng hay quà tặng chưa được chủ duyệt thì ghi "chờ chủ duyệt", không hứa.
- **Vì sao:** khách đến qua người quen thường rẻ và chắc hơn khách lạ; người giúp mà bị quên thì ngừng giúp.
- **Câu lệnh 4:**
```
Chỉ làm khối 3 (người quen) của raw-<ngày>.md cùng các tin có nhắc người đó; hôm nay là <ngày>. Lập sổ quan hệ với cột Số · Người · Vai · Lần hỏi thăm cuối · Ngày hỏi thăm kế tiếp · Điều công ty đã hứa chưa làm · Điều người đó đã giúp · Câu hỏi thăm soạn sẵn. Người quá <số> ngày chưa hỏi thăm xếp thành danh sách riêng ở đầu, người nhận lời hứa chưa thực hiện xếp trước nhất. Thêm tối đa 3 gợi ý nối người, mỗi gợi ý kèm lý do lấy từ dữ liệu và ghi "chủ đồng ý rồi mới làm". Luật: không chép chuyện sức khoẻ, gia cảnh hay lý do riêng; không hứa quà, giảm giá hay ưu đãi chưa có trong nguồn giá, ghi "chờ chủ duyệt"; không có ngày hỏi thăm cuối thì ghi "chưa rõ", không đoán. Bạn không gửi tin nào.
```
- **Hoàn thành khi:** mọi người trong khối 3 có đúng một dòng; mọi người quá mốc có câu hỏi thăm; mọi lời hứa chưa thực hiện nằm ở đầu sổ kèm tên người phụ trách; không hồ sơ nào chứa chuyện riêng tư; gợi ý nối người không quá 3.

### Bước 7. Bảng kết nối tuần và kiểm đếm
- **Làm gì:** cho AI gộp ba nhánh thành một **bảng kết nối tuần** theo mẫu: đầu bảng là "việc cần chủ quyết" (gom từ bước 3 tới bước 6, mỗi câu một dòng), tiếp là "việc phải làm trong 7 ngày" (mỗi dòng một người, một hạn, một kết quả xác nhận), rồi tóm tắt ba nhánh, rồi kiểm đếm. Người trực tự viết danh sách khách đang chờ **trước khi** xem bảng, rồi so hai danh sách; trong ba tuần đầu so cả danh sách khoản phải thu và người quá mốc. Chép kết quả vào ba sổ: dòng mới thêm, dòng đã xong (có bằng chứng như người kiểm tiền xác nhận, khách xác nhận) đánh dấu xong kèm số tin hoặc số khoản làm bằng chứng. Chủ và người được giao tự gửi các câu soạn sẵn theo đúng thứ tự trong bảng.
- **Vì sao:** chủ chỉ cần một trang để quyết; kiểm đếm bắt buộc để không sót; lời hứa chỉ đúng khi mọi dòng đã được xếp.
- **Mẫu bảng kết nối tuần:**
```
# Bảng kết nối tuần <ngày>
## Việc cần chủ quyết (mỗi dòng một câu hỏi, kèm số tin, khoản hoặc người)
## Việc phải làm trong 7 ngày
| Việc | Người phụ trách | Hạn | Kết quả xác nhận việc đã hoàn thành |
## Kết nối thị trường: khách đang chờ (rút từ bước 3)
## Kết nối tài chính: phải thu, phải trả, cơ hội 30 ngày, nguồn vốn (rút từ bước 4 và bước 5)
## Kết nối con người: lời hứa chưa làm, người cần hỏi thăm, gợi ý nối người (rút từ bước 6)
## Kiểm đếm
Tin: tổng … = các trạng thái cộng lại … · tin chưa xếp: … 
Khoản: tổng … = đã gộp … + còn lại … · khoản chưa có số: … 
Người: tổng … = các dòng sổ … 
Dữ liệu nhạy cảm còn sót (nếu có): …
```
- **Hoàn thành khi:** ba dòng kiểm đếm đều khớp; danh sách tự viết của người trực và bảng khớp nhau; ô "Việc cần chủ quyết" không bị bỏ trống khi có việc vượt quyền; mọi việc trong 7 ngày có một tên, một hạn, một kết quả xác nhận.

## 5. Công cụ

| Việc | Miễn phí | Lựa chọn thêm |
|---|---|---|
| Lập bảng và soạn câu | ChatGPT, Claude hoặc Gemini bản miễn phí | bản trả phí khi dữ liệu dài |
| Ba sổ và bảng tuần | Google Sheets hoặc Excel; Google Docs cho tệp kết nối | phần mềm quản lý quan hệ khách hàng (CRM) khi trên khoảng 200 khách |
| Gom tin nhắn | chép tay từ ứng dụng nhắn tin, mạng xã hội trên máy tính | hộp thư chung nhiều kênh của nhà cung cấp mạng xã hội |
| Thu thập khách tiềm năng thêm | Google Forms đặt trên trang giới thiệu | trang đặt lịch trả phí |

## 6. Tiêu chí nghiệm thu

Chấm trên một tuần dữ liệu thật (khoảng 30 tin, 8 khoản tiền, 10 người):
- Bảng khách tiềm năng có đủ mọi khách trong danh sách người trực tự đếm, mỗi người một dòng; tin chưa xếp bằng 0.
- Bảng phải thu không có khoản trùng, không ô nào "đã nhận" khi chưa có xác nhận của người kiểm tiền, số không có trong dữ liệu ghi "chưa có số".
- Mỗi cơ hội ra tiền trong 30 ngày có một người phụ trách và một việc trong 7 ngày; việc chỉ chủ được quyết nằm ở "Việc cần chủ quyết".
- Mỗi câu soạn sẵn gửi được sau khi sửa nhiều nhất một chỗ; bảng không chứa số tài khoản, số điện thoại, địa chỉ nhà hay chuyện riêng tư; AI không gửi tin nào.

## 7. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Một người nhắn hai kênh bị đếm hai khách | cùng tên và cùng câu hỏi xuất hiện ở hai dòng | bước 3: gộp một dòng, ghi đủ số tin |
| Khoản trùng ghi hai lần | tổng tiền phải thu lớn hơn thật | bước 4: gộp ghi chép cùng người cùng khoản, ghi đã gộp ghi chép nào |
| Tự đoán số tiền thiếu | dòng có số mà dữ liệu không có | ghi "chưa có số", không cộng vào tổng |
| Viết "đã nhận tiền" khi khách chỉ báo đã chuyển | câu trả lời khách có chữ "nhận" | chỉ gửi sau khi người kiểm tiền xác nhận |
| Cơ hội không có việc kế tiếp | cột "Việc làm trong 7 ngày" trống | mỗi cơ hội một việc cụ thể, một người, một hạn |
| AI quyết thay chủ việc tốn tiền | câu soạn sẵn hứa giảm giá, quà, ưu đãi | chuyển thành câu hỏi ở "Việc cần chủ quyết" |
| Chép chuyện riêng của người quen vào sổ | hồ sơ có lý do sức khoẻ hoặc gia cảnh | bỏ hẳn, chỉ ghi "có việc riêng" |
| Lời hứa với người giúp bị bỏ quên | người giới thiệu chưa được cảm ơn | bước 6: lời hứa chưa thực hiện xếp đầu sổ kèm người phụ trách |

## 8. Luật an toàn

- Không đưa vào AI: mật khẩu, mã xác thực, số tài khoản, số thẻ, giấy tờ tuỳ thân, lương, số điện thoại và địa chỉ cá nhân của khách hay nhân viên, chuyện riêng tư của người quen.
- Việc liên quan tới người khác (gửi tin, gọi, hẹn, giới thiệu, chuyển tiền, ký) thì AI chỉ soạn, chủ hoặc người được giao tự làm.
- AI không tự quyết thay chủ việc tốn tiền hay cam kết: giảm giá, tặng quà, nhận hoặc trả vốn, điều khoản với đối tác.
- Tiền chỉ được đối chiếu bởi người kiểm tiền, tự xem trong ứng dụng ngân hàng; AI chỉ nhận lại "đã nhận" hoặc "chưa nhận".
- Xoá tệp dữ liệu thô sau 7 ngày; ba sổ chỉ giữ tóm tắt, không giữ tin thô.
