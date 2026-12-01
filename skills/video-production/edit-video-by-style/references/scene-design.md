---
description: "Thiết kế kịch bản cảnh motion graphics: chọn bố cục, cảnh minh hoạ theo lời."
---

# Thiết kế kịch bản cảnh

> Chọn bố cục theo `../../layout-design/` và khối 07 (bố cục tự cân, không con số bắt buộc). File này là bảng loại cảnh + props + cách
> trích chữ. Lớp chữ to / thẻ có câu trích dài là kiểu cũ — khung dựng tự đổi chúng thành toàn màn hình, không câu trích; cảnh mới ưu
> tiên `illustration`, `emphasis`, `layout`, `diagram`, `drawing`.

## Các loại cảnh có sẵn trong template

| type | Lớp | Dùng cho | props chính |
|---|---|---|---|
| `hook` | chữ (V4) | Thẻ tít 0–3 s — chỉ khi David yêu cầu (khối 06), chữ gọn, trọn ý, đúng lời | eyebrow, lines[2], accentLine |
| `lower` | chữ (V4) | Giới thiệu người nói khi họ tự nói tên | name, role |
| `illustration` | **toàn màn hình** | Mọi ý cần hình: biểu tượng vẽ động single / flow / versus / count / list + nhãn tối đa 3 chữ; phụ đề vẫn chạy (khối 07) | mode, items[{icon, at, label?, good?}], label, num |
| `emphasis` | **điểm nhấn trên người** | Câu then chốt / điểm chốt cảm xúc / lúc muốn người xem nhìn vào người nói (không zoom): làm tối viền, chữ nhấn tối đa 4 chữ trích lời hoặc biểu tượng nhỏ bật cạnh mặt (bên phía trống; khung dọc → dưới cằm). 2–5 s. Phụ đề vẫn chạy | text ('DÒNG 1\nDÒNG 2', dòng cuối màu nhấn), icon, at (giây bật), toi (true) |
| `listItem` | nhãn (V4) | Người nói ĐẾM ý (ít nhất 3): số tròn màu nhấn + cụm việc gọn, trọn ý, đúng lời, 2,5–4 s mỗi ý (học bác sĩ Tùng, HDK) | n, of (tuỳ chọn), text |
| `kinetic` | chữ (V4) | Một câu khẳng định then chốt, tối đa 5 từ/dòng, 2 dòng | lines[] (in hoa, có dấu chấm cuối tạo cảm giác chốt) |
| `action` | màn hành động (toàn cảnh) | Người nói nêu việc người xem làm được → biểu tượng vẽ dần trong vòng + ô tick bật lúc `doneAt` + NGUYÊN VĂN câu (`**cụm**` nhấn); phụ đề tạm ẩn. 1–2 / video, 3–5 s | icon, quote, quoteAt, doneAt, eyebrow (chỉ khi trích được) |
| `callToAction` | màn chốt (toàn cảnh, khoảng 4 s cuối MỌI video) | Video lùi vào khung bo góc phía trên + biểu tượng theo kiểu (tick nhỏ + tiếng ting sau 1,6 s) + câu chốt NGUYÊN VĂN câu David nói cuối video (khối 08); phụ đề nhường. Podcast: chỉ ô câu chốt giữa sân khấu | text, kind (comment · save · follow · share) |
| `card` | thẻ (V3) | Thông tin có cấu trúc. variant: `year` (mốc năm, đếm lùi), `job` (ảnh + tiêu đề), `marketing` (biểu đồ tăng), `years4` (số lớn + thanh tiến độ), `daily` (đồng hồ + nhãn), `steps` (danh sách tick theo lời; `n` = nhãn số tuỳ chọn), `early` (2 đường so sánh), `versus` (2 dòng trước/sau: rows[{tag,title,note,at,hi}]), `ages` (các mốc số bật lần lượt + nhãn gạch: ages[{v,at}], unit, pill, pillAt), `quote` (eyebrow + câu trích + footer) | eyebrow, title, footer, footerAt, ... |
| `montage` | toàn màn hình (V2) | Liệt kê nhanh nhiều thứ cụ thể có ảnh (nghề, địa điểm, sản phẩm) — mỗi mục ít nhất 1,3 s | eyebrow, items[{n,label,photo,at,kicker}], total (số đếm "n / total"), counter: false (bỏ số đếm khi chỉ 2–3 ảnh không phải danh sách) |
| `recap` | toàn màn hình | Tổng kết một con số lớn + các mục đã kể | jobs[], subtitle, subtitleAt |
| `converge` | toàn màn hình | Nhiều thứ → một điểm chung → các hệ quả | jobs[], mergeAt, outputs[{label,at}] |
| `master` | toàn màn hình | So sánh sâu-vs-rộng, một yếu tố đe doạ xuất hiện | masterAt, shallowAt, aiAt, replaceAt |
| `generations` | toàn màn hình | Các lớp chồng lên nhau (thế hệ, tầng, cấp độ) + chữ lớn cuối | eyebrow, layers[{label,at}], years, yearsAt, unit |
| `build` | toàn màn hình | Lộ trình từng bước dựng như tầng nhà (bước 1 = móng) | eyebrow, steps[{n,label,at}] |

