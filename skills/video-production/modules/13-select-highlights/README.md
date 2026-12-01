---
description: "Khối 13 chọn khoảnh khắc highlight: lập bản đồ toàn bộ video, chọn ý theo bốn câu hỏi."
---

# Khối 13-select-highlights: Chọn khoảnh khắc highlight: lập bản đồ toàn bộ video, tự chọn ý theo 4 câu hỏi, chọn câu, bố trí lời kêu gọi, cắt và kiểm lời

**Dùng trong:** highlight
**Đầu vào:** video dài / dự án gốc
**Đầu ra:** options.json, cuts/<id>.mp4 + map + kiểm lời, cut-plan.md
**Tham số hồ sơ:** highlight: *
**Sửa khối này thì chạy lại:** dựng lại clip bằng khuôn duy nhất (`create-video.sh`, `apply-highlights.py`) → 05 → 17

**File thật (code, một bản duy nhất):**
- `cut-highlights/scripts/{create-highlights.sh,check-loudness.py,cut-highlights.py,silences.py,apply-highlights.py}`

## Cách làm

### 0. Nhận loại video gốc (quyết định cách dựng)
| Video gốc | Nhận ra | Highlight ra | Dựng bằng |
|---|---|---|---|
| **Tự quay có người nói** (talking-head, ngang hoặc dọc) | thấy người trong hình; chưa có chữ/phụ đề đốt sẵn | hình người nói, cùng khung video gốc, phủ hiệu ứng như skill gốc | bước 7A — `edit-video-by-style` |
| **Podcast / video toàn đồ hoạ** (sân khấu, sóng âm, thẻ — ví dụ: bản dựng của `edit-podcast`) | không có người; đồ hoạ, phụ đề, thanh thời gian đốt sẵn | podcast đồ hoạ **cùng khung nguồn** dựng lại từ tiếng gốc, cùng phong cách + tên tập (`STAGE`) + người nói của bản gốc | bước 7B — `edit-podcast` |
| **Video đã dựng có người nói** (bản `edit-video-by-style` đã phủ chữ/phụ đề) | có người + chữ/phụ đề đốt sẵn | như hàng 1, nhưng dựng từ **bản sạch** `media/source-video.mp4` của dự án gốc (không chồng 2 lớp chữ) | bước 7A |
| Không rõ / đã đốt chữ mà không tìm được dự án gốc | — | **hỏi David** bản thô hoặc thư mục dự án; không phủ thêm phụ đề lên phụ đề | — |

Nếu người dựng cắt thẳng hình đồ hoạ ngang rồi đặt vào khung dọc thì kết quả **không đạt** (chữ nhỏ, bố cục ngang bị hỏng, thanh thời gian hiện thời lượng của bản dài); người dựng luôn dựng lại từ đầu.

### 1. Môi trường + dự án
```bash
zsh $BASE/scripts/check-environment.sh
zsh $SKILL/scripts/create-highlights.sh "<thư mục dự án gốc | video dài>" <tên-ngắn> ["<phụ đề .srt/.vtt>"]   # chạy nền; dòng cuối = $P
```
Kết quả nằm ở `~/Movies/videos/<mã video gốc>/<ngày>-<tên>/3-highlights/`: `source.<ext>`, `type.txt` (podcast · self-filmed · unclear), `checks/source/`: `transcript.srt`, `word-timestamps.srt`, `loudness-005s.txt` (độ lớn tiếng mỗi 0,05 s), `frame-sheet.jpg`; từ dự án gốc thêm `captions-source.js` (lời đã sửa chính tả — nguồn chữ chính), `scenes-source.js` (tên tập, người nói, kịch bản gốc), `source-project.txt`. Khi đầu vào là file video, skill chép lời bằng whisper.cpp và `large-v3-turbo` (không dùng faster-whisper hay pip); khi `type.txt = unclear`, người dựng xem `frame-sheet.jpg` rồi quyết định theo bảng bước 0.
Người dựng không dùng câu do Whisper bịa đặt (`../../shared-rules.md` mục 1 "Nội dung") làm câu chọn.

