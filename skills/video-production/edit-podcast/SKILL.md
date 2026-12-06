---
name: edit-podcast
description: Biến một podcast (file âm thanh mp3/m4a/wav, hoặc video podcast — skill chỉ lấy phần âm thanh, bỏ phần hình) thành video đăng được ngay, trong đó TOÀN BỘ khung hình là motion graphics, cùng phong cách edit-video-by-style. Sân khấu nền chạy suốt video (ý đang bàn, sóng âm đổi màu theo người nói, 1–2 người, thanh thời gian còn lại), phụ đề đầy đủ, cảnh minh hoạ nối tiếp theo lời nói, màn chốt nguyên văn; skill chỉ dùng nội dung gốc, giữ trọn, không cắt. Khung xuất theo nguồn (nguồn ngang thì xuất 16:9; nguồn dọc hoặc chỉ có âm thanh thì xuất dọc) trừ khi người dùng yêu cầu khác; skill kết thúc bằng bước phát hành (tiêu đề, chương, teaser, thumbnail không có khuôn mặt khi xuất ngang, ảnh bìa dọc không có khuôn mặt khi xuất dọc). Dùng khi người dùng nói "podcast", "làm video từ file ghi âm", "video toàn animation", "không có hình gốc", "audiogram", "biến bài nói/tập podcast thành video", hoặc đưa file âm thanh (hay video podcast) và muốn có hiệu ứng thay cho hình quay — kể cả khi chỉ gửi file mà không nói rõ.
---
# Podcast thành video toàn motion graphics

> **Thẻ bước (bắt buộc với mọi AI, quy trình phiếu việc (mã A10)):** dự án tạo bằng `create-podcast.sh` thì phiếu việc quy trình **quy trình dựng podcast thành video đồ hoạ (mã B7)** tự mở. Mỗi bước: `python3 -I <repo>/automation/work-ticket/work-ticket.py next <dự án>` → đọc trọn file nó chỉ → chạy đúng lệnh của repo → `work-ticket.py done <dự án> <bước>`. Thứ tự bước, bằng chứng và lệnh kiểm: `automation/work-ticket/leaves/B7.json`. Không báo hoàn thành khi `work-ticket.py check <dự án>` chưa đạt; giao chỉ qua `ready-to-post.sh send`. Làm từ video gốc trong dự án mới; chỉ sửa bản cũ khi David nói "sửa". Không viết script thay lệnh xuất (`export-final.py`, `export-show.mjs`) hay lệnh chuẩn âm.

**Chọn hiệu ứng trước khi viết cảnh** (thẩm mỹ theo bộ nhận diện chung). Áp dụng [hướng dẫn dùng chung](../layout-design/selection-guide.md) bước 2b (biến thể của bộ nhận diện) và 4d cho đầu vào này. Chọn bố cục, hiệu ứng và nhịp theo ý và hình mẫu. Xem thử để kiểm tra mặt người nói ở các điểm chuyển. Nếu mẫu thiếu công cụ, chuyển thể hoặc ghi lý do chọn ứng viên khác. Xem các cảnh liên tiếp trên video thử để xác nhận bố cục, nhịp và vùng an toàn.

**Đọc trước:** `../shared-rules.md` (mục 8) · hồ sơ `../brand-profiles/podcast.md`. Lỗi thường gặp: đọc phần của `$BASE` và phần của skill này.

David đưa **một tập podcast** (file âm thanh, hoặc video mà David không muốn dùng hình). Mục tiêu: video **đăng được ngay**, mọi khung hình là đồ hoạ chuyển động theo lời nói. Vì không có hình người, skill dùng **sân khấu nền** (`stage.jsx`) chạy suốt video để lấp khoảng trống, các cảnh đặt lên trên.

Skill này dùng chung template Remotion và phần lớn script của skill gốc — `$SKILL` = thư mục chứa file này (trong repo: `skills/video-production/edit-podcast`), `BASE=$SKILL/../edit-video-by-style` (đường dẫn tính từ repo, giống nhau với mọi AI và mọi máy).
Luật nội dung của skill gốc vẫn áp dụng. Lệnh chạy quá 2 phút thì chạy nền. Claude giữ task list theo các bước.

