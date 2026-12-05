---
description: "Quy trình chung năng lực Đóng gói kinh nghiệm thành sản phẩm: người giỏi nghề kể cách làm một việc cho AI phỏng vấn, AI rút thành quy trình từng bước có tiêu chí nghiệm thu, người lạ làm thử hai lượt để sửa câu chữ, rồi đóng thành sản phẩm dùng nội bộ hoặc bán ra có tên, lời hứa, giá và trang giới thiệu một trang; bảy bước, mẫu điền, câu lệnh, công cụ miễn phí trước."
---

# Đóng gói kinh nghiệm thành sản phẩm: quy trình chung

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo gọi là **người đóng gói**: chủ doanh nghiệp, một nhân viên được giao, hoặc một AI được giao giúp. Người có kinh nghiệm gọi là **người giỏi nghề**: chủ doanh nghiệp hoặc người làm việc đó lâu năm.

## 1. Lời hứa

Trong khoảng **3 giờ làm việc** của người giỏi nghề và người đóng gói (không tính thời gian người lạ làm chính việc đó), doanh nghiệp có:
- **một quy trình** viết từ kinh nghiệm trong đầu người giỏi nghề, mà một **người lạ** (chưa từng làm việc đó ở doanh nghiệp) làm theo và **đạt đủ mọi tiêu chí bắt buộc ngay ở lượt thử thứ hai**;
- **một trang giới thiệu sản phẩm một trang** có tên, lời hứa đo được (có con số và thời gian; chưa thử thì ghi nhãn "mục tiêu dự kiến, chưa thử"), đối tượng, một con số giá có căn cứ và phần khách nhận được (sản phẩm dùng nội bộ thì trang này là trang đầu của tài liệu đào tạo, giá thay bằng chi phí và thời gian tiết kiệm).

## 2. Khi nào dùng

- Chỉ một người làm được việc đó; người ấy nghỉ là việc dừng hoặc sai.
- Dạy nhân viên mới bằng cách "đứng xem rồi làm theo", mỗi người học ra một kiểu.
- Khách hay hỏi "anh chị dạy em làm được không", hoặc người giỏi nghề muốn có thêm thu nhập từ kinh nghiệm.
- Muốn mở thêm cửa hàng, thêm ca mà chất lượng vẫn giống nhau.

## 3. Đầu vào

- **Người:** một người giỏi nghề (khoảng 1 giờ 30 phút, chia được hai buổi), một người đóng gói (khoảng 1 giờ 30 phút), và **hai người lạ** để làm thử (mỗi lượt một người). Không có người thứ hai thì dùng lại người thứ nhất ở lượt hai: người đó đã biết quy trình sau lượt một nên lượt hai chỉ để dò câu chữ, chưa tính là nghiệm thu, và `trial-log.md` ghi "chờ người lạ thứ hai".
- **Tài liệu có sẵn (có gì dùng nấy):** bản chép lời hoặc ghi âm người giỏi nghề kể, ảnh sản phẩm đạt và sản phẩm lỗi, sổ ghi chép, công thức, ghi chép chung của doanh nghiệp (giá, chính sách, ai quyết gì).
- **Thứ tự mở tệp:** tệp ghi chép kết quả của các lượt thử trước (người lạ làm thử) chỉ được liệt kê, đọc hay mở khi tới bước 5; không đọc trước khi viết quy trình nháp, vì đọc trước thì lượt thử một không còn độc lập. Lỡ đọc trước thì ghi ngay vào `trial-log.md` và `process-notes.md` rằng lượt một không độc lập, và lượt hai phải do người lạ chưa đọc tệp đó làm.
- **Công cụ:** một AI trò chuyện bản miễn phí (ChatGPT, Gemini, Claude hoặc AI tương tự); tính năng ghi âm hoặc đọc chính tả của điện thoại; Google Docs để viết quy trình; Google Sheets nếu cần tính giá.

## 4. Đầu ra

| Tệp | Chứa | Dùng để |
|---|---|---|
| `process-<tên việc>.md` | quy trình từng bước, mỗi bước có tiêu chí "hoàn thành khi", phần an toàn, phần lỗi hay gặp | người lạ làm theo |
| `trial-log.md` | bảng chấm hai lượt thử: tiêu chí, đạt hay không đạt, chỗ người lạ làm sai, câu đã sửa | chứng minh quy trình dùng được |
| `product-page.md` | trang giới thiệu một trang | bán ra, hoặc làm trang đầu tài liệu đào tạo |
| `open-questions.md` | các điểm còn ghi "chưa có", ai phải trả lời | không để chỗ trống bị bịa |

## 5. Bảy bước

