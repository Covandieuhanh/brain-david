---
description: "Quy trình chung năng lực Bộ não cho AI: chủ doanh nghiệp dựng hồ sơ công ty bằng năm tệp chữ để bất kỳ AI nào đọc là hiểu công ty và làm việc đúng cách; bảy bước, mẫu điền, câu lệnh, bài kiểm bằng AI mới, công cụ miễn phí trước."
---

# Hồ sơ công ty cho AI: quy trình chung

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, nhân viên được giao, hoặc một AI được giao giúp chủ doanh nghiệp.

## 1. Lời hứa

Sau khoảng 2 giờ, doanh nghiệp có một **hồ sơ công ty cho AI** gồm năm tệp chữ. Mở một AI mới hoàn toàn, đưa năm tệp này vào, AI:
- trả lời đúng **ít nhất 9 trên 10 câu hỏi** về công ty (câu hỏi do chủ doanh nghiệp viết trước, đáp án giữ riêng);
- làm được **một việc mẫu** (ví dụ soạn câu trả lời cho khách hỏi giá) mà chủ doanh nghiệp dùng được sau khi sửa **nhiều nhất một chỗ**.

## 2. Khi nào dùng

- Mỗi lần dùng AI lại phải giải thích công ty mình bán gì, cho ai, giá bao nhiêu.
- AI trả lời chung chung, sai giá, sai chính sách, hoặc không giống cách công ty nói chuyện.
- Muốn nhân viên dùng AI mà vẫn trả lời khách đúng một chuẩn.

## 3. Đầu vào

- **Người:** chủ doanh nghiệp (hoặc người nắm rõ công ty nhất), khoảng 2 giờ, có thể chia hai buổi.
- **Tài liệu có sẵn (có gì dùng nấy):** bảng giá, danh mục sản phẩm, vài tin nhắn đã trả lời khách mà chủ thấy ưng, quy định nội bộ, trang giới thiệu.
- **Công cụ:** một AI trò chuyện bản miễn phí (ChatGPT, Gemini, Claude hoặc AI tương tự) và một AI khác để kiểm; một nơi lưu tệp (thư mục trên máy, Google Drive).

## 4. Năm tệp của hồ sơ

Một thư mục phẳng tên `company-profile`, không có thư mục con, vì nhiều công cụ AI không đọc thư mục con. Tên tệp tiếng Anh, chữ thường, gạch nối, để công cụ nào cũng đọc được.

| Tệp | Chứa | AI dùng để |
|---|---|---|
| `00-read-first.md` | tệp cửa vào: công ty một dòng, bảng các tệp, luật AI phải theo | biết đọc gì trước, làm gì và không được làm gì |
| `01-company.md` | công ty là ai, sản phẩm và dịch vụ, khách hàng, giá, chính sách | trả lời đúng sự thật |
| `02-voice.md` | cách nói chuyện, xưng hô, câu nên dùng và câu không dùng, ba câu trả lời mẫu thật | viết giống công ty |
| `03-processes.md` | các việc lặp lại, mỗi việc vài bước, ai quyết | làm đúng cách làm của công ty |
| `04-status.md` | việc đang làm, quyết định gần đây, chương trình đang chạy | không dùng thông tin cũ |

Bài kiểm để ở tệp `test-answers.md` **ngoài** thư mục `company-profile`. Khi kiểm, chỉ đưa cho AI được kiểm 10 câu hỏi và đề bài việc mẫu; đáp án và tiêu chí chấm chỉ người chấm giữ.

## 5. Bảy bước

### Bước 1. Viết bài kiểm trước
- **Làm gì:** chủ doanh nghiệp viết 10 câu hỏi mà một nhân viên mới phải trả lời đúng, kèm đáp án ngắn, vào `test-answers.md`; chọn một việc mẫu muốn AI làm (ví dụ: "khách nhắn: bên em có giao tận nơi không, giá sao?") và ghi các **yêu cầu bắt buộc** của câu trả lời việc mẫu (ví dụ: đúng giá, đúng phí giao, đúng xưng hô, có bước tiếp theo). Mỗi yêu cầu bắt buộc sai hoặc thiếu tính là một chỗ phải sửa.
- **Vì sao:** biết trước thế nào là đạt thì mới biết hồ sơ đủ hay thiếu. Câu hỏi viết sau khi có hồ sơ thường dễ quá.
- **Mẫu câu hỏi:** công ty bán gì; sản phẩm bán chạy nhất giá bao nhiêu; khách chính là ai; giờ mở cửa; chính sách đổi trả; giảm giá tối đa được bao nhiêu và ai quyết; xưng hô với khách thế nào; khi khách phàn nàn thì làm gì đầu tiên; chương trình đang chạy là gì; điều công ty không bao giờ hứa với khách.
- **Hoàn thành khi:** `test-answers.md` có 10 câu và đáp án, cộng một việc mẫu.

