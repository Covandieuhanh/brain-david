---
description: "Quy trình chung năng lực Thư ký AI cho tin nhắn: mỗi ngày người trực chép tin nhắn trong ngày (đã che số điện thoại, số tài khoản) đưa cho AI; AI lập bảng tổng hợp tách việc cần làm khỏi tin chỉ để biết, không sót khách chưa được trả lời, soạn sẵn câu trả lời theo giọng công ty, nhắc việc im lặng quá 3 ngày; AI không bao giờ tự gửi tin; bảy bước cộng một lần kiểm tin giữa ngày, mẫu điền, câu lệnh, công cụ miễn phí trước."
---

# Thư ký AI cho tin nhắn: quy trình chung

Tệp này tự đủ: người đọc không cần tài liệu nào khác. Người làm theo có thể là chủ doanh nghiệp, người trực tin nhắn, hoặc một AI được giao giúp họ.

## 1. Lời hứa

Mỗi ngày khoảng 20 phút (khoảng 5 phút kiểm tin giữa ngày; cuối ngày khoảng 5 phút chép tin và khoảng 10 phút đọc bảng và gửi), với khoảng 30 tới 50 tin nhắn trong ngày từ Zalo, Messenger và nhóm nhân viên, người trực có một **bảng tổng hợp** mà:
- **không sót khách nào đang chờ trả lời** (đối chiếu với danh sách người trực tự đếm trước: 0 khách bị sót);
- **không khách nào chờ lâu hơn một nửa ca làm** nhờ lần kiểm tin giữa ngày (mục 5b "Kiểm tin giữa ngày"), và việc phải chốt trong ngày còn đủ thời gian xử lý trước giờ đóng ca;
- **mọi việc cần làm có một người phụ trách, một hạn và một kết quả xác nhận việc đã hoàn thành**;
- **mỗi câu trả lời soạn sẵn gửi được sau khi sửa nhiều nhất một chỗ**;
- AI không gửi tin nào: người phụ trách tự gửi.

Lần chuẩn bị đầu tiên mất khoảng 45 phút và chỉ làm một lần.

## 2. Khi nào dùng

- Khách nhắn hỏi mà nửa ngày sau mới có người trả lời, hoặc không ai trả lời; khách phải hỏi lại lần hai.
- Việc giao trong nhóm Zalo nhân viên bị trôi: không rõ ai nhận, hạn khi nào, đã làm chưa.
- Tin tiền (khách báo đã chuyển khoản, nhà cung cấp nhắc nợ, khách hẹn trả) nằm lẫn giữa tin thường và bị quên.
- Chủ doanh nghiệp phải tự mở từng cuộc trò chuyện mỗi tối để biết hôm nay có gì.

## 3. Đầu vào

- **Người:** một người trực tin nhắn (chủ hoặc nhân viên được giao), mỗi ngày hai lần vào giờ cố định theo ca: kiểm giữa ngày và tổng hợp cuối ngày (mục 5b "Kiểm tin giữa ngày").
- **Tài liệu có sẵn:** bảng giá, chính sách, vài câu trả lời khách mà chủ ưng (hoặc hồ sơ công ty cho AI nếu đã có); danh sách người và việc mỗi người phụ trách.
- **Công cụ:** một AI trò chuyện bản miễn phí (ChatGPT, Gemini, Claude hoặc AI tương tự); Zalo bản máy tính hoặc Zalo trên web, Messenger trên máy tính để chép tin; Google Sheets hoặc Google Docs để giữ sổ việc mở.

## 4. Ba tệp của thư ký

| Tệp | Chứa | Dùng để |
|---|---|---|
| `secretary-setup.md` | công ty một dòng, nguồn giá và giọng, bảng người phụ trách theo loại tin, giờ tổng hợp, luật thư ký | làm một lần; mỗi ngày đưa cho AI cùng tin nhắn |
| `open-tasks` (một trang Google Sheets hoặc tệp chữ) | việc chưa hoàn thành từ các ngày trước | AI dò việc cũ đã xong chưa, việc nào im lặng lâu |
| `messages-<ngày>.md` | tin nhắn chép trong ngày, đã che dữ liệu nhạy cảm | đầu vào hằng ngày; xoá sau 7 ngày |

## 5. Bảy bước

### Bước 1. Chuẩn bị một lần: tệp thư ký và sổ việc mở
- **Làm gì:** điền `secretary-setup.md` theo mẫu ở mục 6 "Mẫu điền". Phần giá và giọng: có hồ sơ công ty cho AI thì ghi "xem hồ sơ công ty" và đưa kèm; chưa có thì dán bảng giá, chính sách và ba câu trả lời khách mà chủ ưng. Phần người phụ trách: mỗi loại tin (khách hỏi giá, đặt hàng, phàn nàn, đơn lớn, tin tiền, gửi thông tin chuyển khoản, nhà cung cấp, nghỉ và đổi ca, chênh lệch két hay thiếu tiền, việc nội bộ) ghi đúng **một** người hoặc một vai có tên. Loại tin có nhiều người theo ca thì ghi quy tắc chọn một người (ví dụ: tin còn tồn sau 14 giờ thuộc người ca chiều). Cột người quyết chỉ ghi người chịu trách nhiệm quyết; chủ nói "báo tôi" thì chủ là người phụ trách. Lời chủ trong đầu vào đứng trên mặc định của mẫu; hồ sơ công ty và lời chủ mâu thuẫn nhau thì ghi cả hai, hỏi chủ, tạm theo lời chủ. Tên người phụ trách chỉ lấy từ lời chủ hoặc hồ sơ công ty, không tự đề xuất tên. Việc trong sổ mà người phụ trách đã hết ca tại giờ tổng hợp thì giữ tên người đó ở cột người phụ trách và ghi thêm "người nhận thay: <người trực ca kế tiếp>" khi tệp thư ký đã có quy tắc bàn giao ca; chưa có quy tắc thì thêm một dòng "hỏi chủ" ai nhận thay. Tạo sổ việc mở theo mẫu; công ty đã có sổ việc đang mở thì chép các dòng đó vào mẫu thay vì để trống.
- **Vì sao:** AI chỉ giao việc đúng người và trả lời đúng giá khi đã được nói trước; thiếu bảng này, AI ghi "cả nhóm" hoặc tự đoán giá.
- **Câu lệnh hoặc mẫu:** mẫu `secretary-setup.md` và mẫu sổ việc mở ở mục 6 "Mẫu điền".
- **Hoàn thành khi:** mọi loại tin trong bảng có một người tên cụ thể; có giờ kiểm giữa ngày và giờ tổng hợp cuối ngày cố định theo ca (mục 5b "Kiểm tin giữa ngày"); sổ việc mở đã có tiêu đề cột và đã chép các việc đang mở của công ty (nếu có).