### Bước 1. Chọn một việc và viết tiêu chí đạt trước
- **Làm gì:** chọn **một** việc có đầu ra nhìn thấy được (một chiếc bánh, một báo giá, một buổi tư vấn). Ghi bằng mẫu 1 "Phiếu chọn việc" ở mục 6 "Mẫu điền": việc bắt đầu từ đâu, kết thúc ở đâu, ai dùng quy trình (nội bộ hay bán ra), và **năm tới tám tiêu chí bắt buộc** của đầu ra, mỗi tiêu chí kiểm được bằng mắt hoặc bằng số đo.
  - Yêu cầu có hai sản phẩm cho hai nhóm người khác nhau (ví dụ tài liệu cho nhân viên mới và buổi dạy cho khách) thì lập hai phiếu chọn việc, mỗi phiếu đi trọn bảy bước với hai lượt thử riêng. Phiếu thứ nhất là việc đã có người giỏi nghề kể. Phiếu thứ hai là chính buổi dạy: người đóng gói viết quy trình nháp của buổi dạy (các hoạt động, thời lượng, ai hướng dẫn, phần giữ riêng không dạy) từ lời người giỏi nghề, rồi thử như bước 5 và bước 6. Sản phẩm là buổi hướng dẫn thì buổi đó luôn có quy trình nháp riêng; không để trang giới thiệu trống vì "chưa có quy trình".
- **Vì sao:** biết trước thế nào là đạt thì mới biết lượt thử đạt hay không. Tiêu chí viết sau lượt thử thường bị nới cho dễ đạt.
- **Câu lệnh hoặc mẫu:** câu lệnh 1 ở mục 7 "Câu lệnh"; mẫu 1 "Phiếu chọn việc" ở mục 6 "Mẫu điền".
- **Hoàn thành khi:** mẫu 1 "Phiếu chọn việc" điền đủ; mỗi tiêu chí có cách kiểm ("đo bằng thước", "so với ảnh mẫu", "khách xác nhận bằng tin nhắn"), không có tiêu chí kiểu "đẹp", "chuyên nghiệp".

### Bước 2. Cho AI phỏng vấn người giỏi nghề
- **Làm gì:** người giỏi nghề kể lại một lần làm việc đó gần nhất, từ đầu tới cuối, bằng giọng nói (ghi âm rồi chép lời bằng tính năng đọc chính tả, hoặc nói thẳng với AI). Dán bản chép lời vào AI kèm câu lệnh 2. AI hỏi lại theo dòng thời gian, hỏi chỗ phải quyết định, mẹo nghề, lỗi từng gặp, dấu hiệu nhận ra làm đúng. Người giỏi nghề trả lời từng câu. Không có người giỏi nghề để hỏi trực tiếp thì dùng bản hỏi đáp có sẵn, ghi rõ là lời kể gián tiếp và đánh dấu "nháp chưa duyệt" ở đầu quy trình; "nháp chưa duyệt" là trạng thái hợp lệ.
- **Vì sao:** người giỏi nghề làm theo phản xạ nên khi kể sẽ bỏ sót bước "ai cũng biết". Câu hỏi theo dòng thời gian và câu hỏi "làm sao biết là đã được" kéo ra phần bị bỏ sót.
- **Dừng hỏi khi:** AI đã hỏi đủ năm nhóm câu trong câu lệnh 2, hoặc người giỏi nghề nói đã hết phần mình biết; phần chưa trả lời ghi vào `open-questions.md`.
- **Câu lệnh hoặc mẫu:** câu lệnh 2 ở mục 7 "Câu lệnh"; danh sách câu hỏi còn mở ghi thẳng vào `open-questions.md` theo dạng "câu hỏi · ai trả lời · hạn".
- **Hoàn thành khi:** có bản chép lời gốc và bản hỏi đáp; mọi câu AI hỏi đều có câu trả lời hoặc đã nằm trong `open-questions.md`; danh sách này luôn có câu về quy định an toàn, vệ sinh hoặc pháp lý bằng văn bản của doanh nghiệp (bước 4).

