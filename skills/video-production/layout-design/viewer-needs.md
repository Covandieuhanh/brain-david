---
description: "Điểm vào tư duy dựng video: loại nội dung cả video → người xem gặp khó gì ở từng đoạn → nguyên lý (12 nguyên lý Mayer + 4 nhu cầu ngoài Mayer) → cách thể hiện. AI nào đọc cũng tự lập luận được, không cần tra bảng."
---

# Nhu cầu người xem — tư duy dựng video

File này dạy **cách nghĩ**, không phải danh mục có sẵn. Bất kỳ AI nào (Claude, Codex, Gemini…) trên thiết bị nào, chỉ cần đọc file này rồi `selection-guide.md` là dựng được video phù hợp nội dung. Kho kiểu thể hiện (`layout.md`, khối 07) chỉ là **các cách thể hiện có sẵn**; không có cách nào khớp thì giữ người và phụ đề; cách mới chỉ thêm vào kho khi đã học từ một hình mẫu, viết lại theo bộ nhận diện chung và được David duyệt.

## 0. Thứ tự suy nghĩ (luôn đi đủ các bước, ghi lại thành văn bản)

1. **Cả video thuộc loại nội dung nào?** (mục 1 "Loại nội dung cả video") Từ đó xác định người xem đến để làm gì: hiểu, nhớ, tin, hay cảm. Câu trả lời này quyết định mật độ hình, nhịp, nhạc, cách mở và kết cho **cả video**.
2. **Từng đoạn: nếu chỉ nghe, người xem có gặp khó không? Khó gì?** Nếu không khó thì chỉ để người nói và phụ đề, không dựng thêm gì (nguyên lý
   Tinh gọn). Nếu khó thì gọi tên điểm khó (không biết đang ở đâu, không hình dung được, không so sánh được, quên ý trước, không tin…).
3. **Điểm khó đó do nguyên lý nào giải quyết?** (mục 2 "Mười hai nguyên lý", 3) — một đoạn thường chỉ cần một nguyên lý chính.
4. **Cách thể hiện:** chọn trong kho cách đúng nguyên lý nhất (`selection-guide.md` bước 4); nếu không có thì tự vẽ. Sau đó đọc dòng
   **"phản tác dụng khi"** của nguyên lý để tự kiểm.
5. **Ghi lại** vào `scene-plan.md` (mục 4). Công cụ kiểm tra (`review-scenes.mjs`) chặn khi thiếu.

