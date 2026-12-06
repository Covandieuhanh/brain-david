---
name: interface-design
description: Thiết kế giao diện web và ứng dụng web có thẩm mỹ phù hợp với nội dung và chức năng của từng trang. Skill chọn hướng thẩm mỹ theo việc người dùng tới trang để làm (quyết định mua, làm việc, đọc hiểu, hay thưởng thức), viết phiếu ý đồ trước khi viết kiểu dáng, đặt bộ màu, chữ, khoảng cách, chiều sâu, biểu tượng, trạng thái và chuyển động theo luật có số đo, rồi tự soát bằng ảnh chụp hai khung và sáu câu kiểm. Dùng khi David nói "làm giao diện", "làm đẹp giao diện", "giao diện này quá cơ bản", "thẩm mỹ chưa đạt", "thiết kế lại trang", "làm web", "làm app" có phần giao diện, hoặc khi bất kỳ quy trình nào tới bước dựng giao diện web. Trang cuộn có hiệu ứng thì dùng thêm skill scroll-page-design.
---

# Thiết kế giao diện web hợp nội dung và chức năng

Trước khi dùng skill này, AI đọc `skills/working-standards.md` (thói quen chung của mọi việc). Skill này là nguồn của hai thứ: cách xếp loại trang cho mọi giao diện web, và luật thẩm mỹ cho ứng dụng web cùng trang web không có hiệu ứng cuộn. Quy trình xây ứng dụng web (mã C5, `automation/app-build/README.md`) gọi skill này ở bước dựng giao diện.

**Khi làm trang cuộn có hiệu ứng** (trang có chuyển động gắn với vị trí cuộn, như cảnh đổi hay video tua theo cuộn; vài khối hiện dần khi cuộn tới không tính): xếp loại trang theo skill này, còn phiếu ý đồ, số hướng thẩm mỹ và cách hỏi đề bài theo skill làm trang cuộn; khi nào được dừng hỏi David vẫn theo danh sách "Chỉ dừng hỏi khi" trong `skills/working-standards.md`, skill làm trang cuộn chỉ quyết định nội dung và cách hỏi; điều chưa có trong đề bài mà không thuộc danh sách đó thì AI tự chọn theo mặc định của skill làm trang cuộn, và câu hỏi nào của skill đó không có mặc định (như chọn một thế giới liền mạch hay các cảnh tách biệt) thì AI tự chọn theo nội dung, ghi lý do trong phiếu ý đồ và nêu phương án còn lại khi giao; luật chữ, màu, khoảng cách, chiều sâu và chuyển động của trang cuộn cũng theo skill làm trang cuộn (`skills/scroll-page-design/SKILL.md` và `references/design-taste.md` của skill đó). Hai skill nói khác nhau về cùng một điểm của trang cuộn thì skill làm trang cuộn quyết định, trừ hai ngưỡng luôn theo skill này: khoảng cách dòng tiếng Việt và tương phản. Ở bước tự soát của trang cuộn, bốn phép kiểm của skill này vẫn áp dụng: chụp ảnh hai khung, kiểm khoảng cách dòng tiếng Việt, đo tương phản, soát độc lập. Tương phản của chữ trên nền chuyển động đo theo luật "Chữ nằm trên ảnh hoặc video" ở mục Màu: bắt buộc có nền đặc hoặc lớp phủ dưới chữ, và hai phép đo của luật đó phải đạt. Bộ kiểm lấy mẫu khung hình của skill làm trang cuộn vẫn chạy như skill đó quy định; trang chỉ đạt khi cả hai phép đo giới hạn và bộ kiểm đó cùng đạt. Các câu kiểm về dấu nhận diện và tên biến màu được thay bằng tiêu chí nghiệm thu của skill làm trang cuộn.

**Mục tiêu:** người dùng nhìn trang là hiểu trang dành cho việc gì và muốn dùng tiếp; David không phải nói "quá cơ bản" hay "quá thừa" sau bản đầu.

**Nguyên lý gốc:** thẩm mỹ đi sau chức năng. Việc người dùng tới trang để làm quyết định trang được phép nổi bật tới đâu. Cùng một công ty, trang giới thiệu và ứng dụng làm việc cần hai hướng thẩm mỹ khác nhau; chọn hướng theo từng trang, không theo công ty.

## Bước 0. Học từ hình mẫu trước khi dựng

Theo luật học từ hình mẫu trong `AGENTS.md`: trước khi xếp loại trang, AI tra `knowledge-base/role-models/` tìm hình mẫu là sản phẩm thật cùng loại sản phẩm và cùng nhóm người dùng, đủ số lượng theo cây quy trình (ít nhất năm, việc lớn ít nhất mười); chưa đủ thì làm theo quy trình nghiên cứu hình mẫu (mã A8). Trong skill này, việc lớn là giao diện mới hoặc làm lại toàn bộ của sản phẩm có từ ba màn hình chính trở lên. AI chụp màn hình chính của từng hình mẫu vào thư mục dự án và ghi điều học được về bố cục, cách xếp thông tin, cách dùng màu. Khi skill được gọi từ quy trình xây ứng dụng web (mã C5), bước chụp hình mẫu của quy trình đó thay cho bước này nếu đạt cùng số lượng hình mẫu.