### Bước 3. AI rút thành quy trình nháp
- **Làm gì:** dán câu lệnh 3. AI viết quy trình theo mẫu 2 "Quy trình": các bước theo đúng thứ tự làm thật, mỗi bước có **làm gì**, **điểm then chốt** (chỗ làm sai là hỏng), **vì sao**, **hoàn thành khi**. Mẹo nghề đặt đúng bước dùng tới nó. Chỗ người giỏi nghề không nói thì ghi "chưa có, hỏi người giỏi nghề". Câu như "báo giá", "duyệt", "báo ai" chép đủ cả hai vế (ai làm trước, ai làm sau): đọc lại câu gốc trước khi chép. Sau khi viết, người đóng gói đối chiếu từng câu của bản chép lời với quy trình: gạch từng câu, câu nào chưa vào quy trình thì đưa vào hoặc ghi lý do bỏ.
- **Vì sao:** tách điểm then chốt và lý do giúp người lạ hiểu vì sao phải làm vậy, nên ít làm tắt. Đây là cách dạy việc của chương trình Training Within Industry: bước chính, điểm then chốt, lý do.
- **Câu lệnh hoặc mẫu:** câu lệnh 3 ở mục 7 "Câu lệnh"; mẫu 2 "Quy trình" ở mục 6 "Mẫu điền".
- **Hoàn thành khi:** quy trình nháp có từ 5 tới 12 bước; mỗi bước đủ bốn ý; mọi con số an toàn, số đo, thời gian đều có nguồn là lời người giỏi nghề hoặc ghi "chưa có"; mỗi câu người giỏi nghề kể đều có chỗ trong quy trình hoặc có lý do bỏ, kể cả việc sau bước cuối (giao hàng, dặn khách, bàn giao). Câu nằm ngoài phạm vi quy trình (ví dụ bánh hai tầng cần que đỡ) thì ghi một dòng trong mục "Dùng khi" nêu đúng điều người giỏi nghề đã dặn và "chưa thuộc quy trình này", không chỉ ghi "ngoài phạm vi".

### Bước 4. Người giỏi nghề duyệt và lấp chỗ trống
- **Làm gì:** người giỏi nghề đọc từng bước: sửa chỗ sai, xoá chỗ AI tự thêm mà mình không làm, trả lời `open-questions.md`. Dò lại theo **danh sách kiểm an toàn** ở mục 9 "Tiêu chí nghiệm thu và luật an toàn". Chỉ con số chưa có nguồn mới ghi "chưa có, cần đo hoặc tra quy định" kèm người chịu trách nhiệm kiểm (nhiệt độ, thời gian bảo quản, hoá chất, điện, dị ứng).
  - Lời dặn không có con số (ví dụ dặn khách cho bánh vào tủ mát nếu chưa ăn ngay) luôn giữ nguyên trong quy trình, ở mục "Dặn khách sau bàn giao".
  - Con số người giỏi nghề nói theo kinh nghiệm chưa có giấy tờ (ví dụ "đừng để quá 2 tiếng") thì giữ, ghi kèm nhãn "theo kinh nghiệm người giỏi nghề, cần xác nhận" và đưa vào `open-questions.md`; không xoá.
  - Điều người giỏi nghề gọi là "thói quen" về vệ sinh hay an toàn (rửa tay, găng tay, dụng cụ, điện, hoá chất) chưa phải quy định: đưa vào `open-questions.md`.
  - Mọi câu người giỏi nghề trả lời "để chủ quyết", "chưa đặt thành lệ", "chưa bao giờ làm" hoặc "không biết" (ví dụ có gửi bản phác cho khách duyệt không, có hỏi khách về dị ứng không) đều thành đúng một dòng câu hỏi mở trong `open-questions.md`, ghi tên người quyết và hạn; người đóng gói gạch từng câu trả lời loại này trong bản hỏi đáp, câu nào chưa có dòng thì thêm dòng.
  - `open-questions.md` luôn có câu: "Doanh nghiệp có quy định an toàn, vệ sinh hoặc pháp lý bằng văn bản nào liên quan tới việc này không, và là gì · chủ doanh nghiệp · hạn".
- **Vì sao:** cách làm là của người giỏi nghề; AI chỉ sắp xếp. Một con số an toàn do AI đoán có thể gây hại thật cho khách.
- **Câu lệnh hoặc mẫu:** dán cho AI: "Liệt kê mọi con số, nhiệt độ, thời gian trong quy trình này và chỉ ra con số nào không có trong bản chép lời hoặc phần hỏi đáp." Con số không có trong lời kể hay hỏi đáp thì xoá hoặc ghi "chưa có"; con số có trong lời người giỏi nghề nhưng chưa giấy tờ thì giữ kèm nhãn kinh nghiệm.
- **Hoàn thành khi:** người giỏi nghề xác nhận từng bước (không có người giỏi nghề thì quy trình mang trạng thái "nháp chưa duyệt, lời kể gián tiếp"); `open-questions.md` chỉ còn câu đã có người chịu trách nhiệm và hạn trả lời, có câu về quy định bằng văn bản của doanh nghiệp, và số dòng của tệp không ít hơn số câu "để chủ quyết", "chưa đặt thành lệ", "chưa bao giờ làm" và "không biết" đếm được trong bản hỏi đáp.

