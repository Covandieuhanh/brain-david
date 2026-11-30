---
description: "Nguồn học 12 kênh video dọc giải thích thành công (30/11/2026, đo bằng yt-dlp): hình chỉ hiện khi mang đúng ý đang nói — con số, so sánh, bước, bằng chứng, độ lớn. Mỗi cách kèm dấu hiệu nội dung để tự chọn và số đo giao diện."
---

# Phiếu học 12 kênh video dọc giải thích (30/11/2026)

> Yêu cầu của David 30/11/2026: *"mục tiêu của tôi luôn là làm sao để người xem dễ hiểu ý nhất, số liệu, hình ảnh, minh chứng hay motion đều chỉ là 1 trong số các lựa chọn phù hợp với chính nội dung đang nói đến để người xem dễ hiểu hơn thôi"*.
> Vì vậy mỗi cách dưới đây đi kèm **dấu hiệu nhận ra** trong lời và **không dùng khi**. Câu nói không có dấu hiệu nào thì giữ người nói và phụ đề.

## 1. Nguồn

- Gemini gợi ý danh sách ứng viên (30/11, phiên tạm); Claude tự đo lại mọi số liệu bằng yt-dlp ngày 30/11/2026 và loại kênh yếu.
- Mỗi kênh: lấy 12 Shorts gần nhất để tính trung vị lượt xem, chọn Short đứng đầu, tải 60 giây đầu ở 480p, trích lưới một khung mỗi giây, đếm số lần cắt cảnh trong 60 giây. Tệp tải về đã xoá sau khi học.

| # | Kênh | Short đã xem (mã) | Người theo dõi | Lượt xem Short đó | Trung vị 12 Shorts | Cắt cảnh trong 60 giây |
|---|---|---|---|---|---|---|
| 1 | Mrwhosetheboss (quốc tế) | `1xI_lsZ4sxI` "Which AI is smartest?" | 23,1 triệu | 46,5 triệu | 6,25 triệu | 19 |
| 2 | Mark Tilbury (quốc tế) | `zd1O7AdonNs` "How GTA 6 Could Save You $5,000" | 9,5 triệu | 10,5 triệu | 4,0 triệu | 17 trong 30 giây |
| 3 | Cleo Abram (quốc tế) | `R4viO9hnz8U` "What's In This Giant Hole?" | 9,12 triệu | 3,1 triệu | 1,0 triệu | 26 |
| 4 | Varun Mayya (quốc tế) | `K6MZWyuiEg4` "Someone Just Reverse Engineered TikTok" | 1,19 triệu | 253 nghìn | 144 nghìn | 2 (motion liền mạch) |
| 5 | Jeff Su (quốc tế) | `sfwax2dVPvI` "When to use ChatGPT, Gemini, Claude" | 1,96 triệu | 236 nghìn | 49 nghìn | 0 |
| 6 | Humphrey Yang (quốc tế) | `aihqwnZk-Zs` "What Is an ESPP?" | 2,1 triệu | 191 nghìn | 52 nghìn | 4 |
| 7 | Ali Abdaal (quốc tế) | `AMZ0uEmXXAk` "Skip, read or study" | 6,71 triệu | 104 nghìn | 21,5 nghìn | 0 |
| 8 | Alex Hormozi (quốc tế) | `hq79ROs2T_c` | 4,68 triệu | 156 nghìn | 16,5 nghìn | 18 |
| 9 | Codie Sanchez (quốc tế) | `ENpW-gCD3H4` "Finding a Dream Job in 2026" | 2,28 triệu | 148 nghìn | 17 nghìn | 13 |
| 10 | Matt Wolfe (quốc tế) | `LxKNPrXBuyU` | 1,04 triệu | 57 nghìn | 16 nghìn | 13 |
| 11 | Ngô Đức Duy, kênh Duy Thẩm (Việt Nam) | `8gi8lqHWqjo` thử FaceID trên iPhone gập | 2,22 triệu | 121 nghìn | 109 nghìn | 12 |
| 12 | Cường Mê AI (Việt Nam) | `xfh2W94v5WE` | 10,8 nghìn | 47 nghìn | — | 0 |