## Bước 1. Xếp trang vào một trong bốn loại

| Loại trang | Người dùng tới để | Ví dụ | Thẩm mỹ thể hiện ở đâu | Chuyển động |
|---|---|---|---|---|
| Thuyết phục | quyết định và hành động | trang giới thiệu, bảng giá, trang đăng ký | được nổi bật, có quan điểm riêng; màu được chiếm mảng lớn; phần mở đầu nói rõ lời mời và có sẵn nút hoặc biểu mẫu dùng được ngay | trang có một chuỗi chuyển động chính được dàn dựng kỹ, không lặp hiệu ứng hiện dần ở mọi khối |
| Làm việc | hoàn thành một việc | ứng dụng, bảng điều khiển, trang quản trị | chính xác và tiết chế: lưới thẳng hàng, khoảng cách đều, thang chữ thật, thứ bậc rõ, một dấu nhận diện riêng | chỉ phản hồi nhanh cho thao tác; không dàn dựng lúc mở trang |
| Đọc hiểu | hiểu một nội dung | tài liệu, bài viết, hướng dẫn | cấu trúc và chữ: dòng dài 45 tới 75 ký tự, tiêu đề phân cấp rõ | gần như không có chuyển động, chỉ phản hồi khi bấm |
| Thưởng thức | ở trong tác phẩm | bộ sưu tập, trang trưng bày | tác phẩm dẫn dắt, khung giao diện lùi lại | theo nhịp của tác phẩm |

Trang loại Làm việc ít hiệu ứng nhưng vẫn phải đẹp: đẹp nhờ chi tiết, không nhờ hiệu ứng.

Một sản phẩm có nhiều loại trang thì mỗi trang theo loại của mình. Một trang có hai tính chất (ví dụ vừa làm việc vừa đọc) thì xếp theo việc chính của màn hình đầu tiên người dùng thấy, trên thiết bị người dùng dùng nhiều nhất; chưa biết thiết bị thì lấy khung máy tính. Ví dụ: trang đăng nhập của một ứng dụng là nơi duy nhất trong ứng dụng được mang chất Thuyết phục (một mảng màu lớn, một câu nói lời hứa của sản phẩm).

## Bước 2. Viết phiếu ý đồ trước khi viết kiểu dáng

Phiếu ý đồ ghi ở đầu tệp kiểu dáng (dạng chú thích) hoặc trong thư mục dự án, gồm sáu dòng:

1. **Ai dùng và lúc nào:** một người cụ thể trong một hoàn cảnh cụ thể (chủ tiệm xem điện thoại lúc nghỉ trưa khác với kế toán ngồi máy tính cả ngày).
2. **Việc chính họ cần làm trên trang:** một động từ.
3. **Cảm giác cần có:** ba tính từ, kèm một cặp đối chiếu để tránh từ chung chung (ví dụ "tập trung như bàn làm việc gỗ, không tập trung như buồng lái").
4. **Thế giới của nội dung:** ít nhất năm thứ thuộc về lĩnh vực của sản phẩm (đồ vật, chất liệu, nơi chốn) và ít nhất năm màu có thật trong thế giới đó. Bộ màu và tên biến màu lấy từ đây.
5. **Một dấu nhận diện riêng:** một thành phần chỉ sản phẩm này mới có, xuất hiện ở ít nhất năm chỗ trên toàn sản phẩm, không bắt buộc mỗi trang đều có (ví dụ thanh bốn bước của nền tảng Quản trị 4 bước, lặp lại thành bốn vạch nhỏ trong danh sách, dấu thương hiệu và trang đăng nhập). Sản phẩm chỉ có một hoặc hai trang thì dấu nhận diện xuất hiện ở ít nhất ba chỗ.
6. **Ba lựa chọn mặc định sẽ tránh:** ba thứ mà giao diện cùng loại nào cũng có và sản phẩm này không cần giống.

**Số hướng thẩm mỹ** theo luật ba hướng để chọn trong `skills/working-standards.md` mục "Trong lúc làm": giao diện mới hoặc làm lại toàn bộ thì AI viết ba phiếu ý đồ khác nhau thật sự (khác bố cục, phông chữ và tông màu) và dựng thử màn hình chính của từng hướng (mỗi loại trang của sản phẩm chọn đúng một màn hình đại diện để dựng thử: màn hình đầu tiên người dùng thấy trong loại trang đó, ví dụ ứng dụng có danh sách, chi tiết và biểu mẫu đều thuộc loại Làm việc thì chỉ dựng thử màn hình danh sách; sản phẩm có hai loại trang, như trang bán hàng và ứng dụng bên trong, thì có hai bộ ba bản thử); hướng đề xuất đứng đầu kèm lý do. AI tự chọn hướng đề xuất, dựng đủ các màn hình theo hướng đó, rồi giao kèm ảnh ba bản thử và lý do chọn; David muốn đổi sang hướng khác thì góp ý và AI dựng lại theo hướng đó, theo luật tài nguyên vào, kết quả ra (không dừng chờ chọn giữa chừng). Ba bản thử là màn hình chính dựng bằng mã giao diện với dữ liệu mẫu, nút và biểu mẫu chưa cần chạy, mỗi bản đạt đủ các tiêu chí áp dụng cho một màn hình trước khi đưa David: ảnh khung máy tính và khung điện thoại không vỡ, khoảng cách dòng tiếng Việt đạt, tương phản đạt, và các câu kiểm trả lời được trên ảnh của màn hình đó (che tên sản phẩm, đổi sang khuôn mẫu phổ thông, nheo mắt, và câu kiểm việc chính của trang Làm việc ở bước tự soát). Câu kiểm dấu nhận diện trên toàn sản phẩm, câu kiểm tên biến màu trong mã và các tiêu chí của toàn sản phẩm (mọi màn hình, chức năng, soát độc lập) làm trên hướng đã chọn. Sản phẩm có bộ nhận diện cố định màu và phông thì ba hướng khác nhau ở bố cục, cách trình bày nội dung chính và cách phối các màu trong bộ nhận diện.