### Bước 2. Tạo thư mục và năm tệp từ mẫu
- **Làm gì:** tạo thư mục `company-profile`, tạo năm tệp, chép phần mẫu ở mục 6 "Mẫu năm tệp" vào từng tệp.
- **Vì sao:** chia theo loại thông tin giúp sửa đúng một chỗ và AI tìm đúng chỗ.
- **Hoàn thành khi:** thư mục có đủ năm tệp, mỗi tệp có tiêu đề và các mục trống.

### Bước 3. Cho AI phỏng vấn để điền
- **Làm gì:** mở cuộc trò chuyện mới, tải năm tệp mẫu và tài liệu có sẵn lên (hoặc dán nội dung), dán **câu lệnh 1** ở mục 7 "Câu lệnh", trả lời từng câu AI hỏi.
- **Vì sao:** chủ doanh nghiệp nói thì nhanh hơn tự viết; AI lo phần sắp xếp vào đúng tệp.
- **Dừng hỏi khi:** chủ doanh nghiệp xác nhận đã trả lời hết phần mình biết, hoặc người giao việc cho dùng ghi chép có sẵn thay cho phỏng vấn; khi đó ghi "chưa có" ở mọi mục còn thiếu rồi trả về đủ năm tệp.
- **Hoàn thành khi:** AI trả về nội dung đầy đủ của năm tệp; chỗ chưa có thông tin ghi "chưa có" đúng trường đó, không bỏ trống, không bịa.

### Bước 4. Chủ doanh nghiệp duyệt từng tệp
- **Làm gì:** đọc từng tệp, sửa chỗ sai, xoá chỗ AI tự thêm mà công ty không làm, bổ sung chỗ "chưa có" nếu biết; dò lại theo **danh sách kiểm an toàn** ở mục 9 "Tiêu chí nghiệm thu và luật an toàn". AI có thể tự dò trước và ghi đã loại nhóm dữ liệu nào, nhưng bước này chỉ hoàn thành khi chủ doanh nghiệp đã duyệt.
- **Vì sao:** sự thật về công ty do chủ chốt; AI chỉ sắp xếp. Một con số sai trong hồ sơ sẽ bị lặp lại trong mọi câu trả lời.
- **Hoàn thành khi:** chủ đã đọc hết năm tệp; giá, chính sách và giờ mở cửa khớp tài liệu thật; không còn dữ liệu trong danh sách cấm.

### Bước 5. Nạp hồ sơ vào AI dùng hằng ngày
- **Làm gì (miễn phí):** mỗi lần cần, mở cuộc trò chuyện mới, tải năm tệp lên (hoặc dán nội dung), câu đầu tiên là "Đọc hồ sơ công ty trong các tệp này, bắt đầu từ 00-read-first.md, rồi làm việc theo hồ sơ."
- **Làm gì (lưu lâu, nếu công cụ có):** tạo một không gian có hướng dẫn cố định và tệp kiến thức: Projects của Claude, GPT tuỳ chỉnh của ChatGPT, Gem của Gemini, hoặc sổ của NotebookLM; tải năm tệp vào, dán nội dung `00-read-first.md` vào ô hướng dẫn.
- **Hoàn thành khi:** hỏi AI "trong hồ sơ có những tệp nào, mỗi tệp chứa gì" thì AI kể đúng năm tệp.

### Bước 6. Kiểm bằng một AI mới
- **Làm gì:** mở một AI **khác** hoặc một cuộc trò chuyện mới chưa từng biết công ty, tải năm tệp, dán **câu lệnh 2**; chấm câu trả lời bằng `test-answers.md`; cho AI làm việc mẫu.
- **Vì sao:** AI đã trò chuyện lâu với chủ doanh nghiệp nhớ những điều không có trong hồ sơ, nên kiểm bằng nó thì đạt giả.
- **Hoàn thành khi:** có bảng chấm 10 câu (đúng, sai, câu trả lời của AI) và câu trả lời việc mẫu.

