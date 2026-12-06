---
description: "Bộ nhận diện chung của mọi loại video: vị trí, thành phần cố định, ngôn ngữ thiết kế."
---

# Bộ nhận diện chung — mọi loại video

**Mọi loại video có cùng tiêu chuẩn** (vị trí, thành phần cố định, ngôn ngữ thiết kế). Chỉ **cái gì, lúc nào** của motion graphics là được chọn theo loại video và theo từng cảnh; thẩm mỹ theo một bộ nhận diện chung (mục 0 "Một bộ nhận diện cho cả kho"). Nguồn code duy nhất: `brand-identity.js` (`frame(width, height)`), `corner-mark.jsx`, `timeline-bar.jsx`, `end-screen-body.jsx`, `design-tokens.js`, `brand.json`, `caption-styles.js`, `call-to-action.js`, `icons.jsx`. Mẫu 1 video, podcast, ghép vlog, highlight đều đọc ở đây.

## 0. Một bộ nhận diện cho cả kho — lấy từ hình mẫu Sang Huỳnh

**Căn cứ (chấm lại 06/12/2026 theo kết quả của chính sản phẩm):** video của kênh Sang Huỳnh có kết quả thấp (video ngắn trung vị khoảng 390 lượt xem, video dài khoảng 2,95 nghìn), nên hình mẫu này không còn là căn cứ từ người xem (`knowledge-base/role-models/2-video-content.md`, mục thumbnail và tiêu đề). Bộ nhận diện vẫn giữ nguyên vì là màu chủ đạo và chữ ký nhận diện David đã duyệt; đổi chỉ khi David quyết.

> "Về thẩm mỹ thì tôi chỉ cần duy nhất 1 thứ là người xem có thể nhận diện được dù xem video nào cũng là của cùng 1 người làm." — David

**Luật (nguồn duy nhất, các tệp khác chỉ trỏ về đây):** Mọi hiệu ứng trong kho dùng chung một bộ nhận diện lấy từ hình mẫu Sang Huỳnh:
màu, font, nét, bo góc, bóng, nền. Học từ hình mẫu khác thì chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp, rồi viết lại một lần ở kho theo bộ nhận diện này, chụp ảnh thử ở khung dọc và ngang, David duyệt rồi mới dùng. Bằng chứng về màu, nền, font từ hình mẫu đạt tiêu chí chọn theo kết quả (bản đồ hình mẫu điểm 8 "Bằng chứng là kết quả của chính sản phẩm") thì AI không tự áp dụng, nhưng phải trình David theo điểm duyệt thông tin về David. Khi dựng video, AI chỉ chọn trong kho đã duyệt, không đổi thẩm mỹ từng cảnh.

**Ngoại lệ duy nhất: clip sự kiện không lời (chuyến thăm, buổi gặp, hội ngộ; khuôn `event-highlight-template`) dùng biến thể thứ tư `event-gold` (vàng kim sang trọng): nền tối, chữ tiêu đề chuyển màu vàng kim viết bằng font Playfair Display (chữ có chân), vạch và chấm nhãn vàng kim; dòng phụ và nhãn nhỏ giữ Be Vietnam Pro. Mọi loại video khác, cùng phụ đề, dấu góc, thanh thời gian và màn chốt, vẫn dùng ba biến thể và hai font lấy từ hình mẫu Sang Huỳnh.** (David xác nhận hai lần ngày 02/12/2026: màu "Chỉ clip sự kiện", "Xác nhận"; font "Playfair Display", "oke".)

**Vì sao:** một bộ nhận diện duy nhất giúp người xem nhận ra video của David ở bất kỳ video nào; bộ nhận diện lấy nguồn gốc từ kênh Sang Huỳnh và đang áp dụng theo quyết định của David; nguồn gốc đó không còn là căn cứ từ người xem (xem đoạn "Căn cứ" ở đầu phần "Một bộ nhận diện cho cả kho"). Thẩm mỹ tự dựng hoặc phối nhiều bộ trong một video hay sinh lỗi nhỏ.

**Bộ nhận diện** (mã nguồn duy nhất: `design-tokens.js`; số đo gốc: `../layout-design/reference-sources/sang-huynh-claude-graphics-2026-11-07.md` mục "Giao diện đo"). Ba biến thể của cùng một bộ, Sang Huỳnh dùng cả ba:

