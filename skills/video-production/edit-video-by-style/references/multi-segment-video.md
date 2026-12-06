---
description: "Ghép nhiều clip thành vlog: chọn cảnh, sắp mạch, rồi dựng bằng khuôn dựng duy nhất."
---

# Ghép nhiều clip — chọn cảnh, sắp mạch, dựng bằng khuôn dựng duy nhất

*Luật chung cả bộ: `../../shared-rules.md` (đọc trước). Vlog giữ nhịp tự nhiên (không cắt khoảng lặng kiểu jump cut).*

**Một quy trình, một khuôn dựng** (`../../shared-rules.md` mục 8): mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất có đủ kho hiệu ứng. Mọi loại video do bộ não dựng chỉ khác nhau ở tham số: khung dọc hay ngang, thời lượng dài hay ngắn, số đoạn ghép nhiều hay ít, và nguồn có hình người nói hay chỉ có tiếng. Hiệu ứng mới học được nối vào khuôn duy nhất đó, nên mọi loại video dùng được ngay.

Việc riêng của ghép nhiều clip chỉ là **chọn và sắp đoạn** (mục 2–3, khối 11, hình mẫu chính Khoai Lang Thang và Jessie Luong). Kết quả là một **danh sách đoạn `.tsv`**; `create-video.sh` nối danh sách đó thành một nguồn và từ đó dựng như một video (phiếu quy trình dựng video tự quay (mã B6)).

| # | Bước | Khối |
|---|---|---|
| 1 | Chép lời và xem hình từng clip (thư mục chọn cảnh riêng) | 01 · 11 |
| 2–2d | Hiểu từng clip · bản đồ và liên kết · giữ / bỏ · khung mở đầu, chào, hành trình, kết | 11 · 06 |
| 3 | Cấu trúc, tốc độ từng đoạn → danh sách đoạn `.tsv` | 11 |
| 4 | `create-video.sh <tên ngắn> <danh sách .tsv>` rồi đi đủ phiếu mã B6 (chẩn đoán, kịch bản cảnh từ kho có mẫu, tránh che, chụp thử, render, soát) | 02–09 · 17 |
| 5 | Phát hành: màn kết YouTube, chương, thumbnail (ngang), tách phần, số liệu | 08 · 15 · 14 · 16 |

Dự án cũ tạo bằng khuôn ghép (`motion/src/cut-list.js`) chỉ sửa khi David nói "sửa": dùng phiếu quy trình ghép nhiều video (mã MONTAGE) và lệnh của chính dự án đó; khuôn ghép đã lưu ở `skills/video-production/edit-video-by-style/archive/montage-template`.

## Quy trình

### 1. Chép lời và xem hình từng clip
```bash
zsh $SKILL/scripts/check-environment.sh
for f in <clip1> <clip2> …; do zsh $SKILL/scripts/analyze-video.sh "$f" "<thư mục chọn cảnh>/$(basename "$f" .mp4)"; done
```
Mỗi clip một thư mục con có `transcript.srt`, `word-timestamps.srt`, `loudness.txt`, ảnh khung — dùng ở mục 2. Đặt tên clip theo **thứ tự người dùng đưa**.

### 2. Hiểu từng clip (quan trọng nhất — quyết định chất lượng)
Với mỗi `checks/cN/`:
- Đọc `loudness.txt` trước: chỗ nào có tiếng thật (> −25 dB thường là có người nói/cười). **Whisper bịa đặt câu khi không có lời**
  — dấu hiệu: "Hãy subscribe cho kênh…", "Cảm ơn các bạn đã xem", một câu lặp suốt clip. Gặp thì cắt đoạn ồn ra và
  chạy lại với `-mc 0` (`whisper-cli … -mc 0 -ml 1 -sow`), cộng lại độ lệch thời gian.