### Bước 2. Chép tin trong ngày và che dữ liệu nhạy cảm
- **Làm gì:** mở từng cuộc trò chuyện **có tin mới từ lần tổng hợp trước** trên Zalo, Messenger và các nhóm nhân viên, chép phần tin mới vào `messages-<ngày>.md`, mỗi cuộc một khối có tiêu đề kênh và tên cuộc. Tin trong nhóm nhân viên cũng chép, vì khách hay bị nhắc tới trong nhóm. Che trước khi đưa cho AI: số điện thoại thành `[số điện thoại đã che]`, số tài khoản và ảnh chuyển khoản thành `[số tài khoản đã che]`, địa chỉ nhà và địa chỉ nhận hàng của khách thành `[địa chỉ đã che]`; ảnh chỉ ghi `[ảnh: mô tả ngắn]`. Ghi số cuộc trò chuyện đã chép ở đầu tệp, kèm số cuộc có tin mới mà người chép đếm được trên từng kênh trước khi chép; hai số lệch nhau thì chép thêm hoặc ghi rõ "chưa chép" kèm tên cuộc còn thiếu.
- **Vì sao:** AI chỉ thấy điều được chép; cuộc nào không chép thì khách đó chắc chắn bị sót. Tin nhắn được đưa lên dịch vụ AI bên ngoài nên phải che trước.
- **Câu lệnh hoặc mẫu:**
```
# Tin nhắn ngày <ngày> · chép lúc <giờ> · <số> cuộc trò chuyện
## <Kênh> · <tên cuộc trò chuyện>
<giờ> <tên người gửi>: <nội dung>
```
- **Hoàn thành khi:** mọi cuộc có tin mới đều có khối trong tệp (hoặc được ghi "chưa chép"); địa chỉ giao hàng đã che; số cuộc đã chép khớp số cuộc người chép đếm; tìm trong tệp không còn dãy số dài nào (từ 9 chữ số trở lên) chưa che.

### Bước 3. Cho AI lập bảng tổng hợp
- **Làm gì:** mở cuộc trò chuyện mới với AI, tải lên (hoặc dán) `secretary-setup.md`, hồ sơ công ty nếu có, sổ việc mở và `messages-<ngày>.md`, dán **câu lệnh 1** ở mục 7 "Câu lệnh". AI đánh số từng tin rồi xếp mỗi tin vào một phần chính của bảng.
- **Vì sao:** đánh số từng tin giúp kiểm được không sót; tách việc cần làm khỏi tin chỉ để biết giúp người trực chỉ đọc phần cần làm.
- **Câu lệnh hoặc mẫu:** câu lệnh 1; mẫu bảng tổng hợp ở mục 6 "Mẫu điền".
- **Hoàn thành khi:** AI trả về đủ các phần của mẫu bảng tổng hợp, kể cả phần "Kiểm đếm" ghi tổng số tin và số tin đã xếp. Bảng tổng hợp ở bước này là bảng cuối ngày theo câu lệnh 1 (đủ các phần A tới G, có phần "Kiểm đếm"); bảng giữa ngày ở mục 5b "Kiểm tin giữa ngày" là bảng riêng, không thay cho bảng này, nên ngày nào có bảng giữa ngày thì cuối ngày vẫn lập bảng tổng hợp này. Mọi dòng phần B có đủ tám cột của mẫu; ô nào chưa rõ thì ghi đúng chữ "chưa rõ", không bỏ trống và không bỏ cột. Mọi dòng phần A có đủ chín cột. Bảng trả về dưới dạng bảng của mẫu, không viết lại thành đoạn văn. AI đã điền bảng kiểm ở mục 5d "Bảng kiểm câu trả lời" cho từng khách.

### Bước 4. Kiểm không sót tin khách
- **Làm gì:** ba kiểm, mỗi kiểm chưa đạt thì dán **câu lệnh 2** để AI sửa:
  1. Phần "Kiểm đếm": tổng số tin bằng số tin đã xếp, không có tin nào "chưa xếp".
  2. Lướt danh sách cuộc trò chuyện trên Zalo và Messenger: mọi cuộc có tin cuối của khách là câu hỏi, yêu cầu hoặc phàn nàn đều có tên trong phần A "Khách đang chờ trả lời".
  3. Dò nhóm nhân viên: tin nào có lời khách được chép lại hoặc nhắc tới mà chưa ai trả lời khách thì cũng phải nằm ở phần A.
  Trong 3 ngày đầu dùng, người trực tự viết danh sách khách đang chờ **trước khi** xem bảng của AI, rồi so hai danh sách. Khi AI làm một mình, AI lập danh sách khách theo tin cuối của từng cuộc trò chuyện trước khi lập bảng, lưu riêng, rồi mới so; không lập sau khi bảng đã xong, vì phép so thành vòng tròn.
- **Vì sao:** lời hứa quan trọng nhất là không sót khách; khách hỏi lần hai hoặc bị nhắc trong nhóm nhân viên là hai chỗ hay sót nhất.
- **Câu lệnh hoặc mẫu:** câu lệnh 2.
- **Hoàn thành khi:** ba kiểm đều đạt; trong 3 ngày đầu, danh sách tự viết và phần A khớp nhau.

### Bước 5. Lập bảng kiểm, viết rồi kiểm từng câu trả lời soạn sẵn
- **Làm gì:** điền bảng kiểm ở mục 5d cho từng khách ở phần A trước khi viết câu (mẫu `reply-check.md` ở mục 6), viết câu từ bảng, rồi kiểm mọi ô đã có trong câu chưa. Câu vượt quyền người trực (giảm giá trên hạn mức, bồi thường thêm, đơn lớn) ghi người quyết theo luật phàn nàn và bảng người phụ trách. Câu còn ô chưa đạt thì dán **câu lệnh 3** để AI viết lại.
- **Vì sao:** câu trả lời sai giá, thiếu hạn hay hứa sai sẽ đi thẳng tới khách; điền bảng trước khi viết thì mọi điều bắt buộc có chỗ, giống nhau giữa các người trực.
- **Câu lệnh hoặc mẫu:** câu lệnh 3.
- **Hoàn thành khi:** mọi khách ở phần A có một dòng bảng kiểm điền đủ tám cột bằng chữ, cột 7 chép nguyên chữ từ câu; số chỗ phải sửa của mỗi câu nhiều nhất một; câu vượt quyền có tên người quyết.