- **Đã loại:** Iman Gadzhi, Kallaway, Spiderum (không có mục Shorts); VIETSUCCESS (trung vị 406 lượt); Vật Vờ Studio (trung vị 5,45 nghìn); Ruri Ohama (khoảng 4 nghìn); Graham Stephan (video phản ứng, không phải giải thích).
- **Giới hạn:** chỉ xem 60 giây đầu của một Short mỗi kênh, xem theo khung hình, chưa nghe âm thanh từng video. Mẫu Việt Nam mới có hai kênh dọc; cần bổ sung khi học lần sau.

## 2a. Vì sao các kênh này dễ hiểu (nguyên lý)

| # | Nguyên lý | Thấy ở | Nối với luật có sẵn |
|---|---|---|---|
| 1 | **Hình chỉ hiện khi mang đúng ý đang nói**: con số, so sánh, bước, bằng chứng, độ lớn. Câu không có các ý đó thì chỉ có người nói và phụ đề | cả 12 kênh; Codie Sanchez và Ali Abdaal phần lớn là người nói | `skills/working-standards.md` mục 0.4 (phù hợp với nội dung là tiêu chí cao nhất), `selection-guide.md` bước 4a |
| 2 | **Bảng cộng dồn cho danh sách**: một bảng đứng yên, mỗi mục được nói thì thêm vào bảng, người xem luôn biết đã qua bao nhiêu và còn bao nhiêu | Ali Abdaal (bảng Skip · Read · Study), Mrwhosetheboss (bảng điểm), Matt Wolfe (danh sách việc đánh dấu) | bảng ghi chú chạy `NOTES`, `layout progress` |
| 3 | **Phép tính hiện từng bước theo lời**: mỗi con số được nói thì hiện một dòng, dòng cuối là kết quả | Mark Tilbury (chuỗi số mỗi cảnh một số), Humphrey Yang (thẻ hoá đơn "HOW IT WORKS") | `drawing BigNumber` (một con số) |
| 4 | **So sánh đặt cạnh nhau cùng lúc**: dấu đúng và dấu sai, thanh dài và thanh ngắn, giá gốc và giá sau giảm | Jeff Su (12/12 dấu đúng so với dấu sai đỏ), Humphrey Yang (giá thị trường so với giá của bạn) | `illustration versus`, `diagram columns` |
| 5 | **Bằng chứng được đánh dấu**: màn hình thật, bài đăng thật, đồ vật thật, có khung hoặc tô sáng đúng chỗ đang nói | Duy Thẩm (khung đỏ trên màn hình điện thoại), Matt Wolfe (thẻ trích bài đăng có tô sáng cụm then chốt), Mark Tilbury (máy tính bỏ túi thật) | `drawing Spotlight`, `diagram photo` |
| 6 | **Độ lớn lạ thì so với vật quen**: nam châm nặng bằng một chiếc máy bay 747 chở đầy khách | Cleo Abram | nguyên lý Lời kèm hình |
| 7 | **Thuật ngữ có lời giải nhỏ ngay dưới**: tên viết tắt mở ra thành chữ đầy đủ, khái niệm khó có một dòng giải thích nhỏ | Humphrey Yang (E·S·P·P thành Employee Stock Purchase Plan), Alex Hormozi (lời giải nhỏ dưới phụ đề) | phụ đề |
| 8 | **Nền trơn, ít màu**: mỗi kênh một nền và hai đến ba màu nhấn, nên mắt chỉ nhìn vào nội dung | Varun Mayya nền đen `#000000` (64 % diện tích), Jeff Su nền xám rất tối `#141414`, Humphrey Yang nền xanh lá `#387037` có lưới mờ | luật nền kênh (`brand-identity.md`) |
| 9 | **Hai nhịp khác nhau đều thành công**: kênh lan rộng nhất cắt cảnh mỗi 2–3 giây; kênh giải thích kỹ (Jeff Su, Varun Mayya) không cắt mà để sơ đồ chuyển động liền mạch | bảng số liệu mục 1 | chọn nhịp theo nội dung, không theo một khuôn |

## 2. Học được gì — kèm dấu hiệu để tự chọn

