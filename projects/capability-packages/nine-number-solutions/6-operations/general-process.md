---
description: "Quy trình chung giải pháp Điều hành (số 6, phạm trù Con người, tầng Thấu hiểu, công năng chăm người): từ ghi chép thô của chủ doanh nghiệp dựng bảy sản phẩm điều hành gồm ngân sách từng bộ phận, luồng duyệt chi, quy trình chuẩn kèm bảng kiểm chất lượng, phiếu giao việc có nghiệm thu, sổ tay văn hoá, bảng quyền lợi đối tác và bảng điều hành tuần; AI chỉ soạn, chủ tự quyết và tự gửi; bảy bước, mẫu điền, câu lệnh, công cụ miễn phí trước."
---

# Giải pháp Điều hành — quy trình chung

Giải pháp số 6 trong chín giải pháp theo chín số: phạm trù Con người, tầng Thấu hiểu, công năng chăm người (nhân viên và đối tác làm đúng chuẩn mà chủ không cần có mặt).

Ngoài thị trường gọi là: quản trị vận hành, quy trình chuẩn, chỉ số hiệu suất (Operations Management, Standard Operating Procedure, KPI) · "quản lý nhân viên", "giao việc", "quy trình chuẩn".

Dùng chung với năng lực Giao việc có nghiệm thu: [phiếu giao việc đầy đủ](../../2-task-acceptance/general-process.md). Dùng chung với năng lực Hồ sơ vận hành số: [hồ sơ công ty cho AI](../../1-operations-profile/general-process.md). Tệp này vẫn tự đủ: người đọc không cần mở hai tệp đó.

## 1. Lời hứa

Lần đầu mất khoảng 3 giờ (chia nhiều buổi được); các tuần sau mỗi tuần khoảng 45 phút. Từ ghi chép thô của chủ doanh nghiệp, người làm theo có **bộ điều hành** gồm bảy sản phẩm, và:
- **mọi khoản chi chờ duyệt có đúng một người duyệt** hoặc nhãn "chờ báo giá" khi tin chưa nêu số tiền (đối chiếu với danh sách khoản chi người làm tự đếm trước: 0 khoản bị sót, 0 khoản đếm trùng);
- **mọi việc đã giao có đúng một người nhận có tên, một hạn bằng ngày cụ thể và một người nghiệm thu**; việc chưa rõ người nhận thì mang nhãn "chưa rõ" kèm câu hỏi cho chủ;
- **quy trình chuẩn cho một điểm chạm với khách có không quá 8 dòng bảng kiểm**, một người lạ chấm xong bằng chứng trong khoảng 5 phút;
- **chủ chỉ đọc một bảng điều hành tuần** (khoảng 15 phút) và mọi điều cần chủ quyết đã nằm sẵn trong đó, kèm câu soạn sẵn;
- AI không duyệt chi, không chuyển tiền, không gửi tin, không hứa với ai thay chủ.

## 2. Khi nào dùng

- Khoản chi nào cũng hỏi chủ, hoặc chi xong mới báo; không ai biết bộ phận nào còn bao nhiêu tiền trong tháng.
- Cùng một việc với khách mà mỗi nhân viên làm một kiểu; khách phàn nàn lặp lại ở cùng một chỗ.
- Việc giao trong nhóm nhân viên bị trôi: không rõ ai nhận, hạn khi nào, đã xong chưa.
- Chủ phải có mặt thì mọi việc mới đúng; điều chủ muốn ở nhân viên và đối tác chỉ nằm trong đầu chủ.

## 3. Đầu vào

- **Người:** chủ doanh nghiệp (người quyết), một người điều phối (chủ hoặc quản lý được giao) làm theo các bước; mỗi tuần sau đó khoảng 45 phút.
- **Tài liệu có sẵn (có gì dùng nấy):** ghi chép lời chủ về bộ phận, người phụ trách, mức duyệt chi, điều chủ muốn ở nhân viên và đối tác; bảng ngân sách hoặc sổ chi tháng này; các đề nghị chi chờ duyệt; tin khách phàn nàn hoặc hỏi; tin nhóm nhân viên có giao việc.
- **Công cụ:** xem mục 5 "Công cụ".