- `word-timestamps.srt`: mốc từng từ để cắt đúng giữa hai từ và gắn hiệu ứng đúng lúc từ khoá được nói.
- Để chọn cảnh nhanh hơn: dải 1 khung/giây cho một khoảng `ffmpeg -ss <t> -t <n> -i cN.mp4 -vf "fps=1,scale=150:-2,tile=<n>x1" -frames:v 1 x.jpg`.
- `python3 -I $SKILL/scripts/speech-frame.py "$P"` cho ra `checks/cN/speech-frame.txt`: đoạn TÚI/CHE (khung một màu) và TỐI — gợi ý bỏ, đối chiếu lời trước.
  **Hình hỏng thì bỏ kể cả có lời** (trong túi, che ống kính, vừa rút máy ra thì hình lật ngang/lộn ngược/quay loạn): người xem không theo được, lời hay cũng không cứu được (David chỉ ra ở c13 vlog leo núi).
- `half_XX.jpg` (khung mỗi 0,5 s, 13 khung/hàng, khung thứ k của ảnh XX ở giây `XX*13 + k*0,5`): tìm
  **khoảnh khắc ấn tượng** (cười to, quay sang camera, lần đầu thấy thứ quan trọng, cử chỉ chỉ trỏ) và **đoạn hỏng** (rung nhoè, quay vào túi/sàn/tay, máy cầm ngang, che ống kính) thì bỏ. Đoạn quay ngang nhưng đẹp: xoay lại (`transpose=2` = ngược chiều kim đồng hồ khi mặt đất nằm bên trái khung) và dùng `fit: 'blur'`.
- Cần toạ độ để đặt chú thích: cắt khung có lưới `ffmpeg -ss <t> -i c2.mp4 -frames:v 1 -vf "scale=360:640,drawgrid=w=36:h=64:t=1:c=yellow@0.6" x.png` (mỗi ô = 10% khung) rồi nhân ra px trên 1080×1920. Camera cầm tay luôn trôi nên lấy 3–4 mốc và cho điểm neo
  **bám theo** (`track` của callout).

### 2b. Bản đồ nội dung và liên kết giữa các clip (BẮT BUỘC)
Ghép nhiều clip KHÔNG phải nối cho đủ số lượng: dù ra game show, video giải thích hay vlog, lời nói ở clip này nhắc tới thứ gì mà clip khác có hình thì hình đó phải xuất hiện ĐÚNG LÚC câu đó được nói.

1. **Phân loại** — David chỉ đưa clip thuộc một trong hai loại (không có clip "thừa", không bỏ clip):
   - **Clip chính**: có người nói / diễn biến, được ghép nối tiếp thành video dài, giữ tiếng.
   - **Clip minh hoạ**: quay vật, thao tác, nơi chốn (ví dụ quay cuốn sổ) để minh hoạ một ý ở clip chính thì luôn
     **tắt tiếng**, chèn dạng **trích dẫn** (khung bo góc trên nền theo phong cách, không toàn khung).
   Dấu hiệu clip minh hoạ: ít/không lời (`loudness.txt`, transcript rỗng hoặc toàn câu bịa đặt), quay cận vật, ngắn.
   Không chắc thì Claude tự chọn, ghi "đã chọn X vì Y" trong kế hoạch và báo cáo cuối.
2. **Bản đồ**: mỗi clip chính — các chỗ nhắc tới thứ NHÌN THẤY ĐƯỢC (vật, việc, nơi, người; "như hôm trước…") kèm mốc từ `word-timestamps.srt`; mỗi clip minh hoạ — đoạn nào quay gì (`half_XX.jpg`), đoạn đẹp nhất.
3. **Ghép cặp**: mỗi clip minh hoạ gắn vào câu nói khớp nghĩa nhất (ví dụ: "hàng ngày mình dành khoảng 15 phút để viết"
   ↔ clip quay sổ, tay viết). Đoạn trích dài đúng câu đó (thường 2–6 s; ý kéo dài thì tới 8–10 s), lấy đoạn hình đẹp
   nhất; clip minh hoạ dài có thể chia cho nhiều câu liên quan. Chỉ nối khi khớp nghĩa thật, không bịa đặt liên hệ.