Các variant/loại cảnh này sinh ra từ nội dung một video cụ thể. Video mới có nội dung khác thì tạo variant mới cùng ngôn ngữ thiết kế (ví dụ `card` variant `quote`, `stat`, `compare`, `map`; full-screen `timeline`, `checklist`, `versus`).
Đổi tên prop cho hợp nội dung — `jobs` chỉ là tên lịch sử, nghĩa là "các mục".

## Mở đầu 3 giây
Mở đầu: `../../shared-rules.md` mục 2 và khối 06. Khi David yêu cầu thẻ tiêu đề `hook`: `start: 0`, `end` ≈ 3 s (kết thúc ở chỗ ngắt câu gần nhất); `lines` = ý then chốt nhất viết gọn, trọn ý, chỉ nói điều người nói đã nói (đọc riêng vẫn hiểu, không ghép chữ rời rạc; 2 dòng in hoa, tối đa 4 từ/dòng, dòng nhấn là ý "đắt" nhất), `eyebrow` trích lời hoặc bỏ trống; không câu kéo ("SỐC", "bí mật…"). Cảnh khác bắt đầu sau `end` của hook. Chế độ ghép nhiều clip: đoạn ghép mở đầu đóng vai trò này (mục 2d của chế độ ghép nhiều clip).

## Chọn loại cảnh từ lời nói

Claude đọc transcript, đánh dấu các "khoảnh khắc" theo thứ tự ưu tiên:
1. **Con số, mốc thời gian, số lượng** ("đi làm từ 2011", "4 năm", "15–30 triệu") thì dùng `card` có số chạy.
2. **Liệt kê ít nhất 3 thứ cụ thể** thì dùng `montage` (có ảnh) hoặc `card steps` (trừu tượng).
3. **Câu chốt / quan điểm** ("không phải ngẫu nhiên", "rất rõ") thì dùng `kinetic`.
4. **Khái niệm trừu tượng, quan hệ nhân quả, so sánh** thì cảnh toàn màn hình dạng sơ đồ.
5. **Lời giao việc** thì dùng `action`; câu cuối thì dùng màn chốt `callToAction` nguyên văn (khối 08).
Dùng `lower` nếu người nói giới thiệu tên.

