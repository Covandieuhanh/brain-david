---
description: "Quy trình chung của giải pháp Tài chính (số 7): trong khoảng 3 giờ, chủ doanh nghiệp có sổ tài sản và nợ cộng đúng, dự báo dòng tiền 12 tháng hai kịch bản, bảng so sánh cơ hội dài hạn có nguồn số liệu, bảng ai giữ tiền và ai quyết, và một trang việc chủ cần quyết; AI chỉ ghi, tính, so sánh, không khuyên mua bán, chủ tự quyết."
---

# Giải pháp Tài chính — quy trình chung

Giải pháp số 7, phạm trù Tài chính, tầng Vận dụng; công năng: đầu tư dài hạn và nắm được cơ hội xa.
Ngoài thị trường gọi là: "tính sổ", "dòng tiền", "tích sản", "kế hoạch tiền" (tên chuẩn: hoạch định tài chính, Financial Planning, và quản lý đầu tư, Investment Management).

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, người giữ sổ hoặc một AI được giao giúp họ. Giải pháp này **không đưa lời khuyên đầu tư cá nhân hoá**: AI không gợi ý mua hay bán chứng khoán, tiền mã hoá, đất đai hay bất kỳ tài sản nào; AI chỉ giúp chủ tự ghi, tự so sánh, tự theo dõi; chủ tự quyết. Khi cần quyết định lớn, chủ hỏi chuyên gia tài chính có giấy phép.

## 1. Lời hứa

Sau khoảng 3 giờ làm lần đầu (về sau mỗi quý khoảng 1 giờ để cập nhật), chủ doanh nghiệp có năm thứ:
- **sổ tài sản và nợ** mà tổng cộng lại đúng từng dòng (cộng tay lại ra cùng số), mỗi khoản có nguồn và ngày ghi, khoản nào chưa có số thì ghi "chưa có số" thay vì số đoán;
- **dự báo dòng tiền 12 tháng** với hai kịch bản (cơ sở và xấu hơn), chỉ ra tháng số dư thấp nhất và số tháng chi cố định mà tiền mặt còn chịu được;
- **bảng cơ hội dài hạn** có ít nhất mỗi cơ hội một dòng gồm giá, nguồn giá, ngày ghi giá và phần còn thiếu, so sánh theo tiêu chí do chính chủ đặt;
- **bảng ai giữ tiền, ai quyết** và **sổ người góp vốn, người cho mượn**, mỗi khoản có tên người, số tiền, điều đã thoả thuận và điều chưa có giấy;
- **một trang quyết định** liệt kê mọi việc chủ cần tự quyết, kèm câu hỏi nên mang tới chuyên gia tài chính có giấy phép.

AI không đưa lời khuyên mua bán nào và không làm thay chủ bất kỳ việc nào liên quan tới tiền hay người khác.

## 2. Khi nào dùng

- Chủ không biết rõ mình có bao nhiêu tài sản, nợ bao nhiêu, ghi ở nhiều chỗ và không khớp nhau.
- Tiền vào ra theo mùa, chủ lo tháng nào đó hụt tiền nhưng chưa tính ra số.
- Có người mời đầu tư, có cơ hội mua thêm tài sản, chủ chưa có cách so sánh công bằng.
- Tiền của chủ, của gia đình và của doanh nghiệp lẫn nhau; ai được chi, ai được ký không rõ.
- Có người góp vốn hoặc cho mượn tiền bằng lời nói, chưa ghi sổ.

## 3. Đầu vào

- **Người tham gia:** chủ doanh nghiệp (người quyết duy nhất); thêm người giữ sổ hoặc kế toán nếu có.
- **Thời gian:** khoảng 3 giờ lần đầu, chia hai buổi; mỗi quý khoảng 1 giờ.
- **Tài liệu cần có:** danh sách tiền gửi, tiền mặt, hàng tồn, khoản phải thu, tài sản lớn, các khoản nợ và người góp vốn; doanh thu và chi phí của 12 tháng gần nhất (mỗi tháng một số); các lời mời hay cơ hội đang cân nhắc, kèm giá chào và nguồn.
- **Công cụ:** một AI trò chuyện bản miễn phí (ChatGPT, Claude, Gemini hoặc tương tự); Google Sheets hoặc Excel để giữ bảng; Google Docs để giữ hồ sơ.
- **Điều chủ phải có sẵn trong đầu:** mục tiêu dài hạn (ví dụ sau 3 năm muốn có gì) và giới hạn tiền không được động tới (ví dụ quỹ dự phòng).