4. **Mạch câu chuyện**: Claude TỰ sắp thứ tự clip chính theo nội dung (mở vấn đề, rồi diễn biến/giải thích, rồi kết), không theo thứ tự tên file; vlog sự kiện thì theo thời gian thật.
5. Viết `montage-plan.md` (mẫu dưới) trong thư mục chọn cảnh. Clip chính vào danh sách đoạn (mục 4); clip minh hoạ thì sau khi tạo dự án, đặt cảnh chèn hình trích dẫn tại đúng mốc câu nói trong kịch bản cảnh, chỉ chọn kiểu có mẫu (`../../layout-design/selection-guide.md`).
6. **Tự soát kế hoạch rồi dựng, không chờ** (`../../../working-standards.md` mục 2): soát `montage-plan.md` theo tiêu chí của mục này, sửa tới khi đạt rồi sang mục 4. Gửi kèm bản cuối để David góp ý.

Mẫu `montage-plan.md`:
```markdown
# Kế hoạch ghép — <tên>
**Câu chuyện:** <1–2 câu>
## Các clip
| Clip | File | Loại | Nội dung |
|---|---|---|---|
| c1 | IMG_0501.MOV | Chính | Nói về thói quen viết mỗi sáng |
| c2 | IMG_0502.MOV | Minh hoạ | Cận cuốn sổ, tay viết |
## Thứ tự trong video
1. c3 (0:00–0:42) mở đầu: … · 2. c1 (…) … — lý do sắp như vậy
## Liên kết trích dẫn (số khớp checks/links.jpg)
| # | Mốc video | Câu nói (clip, giây) | Chèn hình (clip, giây) | Lý do |
|---|---|---|---|---|
| 1 | 0:52–0:57 | c1 0:12 "hàng ngày mình dành khoảng 15 phút để viết" | c2 0:03–0:08 cận sổ, tay viết | nói về viết ↔ cảnh viết |
## Bỏ / cắt
- …
```

Ghi vào `montage-plan.md`: câu chuyện 1 dòng, khoảnh khắc (clip, giây), đoạn bỏ và lý do.

### 2c. Tiêu chí giữ / bỏ cảnh
**Thứ tự ưu tiên** khi chọn hay bỏ (Walter Murch): **cảm xúc > câu chuyện > nhịp > hình đẹp**. Cảnh rung mà có khoảnh khắc thật vẫn hơn cảnh đẹp mà trống.

**Giữ:**
- **Có cảm xúc là giữ** — cười, ngạc nhiên, lần đầu thấy, thở dốc, xúc động; kể cả rung/nhoè nhẹ.
- **Mốc câu chuyện**: xuất phát, chặng khó, điểm đến, phần thưởng — thiếu một mốc thì người xem hụt hẫng.
- Lời có ý/cảm xúc — trọn câu, không cắt giữa câu.
- Cảnh mở mỗi nơi mới 2–4 s (không lời cũng giữ) để người xem biết đang ở đâu.
- **Người khác trong khung: giữ hết** (khách, người bán, người đi cùng) — "vlog vốn không chỉ một mình mình"; không làm mờ mặt.
- **Cảnh tâm linh** (dâng hoa, khấn, tượng thờ): giữ.

**Bỏ:**
- Hỏng thật: trong túi/tối đen, che ống kính, nhoè nặng > 1 s **mà không có cảm xúc/lời**, quay sàn/tay.
- 0,5–1 s đầu/cuối clip lúc bấm quay/tắt máy (tay che, hình lắc mạnh).
- Quay lại cùng một câu / cùng một cảnh nhiều lần thì **Claude tự chọn lần tự nhiên và trọn nhất** (thường lần sau cùng); cảnh nào lần nào cũng hay thì ghép nhanh 2–3 s mỗi lần.
- Cùng một ý nói lặp nhiều lần thì giữ lần hay nhất.

