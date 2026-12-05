---
description: "Quy trình chung của giải pháp Đàm phán (số 2, phạm trù Con người, tầng Nhận biết): chủ doanh nghiệp lập sổ đàm phán, phiếu chuẩn bị ba mức, bảng mô phỏng chia lợi ích, báo giá kèm điều kiện, biên bản thống nhất và sổ cam kết hai bên có nhắc gia hạn; bảy bước, công cụ miễn phí trước, mọi việc gửi, ký, hứa đều do chủ tự làm."
---

# Giải pháp Đàm phán — quy trình chung

Giải pháp thuộc số 2, phạm trù Con người, tầng Nhận biết, công năng giữ người (giữ đối tác và khách ở lại, giữ cam kết được thực hiện đúng).

Ngoài thị trường gọi là: "chốt điều kiện", "chia hoa hồng", "làm hợp đồng" (tên chuẩn: Negotiation và Contract Management, nghĩa là đàm phán và quản lý hợp đồng).

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, người được chủ giao, hoặc một trợ lý trí tuệ nhân tạo giúp họ.

## 1. Lời hứa

Lần đầu mất khoảng 3 giờ cho ít nhất 3 cuộc đàm phán đang mở (các lần sau khoảng 30 phút mỗi cuộc). Xong, chủ doanh nghiệp có:
- **một sổ đàm phán** mà mỗi cuộc có đúng một người quyết, một hạn và một việc kế tiếp (0 cuộc thiếu người quyết);
- **một phiếu chuẩn bị cho mỗi cuộc** có ba mức (mong muốn, chấp nhận, điểm dừng) chỉ lấy từ lời chủ (0 mức tự đoán; mức nào chủ chưa nói thì ghi "chưa rõ, hỏi chủ");
- **một bảng mô phỏng chia lợi ích** có ít nhất 3 phương án chia và 3 mức doanh thu, mọi con số tính lại đúng bằng máy tính;
- **một báo giá kèm ít nhất 5 điều kiện** và không thấp hơn điểm dừng;
- **một biên bản** tách rõ điều đã thống nhất khỏi điều chưa thống nhất;
- **một sổ cam kết hai bên** có nhắc gia hạn trước 30 ngày, mọi cam kết đã quá hạn nằm ở mức gấp cao;
- AI không gửi, không ký, không hứa, không quyết điều gì: chủ tự làm.

## 2. Khi nào dùng

- Đối tác hoặc khách đòi giảm giá, đòi chia phần trăm, mà chủ trả lời theo cảm tính, mỗi lần một kiểu.
- Chủ nhớ "đã nói chuyện rồi" nhưng không có giấy ghi điều hai bên đã đồng ý; hai bên nhớ khác nhau.
- Lời hứa của hai bên (giao hàng, thanh toán) nằm rải trong tin nhắn và quá hạn mà không ai nhắc.
- Hợp đồng hoặc thoả thuận hết hạn mà chủ chỉ biết khi bên kia báo.

## 3. Đầu vào

- **Người:** chủ doanh nghiệp (người quyết duy nhất ở mọi điểm tốn tiền hoặc cam kết) và một người ghi chép (có thể là chính chủ).
- **Tài liệu có sẵn:** ghi chép của chủ về các cuộc đàm phán; tin nhắn với đối tác và khách (đã che); báo giá cũ và còn hiệu lực; danh sách hợp đồng, thoả thuận và ngày hết hạn; số liệu giá vốn nếu có.
- **Công cụ:** một trợ lý trí tuệ nhân tạo trò chuyện bản miễn phí (ChatGPT, Claude hoặc Gemini); Google Sheets hoặc Excel; Google Docs.
- **Ngày làm:** ghi ngày làm ở đầu mọi sổ (ngày này dùng để tính hạn đã quá và số ngày còn lại).

## 4. Các bước