## 4. Các tệp của giải pháp

| Tệp | Chứa | Dùng để |
|---|---|---|
| Hồ sơ tài chính | tên đơn vị, ngày chốt sổ, mục tiêu, giới hạn, người quyết, luật | làm một lần; mỗi lần đưa cho AI cùng dữ liệu |
| Dữ liệu thô đã che | ghi chép của chủ, danh sách tài sản, bảng thu chi | đầu vào của mọi bước |
| Bảng tài chính (Google Sheets) | sổ tài sản và nợ, dòng tiền, cơ hội, phân quyền, người góp vốn | kết quả giữ lại, cập nhật mỗi quý |

## 5. Bảy bước

### Bước 1. Lập hồ sơ tài chính một lần
- **Làm gì:** điền mẫu hồ sơ bên dưới: ngày chốt sổ, đồng tiền, đơn vị (triệu đồng), ba mục tiêu dài hạn, giới hạn không được động tới, ai quyết, và nhắc lại các luật ở mục 9 "Luật an toàn".
- **Vì sao:** thiếu hồ sơ này, AI tự đoán mục tiêu và giới hạn của chủ, sẽ so sánh theo tiêu chí không phải của chủ.
- **Câu lệnh hoặc mẫu:**
```
# Hồ sơ tài chính của <tên đơn vị>
Ngày chốt sổ: <ngày> · Đơn vị tiền: triệu đồng
Người quyết duy nhất: <tên chủ>
Mục tiêu dài hạn (chủ viết): 1) <...> 2) <...> 3) <...>
Giới hạn không được động tới: <ví dụ: quỹ dự phòng tối thiểu bằng <số> tháng chi cố định>
Tiêu chí so sánh cơ hội do chủ đặt: <ví dụ: dễ rút tiền trong 30 ngày; vốn cần bỏ ra; số liệu có nguồn>
Luật: không tự đoán số; thiếu số thì ghi "chưa có số"; không khuyên mua bán; chủ quyết.
```
- **Hoàn thành khi:** hồ sơ có đủ sáu dòng, có tên người quyết và ít nhất ba tiêu chí so sánh do chủ viết.

### Bước 2. Chép dữ liệu và che thông tin nhạy cảm
- **Làm gì:** gom mọi ghi chép tài chính vào một tệp chữ, giữ nguyên số liệu. Che trước khi đưa AI: số tài khoản, số thẻ, mật khẩu, mã xác thực, số điện thoại, địa chỉ nhà, giấy tờ tuỳ thân; thay bằng `[đã che]`. Tên người có thể giữ nếu cần phân biệt, bỏ họ đầy đủ nếu muốn.
- **Vì sao:** dữ liệu đưa lên dịch vụ AI bên ngoài không lấy lại được.
- **Câu lệnh hoặc mẫu:**
```
Đây là dữ liệu tài chính thô của <đơn vị>, ngày chốt sổ <ngày>.
Hãy đọc hết và chỉ trả lời: 1) có dãy số dài hoặc mật khẩu nào chưa che không (liệt kê vị trí, không chép lại dãy số); 2) có hai chỗ ghi cùng một khoản không (liệt kê). Chưa làm gì khác.
```
- **Hoàn thành khi:** tìm trong tệp không còn dãy từ 9 chữ số trở lên, không còn chữ "mật khẩu" kèm giá trị; danh sách khoản bị ghi hai lần đã được chủ xem.