**Nhịp (video cần nhịp điệu):**
- Đoạn **trầm quá** (đi bộ không lời, chờ, lặp cảnh) thì **tua 1,5–2×** kèm nhạc, mỗi lần còn khoảng 3–6 s — giữ cảm giác hành trình thay vì cắt hẳn; đoạn có lời/cảm xúc thì phát thường.
- Không để quá 20–30 s trôi qua không đổi gì (cảnh mới, nơi mới, điểm nhấn, thẻ chặng).
- **Nhịp cắt mục tiêu** (đo trên 10 Shorts nhiều lượt xem nhất, `cut-highlights/references/learn-from-leading-videos.md`): đoạn `lively` (sôi động) có lời khoảng 2,2–2,7 s/cảnh (vlog GaryVee 2,3 · tin Dat Bike 2,2 · Hormozi 2,7); đoạn `calm` (lắng) 4–6 s/cảnh. Một người nói liền thì không cần cắt dày — nhịp đến từ phụ đề và điểm nhấn.
- Video ít nhất 5 phút chia **chặng theo nơi chốn** (thẻ chương `StitchLine` cỡ lớn, chữ lấy từ lời hoặc tên nơi thật).

**Tông bắt buộc khớp cảnh** (nhạc theo tuyến nội dung, khối 09): mỗi đoạn tông theo cảnh của nó — vui, khám phá, leo dốc thì `lively`; tâm linh, ngắm cảnh lặng, tâm sự thì `calm` (không pháo giấy/boom/pop, chữ hiện chậm, nhạc piano). Đổi cảnh thì đổi tông;
không áp một tông cho cả video khi cảnh không khớp.

Kế hoạch ghép ghi rõ: tổng thời lượng nguồn và tổng thời lượng video, bảng đoạn bỏ (clip, giây, lý do: hỏng / trùng / đầu-cuối clip) và đoạn tua.