Luật bắt buộc vẫn áp dụng cho mọi lựa chọn: phụ đề và màn chốt là **nguyên văn lời người nói**, chữ đồ hoạ khác viết gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó; không che mặt; thành phần cố định của kênh (dấu góc, phụ đề, thanh thời gian, màn chốt) không đổi; mọi hiệu ứng vẽ theo một bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh, chỉ chọn trong kho đã duyệt, không đổi thẩm mỹ từng cảnh (`asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho").

## 1. Loại nội dung cả video

Danh sách loại lấy từ các video kênh đã làm (`projects/content-catalog.md`). Loại mới xuất hiện qua video quay thêm thì thêm dòng ở đây và ở `principles.json`.

| Loại (`Loại:`) | Nhận ra bằng | Nhu cầu chính của người xem | Nguyên lý ưu tiên | Mức hình · nhịp · nhạc | Tránh |
|---|---|---|---|---|---|
| `skill-teaching` — dạy kỹ năng, chia sẻ kiến thức | có vấn đề → cách làm → bước; nhiều liệt kê, con số, "đầu tiên… sau đó…" | **hiểu + nhớ** để làm theo | Chia đoạn, Biết trước, Lời kèm hình, Báo hiệu | hình vừa phải ở ý khó (bước, so sánh, con số); nhịp đều; nhạc `knowledge` | dựng hình cho cả câu dễ; chữ dài trên hình |
| `opinion-sharing` — quan điểm, lý do, góc nhìn | "tôi nghĩ", "lý do là", lập luận A vì B; ít bước | **hiểu lập luận + tin** người nói | Báo hiệu (chỗ chốt), Lời kèm hình (quan hệ vì–nên), Tin | hình thưa, ở chỗ chuyển ý và câu chốt; nhịp chậm vừa | biến quan điểm thành "bước"; minh hoạ tự đặt |
| `storytelling` — chuyện đời, hành trình | thời gian quá khứ, "hồi đó", cảm xúc, nhân vật | **cảm** rồi mới hiểu bài học | Cảm xúc, Mặt người nói, Tinh gọn | rất ít hình; chữ nhấn ở đỉnh cảm xúc; nền hạt / người mờ; nhạc `heartfelt` / `meaningful`, chuyển cảnh lắng | sơ đồ giữa lúc kể; nhạc sôi động |
| `reflection` — độc thoại, podcast một người | nói liền, ít nhìn vào bước cụ thể, câu hỏi tự vấn | **theo kịp mạch** suy nghĩ | Chia đoạn, Báo hiệu, Giọng trò chuyện | chủ đề đang bàn + màn chương; hình ở câu then chốt; nhịp chậm | phủ hình liên tục |
| `conversations` — trò chuyện, phỏng vấn hai người | hai giọng, hỏi – đáp | **biết ai đang nói gì, trả lời cho câu nào** | Báo hiệu (thẻ câu hỏi, tên), Gần chỗ, Mặt người nói | thẻ cạnh người nói; ô người bám đúng người; nhạc theo cảm xúc chủ đạo | che mặt người kia; hình toàn khung lâu |
| `testimonial` — lời chứng học viên, khách hàng | một người kể kết quả với David / khoá học | **tin** (người thật, vai trò thật, kết quả thật) | Tin, Mặt người nói, Báo hiệu (tên · vai trò) | giữ người là chính; thẻ tên + vai trò; minh chứng (ảnh, trước/sau) nếu có | lời quảng cáo tự đặt; số liệu không do họ nói |
| `vlog` — đời thường, sự kiện | nhiều cảnh, di chuyển, ít lời liền | **cảm không khí + theo được hành trình** | Cảm xúc, Chia đoạn (vòng, nơi chốn), Giữ chú ý | thẻ nơi chốn, tên vòng; nhạc theo không khí; mẫu ghép | thẻ kiến thức dày |
| `screen-tutorial` — quay màn hình, thao tác, cuộc gọi | chủ thể là màn hình / người không nhìn camera | **thấy đúng chỗ đang thao tác + giữ được ý** | Gần chỗ, Báo hiệu, Chia đoạn | khung chủ thể + bảng ghi chú chạy; nhãn sát chỗ thao tác | che vùng thao tác; hình rời màn hình lâu |
| `quick-tip` — mẹo nhanh dọc, một ý | tối đa 90 s, dọc, một lời khuyên | **bắt được ý trong vài giây + nhớ** | Giữ chú ý, Báo hiệu (từ khoá to), Tinh gọn | mỗi thời điểm một điểm nhìn; hình lớn ít chữ; nhịp nhanh, nhạc `joyful` hoặc theo cảm xúc | nhiều lớp cùng lúc |

Một video có thể **kết hợp** hai loại (ví dụ: kể chuyện rồi rút bài học = `storytelling` → `skill-teaching`): ghi loại chính và đoạn đổi loại.
Clip highlight lấy loại của đoạn gốc.

## 2. Mười hai nguyên lý (Richard Mayer, *Multimedia Learning*)

Tên tiếng Anh giữ đúng nguồn, mỗi tên **một** bản dịch (dùng đúng chữ đó trong dòng `Cần:`). Nghiên cứu gốc đo trên bài giảng; kênh áp dụng vào video người nói trên mạng xã hội, chỗ nào khác hoàn cảnh thì ghi rõ "Ở kênh này".

### Tinh gọn — Coherence Principle
- **Cái khó:** yếu tố không mang nghĩa (trang trí, nhạc to, hình chỉ để giải trí) chiếm dung lượng nhận thức, người xem hiểu ít hơn.
- **Làm:** chọn nhịp và lượng hình theo ý, mức dễ hiểu và cảm xúc cần truyền tải.
- **Phản tác dụng khi:** bỏ cả hình ở ý thật sự khó (quy trình, so sánh) chỉ để "gọn".
- **Đã học:** Ali–Joseph (bỏ chữ sau người, "nhiều hiệu ứng quá bị rối"); Cường Mê AI (ít chữ, nền tĩnh); MagentX (reel đồ hoạ dày nhất ít lượt xem nhất).

### Báo hiệu — Signaling Principle
- **Cái khó:** người xem không biết chỗ nào quan trọng, đang ở phần nào.
- **Làm:** một điểm sáng (mục đang nói màu nhấn, mục cũ mờ); từ nhấn `*từ*`, từ khoá to `^`; màn chương, thanh tiến trình, số thứ tự to; thẻ câu hỏi ở phỏng vấn.
- **Phản tác dụng khi:** báo hiệu mọi thứ — nhiều điểm sáng cùng lúc thì không điểm nào nổi bật.
- **Đã học:** Ali (tiến trình, mục lục); Cường Mê AI (một điểm sáng); MagentX (số to, từ khoá to, thẻ câu hỏi, mẫu đừng/hãy lặp); Mỗi ngày một AI (số lớn kèm con dấu, thẻ đo tiến độ — 05/12/2026, chờ duyệt).

### Không trùng kênh — Redundancy Principle
- **Cái khó:** vừa nghe lời vừa phải đọc nguyên câu đó trên hình thì mắt và tai tranh nhau xử lý.
- **Ở kênh này:** phụ đề luôn chạy vì nhiều người xem không bật tiếng. Vì vậy: khi hình có chữ thì phụ đề nhường (mỗi thời điểm một vị trí chữ);
  chữ trên hình chỉ là cụm then chốt 1–3 chữ, trọn ý, đúng lời, không chép cả câu.
- **Phản tác dụng khi:** bỏ phụ đề ở video dọc ngắn.

### Gần chỗ — Spatial Contiguity Principle
- **Cái khó:** nhãn đặt xa đối tượng nó mô tả thì mắt phải đi tìm.
- **Làm:** nhãn sát hình; thẻ cạnh người đang nói (`side-card`, `person-space.js`); ở quay màn hình, nhãn sát chỗ thao tác; trước/sau đặt cạnh nhau (`top-bottom`).
- **Phản tác dụng khi:** "sát" tới mức che mặt hoặc che vùng thao tác.

### Đúng lúc — Temporal Contiguity Principle
- **Cái khó:** hình hiện trước hoặc sau lời thì người xem không liên kết được hình với lời.
- **Làm:** Mục tiêu cao nhất của chuyển động là người xem dễ hiểu. Chữ và hình hiện ngay khi người nói bắt đầu câu chứa ý đó, được sớm hơn lời tới 1 giây, không bao giờ hiện sau khi đã nói được một lúc (công cụ kiểm chặn chữ hiện trễ hơn lời quá 0,2 giây hoặc sớm hơn lời quá 1 giây). Nói xong, chữ và hình ở lại thêm 1–2 giây (mặc định 1,5 giây) nếu không đè lên nội dung khác hoặc cảnh kế tiếp, không ẩn ngay. (David xác nhận hai lần 01/12/2026) Không hiện cả danh sách một lần: mỗi đối tượng hiện theo câu nói tới nó.
- **Phản tác dụng khi:** hiện quá sát khiến chữ chưa kịp đọc đã tắt (công cụ kiểm tra đo thời gian đọc).
- **Đã học:** Cường Mê AI (hình theo nhịp lời); Sang Huỳnh (chữ xây theo lời; toả nhánh, hội tụ, số vang, soi sáng, gõ lệnh — đo 27/11/2026); Mỗi ngày một AI (sơ đồ toả nút, mỗi nút hiện đúng lúc được nhắc — 05/12/2026, chờ duyệt).

### Chia đoạn — Segmenting Principle
- **Cái khó:** nội dung dài liền một mạch thì người xem mệt và mất mạch.
- **Làm:** chia phần (chương, tiến trình ý, mục lục tích luỹ); một hình lớn dần qua các ý nối nhau (`chain`, `build-layers`, `visual-thread.js`); mẫu lặp cho danh sách (`right-or-wrong`).
- **Phản tác dụng khi:** chia nhỏ quá mức video ngắn một ý thành nhiều màn.

### Biết trước — Pre-training Principle
- **Cái khó:** gặp khái niệm lạ giữa lúc đang theo bước thì người xem vừa phải hiểu từ, vừa phải theo bước.
- **Làm:** khi người nói báo trước video / tập này nói về gì hoặc gồm những phần nào ("trong video này có 3 điều", "đây là tập cuối của loạt bài Tết, chủ đề là…", "trước hết hiểu X là gì") thì mục lục, màn chương mở đầu, thẻ khái niệm hiện trước phần chi tiết.
- **Khác Báo hiệu:** Biết trước là cho người xem **bản đồ trước khi vào** (đầu video, đầu phần); Báo hiệu là đánh dấu **chỗ quan trọng hoặc đang ở đâu** khi đã vào giữa nội dung. Cùng một màn chương: đặt ở lời giới thiệu mở tập là Biết trước, đặt ở chỗ đổi phần là Báo hiệu.
- **Phản tác dụng khi:** tự thêm phần giới thiệu mà người nói không nói (trái luật video đúng lời David).

### Nghe thay đọc — Modality Principle
- **Cái khó:** giải thích bằng chữ in dài trên hình khó tiếp nhận hơn so với nghe giải thích kết hợp nhìn hình.
- **Làm:** để lời nói giải thích, phần hình chỉ gồm hình và nhãn ngắn; không dùng thẻ chữ dài khi người đang nói chính ý đó.
- **Phản tác dụng khi:** câu chốt cần nhớ nguyên văn — khi đó chữ to một câu là đúng (màn chốt).

### Lời kèm hình — Multimedia Principle
- **Cái khó:** ý trừu tượng (quan hệ, cấu trúc, con số) chỉ nghe thì khó giữ.
- **Làm:** dựng hình cho đúng **cấu trúc của câu**: tầng bậc thì `layers`; trong ra ngoài thì `rings`; từ … thành thì `from-to`; bước thì `chain`; so sánh thì `versus`, `right-or-wrong`; con số thì `count`.
- **Phản tác dụng khi:** hình chỉ lặp lại lời mà không thêm cấu trúc (biểu tượng chỉ để trang trí).

### Giọng trò chuyện — Personalization Principle
- **Cái khó:** lời trang trọng, xa cách thì người xem ít gắn kết.
- **Ở kênh này:** lời là của David (nguyên văn), vốn đã mang giọng trò chuyện. Phần hình giữ đúng giọng đó: chữ trích lời "mình – bạn", không đổi sang văn quảng cáo.

### Giọng thật — Voice Principle
- **Cái khó:** giọng máy làm giảm mức tin tưởng và mức hiểu.
- **Ở kênh này:** chỉ dùng giọng thật của người nói; không lồng giọng AI.

### Mặt người nói — Image Principle
- **Nguồn nói:** thêm hình người nói lên màn **không tự làm** người xem hiểu bài hơn.
- **Ở kênh này:** vẫn giữ mặt David phần lớn thời gian vì nhu cầu **Tin** và **Cảm xúc** (mục 3 "Bốn nhu cầu ngoài Mayer"), không vì hiểu. Hệ quả: khi đoạn cần hiểu (hình phức tạp), được phép thu người vào ô (`person-box`, `circle-box`, `personAtBottom`) để nhường chỗ cho hình.
- **Phản tác dụng khi:** giấu mặt ở đoạn kể chuyện, lời mời, cảm xúc.

## 3. Bốn nhu cầu ngoài Mayer

Mayer đo việc **hiểu**. Video trên mạng còn phải được **xem tới cuối**, được **tin** và được **nhận ra**. Bốn nhu cầu này ghi rõ "ngoài Mayer".

| Tên (`Cần:`) | Cái khó | Làm | Phản tác dụng khi | Nguồn |
|---|---|---|---|---|
| **Giữ chú ý** | 3 giây đầu không có lý do ở lại; một bố cục kéo dài quá lâu thì người xem lướt qua | mở bằng câu then chốt của chính người nói; đổi lớp mỗi vài giây nhưng mỗi thời điểm chỉ một yếu tố mới; kết quả trước, cách làm sau | đổi liên tục không có nghĩa (giật, chớp) | kinh nghiệm giữ chân YouTube (Paddy Galloway); MagentX |
| **Cảm xúc** | người xem không cảm thì không nhớ, không hành động | giữ mặt, giữ khoảng lặng ở đỉnh cảm xúc, nhạc đúng cảm xúc, chữ nhấn ít | phủ hình hoặc nhạc lên câu cảm xúc | Walter Murch, *In the Blink of an Eye* (Rule of Six: cảm xúc trước) |
| **Tin** | người xem không chắc người nói có thật sự làm được không | mặt thật, minh chứng thật (ảnh, trước/sau, màn hình), tên + vai trò người làm chứng | dựng số liệu / lời mà người nói không nói | MagentX (lời chứng có vai trò, trước/sau) |
| **Nhận diện** | người xem không nhận ra đây là kênh David | giữ thành phần cố định ở mọi video; mọi hiệu ứng vẽ theo một bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh | dùng màu, font, nền riêng của từng hình mẫu hoặc đổi thẩm mỹ từng cảnh; phối nhiều bộ nhận diện trong một video | `asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho" |

## 4. Ghi gì vào `scene-plan.md`

Trong mục `## Chẩn đoán` (cùng các dòng của `selection-guide.md`):
```
Loại: skill-teaching vì <dấu hiệu thấy ở lời / hình> · cần chính: hiểu + nhớ
```
Ngay dưới, **mỗi cảnh một dòng** (cảnh cố định như dấu kênh, tiêu đề, màn chốt thì không cần):
```
- s03 · Cần: Chia đoạn · Vì: 5 bước kể liền, chỉ nghe sẽ lạc bước 3 · Làm: diagram chain, bước đang nói sáng
- s04 · Cần: Cảm xúc · Vì: đỉnh câu chuyện, cần thấy mặt · Làm: emphasis làm tối nhẹ, chữ nhấn một từ
``` `Cần:` dùng đúng tên ở mục 2–3 (danh sách cho công cụ đọc: `principles.json`). Công cụ kiểm tra: thiếu `Loại:` hoặc không cảnh nào có dòng `Cần:` thì P0 (không render); một cảnh thiếu dòng, hoặc tên nguyên lý / loại không có trong danh sách thì P1.

## 5. Khi đi ngược nguyên lý là đúng

Nguyên lý là cách nghĩ, không phải luật bắt buộc. Có lý do rõ (người dùng yêu cầu trong `request.md`, nội dung đặc biệt) thì làm khác, nhưng ghi vào dòng `Vì:` nguyên lý nào bị bỏ và vì sao. Chỉ luật bắt buộc ở mục 0 "Thứ tự suy nghĩ" là không bao giờ đổi.

## 6. Học thêm

Học nguồn mới theo `README.md` mục 4; điều học được ghi vào dòng "Đã học" (hoặc cột "Nguồn") của đúng nguyên lý ở đây.

**Học qua trường hợp thực tế:** [solved-cases.md](solved-cases.md) — 19 khoảnh khắc từ 8 hình mẫu thành công cùng thể loại, mỗi trường hợp đủ Cần · Vì · Làm.
**Tự kiểm:** [quiz/](quiz/README.md) — 10 đoạn, AI làm rồi chấm bằng `grade.py`, đạt ít nhất 8/10.
