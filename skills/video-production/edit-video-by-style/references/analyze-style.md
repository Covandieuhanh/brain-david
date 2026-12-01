---
description: "Đọc video mẫu thành token phong cách (ngôn ngữ trình bày), không sao chép khung hình."
---

# Đọc video mẫu thành token phong cách

Mục tiêu không phải sao chép từng khung hình của mẫu, mà rút ra **ngôn ngữ bố cục và chuyển động** của nó để áp lên nội dung của David. Một người xem hai video phải thấy "cùng một nguồn duy nhất sản xuất", dù nội dung khác hẳn.

**Bộ nhận diện chung không đổi** (`../../asset-library/shared-identity.md` mục 0): mọi hiệu ứng và thành phần cố định vẽ theo một bộ lấy từ hình mẫu Sang Huỳnh (màu, font Barlow Condensed và Be Vietnam Pro, nét, bo góc, bóng, nền). Từ mẫu, Claude chỉ lấy bố cục, vị trí so với người, thứ tự hiện, chuyển động, nhịp, loại cảnh, mật độ; màu và font của mẫu ghi làm tư liệu. Hiệu ứng mới viết lại một lần trong kho, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng.

## Nhìn gì trong video mẫu

Xem `references/frame-sheet.jpg` (24 khung trải đều) để nắm nhịp, rồi các `khung-XX.jpg` để đọc chi tiết.
Cần thì cắt thêm khung ở mốc cụ thể: `ffmpeg -ss <giây> -i references/samples.* -frames:v 1 references/x.jpg`.

| Hạng mục | Câu hỏi | Ghi vào |
|---|---|---|
| Màu | Mẫu dùng nền tối hay sáng? (chỉ để chọn biến thể `channel` hay `sang-huynh-light`; số màu của mẫu chỉ là tư liệu) | biến thể `theme`, không sửa `COLORS` |
| Chữ | Cỡ tương đối, chữ hiện từng từ hay cả khối, chỗ nhấn ở đâu? (font cố định `HEAD` Barlow Condensed và `BODY` Be Vietnam Pro; từ nhấn là `HEAD` đậm màu nhấn gạch chân) | kịch bản cảnh |
| Thẻ | Thẻ đặt ở đâu, xếp các dòng thế nào, có nhãn nhỏ phía trên không? (bo góc, viền, bóng theo bộ nhận diện chung) | bố cục component |
| Chuyển động | Bật nảy (spring) hay trượt mượt? Nhanh (tối đa 8 khung) hay chậm? Chữ hiện từng từ, từng dòng hay cả khối? Có đường kẻ tự vẽ, số đếm chạy không? | `popSpring`, `ease`, thời lượng vào/ra |
| Loại cảnh | Có cảnh toàn màn hình không? Biểu đồ, sơ đồ, dòng thời gian, danh sách tick, so sánh 2 cột, ảnh dồn dập? | chọn loại cảnh / viết component mới |
| Vị trí | Lớp phủ đặt cạnh mặt, dưới mặt hay giữa? (dù mẫu thế nào, KHÔNG che mặt người nói — `face-position.sh` xử lý việc này) | bố cục component; vị trí từng cảnh = position.js |
| Mật độ | Trung bình bao nhiêu giây có một hiệu ứng? Bao nhiêu % thời lượng là toàn màn hình? | nhịp trong scenes.js |
| Âm thanh/nhịp cắt | Có nhạc nền, tiếng "whoosh"? Đặt ở đâu? | `layout-design/audio.md` (nhạc vẫn lấy kho kênh, khối 09) |

Transcript của mẫu (`references/transcript.srt`) giúp thấy hiệu ứng được gắn vào loại câu nào (con số, khẳng định, liệt kê).

## Viết `style.md`

Phải viết ngắn, cụ thể, đủ để người khác dựng lại:
```
# Phong cách: <tên gợi nhớ>
Biến thể: kenh (bộ tối) cho thẻ đè video · sang-huynh-sang cho màn đồ hoạ toàn màn hình
Tư liệu thẩm mỹ của mẫu (không dùng để vẽ): nền tối, nhấn cam, chữ cô đặc in hoa
Thẻ: đặt bên phải cạnh mặt, nhãn nhỏ phía trên, dòng kết "→ ..."
Chuyển động: spring nảy nhẹ, chữ trồi lên từng từ, biểu đồ tự vẽ, số đếm chạy
Cảnh hay dùng: thẻ số liệu/biểu đồ, chữ to nhấn ý, (không/ít) toàn màn hình
Mật độ: ~1 hiệu ứng / 10–12 s, toàn màn hình ≈ 25% thời lượng
```

## Font

Font cố định của mọi hiệu ứng là Barlow Condensed (`HEAD`, chữ to in hoa) và Be Vietnam Pro (`BODY`, chữ thường); không cài font phụ, không đổi font theo mẫu. Font của mẫu chỉ ghi vào phiếu học làm tư liệu. Khi chụp kiểm tra, luôn thử chữ có dấu chồng (Ở, Ữ, Ặ, Ễ) và dấu dưới (ạ, ợ, ụ).

## Khi mẫu khác hẳn template

Template chỉ là điểm xuất phát. Nếu mẫu dùng thứ template không có (ví dụ phụ đề chạy theo từng chữ, khung ảnh polaroid, nhãn dán emoji, hiệu ứng zoom vào mặt, chia đôi màn hình), Claude viết component mới trong `components/` (hoặc cảnh tự vẽ `drawing`, khối 07) theo bộ nhận diện chung, đăng ký trong `source.jsx` (TYPES), chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng.
Hiệu ứng tác động lên chính video gốc (zoom mặt, cắt nhịp, đổi màu) không làm bằng clip phủ được — làm trong `export-final.py` bằng filter ffmpeg (ví dụ `zoompan`/`crop` theo đoạn).