### 2d. Khung vlog: mở đầu · chào · hành trình · kết
Chuẩn tham khảo: kênh Jessie Luong (youtube.com/@jessieluongchannel), học từ 13 vlog, ưu tiên các video **gần đây nhất** (2023–2026: không có thẻ nhận diện kênh, đoạn ghép ngắn, nhanh). Chỉ học cấu trúc và nhịp — không chép hình, nhạc, thẻ của kênh.
1. **Mở đầu = đoạn GHÉP** (các dòng đầu của danh sách đoạn): cảnh ấn tượng nhất **cả chuyến**, mỗi cảnh câm 2 phách nhạc.
   **Độ dài KHÔNG cố định — do chất liệu và cảm xúc quyết định** (intro Haruku 16,7 s toàn cảnh selfie giống nhau là ví dụ sai): chỉ nhận cảnh THẬT SỰ khác (khác nơi / người / hành động); cảnh gần giống cảnh đã có thì bỏ dù intro rất ngắn. Câu nói là xương sống: 1 câu then chốt, câu thứ 2 chỉ khi nó tăng cảm xúc. Thước đo: bỏ cảnh nào mà intro không yếu đi thì bỏ. Gợi ý: chất liệu chủ yếu tự quay mặt nói thì 1 câu + tiêu đề trên 1–2 cảnh ≈ 5–8 s; vlog nhiều nơi, nhiều người ≈ 10–20 s.
   Thẻ tiêu đề nằm ngay trên đoạn ghép, ở dải cảnh câm (không chồng phụ đề) — chỉ ghi tên chương trình / tên nơi hoặc câu gọn, trọn ý, chỉ nói điều người quay đã nói, không thêm ý. 1–2 cảnh `voice` giữ tiếng thật + phụ đề nguyên văn: câu then chốt làm cảnh đầu (≈ 3 s), câu cảm xúc làm cảnh cuối. Nhạc riêng cho intro: `intro.music` = `intro-lively` (chuyến vui) | `intro-calm` (hành hương, từ thiện, ý nghĩa); cảnh câm tự dài 2 phách, cắt đúng nhịp. Claude **tự chọn kiểu theo nội dung**:
   - kiểu 1 (mặc định, đa số): đoạn ghép TRƯỚC, rồi tới lời chào;
   - kiểu 2: lời chào có câu chốt rõ ("Let's go", "vlog xin được bắt đầu") thì chào TRƯỚC, đoạn ghép chen ngay sau câu chốt.
   **Đa dạng là bắt buộc:** cảnh nơi chốn / toàn cảnh, người trong đoàn, hành động cao trào, biểu tượng của nơi đến (tượng, rồng, bảng tên điện), cảm xúc — KHÔNG quá 2 cảnh mặt người quay cận (vlog tự quay toàn selfie dễ ra 9 cảnh giống nhau). Chọn từ `checks/segments/` hoặc tờ 1 khung/giây của clip; mỗi cảnh vẫn xuất hiện lại ở đúng chỗ trong video. Chụp thử từng cảnh bằng `preview-stills.mjs` để soát.
   - kiểu 3 (7 trên 20 vlog Việt đã học — Lâm Vlog, Bắp Sam, SAM, Thương Lê): video có câu nêu NHIỆM VỤ / THỬ THÁCH / LỜI HỨA ("hôm nay mình sẽ…", "24 giờ…", luật + phần thưởng) thì câu đó lên đầu (0–5 s) kèm thẻ câu đắt `StitchLine` ghi tiền cược đúng lời (thời gian, số lượng, giải), rồi mới hành trình.
   Cảnh câm đoạn ghép: 2 phách bài intro ≈ 1,06 s — đúng nhịp 1,0–1,9 s của vlog Việt top (Khoai Lang Thang, Quang Linh, Kẻ Du Mục).
   **Flycam / cảnh rộng nhất** của chuyến ưu tiên làm cảnh đầu đoạn ghép và cảnh mở mỗi nơi mới (Khoai Lang Thang Cao Bằng, Quang Linh).
2. **Chào + bối cảnh** ngay sau mở đầu: câu chào / giới thiệu chuyến của người quay — đang ở đâu, mấy giờ, đi với ai, vì sao, hôm nay làm gì. Không có câu chào thì dùng câu nói bối cảnh rõ nhất. Không viết thêm lời.
3. **Hành trình theo thời gian:** mỗi điểm gồm: tới nơi, gọi tên (lời và thẻ địa điểm), xem/thử, rồi phản ứng; đoạn đi đường không lời tua thành đoạn chuyển chạy nhạc (cột `x<tốc độ>` của danh sách đoạn); giữ đoạn đùa với người trong đoàn.
3b. **Hiệu ứng theo lời (bắt buộc với vlog nói chuyện nhiều):** chọn theo chẩn đoán, chỉ trong kho có mẫu: cụm then chốt dùng câu đắt `StitchLine`
   (gọn, trọn ý, đúng lời, tối đa 4–5 chữ), lời liệt kê dùng thẻ bên `layout side-card`. Mật độ theo nội dung, vài kiểu hợp nhất; chữ không che mặt, không đè phụ đề (bước tránh che người). Chụp thử từng hiệu ứng bằng `preview-stills.mjs` trước render.
   **Âm lượng:** giọng mỗi clip đã cân về −20 LUFS lúc tạo dự án; nhạc theo chuẩn âm lượng chung (khối 09) — không chỉnh thủ công.
4. **Kết bằng lời của chính người quay** (20–40 s): tổng kết chuyến, rồi cảm xúc / lời khuyên, rồi hẹn lần sau, rồi chào; cảnh toàn đẹp nhất của nơi đến ở cuối, rồi mới tới màn chốt CTA. Xếp đoạn có câu tổng kết xuống cuối danh sách đoạn (theo thời gian nếu nó ở cuối);
   không có thì kết bằng cảnh toàn đẹp nhất — không viết lời tổng kết thay.