### Bước 5. Người lạ làm thử lượt một
- **Làm gì:** đưa cho người lạ **chỉ** quy trình (không đưa tiêu chí chấm, không có người giỏi nghề đứng nhắc). Người lạ làm thật. Việc dài hơn 2 giờ thì làm thật đoạn khó nhất và đi qua các đoạn còn lại trên giấy (người lạ nói ra mình sẽ làm gì ở từng bước). Người đóng gói đứng quan sát, ghi theo mẫu 3 "Nhật ký thử": bước nào người lạ dừng lại hỏi, làm khác quy trình, hay làm sai. Chấm đầu ra theo tiêu chí ở bước 1 "Chọn một việc và viết tiêu chí đạt trước". Có thể cho một AI mới đọc quy trình và đóng vai người lạ để dò câu mơ hồ trước, nhưng việc làm thủ công vẫn cần người thật. Người lạ dùng lại ở lượt hai chỉ để dò câu chữ, chưa tính là nghiệm thu.
- **Vì sao:** người viết quy trình không thấy chỗ mơ hồ vì trong đầu đã biết. Chỉ người chưa biết mới làm sai đúng chỗ đó.
- **Câu lệnh hoặc mẫu:** mẫu 3 "Nhật ký thử" ở mục 6 "Mẫu điền"; câu dặn người lạ: "Bạn chỉ làm theo tờ này. Chỗ nào không hiểu cứ làm theo cách bạn nghĩ và nói ra, sẽ không ai nhắc."
- **Hoàn thành khi:** `trial-log.md` có bảng chấm lượt một: từng tiêu chí đạt hay không, từng chỗ làm sai kèm bước và câu chữ gây hiểu sai.

### Bước 6. Sửa câu chữ rồi làm thử lượt hai
- **Làm gì:** với mỗi chỗ làm sai, dán câu lệnh 4 để tìm câu gây hiểu sai và viết lại; người giỏi nghề duyệt câu mới. **Chỉ sửa quy trình, không sửa tiêu chí** cho dễ đạt. Người lạ thứ hai làm thử lượt hai, chấm lại bằng cùng tiêu chí. Chưa có người lạ thứ hai thì lượt hai do người lạ thứ nhất làm lại chỉ để dò câu chữ; ghi "chờ người lạ thứ hai" và chưa tính là nghiệm thu.
- **Vì sao:** lỗi của người làm theo phần lớn là lỗi câu chữ của quy trình. Sửa câu một lần thì mọi người học sau không lặp lại lỗi đó.
- **Câu lệnh hoặc mẫu:** câu lệnh 4 ở mục 7 "Câu lệnh"; ghi kết quả vào mẫu 3 "Nhật ký thử".
- **Hoàn thành khi:** lượt hai do người lạ thứ hai làm đạt **đủ mọi tiêu chí bắt buộc**; `trial-log.md` ghi câu cũ, câu mới của từng chỗ đã sửa. Lượt hai chưa đạt thì lặp lại bước này và ghi rõ là lượt ba (lời hứa chưa đạt ở lần này).

### Bước 7. Đóng thành sản phẩm và viết trang giới thiệu
- **Làm gì:** chọn dạng sản phẩm theo bảng ở mẫu 4 "Trang giới thiệu", rồi dán câu lệnh 5 để AI viết `product-page.md` theo mẫu 4 "Trang giới thiệu". Bán ra thì chủ doanh nghiệp tự đăng trang và tự trả lời khách; AI chỉ soạn sẵn.
  - **Lời hứa luôn có con số và thời gian.** Đã có lượt thử hai của chính sản phẩm này thì lời hứa là kết quả lượt đó đã chứng minh. Chưa có lượt thử của chính sản phẩm này thì viết theo mẫu "Mục tiêu dự kiến (chưa thử): sau <thời gian>, người học <làm được điều cụ thể, đo bằng gì>", con số và thời gian lấy từ tiêu chí của quy trình và thời gian người giỏi nghề đã kể, đặt cạnh nhãn "chưa thử, chưa đăng"; có lượt thử thì thay bằng kết quả thật rồi mới bỏ nhãn. Không hứa thành nghề, không hứa phần giữ riêng.
  - **Giá luôn có một con số cụ thể** kèm ba căn cứ: **giá trị khách nhận** (tiền hoặc giờ khách tiết kiệm, rủi ro tránh được), **chi phí làm** (giờ công, nguyên liệu, nơi dạy), **giá tham khảo** (sản phẩm tương tự trên thị trường, ghi nguồn). Căn cứ nào thiếu thì dùng số có trong ghi chép của chủ (ví dụ giá sản phẩm doanh nghiệp đang bán, làm giá trị khách tiết kiệm), số chủ tự xem chưa có nguồn thì gắn nhãn "chưa lưu nguồn"; không ghi "chưa có" thay cho giá. Giá không thấp hơn điểm hoà vốn ở số khách tối thiểu chủ chấp nhận mở lớp (phép tính ở tệp nội bộ của chủ, mẫu ở phạm trù Tài chính); chủ chốt con số cuối. Chủ chưa nói số khách tối thiểu thì lấy một nửa số chỗ tối đa làm giả định, ghi rõ là giả định và hỏi chủ trong `open-questions.md`. Trên trang, dòng chi phí chỉ ghi "có trong tệp nội bộ của chủ", không ghi số. Sản phẩm dùng nội bộ thì thay giá bằng một con số chi phí hoặc thời gian tiết kiệm.