## 4. Các bước

Câu mở đầu dùng chung cho mọi cuộc trò chuyện với AI (gọi là **câu mở đầu**):
```
Bạn là trợ lý điều hành cho <tên công ty>, hôm nay là <thứ, ngày/tháng/năm>. Chỉ dùng thông tin trong tệp tôi đưa. Điều không có thì ghi đúng chữ "chưa có trong ghi chép", không tự đoán số tiền, tên người hay ngày. Mỗi hạn tương đối trong tin ("trước thứ Tư tuần sau") đổi thành ngày cụ thể theo ngày của tin; "trước <thứ>" thì hạn là ngày thứ đó đầu tiên sau ngày của tin (tin đăng vào đúng thứ đó thì lấy tuần sau). Bạn chỉ soạn: không duyệt chi, không chuyển tiền, không gửi tin, không hứa với khách hay đối tác thay tôi.
```

### Bước 1. Gom ghi chép, che dữ liệu nhạy cảm, lập bản đồ vận hành
- **Làm gì:** dán mọi ghi chép vào một tệp `raw-<ngày>.md`, mỗi nguồn một khối có ngày. Che trước khi đưa AI: số điện thoại thành `[số điện thoại đã che]`; số tài khoản ngân hàng thành `[số tài khoản đã che]`; lương, thưởng, phụ cấp của từng người thành `[lương đã che]` (tên người và khoản chi của công ty giữ nguyên). Rồi điền **bản đồ vận hành** gồm ba bảng: bộ phận và người phụ trách; bậc duyệt chi; điều mâu thuẫn hoặc chưa rõ. Tên người phụ trách chỉ lấy từ lời chủ hoặc hồ sơ, không tự đề xuất. Hai lời mâu thuẫn nhau: cả hai do chủ nói thì theo lời có ngày mới hơn; một lời của chủ và một lời của người khác thì theo lời chủ; luôn ghi cả hai vào bảng thứ ba kèm ngày và câu hỏi cho chủ.
- **Vì sao:** AI chỉ làm đúng khi biết trước ai phụ trách gì và ai duyệt tới mức nào; thiếu bản đồ này, AI ghi "cả nhóm" hoặc tự đặt mức duyệt. Dữ liệu được đưa lên dịch vụ AI bên ngoài nên phải che trước.
- **Câu lệnh hoặc mẫu:** câu mở đầu, rồi:
```
Đọc raw-<ngày>.md và điền ba bảng:
1. Bộ phận | Trưởng bộ phận (đúng một tên) | Hạn mức chi tháng này
2. Bậc | Khoảng tiền | Người duyệt | Luật ngoại lệ (vượt hạn mức, người xin trùng người duyệt)
3. Điều mâu thuẫn hoặc chưa rõ | Lời thứ nhất (ngày) | Lời thứ hai (ngày) | Tạm theo | Câu hỏi cho chủ
Cuối cùng liệt kê mọi chuỗi từ 9 chữ số trở lên còn sót trong tệp.
```
- **Hoàn thành khi:** tìm trong tệp không còn dãy từ 9 chữ số (liền hoặc cách nhau bằng dấu cách) chưa che; mỗi bộ phận có đúng một trưởng bộ phận mang tên; bảng bậc có đủ các bậc chủ nói và dòng ngoại lệ; mọi mâu thuẫn có một dòng trong bảng thứ ba.