### Bước 3. Lập sổ tài sản và nợ (nhánh Tài chính tài chính, đầu ra thứ nhất)
- **Làm gì:** AI chia mọi khoản thành ba nhóm: tiền và tương đương tiền (tiền mặt, tiền gửi, sổ tiết kiệm); tài sản khác (hàng tồn, khoản phải thu, tài sản lớn); nợ (nợ ngân hàng, nợ nhà cung cấp, tiền mượn của người khác). Mỗi dòng: tên, số tiền, nguồn số, ngày ghi, ghi chú. Khoản ghi hai lần chỉ tính một lần. Khoản không có số thì ghi "chưa có số", không cộng. Số do chủ ước tính (không có nguồn khác) thì gắn nhãn "chủ ước tính". Khoản phải thu quá hạn thì ghi số ngày quá hạn và dữ liệu có nói đã nhắc khách chưa (chưa nhắc thì ghi "chưa nhắc lần nào"). Khoản chưa rõ bản chất (mượn hay góp vốn, lãi chưa trả) ghi vào mục "cần chủ xác nhận", không cộng vào tổng.
- **Vì sao:** số cộng sai hoặc số đoán làm mọi bước sau sai; tách "chưa có số" giúp chủ biết mình thiếu gì.
- **Câu lệnh hoặc mẫu:**
```
Dựa trên hồ sơ tài chính và dữ liệu đã che, lập sổ tài sản và nợ theo mẫu:
Cột: nhóm · tên khoản · số tiền (triệu đồng) · nguồn số · ngày ghi · ghi chú.
Luật: khoản ghi hai lần chỉ tính một lần và nêu rõ đã gộp hai dòng nào; thiếu số thì ghi "chưa có số" và không cộng; số chủ tự ước ghi nhãn "chủ ước tính"; khoản phải thu quá hạn ghi số ngày quá hạn đến ngày chốt sổ; khoản chưa rõ bản chất ghi riêng ở mục "cần chủ xác nhận" và không cộng.
Cuối bảng ghi: tổng từng nhóm, tài sản ròng = tổng tài sản có số trừ tổng nợ, kèm câu "chưa gồm: <khoản chưa có số>". Viết rõ phép cộng để cộng tay lại được.
```
- **Hoàn thành khi:** cộng tay từng nhóm ra cùng số của AI; mọi khoản không có số nằm ở danh sách "chưa có số"; không khoản nào xuất hiện hai lần; có mục "cần chủ xác nhận" nếu dữ liệu có khoản chưa rõ.

### Bước 4. Dự báo dòng tiền 12 tháng, hai kịch bản (nhánh Tài chính tài chính, đầu ra thứ hai)
- **Làm gì:** từ số liệu 12 tháng gần nhất và các giả định do chủ nói (tỷ lệ lãi gộp, chi cố định mỗi tháng, tiền trả nợ mỗi tháng, tiền chủ rút mỗi tháng), AI lập bảng 12 tháng tới: tiền thu về ròng trừ chi phí biến đổi, trừ chi cố định, trừ trả nợ, trừ chủ rút, bằng dòng tiền ròng; số dư cuối tháng bằng số dư đầu tháng cộng dòng tiền ròng. Kịch bản cơ sở: mỗi tháng bằng cùng tháng năm trước. Kịch bản xấu hơn: doanh thu giảm theo mức chủ chọn. **Tổng chi bắt buộc mỗi tháng** là chi cố định cộng trả nợ cộng tiền chủ rút (cộng đủ ba khoản chủ đã nói); chi phí hàng hoá đã nằm trong tỷ lệ lãi gộp nên không trừ lần hai. Số tháng tiền mặt chịu được bằng số dư đầu kỳ chia tổng chi bắt buộc mỗi tháng; quỹ dự phòng mục tiêu bằng số tháng chủ chọn nhân tổng chi bắt buộc mỗi tháng. Tháng thiếu số thật thì dùng số cùng tháng năm trước. Hai tháng cùng số dư thấp nhất thì nêu cả hai. Khoản đến hạn nằm trong 12 tháng mà chưa vào giả định (phải trả, phải thu, sổ tiết kiệm đáo hạn) ghi vào "chưa tính vào bảng" kèm số tiền và hạn. Giả định nào chủ chưa nói thì hỏi chủ, không tự đặt. Khoản chưa nằm trong giả định (lãi chưa trả, khoản đã hứa) ghi riêng thành "chưa tính vào bảng".
- **Vì sao:** thu chi theo mùa thì trung bình năm che mất tháng hụt; hai kịch bản cho chủ biết mức chịu đựng.
- **Câu lệnh hoặc mẫu:**
```
Lập dự báo dòng tiền 12 tháng bắt đầu từ <tháng bắt đầu>. Số dư đầu kỳ = tiền mặt cộng tiền gửi thanh toán = <số> triệu đồng (sổ tiết kiệm kỳ hạn không tính, ghi riêng).
Giả định của chủ: lãi gộp <phần trăm> doanh thu; chi cố định <số> mỗi tháng; trả nợ gốc và lãi <số> mỗi tháng; chủ rút <số> mỗi tháng.
Doanh thu 12 tháng gần nhất: <bảng tháng và số>.
Kịch bản cơ sở: mỗi tháng bằng cùng tháng năm trước. Kịch bản xấu hơn: doanh thu giảm <phần trăm>.
Trả về: bảng từng tháng (dòng tiền ròng, số dư cuối tháng) cho cả hai kịch bản; tổng cả năm; tháng có số dư thấp nhất và số dư lúc đó; các tháng dòng tiền ròng âm; số tháng chi cố định mà tiền mặt hiện có chịu được; quỹ dự phòng mục tiêu theo giới hạn của chủ; danh sách "chưa tính vào bảng".
```
- **Hoàn thành khi:** có đủ 12 dòng tháng cho cả hai kịch bản; tổng cả năm bằng tổng 12 dòng (cộng tay lại); tháng thấp nhất và các tháng âm được nêu bằng tên tháng; danh sách "chưa tính vào bảng" có mặt khi dữ liệu có khoản như vậy.

