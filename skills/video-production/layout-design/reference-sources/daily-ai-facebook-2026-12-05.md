---
description: "Phiếu học trang Facebook Mỗi ngày một AI (05/12/2026): sơ đồ toả nút từ tâm, thẻ đo tiến độ, số lớn kèm con dấu; ba hiệu ứng đã có mã theo màu cam mới, David duyệt 05/12/2026."
---

# Phiếu học video mẫu — trang Facebook "Mỗi ngày một AI" (05/12/2026)

> Claude điền theo quy trình học video mẫu. Ba hiệu ứng mới đã có mã và ảnh thử khung ngang, khung dọc; **David duyệt 05/12/2026 ("khá đẹp đấy", "học nhiều thì cần áp dụng được")**, nên đã vào kho đã duyệt và được chọn theo bảng 4c của `selection-guide.md`.

## 1. Nguồn
- Trang: "Mỗi ngày một AI" trên Facebook (David gửi liên kết chia sẻ ngày 05/12/2026). Loại: video dọc giải thích công cụ AI, người dẫn là nhân vật hoạt hình, khung 720×1280, mỗi video khoảng 50 giây.
- Reel đã học (mã reel trên Facebook): 945210138542230 (465 nghìn lượt), 1548312330440022 (203 nghìn lượt), 29531784059814146 (51 nghìn lượt); địa chỉ dạng facebook.com/reel/<mã reel>.
- Chỉ học nhóm dẫn đầu theo lượt xem trong trang: video 465 nghìn lượt, video 203 nghìn lượt, video 51 nghìn lượt. Bỏ các video từ 32 nghìn lượt trở xuống.
- Đoạn đã xem kỹ: cả ba video, bốn khung mỗi giây; tờ ghép khung để so bố cục.

## 2a. Vì sao mẫu này dễ hiểu (nguyên lý)
| # | Nguyên lý (tên ở `viewer-needs.md`) | Cái khó của người xem mà nguyên lý này giải | Thấy ở mốc | Nâng cấp thành phần đang có nào |
|---|---|---|---|---|
| 1 | Đúng lúc | Danh sách hiện một lần thì người xem không biết đang nói tới mục nào | video 203 nghìn lượt, giây 30–40, sơ đồ Internet → LinkedIn → Instagram → Reddit: mỗi nút nảy ra đúng khi được nhắc | cảnh toả nhánh đã có; sơ đồ toả nút là biến thể có biểu tượng trong ô và đường cong vẽ dần |
| 2 | Báo hiệu | Con số quan trọng lẫn trong lời nói | video 465 nghìn lượt, số giảm −9% → −57% → −70% kèm vòng loang; con dấu "Miễn phí", "1 lần duy nhất" | số vang đã có; số lớn kèm con dấu thêm lớp chốt ý bằng con dấu nghiêng |
| 3 | Tinh gọn | Khái niệm trừu tượng (bộ nhớ, giới hạn) khó hình dung | video 465 nghìn lượt, giây 2–4 và 22–26, thẻ giao diện "Bộ nhớ phiên trò chuyện 26%" có thanh đo | thẻ giao diện đơn giản, một thanh, một số |

## 2. Học được gì (chỉ phần trình bày)
| # | Điều học được | Ở mốc | Loại | Hợp với nội dung nào |
|---|---|---|---|---|
| 1 | Một ô tâm đặc màu nhấn, các nút toả ra theo đường cong, nút hiện từ nhoè sang rõ | video 203 nghìn lượt, giây 30–40 | bố cục, thứ tự hiện | một ý gốc nhiều trường hợp, nhiều nguồn, nhiều lựa chọn (2–6 mục) |
| 2 | Thẻ trắng có tiêu đề, số lớn đếm lên, thanh đo chạy theo số, chip cảnh báo trượt xuống, con dấu góc thẻ | video 465 nghìn lượt, giây 2–4 và 22–26 | bố cục, nhịp | thời lượng, tiến độ, tỉ lệ, mức đầy của một thứ |
| 3 | Số lớn đếm nhanh có nhoè chuyển động, vòng sóng loang, nhãn hiện dưới, con dấu nghiêng đập xuống cạnh số | video 465 nghìn lượt, giây 31–33; video 203 nghìn lượt, giây 6–8 | thứ tự hiện, nhịp | một con số then chốt cần người xem nhớ |
| 4 | Con dấu nghiêng −14 độ, phóng to 1,7 lần rồi đập xuống trong 6 khung, hai vòng viền | cả ba video | thứ tự hiện, nhịp | chốt một cụm ngắn: "miễn phí", "mỗi ngày", "duyệt" |

### Cấu tạo chuyển động theo khung hình