| Biến thể (`theme`) | Dùng cho | Nền | Thẻ | Chữ | Chữ phụ | Màu nhấn |
|---|---|---|---|---|---|---|
| `channel` (bộ tối, mặc định) | thẻ đè lên video, màn chương, cảnh toàn màn hình tối, thành phần cố định | #111111 | #30302D | kem #F4F2EE | xám #B0B0AB | cam logo Claude #D97757 |
| `sang-huynh-light` (bộ sáng kem) | màn đồ hoạ toàn màn hình, người trong ô | kem #ECE9E5, nền giấy sáng giữa tối dần ra mép, lưới chấm rất mờ | trắng #FFFFFF | đen than #1C1B1A | #6E6A66 | cam logo Claude #D97757 |
| `sang-huynh-card` (bộ sáng dạng thẻ) | thẻ trắng đè lên video | không phủ nền, video giữ nguyên | trắng #FFFFFF | đen than #1C1B1A | #6E6A66 | cam logo Claude #D97757 |

- **Chuyển động:** một bộ luật cho mọi hiệu ứng, nguồn duy nhất ở đầu `motion.js` (hiện đặc, trượt ngắn, không mờ dần, không nhoè, không phát sáng; thẻ bo góc khoảng 3 % cạnh ngắn, bóng mềm lệch xuống, nền đặc). Số đo làm căn cứ: `../layout-design/reference-sources/motion-measurements-2026-12-06.md`.
- **Font:** `HEAD` là Barlow Condensed (chữ hẹp đậm, in hoa) cho tiêu đề và chữ to; `BODY` là Be Vietnam Pro cho chữ thường. Không có font thứ ba, trừ tiêu đề clip sự kiện dùng Playfair Display (ngoại lệ ở trên).
- **Từ nhấn:** cùng font `HEAD`, đậm 800, màu nhấn, gạch chân màu nhấn (`emphasisStyle` trong `word-reveal.jsx`); mỗi cụm chữ tối đa một chỗ nhấn.
  Không dùng chữ có chân nghiêng để nhấn.
- **Nét:** nét mảnh, đường nối và biểu tượng vẽ một màu theo chữ hoặc màu nhấn; khung người trong ô viền trắng dày khoảng 5 px ở khung 1080.
- **Bo góc:** thẻ bo mềm vừa phải, chip và viên thuốc bo tròn; không dùng góc vuông sắc lẫn bo tròn quá mức trong cùng một cảnh. Hình hoặc video trích ra để ghép chồng lên nhau luôn đặt trong khung bo tròn góc, có bóng nhẹ (David 05/12/2026).
- **Bóng:** bóng mềm, không viền cứng; bộ tối bóng đen đậm vừa, hai bộ sáng bóng nâu rất nhẹ (độ đậm ở khoá `shadowOpacity`).
- **Nghĩa màu:** xanh lục là "nên", đỏ là "tránh", dùng cho dấu tích và dấu gạch; hai màu này nằm ở khoá màu "nên" và khoá màu "tránh" trong `design-tokens.js`.
- **Màu nhấn khoá cứng:** Sang Huỳnh đổi màu nhấn theo từng video; kho khoá một màu nhấn duy nhất là màu cam của logo Claude #D97757 cho cả ba biến thể, màu nhấn đậm #B85F42 (David xác nhận hai lần ngày 05/12/2026), không đổi màu nhấn theo video.

Cách áp dụng:
1. Mỗi loại cảnh có một biến thể cố định (bảng `THEME_OF` trong `design-tokens.js`; loại không có trong bảng dùng `channel`). `props.theme` của cảnh trong khuôn dựng chung chỉ nhận ba tên `channel`, `sang-huynh-light`, `sang-huynh-card` (biến thể `event-gold` chỉ dùng trong khuôn clip sự kiện); công cụ `check-effects-have-models.py` chặn tên khác.
2. Thành phần cố định ở mục 1 (dấu góc, phụ đề, thanh thời gian, màn chốt) cũng vẽ theo bộ tối `channel` qua token. Intro và thumbnail có quy trình riêng nên giữ thiết kế đã được David duyệt.
3. **Học từ hình mẫu khác:** lấy bố cục, vị trí so với người, thứ tự hiện, chuyển động, nhịp; số đo màu và font của mẫu đó chỉ là tư liệu.
   Viết lại một lần trong kho theo bộ nhận diện này, chụp ảnh thử khung dọc và khung ngang, David duyệt rồi mới đưa vào danh mục dùng được.