### 3. Cấu trúc chương trình
**Thời lượng do nội dung quyết định** — không có tỉ lệ hay con số mặc định. Giữ MỌI cảnh rõ nét, có nội dung, không trùng; chỉ bỏ đoạn hỏng (quay trong túi/tối đen, rung nhoè, quay sàn/tay, cảnh không rõ gì), đoạn trùng (cùng cảnh/cùng lời quay lại), chờ đợi thừa. Kết quả có thể chỉ còn 50% tổng nguồn (nhiều cảnh hỏng) hoặc gần 100% (cảnh nào cũng rõ, không trùng).
Đây là GHÉP, không phải highlight: không rút gọn thành clip ngắn trừ khi người dùng yêu cầu. Ghi trong kế hoạch: tổng thời lượng nguồn, tổng thời lượng video và lý do bỏ từng phần.
Mạch (chọn phần hợp với độ dài và nội dung):
1. **Teaser 3–4 s**: khoảnh khắc ấn tượng nhất (thường là cảm xúc cộng câu nói hay) kèm chữ nhấn gọn, trọn ý, đúng lời. Không thẻ "TẬP NÀY CÓ GÌ?".
2. **Tiêu đề 2,5–3 s**: thẻ câu đắt `StitchLine` trên dải cảnh câm, ghi tên chương trình hoặc lời trích, tên nơi.
3. **2–4 "vòng" — CHỈ vlog THỬ THÁCH/game** (0/12 vlog du lịch Việt top có thẻ vòng; vlog du lịch dùng thẻ chương theo nơi chốn
   + chương YouTube `chapters.py`), mỗi vòng mở bằng thẻ chương `StitchLine` kiểu `headline` (tên vòng gọn, đúng lời) — chia theo diễn biến thật (đến nơi, rồi gặp nhân vật, rồi khoảnh khắc chính, và tiếp tục như vậy), không bịa đặt sự kiện.
4. **Phát lại** khoảnh khắc cảm xúc nhất: thêm dòng `x0.4` kèm `mute` vào danh sách đoạn ngay sau đoạn đó.
5. **Kết**: lời tổng kết của chính người quay (mục 2d.4) thì màn chốt câu đắt nguyên văn. Không lời mời do Claude viết.

Đoạn đi lại/chờ đợi: tua 1,5–1,8×. Đoạn không lời mà cần nối: tua nhanh, tắt tiếng.

**Không hiện ghi chú kỹ thuật lên video** (shared-rules mục 4): không nhãn tốc độ ("×1,6", "TUA NHANH", "×0,5"), không "SLOW-MO"/"Xem chậm", không thông số máy quay/frames hình. Tua nhanh, phát chậm cứ làm — người xem tự cảm nhận;
chữ trên màn hình chỉ dành cho nội dung (lời nói, cảm xúc, tên, địa điểm).

### 4. Danh sách đoạn và dựng
Viết `<thư mục chọn cảnh>/segments.tsv`, mỗi dòng một đoạn theo thứ tự phát: `<tệp>\t<giây vào>\t<giây ra>[\tmute][\tx<tốc độ>]` (đường dẫn tệp tính từ thư mục chứa danh sách). Cắt đúng ranh giới từ (`word-timestamps.srt`). `mute` giữ hình, tắt tiếng (cảnh câm của đoạn mở đầu);
`x1.6` tua đoạn đi đường không lời; `x0.4` kèm `mute` phát chậm khoảnh khắc cảm xúc. Các đoạn được chuẩn về khung của đoạn đầu, 30 hình/giây, tiếng 48 kHz, mờ tiếng 15/30 ms ở mỗi mối.
```bash
zsh $SKILL/scripts/create-video.sh vlog-<tên> "<thư mục chọn cảnh>/segments.tsv"    # chạy nền → dự án mới, phiếu mã B6
```
Từ đây đi đủ phiếu như mọi video: chép lời nguồn đã nối, phụ đề, chẩn đoán, kịch bản cảnh **chỉ chọn trong kho có mẫu** (`../../layout-design/selection-guide.md`;
`check-effects-have-models.py` chặn kiểu đã lưu trữ), tránh che người, chụp thử, `render-layers.mjs`, `export-final.py`, `check-final.py`. Giới thiệu nhân vật dùng cảnh tự vẽ `drawing` `StitchLine` thẻ tên (mẫu The Diary Of A CEO); thẻ tiêu đề trên dải cảnh câm dùng câu đắt `StitchLine` với chữ gọn, trọn ý, đúng lời hoặc tên chương trình, tên nơi.
**Không hiện ghi chú kỹ thuật lên video** (shared-rules mục 4): không nhãn tốc độ, không "SLOW-MO", không thông số máy quay.
Nhạc theo tuyến nội dung (khối 09: `route` trong `motion/src/projects.js`), Claude tự chọn.