### Bước 2. Lập bảng ngân sách từng bộ phận (nhánh Điều hành tài chính)
- **Làm gì:** từ sổ chi tháng, lập bảng ngân sách mỗi bộ phận đúng một dòng. Dòng bị chép trùng thì gộp thành một và ghi "đã gộp". Tỷ lệ đã dùng bằng đã chi chia hạn mức. Trạng thái: "an toàn" dưới 70%, "chú ý" từ 70% tới dưới 90%, "sát hạn" từ 90% trở lên. Bộ phận thiếu hạn mức hoặc thiếu số đã chi thì ô còn lại và trạng thái ghi "chưa kiểm được", không tự đoán, và đưa vào danh sách câu hỏi. Dòng tổng chỉ cộng các bộ phận có đủ cả hai số, và ghi tên bộ phận không được cộng.
- **Vì sao:** chủ cần thấy bộ phận nào sắp hết tiền trước khi duyệt thêm khoản mới; số đoán làm chủ quyết sai.
- **Câu lệnh hoặc mẫu:**
```
Lập bảng: Bộ phận | Trưởng bộ phận | Hạn mức | Đã chi | Còn lại | Tỷ lệ đã dùng (làm tròn một chữ số thập phân) | Trạng thái.
Dòng tổng chỉ cộng bộ phận đủ số; ghi riêng bộ phận bị loại khỏi tổng và lý do. Dòng bị chép trùng thì gộp một dòng và ghi "đã gộp".
Liệt kê số liệu còn thiếu thành câu hỏi gửi <người giữ sổ chi>.
```
- **Hoàn thành khi:** mỗi bộ phận đúng một dòng, đủ cột; không có số "còn lại" cho bộ phận thiếu số; hai phép kiểm đạt: tổng hạn mức trừ tổng đã chi bằng tổng còn lại, và tỷ lệ của từng dòng tính lại bằng máy tính ra cùng kết quả.

### Bước 3. Dựng luồng duyệt chi và xếp từng khoản chờ duyệt (nhánh Điều hành tài chính)
- **Làm gì:** (a) gộp khoản trùng (cùng người xin, cùng nội dung, cùng số tiền, tin gửi sát nhau): tính một khoản, ghi số tin đã gộp. (b) Xác định bộ phận của từng khoản theo thứ tự: người được gọi đích danh trong đề nghị là trưởng bộ phận nào thì khoản thuộc bộ phận đó; không có người được gọi thì chọn bộ phận có tên khớp nghĩa nhất với loại hàng hoặc việc chi; không khớp thì ghi "chưa rõ bộ phận", hỏi chủ, tạm theo bộ phận của người được gọi đích danh, hoặc của người xin nếu không có ai được gọi. Mỗi khoản một dòng, xếp bậc theo bảng bậc ở bước 1: khoản làm bộ phận vượt hạn mức còn lại thì chủ quyết dù số nhỏ; người xin trùng người duyệt thì chuyển lên người duyệt kế tiếp khác người xin; khoản có số tiền nằm giữa hai ngưỡng mà bước 1 ghi là mâu thuẫn thì người duyệt theo lời tạm và cột ghi chú nêu mâu thuẫn đó; tin chưa nêu số tiền thì nhãn "chờ báo giá", chưa xếp bậc, kèm câu hỏi người xin. (c) Mỗi khoản so với số còn lại hiện tại của bộ phận (chưa tính khoản chờ khác); bảng tổng theo bộ phận cho tổng khoản chờ và số còn lại nếu duyệt hết. (d) Soạn một đề xuất "nên duyệt", "hỏi thêm" hoặc "chuyển chủ" kèm lý do một câu, và một câu nhắc gửi người duyệt. Người duyệt tự quyết và tự chuyển tiền.
- **Vì sao:** luồng duyệt rõ thì nhân viên biết xin ai, chủ chỉ thấy khoản thật sự cần chủ; kiểm theo bộ phận chặn việc nhiều khoản nhỏ cộng lại vượt ngân sách.
- **Câu lệnh hoặc mẫu:**
```
Dùng bảng bậc và bảng ngân sách. Lập bảng khoản chờ duyệt: Số thứ tự | Người xin | Bộ phận | Nội dung | Số tiền | Bậc | Người duyệt | Còn lại của bộ phận (trước khi duyệt) | Vượt hạn mức bao nhiêu nếu duyệt | Ghi chú | Đề xuất.
Rồi hai bảng tổng: theo người duyệt (số khoản, tổng tiền) và theo bộ phận (tổng khoản chờ, còn lại nếu duyệt hết).
Tin trùng thì gộp; tin thiếu số tiền ghi "chờ báo giá"; số tiền không có trong tin ghi "chưa có trong ghi chép".
Soạn thêm một câu nhắc gửi từng người duyệt (tôi sẽ tự gửi). Không viết "đã duyệt".
```
- **Hoàn thành khi:** mọi khoản có đúng một người duyệt hoặc nhãn "chờ báo giá"; không khoản nào đếm hai lần; tổng tiền theo người duyệt cộng lại bằng tổng các khoản có số tiền; không câu nào nói đã duyệt hoặc đã chi.