### Bước 6. Người phụ trách tự gửi và tự làm
- **Làm gì:** người trực chép từng câu trả lời đã chấm, tự gửi trong đúng cuộc trò chuyện; câu cần người quyết thì chuyển người đó trước. Việc của người khác (ở phần B) thì người trực báo người phụ trách bằng câu nhắc soạn sẵn, người trực tự gửi. Trả tiền, hoàn tiền: người giữ tiền tự làm ngoài AI. Gửi thông tin chuyển khoản (mã QR hay số tài khoản của công ty) cho khách: người được giao gửi tự làm ngoài AI. Câu trả lời soạn sẵn không mời khách gửi số tài khoản vào cuộc trò chuyện; khách cần nhận hoàn tiền thì ghi "người giữ tiền sẽ liên hệ riêng để hỏi cách nhận". Khách nhắn trong giờ mở cửa thì câu trả lời gửi ngay sau khi tổng hợp, không để sang sáng hôm sau; chỉ khách nhắn sau giờ đóng cửa mới để sáng hôm sau, và câu mở đầu bằng lời xin lỗi vì trả lời muộn. Lời chủ nói hai điều mâu thuẫn (ví dụ "trả lời trong 30 phút" và "sáng hôm sau gửi các câu còn lại") thì ghi cả hai vào tệp thư ký, hỏi chủ chọn, tạm theo mục tiêu thời gian trả lời.
- **Vì sao:** việc liên quan tới người khác do con người quyết và chịu trách nhiệm; AI gửi nhầm một tin thì không lấy lại được.
- **Câu lệnh hoặc mẫu:** không cần; dùng câu soạn sẵn trong bảng.
- **Hoàn thành khi:** mọi khách ở phần A đã được trả lời hoặc đã được chuyển người quyết; người trực đánh dấu "đã gửi" cạnh từng dòng.

### Bước 7. Cập nhật sổ việc mở và nhắc việc im lặng
- **Làm gì:** chép phần "Sổ việc mở sau hôm nay" do AI trả về vào Google Sheets: việc mới thêm dòng; việc có bằng chứng đã xong trong tin (người làm báo xong, khách xác nhận đã nhận, người giữ tiền xác nhận đã nhận tiền) thì đánh dấu "xong" kèm số tin làm bằng chứng. Việc **im lặng quá 3 ngày** (đếm theo ngày lịch kể từ cột "Ngày có tin cuối", không có tin nào nhắc tới) thì chuyển sang "cần hỏi lại" và gửi câu soạn sẵn. Lời người nhận làm mà chưa có bằng chứng xong vẫn là việc "mở", không đánh dấu xong. Công ty đã hứa với khách (báo giá, gửi tài liệu) thì câu soạn sẵn là câu nhắc người phụ trách của công ty, không hỏi khách. Khách đã hỏi mà chưa chốt hoặc khách hẹn báo lại thì câu soạn sẵn là câu hỏi lại khách, không ép mua. Khách hẹn báo lại, chưa quá ba ngày, không có hạn: xếp phần D kèm một dòng sổ việc mở, ngày hỏi lại theo quy tắc im lặng quá 3 ngày của bước này. **Việc tiền và việc có hạn chót không bao giờ chuyển sang "cần hỏi lại"**: giữ ở việc cần làm tới khi có xác nhận.
- **Vì sao:** việc không có ai nhắc thì tự biến mất khỏi đầu mọi người; sổ việc mở là trí nhớ chung của công ty.
- **Câu lệnh hoặc mẫu:** mẫu sổ việc mở ở mục 6 "Mẫu điền".
- **Hoàn thành khi:** sổ việc mở có đủ việc mới; mọi việc đánh dấu "xong" có số tin làm bằng chứng; không còn việc nào quá 3 ngày im lặng mà chưa được hỏi lại.

## 5b. Kiểm tin giữa ngày

Một lần kiểm ngắn, để khách không chờ cả ngày và việc có hạn trong ngày không bị phát hiện quá muộn. Lần kiểm này không thay bảy bước: cuối ngày vẫn làm đủ bảy bước.

- **Ai làm:** người trực tin nhắn của ca (người đã ghi ở tệp thư ký), tự gửi như bước 6; AI chỉ soạn.
- **Lúc mấy giờ:** giữa khoảng từ giờ mở ca đầu tới giờ tổng hợp cuối ngày, theo ca của doanh nghiệp. Ví dụ doanh nghiệp mở từ 7 giờ tới 21 giờ: kiểm giữa ngày lúc 13 giờ 30, tổng hợp cuối ngày lúc 19 giờ 30. Khoảng cách giữa hai lần không dài hơn một nửa ca làm.
- **Giờ tổng hợp cuối ngày:** đặt ít nhất 90 phút trước giờ đóng ca cuối, đủ để kịp xử lý việc phải chốt trong ngày (nhận cọc, báo giá có hạn, gọi nhà cung cấp). Chủ đang đặt giờ tổng hợp muộn hơn mức này thì ghi cả hai giờ vào tệp thư ký (giờ chủ đang dùng và giờ đề xuất) để chủ quyết; thư ký không tự đổi giờ của chủ. Bảng làm sau giờ tối thiểu thì đầu bảng liệt kê "việc phải xong trước giờ đóng ca", mỗi việc kèm giờ hạn. Việc phải chốt trong ngày mà bảng cuối ngày mới phát hiện thì ghi vào "Gấp cao" và xử lý ngay, không để sang hôm sau.
- **Làm gì:** chép chỉ các cuộc có tin mới từ lần chép trước (theo bước 2, vào cùng tệp `messages-<ngày>.md`, khối mới có tiêu đề "Chép lần 1"; cuối ngày là "Chép lần 2"), che dữ liệu như bước 2, rồi dán **câu lệnh 4** để AI trả **bảng giữa ngày** gồm hai phần ngắn. Người trực gửi các câu soạn sẵn, người cần quyết thì chuyển người đó.
- **Đầu ra:** bảng giữa ngày, chỉ có hai phần: (1) khách đang chờ trả lời, xếp theo luật thứ tự ở mục 5c "Luật xếp thứ tự khách đang chờ"; (2) việc có hạn chót trong ngày hôm nay, mỗi việc có người phụ trách, giờ hạn và câu nhắc soạn sẵn. Không có phần D, E, G; không cập nhật sổ việc mở (cuối ngày mới cập nhật).
- **Hoàn thành khi:** mọi cuộc có tin mới đã có trong tệp; mọi khách đang chờ có câu soạn sẵn đã gửi hoặc đã chuyển người quyết; mọi việc có hạn trong ngày có người phụ trách đã được nhắc.

## 5c. Luật xếp thứ tự khách đang chờ

Áp dụng cho phần A của bảng tổng hợp và bảng giữa ngày. **Hạn chót của khách** là thời điểm sau đó công ty không còn làm kịp điều khách cần: giờ khách muốn nhận hoặc giao, hạn đặt trước theo nguồn giá, hạn chốt cọc. Hạn của chương trình khuyến mãi của công ty không phải hạn chót của khách. Tin ghi "trước <thứ>" hay "trước <ngày>" thì hạn là chính ngày đó, không tự lùi một ngày. Hạn chót chỉ có ngày mà không có giờ thì lấy: giờ bắt đầu ca của người phụ trách vào ngày đó nếu là việc làm trong ca; giờ chốt đặt của quy tắc nhận đơn nếu là đơn cần chuẩn bị trước; giờ đóng cửa của ngày đó cho các việc còn lại; khách đã nêu buổi (sáng, chiều, tối) thì lấy cuối buổi đó; ghi rõ cách đã lấy trong cột hạn. Giờ mơ hồ ("cuối buổi chiều", "tối") thì ghi "chưa rõ" kèm câu hỏi lại khách, không tự đặt giờ.