### 2. Bản đồ cả video (bắt buộc, trước khi chọn câu)
Người dựng đọc hết toàn bộ lời (ưu tiên `captions-source.js`, không có thì dùng bản chép lời; sửa chính tả bằng `youtube-captions.srt`), ghép thành câu hoàn chỉnh, rồi ghi vào đầu `$P/cut-plan.md`:
- **Nỗi đau** video giải quyết và **lời hứa cốt lõi** — mỗi thứ một câu nguyên văn kèm mốc.
- **Lời kêu gọi**: liệt kê MỌI câu kêu gọi kèm mốc, xếp theo độ mạnh; đánh dấu **lời kêu gọi chính** (việc người nói muốn người xem làm nhất) và câu **mạnh nhất về cảm xúc** (hai câu này thường khác nhau, có thể dùng cả hai). Ghi rõ video có câu "Vấn đề:/Kết quả:" không.
- **Các ý lớn** theo thứ tự video (mốc bắt đầu, 1 câu nguyên văn tiêu biểu). · **Lằn ranh**: câu nào bị loại (bước 5).

Gán vai cho từng câu:
- **HOOK** (câu chạm) — câu mở mạnh, có xung đột, nghịch lý hoặc chạm nỗi đau, đứng riêng vẫn hiểu.
- **RECOGNITION** (dấu hiệu) — tình huống người xem nhận ra mình. · **ROOT_CAUSE** (gốc rễ) — giải thích vì sao gặp vướng mắc / điều nghịch lý cốt lõi.
- **STEP** (bước) — một bước trong cách làm. · **ACTION** (hành động) — lời giao việc cụ thể ("dừng video, viết ra…", "trong 48 giờ…").
- **CALL_TO_ACTION** (lời kêu gọi) — mời bình luận/làm theo, câu hỏi kết, "Vấn đề:" / "Kết quả:". · **RESULT** (kết quả) — điều thay đổi khi làm được.
- **STORY** (chuyện kể) — kể chuyện cá nhân. · **FILLER** (phần thừa) — chào hỏi, lặp ý, "như mình nói ở trên", chuyển đoạn, từ đệm.

### 3. Tự chọn ý theo 4 câu, rồi chọn câu cho từng clip
**AI không hỏi David chọn đoạn.** Bốn câu hỏi `context`, `complete_idea`, `takeaway`, `remainder` ở đầu `cut-highlights/SKILL.md` là tiêu chí chọn; số clip và độ dài theo ý, không có số cố định.
Từ bản đồ bước 2, liệt kê các **khoảnh khắc ứng viên** (một chuyện kể, một nghịch lý, một con số gây sốc, một lời khuyên làm được ngay…) kèm mốc; chấm theo 4 câu trước, rồi theo câu mở (mục 6 "Cắt ghép + tự kiểm" dưới). Giữ các ý đạt đủ 4 câu, khác nhau rõ (luật bốn bước làm việc), đặt tên clip A (mạnh nhất), B, C… Với **mỗi clip**, chọn câu phục vụ lời hứa cốt lõi hoặc ý lớn của khoảnh khắc đó:
1. Một câu HOOK mạnh nhất (lấy từ đâu cũng được).
2. 1–2 câu RECOGNITION / ROOT_CAUSE nối tự nhiên với câu chạm — là ý chính của cả video, không phải chi tiết phụ.
3. Đúng **một** việc ACTION — ưu tiên việc làm được ngay khi đang xem; là việc lời kêu gọi chính nhắm tới. Bỏ nhãn "bước 1" nếu clip không có các bước kia (bắt đầu câu ở chữ sau nhãn).
4. **Lời kêu gọi chính** — nếu clip có; thêm câu mạnh nhất về cảm xúc + RESULT nếu chúng làm điểm chốt cảm xúc mạnh hơn.
5. Chỉ thêm STORY/STEP khi thiếu nó thì hành động không hiểu được, và vẫn trong giới hạn thời gian.

6. **Câu mở đầu** chấm theo: bất ngờ / kết quả lớn ("họ sống thọ… không bị bệnh tật nhiều") = **tiền cược** (sinh mạng, tiền, "còn 5 phút để sống") = **kết quả trước, quá khứ sau** ("3 năm sau khi bị chê… gọi vốn 5 triệu USD") = **câu đố cho người xem** ("bạn đoán được…?") > câu khiêu khích / con số danh sách ("3 bài học…") > câu hỏi day dứt ("tại sao… không phải thuốc thang") > nỗi đau cụ thể > lời than chung. Câu mở có thể là một vế ngắn 2–4 s đặt trước câu chạm.
7. **Chừa cho bản đầy đủ** (luật 10): ghi trong cut-plan.md chuyện hoặc ý mở rộng nào được giữ lại cho bản đầy đủ; không chừa phần kết của ý trong clip.