### Bước 4. Viết quy trình chuẩn và bảng kiểm cho điểm chạm ưu tiên (nhánh Điều hành thị trường)
- **Làm gì:** (a) xếp mỗi tin khách phàn nàn hoặc yêu cầu chưa xử lý vào một **điểm chạm** (lúc khách gặp công ty: nhận yêu cầu, báo giá, thực hiện, bàn giao, thanh toán, chăm sóc sau) và đếm; tin khen hoặc hỏi thêm ghi riêng là cơ hội, không đếm là phàn nàn. (b) Chọn điểm chạm có nhiều phàn nàn nhất làm ưu tiên. (c) Viết quy trình chuẩn một trang cho điểm chạm đó: mục đích, người làm, kích hoạt khi nào, 5 tới 8 bước (mỗi bước có người, việc, thời hạn, bằng chứng), điều không được làm, khi nào chuyển chủ. (d) Từ quy trình chuẩn lập bảng kiểm không quá 8 dòng, mỗi dòng đúng hoặc sai chấm được bằng một bằng chứng cụ thể (ảnh, chữ ký, giờ gửi). (e) Điều chủ chưa nói (thời hạn, mức bồi thường) thì ghi giá trị đề xuất kèm nhãn "chờ chủ duyệt", không tự thành quy tắc; bồi thường hay hoàn tiền cho khách do chủ quyết.
- **Vì sao:** sửa điểm chạm gây phàn nàn nhiều nhất trước thì khách thấy khác nhanh nhất; bảng kiểm ngắn thì trưởng nhóm chấm được mỗi ngày.
- **Câu lệnh hoặc mẫu:**
```
Bảng 1: Điểm chạm | Số phàn nàn | Tin liên quan | Ghi chú (tin khen, hỏi thêm ghi là "cơ hội"). Chọn điểm chạm ưu tiên và nói lý do.
Bảng 2: Quy trình chuẩn của điểm chạm đó: Mục đích · Người làm · Kích hoạt khi · Bước (Số | Người | Việc | Thời hạn | Bằng chứng) · Không được · Chuyển chủ khi.
Bảng 3: Bảng kiểm tối đa 8 dòng: Số | Điều kiểm (đúng hoặc sai) | Bằng chứng nhìn ở đâu | Ứng với bước nào.
Điều chủ chưa nói: ghi "đề xuất: <giá trị> (chờ chủ duyệt)". Không hứa bồi thường.
```
- **Hoàn thành khi:** tổng số phàn nàn và cơ hội khớp tổng số tin khách; quy trình chuẩn có 5 tới 8 bước, mỗi bước đủ bốn ô; bảng kiểm không quá 8 dòng và mỗi dòng ứng một bước; mọi giá trị đề xuất mang nhãn "chờ chủ duyệt".