### 5. Phát hành, giao và sửa theo góp ý
Vlog đăng YouTube dài hơn 3 phút: màn kết YouTube và `chapters.py` (chương theo nơi chốn). Chuyến dài hơn 25 phút: đề xuất tách phần (mỗi phần một video) — Claude tự quyết theo nội dung, ghi báo cáo. Phát hành theo `../../shared-rules.md` mục 7; thumbnail và ảnh bìa dọc theo khối thumbnail (khối 14) `../../modules/14-thumbnail/README.md`: kiểu A, D1, D2 dựng bằng `automation/image-tools/identity-template/render-identity-image.py`, kiểu B, C bằng trang HTML ghép chữ; chép `../../modules/16-metrics-analysis/metrics-form.md` thành `metrics.md`.
Gửi bản cuối, bảng mạch chương trình theo mốc, các đoạn bỏ và lý do. Góp ý kiểu "bỏ đoạn 0:13–0:16" thì sửa dòng tương ứng trong `segments.tsv` và dựng lại trong dự án mới.

### 6. Bản dài từ nhiều file của MỘT buổi nói chuyện (máy quay tách file)
Khi các file gốc là một buổi liền (máy quay tự tách file, cùng góc máy) và David muốn bản dài **bỏ một số ý** ("cắt ý X", "ý chưa trọn thì cắt"):
- **Chọn đoạn theo ý, không theo câu then chốt**: đọc lời cả buổi, đánh dấu ý phải bỏ theo yêu cầu và lằn ranh kênh, giữ phần còn lại theo thứ tự buổi nói. Trong mỗi đoạn giữ nguyên — không cắt lặng, "ờ/ừm" (shared-rules mục 2). Điểm cắt bắt vào chỗ lặng gần nhất (±0,6 s).
- Lời cả buổi chép trên bản xem nhẹ có **câu ảo che lời thật** ("Hãy subscribe…" = mất 30 s lời, không phải chỗ lặng) thì chép lại riêng phân đoạn đó (`hallucinated-transcript.py`) trước khi quyết cắt hay giữ phân đoạn ấy.
- Các đoạn giữ lại thành dòng của danh sách đoạn `.tsv` (mục 4), đoạn mở đầu đặt trên cùng; `create-video.sh` nối thành một nguồn rồi chép lời lại trên nguồn mới.
- **Phụ đề**: soát HẾT: sửa chữ Whisper nghe sai rõ trong `word-timestamps.srt`, bỏ câu không rõ (không đoán).
- Nhận người nói bằng giọng (`edit-podcast/scripts/split-speaker-turns.py`) hay lẫn giữa câu ở quán ồn thì không tô viền phụ đề theo người khi chưa nghe lại được.
- Nhạc: phần chính luân phiên hai bài cùng tuyến, không lặp một bài cả tiếng.
- Render tốn dung lượng ổ đĩa: đo chỗ trống trước khi render; bản thô và bản cuối cần khoảng hai lần (9 Mbps × thời lượng).