8. **Thẻ tiêu đề mở đầu** (luật 7): chọn **ý then chốt nhất** của từng clip, viết gọn và trọn ý, chỉ nói điều người nói đã nói trong clip, ghi kèm mốc câu gốc.

Các clip không dùng chung câu chính; một câu kêu gọi mạnh có thể dùng lại ở 2 clip khi mỗi clip có chạm + ý khác nhau.
Ghi ngắn trong cut-plan.md vì sao chọn các khoảnh khắc này và bỏ các ứng viên khác.

### 4. Bố trí lời kêu gọi (tự chọn cho từng video)
Người xem video ngắn quyết định ở lại trong vài giây đầu và nhiều người không xem tới cuối thì lời kêu gọi không mặc định nằm cuối. Chọn MỘT kiểu hợp mạch nội dung (ghi kiểu + lý do vào cut-plan.md):

| Kiểu | Bố trí | Hợp khi |
|---|---|---|
| **Thách thức mở đầu** | Câu kêu gọi/việc cần làm LÀ câu chạm (0–3 s) → ý chính giải thích vì sao → chốt lại bằng kết quả | Câu kêu gọi tự nó gây tò mò hoặc thách thức ("Trong 48 giờ, hãy viết ra…") |
| **Giao việc sớm, chốt cuối** | Chạm → ý chính → giao việc sớm (khoảng 8–15 s) → kết quả → các câu kêu gọi dồn thành cao trào cuối | Mặc định cho video dạy cách làm: người rời sớm vẫn kịp nhận việc, người ở lại nhận lời mời bình luận |
| **Cao trào cuối** | Chạm → dấu hiệu → gốc rễ dồn nén → hành động + kêu gọi ở đỉnh cảm xúc cuối | Video kể chuyện, cảm xúc tăng dần; câu chạm đã đủ giữ người xem |
| **Vòng lặp** | Câu cuối nối ngược về câu chạm (câu hỏi cuối được câu đầu trả lời, hoặc câu cuối lặp ý câu đầu — Tony Robbins "3 chữ P", Hormozi) | **Mặc định khi clip tối đa 35 s và có cặp câu như vậy**; nền tảng tự phát lại — tăng lượt xem lại |

Bất kể kiểu nào:
- **Câu kêu gọi chính có thể xuất hiện 2 lần** — lời nói một lần ở vị trí đã chọn, và **chữ nguyên văn** của nó ở màn chốt 4 s cuối. Không lặp lời nói hai lần trừ khi chính người nói đã nhắc lại trong video.
- **Điểm chốt cảm xúc** ở câu mạnh nhất (bằng dựng, không bằng chữ thêm): chữ to đúng cụm then chốt nhất **đúng lúc người nói nói cụm đó** (ngắn để chữ đạt cỡ lớn — tối đa khoảng 14 ký tự/dòng, ví dụ: "MÃI MÃI / KHÔNG THỂ HIỂU"); câu làm điểm chốt cảm xúc đánh `zoom: true` để giữ nguyên câu, không rút lặng (khung không dồn — `shared-rules.md` mục 2 "Nhịp"); 1 s lặng sau câu hỏi để người xem kịp nghĩ.
- Kiểu nào cũng phải đạt bước 5 (hiểu được khi xem riêng) — đổi chỗ mà câu mất nghĩa thì chọn kiểu khác.

### 5. Kiểm clip hiểu được khi xem riêng + lằn ranh nội dung
Đọc nối các câu theo thứ tự đã bố trí như người chưa xem bản đầy đủ. **Người xem clip là người xem độc lập:** xem một mình phải biết hoàn cảnh là gì và clip nói gì; thiếu hoàn cảnh thì thêm câu nguyên văn nêu hoàn cảnh, không có thì bỏ clip. **Chấm riêng từng clip** theo câu hỏi gốc của khối lọc nội dung (khối 00): giúp làm chủ bản thân hoặc làm chủ công việc thêm một bước; đoạn chỉ nói về cảm xúc thì không đạt, dù câu nghe có vẻ then chốt. Người dựng loại hoặc thay câu khi:
- Có từ trỏ chỗ khác: "ở trên", "như mình vừa nói", "bước 2" mà không có bước 1, "cái này"/"phương pháp này" chưa nói là gì.
- Hành động không làm được nếu không xem bản đầy đủ; câu cắt giữa chừng, mất chủ ngữ hoặc mất ý; đổi chỗ làm lệch nghĩa.