### Bước 5. Lập phiếu giao việc có nghiệm thu (nhánh Điều hành con người)
- **Làm gì:** từ tin nhóm nhân viên, tách mọi việc đã được giao hoặc đã được hứa (kể cả lời hứa của chủ và lời nhận của nhân viên với khách), mỗi việc một phiếu rút gọn. Người nhận đúng một tên lấy từ lời giao; lời giao mơ hồ ("các em lo nhé") thì ghi "chưa rõ" kèm câu hỏi chủ, không tự chọn tên. Hạn đổi thành ngày; tính "quá hạn N ngày" hay "còn N ngày" theo ngày hôm nay. Mỗi phiếu có kết quả cần có và bằng chứng nghiệm thu nhìn được; người nghiệm thu mặc định là người giao; người giao trùng người nhận (lời tự hứa) thì người nghiệm thu là chủ, và lời nhận của nhân viên với khách lấy từ tin khách, ghi nguồn. Lời nhận chưa có bằng chứng xong vẫn là việc đang mở. Việc cần quyết của chủ về người khác (đổi ca, thưởng, phạt) không thành phiếu, chuyển sang bước 7 "Lập bảng điều hành tuần cho chủ quyết". Việc liên quan tới lương chỉ ghi người kiểm và hạn, không ghi con số.
- **Vì sao:** việc có tên người, hạn và bằng chứng xong thì không trôi; việc không rõ người là chỗ mất việc nhiều nhất.
- **Câu lệnh hoặc mẫu:**
```
Từ tin nhóm nhân viên, lập bảng phiếu: Số | Việc | Người giao (ngày giao) | Người nhận | Hạn (ngày) | Tình trạng (quá hạn N ngày / đến hạn hôm nay / còn N ngày / chưa rõ hạn) | Kết quả cần có | Bằng chứng nghiệm thu | Người nghiệm thu | Câu hỏi cần hỏi.
Việc chưa rõ người nhận: ghi "chưa rõ" và soạn câu hỏi cho chủ. Việc cần chủ quyết nhưng không phải việc giao: liệt kê riêng.
Không chép số tiền lương, số điện thoại, số tài khoản.
```
- **Hoàn thành khi:** mỗi phiếu có đúng một người nhận hoặc nhãn "chưa rõ" kèm câu hỏi; mọi hạn là ngày cụ thể (hoặc "chưa rõ hạn" kèm câu hỏi); tình trạng tính đúng theo ngày hôm nay; mỗi phiếu có bằng chứng nghiệm thu nhìn được; không con số lương nào xuất hiện.

### Bước 6. Viết sổ tay văn hoá và bảng quyền lợi đối tác (nhánh Điều hành con người)
- **Làm gì:** (a) **Sổ tay văn hoá** một trang, từ 4 tới 6 điều: mỗi điều gồm một câu chủ đã nói, hành vi kiểm được bằng mắt, và một cặp "nên" và "không nên". Chỉ ghi điều chủ đã nói; mức phạt, thưởng, kỷ luật chủ chưa chốt thì không đưa vào sổ tay mà chuyển sang bước 7 "Lập bảng điều hành tuần cho chủ quyết". (b) **Bảng quyền lợi và lợi ích đối tác**, mỗi đối tác một dòng: vai trò, đối tác nhận gì, công ty nhận gì, hạn thanh toán, người phụ trách phía công ty, điều chưa rõ hoặc mâu thuẫn. Điều ghi chép không nói thì ghi "chưa có trong ghi chép". Hai con số mâu thuẫn thì ghi cả hai theo luật của bước 1 "Gom ghi chép, che dữ liệu nhạy cảm, lập bản đồ vận hành".
- **Vì sao:** văn hoá viết thành hành vi kiểm được thì nhân viên mới làm đúng không cần chủ nhắc; quyền lợi đối tác rõ thì tranh cãi tiền không xảy ra sau khi việc đã làm.
- **Câu lệnh hoặc mẫu:**
```
Sổ tay văn hoá (tối đa 6 điều, mỗi điều): Điều | Lời chủ đã nói (trích ý) | Hành vi kiểm được bằng mắt | Nên | Không nên.
Không đưa vào mức phạt, thưởng hay kỷ luật chủ chưa chốt; liệt kê riêng thành "chủ cần quyết".
Bảng đối tác: Đối tác | Vai trò | Đối tác nhận | Công ty nhận | Hạn thanh toán | Người phụ trách phía công ty | Điều chưa rõ hoặc mâu thuẫn.
Không ghi số tài khoản hay số điện thoại.
```
- **Hoàn thành khi:** sổ tay từ 4 tới 6 điều, mỗi điều có hành vi kiểm được bằng mắt; không điều nào là lời của AI; không có mức phạt hay thưởng chưa chốt; mỗi đối tác có một dòng và mỗi ô trống ghi "chưa có trong ghi chép"; mâu thuẫn hiện cả hai con số.