Xếp theo bốn hạng, hạng trước đứng trước hạng sau:

1. **Hạng 1:** khách có hạn chót đã qua hoặc rơi vào hôm nay (tính theo ngày lịch của giờ tổng hợp). Trong hạng, hạn chót sớm nhất đứng trước.
2. **Hạng 2:** khách mà công ty đã hứa trả lời hoặc báo lại mà quá giờ hứa, khách phàn nàn, và khách hỏi từ lần hai trở lên, khi khách đó chưa thuộc hạng 1. Trong hạng, khách chờ lâu nhất (giờ tin đầu sớm nhất) đứng trước.
3. **Hạng 3:** khách có hạn chót từ ngày mai trở đi. Hạn chót gần nhất đứng trước; cùng hạn thì khách chờ lâu nhất đứng trước.
4. **Hạng 4:** khách còn lại. Khách chờ lâu nhất đứng trước.

**Nguyên tắc:** giữ lời hứa và giữ khách đang bực trước khi lo việc còn thời gian. Điều đã mất kịp thì không làm lại được, và khách đã thất vọng rời đi nhanh hơn khách chưa có việc gì gấp. Chủ doanh nghiệp được đổi thứ tự hạng trong tệp thư ký; thư ký không tự đổi.

**Mức gấp của việc ở phần B** (cột "Gấp"): gấp cao là hạn đã qua hoặc rơi vào hôm nay; gấp vừa là hạn trong ba ngày tới; gấp thấp là hạn sau đó hoặc chưa có hạn. Chủ có thể đổi các mốc này trong tệp thư ký; thư ký không tự đổi. Việc xử lý phàn nàn hoặc hoàn tiền mà khách đã chờ quá mục tiêu trả lời, hoặc đã được hứa nhắn lại, thì gấp "cao" và hạn mặc định là hết ngày tổng hợp, khi hồ sơ công ty và lời chủ không ghi hạn khác.

Khách hỏi từ lần hai trở lên luôn được ghi "hỏi lần 2" (hay "hỏi lần 3") và câu trả lời mở đầu bằng lời xin lỗi vì chậm, dù đứng ở hạng nào. Người trực gửi theo đúng thứ tự trong bảng; thư ký chỉ soạn, người phụ trách tự gửi.

## 5d. Bảng kiểm câu trả lời

Người chạy (người trực hoặc AI) điền bảng này cho từng khách ở phần A **trước khi viết** câu trả lời, rồi viết câu từ bảng. Mỗi dòng một khách; mỗi ô là đáp án viết bằng chữ, không ghi "đạt". Tám cột; cột 1 tới cột 6 điền trước khi viết câu, cột 7 và cột 8 điền sau khi viết câu bằng cách đối chiếu với câu thật:

1. **Khách hỏi gì:** từng ý khách hỏi hoặc cần.
2. **Con số và quy tắc liên quan:** mọi quy tắc của nguồn giá áp dụng được (kể cả theo điều kiện khi khách chưa nêu đủ dữ kiện); chép mọi con số của quy tắc (giá, phí, ngưỡng miễn phí, giờ chốt, tiền cọc quy ra số tiền) kèm nơi tìm thấy, từng con số một dòng; đây là các con số **cần có trong câu**; con số nội bộ không ghi ở đây mà chuyển sang cột 6. Nơi tìm thấy: hồ sơ công ty, lời chủ (tệp thư ký, ghi chú, tin nhắn của chủ) hoặc tin nhóm nội bộ. Con số do người có quyền quyết giá nêu trong tin nhóm nội bộ (ví dụ trưởng ca báo giá một mẫu bánh riêng) là con số đã có: viết thẳng vào câu, tiền cọc tính theo quy tắc cọc trên số đó; chỉ con số không ai nêu mới là điều chưa xác nhận. Mọi con số đó nằm thẳng trong câu gửi khách; ngoặc chỉ chứa điều chưa xác nhận, không bao giờ chứa con số đã có ở hồ sơ hay lời chủ: con số đó viết thẳng trước ngoặc, ngoặc "[cần hỏi <người quyết>: xác nhận <điều>]" đứng sau. Điều hồ sơ và lời chủ đã nói (kể cả "công ty không làm", hoặc chỉ nói chung một vai, khi đó viết tên người của vai theo bảng người phụ trách) thì viết thẳng; chỉ điều cả hai nơi đều không có mới dùng ngoặc "[cần hỏi <người quyết>: …]", và ô ghi hai nơi đã tìm. Mỗi câu nhiều nhất một ngoặc. Điều người quyết đã nói trong tin hôm nay thì dùng, ghi số tin. **Khi điều kiện áp dụng chưa rõ** (chưa có địa chỉ, chưa biết số lượng, chưa biết cỡ bánh), quy tắc vẫn là con số cần có trong câu, không phải điều chưa xác nhận: câu nêu nguyên quy tắc với mọi nhánh rồi hỏi điều kiện. Ví dụ: khách đặt bánh kem chưa nói cỡ, hồ sơ ghi "cọc 50% cho bánh từ cỡ 20 cm" thì câu viết "bánh từ cỡ 20 cm cần cọc 50% giá bánh; anh cho em xin cỡ bánh để báo đúng số tiền cọc", không viết "phí và cọc sẽ báo sau". Mỗi ngoặc chỉ một điều chưa xác nhận; hai điều chưa xác nhận thì giữ một ngoặc cho điều cần người quyết và chuyển điều kia thành câu hỏi khách hoặc câu "<người được giao> sẽ gửi riêng".
3. **Thông tin bắt buộc còn thiếu:** theo quy trình nhận đơn của công ty trong hồ sơ, gồm địa chỉ đầy đủ khi phí hay khả năng giao phụ thuộc khoảng cách; khách mới nêu một phần (chỉ buổi chưa có giờ, chỉ tên đường) thì vẫn ghi phần thiếu. Mỗi thông tin thiếu có một câu hỏi khách nằm trong câu gửi, kể cả khi đơn chuyển cho người quyết.
4. **Hạn của khách và việc khách phải làm:** hạn theo mục 5c "Luật xếp thứ tự khách đang chờ", và việc khách phải làm trước <mốc hôm nay> (đặt, cọc, chốt mẫu), kèm lý do thật "để kịp <ngày giờ khách cần>", không dùng lý do chung như "giữ lịch". Quy tắc nào có điều kiện giờ hay ngày (đặt trước <giờ chốt>, báo trước <số> ngày) thì ghi giờ khách sẽ chốt được sớm nhất (không sớm hơn giờ tin mới nhất của khách và giờ tổng hợp) và "đã đạt" hay "chưa đạt"; chưa đạt thì câu nói rõ không kịp, không viết mốc của quy tắc như thể đã đạt. Nếu không kịp thì nói vì sao, kèm phương án sớm nhất theo quy tắc nhận đơn, có ngày giờ cụ thể tính từ giờ tổng hợp: đơn quá <giờ chốt> thì câu nêu đủ hai mốc, "đặt trước <giờ chốt> <ngày>" và "lấy từ <giờ sớm nhất> <ngày kế tiếp>", viết thẳng, không ngoặc; chỉ chuyển người quyết khi hồ sơ không có quy tắc nhận đơn. Giờ hẹn đã qua thì xin lỗi vì trả lời muộn.
5. **Điều chưa xác nhận:** viết "dự kiến" hoặc ngoặc hỏi người quyết; không viết như đã nhận đơn, đã hẹn giờ khi chưa kiểm điều kiện theo nguồn giá và chưa đủ thông tin ở cột 3. Thứ khách đòi mà chính sách chuẩn không ghi (phiếu giảm giá, quà, giảm ngoài mức, bồi thường thêm) luôn đứng ở câu riêng dạng "<người quyết> sẽ xem đề nghị <điều khách đòi> và phản hồi chị", không gộp với điều chính sách đã cho (như hoàn tiền), không dùng "báo mức", "tặng", "gửi" cho thứ chưa được duyệt.
6. **Điều nội bộ không nói với khách:** mức giảm tối đa, giá vốn, số tài khoản. Câu chỉ nói "<người được giao> sẽ gửi riêng <điều đó>", với người được giao tra trong tệp thư ký và ghi chú của chủ (ví dụ người gửi thông tin chuyển khoản); hai nơi đã ghi người gửi thì viết thẳng, không ngoặc; chỉ khi cả hai nơi không ghi mới ngoặc hỏi người quyết.
7. **Con số và việc trước mốc trong câu:** với từng con số của cột 2 và từng việc khách phải làm trước mốc ở cột 4 (kèm mốc giờ và lý do), chép nguyên chữ đoạn câu đã viết có điều đó, hoặc ghi "không có". Việc khách phải làm trước mốc đứng ở lời đề nghị cuối câu, có mốc giờ, không để câu xin thông tin phụ che mất. Không được ghi "có" hay "vào câu" mà không chép.
8. **Số chỗ phải sửa**, liệt kê từng chỗ bằng chữ theo ba loại rồi mới ghi tổng: (a) mỗi ngoặc; (b) mỗi con số hoặc việc trước mốc mà cột 7 ghi "không có", mỗi câu nói một điều kiện đã đạt trong khi cột 4 ghi "chưa đạt", và mỗi lời hẹn giờ giao hay giờ lấy ("hẹn", "khung giao", "giao lúc", kể cả câu "đã nhận yêu cầu giao … lúc <giờ>") khi cột 3 còn thiếu thông tin quyết định khả năng giao hoặc cột 5 còn điều chưa xác nhận, trừ khi câu viết "dự kiến" và nói rõ điều còn thiếu; (c) mỗi thông tin còn thiếu chưa có câu hỏi, mỗi lời hứa cần bỏ, mỗi ô khác chưa đạt. Đạt khi tổng nhiều nhất một.

Ô người phụ trách ở phần A chỉ một tên, lấy theo bảng người phụ trách theo loại tin (đơn lớn, khách doanh nghiệp, giảm giá vượt quyền, phàn nàn, tin tiền thì ghi đúng người bảng chỉ định, kể cả khi người đó cũng là người quyết); chỉ khi bảng ghi người trực theo ca mới ghi người trực ở giờ lập bảng; không ghi "người nhận thay". Người trực chỉ là người gửi câu, không tự thành người phụ trách. Mỗi khách đúng một câu gửi được; không viết hai bản (bản tạm và bản sau khi có xác nhận). Sau khi viết câu, điền cột 7 và cột 8 bằng cách đọc lại câu thật; tổng cột 8 lớn hơn một thì sửa câu rồi điền lại cột 7 và cột 8. Ba kiểm cuối của bảng tổng hợp: cột kết quả xác nhận ở phần B có ô trống không; cột người phụ trách có ô ghi hai tên hoặc "cả nhóm" không; số tin của các phần cộng lại có bằng tổng số tin không.

## 6. Mẫu điền

### `secretary-setup.md`
```
# Tệp thư ký tin nhắn: <tên công ty>
<Tên công ty> là <loại hình>, bán <sản phẩm chính> cho <khách chính>.
## Nguồn giá và giọng
<"xem hồ sơ công ty đính kèm" hoặc dán: bảng giá, chính sách, ba câu trả lời khách chủ ưng, cách xưng hô>
## Người phụ trách theo loại tin
| Loại tin | Người phụ trách | Ai quyết khi vượt quyền |
|---|---|---|
| Khách hỏi giá, đặt hàng thường | | |
| Đơn lớn, khách doanh nghiệp | | |
| Phàn nàn, đòi bồi thường | | |
| Tin tiền: khách báo đã chuyển, khách hẹn trả (người kiểm tiền) | | |
| Gửi thông tin chuyển khoản (mã QR hay số tài khoản của công ty) cho khách | | |
| Nhà cung cấp, công nợ phải trả | | |
| Chênh lệch két, thiếu tiền khi giao ca | | |
| Nghỉ, đổi ca, lịch làm | | |
| Việc nội bộ khác | | |
## Giờ và hạn
- Giờ kiểm tin giữa ngày: · Giờ tổng hợp cuối ngày (ít nhất 90 phút trước giờ đóng ca cuối): · Người làm:
- Thời gian trả lời khách mục tiêu:
- Ca làm (nếu có): <ca, người trực tin nhắn từng ca; tin còn tồn thuộc người ca nào>. Hai ca cùng trực trong giờ giao ca thì tin mới thuộc người của ca đang bắt đầu, trừ khi lời chủ ghi khác.
## Thứ tự khách đang chờ
Mặc định theo bốn hạng và mức gấp ở mục 5c. Chủ muốn đổi thứ tự hạng hoặc mốc gấp thì ghi ở đây:

## Luật thư ký
1. AI không gửi tin, không hứa thay; chỉ soạn sẵn, người phụ trách tự gửi.
2. Chỉ dùng giá và chính sách trong nguồn giá; điều không có thì ghi "cần hỏi <người quyết>".
3. Không ghi số tài khoản, số điện thoại, địa chỉ nhà; khách xin thông tin chuyển khoản thì ghi "<người được giao gửi thông tin chuyển khoản> gửi riêng" (tên lấy từ bảng người phụ trách; lời chủ không nói khác thì là người đang trực tin nhắn).
4. Không xác nhận "đã nhận tiền" khi người giữ tiền chưa tự kiểm.
```