- **Vì sao:** quy trình là cách làm; sản phẩm là thứ người khác mua hoặc học được. Không có tên, lời hứa và giá thì quy trình nằm trong ngăn kéo.
- **Câu lệnh hoặc mẫu:** câu lệnh 5 ở mục 7 "Câu lệnh"; mẫu 4 "Trang giới thiệu" ở mục 6 "Mẫu điền".
- **Hoàn thành khi:** `product-page.md` đủ tám dòng của mẫu 4 "Trang giới thiệu"; lời hứa có con số và thời gian (chưa có lượt thử thì ghi "mục tiêu dự kiến, chưa thử" kèm nhãn chưa đăng); giá là một con số ghi đủ ba căn cứ, không thấp hơn điểm hoà vốn ở số khách tối thiểu; trang ghi tên người hướng dẫn; mỗi điều ở dòng 7 có đủ hai vế (điều không hứa và cách làm thật); trang không có dữ liệu trong danh sách kiểm an toàn.

## 6. Mẫu điền

### Mẫu 1. Phiếu chọn việc
```
Tên việc:
Bắt đầu khi: <ví dụ: nhận ảnh mẫu từ khách>   Kết thúc khi: <ví dụ: khách nhận bánh>
Người giỏi nghề:            Người dùng quy trình: <nhân viên mới | khách mua tài liệu | học viên>
Dạng sản phẩm dự kiến: <nội bộ | bán ra | cả hai>
Tiêu chí bắt buộc của đầu ra (5 tới 8 dòng):
| Số | Tiêu chí | Cách kiểm |
|---|---|---|
Thời gian một lần làm việc này:
```

### Mẫu 2. Quy trình (`process-<tên việc>.md`)
```
# Quy trình: <tên việc>
Người giỏi nghề duyệt ngày: <ngày, hoặc "nháp chưa duyệt, lời kể gián tiếp">   Phiên bản: <số>
## Dùng khi / Đầu vào (nguyên liệu, dụng cụ, thông tin cần có; câu người giỏi nghề dặn mà ngoài phạm vi thì ghi một dòng "chưa thuộc quy trình này" kèm đúng điều đã dặn)
## Các bước
### Bước <số>. <tên bước>
- Làm gì:
- Điểm then chốt: <chỗ làm sai là hỏng>
- Vì sao:
- Hoàn thành khi: <kiểm được bằng mắt hoặc số đo>
## An toàn (chỉ ghi điều người giỏi nghề nói hoặc quy định đã tra; con số chưa có nguồn thì ghi "chưa có"; con số theo kinh nghiệm thì kèm nhãn "theo kinh nghiệm người giỏi nghề, cần xác nhận")
## Việc vượt quyền (sự cố giữa chừng như làm hỏng, phải lùi giờ giao, khách phàn nàn hay đổi ý: báo người quản lý nào; người làm không tự nhắn khách)
## Dặn khách sau bàn giao (điều người nhận phải làm để giữ an toàn và chất lượng, người nào dặn; không để trống khi bản chép lời có câu dặn khách: chép câu đó, phần con số chưa xác nhận ghi nhãn)
## Lỗi hay gặp | Lỗi | Dấu hiệu | Cách sửa |
## Tiêu chí nghiệm thu đầu ra (chép từ phiếu chọn việc)
```

### Mẫu 3. Nhật ký thử (`trial-log.md`)
```
## Lượt <số> · Người làm thử: <vai, không ghi thông tin cá nhân> · Ngày:
| Tiêu chí | Đạt hay không đạt | Bằng chứng (ảnh, số đo) |
| Bước | Chỗ làm sai (dừng hỏi, làm khác, làm sai) | Câu gây hiểu sai | Câu đã sửa |
```

### Mẫu 4. Trang giới thiệu (`product-page.md`)

| Dạng | Hợp khi | Ví dụ |
|---|---|---|
| Tài liệu đào tạo nội bộ | việc làm hằng ngày, cần nhân viên làm giống nhau | sổ tay cho thợ mới |
| Tài liệu bán ra | khách tự làm được khi có hướng dẫn | tài liệu điện tử có ảnh từng bước |
| Khoá học ngắn hoặc buổi hướng dẫn | việc cần tay nghề, cần người sửa trực tiếp | buổi thực hành 3 giờ |