## Quy tắc
- Không con số bắt buộc về mật độ, độ dài cảnh, tỷ lệ mặt (bố cục tự cân, khối 07). Chỉ giữ khoảnh khắc then chốt (con số, tên riêng, so sánh, danh sách, câu chốt); bỏ cảnh chỉ nhắc lại điều phụ đề đã nói mà không có hình gì thêm.
- **Không chồng 2 lớp phủ cùng lúc** (thẻ + chữ to). Cảnh toàn màn hình che hết nên không cần lớp khác. Không hai cảnh cùng kiểu liền nhau (khối 07 mục 3).
- Thẻ toàn cảnh: cửa sổ cảnh khớp đúng câu được trích (`start` ≈ `quoteAt`, `end` ≈ hết câu) vì phụ đề nhường trong cảnh — không để cảnh kéo sang câu khác. Không để cảnh tồn tại khi người nói đã sang ý khác.
- **Nhịp hiện:** Mục tiêu cao nhất của chuyển động là người xem dễ hiểu. Chữ và hình hiện ngay khi người nói bắt đầu câu chứa ý đó, được sớm hơn lời tới 1 giây, không bao giờ hiện sau khi đã nói được một lúc (công cụ kiểm chặn chữ hiện trễ hơn lời quá 0,2 giây hoặc sớm hơn lời quá 1 giây). Nói xong, chữ và hình ở lại thêm 1–2 giây (mặc định 1,5 giây) nếu không đè lên nội dung khác hoặc cảnh kế tiếp, không ẩn ngay. (David xác nhận hai lần 01/12/2026) `start` của cảnh và `at` của phần tử đầu tiên đặt ở đầu câu liên quan (lấy từ srt) hoặc sớm hơn tới 1 giây; mặc định sớm 0,4 giây để chữ hiện xong đúng lúc người xem nghe; các phần tử sau (`at`, `footerAt`… theo giây tuyệt đối) theo cùng luật với câu nói tới từng phần tử.
- **Chữ hiệu ứng = gọn, trọn ý, đúng lời ở đoạn đó** (luật video đúng lời David). Được viết gọn như các kênh YouTube hình mẫu (tối đa 4–5 từ/dòng), nhưng phải trọn một ý, đọc riêng vẫn hiểu, và chỉ nói điều người nói đã nói ở cùng mốc: không thêm ý, không đổi nghĩa, không ghép các chữ rời rạc. Ví dụ ghép sai: câu "tập đoàn lớn và công ty lớn cũng tập trung rất mạnh vào công nghệ và AI" thành hai mảnh "tập đoàn lớn / công nghệ và AI"; viết gọn đúng là "Tập đoàn lớn và công ty lớn cũng tập trung mạnh vào công nghệ và AI" (bỏ "những", "họ", "rất", không thêm chữ nào David không nói).
  Giữ nguyên: tên riêng, con số/mốc giờ, vế đối lập ("nhiều… nhưng…"), từ phủ định, từ chỉ mức độ ("một trong rất nhiều").
  Ví dụ David đã chỉ ra: nói "có thể dùng AI để tìm được hết" thành "DÙNG AI / TÌM ĐƯỢC HẾT", không phải "HỎI AI LÀ RA";
  nói "dương khí nhiều nhưng rất dễ nhiễm lạnh" thì giữ cả hai vế, không cắt còn "Rất dễ nhiễm lạnh".
  Toàn bộ lời nói đã có ở phụ đề — chữ hiệu ứng chỉ nhấn ý, nên càng phải đúng ý người nói.
- Mỗi chữ/nhãn phải là **điều người nói đang nói ở đúng mốc đó**. Khi họ nêu một tên (phương pháp, sản phẩm, địa danh, người), nhãn lúc đó chính là cái tên — không đổi thành mô tả chung. Đọc lại từng nhãn đối chiếu câu nói cùng mốc trước khi render.

## Vùng an toàn

Dọc 1080×1920 (Reels/TikTok/Shorts): nội dung trong x 70–900, y 210–1420. Ngoài vùng đó chỉ có nền.
- Dưới y 1420: tiêu đề, mô tả, thanh âm thanh của nền tảng.
- Phải x 900: cột nút thích/bình luận/chia sẻ.
- Trên y 210: thanh tab/tìm kiếm.
Component thiết kế trong một dải 435 px (y 985–1420 trong toạ độ component) nên thẻ phải gọn: tối đa khoảng 4 dòng nội dung.
Khi xuất, dải này được thu nhỏ còn 78% và **đặt từng cảnh theo chỗ trống, KHÔNG che mặt/người nói**:
mặc định ngay trên dải phụ đề (y khoảng 941–1280; phụ đề 1280–1420); mặt nằm thấp thì dời lên đỉnh vùng an toàn (y 210–549);
không vừa thì thu nhỏ 68% / 60%. `face-position.sh` dò mặt và ghi `position.js`; đặt thủ công bằng `place: {top, scale}` trong cảnh.
Vùng cấm = đầu (cả tóc) + cằm/cổ; thân người nên tránh khi còn chỗ. Cảnh toàn màn hình không bị ràng buộc này.
Thiết kế component mới không giả định vị trí cố định (ví dụ: "luôn dưới mặt") — chỉ vẽ trong dải, Place lo vị trí.
Ngang 16:9: lề 5% mỗi bên, chừa 15% dưới cho thanh điều khiển/phụ đề.
Kiểm tra bằng `safe-zone.py` và `combine-stills.sh` — không tin vào ước lượng bằng mắt.