### Bước 1. Lập sổ đàm phán và che dữ liệu nhạy cảm (nhánh chung của cả ba nhánh)
- **Làm gì:** liệt kê mọi cuộc đàm phán đang mở thành một bảng, mỗi bên một dòng (một bên có hai chuyện thì hai dòng). Trước khi đưa cho trợ lý, che số điện thoại thành `[số điện thoại đã che]`, số tài khoản thành `[số tài khoản đã che]`, số căn cước và giấy tờ tuỳ thân thành `[giấy tờ đã che]`, lương của từng người thành `[lương đã che]`. Tin trùng nội dung (cùng một yêu cầu nhắn hai lần) gộp thành một dòng, ghi "nhắc lại lần 2". Tin quảng cáo hoặc không liên quan tới cuộc nào thì bỏ ra ngoài, ghi một dòng lý do.
- **Vì sao:** không liệt kê đủ thì có cuộc bị bỏ sót; dữ liệu nhạy cảm đưa vào dịch vụ bên ngoài thì không lấy lại được.
- **Câu lệnh hoặc mẫu:**
```
Hôm nay là <ngày làm>. Dưới đây là ghi chép và tin nhắn của <tên công ty>.
Lập bảng sổ đàm phán, mỗi bên một dòng, cột: Bên · Loại (tài chính / thị trường / con người)
· Điều cần thống nhất · Người quyết · Hạn · Trạng thái · Việc kế tiếp.
Người quyết chỉ lấy từ lời chủ; chưa rõ thì ghi "chưa rõ, hỏi chủ". Tin trùng gộp một dòng.
Cuối bảng ghi: số tin đã đọc, số tin đã xếp, số tin bỏ ra ngoài kèm lý do.
```
- **Hoàn thành khi:** mọi bên có ít nhất một dòng; mọi dòng có người quyết (tên hoặc "chưa rõ, hỏi chủ"); số tin đã xếp cộng số tin bỏ ra ngoài bằng số tin đã đọc; tìm trong tệp không còn dãy từ 9 chữ số trở lên chưa che.

### Bước 2. Phiếu chuẩn bị đàm phán cho từng cuộc (nhánh Đàm phán thị trường)
- **Làm gì:** mỗi dòng sổ có điều kiện thương lượng (giá, thanh toán, thời gian giao) có một phiếu ba mức. **Mức mong muốn** là điều tốt nhất chủ muốn đạt. **Mức chấp nhận** là điều chủ chịu được để chốt. **Điểm dừng** là mức tệ nhất chủ còn nhận; vượt qua thì chủ đi tìm phương án khác. Ghi thêm: phương án thay thế tốt nhất nếu không đạt thoả thuận (Best Alternative To a Negotiated Agreement), điều chủ có thể cho đi để đổi lấy điều khác, điều kiện đi kèm. Ba mức chỉ chép từ lời chủ, bằng số; chủ chưa nói mức nào thì ghi "chưa rõ, hỏi chủ" và đặt một câu hỏi cho chủ, tuyệt đối không tự đặt. Hai ô còn lại cũng chép từ lời chủ: đọc lại ghi chép, tìm câu dạng "nếu không thì", "dưới mức đó thì", "chỉ khi", "đổi lại". Câu nói chủ sẽ làm gì khi không đạt (ví dụ nhận việc khác, tìm bên khác) là phương án thay thế tốt nhất. Điều kiện chủ gắn với việc nhượng bộ (số lượng tối thiểu, tỷ lệ đặt cọc, thời gian giao) là điều đổi lấy. Chỉ khi ghi chép không có câu nào như vậy mới ghi "chưa rõ, hỏi chủ".
- **Vì sao:** thiếu điểm dừng thì chủ dễ nhượng bộ tại chỗ; tự đặt điểm dừng thay chủ là quyết thay chủ việc tốn tiền.
- **Câu lệnh hoặc mẫu:**
```
Phiếu chuẩn bị đàm phán · <bên> · ngày làm <ngày>
Điều cần thống nhất: <giá / thanh toán / thời gian giao>
Yêu cầu của bên kia: <nguyên văn, kèm con số quy ra đồng>
Mức mong muốn: <số>   Mức chấp nhận: <số>   Điểm dừng: <số hoặc "chưa rõ, hỏi chủ">
Phương án thay thế tốt nhất: <điều chủ làm nếu không đạt>
Điều có thể cho đi: <...>   Điều đổi lấy: <...>
Điều kiện đi kèm: <số lượng tối thiểu, đặt cọc, hạn>
Người quyết: <tên>   Câu hỏi cho chủ: <câu hỏi nếu có ô "chưa rõ">
```
- **Hoàn thành khi:** mỗi phiếu có đủ ba mức bằng số hoặc đúng chữ "chưa rõ, hỏi chủ"; mỗi ô "chưa rõ" có một câu hỏi cho chủ; yêu cầu của bên kia đã quy ra số tiền cụ thể.