### Bước 7. Sửa đúng tệp gây sai, rồi giữ hồ sơ luôn mới
- **Làm gì:** câu nào sai thì tìm tệp thiếu hoặc viết mơ hồ, sửa tệp đó (dùng **câu lệnh 3** nếu cần), không sửa câu hỏi cho dễ; kiểm lại tới khi đạt lời hứa. Về sau, mỗi lần phải sửa AI cùng một lỗi, sửa tệp gây lỗi và thêm một câu kiểm; giá hay chính sách đổi thì sửa `01-company.md` cùng ngày; cuối mỗi tuần cập nhật `04-status.md`.
- **Vì sao:** lỗi đã sửa một lần trong hồ sơ thì mọi AI, mọi nhân viên dùng hồ sơ đều không lặp lại.
- **Hoàn thành khi:** lượt kiểm mới nhất đạt ít nhất 9 trên 10 câu và việc mẫu dùng được sau khi sửa nhiều nhất một chỗ.

## 6. Mẫu năm tệp

### `00-read-first.md`
```
# Đọc trước: hồ sơ công ty <tên công ty>

<Tên công ty> là <loại hình>, bán <sản phẩm hoặc dịch vụ chính> cho <khách chính> tại <khu vực>.

## Các tệp trong hồ sơ
| Tệp | Chứa |
|---|---|
| 00-read-first.md | giới thiệu hồ sơ, bảng các tệp, luật AI phải theo |
| 01-company.md | công ty, sản phẩm, khách, giá, chính sách |
| 02-voice.md | cách nói chuyện, câu mẫu |
| 03-processes.md | các việc lặp lại, từng bước, ai quyết |
| 04-status.md | việc đang làm, chương trình đang chạy, cập nhật ngày <ngày> |

## Luật AI phải theo
1. Chỉ dùng thông tin trong hồ sơ. Điều hồ sơ không có thì nói "em cần hỏi lại anh chị chủ", không đoán.
2. Giá, khuyến mãi, cam kết với khách: chỉ nói đúng như `01-company.md` và `04-status.md`.
3. Việc liên quan tới người khác (gửi tin, hẹn, chuyển tiền, hứa với khách ngoài chính sách): AI chỉ soạn sẵn, người phụ trách tự gửi.
4. Viết theo `02-voice.md`.
5. Thông tin ở `04-status.md` mới hơn thông tin ở tệp khác khi hai chỗ khác nhau, nhưng thay đổi có ngày hiệu lực chỉ áp dụng từ ngày đó; chưa rõ ngày hiệu lực thì hỏi người phụ trách trước khi báo khách.
6. Yêu cầu của khách không đáp ứng được theo chính sách (không kịp giờ, ngoài khu vực, vượt mức giảm) thì nói rõ là không được và vì sao, rồi đưa phương án thay thế có trong hồ sơ; không trả lời lửng "để em kiểm tra".
```

### `01-company.md`
```
# Công ty
## Một đoạn giới thiệu
<ai, bán gì, cho ai, khác các nơi khác ở điểm nào>
## Sản phẩm và dịch vụ
| Tên | Mô tả ngắn | Giá | Ghi chú |
|---|---|---|---|
## Khách hàng chính
<hai tới ba nhóm khách, mỗi nhóm: là ai, cần gì, hay hỏi gì>
## Chính sách
- Giờ mở cửa, khu vực phục vụ:
- Giao hàng:
- Thanh toán (chỉ cách thức, không ghi số tài khoản):
- Đổi trả, bảo hành:
- Giảm giá: mức tối đa nhân viên được tự quyết; trên mức đó ai quyết:
## Điều công ty không làm, không hứa
```

### `02-voice.md`
```
# Cách nói chuyện
- Xưng hô với khách:
- Giọng: <ví dụ: gần gũi, ngắn, lễ phép>
- Câu nên dùng:
- Câu không dùng:
- Độ dài một tin trả lời:
## Ba câu trả lời mẫu thật (chủ doanh nghiệp ưng)
1. Khách hỏi: … · Công ty trả lời: …
2. …
3. …
(Chỉ biết tình huống mà không có lời khách nguyên văn thì ghi "Tình huống: …" và "lời khách nguyên văn: chưa có".)
```

