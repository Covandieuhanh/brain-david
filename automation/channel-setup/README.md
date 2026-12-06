---
description: "Quy trình thiết lập bộ nhận diện một kênh YouTube mới (mã B18): đo khán giả hình mẫu cùng thể loại trước, rút bảng tiêu chí, rồi làm kế hoạch sơ bộ, tên, tên định danh, mô tả, ảnh đại diện 800x800 và ảnh bìa 2560x1440 bằng trang HTML, mô phỏng cỡ hiện thật trước khi giao; David tự lập kênh và tải ảnh lên."
---

# Thiết lập bộ nhận diện một kênh YouTube mới (quy trình thiết lập kênh YouTube, mã B18)

Viết thành quy trình ngày 06/12/2026 từ lần làm có phiếu chấm đạt ngày 02–03/12/2026: kênh "4 phút mỗi ngày cùng David Cường" (dự án mẫu `~/Documents/1-career/youtube-channel-four-minutes-daily/README.md`, ngoài repo). Bài học chính của lần đó: tiêu chí phải lấy từ khán giả của hình mẫu cùng thể loại, và phải đo hình mẫu trước khi thiết kế, không sau.

## Khi nào dùng

- David có ý tưởng một kênh YouTube mới và nói "lập kênh", "làm ảnh đại diện, ảnh bìa cho kênh", "viết mô tả kênh".
- Làm lại bộ nhận diện của một kênh đã có mà chưa đạt tiêu chí khán giả.
- Kênh mạng xã hội khác (TikTok, Facebook) dùng cùng các bước, đổi quy cách ảnh theo nền tảng; riêng việc cài hồ sơ trên trang của nền tảng thì theo điểm chặn tài khoản ở mục "Điểm duyệt".

## Đầu vào

- Ý tưởng kênh: lời David trong sổ nhớ, ghi âm hay tin nhắn (mục đích, khán giả, nhịp đăng).
- Ảnh chân dung thật, sắc nét của David (đã tách nền nếu có). Không dựng ảnh đại diện từ ảnh mờ hay độ phân giải thấp; thiếu ảnh tốt thì báo David trước khi dựng.
- Bộ nhận diện hiện hành (`skills/brand-guide/README.md`, `skills/brand-guide/brand-tokens.json`); kênh thể hiện con người David thì xét ngoại lệ trong `knowledge-base/career-strategy.md` mục 4.1.

## Các bước