**Không hỏi** (`../../working-standards.md` mục 2 "Có quy trình thì tự động hoàn toàn, chưa có thì duyệt bốn phần"): chữ thumbnail, tên các phần (TOPICS), nền lắng hay lưới tối do Claude tự chọn theo khối. Claude chạy liên tục tới bản cuối, không trình bốn phần (đã có quy trình): chụp thử mọi cảnh mới để Claude tự rà soát (khối 17) rồi render, không chờ David chốt. Luật về dừng giữa chừng và báo cáo cuối có "đã chọn X vì Y": `../shared-rules.md` mục 8.


## Luật riêng (kiểm lại trước khi bàn giao)

Luật chung về video ở `../shared-rules.md` (chữ đúng lời David, không cắt video dài, hình, nhận diện, phát hành, số liệu). Luật RIÊNG của podcast:

- **Chỉ nội dung gốc**: Claude không ghép thêm lời, không dùng giọng đọc máy (trừ ngoại lệ video AI cho trang Facebook của luật video đúng lời David, `../shared-rules.md` mục "Nội dung"), không tự đặt nhãn người nói ("Người dẫn", "Khách mời"…). Tên người nói chỉ ghi khi có trong lời nói hoặc do David cung cấp; tên chương trình chỉ ghi khi David cung cấp.
- **Không cắt gì** (shared-rules mục 2 "Nhịp"): giữ cả khoảng lặng, ngập ngừng, câu nói lại, phần đầu và phần cuối. Nội dung chạm lằn ranh chỉ được cảnh báo ở phiếu lọc, David quyết định. Riêng highlight podcast thì cắt sạch (skill cut-highlights, `create-podcast.sh … trim-excess`).
- **Kích thước vừa phải** (không phóng to lại): lớp phủ 1,08× (ngang) / 0,88× (dọc), cảnh toàn màn hình 0,88×, chữ lớn tối đa 120 px, ý đang bàn tối đa 118 (ngang) / 104 (dọc). **Phụ đề:** ngang 36 px; dọc cụm 5–8 chữ cỡ 58 (shared-rules mục 3 "Phụ đề"). Chữ lớn dùng `VIETNAMESE_LINE_METRICS` (podcast-frame.js), không dùng `lineHeight: 1`.
- **Khung ba đoạn** (khối 06): mở đầu đại diện là teaser nguyên văn (`teaser.py`, một ý trọn nguyên văn, tối đa khoảng 30 giây với tập trên 3 phút, chiếu lặp, tập vẫn giữ trọn), rồi intro riêng 3–6 giây (`IntroTitle` chỉ có chữ "TRAINER DAVID CƯỜNG" trên cảnh minh hoạ đẹp nhất của tập), rồi nội dung. Không bìa ghép trước video. Ảnh bìa là tệp riêng ở bước phát hành: **thumbnail** ngang khi xuất ngang VÀ đăng YouTube, **ảnh bìa dọc** 1080×1920 khi xuất dọc. `COVER` chỉ bật khi David yêu cầu.
- **Không ghi số tập, ngày ghi âm hay bất kỳ thông tin phát hành nào lên video** — Claude không đặt `STAGE.episode`, không hỏi; dải đáy chỉ có thanh thời gian.
- **Thanh thời gian** nằm ở đáy vùng an toàn (thời gian đã chạy · "còn m:ss") suốt video, trên mọi cảnh — trừ podcast dọc trích ngắn: không có thanh thời gian (không video nào có thẻ cuối; `asset-library/shared-identity.md` mục 1 "Thành phần cố định").
- **Màn chốt** `callToAction` cuối video: ô câu chốt giữa sân khấu là **nguyên văn câu David nói cuối tập** (shared-rules 1). "Vấn đề / Kết quả" chỉ dùng ở bài đăng; "gỡ" chỉ đưa lên video khi David nói trong tập.
- Claude không làm bản cho app chỉnh sửa (CapCut/DaVinci); sau khi David chốt: bản cuối vào `<tập>/ready-to-post/` + `ready-to-post.sh send <tên tập>`, dọn file tạm rồi đưa dự án lên Drive (`clean-episode.py` rồi `save-to-drive.sh`, khối 17).
- **Học nhịp từ 50 video Hieu Nguyen** (`references/learn-from-hieu-nguyen-50.md` — học nhịp và cách trình bày; lời là của David, không thêm lời, không dùng lời mẫu):
  - **Mật độ hình:** hình minh hoạ phủ **theo nội dung**: đoạn có con số, so sánh, quy trình, ví dụ cụ thể thì có hình; đoạn tâm sự, cảm xúc thì giữ sân khấu nền. Tổng thời lượng phủ hình là kết quả để đo, không phải chỉ tiêu (lần đo ngày 06/11/2026: khoảng 30%; David xác nhận hai lần ngày 06/12/2026); không để trống lâu ở phần đầu; không phủ kín. Đoạn chạm lằn ranh không vẽ hình.
  - **Ngoại lệ tạm (David 28/11/2026):** podcast giữ sơ đồ và minh hoạ hiện có cho tới khi học được mẫu podcast hoặc có mẫu khác thay thế được; video người nói chỉ dùng hiệu ứng có mẫu (`asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho").
  - **Loại cảnh:** ưu tiên **sơ đồ nói thay lời** (`diagram`, khối 07) cho câu có cấu trúc, hoặc **ảnh thật trong khung bo góc** (`diagram` mode `photo`) khi lời nói nhắc tới người / nơi / tổ chức có thật. `illustration` cho câu ngắn không có cấu trúc. Giữa các cảnh: sân khấu + phụ đề.
  - **Bản đồ chương tích luỹ** (tự bật khi có ít nhất 3 TOPICS và tập dài): mỗi phần thêm thẻ số + tên phần; trước màn chốt, sân khấu hiện cả bản đồ làm phần tóm tắt.
  - **Mô tả**: 2–3 đoạn tóm tắt (ý của David) + chương + liên kết tới tập liên quan + liên kết tài nguyên do David cung cấp.
  - **Mục tiêu cuối**: để người xem *thấy hành động*, câu giao việc cụ thể nhất của tập có màn `action`.
- **Học từ 20 podcast Việt** (`references/learn-from-20-vietnamese-podcasts.md`):
  - **Thẻ chương**: sân khấu tự hiện "PHẦN n" ở đầu mỗi `TOPICS` (khi có ít nhất 2 TOPICS); `chapters.py` ghi chương YouTube từ TOPICS.
  - **Teaser** là mở đầu đại diện (khối 06): sau render, Claude chạy `teaser.py` với 2–3 câu then chốt cùng tông cả tập (trọn câu, nguyên văn).
  - **Thumbnail theo mẫu cố định** cho mọi tập, không có số tập, không có khuôn mặt — mẫu ở khối thumbnail (khối 14).
  - **Nền "lắng"** cho tập tâm sự / thiền: `STAGE.background = [{at: 0, src: 'background-1.jpg'}, …]` (ảnh hoặc tranh do David cung cấp hoặc có giấy phép, trong `motion/public/`) — chuyển động rất chậm, phủ tối; nếu không có thì dùng lưới tối mặc định.
  - Tập rất dài được giảm mật độ cảnh, vẫn phủ theo nội dung: sân khấu + thẻ chương + TOPICS là đủ.
  - Tài liệu podcast QUAY NGƯỜI để dùng sau này: `references/podcast-filmed-people.md`.

## Công thức — Podcast · hồ sơ `podcast`
| # | Bước | Khối |
|---|---|---|
| 1 | Môi trường + dự án (mục dưới) · khung xuất *(bước nhẹ)* | [01](../modules/01-transcription/README.md) · [04](../modules/04-framing/README.md) |
| 2 | Chép lời + phụ đề *(chép lời là bước nhẹ)* | [01](../modules/01-transcription/README.md) · [03](../modules/03-captions/README.md) |
| 2b | Thumbnail (ngang + YouTube) hoặc ảnh bìa dọc (xuất dọc): mẫu không có khuôn mặt gồm nền hoạ tiết + một hình theo ý của tập + tiêu đề ngắn + "DAVID · PODCAST", không lộ các bước giải pháp | [14](../modules/14-thumbnail/README.md) |
| 3 | Tách lượt người nói (`PY=$(zsh $SKILL/scripts/install-python.sh)` → `$PY $SKILL/scripts/split-speaker-turns.py "$P" [số người]` — **podcast 1 người ghi `1`**, nếu không ghi thì cách dự phòng mặc định là 2 người) · sóng âm (`$PY $SKILL/scripts/audio-envelope.py "$P"`) · sân khấu, TOPICS, PHẦN n, nền lắng | [12](../modules/12-podcast-stage/README.md) |
| 4 | Phong cách · **tuyến nội dung → nhạc nền** (`project.route`, bắt buộc) | [10](../modules/10-brand-identity/README.md) · [09](../modules/09-audio/README.md) |
| 5–6 | Chẩn đoán (`python3 -I $BASE/scripts/diagnosis.py "$P"` + mục `## Chẩn đoán` trong `scene-plan.md`, thiếu thì công cụ chặn render) → tự chọn lớp thông tin, kiểu cảnh ([selection-guide](../layout-design/selection-guide.md)) · cảnh minh hoạ (bố cục tự cân) · màn chốt nguyên văn | [07](../modules/07-illustration-scenes/README.md) · [08](../modules/08-ending/README.md) |
| 7–9 | Chụp thử → Claude tự rà soát → render → kiểm (mục dưới) | [17](../modules/17-quality-control/README.md) · [09](../modules/09-audio/README.md) |
| 10 | Phát hành: teaser khi tập đủ dài, chương, màn kết, số liệu | [15](../modules/15-publishing/README.md) · [16](../modules/16-metrics-analysis/README.md) |

### 1. Môi trường + dự án
```bash
zsh $BASE/scripts/check-environment.sh
zsh $SKILL/scripts/create-podcast.sh "<file tiếng hoặc video>" <tên-ngắn> [vertical|horizontal]   # → ~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version (gốc vào <mã video gốc>/source/), dòng cuối = $P
```
Script lấy phần âm thanh (bỏ hình), giữ nguyên toàn bộ (`trim-excess` ở tham số 4 mới cắt khoảng lặng đầu/cuối, chỉ dùng cho clip highlight; ghi `checks/source-trim.txt`), tạo `media/audio.wav` + `audio.m4a`, chép template của skill gốc, `projects.js` có `podcast: true`, khung theo nguồn (hoặc theo tham số 3).

### 2. Lời nói + phụ đề
```bash
zsh $SKILL/scripts/transcribe.sh "$P"                    # chạy nền; ~1 phút / 5 phút tiếng
python3 -I $BASE/scripts/captions.py "$P"               # → motion/src/captions.js (nháp)
```
Claude sửa TỪNG dòng theo khối phụ đề (khối 03): chính tả, câu bịa đặt ("Hãy subscribe…" — đối chiếu `transcript.srt` với `word-timestamps.srt`), chỗ ngắt dòng.
**Riêng podcast**: ở chỗ đổi người nói, mốc thời gian từ Whisper thường lệch 1–2 s nên dòng phụ đề có thể bắt đầu trong lượt của người kia. Claude đối chiếu `speakers.js` (bước 3) và dời mốc.

### 4. Phong cách
Không có mẫu thì skill dùng phong cách mặc định của template. Có video hoặc ảnh mẫu thì theo khối bộ nhận diện (khối 10).

### 6. Minh hoạ
Theo khối cảnh minh hoạ (khối 07) + `../shared-rules.md` mục 4 "Hình": lời nói nhắc tới nơi, người, vật, việc cụ thể thì dùng **ảnh thật** (chỉ ảnh Việt Nam, `$BASE/scripts/openverse-image-library.py`);
ý trừu tượng thì dùng **biểu tượng vẽ** hoặc sơ đồ (`icon` trong `montage`/`card job`, xem `$BASE/references/scene-design.md`). Số liệu thể hiện bằng hiệu ứng, đúng con số người nói. David nói "không dùng ảnh" / "thêm ảnh" thì Claude làm theo.

### 7. Chụp thử (trước khi render — Claude tự rà soát)
```bash
zsh $SKILL/scripts/stills-podcast.sh "$P" nen@<giây> <id>@<giây> ...     # sân khấu + cảnh + phụ đề cùng mốc → checks/stills.jpg
```
Claude chụp mỗi cảnh ở khoảnh khắc nhiều nội dung nhất + vài mốc chỉ có sân khấu (`background@…`) ở các TOPICS và lúc đổi người nói. Kiểm: chữ tràn, dấu bị cắt, hai dòng chữ chồng nhau hoặc chạm khung ảnh/biểu tượng (chữ lớn đặt sau dòng khác thì chừa `aboveGap`), màu sóng âm đúng người nói, ý đang bàn khớp lời nói, lớp phủ không chạm sóng âm/vòng micro (ngang), thanh thời gian và phụ đề không bị che, không có gì tràn vùng đỏ.
Claude sửa tới khi đạt rồi render ngay.

### 8. Render + xuất
```bash
cd "$P/motion" && node render-layers.mjs                          # chạy nền: cảnh + phụ đề + sân khấu (~1,5× thời lượng)
python3 $SKILL/scripts/podcast-background.py "$P"                # sân khấu + tiếng → media/source-video.mp4
python3 -I $BASE/scripts/credits-card.py "$P"              # chỉ khi có ảnh → image-credits.txt
python3 -I $BASE/scripts/export-final.py "$P"            # chạy nền → final-video.mp4
```
Podcast 15 phút: sân khấu mất khoảng 25 phút, phụ đề khoảng 10 phút, bước ghép cuối khoảng 10 phút — Claude báo trước thời gian chờ.

### 9. Kiểm tra bản cuối
`zsh $BASE/scripts/check-frames.sh "$P" "$P/final-video.mp4" <mốc giữa & cuối mỗi cảnh, vài mốc chỉ sân khấu>` rồi xem `checks/contact-sheet.jpg`.
Âm thanh được kiểm như khối 17 (chuẩn khối âm thanh (khối 09); nguồn để so sánh tiếng rè là `audio.wav`), thời lượng bằng `audio.wav` (+ màn kết YouTube nếu có).

### 10. Phát hành + bàn giao
Phát hành theo `../shared-rules.md` mục 7. Thumbnail podcast khi xuất ngang, ảnh bìa dọc khi xuất dọc (thêm `THUMBNAIL_FRAME=vertical` ở đầu lệnh):
`THUMBNAIL_ICON=<hình> THUMBNAIL_TAG=PODCAST zsh $BASE/scripts/thumbnail.sh "$P" - "<DÒNG 1>" "<DÒNG 2>" 1|2` (khối 14, chữ do Claude tự chọn).
Chép `video-production/modules/16-metrics-analysis/metrics-form.md` sang `$P/metrics.md`.
Claude gửi `final-video.mp4` kèm thumbnail ngang hoặc ảnh bìa dọc (SendUserFile). Báo cáo tiếng Việt: người nói (tên/vai trò, tỉ lệ, chỗ chưa chắc chắn), danh sách cảnh + TOPICS theo mốc, `image-credits.txt` nếu có ảnh, đã kiểm gì / chưa kiểm gì, tên riêng cần xác nhận chính tả, phiếu chấm Tài chính, Thị trường, Con người (`knowledge-base/business-model.md` mục 5b "Phiếu chấm ba phạm trù cho mọi đầu ra giao David").

## Bảng phụ thuộc (sửa X thì chạy lại Y)
| Sửa | Chạy lại |
|---|---|
| captions.js | `node render-layers.mjs captions` → export-final.py |
| STAGE / TOPICS / speakers / envelope | `node render-layers.mjs background` → podcast-background.py → export-final.py |
| một cảnh (scenes.js) | `node render-layers.mjs <id>` → export-final.py |
| thêm / bớt / dời cảnh (scenes.js): sân khấu tự ẩn chữ chủ đề theo danh sách cảnh | `node render-layers.mjs <các id> background` → podcast-background.py → export-final.py. Bỏ `background` sẽ lộ chữ sau thẻ; ảnh chụp thử KHÔNG thấy lỗi này, phải kiểm bản cuối |
| final-video (teaser) | chapters.py |

## Sửa theo góp ý
- Một cảnh thì sửa `scenes.js`, rồi chạy `node render-layers.mjs <id>`, rồi `export-final.py`.
- TOPICS / STAGE / người nói / sóng âm thì chạy `node render-layers.mjs background`, rồi `podcast-background.py`, rồi `export-final.py`.
- Phụ đề / thanh thời gian thì chạy `node render-layers.mjs captions`, rồi `export-final.py`.
- Thumbnail thì chạy lại `thumbnail.sh` với chữ/ảnh mới (không cần render video).

## Cấu trúc dự án
```
~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version/
├── media/   nguon.* (file gốc) · audio.wav/.m4a (tiếng giữ nguyên) · background.mp4 (sân khấu) · source-video.mp4 (sân khấu + tiếng)
│                    <id>.mov (cảnh, nền trong suốt) · captions.mov (phụ đề + thanh thời gian)
├── motion/src/      scenes.js (STAGE, TOPICS, SCENES) · captions.js · speakers.js · audio-envelope.js · podcast-frame.js · theme.js
├── checks/           source-trim.txt (chỉ khi trim-excess) · source/ (transcript, words) · speakers.md · stills.jpg · contact-sheet.jpg
├── publishing/  publishing.md · thumbnail-1.jpg · thumbnail-2.jpg (xuất ngang) · cover-vertical-1.jpg · cover-vertical-2.jpg (xuất dọc)
├── images/ · scene-plan.md · image-credits.txt · metrics.md
└── final-video.mp4
```

## Tiêu chí nghiệm thu
1. Claude không hỏi giữa chừng, trừ khi có tín hiệu nặng; có chụp thử để Claude tự rà soát trước khi render; báo cáo có "đã chọn X vì Y".
2. Chỉ nội dung gốc, giữ trọn tập; phụ đề và màn chốt nguyên văn, chữ đồ hoạ khác gọn, trọn ý, đúng lời ở đoạn đó; không có số tập, ngày tháng; chữ intro riêng chỉ có tên TRAINER DAVID CƯỜNG.
3. Sân khấu, sóng âm, thanh thời gian chạy suốt video; màu sóng âm đúng người nói.
4. Hình minh hoạ phủ theo nội dung (đoạn có con số, so sánh, quy trình, ví dụ cụ thể thì có hình), không để trống lâu ở phần đầu.
5. Phụ đề đúng chữ, đủ dấu, khớp lượt người nói; không có gì tràn vùng đỏ.
6. Âm lượng và thời lượng khớp bản âm thanh gốc.
7. Đủ gói phát hành (tiêu đề, chương, teaser làm mở đầu đại diện, ba ảnh bìa dọc không có khuôn mặt, thêm ba thumbnail ngang không có khuôn mặt nếu xuất ngang, mẫu số liệu).

## Tài liệu kèm (chỉ đọc khi bước cần, khi cân nhắc đổi luật hoặc gỡ lỗi)
- `references/podcast-design.md` — cấu tạo sân khấu, chọn cảnh cho lời hội thoại, vùng giữa.
- `references/changelog.md` — sổ quyết định theo ngày + lý do.
- `references/common-errors.md` — lỗi riêng của podcast (mốc Whisper ở chỗ đổi người nói, nhận diện giọng, thời gian render).
- `$BASE/references/scene-design.md` — mọi loại cảnh có sẵn + props (dùng chung).
- `video-production/modules/16-metrics-analysis/metrics-form.md` — mẫu số liệu sau khi đăng.