Người dựng loại mọi câu liên quan tới **lằn ranh** (`../shared-rules.md` mục 1 "Nội dung"). Câu bị loại mà là câu chủ chốt thì báo David, **không tự sửa lời**.
Clip không có câu ACTION hoặc CALL_TO_ACTION dùng được thì không dừng: kết ở câu chốt ý, clip vẫn phải đạt `takeaway` (`cut-highlights` luật không tự động vào mạng xã hội và quyền riêng tư); không thêm chữ, không ghép câu kêu gọi từ chỗ khác.

### 6. Cắt ghép + tự kiểm
Viết `$P/options.json` — mỗi clip một mục trong `options` (A, B, C…), câu **theo thứ tự phát trong clip**; mốc `start`/`end` = chữ đầu / chữ cuối của câu (tra `checks/source/word-timestamps.srt`), `text` = nguyên văn câu (từ captions-source.js nếu có):
```json
{"options": [
  {"id": "A", "layout": "Giao việc sớm, chốt cuối", "selection": {"context": "…", "complete_idea": "…", "takeaway": "…", "remainder": "…"}, "pieces": [
    {"start": 4.60, "end": 8.30, "role": "HOOK", "text": "…nguyên văn…"},
    {"start": 263.35, "end": 269.28, "role": "ACTION", "text": "…"},
    {"start": 379.12, "end": 384.72, "role": "CALL_TO_ACTION", "text": "…", "zoom": true}]},
  {"id": "B", "layout": "Vòng lặp", "pieces": [ … ]}
],
 "end_card": {"title": "<tên tập gốc>", "speaker": "<tên người nói>"}}
```
**Rà soát mốc theo độ lớn tiếng** (mốc từ Whisper thường lệch 0,5–1,6 s ở chỗ ngắt câu: chữ đầu bị kéo sớm vào khoảng lặng — cắt theo đó tràn đuôi chữ câu trước; chữ cuối kéo dài vào câu sau):
```bash
python3 -I $SKILL/scripts/check-loudness.py "$P"           # dải █/▁ quanh từng mốc + mốc đề xuất
```
Mốc ngoài `options.json` (cắt bản theo hướng, nối đoạn): `break-points.py <video> <giây>…` (khối 02). Người dựng sửa options.json theo mốc đề xuất. "⚠ lệch > 1 s" thì nhìn dải xác nhận; "⚠ nói liền" thì giữ mốc Whisper, hoặc lấy luôn chữ nối ("Nhưng…") nếu câu vẫn đúng nghĩa, rồi để bước kiểm lời quyết. Rồi:
```bash
python3 -I $SKILL/scripts/cut-highlights.py "$P"          # cắt bản kiểm lời cuts/A.mp4, cuts/B.mp4… (chạy nền)
```
Kết quả: `cuts/<id>.mp4` (khung như nguồn) + `cuts/<id>.md` (4 câu, lời đọc nối, mốc đoạn ghép, bảng cắt, tổng thời lượng, **kiểm lời**) + `cuts/<id>-map.json`
+ `cuts/<id>-check.txt`. Thiếu `selection` thì script dừng. Script tự: lùi 0,15 s / thêm 0,25 s · gộp câu liền nhau (tối đa 0,6 s) · cắt lặng > 0,6 s giữa câu · **chèn** 1 s lặng (giữ khung cuối) sau CALL_TO_ACTION kết bằng "?" và sau CALL_TO_ACTION cuối clip — không lấy tiếng nguồn phía sau vì câu kế có thể nói liền · `zoom: true` giữ nguyên câu, không dồn khung · **cắt cứng** ở mỗi điểm nối + **rút khoảng lặng ít nhất 0,45 s trong câu** (`silences.py`, trừ câu `zoom`) · fade âm ở điểm nối · tiếng fltp 48 kHz stereo · **chép lời lại bản cắt** và so với `text`.
**Kiểm lời phải khớp**: chữ thừa ở điểm nối là do tràn đuôi câu bên cạnh thì thu hẹp mốc; chữ thiếu là do bị cắt cụt thì nới rộng mốc; lệch kiểu "nhé/nhá" là
Whisper nghe khác (bỏ qua). Người dựng cắt lại tới khi không còn chữ thừa hoặc thiếu.
Ghi tiếp vào `cut-plan.md`: kiểu bố trí + lý do, tông từng câu, ý chừa cho bản đầy đủ, bảng cắt.