**Khi chỉ cần một kết quả:** hướng đã được chốt (sửa lỗi hoặc chỉnh trong hướng đã chọn, David đã chỉ định mẫu hay hướng trong yêu cầu) thì AI làm một kết quả và ghi trong phiếu ý đồ vì sao không cần ba hướng. Trang cuộn có hiệu ứng thì số hướng theo skill làm trang cuộn. Màu chủ đạo, chữ ký nhận diện và tên sản phẩm vẫn do David chốt theo điểm duyệt chung.

**Khi sản phẩm đã có bộ nhận diện** (thương hiệu David Cường ở `skills/brand-guide/README.md`, hoặc bộ nhận diện của khách), thứ tự quyết định là:

1. Màu của bộ nhận diện thay cho phần màu của dòng "thế giới của nội dung" trong phiếu ý đồ; năm thứ thuộc lĩnh vực của sản phẩm vẫn phải ghi. Phông giao diện chọn theo người đọc trang (luật "Phông chọn theo người đọc trang" ở bước 3, mục Chữ); phông của bộ nhận diện chỉ dùng khi hợp với người đọc đó. Skill này không đổi màu chủ đạo hay chữ ký nhận diện của David; cần đổi thì hỏi David trước.
2. Mỗi màu của bộ nhận diện được gán vai theo tỷ lệ tương phản đo được trên nền thật, không theo tên gọi. Ví dụ với bộ nhận diện David Cường trên nền giấy `#F2EEE6`: màu cam `#D97757` đo được 2,70 trên 1, dưới cả ngưỡng 3 của chữ lớn, nên trên nền giấy này màu cam chỉ làm mảng màu, đường kẻ và hình trang trí không mang thông tin, không làm chữ nào. Nút có nền màu cam: chữ trắng trên nền cam đo được 3,12 trên 1 nên chỉ dùng cho chữ lớn; chữ mực `#111111` đạt 6,05 trên 1 nên dùng được cho chữ thường; nút có nền màu cam đặt trên nền giấy cần thêm viền mực hoặc đặt trên bề mặt khác để ranh giới nút đạt 3 trên 1. Trên nền khác thì đo lại (màu cam trên nền mực `#111111` đạt 6,05 trên 1, làm được chữ thường); màu mực nhạt `#7A716A` đo được 4,13 trên 1 nên chỉ dùng cho chữ lớn; chữ thường, kể cả nhãn phụ, dùng màu mực `#111111` hoặc một màu mực phụ đo đạt 4,5 trên 1.
3. Ứng dụng không tải được phông đã chọn (chạy trên máy, chính sách bảo mật nội dung chặn phông ngoài) thì dùng phông hệ thống gần nhất và ghi tên phông thay thế cùng lý do trong phiếu ý đồ; khi đưa lên máy chủ thì nạp phông đã chọn từ chính máy chủ đó.
4. Dấu nhận diện riêng của giao diện (mục dấu nhận diện riêng trong phiếu ý đồ) là một thành phần giao diện. Nó không thay và không sửa chữ ký nhận diện bằng chữ của David trên ảnh bài.

## Bước 3. Đặt hệ thống theo luật có số đo

**Màu**