## Thẻ = màn hình toàn cảnh
Mọi `card` (trừ podcast) render bằng `full-screen-card.jsx`: nền toàn cảnh, khung thẻ (hình động của variant: số chạy, danh sách tick, đồng hồ, biểu đồ, biểu tượng vẽ…) ở giữa. `quote` (nếu dùng) = **NGUYÊN VĂN câu người nói** ở đoạn đó (lấy từ captions.js, đúng từng chữ — chỉ sửa chính tả Whisper; không tóm tắt, không diễn đạt lại); câu trích dài thì khung dựng tự bỏ, chỉ giữ hình + nhãn. `**cụm**` = tô màu nhấn (từ khoá, con số). `quoteAt` = mốc bắt đầu câu. Chữ trong khung thẻ (eyebrow/title/footer) giữ ngắn. Độ dài theo ý chính, không kéo cả đoạn dài.
Ví dụ: `{type: 'card', start: 33.1, end: 40.0, props: {variant: 'versus', eyebrow: 'ĐI VÀO BUỔI ĐÊM', rows: [...], quote: 'Ngày trước là đi **xe xăng** thì … chuyển sang đi **VF6, VF7** của công ty thì **đỡ hơn rất nhiều**', quoteAt: 33.4}}`

## Ô chữ tóm ý được ưa thích
Thẻ/chữ to tóm ý chính (trích lời) là kiểu David thích. Claude đã thử bỏ hết chữ, chỉ còn hình động (biểu tượng + mũi tên + ✓/✗) — David thấy kém đẹp hơn. Biểu tượng vẽ thay ẢNH bên trong thẻ/montage, không bỏ hết chữ nhấn.

## Minh hoạ: ảnh thật hoặc biểu tượng vẽ (luật ở `../../shared-rules.md` mục 4)

- **Ý trừu tượng, hoặc không có ảnh Việt Nam hợp giấy phép: biểu tượng nét vẽ dần** (`icons.jsx`, `<Pictogram>`): `montage` items `{icon: 'microphone', label, at}`, `card job` `{icon: 'sneaker'}`.
  Hình có sẵn: sneaker, tray, bricks, welding, hammer, mower, golf, megaphone, guideFlag, microphone, television, briefcase, laptop, chart, person, people, meditate, heart, bulb, target, chat, book, write (viết ra giấy), check, star, house, building, clock, calendar, money, coins, phone, car, globe, pin, mountain, road, stairs, chip, gear, leaf, sun, moon. Đặt tên theo VẬT; chọn hình gần nghĩa nhất, thiếu thì vẽ thêm (64×64, 2–5 nét, nét tròn) rồi chụp thử.
- **Ảnh thật** (ưu tiên) khi lời nhắc một nơi, người, vật, việc cụ thể: địa danh/công trình, nhân vật có thật, sự kiện/tư liệu, minh chứng, sản phẩm — chỉ ảnh chụp tại Việt Nam, có giấy phép (khối 07 mục 6).
- Số liệu thì hiệu ứng (số chạy, biểu đồ, tỉ lệ), chỉ con số người nói đưa ra.
  Ảnh đặt trong khung bo góc; luôn có zoom chậm nhẹ (Ken Burns — được, luật không zoom chỉ áp cho hình quay, `../../shared-rules.md` mục 2).
- Ý trừu tượng thì sơ đồ/chữ, không ảnh stock sáo rỗng.