```
1. Tên sản phẩm:
2. Dành cho ai (một nhóm cụ thể, đang gặp vấn đề gì):
3. Lời hứa đo được, có con số và thời gian (kết quả, thời gian, cách kiểm; chưa thử thì ghi "mục tiêu dự kiến, chưa thử" và nhãn chưa đăng):
4. Khách nhận được những gì; ai hướng dẫn (ghi tên người giỏi nghề; người đã nói muốn được ghi tên thì ghi luôn, không hỏi lại):
5. Bằng chứng (kết quả lượt thử, ảnh, lời người làm thử nếu được đồng ý):
6. Giá: <một con số cụ thể> · Căn cứ: giá trị khách nhận … · chi phí làm: có trong tệp nội bộ của chủ (không ghi số) · giá tham khảo … (nguồn, hoặc "chưa lưu nguồn" nếu chủ tự xem)
7. Không dành cho ai, không hứa điều gì (mỗi điều không hứa viết cùng một câu với cách làm thật theo lời người giỏi nghề, dạng "không hứa <điều>; doanh nghiệp chỉ <cách làm thật>", ví dụ "không hứa sản phẩm không đường; doanh nghiệp chỉ giảm đường ở một thành phần khi khách đặt ít ngọt". Dòng chỉ có vế phủ định, thiếu vế cách làm thật, thì chưa đạt):
8. Cách đăng ký: <kênh của doanh nghiệp; chủ doanh nghiệp tự đăng và tự trả lời; không ghi số điện thoại, số tài khoản>
```

## 7. Câu lệnh (dán vào AI)

**Câu lệnh 1, viết tiêu chí:**
```
Tôi muốn viết quy trình cho việc: <tên việc>, bắt đầu khi <…>, kết thúc khi <…>. Hãy đề xuất 5 tới 8 tiêu chí bắt buộc của đầu ra, mỗi tiêu chí kiểm được bằng mắt hoặc số đo, kèm cách kiểm. Không dùng từ chung chung như "đẹp", "chuyên nghiệp". Tôi sẽ sửa lại cho đúng doanh nghiệp.
```

**Câu lệnh 2, phỏng vấn người giỏi nghề:**
```
Bạn là người phỏng vấn để viết quy trình. Dưới đây là lời người giỏi nghề kể cách làm <tên việc>: <dán bản chép lời>.
Hãy hỏi lại từng câu một, chờ tôi trả lời rồi mới hỏi câu tiếp, theo năm nhóm:
1. Dòng thời gian: trước bước đầu tiên đã chuẩn bị gì; giữa hai bước có việc gì bị bỏ qua khi kể.
2. Quyết định: chỗ nào phải chọn, chọn dựa vào dấu hiệu gì.
3. Dấu hiệu đạt: làm sao biết một bước đã được; nhìn, sờ, đo thấy gì.
4. Lỗi và mẹo: lỗi từng gặp, cách cứu; mẹo người mới không biết.
5. An toàn và người khác: thông số an toàn (nhiệt độ, thời gian, dị ứng, hoá chất, điện), quy định an toàn, vệ sinh hoặc pháp lý bằng văn bản của doanh nghiệp, và việc phải hỏi ai, báo ai.
Không tự trả lời thay tôi. Câu nào tôi nói "không biết", "để chủ quyết" hoặc "chưa đặt thành lệ" thì ghi mỗi câu thành một dòng trong danh sách câu hỏi còn mở, kèm tên người quyết.
```

**Câu lệnh 3, rút quy trình:**
```
Từ bản chép lời và phần hỏi đáp trên, viết quy trình theo mẫu sau: <dán mẫu 2 "Quy trình">. Giữ đúng thứ tự làm thật. Mỗi bước: làm gì, điểm then chốt, vì sao, hoàn thành khi. Đặt mẹo nghề vào đúng bước dùng tới. Chỉ dùng điều tôi đã nói: con số an toàn, số đo, thời gian nào tôi chưa nói thì ghi "chưa có, hỏi người giỏi nghề", tuyệt đối không tự điền từ hiểu biết chung; con số tôi nói theo kinh nghiệm thì giữ kèm nhãn "theo kinh nghiệm người giỏi nghề, cần xác nhận"; lời dặn không có con số thì giữ nguyên. Câu có hai vế (ai làm trước, ai làm sau) chép đủ hai vế. Có thêm mục "Việc vượt quyền" và mục "Dặn khách sau bàn giao", và đối chiếu từng câu của bản chép lời để không sót câu nào. Cuối cùng liệt kê riêng các điểm "chưa có".
```

**Câu lệnh 4, sửa câu gây hiểu sai:**
```
Đây là quy trình, và chỗ người làm thử đã làm sai: <bước, điều người làm thử đã làm, điều đúng ra phải làm>. Chỉ ra câu nào trong quy trình khiến người làm thử hiểu sai, và viết lại đúng câu đó cho người chưa từng làm việc này hiểu đúng ngay. Không sửa tiêu chí nghiệm thu.
```