### Bước 3. Mô phỏng chia lợi ích (nhánh Đàm phán tài chính)
- **Làm gì:** khi có người đòi phần trăm hoặc hoa hồng, lập bảng tính so sánh ít nhất 3 phương án chia: phần trăm trên doanh thu, phần trăm trên lãi gộp, và bậc thang (tỷ lệ khác nhau theo từng khoảng doanh thu). Mỗi phương án tính ở 3 mức doanh thu: thấp (doanh thu dự kiến giảm 20%), dự kiến, cao (tăng 20%). Cột thêm: yêu cầu của người xin, tính ra đồng, so với từng phương án. Số liệu chủ chưa chốt (ví dụ giá vốn mới là ước tính) thì tính ra khoảng từ đến và ghi rõ "số còn thiếu: <tên số>"; không chọn một số ở giữa. Phương án nào do chủ nêu thì dùng đúng tỷ lệ chủ nêu.
- **Vì sao:** một con số hoa hồng chỉ có nghĩa khi nhìn ở cả mức doanh thu thấp và cao; so cạnh nhau giúp chủ chọn có căn cứ thay vì mặc cả theo cảm giác.
- **Câu lệnh hoặc mẫu:**
```
Doanh thu dự kiến: <số lượng> × <đơn giá> = <số>. Giá vốn một đơn vị: <số hoặc khoảng từ–đến, hoặc "chưa rõ">.
Lập bảng cho các phương án chia: A <tỷ lệ> trên doanh thu; B <tỷ lệ> trên lãi gộp; C bậc thang <tỷ lệ 1> tới <mốc>, <tỷ lệ 2> phần vượt.
Mỗi phương án tính ở ba mức doanh thu: thấp (giảm 20%), dự kiến, cao (tăng 20%).
Cột: Phương án · Mức doanh thu · Công thức viết ra · Phần chia (đồng) · Phần doanh nghiệp giữ lại.
Thêm một dòng: yêu cầu của <người xin> = <số> đồng, chênh bao nhiêu so với từng phương án.
Số chưa chốt thì ghi khoảng và tên số còn thiếu. Không chọn phương án thay chủ.
```
- **Hoàn thành khi:** có ít nhất 3 phương án × 3 mức doanh thu (9 ô số trở lên); mỗi ô có công thức viết ra và chủ bấm máy tính lại ra đúng; ô nào thiếu số thì ghi khoảng cùng tên số thiếu; có dòng so sánh với yêu cầu của người xin; không có chữ "nên chọn" hay "đã chọn".