4. **Giá trị của AI khi dựng là phân tích và chọn:** đọc nội dung đang nói, chọn hiệu ứng đã duyệt hợp với nội dung đó, đặt đúng lúc, đúng chỗ trống. Không đổi màu, font, nền của từng cảnh. Nội dung không có hiệu ứng đã duyệt nào hợp thì giữ người và phụ đề, không tự chế hiệu ứng mới.
   Mẫu đòi điều kiện mà cảnh không có thì chọn hiệu ứng khác.
5. Hiệu ứng tự chế không có hình mẫu nằm trong `../layout-design/archived-effects.json` và bị chặn cho video mới. **Ngoại lệ tạm:** video podcast (`edit-podcast`) giữ sơ đồ và minh hoạ hiện có cho tới khi học được mẫu podcast, nhưng vẫn vẽ theo bộ nhận diện này.

Sửa bộ nhận diện (màu, font) là sửa màu chủ đạo và chữ ký nhận diện: hỏi David trước, rồi sửa đúng một chỗ ở `design-tokens.js`.

**Khung dọc và ngang:** mỗi hiệu ứng trong kho có ảnh thử ở cả hai khung (`layout-design/sample-images/`). Hiệu ứng nào chỉ đạt ở khung ngang thì ghi ở khoá `chi_khung_ngang` của `layout-design/archived-effects.json`; `check-effects-have-models.py` chặn hiệu ứng đó trong video dọc.

## 1. Thành phần cố định (có ở mọi video)

| Thành phần | Khung dọc 1080×1920 | Khung ngang 1920×1080 | Code |
|---|---|---|---|
| Vùng an toàn | x 70–900, y 210–1420 (chừa nút, chữ của Reels/TikTok) | lề 5 % mọi phía (title safe SMPTE 90 %) | `frame().safe` |
| Dấu góc ● DAVID │ chủ đề (ô nền sẫm đặc `COLORS.surface`) | góc trên trái, top 228 | góc trên trái, top 54 (sát mép vùng an toàn) | `corner-mark.jsx`, `frame().brand` |
| Thanh thời gian (đã chạy · thanh · còn m:ss) | y 1386, cao 30 — chỉ video dọc dài | y 996, cao 30 (sát đáy, 92–95 % chiều cao) | `timeline-bar.jsx`, `frame().tl` |
| Phụ đề | luôn chạy, đáy ngay trên thanh thời gian (y 1374) | như dọc (y 982) | `caption-styles.js`, `frame().captionBottom` |
| Màn chốt (`callToAction`) | câu nguyên văn tối đa 55 ký tự, tick + "ting" | như dọc, ô video 50 % bề ngang, ẩn dấu góc | `call-to-action.js`, `action.jsx` / `show.jsx` |
| Thẻ cuối | không dùng ở video nào (David xác nhận hai lần 01/12/2026) | — | — |
| Màn kết YouTube (video dài) | — | 15–20 s, khung chừa 2 video + nút đăng ký | `youtube-end-screen.jsx` |

Chủ đề ở dấu góc: `project.topic` (1 video), `show.name` (vlog), tên chương trình (podcast), tên tập gốc (highlight).
Mẫu tiêu đề theo bộ nhận diện: nhãn nhỏ in hoa màu nhấn → chữ hẹp đậm in hoa màu chữ chính → dòng nhấn màu nhấn.

Luật kèm theo:
- **Không dùng logo nền tảng, không dùng nút phát đỏ** ở dấu góc, màn kết YouTube và lời kêu gọi; logo chỉ xuất hiện theo luật logo khi nhắc tên (`shared-rules.md` mục 4 "Hình").
- Mọi lớp phủ góc trên nằm **dưới** `brand.bottom` (`BRAND_BOT`); mọi lớp phủ đáy nằm **trên** phụ đề và thanh thời gian. Không dùng số vị trí của khung dọc cho khung ngang.
- **Video dọc ngắn** (Reels/TikTok/Shorts — dọc tối đa 90 s, mọi highlight khung dọc, podcast dọc trích ngắn): **không có thanh thời gian**; màn chốt hiện câu nguyên văn ngay trên khung hình (không thu nhỏ video), video kết thúc ở chữ cuối để tự lặp lại. Lý do: nền tảng đã có thanh riêng, "còn 0:20" và màn "hết rồi" khiến người xem lướt đi. Phần dẫn về bản đầy đủ / mời bình luận đặt ở caption và bình luận ghim. Công cụ tự nhận biết (`isShortVertical()` trong `brand-identity.js`, `SHORT_VERTICAL` trong `progress-bar.js`).
- Chỉ định thủ công: thanh thời gian `project.timelineBar` (mẫu 1 video, podcast). Không video nào có thẻ cuối (không thẻ nhận diện chủ đề kèm DAVID, không thẻ dẫn bản đầy đủ): video kết ở màn chốt nguyên văn; lời dẫn về bản đầy đủ chỉ nằm ở mô tả và bình luận ghim (David xác nhận hai lần 01/12/2026: "bỏ hết nhé. các loại video bây giờ đều chung 1 quy trình rồi mà").
- Highlight có thanh của cả tập gốc (`HIGHLIGHTS.bar`) thì thanh đó thay thế thanh thường, cùng vị trí.