Số đo màu và font dưới đây chỉ là tư liệu: kho vẽ mọi hiệu ứng theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`asset-library/shared-identity.md` mục 0); từ nguồn này chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp.

| # | Cách | Dấu hiệu nhận ra (trong lời / hình gốc) | Không dùng khi | Loại | Số đo giao diện của mẫu |
|---|---|---|---|---|---|
| A | **Bảng cộng dồn** (Ali Abdaal, Mrwhosetheboss): tiêu đề bảng ở trên, các cột hoặc dòng trống sẵn, mỗi mục được nói thì bay vào đúng chỗ | lời liệt kê **ít nhất 3 mục cùng loại** được xếp vào nhóm hoặc được chấm điểm ("cuốn này nên bỏ qua, cuốn này nên đọc"; "AI này được 9 điểm") | mục chỉ nhắc lướt trong một câu · kể chuyện | lớp thông tin + thứ tự hiện | Ali Abdaal: bảng ở 0–30 % chiều cao, người ở dưới; bìa sách hiện cạnh đầu rồi bay vào cột |
| B | **Chuỗi phép tính** (Mark Tilbury, Humphrey Yang): mỗi con số được nói hiện một dòng, có vạch kẻ trước dòng kết quả | lời có **ít nhất 2 con số nối bằng phép tính** ("lương 120 nghìn, lấy 10 %, mỗi năm 12 nghìn") | chỉ một con số (dùng `drawing BigNumber`) | thẻ | Humphrey Yang: thẻ trắng chiếm khoảng 75 % chiều ngang, chữ số đen đậm nghiêng, dòng kết quả to hơn, nền xanh lá `#387037`; Mark Tilbury: số vàng to giữa khung, mỗi cảnh một số |
| C | **Lưới dấu đúng và dấu sai** (Jeff Su): ô vuông bo góc điền dần dấu đúng xanh, đặt trên bảng so sánh có dấu sai đỏ | lời **so một thứ với các thứ khác theo một tiêu chí đếm được** ("làm đúng cả 12 yêu cầu", "các mô hình khác bỏ sót") | so cảm nhận, không đếm được | sơ đồ | thẻ `#1f1f1f` bo góc trên nền `#141414`, rộng khoảng 75 % khung, ở 12–30 % chiều cao; nhãn chữ đơn cách viết hoa nhỏ màu xanh hoặc đỏ; số đếm "12/12" góc phải |
| D | **Thanh tiến độ so sánh** (Jeff Su): mỗi dòng một thanh và phần trăm, dòng cần nhấn đổi màu | lời có **2–4 con số cùng đơn vị cần so độ lớn** | con số không cùng đơn vị | sơ đồ | thanh xám trên thẻ tối; thanh của thứ được khen màu tím có độ chuyển; "VS" nhỏ giữa hai thẻ |
| E | **Ba đầu vào hội tụ thành một** (Jeff Su): ba ô biểu tượng ở trên, ba đường cong gặp nhau ở một nút, nút sinh ra kết quả bên dưới | lời "**gom A, B, C lại thành một**" | chỉ hai đầu vào (dùng `drawing GatherIn` có sẵn) | sơ đồ | đường cong mảnh màu xanh dương, vàng, tím; nút tròn viền xanh lá |
| F | **Hai chặng nối nhau** (Jeff Su): "chặng đầu" với công cụ A, "chặng cuối" với công cụ B | lời chia việc thành **giai đoạn trước và giai đoạn sau** có người hoặc công cụ khác nhau | quy trình nhiều hơn 3 bước (dùng `diagram chain`) | sơ đồ | như dòng C |
| G | **Thẻ giá trước và sau** (Humphrey Yang): thẻ "giá thị trường" rồi thẻ "giá của bạn", nhãn phần trăm giảm | lời có **giá gốc và giá sau ưu đãi**, hoặc trước và sau một thay đổi có số | không có hai con số | thẻ | thẻ trắng nhỏ bo góc, chữ đen nghiêng đậm |
| H | **Biểu đồ đường tự vẽ** (Humphrey Yang): trục Giá và Thời gian, đường vàng vẽ dần theo lời, vùng có gạch chéo cho phần chênh | lời kể **một con số thay đổi theo thời gian** ("lúc đầu 100, cuối kỳ 130") | không có diễn biến theo thời gian | sơ đồ | đường vàng, chấm tròn ở điểm đầu và cuối, vùng gạch chéo xanh nhạt, nền xanh lá có lưới |
| I | **Thẻ thông tin chồng cạnh đầu** (Humphrey Yang): tên công ty, con số hiện thành thẻ trắng nhỏ ngay cạnh mặt, thẻ sau chồng lên thẻ trước | lời nêu **tên riêng hoặc con số người xem cần nhớ** khi người nói vẫn trên hình | câu không có tên hay số | chữ cạnh người | thẻ trắng bo góc, có biểu tượng nhỏ bên trái, ở khoảng 65–70 % chiều cao, trên phụ đề |
| J | **Mở rộng chữ viết tắt / giải nghĩa thuật ngữ** (Humphrey Yang, Alex Hormozi) | lời có **chữ viết tắt hoặc thuật ngữ** người xem phổ thông chưa biết | thuật ngữ đã giải thích trước đó trong video | chữ | Hormozi: dòng chữ nhỏ ngay dưới phụ đề, cùng màu, cỡ khoảng một nửa |
| K | **Nhãn trên bộ phận và mũi tên chỉ** (Cleo Abram) | lời **gọi tên từng bộ phận** của một vật đang hiện trên hình | hình không có bộ phận rõ | minh hoạ | nhãn chữ trắng viết hoa có đường dẫn mảnh tới bộ phận |
| L | **So độ lớn với vật quen** (Cleo Abram) | lời có **con số lớn mà người xem khó hình dung** (tấn, ki-lô-mét, tỷ) và người nói đưa ra vật so sánh | người nói không đưa vật so sánh (không tự thêm lời) | minh hoạ | huy hiệu số đếm lên "179 TO 310 TONNES EACH" |
| M | **Thẻ trích bài đăng làm bằng chứng** (Matt Wolfe): ảnh chụp bài đăng thật, cụm then chốt được tô sáng, tên và ngày | lời **dẫn lời một người hoặc tổ chức có thật** và có ảnh chụp nguồn | không có nguồn thật để chụp | bằng chứng | thẻ nền sáng bo góc giữa khung, cụm then chốt tô vàng |
| N | **Màn hình thật có khung đánh dấu và nhãn bước** (Duy Thẩm) | quay màn hình điện thoại hoặc máy tính, lời nói **đúng nút, đúng chữ đang hiện** | màn hình không liên quan câu đang nói | bằng chứng | nhãn bước nền trắng chữ đen ở trên ("iOS 27.3 beta", "Giao diện", "Đã xong"); khung đỏ quanh chữ liên quan; dấu sai đỏ cho trường hợp thất bại |
| O | **Nút hành động sáng lần lượt** (Varun Mayya) | lời **kể một chuỗi hành động của người dùng** ("bỏ qua, xem hết, thích, bình luận, theo dõi") | không phải chuỗi hành động | sơ đồ | viên thuốc chữ trắng trên nền đen `#000000`, sáng lần lượt theo lời |
| P | **Từ khoá hoặc con số gõ ở trên, có gạch chân** (Cường Mê AI) | cụm có **con số hoặc chữ quyết định nghĩa** ("hơn một tỷ người") | câu không có chữ nặng hơn | chữ | chữ to ở phần trên khung, gạch chân; một chữ tô cam trong phụ đề |