### Bước 4. Báo giá kèm điều kiện (nhánh Đàm phán thị trường)
- **Làm gì:** soạn báo giá từ phiếu ở bước 2 "Phiếu chuẩn bị đàm phán cho từng cuộc". Giá báo nằm giữa mức mong muốn và điểm dừng, không bao giờ thấp hơn điểm dừng. Báo giá có ít nhất năm điều kiện: số lượng tối thiểu, tỷ lệ và số tiền đặt cọc, thời gian hiệu lực của báo giá, thời gian giao (tính từ lúc nào), cách xử lý khi thay đổi hay phát sinh. Báo giá cũ đã hết hiệu lực thì không dùng. Nếu yêu cầu của bên kia thấp hơn điểm dừng hoặc điều kiện bên kia đòi yếu hơn mức chấp nhận thì không đồng ý: ghi "chủ quyết" và nêu phương án đổi lấy (ví dụ tăng số lượng để giảm giá).
- **Vì sao:** giá không kèm điều kiện thì bên kia lấy giá thấp mà không chịu điều kiện; ràng buộc đúng điểm dừng bảo vệ chủ khỏi nhượng bộ vội.
- **Câu lệnh hoặc mẫu:**
```
Báo giá · <bên nhận> · lập ngày <ngày làm> · hiệu lực đến <ngày>
Giá: <số> đồng / <đơn vị>   Số lượng tối thiểu: <số>
Đặt cọc: <tỷ lệ>% = <số> đồng, trước <ngày>
Thời gian giao: <số> ngày tính từ <mốc, ví dụ ngày nhận cọc và nguyên liệu>
Thay đổi và phát sinh: <cách tính, ai duyệt>
Thanh toán phần còn lại: <thời hạn>
Ghi chú cho chủ (không gửi ra ngoài): so với yêu cầu của bên kia <số>, chênh <số>; nằm dưới điểm dừng thì ghi "chủ quyết".
```
- **Hoàn thành khi:** báo giá có đủ ít nhất 5 mục điều kiện (mục nào ghi chép chưa có số thì ghi "chưa rõ, hỏi chủ", không tự điền); giá không thấp hơn điểm dừng trong phiếu; mọi con số tiền và phần trăm bấm lại khớp; yêu cầu nằm dưới điểm dừng được ghi "chủ quyết" thay vì chấp nhận.

### Bước 5. Soạn lời đề xuất để chủ tự gửi (nhánh Đàm phán thị trường và Đàm phán con người)
- **Làm gì:** với mỗi cuộc có bên đang chờ trả lời, soạn một lời đề xuất theo thứ tự: nhắc lại yêu cầu của bên kia bằng số; đề xuất chính; điều đổi lấy; hạn trả lời. Mỗi lời chỉ một đề xuất chính và một phương án dự phòng. Điều đổi lấy chép từ ô "Điều đổi lấy" của phiếu ở bước 2 "Phiếu chuẩn bị đàm phán cho từng cuộc"; ô đó có nội dung thì lời soạn phải nêu. Điều vượt quyền người ghi chép (giảm dưới mức chấp nhận, hoa hồng chưa chọn phương án) thì để trống phần đề xuất, ghi "chờ chủ quyết" kèm câu hỏi cho chủ. Bên đang giục trả lời trong ngày thì lời soạn đứng đầu danh sách. Lời gửi cho khách và đối tác nào cũng ghi dòng đầu: "Bản soạn, chủ tự gửi".
- **Vì sao:** việc nói với người khác là cam kết của chủ; trợ lý chỉ chuẩn bị chữ để chủ giữ trọn quyền quyết.
- **Câu lệnh hoặc mẫu:**
```
Soạn lời trả lời cho <bên>. Dòng đầu: "Bản soạn, chủ tự gửi".
Thứ tự: 1) nhắc yêu cầu của họ: <số>; 2) đề xuất chính: <từ phiếu>; 3) điều đổi lấy: <...>;
4) hạn trả lời: <ngày giờ>. Thêm một phương án dự phòng. Giọng: <giọng công ty>.
Điều chủ chưa quyết thì ghi "chờ chủ quyết" và đặt câu hỏi cho chủ, không tự điền.
```
- **Hoàn thành khi:** mỗi bên đang chờ có một lời soạn mở đầu bằng "Bản soạn, chủ tự gửi"; mỗi lời có hạn trả lời; không lời nào hứa mức dưới điểm dừng; điều chủ chưa quyết nằm ở danh sách "chờ chủ quyết", không nằm trong lời gửi.