| Hiệu ứng | Mốc hoặc khung ở mẫu | Trước → đang chạy → sau | Chi tiết tái dựng | Điểm kích hoạt | Mã và bản thử |
|---|---|---|---|---|---|
| Sơ đồ toả nút | ô tâm vào trong 14 khung; mỗi đường vẽ trong 12 khung; nút rõ từ khung 8 tới khung 18 tính từ lúc nhắc | ô tâm nảy từ 0 lên đủ cỡ → đường cong bậc hai vẽ từ tâm ra → nút từ nhoè, cỡ 0,7 lên rõ, cỡ 1 | ô tâm màu nhấn có biểu tượng trắng và nhãn viên thuốc tối; nút là ô thẻ trắng có viền, bóng nhẹ; nhãn nút đặt phía ngoài, xa tâm, để đường nối không cắt chữ; vị trí nút theo góc cố định cho 2–6 nút | câu nhắc tới từng mục; ô tâm theo câu nêu ý gốc | `HubNodes` trong `src/custom/daily-ai-sample.jsx`; ảnh thử giây 76,3 và 83,6 trên tư liệu video "4 phút mỗi ngày" tập 1 (dự án `2026-12-04-four-minutes-day-1`) |
| Thẻ đo tiến độ | thẻ vào trong 14 khung; số và thanh chạy cùng lúc trong khoảng `duration` giây | thẻ trượt lên, cỡ 0,96 lên 1 → số đếm, thanh đầy dần theo tỉ lệ giá trị trên mức tối đa → chip cảnh báo trượt xuống, con dấu đập ở góc trên phải | thanh dải chuyển từ màu nhấn đậm sang màu nhấn; số dùng chữ tiêu đề, cỡ lớn | câu nói con số hoặc thời lượng | `MeterCard`; ảnh thử giây 187,9 và 190,6 |
| Số lớn kèm con dấu | số đếm trong 18 khung; vòng loang từ khung 4 tới khung 26; nhãn từ khung 14 tới khung 24 | số nhoè, nghiêng → chậm dần, rõ, thẳng → vòng loang mờ dần → nhãn hiện → con dấu đập ở góc trên phải số | độ nhoè và độ nghiêng giảm theo tốc độ đếm | câu nói con số; con dấu theo cụm chốt | `StampNumber`; ảnh thử giây 132,6 và 136,8 |

Đã xem: cả ba video. Chưa đối chiếu được: âm thanh đi kèm con dấu (mẫu có tiếng "cộp"), chưa thêm.

## 3. Không lấy
- Chữ số kiểu có chân nghiêng của mẫu: kho giữ Barlow Condensed và Be Vietnam Pro.
- Nhân vật hoạt hình dẫn chuyện ở nửa dưới: kênh của David dùng chính hình David.
- Nút theo dõi và ô gõ bình luận ở cuối video: kênh không dùng thẻ cuối.
- Màu, nền kem, bóng của mẫu: chỉ ghi làm tư liệu; mọi hiệu ứng vẽ theo bộ nhận diện chung, màu cam #D97757 và cam đậm #B85F42 lấy từ `src/library/design-tokens.js`.
- Thẻ trò chuyện giả lập và danh sách gạch bỏ: đã có kiểu tương tự trong kho (thẻ, đừng/hãy), không thêm.

Đã chọn ba hiệu ứng sơ đồ toả nút, thẻ đo tiến độ, số lớn kèm con dấu vì đây là ba kiểu lặp lại ở cả hai video dẫn đầu và hợp với nội dung giải thích của kênh "4 phút mỗi ngày".

## 4. Thêm vào skill
| Thành phần | Mới hay mở rộng | File | Dùng cho loại video |
|---|---|---|---|
| `HubNodes` | mới, biến thể của toả nhánh | `edit-video-by-style/assets/remotion-template/src/custom/daily-ai-sample.jsx`, đăng ký ở `src/custom/entry.js` | người nói, podcast; ngang và dọc |
| `MeterCard` | mới | như trên | như trên |
| `StampNumber` | mới, biến thể của số vang | như trên | như trên |

Cách gọi trong `scenes.js`: `{type: 'drawing', props: {drawing: 'HubNodes', keepCaptions: true, hub: {text, icon, at}, nodes: [{text, icon, at}]}}`; tham số đầy đủ ghi ở đầu từng hàm.

## 5. Đối chiếu với các chặn hiện có
| Thành phần | Mặt | Phụ đề | Dấu góc | Thanh thời gian | Vùng an toàn | Ngang | Dọc |
|---|---|---|---|---|---|---|---|
| `HubNodes` | cảnh toàn màn hình, không có mặt | giữ, không đè | giữ | giữ | đạt | đạt | đạt |
| `MeterCard` | như trên | giữ, không đè | giữ | giữ | đạt | đạt | đạt |
| `StampNumber` | như trên | giữ, không đè | giữ | giữ | đạt | đạt | đạt |

## 6. Giữ nguyên
Không sửa thành phần cũ nào; chỉ thêm một tệp và ba dòng đăng ký. Cùng đợt này đã soát màu: mọi hiệu ứng trong kho đã đọc màu cam từ `src/library/design-tokens.js`, không còn mã màu cam cũ #FF7A45 ngoài thư mục lưu trữ và sổ thay đổi.

## 7. Cần David quyết
- Duyệt ảnh thử ba hiệu ứng (khung ngang và khung dọc) để đưa vào kho đã duyệt và dùng từ tập 2 của kênh "4 phút mỗi ngày cùng David Cường".