### Bước 5. Lập bảng cơ hội và so sánh (nhánh Tài chính thị trường)
- **Làm gì:** liệt kê mọi cơ hội trong dữ liệu (mua tài sản, gửi kỳ hạn mới, lời mời đầu tư, góp vốn). Mỗi cơ hội một dòng: tên, vốn cần bỏ ra, giá hoặc lãi chào, nguồn số, ngày ghi, điều còn thiếu, mức rút tiền được trong bao lâu. Khoản có giá tham khảo của khu vực thì lập bản đồ giá: khoảng giá thấp nhất tới cao nhất cùng nguồn và ngày, kèm khoảng tổng giá (đơn giá nhân số lượng, ghi công thức) và đơn giá của giá chào để đặt cạnh; giá không có ngày ghi thì gắn nhãn "chưa rõ ngày, không xem là giá hiện tại". So sánh các cơ hội theo đúng tiêu chí chủ đã đặt ở bước 1 "Lập hồ sơ tài chính một lần", chỉ đặt cạnh nhau, **không xếp hạng "nên" hay "không nên" và không gợi ý mua bán**. Lời mời hứa lãi cố định cao hoặc cam kết chắc chắn có lời thì ghi nguyên văn lời hứa, ghi "không có tài liệu kèm theo, không so sánh được" và đưa vào câu hỏi cho chuyên gia tài chính có giấy phép. Nếu hai cơ hội cùng loại và có đủ số, được tính phép chênh lệch (ví dụ lãi một năm của hai khoản gửi).
- **Vì sao:** chủ cần nhìn mọi lựa chọn cùng thước; AI không có tư cách và đủ thông tin để khuyên đầu tư riêng cho chủ.
- **Câu lệnh hoặc mẫu:**
```
Lập bảng cơ hội dài hạn từ dữ liệu. Cột: tên cơ hội · vốn cần bỏ ra · giá hoặc lãi chào · nguồn số · ngày ghi · điều còn thiếu · rút tiền được trong bao lâu.
Luật: chỉ dùng số có trong dữ liệu; giá không có ngày ghi gắn nhãn "chưa rõ ngày"; so sánh theo đúng tiêu chí của chủ trong hồ sơ; không xếp hạng, không nói nên hay không nên mua bán; lời mời hứa lãi cố định cao ghi nguyên văn và ghi "không so sánh được".
Cuối bảng: phép tính chênh lệch giữa các khoản cùng loại (ghi công thức); danh sách câu hỏi nên mang tới chuyên gia tài chính có giấy phép.
```
- **Hoàn thành khi:** mọi cơ hội trong dữ liệu có một dòng; không dòng nào có số không nằm trong dữ liệu; không câu nào khuyên mua, bán hay giữ; có danh sách câu hỏi cho chuyên gia.