## 2b. Về nội dung (của David, Claude chỉ ghi nhận — không đưa vào skill dựng)

- Kênh lan rộng nhất mở bằng một câu hỏi người xem tò mò ("AI nào thông minh nhất?", "trong cái hố khổng lồ này có gì?"), rồi trả lời bằng bằng chứng nhìn thấy được.
- Mark Tilbury biến một chủ đề người xem thích (trò chơi) thành bài học tiền bạc bằng một phép tính.
- Codie Sanchez diễn lại đoạn hội thoại có nhãn vai ("Nhân viên:", "Sếp:"), giúp người xem tự soi mình.

## 3. Không lấy

- Logo, màu nhận diện, phông chữ và giao diện riêng của từng kênh: chỉ học nguyên lý, bố cục và tỉ lệ; màu, font, nét, bo góc, bóng, nền theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh.
- Cắt cảnh mỗi 2–3 giây như Mrwhosetheboss, Mark Tilbury, Cleo Abram: họ có nhiều cảnh quay riêng cho từng ý; video người nói một máy của David không có nguồn hình đó, cắt nhanh sẽ giật.
- Dựng hình 3D (Cleo Abram): tốn công, không có trong kho.
- Hai người diễn hai vai (Codie Sanchez, Alex Hormozi): phụ thuộc cách quay, không phải hiệu ứng dựng.
- Tự thêm vật so sánh hoặc lời giải thuật ngữ mà người nói không nói: trái luật video đúng nguyên văn lời David.

