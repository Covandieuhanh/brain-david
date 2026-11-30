---
description: "Nguồn học Ali Abdaal + Joseph Video Editing (10/11): kiểu trình bày, hiệu ứng."
---

# Ali Abdaal + Joseph Video Editing (học 10/11/2026)

David duyệt: "ok học đầy đủ đi, càng nhiều tài nguyên để tuỳ ý sáng tạo càng tốt". Từ lần này thẩm mỹ chỉ giữ **chữ ký nhận diện**
(`asset-library/shared-identity.md` mục 0); học cả nền, kết cấu, kiểu hình, chữ nhấn.

## 1. Nguồn (xem bằng bảng khung 3–6 s; phụ đề YouTube bị chặn 429 nên chưa nghe lời giải thích)
- Ali Abdaal — "Brutally Honest Advice About Productivity in 26 Minutes" (BNRfzI6E1Es), 0:00–4:00 · người nói ngang.
- Ali Abdaal — "How to Learn So Fast People Assume You're Naturally Gifted (with AI)" (szVXpM7VVMg), 0:00–5:00.
- Joseph Video Editing — "How to Edit VIRAL Talking Head Videos Using ONLY Claude! (New Minimal Style)" (g9xoKm5DEeU), 0:00–5:00.
- Joseph Video Editing — "17 Design Tips for Video Editors!" (Zgf3Fcrnq4E), cả bài.
- Joseph Video Editing — "How to Edit Premium YouTube Videos Using Opus 5.5!" (lyoEyYMU20Q), 0:00–6:00.
- File tải về đã xoá sau khi cắt khung.

## 2. Học được
| # | Điều học được | Nguồn | Loại | Thành phần |
|---|---|---|---|---|
| 1 | Tít to đứng giữa nền và người, đầu người che phần dưới chữ — chiều sâu | Ali 0:00 | bố cục, chiều sâu | **bỏ** (xem mục 3) |
| 2 | Bóng người một màu trên nền giấy, chữ phía sau | Joseph minimal 3:00–5:00 | nền, kiểu hình | **bỏ** (xem mục 3) |
| 3 | Mục lục 1-2-3 hiện dần cạnh người trong ô, mục cũ mờ | Ali 0:15–0:40 | thứ tự hiện | `layout` `contents` (có code) |
| 4 | Thanh tiến trình nối các mẹo, mẹo hiện tại sáng, thẻ tên mẹo | Ali (2) 0:00–3:00 | nối cảnh, nhịp | `layout` `progress` (có code) |
| 5 | Hình vẽ phấn ở mảng tối cạnh người, lớn dần suốt nhiều phút (đường cong → 1, 2, 3 → quy tắc 2 phút) | Ali 1:00–4:00 | bố cục, mạch hình | `layout` `beside-person` + `visual-thread.js` (có code) |
| 6 | Người làm mờ phía sau, đồ hoạ nổi giữa khung — không cắt hẳn sang nền khác | Joseph (cả 3 video) | nền | `backgroundStyle: 'blurred-person'` (có code) |
| 7 | Hai font: chữ thường + một từ nghiêng có chân màu nhấn ("You *won't* need") | Joseph minimal, 17 tips | chữ nhấn | `*từ*` → từ nhấn theo bộ nhận diện chung: chữ `HEAD` đậm, màu nhấn, gạch chân (có code; bỏ chữ nghiêng có chân) |
| 8 | Kết cấu giấy / hạt cho cảnh lắng | Joseph minimal | nền | `backgroundStyle: 'grain'` (có code) |
| 9 | Mỗi khung một tiêu điểm; tương phản bằng cỡ / màu / hình; màu 60-30-10 | Joseph 17 tips | nguyên tắc | câu soát ở khối 17 |
| 10 | Đặt chỗ: một vật thì giữa, vật + chữ thì mỗi thứ một bên; tâm khung dành cho người hoặc vật chính | Joseph 17 tips ("placing rules") | bố cục | đã khớp `person-space.js`, ghi để nhớ |
| 11 | Hàng nhãn viên thuốc có biểu tượng bật quanh người | Ali (2) 2:00 | bố cục | chưa code |
| 12 | Cảnh đời thường toàn khung + người nói ô nhỏ góc + chữ trích dưới trái | Ali 4:00+ | bố cục | chưa code (cần cảnh quay thêm) |
| 13 | Một đường kẻ chạy xuyên nhiều cảnh | Joseph minimal | nét riêng | chưa code (làm bằng `drawing` + `visual-thread.js`) |
| 14 | Ảnh tài liệu, tô màu dòng đang nói · trước / sau hai khung | Ali, Joseph | minh chứng | chưa code |