- Bộ màu được chia theo vai trò thay vì chọn từng màu rời, gồm các vai: nền trang, bề mặt thẻ, mực (ba cấp: chính, phụ, mờ), hành động chính, màu nhấn, đường kẻ, và ba màu trạng thái (đạt, cảnh báo, vấn đề).
- Tỷ lệ khoảng 60 phần trung tính, 30 phần màu phụ, 10 phần màu nhấn, ước lượng bằng mắt theo diện tích trên ảnh chụp màn hình; đây là định hướng, không phải số phải đo. Một màu nhấn duy nhất, dùng có chủ ý; màu nhấn hiếm thì mới có lực.
- Trang Làm việc và Đọc hiểu: màu chỉ dùng để chỉ hành động, lựa chọn, trạng thái và vị trí. Trang Thuyết phục và Thưởng thức: màu được chiếm mảng lớn.
- Màu không được là cách duy nhất mang nghĩa: luôn đi kèm chữ, hình hoặc vị trí.
- Tương phản được đo ở trạng thái đứng yên của từng thành phần (thường, rê chuột, tiêu điểm, đang chọn); mỗi trạng thái đứng yên phải đạt ngưỡng. Khi đổi trạng thái mà màu chữ và màu nền đổi ngược chiều sáng tối (chữ sáng trên nền tối thành chữ tối trên nền sáng), đổi tức thời, không chuyển mượt, để không có lúc hai màu trùng nhau.
- Tương phản của chữ: mọi chữ thường, kể cả chữ trên nút, chữ mờ và chữ gợi ý trong ô nhập, ít nhất 4,5 trên 1 so với nền ngay dưới nó. Chữ lớn (từ 24 điểm ảnh CSS, hoặc từ 18,67 điểm ảnh CSS khi chữ đậm; điểm ảnh CSS là đơn vị đo của trình duyệt trong ngôn ngữ định kiểu trang web (Cascading Style Sheets, viết tắt CSS), không phải điểm ảnh vật lý của màn hình) ít nhất 3 trên 1.
- Tương phản của phần không phải chữ: biểu tượng mang nghĩa, viền ô nhập, dấu tiêu điểm và dấu trạng thái ít nhất 3 trên 1 so với màu liền kề. Đường kẻ chỉ để trang trí không cần đạt ngưỡng này.
- Chữ nằm trên ảnh, video hoặc nền chuyển động: đặt dưới chữ một nền đặc hoặc một lớp phủ có độ trong cố định. Nền đặc thì đo chữ với màu nền đó. Lớp phủ thì tính hai màu giới hạn: lớp phủ trộn trên nền đen `#000000` và lớp phủ trộn trên nền trắng `#FFFFFF` (mọi khung hình bên dưới đều cho màu nằm giữa hai màu này); chữ phải cùng sáng hơn hoặc cùng tối hơn cả hai màu giới hạn và đạt ngưỡng với cả hai. Cách này cho cùng một kết quả với mọi ảnh và mọi khung hình, không phụ thuộc cách lấy mẫu. Phép đo áp dụng cho lúc chữ đứng yên để đọc: trong thời lượng hiện hoặc ẩn (không quá thời lượng ở mục Chuyển động) không tính. Lớp phủ giữ độ trong cố định trong lúc chữ đứng yên.
- Chữ phụ trên nền màu thì pha từ chính màu nền đó, không dùng xám.
- Màu trung tính ngả nhẹ về màu chính (nền giấy ấm đi với mực xanh than), không dùng xám thuần.

**Chữ**

- Thang chữ theo một tỷ lệ: khoảng 1,2 cho trang dày thông tin, 1,25 cho đa số ứng dụng, 1,333 cho trang cần biểu cảm. Mỗi bậc tính thẳng từ cỡ gốc: cỡ gốc nhân tỷ lệ lũy thừa số bậc (bậc dưới gốc dùng lũy thừa âm), rồi làm tròn riêng từng bậc tới số nguyên gần nhất. Ví dụ với gốc 14 và tỷ lệ 1,25: 11, 14, 18, 22, 27, 34, 43. Một giao diện chỉ dùng những bậc nó cần (thường bốn tới sáu bậc) và ghi các bậc thành biến.
- Khi phân cấp chữ, đổi độ đậm và màu mực trước, chỉ tăng cỡ chữ khi độ đậm chưa đủ phân biệt. Trong cùng một cỡ chữ dùng ba cấp: giá trị đậm 600 màu mực chính, nhãn 500 màu mực phụ, ghi chú 400 màu mực mờ.
- Nhãn nhỏ viết hoa đậm, giãn chữ, cỡ 11 điểm ảnh CSS trên máy tính và 13 điểm ảnh CSS trên điện thoại. Tiêu đề lớn thu chữ từ âm 0,01 tới âm 0,03 lần cỡ chữ. Nội dung giãn dòng khoảng 1,5.
- Dùng ít họ phông nhất mà vẫn rõ thứ bậc: thường một họ có chân cho tiêu đề trang và một họ không chân cho phần còn lại. Phông phải có đủ dấu tiếng Việt; chụp thử một tiêu đề có dấu chồng ("Sắp xếp lại tủ sản phẩm") trước khi chốt.
- **Phông chọn theo người đọc trang**: trang cho khách hàng chọn phông theo người đọc (tuổi, thiết bị, thói quen đọc), không mặc định lấy phông ảnh của bộ nhận diện. Phông tiêu đề hẹp viết in hoa (Barlow Condensed trong bộ nhận diện) chỉ dùng cho ảnh bài, ảnh bìa và nhãn ngắn một dòng. Trang cho chủ doanh nghiệp Việt Nam dùng Be Vietnam Pro (thiết kế riêng cho tiếng Việt) cho cả tiêu đề và nội dung, tiêu đề viết thường như câu văn, phân cấp bằng cỡ và độ đậm.
- **Khoảng cách dòng giữ dấu tiếng Việt**: dấu trên của dòng dưới (Ấ, Ề, Ỗ) đâm vào dấu dưới của dòng trên (Ệ, Ặ) khi dòng quá sát. Tiêu đề cỡ từ 20 điểm ảnh trở lên giãn dòng ít nhất 1,2; chữ in hoa ở mọi cỡ ít nhất 1,4; mọi chữ ít nhất 1,15. Muốn tiêu đề trông chặt thì thu chữ (letter-spacing âm), không thu dòng. Công cụ `scripts/check-vietnamese-line-height.py` kiểm ngưỡng này; công cụ chỉ chặn vi phạm mới khi soát tệp vừa sửa; quy tắc chỉ có chữ số thì ghi chú `vietnamese-line-height: ignore`.
- Số liệu thay đổi (cột bảng, bộ đếm) dùng chữ số cùng bề rộng (`font-variant-numeric: tabular-nums`).
- Tiêu đề dùng `text-wrap: balance`, đoạn văn dùng `text-wrap: pretty`. Trên điện thoại chữ nội dung ít nhất 16 điểm ảnh; chữ phụ ít nhất 13 điểm ảnh. Văn bản dài giữ dòng 45 tới 75 ký tự trên máy tính; trên điện thoại dòng ngắn hơn là bình thường.