### Bảng tổng hợp (AI trả về theo đúng thứ tự)
```
# Bảng tổng hợp tin nhắn ngày <ngày>
## Việc phải xong trước giờ đóng ca (chỉ khi giờ tổng hợp muộn hơn giờ tối thiểu ở mục 5b "Kiểm tin giữa ngày"; mỗi việc kèm giờ hạn)
## A. Khách đang chờ trả lời (mỗi khách một dòng, xếp theo luật thứ tự ở mục 5c "Luật xếp thứ tự khách đang chờ")
| Số | Khách · kênh | Khách cần gì | Hạn chót của khách | Chờ từ | Hỏi lần mấy | Người phụ trách | Người quyết (nếu vượt quyền) | Câu trả lời soạn sẵn |
## B. Việc cần làm
| Số | Việc | Người phụ trách | Hạn | Kết quả xác nhận việc đã hoàn thành | Loại (tiền · khách · nội bộ) | Gấp (cao · vừa · thấp) | Câu nhắc soạn sẵn |
## C. Việc cũ
- Đã xong (kèm số tin làm bằng chứng):
- Còn mở, mang sang:
- Cần hỏi lại (im lặng quá 3 ngày, không phải việc tiền hay việc có hạn chót), kèm câu soạn sẵn:
## D. Chỉ để biết (không có kết quả cần xác nhận; lời nhận làm chưa có bằng chứng xong không ở đây mà ở phần B)
## E. Bỏ qua (quảng cáo, chào hỏi, nhãn dán)
## F. Kiểm đếm
Tổng số tin: … · Phần A: … · Phần B: … · Phần C: … · Phần D: … · Phần E: … · Tin chưa xếp: …
Dữ liệu nhạy cảm còn sót trong tin (nếu có): …
## G. Sổ việc mở sau hôm nay (để chép vào sổ)
```

### Bảng giữa ngày (AI trả về theo đúng thứ tự)
```
# Bảng giữa ngày <ngày> · <giờ>
## 1. Khách đang chờ trả lời (xếp theo mục 5c "Luật xếp thứ tự khách đang chờ"; cột như phần A của bảng tổng hợp)
## 2. Việc có hạn chót trong ngày
| Số tin | Việc | Người phụ trách | Giờ hạn | Câu nhắc soạn sẵn |
```

### `reply-check.md` (bảng kiểm câu trả lời, bước 5; điền trước khi viết câu)
```
| Khách | 1. Khách hỏi gì | 2. Con số cần có trong câu và quy tắc (kèm nơi tìm; mỗi ngoặc kèm hai nơi đã tìm) | 3. Thông tin bắt buộc còn thiếu và câu hỏi | 4. Hạn, việc khách phải làm trước mốc, điều kiện giờ đã đạt hay chưa đạt, phương án sớm nhất | 5. Điều chưa xác nhận | 6. Điều nội bộ không nói với khách | 7. Con số và việc trước mốc trong câu (chép nguyên chữ từ câu, hoặc "không có") | 8. Số chỗ phải sửa (từng chỗ theo ba loại, rồi tổng) | Người quyết (nếu vượt quyền) |
```

### Sổ việc mở (Google Sheets)
```
| Số | Ngày mở | Việc | Người phụ trách | Hạn | Kết quả xác nhận việc đã hoàn thành | Loại | Ngày có tin cuối | Trạng thái (mở · cần hỏi lại · xong) | Bằng chứng xong |
```

## 7. Câu lệnh