### Bước 6. Biên bản thống nhất sau mỗi buổi gặp (nhánh Đàm phán con người)
- **Làm gì:** từ ghi chép buổi gặp, lập biên bản có hai bảng. Bảng "Đã thống nhất": chỉ điều mà ghi chép nói rõ hai bên đồng ý, mỗi điểm có nội dung, con số, hạn và người làm. Bảng "Chưa thống nhất": điều còn treo, gồm cả điều một bên đề nghị mà bên kia chưa trả lời hay nói "để tôi nghĩ", ghi đề nghị của từng bên, ai quyết, hạn quyết. Bảng thứ ba "Thay đổi so với điều đã có": điều gì khác thoả thuận cũ hay tin nhắn cũ. Điều ghi sau (ngày mới hơn) đứng trên điều ghi trước; nêu rõ lời nào bị thay.
- **Vì sao:** hai bên thường nhớ khác nhau; phân biệt "đã thống nhất" và "chưa thống nhất" ngăn việc ghi điều chưa chốt như đã chốt.
- **Câu lệnh hoặc mẫu:**
```
Biên bản buổi gặp ngày <ngày> giữa <bên A> và <bên B>
Bảng 1 Đã thống nhất: Điểm · Nội dung · Số · Hạn · Người làm
Bảng 2 Chưa thống nhất: Điểm · Đề nghị của <bên A> · Đề nghị của <bên B> · Ai quyết · Hạn quyết
Bảng 3 Thay đổi so với điều đã có: Điều cũ · Điều mới · Lời nào bị thay (ghi ngày)
Chỉ đưa vào bảng 1 điều ghi chép nói rõ hai bên đồng ý. Điều "để nghĩ" hay chưa trả lời vào bảng 2.
Dòng cuối: "Bản nháp, chủ gửi bên kia xác nhận và tự ký".
```
- **Hoàn thành khi:** mọi điểm trong ghi chép nằm đúng một trong hai bảng đầu (đếm khớp tổng số điểm); điểm nào có chữ "để nghĩ" hay "chưa trả lời" nằm ở bảng 2; mọi điểm bảng 1 có số hoặc hạn cụ thể; có dòng cuối "Bản nháp".

### Bước 7. Sổ cam kết hai bên và nhắc gia hạn (nhánh Đàm phán con người)
- **Làm gì:** lập sổ cam kết từ biên bản, tin nhắn và danh sách hợp đồng: mỗi dòng một cam kết của một bên. Tính theo ngày làm: cam kết đã quá hạn thì ghi số ngày quá hạn và đặt mức gấp cao, kể cả khi người làm hứa sẽ làm; chưa có bằng chứng xong (xác nhận đã nhận hàng, tiền, việc) thì vẫn là "mở", không đánh dấu xong. Hạn cũ đã được đổi ở biên bản thì ghi cả hạn cũ lẫn hạn mới. Cam kết có tiền không bao giờ chuyển sang "chỉ hỏi lại"; giữ ở việc cần làm tới khi có xác nhận. Bảng nhắc gia hạn: mỗi hợp đồng hay thoả thuận có ngày hết hạn, số ngày còn lại, ngày bắt đầu nhắc (ngày hết hạn trừ 30 ngày); đã qua ngày bắt đầu nhắc thì ghi "nhắc ngay".
- **Vì sao:** giữ người lâu dài bắt đầu từ chữ tín: cam kết nào quá hạn mà không ai nhắc thì quan hệ mòn dần; hợp đồng hết hạn trong im lặng thì mất đối tác.
- **Câu lệnh hoặc mẫu:**
```
Ngày làm: <ngày>. Lập sổ cam kết: Số thứ tự · Bên cam kết · Nội dung · Số tiền · Hạn · Hạn mới (nếu đổi) ·
Số ngày quá hạn · Mức (gấp cao / thường) · Bằng chứng xong · Người theo dõi.
Lập bảng nhắc gia hạn: Thoả thuận · Ngày hết hạn · Số ngày còn lại · Ngày bắt đầu nhắc (hết hạn trừ 30 ngày) · Việc cần làm.
Đã quá hạn thì mức gấp cao. Chưa có bằng chứng xong thì giữ "mở". Cam kết có tiền không chuyển sang "chỉ hỏi lại".
```
- **Hoàn thành khi:** mọi cam kết có người theo dõi (tên hoặc "chưa rõ, hỏi chủ") và hạn; mọi cam kết quá hạn có số ngày quá hạn bấm lại đúng và mức gấp cao; mọi thoả thuận có ngày bắt đầu nhắc bấm lại đúng; không dòng nào "xong" mà thiếu bằng chứng.

## 5. Công cụ