**Câu lệnh 5, trang giới thiệu:**
```
Từ quy trình và nhật ký thử, viết trang giới thiệu một trang theo mẫu: <dán mẫu 4 "Trang giới thiệu">. Dạng sản phẩm: <…>. Đối tượng: <…>. Lời hứa có con số và thời gian: nêu điều lượt thử thứ hai đã đạt; chưa thử thì viết "mục tiêu dự kiến, chưa thử" kèm nhãn chưa đăng. Đề xuất một con số giá theo ba căn cứ tôi cung cấp: giá trị khách nhận <…>, chi phí làm <…>, giá tham khảo <…>; số tôi tự xem chưa có nguồn thì gắn nhãn "chưa lưu nguồn", không ghi "chưa có" thay cho giá; giá không thấp hơn điểm hoà vốn ở số khách tối thiểu <…> (chưa có thì lấy một nửa số chỗ tối đa, ghi rõ là giả định). Dòng chi phí chỉ ghi "có trong tệp nội bộ của chủ", không ghi số. Ghi tên người hướng dẫn nếu người giỏi nghề đã nói muốn được ghi tên. Không ghi số điện thoại, số tài khoản, địa chỉ cá nhân.
```

## 8. Công cụ

| Việc | Miễn phí | Lựa chọn thêm |
|---|---|---|
| Ghi lời kể | ghi âm của điện thoại, đọc chính tả của Google Docs | công cụ chép lời trả phí cho bản ghi dài |
| Phỏng vấn, rút quy trình | ChatGPT, Gemini hoặc Claude bản miễn phí | bản trả phí cho bản chép lời dài |
| Viết và lưu quy trình | Google Docs, Google Drive | không cần |
| Tính giá, doanh thu dự kiến | Google Sheets | không cần |
| Trang giới thiệu, kênh bán | bài ghim trên trang Facebook, nhóm Zalo, Google Docs chia sẻ liên kết | trang đích có biểu mẫu đăng ký |

## 9. Tiêu chí nghiệm thu và luật an toàn

**Tiêu chí nghiệm thu:**
- Quy trình có từ 5 tới 12 bước, mỗi bước đủ bốn ý; người giỏi nghề đã xác nhận (không có người giỏi nghề thì quy trình ghi "nháp chưa duyệt, lời kể gián tiếp", trạng thái hợp lệ).
- `trial-log.md` có hai lượt thử, lượt hai do người lạ thứ hai làm (người lạ dùng lại chỉ để dò câu chữ, chưa tính nghiệm thu); lượt hai đạt đủ mọi tiêu chí bắt buộc viết ở bước 1 "Chọn một việc và viết tiêu chí đạt trước", và tiêu chí không bị sửa giữa hai lượt.
- Mọi con số an toàn trong quy trình có nguồn (quy định đã tra, hoặc lời người giỏi nghề kèm nhãn "theo kinh nghiệm người giỏi nghề, cần xác nhận" và nằm trong `open-questions.md`); không có con số do AI tự điền; lời dặn không có con số không bị xoá.
- `open-questions.md` có câu về quy định an toàn, vệ sinh hoặc pháp lý bằng văn bản của doanh nghiệp, và số dòng không ít hơn số câu "để chủ quyết", "chưa đặt thành lệ", "chưa bao giờ làm" và "không biết" trong bản hỏi đáp.
- `product-page.md` đủ tám dòng, có tên người hướng dẫn; mỗi điều không hứa ở dòng 7 có đủ hai vế (điều không hứa và cách làm thật); lời hứa có con số và thời gian (chưa thử thì có nhãn "mục tiêu dự kiến, chưa thử" và chưa đăng); giá là một con số ghi đủ ba căn cứ, dòng chi phí không ghi số.
- Mỗi câu người giỏi nghề kể có chỗ trong quy trình hoặc có lý do bỏ (câu ngoài phạm vi có một dòng trong "Dùng khi"); quy trình có mục "Việc vượt quyền" và mục "Dặn khách sau bàn giao".

**Danh sách kiểm an toàn (không đưa vào AI, không đưa vào quy trình hay trang giới thiệu):** mật khẩu, mã xác thực, số tài khoản ngân hàng, số thẻ, giấy tờ tuỳ thân, lương từng người, số điện thoại và địa chỉ cá nhân của khách hay nhân viên, ảnh có mặt khách chưa đồng ý, công thức hay bí quyết người giỏi nghề muốn giữ riêng (ghi "phần giữ riêng" thay cho nội dung).

**Việc liên quan tới người khác:** đăng trang giới thiệu, nhắn khách, trả lời người hỏi mua, giao việc cho nhân viên qua tin nhắn, nhận tiền: AI chỉ soạn sẵn, người phụ trách tự gửi, tự đăng. Quy trình ghi rõ khi có sự cố giữa chừng (làm hỏng, phải lùi giờ giao) thì người làm báo người quản lý nào; người làm không tự nhắn khách.