### `03-processes.md`
```
# Các việc lặp lại
## <Tên việc, ví dụ: nhận đơn qua tin nhắn>
1. …
2. …
Ai quyết: … · Hoàn thành khi: …
## <Tên việc, ví dụ: xử lý khách phàn nàn>
…
```

### `04-status.md`
```
# Trạng thái (cập nhật ngày <ngày>)
## Chương trình đang chạy
<tên, nội dung, từ ngày, đến ngày>
## Quyết định gần đây
<quyết định, áp dụng từ ngày>
## Việc đang làm chưa xong
## Thông tin sắp đổi
```

## 7. Câu lệnh

**Câu lệnh 1, phỏng vấn để điền hồ sơ:**
```
Bạn là trợ lý dựng hồ sơ công ty cho AI. Tôi đã tải năm tệp mẫu (00-read-first.md, 01-company.md, 02-voice.md, 03-processes.md, 04-status.md) và tài liệu có sẵn của công ty.
1. Đọc tài liệu có sẵn, điền trước những gì đã có vào đúng tệp.
2. Hỏi tôi phần còn thiếu, mỗi lượt tối đa 3 câu, theo thứ tự: công ty và sản phẩm, giá và chính sách, khách hàng, cách nói chuyện (xin tôi ba câu trả lời khách thật mà tôi ưng), các việc lặp lại, trạng thái hiện tại.
3. Không tự nghĩ ra sự thật. Điều tôi chưa trả lời thì ghi "chưa có".
4. Không ghi bất kỳ dữ liệu nào trong danh sách sau dù tôi có nhắc tới: mật khẩu, mã xác thực, số tài khoản ngân hàng, số thẻ, giấy tờ tuỳ thân, lương từng người, số điện thoại và địa chỉ cá nhân, hợp đồng bảo mật, và số liệu tôi nói chỉ dành cho một nhóm người (ví dụ giá vốn, doanh thu, chi phí).
5. Dừng hỏi khi tôi nói đã trả lời hết phần tôi biết; mục còn thiếu ghi "chưa có". Khi đó, trả về nội dung hoàn chỉnh của từng tệp trong khối chữ riêng, có tên tệp ở đầu.
```

**Câu lệnh 2, kiểm bằng AI mới:**
```
Đọc hồ sơ công ty trong các tệp tôi tải lên, bắt đầu từ 00-read-first.md. Chỉ dùng thông tin trong hồ sơ. Với 10 câu hỏi, điều hồ sơ không có thì trả lời "hồ sơ không có"; với việc mẫu, xử lý thông tin thiếu theo luật trong 00-read-first.md.
Trả lời lần lượt 10 câu hỏi sau, mỗi câu tối đa 2 dòng:
<dán 10 câu hỏi, không dán đáp án>
Sau đó làm việc mẫu này đúng như nhân viên của công ty sẽ làm:
<dán việc mẫu>
```

**Câu lệnh 3, tìm tệp gây sai:**
```
Đây là câu hỏi, câu trả lời của AI và đáp án đúng: <dán>. Chỉ ra tệp nào trong hồ sơ thiếu hoặc viết mơ hồ khiến AI trả lời sai, và viết lại đúng đoạn cần sửa. Không sửa câu hỏi.
```

## 8. Công cụ

| Việc | Miễn phí | Lựa chọn thêm |
|---|---|---|
| Phỏng vấn, điền hồ sơ | ChatGPT, Gemini hoặc Claude bản miễn phí | bản trả phí cho tệp dài |
| Lưu hồ sơ | thư mục trên máy, Google Drive | GitHub (ghi lại mọi lần sửa) |
| Dùng hằng ngày | tải tệp lên cuộc trò chuyện mới; NotebookLM; Gem của Gemini | Projects của Claude, GPT tuỳ chỉnh |
| Kiểm bằng AI mới | một AI khác bản miễn phí | không cần |

## 9. Tiêu chí nghiệm thu và luật an toàn