**Khoảng cách và bố cục**

- Một thang khoảng cách gốc 4 điểm ảnh, ghi thành biến, áp dụng cho khoảng đệm, khoảng hở và lề; không dùng số lẻ ngoài thang cho ba thứ đó. Bề rộng cột, độ dày viền và cỡ biểu tượng không buộc theo thang.
- Nhóm bằng khoảng cách trước khi thêm khung: trong nhóm thì sát, giữa các nhóm thì thoáng, phía trên tiêu đề rộng hơn phía dưới.
- Mỗi màn hình có một thành phần chính để mắt người dùng nhìn vào trước. Phần đang cần người dùng làm được đánh dấu bằng màu nhấn.
- Trang chi tiết của ứng dụng có thông tin tóm tắt đi kèm (người, hạn, tiến độ) thì chia hai cột: cột chính là nội dung, cột bên khoảng 270 tới 280 điểm ảnh là phần tóm tắt. Trang chi tiết không có phần tóm tắt thì giữ một cột. Hai cột chuyển thành một cột khi cột chính còn hẹp hơn khoảng 640 điểm ảnh CSS.
- Thẻ chỉ chứa biểu mẫu rộng tối đa khoảng 760 điểm ảnh; nội dung không kéo giãn hết màn hình rộng. Các ô nhập cùng hàng có cùng chiều cao.
- Không lồng thẻ trong thẻ. Không dựng cả trang bằng lưới các thẻ giống hệt nhau (biểu tượng, tiêu đề, đoạn chữ).

**Chiều sâu**

- Chọn một cách và giữ suốt: đường viền mảnh, hoặc bóng đổ nhiều lớp nhẹ. Không đặt viền một điểm ảnh dưới một bóng rộng.
- Bo góc: thẻ 12 tới 16 điểm ảnh, ô nhập và nút nhỏ hơn, nhãn trạng thái bo tròn hẳn. Góc ngoài bằng góc trong cộng khoảng đệm.
- Ô nhập có nền hơi khác bề mặt chứa nó, có viền riêng và viền tiêu điểm riêng.
- Không dùng viền dày ở một cạnh của hộp bo góc; dùng viền đủ bốn cạnh, nền pha màu, hoặc biểu tượng đứng đầu.
- Không dải chuyển màu chỉ để trang trí.

**Biểu tượng, người và số liệu**

- Biểu tượng vẽ bằng nét cùng một độ dày, lấy từ một bộ thật hoặc vẽ cùng một kiểu; không dùng ký tự hay biểu tượng cảm xúc thay biểu tượng.
- Chỗ hiện tên người trong danh sách, thẻ và trang chi tiết có ảnh đại diện (ảnh thật, hoặc chữ cái đầu trên nền màu dịu cố định theo tên); tên nằm giữa câu văn thì không cần.
- Số liệu đã có thì hiện bằng hình khi giúp đọc nhanh hơn: ô lọc có số đếm, vạch tiến độ trong danh sách, thanh tiến độ ở trang chi tiết. Không thêm biểu đồ nhỏ hay vòng tiến độ chỉ để trang trí.
- Con số chính thay đổi theo thời gian mà dữ liệu đã lưu lịch sử thì hiện kèm diễn biến gần đây; không thêm dữ liệu lịch sử chỉ để vẽ diễn biến.

**Trạng thái và điều khiển**

- Mọi thành phần bấm được có bốn trạng thái: thường, rê chuột, đang bấm, tiêu điểm bàn phím; trạng thái bị khoá chỉ cần khi luật nghiệp vụ có lúc không cho bấm thành phần đó. AI thiết kế trạng thái rỗng và trạng thái lỗi cho mọi vùng dữ liệu; trạng thái đang tải chỉ cần khi dữ liệu tải sau khi trang đã hiện (trang dựng xong trên máy chủ thì không cần). Trạng thái rỗng có biểu tượng và một câu nói rõ.
- Dùng điều khiển chuẩn của nền tảng (nút, ô chọn, bảng có tiêu đề cột); không tự chế điều khiển khi đã có loại chuẩn.
- Nút và điều khiển đứng riêng có vùng chạm trên màn hình cảm ứng ít nhất 44 × 44 điểm ảnh CSS , chặt hơn mức tối thiểu 24 × 24 của chuẩn tiếp cận; trên máy tính nút và ô nhập cao ít nhất 40 điểm ảnh CSS. Liên kết nằm trong câu văn giữ cỡ theo dòng chữ, không phải nới rộng.
- Không dùng hộp thoại nổi cho việc không cần ngắt người dùng.