**Câu lệnh 1, lập bảng tổng hợp:**
```
Bạn là thư ký tin nhắn của công ty. Tôi gửi: tệp thư ký (secretary-setup.md), hồ sơ công ty nếu có, sổ việc mở, và tin nhắn hôm nay.
1. Đánh số mọi tin theo thứ tự xuất hiện (T01, T02, …). Mỗi tin có một phần chính A, B, C, D hoặc E của mẫu bảng tổng hợp (ưu tiên phần A trước phần B); phần F đếm theo phần chính. Tin vừa tạo khách đang chờ vừa tạo việc cần làm thì ghi ở cả hai phần, ở phần phụ ghi "(đã đếm ở phần A)". Một khách hay một việc có nhiều tin thì ghi đủ các số tin.
2. Phần A gồm mỗi khách có: tin cuối là câu hỏi, yêu cầu hoặc phàn nàn của khách; hoặc nhân viên đã hứa báo lại mà chưa báo; hoặc lời khách được nhân viên chép lại trong nhóm nội bộ mà chưa ai trả lời khách; hoặc khách trong sổ việc mở đang chờ công ty báo mà việc đó có hạn chót đã quá hoặc trong vòng hai ngày tới. Tin cuối của khách chỉ là cảm ơn, đồng ý hay "để tôi báo sau" thì không vào phần A. Khách báo đã chuyển khoản mà người giữ tiền chưa xác nhận thì vào phần A với câu trả lời soạn sẵn ghi "chỉ gửi sau khi <người giữ tiền> xác nhận đã thấy tiền", đồng thời có việc đối chiếu ở phần B. Việc trong sổ không có hạn chót và im lặng quá 3 ngày thì vào phần C "cần hỏi lại", không lặp ở phần A.
3. Phần A xếp theo bốn hạng ở mục 5c "Luật xếp thứ tự khách đang chờ" của quy trình, mỗi khách ghi cột "Hạn chót của khách" theo định nghĩa và cách lấy giờ ở mục 5c "Luật xếp thứ tự khách đang chờ", ghi rõ cách đã lấy. Khách hỏi từ lần hai trở lên thì ghi "hỏi lần 2" và câu trả lời mở đầu bằng lời xin lỗi vì chậm.
4. Phần B: mỗi việc có đúng một người phụ trách theo bảng người phụ trách; ghi chú hay tin của chủ giao thẳng loại việc đó hoặc việc đó cho một người thì người đó là người phụ trách, đứng trên bảng theo loại tin; người báo tin (nhân viên báo két thiếu tiền, báo nhà cung cấp đòi tiền) không thành người phụ trách mà chỉ ghi trong cột việc (không ghi "cả nhóm", "các em"; ô người phụ trách chỉ có một tên; việc có hai bước của hai người thì tách thành hai dòng, mỗi dòng một tên; loại việc nào chưa có người thì ghi "chưa rõ" và thêm một dòng "hỏi chủ" ai phụ trách), một hạn cụ thể, một kết quả xác nhận việc đã hoàn thành. Tin không rõ ai làm, hạn hay kết quả thì vẫn ghi việc, ghi đúng chữ "chưa rõ" vào ô đó (không tự đặt kết quả) và thêm một dòng việc "hỏi lại <người giao>" với câu nhắc soạn sẵn gửi người giao. Ví dụ: lời nhắc "<tên> nhớ chốt lịch trước thứ Hai" thì người là <tên>, hạn là thứ Hai tuần tới, kết quả ghi "chưa rõ" và có dòng "hỏi lại <người nhắc>: chốt lịch gì, báo kết quả ở đâu". Cột "Gấp" ghi theo mức ở mục 5c "Luật xếp thứ tự khách đang chờ": cao khi hạn đã qua hoặc hôm nay, vừa khi hạn trong ba ngày tới, thấp khi sau đó hoặc chưa có hạn. Việc trong sổ mà người phụ trách đã hết ca thì giữ tên người đó, thêm "người nhận thay" theo tệp thư ký, hoặc thêm một dòng "hỏi chủ" khi chưa có quy tắc bàn giao ca. Việc nghỉ và đổi ca chỉ ghi "xin nghỉ" hoặc "xin đổi ca", không chép lý do sức khoẻ hay lý do riêng của nhân viên vào bảng.
5. Với mỗi câu trả lời và câu nhắc cho khách: điền bảng kiểm mục 5d "Bảng kiểm câu trả lời" trước, nộp cùng bảng, rồi viết câu từ bảng theo giọng trong tệp thư ký. Thêm các luật sau, không nằm trong bảng kiểm:
- Luật người quyết chưa trả lời: câu có ngoặc mà người quyết chưa trả lời trong ngày thì bảng ghi "chưa gửi được, chờ <người quyết>" và người trực không gửi câu đó; khách có hạn hôm nay thì gửi câu tạm "em đã chuyển cho <người quyết>, em báo anh/chị trước <giờ hẹn>", giờ hẹn do người quyết xác nhận.
- Luật không phá lệ: công ty chậm không tạo ngoại lệ; muốn phá lệ thì ghi một việc cho người quyết ở phần B, không đưa lời hứa mềm vào câu.
- Luật phàn nàn: bồi thường thêm cho khách phàn nàn (phiếu giảm giá, quà, bù thêm) thuộc người xử lý phàn nàn theo bảng người phụ trách, không thuộc người quyết giá bán; ghi sai người quyết là một chỗ phải sửa.
- Luật ngày hiệu lực: thay đổi có ngày hiệu lực không viết như đang áp dụng trước ngày đó. Lời chủ dặn "báo khách" là một việc ở phần B cho người đang trực tin nhắn, hạn là ngày hiệu lực, câu ghi "từ <ngày>" và "chỉ gửi từ <ngày>" khi chủ chưa nói báo trước; chưa rõ thì thêm dòng "hỏi chủ".
- Luật lời nhận làm: lời nhận làm ("chị xếp người", "em gửi sau") chưa có tin xác nhận xong là việc còn mở ở phần B và vào sổ việc mở, không xếp phần D, không viết "đã xếp".
6. Luật tin tiền: việc tiền mà tin không nêu số tiền thì cột kết quả xác nhận ở phần B ghi "số tiền chưa có trong tin", không bỏ ô và không đoán. Không bao giờ viết "đã nhận tiền" khi người giữ tiền chưa xác nhận; khách xin thông tin chuyển khoản thì câu trả lời chỉ ghi ai gửi (người được giao gửi thông tin chuyển khoản, tên trong bảng người phụ trách) và gửi riêng, vì thông tin chuyển khoản không đi qua AI; khách cần nhận hoàn tiền thì ghi "người giữ tiền sẽ liên hệ riêng để hỏi cách nhận", không mời khách gửi số tài khoản vào cuộc trò chuyện; không chép số tài khoản, số điện thoại, địa chỉ.
7. Phần C: đối chiếu sổ việc mở với tin hôm nay. Có bằng chứng xong thì ghi số tin. Việc im lặng quá 3 ngày chuyển "cần hỏi lại" kèm câu soạn sẵn theo bước 7, trừ việc tiền và việc có hạn chót: việc đó luôn có một dòng ở phần B (mức gấp "cao" nếu hạn đã quá), không chỉ liệt kê ở phần C. Việc có hạn chót là việc có ngày hoặc giờ cụ thể trong sổ hoặc trong tin; hạn chỉ có ngày thì lấy giờ theo mục 5c "Luật xếp thứ tự khách đang chờ"; lời "hôm nay phải chốt" không kèm giờ thì hạn là giờ đóng cửa hôm nay.
8. Bạn không gửi tin nào; mọi câu chỉ là bản soạn sẵn để người phụ trách tự gửi.
9. Nộp kèm bảng kiểm mục 5d "Bảng kiểm câu trả lời" của từng khách và ba kiểm cuối ở mục 5d.
10. Khi giờ tổng hợp muộn hơn giờ tối thiểu ở mục 5b "Kiểm tin giữa ngày", đầu bảng có mục "Việc phải xong trước giờ đóng ca", liệt kê từng việc ở phần B có hạn hôm nay kèm giờ hạn.
11. Trả về đủ mục đầu bảng (khi có) và phần A tới G theo mẫu, phần F ghi số tin từng phần và tin chưa xếp.
```

**Câu lệnh 2, sửa chỗ sót:**
```
Bảng còn sót: <dán: số tin chưa xếp, hoặc tên khách đang chờ mà phần A không có, hoặc tin trong nhóm nhắc tới khách>. Xếp lại các tin đó theo đúng luật của câu lệnh 1, thêm vào phần A hoặc B kèm câu trả lời soạn sẵn, rồi trả lại phần A, B và F đã sửa.
```

**Câu lệnh 3, viết lại câu trả lời:**
```
Câu trả lời cho <khách> chưa đạt ở ô: <tên cột của bảng kiểm mục 5d "Bảng kiểm câu trả lời">. Lý do: <ghi>. Điền lại ô đó trong bảng kiểm rồi viết lại câu từ bảng.
```

**Câu lệnh 4, bảng giữa ngày:**
```
Bạn là thư ký tin nhắn của công ty. Tôi gửi: tệp thư ký, sổ việc mở và tin mới từ lần chép trước tới giờ. Chỉ trả về bảng giữa ngày theo mẫu, gồm hai phần: (1) khách đang chờ trả lời, định nghĩa và xếp theo câu lệnh 1 (điểm 2 và điểm 3), mỗi khách một dòng bảng kiểm mục 5d "Bảng kiểm câu trả lời" rồi một câu trả lời soạn sẵn viết từ bảng, theo điểm 5 và điểm 6 của câu lệnh 1; (2) việc có hạn chót trong ngày hôm nay, từ tin mới và sổ việc mở, mỗi việc đúng một người phụ trách, giờ hạn và câu nhắc soạn sẵn. Bạn không gửi tin nào. Không lập các phần khác.
```