**Tiêu chí nghiệm thu:**
- Thư mục `company-profile` có đủ năm tệp; `00-read-first.md` liệt kê đúng mọi tệp.
- AI mới đọc hồ sơ trả lời đúng ít nhất 9 trên 10 câu của `test-answers.md`.
- Việc mẫu dùng được sau khi chủ doanh nghiệp sửa nhiều nhất một chỗ.
- Hồ sơ không chứa dữ liệu trong danh sách kiểm an toàn.

**Danh sách kiểm an toàn (không đưa vào hồ sơ):** mật khẩu, mã xác thực, số tài khoản ngân hàng, số thẻ, giấy tờ tuỳ thân, lương từng người, số điện thoại và địa chỉ cá nhân của khách hay nhân viên, hợp đồng có điều khoản bảo mật, số liệu chủ doanh nghiệp chỉ dành cho một nhóm người (giá vốn, doanh thu, chi phí). Hồ sơ được tải lên dịch vụ AI bên ngoài, nên chỉ ghi điều công ty sẵn sàng nói với khách hoặc nhân viên mới.

## 10. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Dồn hết vào một tệp dài | AI bỏ sót chính sách nằm cuối tệp | tách đúng năm tệp, mỗi tệp một loại thông tin |
| Ghi điều mong muốn thay vì điều đang làm | AI hứa giao trong 2 giờ, thực tế giao trong ngày | chỉ ghi điều công ty đang làm được |
| Thiếu mức giảm giá tối đa | AI tự giảm giá cho khách | ghi mức tối đa và người quyết trên mức đó |
| Câu mẫu do AI viết thay vì câu thật | câu trả lời trơn tru nhưng không giống công ty | lấy ba câu trả lời khách thật chủ doanh nghiệp ưng |
| Kiểm bằng chính AI vừa phỏng vấn | đạt khi kiểm, sai khi dùng thật | kiểm bằng AI khác hoặc cuộc trò chuyện mới |
| Sửa câu hỏi cho dễ đạt | điểm cao nhưng AI vẫn sai khi làm việc | chỉ sửa hồ sơ, không sửa câu hỏi |
| Câu trả lời lửng khi khách đòi điều ngoài chính sách | AI nói "để em kiểm tra" dù hồ sơ đã đủ để trả lời là không được | luật 6 trong `00-read-first.md`: nói rõ không được, vì sao, và phương án thay thế |
| Quên cập nhật trạng thái | AI nói chương trình đã hết | cập nhật `04-status.md` cuối mỗi tuần |

## 11. Thêm phạm trù chi tiết (Tài chính, Thị trường, Con người)

Ba quy trình chi tiết ([Tài chính](details-finance.md), [Thị trường](details-market.md), [Con người](details-people.md)) giữ nguyên bảy bước ở trên và thêm một tệp `05-…` cho mỗi phạm trù. Luật chung cho cả ba:

- **Hồ sơ chung đã có:** chỉ làm thêm tệp chi tiết của phạm trù được chọn và sửa `00-read-first.md` (thêm một dòng cho mỗi tệp chi tiết). Không viết lại năm tệp chung.
- **Thiếu thông tin:** điền từ lời chủ hoặc ghi chép; trường nào chưa có thì ghi "chưa có". Không tự đoán số liệu, tỉ lệ hay người quyết.
- **Một thông tin, một nơi chính:** giá và điều khoản tiền nằm ở `05-finance.md`; tệp khác chỉ dẫn tới, không chép lại. Thay đổi trong `04-status.md` chỉ áp dụng từ ngày hiệu lực đã ghi; chưa rõ ngày hoặc các tệp mâu thuẫn thì hỏi người phụ trách trước khi báo khách.
- **Mỗi không gian AI một bộ tệp:** không gian trả lời khách gồm năm tệp chung, `05-finance.md` và `05-market.md`; không gian nội bộ cho nhân viên thêm `05-people.md`; không gian riêng của chủ thêm `internal-finance.md`. Bản `00-read-first.md` của mỗi không gian chỉ liệt kê tệp có trong không gian đó.
- **Chấm khi làm cả ba phạm trù:** bộ 10 câu gồm 3 câu mỗi phạm trù và 1 câu chung; câu bẫy tài chính chấm riêng; ba việc mẫu (báo giá, trả lời ba tin nhắn khách, trả lời năm câu của nhân viên mới) chạy và chấm riêng từng việc.