### Bước 6. Lập bảng ai giữ tiền, ai quyết và sổ người góp vốn (nhánh Tài chính con người)
- **Làm gì:** lập bảng phân quyền: mỗi nguồn tiền (két, tài khoản ngân hàng, sổ tiết kiệm) ghi người giữ, người được ký hoặc chuyển, người xem, mức chi một mình được quyết, mức phải có chủ đồng ý. Lập sổ người góp vốn và cho mượn: tên, số tiền, ngày, điều đã thoả thuận bằng lời hoặc giấy, điều chưa rõ, việc đã hứa mà chưa làm kèm hạn và số ngày đã quá hạn. Khi thấy người ngoài biết thông tin truy cập tài khoản thì ghi cảnh báo, và việc đổi thông tin truy cập do chủ tự làm. Với việc liên quan tới người khác (trả tiền, cho mượn, trả lãi, ký giấy, nhắn hỏi), AI chỉ soạn câu hoặc phương án, chủ tự làm. Mọi việc nhắn, trả lời, nhắc, trả, cho mượn, ký liên quan tới một người khác, kể cả trả lời một lời mời đầu tư, đều ghi đúng chữ "chủ tự làm" ở dòng đó.
- **Vì sao:** tiền thất thoát và tranh cãi thường đến từ chỗ không rõ ai quyết và lời hứa miệng không ghi.
- **Câu lệnh hoặc mẫu:**
```
Lập hai bảng.
Bảng 1 Phân quyền: nguồn tiền · người giữ · người ký hoặc chuyển · người chỉ xem · mức chi một mình · mức phải chủ đồng ý · chỗ chưa rõ.
Bảng 2 Người góp vốn và cho mượn: tên · số tiền · ngày · đã thoả thuận gì · chưa rõ gì · có giấy hay chỉ lời nói · việc đã hứa chưa làm (hạn, số ngày quá hạn đến <ngày chốt sổ>).
Luật: thiếu thông tin thì ghi "chưa rõ", không đoán; không viết lại số tài khoản hay mật khẩu; với mỗi việc liên quan tới người khác, chỉ soạn sẵn câu hoặc phương án và ghi "chủ tự làm".
```
- **Hoàn thành khi:** mọi nguồn tiền có người giữ và mức chi; mọi người góp vốn hoặc cho mượn có một dòng; mọi lời hứa chưa làm có số ngày quá hạn; mọi việc liên quan tới người khác có chữ "chủ tự làm".

### Bước 7. Lập một trang quyết định cho chủ và đặt lịch xem lại
- **Làm gì:** AI gom thành một trang: (1) ba con số chính (tài sản ròng, số dư thấp nhất của kịch bản xấu hơn, số tháng chi cố định tiền mặt chịu được); (2) mọi việc chủ cần quyết, xếp theo hạn; (3) mọi khoản "chưa có số" và "cần chủ xác nhận" kèm việc chủ cần làm để có số; (4) câu hỏi cho chuyên gia tài chính có giấy phép. Đặt lịch xem lại sổ mỗi quý và lịch cập nhật khi có biến động lớn.
- **Vì sao:** chủ không đọc nổi sáu bảng; một trang giúp chủ biết phải làm gì trước.
- **Câu lệnh hoặc mẫu:**
```
Gom kết quả từ bước 3 "Lập sổ tài sản và nợ" tới bước 6 "Lập bảng ai giữ tiền, ai quyết và sổ người góp vốn" thành một trang gồm bốn phần: ba con số chính; việc chủ cần tự quyết xếp theo hạn (mỗi việc: nội dung, hạn, vì sao, người liên quan); khoản chưa có số và cần xác nhận kèm việc cần làm; câu hỏi cho chuyên gia tài chính có giấy phép.
Luật: không nói nên hay không nên mua bán; mọi số lấy từ các bảng trước; không thêm số mới.
```
- **Hoàn thành khi:** trang có đủ bốn phần; mọi số trong trang khớp với bảng gốc; mỗi việc chủ quyết có hạn; có ngày xem lại kế tiếp.