**Chuyển động**

- Chuyển động phải giải thích một trạng thái, một quan hệ hoặc một thứ bậc; không có lý do thì bỏ.
- Thời lượng: phản hồi tức thì 100 tới 150 phần nghìn giây; đổi trạng thái thường 150 tới 300 phần nghìn giây; lớp phủ và đổi bố cục 300 tới 500 phần nghìn giây (trên trang Làm việc giữ ở 200 tới 300 phần nghìn giây); một lần xuất hiện có chủ ý 500 tới 800 phần nghìn giây, chỉ dùng trên trang Thuyết phục và Thưởng thức. Lúc biến mất nhanh hơn lúc xuất hiện.
- Dịch chỗ, phóng to hay thu nhỏ chỉ làm bằng `transform`; hiện và ẩn làm bằng độ trong (`opacity`); màu chữ và màu nền nằm dưới chữ đổi tức thời, không chuyển mượt, vì màu ở giữa hai trạng thái có thể không đạt tương phản (ví dụ chữ đổi từ #FF0000 sang #008800 trên nền đen, màu giữa chỉ đạt 2,745 trên 1); dấu tiêu điểm, dấu trạng thái và viền mang nghĩa (viền ô nhập, viền báo lỗi) cũng đổi tức thời vì cùng lý do; chỉ viền trang trí và màu nền không mang chữ được chuyển mượt trong thời lượng phản hồi tức thì; hiện và ẩn bằng độ trong dùng thời lượng theo mục đích ở dòng trên (phản hồi một thao tác thì 100 tới 150, lớp phủ và đổi bố cục thì theo khoảng thời lượng của lớp phủ, xuất hiện có chủ ý thì 500 tới 800 phần nghìn giây). Không chuyển động bề rộng, chiều cao, lề. Nút khi bấm thu nhỏ còn 0,97 tới 0,98.
- Thao tác lặp hơn một trăm lần mỗi ngày thì không có chuyển động.
- Luôn có đường cho người tắt chuyển động (`prefers-reduced-motion`): bỏ mọi dịch chỗ, phóng to và thu nhỏ; giữ đổi độ trong và đổi màu theo đúng luật ở trên (cặp màu có chữ vẫn đổi tức thời).

**Khung hẹp**

- Làm lại trải nghiệm cho điện thoại, không thu nhỏ bản máy tính. Ứng dụng có từ ba khu chính trở lên thì điều hướng chính xuống thanh dưới có biểu tượng; trang đọc một bài hoặc trang giới thiệu giữ thanh trên gọn.
- Bảng trên khung hẹp: mỗi dòng đọc độc lập (danh sách việc, danh sách người) thì đổi thành danh sách có nhãn từng dòng; người dùng cần so sánh giữa các cột (bảng giá, bảng số liệu) thì giữ bảng, cho cuộn ngang và ghim cột đầu. Bảng vừa có thao tác trên từng dòng vừa có cột để so sánh thì chọn theo tác vụ người dùng làm nhiều nhất trên điện thoại: thao tác từng dòng thì đổi thành danh sách, so sánh thì giữ bảng.
- Cột bên trên khung hẹp: tóm tắt ngắn (cao không quá khoảng 120 điểm ảnh) thì thành một dải gọn phía trên nội dung; dài hơn thì nằm sau phần người dùng cần thao tác, để việc chính không bị đẩy xuống.
- Không ẩn thông tin trên khung hẹp; đổi cách xếp (ví dụ nhãn của thanh tiến trình chuyển xuống dưới vòng tròn).
- Không dựa vào rê chuột cho chức năng.

## Bước 4. Tự soát trước khi giao

1. **Chụp ảnh thật ở hai khung** cho mọi màn hình (mỗi trang có đường dẫn riêng và mỗi lớp phủ, hộp thoại) và mọi trạng thái chính, rồi tự xem từng ảnh: khung máy tính rộng 1.440 điểm ảnh, khung điện thoại rộng 390 điểm ảnh, và kiểm thêm trang không tràn ngang ở bề rộng 375. Lỗi trùng tên lớp, tràn chữ, lệch hàng chỉ thấy trên ảnh.
2. **Kiểm khoảng cách dòng tiếng Việt bằng hai phép, cả hai bắt buộc:** tệp lệnh đọc giá trị viết thẳng trong mã, và phép đo trên trình duyệt đọc giá trị thật sau khi tính biến (phần tử có chữ là phần tử có nút chữ con trực tiếp không rỗng, ô nhập và ô nhập nhiều dòng có giá trị hoặc chữ gợi ý, ô chọn `select` (đo trên chính ô chọn, không đo `option`), và nội dung do kiểu dáng sinh ra qua `::before`, `::after` khi `content` không rỗng (đo kiểu tính được của chính phần tử giả bằng `getComputedStyle(phần tử, '::before')`); với từng phần tử đó, lấy `getComputedStyle` chia khoảng cách dòng cho cỡ chữ; giá trị `normal` tính là chưa đạt và phải đặt giá trị số; tiêu đề nhận theo cỡ chữ tính được từ 20 điểm ảnh CSS trở lên, không theo tên thẻ; chữ in hoa nhận theo `text-transform: uppercase` hoặc theo nội dung có ít nhất một chữ cái và không có chữ cái thường nào; phần tử thuộc nhiều nhóm áp ngưỡng cao nhất trong ba ngưỡng của mục Chữ: chữ in hoa, tiêu đề, mọi chữ): `python3 -I skills/interface-design/scripts/check-vietnamese-line-height.py <tệp HTML hoặc CSS>` phải báo 0 vi phạm; trên ảnh chụp, xem kỹ mọi tiêu đề xuống hai dòng. Tệp trong repo còn được `automation/post-task-review.sh` kiểm khi vừa đổi.
3. **Đo tương phản bằng tệp lệnh,** không ước lượng bằng mắt. Chữ thường: `python3 -I skills/interface-design/scripts/measure-color.py "<màu chữ>" "<màu nền>"` cho mọi cặp chữ và nền, kể cả chữ trên nút, chữ mờ, chữ gợi ý trong ô nhập và số trên nền màu nhấn (ngưỡng mặc định 4,5 trên 1). Chữ lớn, biểu tượng mang nghĩa, viền ô nhập, dấu tiêu điểm và dấu trạng thái: thêm `--minimum 3`. Lệnh trả mã thoát 1 khi có cặp chưa đạt ngưỡng đã chọn. Lệnh chỉ đo màu đặc, nên chữ cần đọc ở lúc đứng yên không được có độ trong: không đặt `opacity` dưới 1 trên chữ hay trên bất kỳ phần tử cha nào của chữ, không dùng màu có kênh độ trong cho chữ và cho nền ngay dưới chữ; chữ mờ hay chữ phụ dùng một màu đặc nhạt hơn. Lý do: trình duyệt trộn cả nhóm phần tử có độ trong với nền phía sau, nên đo mã màu khai báo cho kết quả sai (chữ trắng độ đục 40% trên nền đen hiển thị thành #666666, chỉ đạt 3,657 trên 1, trong khi mã trắng khai báo cho 21 trên 1). Độ trong chỉ dùng trong thời lượng hiện và ẩn, và cho lớp phủ dưới chữ theo luật ở mục Màu.
4. **Sáu câu kiểm** (năm câu đầu cho mọi loại trang; câu kiểm việc chính, đặt cuối danh sách, chỉ cho trang Làm việc):
   - Che tên sản phẩm trên ảnh chụp giao diện đang soát, trang còn cho thấy nó thuộc lĩnh vực nào không?
   - Hình dung trang đổi sang khuôn mẫu phổ thông (nền trắng, phông hệ thống không chân, nút xanh mặc định, các thẻ giống hệt nhau): chỉ ra được ít nhất ba thành phần sẽ mất đi (ví dụ dấu nhận diện, cách xếp thông tin riêng, cách phối màu riêng, cặp phông có lý do) không? Phông do bộ nhận diện cố định không được tính vào ba thành phần. Thành phần trông y như cũ sau khi đổi là thành phần đang dùng lựa chọn mặc định.
   - Nheo mắt nhìn ảnh chụp màn hình: thứ bậc còn đọc được không, có thành phần phụ nào nổi hơn thành phần chính không?
   - AI có liệt kê được các chỗ dấu nhận diện xuất hiện trên toàn sản phẩm, đủ số ghi ở mục dấu nhận diện riêng của phiếu ý đồ (năm chỗ, hoặc ba chỗ với sản phẩm một hai trang) không?
   - Đọc to tên các biến màu: chúng thuộc về thế giới của sản phẩm này hay của bất kỳ dự án nào?
   - Với trang Làm việc: chỉ nhìn ảnh chụp màn hình đầu tiên, không cuộn, có nói ngay được việc chính của trang và phải bấm vào đâu không? Trang xử lý việc đang chờ thì việc chính là việc đang chờ người dùng, và khi không có việc nào chờ thì trạng thái rỗng nói rõ điều đó; trang tra cứu (danh bạ, danh sách) thì việc chính là ô tìm kiếm hoặc bộ lọc.
5. **Dấu hiệu giao diện làm theo mặc định, thấy là sửa:** một phông cho mọi thứ mà không có lý do; dải màu tím sang xanh; thẻ lồng thẻ; khối số lớn kèm nhãn nhỏ lặp thành hàng chỉ để trang trí; màn hình xám với đúng một màu nhấn và không có gì riêng; viền gắt; nhiều màu nhấn; trộn hai cách tạo chiều sâu; thiếu trạng thái; góc bo lớn trên thành phần nhỏ.
6. **Bộ chọn của lớp trạng thái** (`problem`, `result`, `current`, `done`) luôn viết kèm thành phần chứa nó, ví dụ `.part-card div.problem` thay cho `.problem`; bộ chọn chỉ có tên lớp trạng thái sẽ tô màu nhầm ở thành phần khác có cùng tên lớp (như `.way.problem`).
7. **Soát độc lập:** giao một AI khác người viết soát khác biệt mã và ảnh chụp theo bảng phân vai của đội AI (`automation/ai-team/README.md`): Codex trước; Codex hết hạn mức thì một tác tử Claude độc lập nhận cùng tệp yêu cầu. AI đang làm không gọi được cả hai thì làm theo bảng công cụ riêng của từng AI trong `AGENTS.md` (dòng tác tử phụ). Sửa tới khi lượt soát sau lần sửa cuối trả "Đạt".

## Giới hạn và điểm chặn

- Skill này chỉ lo phần trình bày: không thêm chức năng, không đổi luật nghiệp vụ (bài học "quá thừa" ở `automation/app-build/README.md`).
- Phông và hình ảnh tải từ bên ngoài phải kiểm giấy phép và chính sách bảo mật nội dung của ứng dụng; cách chọn phông khi không tải được phông của bộ nhận diện nằm ở mục "Khi sản phẩm đã có bộ nhận diện".
- Tên sản phẩm, màu chủ đạo và chữ ký nhận diện do David chốt.

## Tiêu chí nghiệm thu

Trang cuộn có hiệu ứng chỉ cần bốn tiêu chí: ảnh hai khung không vỡ, khoảng cách dòng tiếng Việt đạt, tương phản đạt, lượt soát độc lập cuối trả "Đạt"; phần còn lại theo tiêu chí nghiệm thu của skill làm trang cuộn. Mọi giao diện khác cần đủ các tiêu chí dưới đây.

- Có phiếu ý đồ sáu dòng, và giao diện khớp loại trang đã xếp (Thuyết phục, Làm việc, Đọc hiểu hoặc Thưởng thức).
- Ảnh chụp hai khung của mọi màn hình (mỗi trang có đường dẫn riêng và mỗi lớp phủ, hộp thoại) và mọi trạng thái mà màn hình đó thật sự có (ví dụ có dữ liệu, rỗng, lỗi, chờ người dùng; trang tĩnh không có trạng thái lỗi thì không phải dựng) không vỡ bố cục, không tràn chữ, không ẩn thông tin trên khung hẹp.
- Các câu kiểm áp dụng cho loại trang có bằng chứng đúng loại: câu che tên sản phẩm, câu khuôn mẫu phổ thông, câu nheo mắt và câu việc chính của trang Làm việc chỉ ra chỗ cụ thể trên ảnh chụp; câu dấu nhận diện có danh sách vị trí trên toàn sản phẩm; câu tên biến màu có đoạn trích tên biến trong mã.
- Khoảng cách dòng tiếng Việt đạt cả hai bằng chứng: tệp lệnh kiểm khoảng cách dòng báo 0 vi phạm, và phép đo trên trình duyệt bằng `getComputedStyle` cho mọi phần tử có chữ báo 0 vi phạm; không tiêu đề nào chồng dấu trên ảnh chụp.
- Mọi cặp màu đã đo bằng script và đạt: chữ thường (kể cả chữ trên nút) ít nhất 4,5 trên 1; chữ lớn và phần không phải chữ mang nghĩa ít nhất 3 trên 1.
- Chức năng không đổi: sửa giao diện có sẵn thì bài chạy thử của sản phẩm đạt từng điểm kiểm như trước khi sửa (đối chiếu danh sách điểm kiểm trước và sau, không chỉ đếm số); ứng dụng mới thì bài chạy thử trọn vòng của quy trình xây ứng dụng web (mã C5) đạt; bấm thử chỉ làm trên máy hoặc môi trường thử với dữ liệu mẫu, trên trang đang chạy thật AI chỉ mở liên kết điều hướng và xem, không làm thao tác nào thay đổi dữ liệu (gửi biểu mẫu, lưu, xoá, gõ vào ô tự lưu, gửi tin, thanh toán) và ghi "chưa xác nhận trên môi trường thử" cho từng thao tác đó; tiêu chí chức năng không đổi chỉ đạt khi mọi thao tác đã được xác nhận trên máy hoặc môi trường thử, nên khi chỉ có trang thật thì AI ghi tiêu chí này là chưa đạt và báo David cần một môi trường thử; sửa trang có sẵn chưa có bài chạy thử thì AI bấm thử từng liên kết, nút và biểu mẫu trước và sau khi sửa, ghi kết quả từng cái vào thư mục dự án; trang mới chưa có bài chạy thử thì AI bấm thử từng liên kết, nút và biểu mẫu trên trang, đối chiếu với kết quả mong đợi lấy từ yêu cầu ban đầu (liên kết điều hướng thì mở đúng trang đích) và ghi kết quả từng cái.
- Lượt soát độc lập cuối trả "Đạt".

## Trường hợp mẫu

Nền tảng Quản trị 4 bước (`~/Documents/1-career/four-steps-work`), loại trang Làm việc. Giao diện đạt gồm: biểu tượng nét, ảnh đại diện chữ cái, bốn ô lọc có số việc, bốn vạch tiến độ trong danh sách, thanh bốn bước nối mốc làm dấu nhận diện, cột bên ghi người, hạn và tiến độ, trang đăng nhập hai nửa, một màu nhấn vàng đồng chỉ cho điều đang chờ. Ảnh chụp ở `checks/screenshots/` của dự án. Diễn biến các bản thử nằm trong nhật ký thay đổi.

Nguồn đã học và nhật ký thay đổi: [references/changelog.md](references/changelog.md).
