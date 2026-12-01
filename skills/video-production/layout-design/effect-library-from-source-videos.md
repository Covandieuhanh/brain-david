---
description: "Quy trình dựng bản xem kho hiệu ứng (mã B15): dựng bản xem đủ kho hiệu ứng — mỗi hiệu ứng trong bộ não ghép với một đoạn nội dung phù hợp trong các video gốc của David."
---

# Bản xem đủ kho hiệu ứng từ video gốc (cây quy trình dựng bản xem kho hiệu ứng (mã B15))

**Khi nào dùng:** David muốn "thấy được hết mọi hiệu ứng đang có trong bộ não", "lấy từ các video gốc từng đoạn phù hợp với từng hiệu ứng", "kiểm kho hiệu ứng đã học đúng chưa". Đây là trường hợp riêng của [tái dựng theo đúng video mẫu](README.md#4a-tái-dựng-theo-đúng-video-mẫu).

**Đầu vào:** kho hiệu ứng (`layout.md`, bảng 4c của `selection-guide.md`, `reference-sources/`, `custom/` của khung Remotion) và các video gốc
David được phép dùng (trên máy và Drive `videos/<mã video gốc>/source/`).

## Các bước

1. **Kiểm kê kho:** chỉ tính hiệu ứng có hình mẫu đã viết lại theo bộ nhận diện chung (`../asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"); bỏ các loại trong `archived-effects.json`. Liệt kê mọi kiểu có code (`layout` các `variant`, `diagram`/`illustration`/`card` các `mode`, `backgroundStyle`, `custom/` mọi cảnh trong `entry.js`) và mọi cách "chưa code" ở `layout.md`. Mỗi kiểu ghi dấu hiệu bắt buộc lấy từ bảng 4c.
2. **Gom nguồn:** chép video gốc về `~/Movies/videos/effect-library/source/` và ghi danh sách mã video gốc vào `~/Movies/videos/effect-library/sources.md` (video ghép từ nhiều video gốc) (quy trình nhận liên kết hoặc tệp, mã B2). Ưu tiên video David nói một mình, có liệt kê, con số, so sánh, quy trình. Ổ Drive chưa tải tệp về thì đọc bằng `cat <tệp> > <đích>` có thử lại (lệnh `cp` dễ hết thời gian chờ với tệp lớn).
3. **Chép lời** từng nguồn chưa có lời: `zsh $SKILL/scripts/analyze-video.sh <video> ~/Movies/videos/effect-library/<ngày>-<tên lần dựng>/speech/<tên>`.
4. **Nội dung chọn hiệu ứng, không phải hiệu ứng đi tìm đoạn** (David 28/11/2026: điều quan trọng nhất là nhận diện được nội dung này nên dùng hiệu ứng nào cho hợp lý; bản đầu đặt tám hiệu ứng lên cùng một đoạn lời nên phần lớn là gượng).
   - Đọc lời từng nguồn theo mạch, cắt thành các ý trọn. Với mỗi ý, hỏi như khi dựng video thật (`selection-guide.md` bước 4): cái khó của người xem là gì, nguyên lý nào giải, rồi chọn cách thể hiện hợp nhất trong bảng 4c. Ý không cần hình thì để người và phụ đề.
   - Thước đo là độ hợp, không phải số lần dùng. Một đoạn được dùng lại cho hiệu ứng khác chỉ khi nội dung đó cũng thật sự hợp với hiệu ứng ấy (ví dụ một ý vừa là "hai thời kỳ" vừa có con số quyết định); ghi rõ vì sao hợp cho từng lần. Script ghép in cảnh báo khi hai đoạn cùng nguồn chồng nhau để người dựng xem lại.
   - Hiệu ứng phải khớp đúng dấu hiệu của ý (ví dụ "không phải A mà là B" cho thẻ gạch chữ, đếm "thứ nhất…" ít nhất 3 mục cho số thứ tự to, hai con số cùng đơn vị cho cột) và đúng vai trò của nó trong hình mẫu gốc (`reference-sources/`). Khớp gượng ("gần giống", phải đổi lời, phải chế chữ) thì không dùng.
   - Sau khi đi hết các nguồn, hiệu ứng nào chưa có ý nào chọn nó thì tìm thêm nguồn (Drive `videos/`); vẫn không có thì ghi "chưa có cảnh đủ điều kiện" kèm dấu hiệu cần tìm. Một bản xem thiếu vài hiệu ứng mà cảnh nào cũng đúng tốt hơn bản đủ mà có cảnh gượng.
   - Bỏ đoạn chạm lằn ranh (`david.md` mục 4.7). Ghi vào `effect-montage-plan.md` của tập: ý · nguồn · mốc · lời · cái khó · hiệu ứng chọn · ứng viên đã loại và vì sao.
5. **Viết code cho cách còn thiếu:** đo mẫu (bảng khung 0,67 giây ở đúng mốc, mã gốc của tác giả nếu có), giữ đúng bố cục, thứ tự hiện, chuyển động và nhịp của mẫu, không thêm chi tiết; màu, font, nét, bo góc, bóng, nền lấy từ token của bộ nhận diện chung (`design-tokens.js`). Thêm vào `custom/` (một file mẫu dùng lại, đăng ký trong `entry.js`), kiểm cú pháp bằng `esbuild`, chụp ảnh thử khung dọc và khung ngang, David duyệt rồi mới đưa vào kho dùng được.
6. **Ghép nguồn thành một video gốc:** viết `segments.json` (thứ tự theo nhóm của `layout.md`; khoá chung `sources`, danh sách `segments`; mỗi đoạn có `source`, `source_start`, `source_end`, `effect`, `note`, cảnh của đoạn ở khoá `scenes`, mốc theo nguồn).
   `segments.json` là nguồn duy nhất của cảnh: sửa cảnh thì sửa ở đây rồi chạy lại, không sửa thủ công `scenes.js`. Chạy `python3 -I $SKILL/scripts/combine-effect-library-segments.py segments.json <thư mục> --transcribe --scenes-js <dự án>/motion/src/scenes.js` (thêm `--vertical` cho nhóm chỉ dùng khung dọc). Script cắt và nối đoạn, chép lời **từng đoạn** (mốc từ đúng; chép một lượt cả video ghép dài làm mốc trôi hơn 1 giây), ghi cảnh và chương vào `scenes.js`, chạy `match-text-to-speech.py --fix` để mọi chữ trên hình hiện đúng lúc nói, rồi ghi mốc đã khớp ngược về `segments.json`. Ra `source-video.mp4`, `timestamp-table.json`, `timestamp-table.md`, `speech/`.
7. **Dựng như một video thường:** `create-project.sh <source-video.mp4> "" effect-library-<ngày>` → chép `<thư mục>/speech/*.srt` vào `checks/source/` (thay bản `analyze-video.sh`) → `captions.py` → `scene-plan.md` (Chẩn đoán đủ dòng) → `face-position.sh` → `preview-stills.mjs` (chụp đầu / giữa / cuối từng cảnh mới) → `render-layers.mjs` → `export-final.py`. Không có thẻ tiêu đề hay chữ ghi chú trên hình; tên hiệu ứng nằm ở `timestamp-table.md` và chương. Trước khi xuất, `match-text-to-speech.py <scenes.js> checks/source/word-timestamps.srt` phải báo 0 mục lệch, 0 mục không thấy trong lời; `check-effects-have-models.py <scenes.js>` báo 0 hiệu ứng không có mẫu và 0 `theme` ngoài `channel`, `sang-huynh-light`, `sang-huynh-card`.
8. **Giao:** bản dựng + `timestamp-table.md` (hiệu ứng · nguồn · mốc gốc · mốc trong bản xem) + danh sách hiệu ứng chưa có cảnh hoặc chưa có code.
   Đây là bản nội bộ để David xem, không đăng; lưu trên máy và Drive `videos/effect-library/<ngày>-<tên lần dựng>/ready-to-post/`.

## Điểm duyệt
Không có điểm duyệt kế hoạch bốn phần (đã có quy trình). Hiệu ứng mới viết lại trong kho cần David duyệt ảnh thử khung dọc và khung ngang rồi mới dùng. Đổi bộ nhận diện chung (màu chủ đạo, font) thì hỏi David trước (điểm duyệt thông tin về David).

## Tiêu chí nghiệm thu
- Mọi kiểu có mẫu trong kho có một cảnh trong bản xem, hoặc có dòng "chưa có cảnh đủ điều kiện" / "chưa viết lại theo bộ nhận diện chung" kèm lý do; không cảnh nào dùng hiệu ứng lưu trữ.
- Mỗi cảnh có dòng cái khó → nguyên lý → hiệu ứng; đọc lại thấy hiệu ứng sinh ra từ ý, không phải ngược lại. Đoạn dùng lại có lý do hợp riêng cho từng hiệu ứng.
- `timestamp-table.md` ghi đủ mốc, đã xem đủ đầu / giữa / cuối từng cảnh mới ở kích thước phát hành, không che mặt, chữ đúng lời.
- Code mới, script, quy trình này nằm trong repo và đã đẩy GitHub.

## Kiểm gì
- Phụ đề và màn chốt nguyên văn; chữ đồ hoạ khác gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó (luật video đúng lời David); lời chép sai thì sửa theo tiếng, không đoán.
- Đoạn có người khác hiện hình chỉ dùng nội bộ; không đưa vào bài đăng.

## Lỗi hay gặp
- Tệp gốc trên Drive có thể đã bị dọn theo luật xoá tệp gốc (`projects/drive-storage.md`) giữa lúc đang chép: chọn nguồn khác có cùng dấu hiệu, ghi vào báo cáo.
- Video điện thoại có góc xoay: script ghép tự xoay; nguồn dọc trong bản ngang được thu vừa khung, nên đưa hiệu ứng chỉ dọc vào bản `--vertical` riêng.
- Kiểu cũ `lower`, `kinetic`, `converge`, `action` chỉ viết cho khung dọc (vị trí cố định 1040–1150 px): trên khung ngang chữ nằm ngoài khung hoặc bộ soát chặn.
  `converge` còn có tiêu đề cố định "TẤT CẢ NHỮNG NGHỀ ĐÃ LÀM" (không phải lời người nói). Các kiểu này đã lưu trữ, không dùng; bản ngang dùng mẫu tương đương trong kho (`StitchLine` thẻ tên, câu then chốt;
  `layout` side-card).
- Luật giữ hình gốc (`shared-rules.md` mục 4 "Hình"): bộ soát chặn `illustration` / `diagram` toàn khung. Đặt chúng trong `layout` `person-box` (`content`); kiểu vốn toàn khung (màn chương, thanh tiến trình, thẻ các bước, nền người mờ, nền hạt) ghi lý do ở `props.fullFrameData`.
- Bản đầu (27/11/2026) có chữ hiện sớm hơn lời 1–5 giây ở gần mọi cảnh: mốc lấy theo đầu câu trong bản chép lời cả câu, và bản chép lời của nguồn đã làm sạch lệch 1 giây so với tệp thật. Đo bằng khoảng lặng (`ffmpeg silencedetect`) mới biết bản nào đúng; nay dùng lời chép từng đoạn và `match-text-to-speech.py`.
- Đoạn lặp lại trong bản ghép (cùng một nguồn dùng cho nhiều hiệu ứng) làm `check-caption-sync.py` báo lệch giả hơn 3 giây ở chỗ lời trùng: đối chiếu với `timestamp-table.md` trước khi sửa.
- Mẫu `StitchLine` (câu then chốt; thẻ lật và gạch thay nay đã lưu trữ) từng có chữ 14–24 px ở khung ngang vì cỡ chữ tính như cả câu trên một dòng. Đã sửa 28/11/2026: `fitFontSize()` trong `custom/stitch-line.jsx` cho xuống tối đa 2–4 dòng khi ô đủ cao. Vẫn xem bảng khung ở kích thước phát hành; chữ chính dưới khoảng 36 px ở khung 1080 thì nới ô `o`.
- Sơ đồ và minh hoạ đặt trong `person-box` hay `beside-person` khung ngang từng tràn mép phải vì khung co theo vùng 60% bề ngang, trong khi sơ đồ vẽ 86%. Đã sửa 28/11/2026: `vungNoi()` trong `components/layout.jsx` co theo vùng vẽ thật của từng loại. Thêm loại nội dung lồng mới thì khai vùng vẽ của nó trong `VUNG_NOI`.
- Phối nhiều bộ thẩm mỹ trong một bản (mỗi hiệu ứng một màu, một font theo mẫu riêng) làm bản xem rời rạc, người xem không nhận ra cùng một kênh. Mọi cảnh vẽ theo bộ nhận diện chung; mỗi loại cảnh có biến thể cố định (tối `channel`, sáng kem `sang-huynh-light`, thẻ sáng `sang-huynh-card`) qua `THEME_OF` / `THEMES` (`library/design-tokens.js`), không đặt màu riêng trong mã cảnh.
- Kiểm che mặt bằng công cụ trước khi xuất: `check-face-coverage.py <dự án> capture` → `node preview-stills.mjs …` → `check-face-coverage.py <dự án> check` phải báo 0.
- Dấu góc ● DAVID khung ngang nằm ở mép trên vùng an toàn (54–118 px): dòng chữ trên cùng của cảnh tự vẽ và vùng `o` của `StitchLine` phải bắt đầu dưới `BRAND_BOT` (`o.y` ít nhất khoảng 0,13).
- Nguồn kênh cũ (Cường Kể Chuyện) có sẵn thanh tên tập in cứng ở đáy hình, chồng lên phụ đề và thanh thời gian: chỉ dùng cho bản xem, video thật cần cắt khung hoặc chọn nguồn khác.
- Ổ đĩa: lớp hiệu ứng ProRes 4444 của bản ngang 11 phút chiếm khoảng 16 GB; bước ghép cần thêm vài GB. 28/11/2026 ổ còn 1,2 GB nên bước chuẩn âm lượng lỗi và mất bản ghép cũ. Trước khi xuất, kiểm `df -h /` còn ít nhất 25 GB; giao xong thì xoá `media/*.mov` (dựng lại được bằng `render-layers.mjs`). Chạy xuất dài kèm `caffeinate -i` để máy không ngủ giữa chừng.

