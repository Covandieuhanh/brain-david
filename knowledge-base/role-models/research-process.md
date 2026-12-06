---
description: "Quy trình nghiên cứu hình mẫu (mã A8): nghiên cứu hình mẫu thành công cho một mục nhỏ trước khi làm (tới khi hình mẫu mới không còn thêm điểm chung mới, không ít hơn 5 mẫu, việc lớn 10), chọn mẫu theo đúng yếu tố cần học, đo chuyển động trên video, học trọn bản tốt nhất, chấm bằng mắt, bóc tách yếu tố tạo nên thành công, ghi bản đồ hình mẫu và nhật ký, đối chiếu và góp ý khi giao."
---

# Nghiên cứu hình mẫu (cây quy trình nghiên cứu hình mẫu (mã A8))

**Khi nào dùng:** quy trình gốc bước 2 tra [bản đồ hình mẫu](README.md) mà mục nhỏ của việc chưa có hoặc chưa đủ hình mẫu; David nói "nghiên cứu hình mẫu", "xem người ta làm thế nào", "học từ kênh lớn"; hoặc trước một sản phẩm mới (video kiểu mới, bài đăng kiểu mới, gói, chương trình, trang). Học một video cụ thể David gửi thì dùng skill `analyze-reference-video`; học để sửa skill theo số liệu kênh thì dùng `continuous-learning` Việc 2 (cả hai ghi kết quả vào cùng bản đồ này).

**Đầu vào:** việc cần làm và mục nhỏ tương ứng trong cây (mục 2 của README); chưa có mục nhỏ thì thêm.

## Các bước
1. **Xác định mục nhỏ, câu hỏi và yếu tố cần học:** việc này cần học điều gì cụ thể (độ dài, cấu trúc, nhịp, cách mở, cách bán, hiệu ứng…). Một câu hỏi một lần. Ghi rõ yếu tố cần học là loại tĩnh (màu, phông chữ, vị trí) hay loại chuyển động (hiệu ứng, chuyển cảnh, nhịp, hình vẽ diễn tả ý), vì loại yếu tố quyết định cách đo ở bước 3.
2. **Tìm nhiều mẫu:** tới khi thấy rõ điểm chung lặp lại và hình mẫu mới không còn thêm điểm chung mới, không ít hơn 5, việc lớn 10; trộn quốc tế và Việt Nam cùng lĩnh vực hoặc cùng nhóm khách hàng mục tiêu của David. Ưu tiên mẫu có bằng chứng kiểm chứng được:
   - Kênh video: liệt kê video bằng `yt-dlp --flat-playlist -I 1:10 --print "%(id)s|%(duration)s|%(view_count)s|%(title)s" "<kênh>/videos"`, rồi đo từng video định học bằng `yt-dlp --skip-download --print "%(id)s|%(view_count)s|%(like_count)s|%(comment_count)s|%(title)s" <đường dẫn video>`; chỉ học video có kết quả cao của chính video, không chọn vì kênh đông người theo dõi; video có kết quả cao nhưng kết quả đó không do yếu tố cần học tạo ra thì không chọn (luật hình mẫu điểm 8 "Bằng chứng là kết quả của chính sản phẩm", ví dụ video lượt xem cao nhờ khách mời mà gần như không có đồ hoạ thì không dùng để học đồ hoạ); tìm theo chủ đề: `yt-dlp --flat-playlist --print … "ytsearch10:<từ khoá>"`.
   - Bài đăng mạng xã hội: mở bài thật, ghi lượt bày tỏ cảm xúc, bình luận, chia sẻ của chính bài kèm ngày đo; bài có kết quả thấp thì ghi vào "không lấy" dù trang lớn tới đâu.
   - Sản phẩm, gói, chương trình: trang chính thức, giá công bố, số học viên, đánh giá công khai.
   - Web search cho số liệu chung; ưu tiên số đo trực tiếp hơn bài hướng dẫn.
3. **Xem đúng phần cần, tốn ít tài nguyên:** với video, người làm chỉ tải đoạn cần (`--download-sections "*0-100"`, 480p), xem bằng lưới mỗi giây một khung hình (`ffmpeg -i <file> -vf "fps=1,scale=192:-2,tile=10x10" -frames:v 1 <ra>.jpg`); đếm cắt cảnh khi cần nhịp (`select='gt(scene,0.3)'`). Yếu tố chuyển động thì đo trên đoạn video đang chạy, không đo trên ảnh tĩnh (luật hình mẫu điểm 9 "Đo đúng loại của yếu tố"): trích đủ khung hình của đoạn có hiệu ứng (`mkdir -p <thư mục> && ffmpeg -ss <giây bắt đầu> -t <độ dài> -i <file> -vf fps=30 <thư mục>/%04d.png`), rồi đo năm thứ: độ bo góc; đường cong chuyển động; thời gian hình hiện ra và tắt đi; hình hiện lệch bao nhiêu so với lời nói (so với bản chép lời có mốc thời gian); loại hình vẽ dùng cho từng dạng ý. Ảnh tĩnh chỉ dùng để đo màu, phông chữ và vị trí. Học xong thì người làm xoá file tải về.
4. **Bóc tách:** với mỗi mẫu, người làm ghi yếu tố tạo nên thành công (không phải hiệu ứng rời chỉ để trang trí); rồi tìm điểm chung của nhiều mẫu để loại cái sai. Thẩm mỹ và cách làm thì chọn một đến hai hình mẫu làm tốt nhất yếu tố đó, sao chép trọn rồi mới cải tiến (luật hình mẫu điểm 10 "Học bản tốt nhất"); phép đếm điểm chung không dùng để quyết định thẩm mỹ. Điểm riêng phù hợp với David thành điều cải tiến. Mẫu nào kém hoặc rối thì ghi vào "không lấy" kèm lý do.
5. **Ghi lại:** mỗi mẫu một dòng ở bảng mục nhỏ (file mục lớn), đổi trạng thái mục nhỏ trong README; một mục [work-log.md](work-log.md)
   (ngày, câu hỏi, số mẫu, kết luận, áp dụng vào đâu). Phiếu học dài để ở file nghiên cứu của skill liên quan, bản đồ đặt liên kết.