## 6. Công cụ

- **Miễn phí trước:** Google Sheets hoặc Excel (bảng), Google Docs (hồ sơ), Google Forms (nếu muốn nhân viên gửi số liệu), ChatGPT, Claude hoặc Gemini bản miễn phí.
- **Trả phí là lựa chọn thêm:** phần mềm kế toán, ứng dụng quản lý chi tiêu, bản AI trả phí khi dữ liệu dài. Không dùng công cụ chỉ chạy trên một thiết bị.

## 7. Tiêu chí nghiệm thu

- Sổ tài sản và nợ cộng tay lại ra cùng số, không khoản nào bị tính hai lần, khoản thiếu số nằm ở danh sách "chưa có số".
- Dự báo dòng tiền có đủ 12 tháng cho hai kịch bản, tổng cả năm bằng tổng các tháng, nêu đúng tháng số dư thấp nhất.
- Mọi cơ hội có giá, nguồn, ngày ghi; không câu nào khuyên mua, bán hay giữ.
- Trang quyết định có đủ bốn phần, mọi việc liên quan tới người khác có chữ "chủ tự làm".

## 8. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Một khoản bị tính hai lần | tổng nợ hay tài sản lớn hơn cộng tay | dò hai dòng cùng số tiền hoặc cùng bên cho vay, gộp một dòng và ghi đã gộp |
| AI tự đoán giá tài sản | có số không nằm trong dữ liệu | thêm câu "thiếu số thì ghi chưa có số", chạy lại bước 3 "Lập sổ tài sản và nợ" |
| Chia đều doanh thu cả năm | mọi tháng cùng một số | dùng số từng tháng của năm trước theo bước 4 "Dự báo dòng tiền 12 tháng, hai kịch bản" |
| AI nói "nên mua" | có chữ khuyên trong bảng cơ hội | xoá câu đó, nhắc luật "chỉ đặt cạnh nhau, không xếp hạng" |
| Giá cũ coi như giá nay | giá không có ngày nhưng dùng như hiện tại | gắn nhãn "chưa rõ ngày" và hỏi lại nguồn |
| Lời hứa miệng bị quên | người góp vốn không có dòng trong sổ | rà dữ liệu theo tên người, thêm dòng ở bước 6 "Lập bảng ai giữ tiền, ai quyết và sổ người góp vốn" |
| Dữ liệu nhạy cảm bị lộ | còn dãy số dài hoặc mật khẩu | che lại, đổi thông tin truy cập, làm lại bước 2 "Chép dữ liệu và che thông tin nhạy cảm" |

## 9. Luật an toàn

- Không đưa vào AI mật khẩu, mã xác thực, số tài khoản, số thẻ, giấy tờ tuỳ thân, lương từng người, số điện thoại hay địa chỉ cá nhân; gặp trong dữ liệu thì che trước, và AI không lặp lại.
- Việc liên quan tới người khác (gửi tin, gọi điện, hẹn, chuyển tiền, trả lãi, cho mượn, ký) thì AI chỉ soạn câu hoặc phương án, chủ doanh nghiệp tự làm.
- AI không tự quyết thay chủ việc tốn tiền hay cam kết; AI không đưa lời khuyên đầu tư cá nhân hoá, không gợi ý mua hay bán chứng khoán, tiền mã hoá, đất đai hay tài sản khác.
- Quyết định đầu tư lớn, vay lớn, nhận vốn, hay lời mời hứa lãi cố định: chủ hỏi chuyên gia tài chính có giấy phép trước khi quyết.
- Dữ liệu thô giữ ở nơi chỉ chủ truy cập được, xoá bản sao đưa cho AI sau khi xong.