1. **Mở phiếu việc và thư mục dự án** ngoài repo (`~/Documents/1-career/<tên kênh bằng tiếng Anh>/`), vì ảnh và bản nháp là sản phẩm, không đưa lên repo.
2. **Đo hình mẫu cùng thể loại trước khi thiết kế** theo quy trình nghiên cứu hình mẫu (mã A8): các kênh cùng thể loại đang có kết quả, tới khi kênh mới không còn thêm điểm chung mới, không ít hơn 10 kênh, đo bằng `yt-dlp --flat-playlist -J` (lượt xem, bình luận, chia sẻ của từng video, độ dài video, cách đặt tiêu đề; số người theo dõi chỉ là bối cảnh, không phải bằng chứng, theo bản đồ hình mẫu điểm 8 "Bằng chứng là kết quả của chính sản phẩm"), chụp ảnh đại diện và ảnh bìa. Rút bảng tiêu chí từ khán giả (ảnh đại diện, ảnh bìa, tên, mô tả, tiêu đề, độ dài) vào bản đồ hình mẫu `knowledge-base/role-models/`.
3. **Viết kế hoạch sơ bộ:** mục tiêu, phạm trù (Tài chính, Thị trường hay Con người), khung một video, nhịp quay và đăng, cách đặt tiêu đề theo hình mẫu, mốc thử (ví dụ 30 ngày) và điều sẽ đo khi nhìn lại. Điểm khác hình mẫu mà chưa có bằng chứng thì ghi là "khác biệt chưa có bằng chứng, đo sau".
4. **Tên kênh, tên định danh, liên kết, từ khoá:** tên theo tiêu chí khán giả (thường là tên người hoặc ý tưởng kèm tên người); tên định danh đưa ba phương án theo thứ tự để David thử khi lập kênh.
5. **Mô tả kênh:** dưới 1000 ký tự, theo giọng David (`skills/video-production/brand-profiles/david-brand-voice.md`), nói người xem nhận được gì, đặt trong khối chữ để David dán nguyên văn; đếm số ký tự và ghi kèm.
6. **Ảnh đại diện:** trang HTML 800x800, mặt thật cười, nhìn thẳng, chiếm phần lớn khung tròn, nền một màu tách khỏi tóc trên cả giao diện sáng và tối; không đặt ký hiệu phụ vì ở cỡ nhỏ không thấy.
7. **Ảnh bìa:** trang HTML 2560x1440, chữ nằm trong vùng an toàn 1546x423 ở giữa, nhiều nhất hai cấp chữ (tên kênh và một câu). Ảnh nền do ChatGPT vẽ theo quy trình tạo ảnh (mã C3): lời giao ghi mục đích, phân cấp, bố cục theo vùng (vùng ghép chữ tối trơn), màu, "không có chữ", danh sách cấm; lấy ảnh về bằng `automation/image-tools/save-browser-image.py`. Ảnh nền đã có điểm nhấn thì không thêm ký hiệu kênh, để chỉ một điểm nhấn chính.
8. **Xuất ảnh** bằng Chrome chạy ẩn qua một script trong thư mục dự án (ví dụ `render-channel-images.sh`), ra PNG và bản JPG nhẹ dưới 6 MB.
9. **Mô phỏng cỡ hiện thật** bằng Python: ảnh tròn cỡ 200, 98, 48 điểm ảnh trên nền sáng và nền tối; ảnh bìa ở vùng hiện trên điện thoại và máy tính. Lưu vào `checks/`, tự xem từng ảnh.
10. **Chấm bảng tiêu chí khán giả** (cột: tiêu chí từ khán giả · bộ này · chấm), ghi vào `README.md` của dự án cùng thông tin điền khi lập kênh, mô tả nguyên văn, cách sửa và câu giao ChatGPT để vẽ lại.
11. **Giao David** bộ ảnh, mô tả, bảng chấm và danh sách việc David tự làm (lập kênh, chọn tên định danh, tải ảnh). Sau khi David lập kênh, AI mở trang kênh kiểm ảnh và mô tả khớp, ghi đường dẫn kênh vào `README.md` của dự án.

## Điểm duyệt

- Không có điểm duyệt kế hoạch bốn phần.
- Điểm chặn gửi tin, tài khoản và xoá: lập kênh, đổi tên định danh, tải ảnh và mô tả lên kênh là thao tác tài khoản, David tự làm hoặc AI hỏi trước từng lần.
- Tên kênh, màu chủ đạo và chữ ký nhận diện qua điểm duyệt thông tin về David trước khi dựng ảnh đại diện và ảnh bìa, để ảnh dựng một lần theo đúng giá trị David đã duyệt.

## Tiêu chí nghiệm thu

- Bảng tiêu chí rút từ các kênh hình mẫu (tới khi kênh mới không còn thêm điểm chung mới, không ít hơn 10 kênh) cùng thể loại, có ngày đo, nằm trong bản đồ hình mẫu; bộ nhận diện đạt mọi dòng của bảng, dòng khác biệt ghi rõ chưa có bằng chứng.
- Ảnh đại diện 800x800 và ảnh bìa 2560x1440 dưới 6 MB; chữ ảnh bìa nằm trong vùng an toàn 1546x423; mặt vẫn nhận ra ở cỡ 48 điểm ảnh trên cả nền sáng và tối.
- Mô tả dưới 1000 ký tự, đúng giọng David, không hứa điều kênh chưa làm; từng chữ tiếng Việt đã soát.
- Dự án có `README.md` đủ thông tin để AI khác dựng lại ảnh và mô tả mà không cần hỏi.

## Kiểm gì

- `python3 -c "from PIL import Image; print(Image.open('output/banner-2560x1440.png').size)"` ra đúng cỡ; `ls -l output/` thấy ảnh bìa dưới 6 MB.
- Ảnh trong `checks/` có bản ảnh tròn ba cỡ và hai bản vùng hiện của ảnh bìa.

## Lỗi hay gặp

- Thiết kế trước rồi mới đo hình mẫu: lần đầu phải làm lại cả ảnh đại diện và ảnh bìa. Luôn làm bước 2 trước bước 6.
- Ký hiệu phụ, cảnh nền trên ảnh đại diện: ở cỡ 48 điểm ảnh chỉ làm rối mặt; hình mẫu đều dùng nền một màu.
- Ảnh bìa nhiều cấp chữ: trên điện thoại chỉ còn dải giữa, chữ phụ bị cắt hoặc quá nhỏ.