## 2. Phần tự do (motion graphics)

Bố cục và hiệu ứng bên trong video (thẻ, chữ to, minh hoạ, sơ đồ, người vào ô, màn chương, điểm nhấn trên người…) được chọn theo nội dung, theo danh mục `../layout-design/layout.md`, chỉ trong kho đã duyệt và theo bộ nhận diện ở mục 0. Tự do về **cái gì, lúc nào**; không tự do về **vị trí các thành phần cố định** ở mục 1.

**Thẻ không hiện trước nội dung:** khung nền của thẻ vào cùng nội dung đầu tiên của nó; dòng, nhãn hay mục chưa được nói thì chưa chiếm chỗ, thẻ lớn dần khi dòng mới hiện; thẻ chỉ cao vừa phần đã có, không để khoảng nền trống chờ nội dung (David góp ý 01/12/2026: "nếu chưa cần đến thì đừng hiển thị trước … khung nền hiển thị trước bị thừa"). Code: `SideCard`, `PlainCard` trong `components/layout.jsx`; `GreetingCard`, `DarkColumn` trong `custom/sang-huynh-sample.jsx`.

**Đa dạng kiểu trong một video:** một video dùng nhiều kiểu trong kho đã phối theo bộ nhận diện; kiểu đã dùng ở đoạn mở đầu không lặp lại trong nội dung chính khi có kiểu khác hợp ý (David góp ý 01/12/2026: "trong kho thẩm mỹ còn rất nhiều kiểu mà sao toàn bộ video tôi thấy chỉ sử dụng 1-2 kiểu thôi").

**Chữ nhấn trên người nói** (`pow`, kể cả thẻ tiêu đề mở đầu): không chạm vào mặt, không dùng nền tối mờ phủ hình, vì chữ chồng lên mặt và nền đen mờ làm mất thẩm mỹ. Kiểu chuẩn là **nhãn dán**: mỗi dòng một nhãn đặc màu (dòng trước nền trắng chữ sẫm, dòng cuối nền màu nhấn chữ sẫm), căn đáy theo đáy dải phụ đề (lúc này phụ đề nhường), khối chữ nằm ở vùng ngực, bụng, xa cằm. Code: `Pow` trong mẫu ghép `show.jsx`.

## 3. Sửa bộ nhận diện

1. Sửa đúng một chỗ trong thư mục này (không viết số vị trí riêng trong mẫu dựng).
2. Chụp kiểm cả khung ngang lẫn dọc, mỗi loại một dự án đã duyệt: podcast ngang (`episode-becoming-a-trainer/2-full-version`), clip podcast dọc (`episode-becoming-a-trainer/3-highlights/clip-A`), video người nói ngang (`episode-focus/2-full-version`, `episode-daily-walking/2-full-version`), clip người nói dọc (`episode-*/3-highlights/clip-A` của 4 video cũ).
3. Push lên GitHub.

## 4. Còn thiếu (ghi lại để không quên)

- **Mẫu ghép khung ngang:** vùng an toàn, dấu góc, thanh thời gian, phụ đề, màn chốt (ô video 50 % bề ngang), `pow` (`x`) và thẻ `title` `over` đã kiểm ở highlight ngang `episode-marketing-pain-points-and-needs`. Thẻ địa điểm, thẻ tên vẫn đặt số theo khung dọc, chưa kiểm;
  khi làm vlog ngang đầu tiên thì chụp kiểm kỹ và sửa các thành phần đó theo `frame()`.