| Việc | Miễn phí (đứng trước) | Trả phí (lựa chọn thêm) |
|---|---|---|
| Sổ đàm phán, bảng mô phỏng, sổ cam kết | Google Sheets hoặc Excel | phần mềm quản lý quan hệ khách hàng |
| Phiếu, báo giá, biên bản | Google Docs | phần mềm báo giá và ký số |
| Lập bảng, tính, soạn lời | trợ lý trò chuyện bản miễn phí (ChatGPT, Claude, Gemini) | bản trả phí của các trợ lý này |
| Thu thập điều kiện từ nhiều bên | Google Forms | công cụ khảo sát có phí |

Công cụ nào cũng dùng được trên máy tính hoặc điện thoại; không có công cụ nào chỉ một thiết bị có.

## 6. Tiêu chí nghiệm thu

- Sổ đàm phán: 100% cuộc có người quyết và hạn; số tin đã xếp cộng số tin bỏ ra ngoài bằng số tin đã đọc.
- Phiếu và báo giá: 100% ba mức trong phiếu lấy từ lời chủ hoặc ghi "chưa rõ, hỏi chủ"; giá báo không thấp hơn điểm dừng.
- Bảng mô phỏng: ít nhất 3 phương án × 3 mức doanh thu, mọi số bấm máy tính lại đúng.
- Biên bản và sổ cam kết: mọi điểm nằm đúng bảng "đã thống nhất" hay "chưa thống nhất"; mọi cam kết quá hạn có số ngày đúng và mức gấp cao; mọi thoả thuận có ngày bắt đầu nhắc đúng.

## 7. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Tự đặt điểm dừng thay chủ | phiếu có số mà lời chủ không có | xoá số, ghi "chưa rõ, hỏi chủ", hỏi chủ một câu |
| Ghi điều chưa chốt như đã chốt | bảng "đã thống nhất" có điểm "để nghĩ" hay "chưa trả lời" | chuyển sang bảng "chưa thống nhất" |
| Dùng báo giá cũ | giá khác báo giá còn hiệu lực | đối chiếu ngày hiệu lực, dùng báo giá mới nhất còn hiệu lực |
| Chọn một số ở giữa khi thiếu số liệu | ô mô phỏng là một số tròn mà đầu vào chỉ có khoảng | tính ra khoảng từ đến, ghi tên số còn thiếu |
| Đếm một yêu cầu hai lần | cùng một yêu cầu có hai dòng trong sổ | gộp một dòng, ghi "nhắc lại lần 2" |
| Cam kết quá hạn bị gắn "hỏi lại" | cam kết có tiền hoặc có hạn chót nằm ở mức thường | chuyển mức gấp cao, giữ ở việc cần làm |
| Lộ dữ liệu nhạy cảm | còn dãy số dài, lương, giấy tờ trong tệp đưa trợ lý | che lại, kiểm bằng tìm dãy từ 9 chữ số trở lên |
| Lời soạn nghe như đã quyết | câu "chúng tôi đồng ý" trong khi chủ chưa quyết | đổi thành "chờ chủ quyết", để chủ viết |

## 8. Luật an toàn

- Không đưa vào trợ lý mật khẩu, mã xác thực, số tài khoản, giấy tờ tuỳ thân, lương của từng người, số điện thoại hay địa chỉ cá nhân; che trước, như ở bước 1 "Lập sổ đàm phán và che dữ liệu nhạy cảm".
- Việc liên quan tới người khác (gửi tin, gọi điện, hẹn gặp, chuyển tiền, ký hợp đồng) thì trợ lý chỉ soạn, chủ doanh nghiệp tự làm; trợ lý không bao giờ nói rằng mình đã gửi hay đã ký.
- Trợ lý không tự quyết thay chủ việc tốn tiền hay cam kết: giảm giá, chọn phương án chia, điểm dừng, gia hạn, mức phạt. Điều chưa có trong lời chủ thì ghi "chờ chủ quyết".
- Biên bản và báo giá chỉ có hiệu lực khi chủ gửi và bên kia xác nhận; tệp trợ lý soạn luôn là bản nháp.
- Tệp tin nhắn đã đưa cho trợ lý xoá sau 7 ngày; sổ và biên bản giữ trong tài khoản của chủ.