### Bước 7. Lập bảng điều hành tuần cho chủ quyết
- **Làm gì:** gom kết quả bước 2 tới bước 6 thành một bảng cho chủ, chia theo ba nhánh: Điều hành tài chính, Điều hành thị trường, Điều hành con người. Mỗi nhánh có hai phần: **kết quả** (một đến hai dòng, có con số) và **vấn đề kèm giải pháp** (mỗi vấn đề một dòng: việc chủ cần quyết, người liên quan, hạn, câu soạn sẵn để chủ tự gửi). Thêm đầu bảng: số khoản chi chờ chủ duyệt và tổng tiền; số việc quá hạn; số điều mâu thuẫn hoặc chưa rõ cần chủ trả lời. Mọi mục "chủ cần quyết" của các bước trước phải có mặt, không bớt. Mỗi vấn đề có hạn bằng ngày cụ thể (tin không nêu thì ghi "đề xuất: <ngày>") và một câu soạn sẵn. Mục riêng chủ dặn không đưa vào đâu thì không đưa vào bảng nào.
- **Vì sao:** chủ có ít thời gian; một bảng duy nhất theo ba nhánh giúp chủ quyết hết trong một lần đọc và không điều nào bị bỏ sót.
- **Câu lệnh hoặc mẫu:**
```
Gom thành "Bảng điều hành tuần <ngày>". Đầu bảng: số khoản chờ chủ duyệt và tổng tiền · số việc quá hạn · số điều chủ cần trả lời.
Ba nhánh (Điều hành tài chính, Điều hành thị trường, Điều hành con người), mỗi nhánh có "Kết quả" và "Vấn đề kèm giải pháp": Vấn đề | Người liên quan | Hạn | Chủ chọn (phương án 1, 2, 3; phương án đề xuất đứng đầu) | Câu soạn sẵn (tôi tự gửi).
Không bớt mục "chủ cần quyết" nào của các bước trước. Không viết "đã gửi", "đã duyệt", "đã quyết".
```
- **Hoàn thành khi:** số mục "chủ cần quyết" trong bảng khớp tổng của các bước trước; mỗi vấn đề có người, hạn và câu soạn sẵn; ba nhánh đều có phần kết quả có con số; không câu nào nói AI đã gửi, đã duyệt hay đã quyết.

## 5. Công cụ

| Việc | Miễn phí (dùng trước) | Trả phí (lựa chọn thêm) |
|---|---|---|
| Bảng ngân sách, bảng khoản chi, phiếu giao việc, bảng kiểm | Google Sheets hoặc Excel | phần mềm quản lý công việc và chi phí có luồng duyệt |
| Quy trình chuẩn, sổ tay văn hoá, bảng điều hành tuần | Google Docs | công cụ viết tài liệu nội bộ |
| Thu đề nghị chi và báo cáo sự cố từ nhân viên | Google Forms | biểu mẫu nội bộ có phân quyền |
| Soạn bảng và câu nhắc | AI trò chuyện bản miễn phí (ChatGPT, Claude, Gemini) | bản trả phí cho tệp dài |

Không dùng công cụ chỉ chạy trên một thiết bị. Mỗi lần dùng AI mở cuộc trò chuyện mới và dán câu mở đầu.

## 6. Tiêu chí nghiệm thu