## 10. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Kể chung chung "làm như mọi khi" | quy trình có câu "làm vừa phải", "khi thấy được" | hỏi lại nhóm câu "dấu hiệu đạt" trong câu lệnh 2 cho tới khi có điều nhìn, sờ, đo được |
| AI tự điền thông số an toàn | quy trình có nhiệt độ, hạn dùng mà người giỏi nghề chưa nói | xoá, ghi "chưa có", giao người chịu trách nhiệm đo hoặc tra quy định |
| Xoá luôn lời dặn an toàn vì tưởng là con số chưa có nguồn | mục "Dặn khách sau bàn giao" ghi "chưa có" dù bản chép lời có câu dặn | lời dặn không có số giữ nguyên; con số kinh nghiệm giữ kèm nhãn và đưa vào `open-questions.md` |
| Người giỏi nghề đứng nhắc khi thử | lượt thử đạt nhưng người mới làm một mình vẫn sai | lượt thử chỉ có quy trình và người quan sát im lặng |
| Sửa tiêu chí cho dễ đạt | lượt hai đạt nhưng đầu ra kém lượt một | giữ nguyên tiêu chí từ bước 1 "Chọn một việc và viết tiêu chí đạt trước"; chỉ sửa câu chữ quy trình |
| Gộp nhiều việc vào một quy trình | quy trình dài hơn 12 bước, người lạ bỏ giữa chừng | tách thành nhiều quy trình, mỗi quy trình một đầu ra |
| Lời hứa vượt điều đã thử | trang hứa "thành thợ sau một buổi" | chỉ hứa kết quả lượt thử thứ hai đã đạt, ghi rõ điều kiện |
| Trang để trống lời hứa và giá vì "chưa thử" | dòng 3 và dòng 6 ghi "chưa có" | viết lời hứa dự kiến có con số, thời gian và nhãn "chưa thử, chưa đăng" (bước 7); ghi một con số giá có căn cứ |
| Quy trình dừng ở bước cuối | không có việc vượt quyền, không có câu dặn khách | đối chiếu từng câu bản chép lời (bước 3); điền mục "Việc vượt quyền" và "Dặn khách sau bàn giao" |
| Định giá theo cảm giác | giá chỉ có một con số, không căn cứ | ghi đủ ba căn cứ trong mẫu 4 "Trang giới thiệu"; giá không thấp hơn điểm hoà vốn |
| Người giỏi nghề sợ mất nghề nên giấu bước | quy trình thiếu bước, lượt thử hỏng cùng một chỗ | thoả thuận trước phần giữ riêng, ghi tên người giỏi nghề là tác giả, nói rõ quyền lợi khi bán ra |

## 11. Thêm phạm trù chi tiết (Tài chính, Thị trường, Con người)

Ba quy trình chi tiết ([Tài chính](details-finance.md), [Thị trường](details-market.md), [Con người](details-people.md)) giữ nguyên bảy bước ở trên và thêm phần riêng của một phạm trù. Luật chung cho cả ba:

- **Quy trình đã qua hai lượt thử là gốc:** phạm trù chỉ thêm phần của mình (bảng giá, trang bán, lộ trình nhân viên học), không viết lại các bước của quy trình việc.
- **Được mở mọi tệp của các lượt trước:** luật chỉ mở ghi chép lượt thử một khi tới bước 5 dành cho lúc viết bản nháp đầu tiên. Khi làm phạm trù, bản nháp và các lượt thử đã xong, nên người làm được mở mọi tệp, kể cả ghi chép lượt thử, và dùng chúng làm nguồn.
- **Thiếu thông tin:** lấy từ lời người giỏi nghề, chủ doanh nghiệp hoặc ghi chép; trường nào chưa có thì ghi "chưa có". Không tự đoán giá thị trường, số khách, chi phí hay người quyết; ngoại lệ duy nhất là số khách tối thiểu chưa có thì lấy một nửa số chỗ tối đa làm giả định, ghi rõ là giả định và hỏi chủ.
- **Một thông tin, một nơi chính:** giá và chi phí nằm ở bảng định giá của phạm trù Tài chính; lời hứa và đối tượng nằm ở `product-page.md`; lộ trình học nằm ở tài liệu của phạm trù Con người. Nơi khác chỉ dẫn tới, không chép lại; hai ngoại lệ có chủ đích là giả định tài chính (ghi thêm ở `open-questions.md` để hỏi chủ) và quy tắc vượt quyền (chép thành một dòng trong lộ trình học để người học thấy).
- **Số liệu nội bộ tách riêng:** chi phí làm, biên lợi nhuận, doanh thu dự kiến chỉ để trong tệp của chủ, không đưa lên trang giới thiệu.
- **Chấm riêng từng phạm trù:** mỗi phạm trù có câu kiểm và một việc mẫu riêng, chấm đạt hay không đạt từng điểm.