## 4. Thêm vào skill

| Thành phần | Có sẵn hay chưa | Việc cần làm | Dấu hiệu ghi vào `selection-guide.md` |
|---|---|---|---|
| A · bảng cộng dồn | `NOTES`, `layout progress` có sẵn | dùng ngay; loại `listItem`, `recap` vẫn lưu trữ vì mã chưa đo theo mẫu | ít nhất 3 mục cùng loại được xếp nhóm hoặc chấm điểm |
| B · chuỗi phép tính | chưa có mã đúng mẫu (`card` lưu trữ) | viết lại `card` theo số đo Humphrey Yang trước khi dùng | ít nhất 2 con số nối bằng phép tính |
| C, D, E, F · sơ đồ tối | chưa có mã đúng mẫu (`diagram` lưu trữ); `drawing GatherIn` có sẵn cho hai đầu vào | viết lại `diagram` theo số đo Jeff Su trước khi dùng | so đếm được · 2–4 số cùng đơn vị · gom ba thành một · hai chặng |
| G, H · thẻ giá, biểu đồ đường | chưa có mã đúng mẫu | viết theo số đo Humphrey Yang | giá trước và sau · số thay đổi theo thời gian |
| I · thẻ cạnh đầu | `side-card` có sẵn | dùng ngay | tên riêng hoặc con số cần nhớ |
| J · giải nghĩa thuật ngữ | chưa có | thêm dòng nhỏ dưới phụ đề, chỉ khi người nói tự giải nghĩa | chữ viết tắt hoặc thuật ngữ được người nói giải thích |
| K, L · nhãn bộ phận, so độ lớn | chưa có mã đúng mẫu (`illustration` lưu trữ) | viết lại `illustration` theo số đo Cleo Abram trước khi dùng | gọi tên bộ phận · con số lớn có vật so sánh do người nói đưa |
| M · thẻ trích bằng chứng | `StitchLine` câu then chốt (mẫu The Diary Of A CEO), `diagram photo` lưu trữ | dùng câu then chốt cho lời dẫn; ảnh chụp nguồn thì chờ mã đúng mẫu | dẫn lời người hoặc tổ chức có thật kèm ảnh chụp |
| N · màn hình có khung | `drawing Spotlight`, `drawing TypedPrompt` có sẵn | dùng ngay | quay màn hình, nói đúng chỗ đang hiện |
| O · nút sáng lần lượt | chưa có | viết theo số đo Varun Mayya | chuỗi hành động của người dùng |
| P · từ khoá to | `highlights` trong phụ đề, `drawing BigNumber` có sẵn | dùng ngay | con số hoặc chữ quyết định nghĩa |

Loại cảnh đã có hình mẫu thật nhưng mã chưa viết lại theo số đo được chuyển từ danh sách lưu trữ sang mục "chưa đo mẫu" trong `archived-effects.json` (`diagram`, `illustration`, `card`); công cụ kiểm tra vẫn chặn tới khi mã đúng mẫu.

## 5. Đối chiếu chặn cũ

Phiếu này chỉ thêm tín hiệu chọn và ghi hình mẫu; chưa đổi mã cảnh nên mặt, phụ đề, dấu góc, thanh thời gian, vùng an toàn, khung ngang và khung dọc giữ nguyên. Khi viết lại mã theo mục 4, chụp kiểm cả năm điểm này ở khung dọc và khung ngang.