## 3. Không lấy
- **Chữ sau người + bóng người** (đã làm code rồi gỡ cùng ngày): David xem ảnh thử — "không cần, nhiều hiệu ứng quá bị rối, nhìn ảnh toàn lỗi"
  (người che mất chữ, mép tách người lem). Không thêm lại khi học mẫu sau.
- Cảnh màn hình ứng dụng gõ chữ giả lập (Ali (2)): chữ trên màn hình phải là lời David, không dựng lời giả.
- Số liệu lớn tự đặt ("4.5 billion tokens"): chỉ dùng số David nói.

## 4. Đối chiếu chặn cũ (đã chụp thử ngang `episode-five-money-principles` + dọc `episode-small-habits`, bản sao tạm)
| Thành phần | Mặt | Phụ đề | Dấu góc | Thanh thời gian | Vùng an toàn | Ngang | Dọc |
|---|---|---|---|---|---|---|---|
| `contents` | người trong ô | — | đạt | ô người chạm sát thanh (giống `person-box` cũ) | trong | đạt | đạt |
| `progress` | — | — | đạt | đạt | trong | đạt | đạt |
| `beside-person` | không đè ai (person-space.js); thiếu chỗ → `person-box` | — | đạt | đạt | trong | đạt | tự thành `person-box` |
| `backgroundStyle` | — | — | đạt | đạt | — | đạt | đạt |

**Kiểm không phá:** 10 cảnh cũ (6 ngang, 4 dọc) chụp bằng skill trước khi sửa và sau khi sửa: trùng từng điểm ảnh.
Chưa kiểm: render video thật có cảnh mới; vlog ghép và podcast chưa có các kiểu này.

**10/11/2026, sau khi David xem ảnh:** gỡ chữ sau người + bóng người (code `ChuSau.jsx`, `tach_nguoi.*`). Luật mới: hiểu hơn cầu kì — kho để chọn theo nội dung, không nhét hết vào một video (shared-rules §0).

## Giao diện đo (28/11/2026)

Số đo màu và font dưới đây chỉ là tư liệu: kho vẽ mọi hiệu ứng theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`asset-library/shared-identity.md` mục 0); từ nguồn này chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp. Các bảng giao diện riêng của Ali Abdaal và Joseph đã xoá khỏi `design-tokens.js`; tên trong cột đầu chỉ để tra lại số đo.

Đo từ khung hình gốc 720p (tải tạm để đo, đã xoá).

| Giao diện | Dùng cho | Số đo |
|---|---|---|
| `ali-giay` | `layout contents`, `layout progress` | nền giấy phẳng #FAF5F2, lưới ô vuông rất mờ; thẻ trắng #FFFFFF bo khoảng 36 px (khung 1080), không viền, bóng rất nhẹ; chấm số san hô #FF9868 số trắng; chữ có chân đậm đen #0E0E0E viết thường (máy không có font của mẫu: dùng Playfair Display 700); mục cũ không mờ; khung người bo góc viền xanh tím #505D91 với vòng sáng #BCC6ED. Thanh tiến trình: đường mảnh san hô, nút chưa tới trắng viền xám, tên ý trong thẻ trắng có nhãn viên thuốc san hô, dòng cuối màu nhấn |
| `ali-phan` | `layout beside-person` | nét phấn trắng vẽ thẳng lên mảng tối của video, không thẻ nền; chỗ nhấn phấn xanh bạc hà #66F2B6. Video của David không có tường tối: thêm mảng tối mềm hình bầu dục dưới hình vẽ để nét phấn nổi |
| `joseph-giay` | cảnh toàn màn hình `backgroundStyle: 'grain'` | giấy xám #DCDAD7 lấm tấm hạt sẫm, mực xanh coban #1B24B1 một màu, chữ đen than, chữ thường không in hoa |
| `joseph-mo` | cảnh toàn màn hình `backgroundStyle: 'blurred-person'` | người làm mờ phía sau, chữ trắng, nhấn xanh coban sáng #3B5BFF |