## 8. Công cụ

| Việc | Miễn phí | Lựa chọn thêm |
|---|---|---|
| Lập bảng tổng hợp, soạn câu trả lời | ChatGPT, Gemini hoặc Claude bản miễn phí | bản trả phí khi tin dài trên 50 tin một ngày |
| Chép tin | Zalo bản máy tính hoặc trên web, Messenger trên máy tính (chọn nhiều tin rồi chép) | không cần |
| Sổ việc mở | Google Sheets, Google Docs | phần mềm quản lý việc của công ty nếu đã có |
| Lưu tệp thư ký | thư mục trên máy, Google Drive | không cần |

## 9. Tiêu chí nghiệm thu và luật an toàn

**Tiêu chí nghiệm thu (chấm trên một ngày tin thật, từ 30 tới 50 tin):**
- Phần A có đủ mọi khách trong danh sách người trực tự đếm trước: 0 khách bị sót; phần F không còn tin chưa xếp; phần A đúng thứ tự bốn hạng theo mục 5c.
- Bảng giữa ngày có đủ khách đang chờ và việc có hạn trong ngày; không khách nào chờ quá một nửa ca làm mà chưa có câu trả lời.
- Mọi việc ở phần B có một người phụ trách cụ thể, một hạn và một kết quả xác nhận việc đã hoàn thành (hoặc ghi "chưa rõ" kèm việc hỏi lại người giao).
- Mỗi câu trả lời soạn sẵn gửi được sau khi sửa nhiều nhất một chỗ; không câu nào xác nhận đã nhận tiền khi người giữ tiền chưa kiểm.
- Bảng không chứa số tài khoản, số điện thoại, địa chỉ nhà; AI không gửi tin nào.

**Luật an toàn:**
- Không đưa vào AI: mật khẩu, mã xác thực, số tài khoản, số thẻ, ảnh chuyển khoản chưa che, giấy tờ tuỳ thân, lương từng người, số điện thoại và địa chỉ cá nhân của khách hay nhân viên.
- AI không đăng nhập Zalo hay Messenger thay người trực, không gửi tin, không thả cảm xúc, không xoá tin. Mọi tin gửi khách, nhắc nhân viên, trả lời nhà cung cấp do người phụ trách tự gửi.
- Tin tiền chỉ được đối chiếu bởi người giữ tiền, tự xem trong ứng dụng ngân hàng; AI chỉ nhận lại kết quả "đã nhận" hoặc "chưa nhận".
- Xoá tệp tin nhắn chép sau 7 ngày; sổ việc mở chỉ giữ tóm tắt việc, không giữ tin thô.

## 10. Lỗi hay gặp

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Chỉ chép tin khách, bỏ nhóm nhân viên | khách được nhân viên chép lại trong nhóm không ai trả lời | bước 2 "Chép tin trong ngày và che dữ liệu nhạy cảm" chép cả nhóm nội bộ |
| Khách hỏi hai lần bị ghi thành hai dòng thường | khách đã bực nhưng câu trả lời không xin lỗi | điểm 3 của câu lệnh 1 (khách hỏi lần hai): gộp một dòng, "hỏi lần 2", xin lỗi trước, xếp vào hạng 2 hoặc cao hơn theo mục 5c "Luật xếp thứ tự khách đang chờ" |
| Chỉ tổng hợp một lần cuối ngày | khách chờ cả ngày, việc có hạn trong ngày biết quá muộn | làm lần kiểm tin giữa ngày (mục 5b "Kiểm tin giữa ngày") |
| Giao việc cho "các em", "cả nhóm" | việc không ai làm | điểm 4 của câu lệnh 1 (phần việc cần làm): đúng một người theo bảng người phụ trách |
| Coi lời khách "đã chuyển khoản" là đã nhận tiền | trả lời khách "em nhận rồi ạ" khi chưa có tiền | người giữ tiền tự kiểm; câu trả lời chỉ gửi sau khi kiểm |
| Chép số tài khoản vào câu trả lời | số tài khoản đi qua dịch vụ AI | điểm 6 của câu lệnh 1 (tin tiền); người được giao gửi thông tin chuyển khoản gửi riêng, ngoài AI |
| Việc tiền im lặng bị cho là đã xong | khoản nợ khách hẹn trả biến khỏi bảng | việc tiền và việc có hạn chót luôn ở phần B tới khi có xác nhận |
| Câu trả lời hứa điều chính sách không cho | AI hứa giao hôm nay dù đã quá giờ nhận đơn | bảng kiểm mục 5d "Bảng kiểm câu trả lời", cột 4 và cột 5: nói rõ không được, vì sao, phương án thay thế có ngày giờ |
| Dùng thay đổi chưa tới ngày hiệu lực | báo khách món mới khi chưa bán | điểm 5 của câu lệnh 1 (thay đổi có ngày hiệu lực): không viết như đang áp dụng trước ngày đó; việc báo khách có một người và câu ghi "từ <ngày>" |

## 11. Thêm phạm trù chi tiết (Tài chính, Thị trường, Con người)

Ba quy trình chi tiết ([Tài chính](details-finance.md), [Thị trường](details-market.md), [Con người](details-people.md)) giữ nguyên bảy bước và lần kiểm tin giữa ngày ở trên, thêm một bảng riêng vào bảng tổng hợp. Luật chung cho cả ba:

- **Bảng tổng hợp chung đã chạy được:** chỉ thêm bảng riêng của phạm trù được chọn và một dòng vào câu lệnh 1; không viết lại các phần A tới G. Lần kiểm tin giữa ngày chỉ dùng bảng riêng khi phạm trù có việc có hạn trong ngày (khoản tiền hạn hôm nay, việc nội bộ hạn hôm nay).
- **Một tin, một chỗ chính:** mỗi tin có một phần chính A tới E để kiểm đếm (tin vừa tạo khách chờ vừa tạo việc thì ghi ở cả hai phần, phần phụ ghi "đã đếm ở phần A"); bảng riêng của phạm trù chỉ dẫn số tin, không chép lại nội dung.
- **Thiếu thông tin:** điều không có trong tin hay nguồn giá thì ghi "chưa có" hoặc "chưa rõ"; không tự đoán số tiền, người hay hạn.
- **Mỗi người chỉ thấy phần của mình:** bảng tiền chỉ người giữ tiền và chủ xem; bảng nội bộ nhân viên không gửi cho khách; câu trả lời khách không nhắc tới công nợ, lương hay chuyện nội bộ.
- **Chấm khi làm cả ba phạm trù:** chấm bảng chung theo mục 9 "Tiêu chí nghiệm thu và luật an toàn" trước, rồi chấm riêng thước đo của từng phạm trù trên cùng ngày tin.