6. **Tìm quyết định đang dựa vào hình mẫu vừa chấm lại:** khi chấm lại một hình mẫu cho kết quả dưới trung vị kết quả của chính kênh đó (đo theo bản đồ hình mẫu điểm 8 "Bằng chứng là kết quả của chính sản phẩm"), người làm tìm trong toàn bộ bộ não các tệp nhắc tới hình mẫu đó (theo tên kênh và tên tệp số đo) và lập danh sách quyết định đang dựa vào nó. Trong cùng lượt trả lời, người làm đưa từng quyết định cho David chọn giữ hay đổi, kèm bằng chứng và đề xuất. Quyết định đang chờ được ghi vào mục việc chờ David quyết của báo cáo trạng thái.
7. **Áp dụng:** người làm đưa kết luận vào kế hoạch hoặc kết quả của việc. Đưa vào skill / luật thì tự sửa theo `continuous-learning`, báo sau, như mọi lần sửa skill.
8. **Đối chiếu khi giao:** 2–3 dòng "so với hình mẫu" trong tin báo cáo cuối: giống ở đâu, khác ở đâu, nên chỉnh gì tiếp.

## Điểm duyệt
Không có cho phần nghiên cứu và ghi bản đồ (phần chuẩn bị của việc chính). Đưa kết luận vào skill, luật: tự sửa, báo sau; liên quan tới thông tin về David: điểm duyệt thông tin về David.

## Tiêu chí nghiệm thu
- Mục nhỏ có đủ hình mẫu để hình mẫu mới không còn thêm điểm chung mới, không ít hơn 5 (việc lớn 10), mỗi dòng đủ bốn cột, có ngày đo, cột "Bằng chứng" ghi kết quả của chính sản phẩm được học; trạng thái mục nhỏ trong README đã cập nhật.
- Nhật ký có mục mới; file tải về đã xoá.
- Kết luận đã vào kế hoạch hoặc vào kết quả; tin bàn giao có 2–3 dòng đối chiếu.
- Hình mẫu chấm lại có kết quả dưới trung vị của chính kênh thì mọi quyết định đang dựa vào hình mẫu đó đã được đưa cho David chọn giữ hay đổi, và quyết định còn chờ có trong mục việc chờ David quyết của báo cáo trạng thái.
- Sản phẩm nhìn thấy được thì phiếu chấm có một dòng so bằng mắt: bản mới đặt cạnh hình mẫu tốt nhất và cạnh bản cũ cùng nội dung; bản mới không đẹp hơn bản cũ, hoặc không dễ hiểu hơn cho người xem, thì chưa đạt, dù số liệu đúng hết (luật hình mẫu điểm 11 "Tiêu chí nghiệm thu có chấm bằng mắt").

## Kiểm gì
- Bằng chứng thành công là kết quả của chính sản phẩm được học, đo bằng điều sản phẩm đó mang lại cho người xem: bài đăng đo bằng lượt bày tỏ cảm xúc, bình luận, chia sẻ của chính bài; video đo bằng lượt xem, bình luận, chia sẻ của chính video. Số người theo dõi của kênh, danh tiếng hay lời người thành công tự nói không phải bằng chứng; kênh lớn mà sản phẩm có kết quả thấp thì không học sản phẩm đó. Sản phẩm không phải nội dung (gói, chương trình, phần mềm) thì đo bằng điều người dùng nhận được và công khai được: số người mua, số học viên, doanh thu công bố, đánh giá của người dùng. Bằng chứng là số kiểm chứng được (có ngày, có cách đo), không phải cảm nhận.
- Hình mẫu được chọn theo đúng yếu tố cần học; yếu tố chuyển động đo trên video đang chạy; thẩm mỹ học từ một đến hai bản tốt nhất, không lấy từ phép đếm điểm chung (luật hình mẫu điểm 8 "Bằng chứng là kết quả của chính sản phẩm", điểm 9 "Đo đúng loại của yếu tố", điểm 10 "Học bản tốt nhất").
- Không sao chép nội dung, nhận diện, logo của người khác; chữ trên video vẫn là lời David.

## Lỗi thường gặp
- Một số kênh đổi tên đường dẫn (`@ten`): tìm lại bằng `ytsearch` theo tên kênh.
- Trang chặn công cụ tải tự động (bước xác minh chống bot, yêu cầu đăng nhập): người làm không vượt qua; dùng nguồn khác hoặc nhờ David.