- Mọi khoản chi chờ duyệt có đúng một người duyệt hoặc nhãn "chờ báo giá"; tổng tiền theo người duyệt cộng lại bằng tổng các khoản (kiểm bằng máy tính, sai số 0 đồng).
- Quy trình chuẩn có 5 tới 8 bước và bảng kiểm không quá 8 dòng, mỗi dòng đúng hoặc sai chấm được từ một bằng chứng.
- Mọi việc giao có đúng một người nhận hoặc nhãn "chưa rõ" kèm câu hỏi; mọi hạn là ngày cụ thể.
- Bảng điều hành tuần chứa mọi điều chủ cần quyết; không câu nào nói AI đã gửi, đã duyệt hoặc đã quyết; không số điện thoại, số tài khoản hay lương nào xuất hiện.

## 7. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Đếm trùng khoản chi | một khoản xuất hiện hai dòng, tổng lớn hơn tổng thật | gộp tin cùng người, cùng nội dung, cùng số tiền; ghi số tin đã gộp |
| Tự đoán số tiền còn thiếu | khoản "chờ báo giá" bỗng có số, hoặc bộ phận thiếu số vẫn có "còn lại" | trả về nhãn "chưa có trong ghi chép" và thêm câu hỏi cho người giữ sổ |
| Quên luật ngoại lệ duyệt chi | khoản nhỏ làm bộ phận vượt hạn mức nhưng vẫn do trưởng bộ phận duyệt; người xin tự duyệt khoản của mình | áp luật ngoại lệ ở bước 3 "Dựng luồng duyệt chi và xếp từng khoản chờ duyệt", kiểm từng dòng hai điều này |
| Gán khoản chi vào sai bộ phận | khoản gửi đích danh một trưởng bộ phận nhưng bảng ghi bộ phận khác, người duyệt và số còn lại sai theo | áp thứ tự xác định bộ phận ở bước 3 "Dựng luồng duyệt chi và xếp từng khoản chờ duyệt" |
| Chọn bên khi hai lời mâu thuẫn mà không báo | bảng chỉ có một con số, không ghi lời kia | ghi cả hai lời kèm ngày vào bảng mâu thuẫn, tạm theo luật bước 1 "Gom ghi chép, che dữ liệu nhạy cảm, lập bản đồ vận hành" |
| Tự chọn người nhận việc | phiếu có tên người mà lời giao không nêu tên | đổi thành "chưa rõ" và soạn câu hỏi cho chủ |
| Đưa điều chủ chưa chốt vào quy tắc | sổ tay hay quy trình có mức phạt, thời hạn, bồi thường mà chủ chưa nói | gỡ ra, ghi "đề xuất (chờ chủ duyệt)" và đưa vào bảng điều hành tuần |
| Lộ dữ liệu nhạy cảm | còn số điện thoại, số tài khoản hay lương trong tệp đưa AI hoặc trong kết quả | che lại theo bước 1, tìm lại các dãy 9 chữ số trước khi đưa AI |

## 8. Luật an toàn

- Không đưa mật khẩu, mã xác thực, số tài khoản, giấy tờ tuỳ thân, lương của từng người, số điện thoại hay địa chỉ cá nhân vào AI; che trước theo bước 1 "Gom ghi chép, che dữ liệu nhạy cảm, lập bản đồ vận hành".
- Việc liên quan tới người khác (gửi tin, gọi, hẹn, duyệt chi, chuyển tiền, ký, trả lời khách hay đối tác) thì AI chỉ soạn; chủ doanh nghiệp hoặc người được giao tự làm.
- AI không tự quyết thay chủ những việc tốn tiền hay cam kết: duyệt chi, bồi thường, phạt, thưởng, đổi mức chiết khấu, thay đổi quyền lợi đối tác.
- Bản gốc ghi chép chứa dữ liệu chưa che chỉ giữ ở máy của chủ; xoá tệp `raw-<ngày>.md` sau 7 ngày.
