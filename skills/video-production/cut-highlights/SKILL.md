---
name: cut-highlights
description: Cắt một video dài (bản YouTube 5–60 phút) thành các clip nổi bật cùng khung với video gốc (gốc ngang ra ngang, gốc dọc ra dọc; chỉ đổi khung khi David yêu cầu) cho Facebook, Reels, TikTok, Shorts. Claude tự chọn ý theo bốn câu (bối cảnh, ý trọn, mang về, chừa lại): mỗi clip một ý trọn, hiểu được khi xem riêng, số clip và độ dài theo ý. Phụ đề và màn chốt là nguyên văn lời người nói; thẻ tiêu đề và chữ đồ hoạ khác viết gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó; phụ đề cụm 5–8 chữ; cắt cứng giấu điểm nối, rút khoảng lặng; hai tông sôi động / lắng với nhạc từ kho kênh; clip dọc không thanh thời gian, không video nào có thẻ cuối — dẫn về bản đầy đủ ở caption và bình luận ghim. Đoạn nổi bật ra ĐÚNG LOẠI video gốc — nguồn người nói thì dùng khung ghép của edit-video-by-style; nguồn podcast hoặc đồ hoạ thì dựng podcast đồ hoạ cùng khung nguồn (edit-podcast). Kèm lịch đăng, mô tả, bình luận ghim. Dùng khi người dùng nói "cắt highlight", "làm video highlight", "cắt clip ngắn từ video dài", "làm Reels/TikTok/Shorts từ video YouTube/podcast", "cắt đoạn hay", "/cut-highlights", hoặc đưa một video dài (kể cả podcast đã dựng) muốn ra clip ngắn — kể cả khi chỉ gửi file mà không nói rõ.
---
# Cắt đoạn nổi bật cho mọi mục video ngắn

> **Thẻ bước (bắt buộc với mọi AI, quy trình phiếu việc (mã A10)):** dự án tạo bằng `create-highlights.sh` (mỗi clip: `create-video.sh`, khuôn dựng duy nhất, phiếu quy trình dựng video tự quay (mã B6); nguồn podcast: quy trình dựng podcast thành video đồ hoạ (mã B7)) thì phiếu việc quy trình **quy trình cắt đoạn nổi bật (mã B8)** tự mở. Mỗi bước: `python3 -I <repo>/automation/work-ticket/work-ticket.py next <dự án>` → đọc trọn file nó chỉ → chạy đúng lệnh của repo → `work-ticket.py done <dự án> <bước>`. Thứ tự bước, bằng chứng và lệnh kiểm: `automation/work-ticket/leaves/B8.json`. Không báo hoàn thành khi `work-ticket.py check <dự án>` chưa đạt; giao chỉ qua `ready-to-post.sh send`. Làm từ video gốc trong dự án mới; chỉ sửa bản cũ khi David nói "sửa". Không viết script thay lệnh xuất (`export-final.py`) hay lệnh chuẩn âm.

**Chọn hiệu ứng trước khi viết cảnh** (thẩm mỹ theo bộ nhận diện chung). Áp dụng [hướng dẫn dùng chung](../layout-design/selection-guide.md) bước 2b (biến thể của bộ nhận diện) và 4d cho đầu vào này. Chọn bố cục, hiệu ứng và nhịp theo ý và hình mẫu. Xem thử để kiểm tra mặt người nói ở các điểm chuyển. Nếu mẫu thiếu công cụ, chuyển thể hoặc ghi lý do chọn ứng viên khác. Xem các cảnh liên tiếp trên video thử để xác nhận bố cục, nhịp và vùng an toàn.

**Đọc trước:** `../shared-rules.md` (mục 8) · hồ sơ `../brand-profiles/highlights.md`. Lỗi thường gặp: đọc của `$BASE`, thêm của `$POD` khi nguồn là podcast.

`$SKILL` là thư mục chứa file này (trong repo: `skills/video-production/cut-highlights`), `BASE=$SKILL/../edit-video-by-style`, `POD=$SKILL/../edit-podcast` (đường dẫn tính từ repo, giống nhau với mọi AI và mọi máy). Skill này đảm nhận **nhận loại video gốc, hiểu cả video, chọn khoảnh khắc, cắt câu, bố trí lời kêu gọi hành động**; phần dựng dùng quy trình của skill tương ứng.

Mục tiêu: từ một video gốc, Claude **tự chọn ý** rồi ra các clip ngắn **cùng loại với video gốc**. Mỗi clip là **một ý trọn vẹn** và đạt cùng lúc **hai mục tiêu**:
1. Người xem không sang video dài vẫn **mang về được một sự chuyển hoá** từ chính clip.
2. Người xem **muốn mở bản đầy đủ** vì bản dài còn những điều khác.

Clip đẹp mà xem xong không hiểu gì, hoặc hiểu mà không mang về được gì, là clip hỏng.


## Bốn câu chọn ý (luật gốc của skill, đứng trên mọi luật khác của skill khi trái nhau)
Claude **tự chọn ý, không hỏi David chọn đoạn**. Claude đọc nối lời như người xem mới chưa xem bản dài, trả lời đủ 4 câu cho từng clip và ghi vào `selection` trong `options.json`. Thiếu một câu thì chọn lại ý, không giao.
| Khoá | Câu hỏi | Đạt khi |
|---|---|---|
| `context` | Ngay đầu clip, người xem mới có biết ai đang nói, chuyện gì, vì sao nói không? | Nói được bằng chính lời trong clip; thiếu thì thêm câu nguyên văn nêu hoàn cảnh |
| `complete_idea` | Có đủ từ vấn đề hoặc câu hỏi đến lời giải hoặc điều nhận ra, và kết thúc được không? | Không dừng giữa mạch, không chỉ kể chuyện hay chỉ nêu cảm xúc |
| `takeaway` | Không xem video dài, họ mang về điều gì? | Một câu rõ: cách nghĩ mới, câu tự hỏi hoặc việc làm, có trong lời người nói; không bắt buộc câu giao việc |
| `remainder` | Bản dài còn thêm gì ngoài ý đã trọn này? | Một chuyện khác hoặc ý mở rộng; không được chừa phần kết của ý trong clip |

**Không có con số cố định** cho độ dài hay số clip: ý cần bao lâu thì clip dài bấy lâu, video có bao nhiêu ý đạt thì ra bấy nhiêu clip. Clip dài mà còn giữ được người xem thì giữ; có đoạn thừa thì bỏ đoạn thừa, không cắt vào ý cho vừa số giây. Claude được ghép hai đoạn xa nhau khi đúng mạch ý của người nói, nhưng phải báo rõ các mốc trong báo cáo giao bản. Báo cáo giao bản ghi đủ 4 câu và lời đọc nối; David duyệt ở bản cuối.

## Luật riêng của đoạn nổi bật (kiểm lại trước khi giao)

Vị trí và thành phần cố định theo bộ nhận diện chung `../asset-library/shared-identity.md`. Clip nổi bật khung dọc: không có thanh thời gian, màn chốt trên hình, kết ở chữ cuối để tự lặp (clip khung ngang: mục "Highlight ngang"). Không clip nào có thẻ cuối; dẫn về bản đầy đủ nằm ở caption và bình luận ghim (khối 15).

1. **Cùng loại với video gốc**: nguồn người nói ra clip người nói, nguồn đồ hoạ ra clip đồ hoạ; giữ phong cách cùng tên tập, tên người nói của bản gốc (khối 13, bước 0).
   **Khung clip bằng khung video gốc** (`../shared-rules.md` mục 4 "Hình"): gốc ngang thì làm theo mục "Highlight ngang" dưới bước 7A; chỉ đổi khung khi David yêu cầu rõ. Khi David yêu cầu đổi sang dọc: không cắt thẳng hình đồ hoạ ngang vào khung dọc mà phải dựng lại.
2. **Số clip theo số ý đạt 4 câu**: mỗi clip một ý KHÁC NHAU, không trùng câu chính; không thêm clip đệm cho đủ số. David yêu cầu một số clip cụ thể thì chọn các ý mạnh nhất cho đủ số đó. Clip A là ý mạnh nhất (đăng đầu tiên).
3. **Chữ đúng lời người nói** (shared-rules mục 1 "Nội dung"): phụ đề và màn chốt nguyên văn, chỉ chọn câu, bỏ bớt chữ ở đầu/cuối câu, sửa chính tả Whisper. Thẻ tiêu đề, chữ to, màn hành động, ý đang bàn được viết gọn nhưng phải trọn một ý, đọc riêng vẫn hiểu, chỉ nói điều người nói đã nói ở đúng đoạn đó: không thêm ý, không đổi nghĩa, không ghép các chữ rời rạc. Mô tả bài đăng theo giọng David (khối 15).
4. **Màn chốt — một luật cho cả hai nhánh**: người nói có câu mệnh lệnh/giao việc hay câu mời bình luận nguyên văn ("Hãy chọn…", "thử làm…") thì màn chốt dùng câu đó. Không có thì clip kết ở câu chốt ý; **không dừng lại để báo David**, không ghép câu kêu gọi hành động từ chỗ khác; clip vẫn phải đạt `takeaway`. "Vấn đề / Kết quả" để ở mô tả và bình luận ghim.
5. **Ý của cả video**: luôn làm bước 2 (bản đồ cả video) trước khi chọn. Mỗi clip phục vụ lời hứa cốt lõi hoặc một ý lớn của video. **Người xem clip là người xem độc lập**: mỗi clip phải qua đủ bốn câu chọn ý và tự đạt câu hỏi gốc của bộ lọc (làm chủ bản thân hoặc công việc); chỉ nói cảm xúc hoặc chỉ kể chuyện thì không đạt.
6. **Không thứ tự cố định**: vị trí lời kêu gọi hành động do Claude tự bố trí theo mạch (khối 13, bước 4); đổi thứ tự không được làm sai nghĩa. Độ dài theo ý.
7. **Mở đầu đại diện** (khối 06): clip mở bằng khoảnh khắc đắt giá nhất của chính clip, cùng tông, là một ý trọn nguyên văn (dưới 5 giây với clip dưới 1 phút, không cắt đôi câu); clip dưới 1 phút không có intro, clip từ 1 phút có intro riêng 3–6 giây như khối mở đầu (khối 06). **Thẻ tiêu đề mở đầu** (chuẩn DOAC/Mel Robbins): **ý then chốt nhất của clip, viết gọn và trọn ý, chỉ nói điều người nói đã nói trong clip**, Claude tự chọn, ngắn, 2 dòng, nửa trên khung; nêu điều được mất, kết quả hoặc mâu thuẫn của clip nếu lời nói có. Câu hook (câu chạm) vẫn là lời thật ngay giây 0. Ghi tiêu đề và mốc câu gốc vào cut-plan.md.
8. **Nhịp kênh lớn**: **cắt cứng** giữa các câu, không phóng to xen kẽ ở điểm cắt (shared-rules mục 2 "Nhịp"); khoảng lặng ít nhất 0,45 s **trong** câu và
   > 0,6 s **giữa** câu rút còn khoảng 0,24 s; phụ đề **cụm trọn ý 5–8 chữ, cỡ bằng chữ thẻ, ẩn khi lớp chữ motion graphic hiện** (shared-rules mục 3 "Phụ đề"). Giữ 1 s lặng sau câu hỏi kêu gọi. Kiểu cũ có chip tua chỉ khi David yêu cầu: `--jump-style` cho `cut-highlights.py`, rồi `apply-highlights.py` ghi các chip vào `highlights.js`.
9. **Hai tông** theo cảm xúc lời nói, được đổi giữa chừng (mỗi lần đổi tông là một điểm nhấn cảm xúc):
   | | **Sôi động** `lively` (mẹo, tin vui, kết quả, lời mời) | **Lắng** `calm` (tâm sự, nỗi đau, mất mát, câu hỏi day dứt) |
   |---|---|---|
   | Nhạc | bài vui `lively-*` | bài trầm `calm-*` (piano/dây) |
   | Chữ to | bật nảy, gạch chân màu nhấn | hiện chậm, nét mảnh, không gạch |
   | Hình | dồn khung | màu dịu |
   Nhạc lấy từ **kho nhạc kênh** (`$SKILL/assets/music/`), Claude tự chọn theo tuyến nội dung (khối 09). Mức nhạc theo chuẩn âm lượng chung (thấp hơn giọng khoảng 23 dB). Không có nhãn kỹ thuật, không có thẻ "TẬP NÀY CÓ GÌ?" hay tên vòng.
10. **Chừa cho bản đầy đủ đúng chỗ**: chừa một chuyện khác hoặc ý mở rộng; ý trong clip phải đi đến hết. Câu mở đầu ưu tiên điều bất ngờ, kết quả lớn hoặc điều được mất hơn lời than chung chung.
11. **Không thẻ cuối; clip dọc không thanh thời gian, clip ngang có thanh thời gian** (video dọc ngắn: `shared-identity.md` mục 1 "Thành phần cố định"). Không video nào có thẻ cuối (không thẻ nhận diện chủ đề kèm DAVID, không thẻ dẫn bản đầy đủ): video kết ở màn chốt nguyên văn; lời dẫn về bản đầy đủ chỉ nằm ở mô tả và bình luận ghim (David xác nhận hai lần 01/12/2026: "bỏ hết nhé. các loại video bây giờ đều chung 1 quy trình rồi mà").
    Không có tên tập gốc thì tra sổ danh mục nội dung; vẫn không có thì ghi chỗ trống trong báo cáo (`../brand-identity.md`).
12. **Tự chọn, không hỏi** (`working-standards.md` mục 2 "Có quy trình thì tự động hoàn toàn, chưa có thì duyệt bốn phần"): nhận yêu cầu cắt là Claude tự chọn ý, tiêu đề, câu màn chốt rồi dựng trọn một mạch. Chỉ dừng lại hỏi khi không ý nào đạt 4 câu hoặc câu chủ chốt xung đột với lằn ranh. Luôn ghi rõ đã chọn gì trong báo cáo để David sửa ở bản cuối.
13. **Học từ 20 đoạn nổi bật Việt** (`references/learn-from-20-vietnamese-highlights.md`):
    - **Tiêu đề ghim** (mặc định tắt, hồ sơ `pinned_title: false`, vì khung dọc mỗi lúc ít thành phần): ghi `"title"` vào từng option của options.json (thẻ tiêu đề mở đầu là cảnh câu then chốt của mục 7A); `"pin": true` để tiêu đề thu nhỏ thành dải dưới dấu kênh suốt clip tới màn chốt (`pinTitle`).
      Nhánh podcast: `STAGE.title` là tiêu đề.
    - **Ảnh bìa dọc:** mỗi clip có ba ảnh bìa dọc 1080×1920, clip ngang có thêm ba thumbnail ngang (khối thumbnail, khối 14); ghi thêm vào posting.md giây của khung nên chọn làm bìa, mặc định 0,3 giây (thẻ tiêu đề và mặt người nói rõ).
    - **Cảnh phản ứng**: nguồn có khán giả hoặc người dẫn thì piece thêm `"reaction": {"at": <giây nguồn ngay sau cụm đắt>, "from": <giây nguồn có mặt người nghe>, "duration": 0.8–1.5}` — hình người nghe, tiếng người nói vẫn chạy.
    - **Danh sách đếm / hướng dẫn từng bước**: giữ đủ các ý trong danh sách để ý được trọn.

## Đầu vào

1. **Video gốc** (mp4/mov…; file chỉ có tiếng thì dựng podcast trước bằng `edit-podcast`, rồi cắt từ `final-video.mp4` — script cắt cần hình) — hoặc **thư mục dự án** đã dựng nó (`~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version`, dự án Codex dạng `…/work/podcast-<tên>`):
   thư mục dự án là tốt nhất, vì có lời đã sửa chính tả, tiếng sạch, kịch bản, tên tập. Chỉ có final-video thì tìm thư mục dự án cạnh nó ( `outputs/` và `work/` nằm cùng thư mục cha, hoặc `~/Movies/*/final-video.mp4`). Không tải video từ YouTube/TikTok mà nhờ David gửi file.
2. **Phụ đề** .srt/.vtt nếu có (trong YouTube Studio, vào mục Phụ đề rồi chọn Tải xuống): để sửa chính tả; mốc cắt vẫn lấy từ `word-timestamps.srt`.
3. **Dàn ý** (Vấn đề · Giải pháp · Thực thi), đoạn đã đánh dấu "highlight" nếu có thì ưu tiên.

Chỉ có phụ đề, không có video thì làm bước 2–5, trả bảng cắt, mô tả và bình luận ghim để cắt bằng công cụ khác.

## Công thức — Đoạn nổi bật · hồ sơ `highlights`
| # | Bước | Khối |
|---|---|---|
| 0–1 | Nhận loại nguồn · tạo dự án *(bước nhẹ)* | [13](../modules/13-select-highlights/README.md) · [01](../modules/01-transcription/README.md) |
| 2–6 | Bản đồ cả video · tự chọn ý theo 4 câu · chọn câu · bố trí lời kêu gọi hành động · kiểm hiểu được khi xem riêng + lằn ranh · cắt + kiểm lời | [13](../modules/13-select-highlights/README.md) (chi tiết từng bước) · [02](../modules/02-cleanup/README.md) (silences.py) · [01](../modules/01-transcription/README.md) |
| 7A | Chẩn đoán → tự chọn ([selection-guide](../layout-design/selection-guide.md)) · dựng nguồn có người nói (mục dưới) | [11](../modules/11-montage/README.md) · [04](../modules/04-framing/README.md) · [05](../modules/05-avoid-covering-subject/README.md) · [06](../modules/06-opening/README.md) · [07](../modules/07-illustration-scenes/README.md) · [08](../modules/08-ending/README.md) · [03](../modules/03-captions/README.md) · [09](../modules/09-audio/README.md) · [17](../modules/17-quality-control/README.md) |
| 7B | Chẩn đoán → tự chọn · dựng nguồn podcast / đồ hoạ (mục dưới) | [12](../modules/12-podcast-stage/README.md) · [07](../modules/07-illustration-scenes/README.md) · [08](../modules/08-ending/README.md) · [17](../modules/17-quality-control/README.md) |
| 8 | Phát hành: lịch đăng, ảnh bìa dọc (clip dọc), mô tả, bình luận ghim, số liệu | [15](../modules/15-publishing/README.md) · [14](../modules/14-thumbnail/README.md) · [16](../modules/16-metrics-analysis/README.md) |

### 7A. Dựng — nguồn có người nói (khuôn dựng duy nhất, phiếu quy trình dựng video tự quay (mã B6))
Mọi video đi qua một quy trình dựng và một khuôn dựng duy nhất (`../shared-rules.md` mục 8 "Quy trình chung"); clip nổi bật chỉ khác ở tham số (khung theo video gốc, thời lượng ngắn, một hay nhiều đoạn ghép). Làm lần lượt cho từng clip `<id>` (A, B…), mỗi clip một dự án và một phiếu:
```bash
zsh $BASE/scripts/create-video.sh highlight-<tập>-<id> "$P/cuts/<id>.mp4"      # → $P/clip-<id> = $E, mở phiếu mã B6; nguồn là đoạn đã cắt cứng, đã rút lặng
python3 -I <repo>/automation/work-ticket/work-ticket.py next "$E"               # đi đủ các bước của phiếu
```
Riêng clip nổi bật trong các bước của phiếu:
- **Làm sạch:** đoạn đã cắt sạch nên chạy `analyze-cleanup.sh`, đặt mọi điểm cắt `apply: false`, rồi `apply-cleanup.py` — có mốc từng chữ của chính clip, không cắt lần hai.
- **Chép lời và phụ đề:** sửa chính tả theo lời đã sửa của `$P` (`checks/source/`), sửa cả `checks/cleanup/word-timestamps.srt` để máy khớp chữ đọc đúng.
- **Tông và nhạc:** sau bước phụ đề chạy `python3 -I $SKILL/scripts/apply-highlights.py "$P" <id> "$E"` để ghi `motion/src/highlights.js` (`music` theo `tone` từng câu, `bar: false`); ghi `route` vào `motion/src/projects.js` theo tuyến nội dung (khối 09).
- **Chẩn đoán và kịch bản cảnh:** `diagnosis.py` gợi ý theo dạng lời; chọn trong kho có mẫu (`../layout-design/selection-guide.md`), không chọn kiểu đã lưu trữ (`check-effects-have-models.py` chặn). Chọn thẻ mở và màn chốt từ mẫu đã học cùng khung xuất theo [hướng dẫn chọn cách trình bày](../layout-design/selection-guide.md).
  Giao diện câu then chốt The Diary Of A CEO áp dụng khi xuất dọc vì mẫu đo là Short dọc. Khi xuất ngang, nếu chưa có mẫu ngang hợp ý, dùng lời nói, hình gốc và phụ đề.
  Câu hỏi, liệt kê và đổi ý dùng bố cục được học cho đúng dạng lời và khung. Không dùng chữ to mặc định.
- **Khung dọc từ nguồn ngang** (chỉ khi David yêu cầu): đổi khung `cuts/<id>.mp4` bám người nói bằng `analyze-reframe.sh` và `reframe-plan.py` trước khi tạo dự án.
- **Đoạn ghép mở đầu (intro)** cho clip từ 1 phút (khối 06): nguồn là danh sách đoạn `.tsv` (câu then chốt giữ tiếng khoảng 3 giây, rồi cảnh câm khác nhau có cột `mute`, rồi các câu của clip), `create-video.sh` nối thành một nguồn. Luật chọn cảnh ở `../edit-video-by-style/references/multi-segment-video.md` mục 2d.1.
- Xuất bằng `render-layers.mjs` rồi `export-final.py` như mọi video; soát bằng `check-final.py`.

### Nguồn đã làm sạch từ video tối đa 3 phút — dựng bằng mẫu 1 video
Bản sạch của video tối đa 3 phút đã rút khoảng lặng rồi, nên **không rút lặng lần hai** (lần hai dễ cắt mất chữ nói nhỏ): ghép các đoạn trọn câu bằng `ffmpeg` (`trim` + `concat`, mờ tiếng 15–30 ms ở mỗi đầu) thành `media/source-video.mp4`, chép `motion` của bản đầy đủ, dời mốc `captions.js` và các cảnh nằm trong những đoạn đó, rồi chụp thử và render như bản đầy đủ. Khung theo video gốc.

### 7B. Dựng — nguồn podcast / toàn đồ hoạ (`edit-podcast`; khung theo nguồn, lệnh dưới là ví dụ khung dọc)
```bash
zsh $POD/scripts/create-podcast.sh "$P/cuts/<id>.mp4" highlight-<tên>-<id> "" trim-excess   # mỗi clip → ~/Movies/videos/<mã video gốc>/<ngày>-<tên>/3-highlights/clip-<id> = $E (chỉ lấy tiếng)
zsh $POD/scripts/transcribe.sh "$E"
python3 -I $BASE/scripts/captions.py "$E"                         # rồi sửa chữ theo captions-source.js của $P (đã sửa chính tả)
PY=$(zsh $POD/scripts/install-python.sh); $PY $POD/scripts/split-speaker-turns.py "$E"; $PY $POD/scripts/audio-envelope.py "$E"
```
- `create-podcast.sh … trim-excess` còn 0,4 s lặng cuối thì đệm thêm cho đủ 1 s lặng, cập nhật `project.duration`, chạy lại `audio-envelope.py`.
- **Tông, nhạc**: chạy `python3 -I $SKILL/scripts/apply-highlights.py "$P" <id> "$E"` để ghi `motion/src/highlights.js` (cắt cứng: `bar: false`, không có chip tua; tự trừ phần cắt đầu ghi trong `checks/source-trim.txt`).
- Số người nói (1|2) và `STAGE` lấy từ `scenes-source.js`: `title` là tên tập gốc, `speakers` là tên người nói gốc, `show` giữ như gốc.
  `theme.js`/`fonts.js` khác mặc định thì chép sang. Biểu tượng vẽ thêm trong dự án gốc thì chép `icons.jsx` nếu cảnh cần.
- **Không bìa** (`COVER = null`) trừ khi David muốn — video ngắn vào thẳng câu hook (câu chạm).
- `TOPICS` 2–3 mục cho cả clip (mốc là lúc bắt đầu ý), chữ trích lời, không lặp chữ của cảnh đang hiện.
- **Tông và nhạc**: ghi `tone` cho từng câu như 7A; `apply-highlights.py` chép vào `highlights.js` (`music`), rồi `export-final.py` trộn nhạc kho kênh dưới tiếng nói (khoá `main_speaker_music` trong `brand-profiles/highlights.json`), không có tiếng ký hiệu đầu clip; chuyển cảnh `calm` không có tiếng vút.
- `stills-podcast.sh` chụp thử (mỗi cảnh lúc đầy nhất và vài mốc `background@`), rồi `node render-layers.mjs`, rồi `podcast-background.py`, rồi `export-final.py`, rồi `check-frames.sh` như bước 7–9 của `$POD/SKILL.md`.

### Kịch bản đoạn nổi bật podcast (7B) — mẫu chuẩn 3 clip "Đi trainer", phụ đề và màn chốt nguyên văn, chữ đồ hoạ khác gọn, trọn ý, đúng lời trong clip
Mẫu: `videos/dji-16-0511/2026-11-05-becoming-a-trainer/3-highlights/clip-{A,B,C}`, thành phẩm ở Drive `videos/dji-16-0511/2026-11-05-becoming-a-trainer/ready-to-post/highlight/clip-a|b|c.mp4`, lời và kịch bản ở `projects/video-di-trainer/`.
- **Chữ chính thay phụ đề** (`apply-highlights.py` tự bật `speechAsGraphic`): không có dải phụ đề, không có dòng chủ đề, không `kinetic`; mỗi dòng `captions.js` là một câu trọn ý (tối đa 3 dòng, khoảng 55 ký tự), có từ khoá `highlights`. Cảnh đồ hoạ dùng `illustration` `single` `compact: true`, không `label`, để chỉ có một lớp chữ.
- **Hoàn cảnh:** thiếu thì đưa câu nguyên văn nêu hoàn cảnh lên đầu clip.
- `hook` mở đầu: **thẻ tiêu đề** gọn, trọn ý, đúng lời (luật 7), `eyebrow` trích lời hoặc bỏ trống.
- **Hình theo ý cần hiểu**, không lấp từng cụm lời: thêm `montage`/`card` biểu tượng (biểu tượng vẽ kèm nhãn trích lời) chỉ ở đoạn mà hình giúp người xem hiểu nhanh hơn (shared-rules mục 0 "Kim chỉ nam"). 3 clip "Đi trainer" là mẫu về cách dựng (chữ chính, nhạc, màn chốt).
- `action` đúng lúc câu ACTION (`icon`, thiếu thì vẽ thêm: `write` là viết ra giấy; `quote` nguyên văn, `quoteAt`, `doneAt`).
- Điểm chốt cảm xúc: cụm ngắn nhất, then chốt nhất, `start` là lúc bắt đầu nói cụm đó (mốc từ `word-timestamps.srt` của `$E`). Nguồn người nói mà `face-position.sh` báo "⚠ vẫn che mặt" thì đổi điểm chốt thành `card` toàn cảnh (ví dụ: `ages` cho con số: số chạy đúng lúc nói kèm `quote` nguyên văn; `ages` cần `pillAt` kể cả khi nhãn tự ẩn, thiếu thì lỗi "Frame NaN"), đặt sau phần dồn khung.
- Tối đa một `card` nếu ý chính có con số, so sánh, danh sách; không có thì bỏ.
- **Màn chốt** theo luật không tự động vào mạng xã hội và quyền riêng tư: có câu kêu gọi hành động nguyên văn thì `callToAction` `text` là câu đó (tối đa 55 ký tự; dài hơn thì chọn vế trọn ý; `**cụm**` để tô nhấn), `kind` theo việc được kêu gọi; báo cáo ghi mốc của câu. Không có thì kết ở câu chốt ý.
- Kiểm thêm khi chụp thử: chữ to có đủ lớn không (dòng dài làm chữ co nhỏ thì giảm sức tác động, phải rút ngắn cụm); vài mốc thấy chữ chính đọc rõ, không chạm sóng âm. `captions@…` không có trong `combine-stills.sh` khi đứng riêng thì tự ghép lên `source-video.mp4` cùng mốc.
- Bản cuối: cùng khung video gốc, thời lượng theo ý, âm lượng và tiếng rè bằng nguồn.

## Bảng phụ thuộc (sửa X thì chạy lại Y)
| Sửa | Chạy lại |
|---|---|
| options.json (câu, mốc, title, reaction, tone) | cut-highlights.py (kiểm lời) → create-video.sh (dự án clip mới) → các bước phiếu mã B6 |
| tone trong options.json | apply-highlights.py → export-final.py |
| scenes.js của clip | review-scenes.mjs → face-position.sh → chụp thử → render-layers.mjs → export-final.py |
| 7B: cuts/<id>.mp4 | create-video.sh … audio → apply-highlights.py → render-layers.mjs → podcast-background.py → export-final.py |
| hồ sơ highlights | cut-highlights.py chạy lại |

## Tiêu chí đạt
- Mỗi clip đạt đủ bốn câu chọn ý (`selection`), báo cáo ghi 4 câu, lời đọc nối và mốc đoạn ghép
- Thẻ tiêu đề gọn, trọn ý, đúng lời; bố cục tự cân (dọc: mỗi lúc ít thành phần, `../layout-design/`); màn chốt theo luật không tự động vào mạng xã hội và quyền riêng tư; không thẻ cuối, không thanh thời gian; kiểm lời khớp
- posting.md: lịch đăng, mốc bìa 0,3 s, mô tả, bình luận ghim · metrics.md

## Điều không làm
- Không viết thêm, không đổi chữ của người nói trên clip; không ghép câu tạo ra ý người nói không nói.
- Không đổi khung so với video gốc khi David không yêu cầu.
- Không đổi loại video (podcast không thành người nói, người nói không thành toàn đồ hoạ); không cắt thẳng hình đồ hoạ ngang vào khung dọc.
- Không dùng giọng đọc AI thay người nói; không thêm lời bán hàng vào clip; giá chỉ hiện khi chính người nói nêu và là sản phẩm công nghệ (hướng 3), bài về con người không nói giá, không nói gói.
- Không ghi cứng phụ đề vào hình bằng ffmpeg (`subtitles=`/`drawtext` — ffmpeg Homebrew không có libass/freetype); phụ đề luôn qua Remotion theo chuẩn chung `caption-styles.js`; không phủ phụ đề lên video đã có phụ đề ghi cứng sẵn.

## Cấu trúc
```
~/Movies/videos/<mã video gốc>/<ngày>-<tên>/3-highlights/   (<tên> = đúng tên tập của bản dài)
├── source-media.<ext> · type.txt          # video nguồn (bản không bìa nếu lấy từ dự án) · loại video gốc
├── checks/source/                      # transcript.srt · word-timestamps.srt · loudness-005s.txt · frame-sheet.jpg · captions-source.js · scenes-source.js · youtube-captions.srt
├── options.json                  # các clip (A, B, C…), selection + câu theo thứ tự phát (Claude viết)
├── cuts/<id>.mp4 · <id>.md · <id>-map.json · <id>-check.txt
├── cut-plan.md · posting.md · metrics.md
~/Movies/videos/<mã video gốc>/<ngày>-<tên>/3-highlights/clip-<id>/   → final-video.mp4 (BẢN CUỐI mỗi clip, cùng khung video gốc)
$SKILL/assets/music/               # lively-*.mp3 · calm-*.mp3 — kho nhạc kênh
```

## Tiêu chí nghiệm thu
1. Mỗi clip đạt đủ bốn câu chọn ý; báo cáo ghi 4 câu và lời đọc nối.
2. Clip cùng loại và **cùng khung** video gốc (khác khung chỉ khi David yêu cầu).
3. Phụ đề và màn chốt nguyên văn; thẻ tiêu đề và chữ đồ hoạ khác gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó.
4. Không cắt vào giữa ý; lời bản cắt đã chép lại đối chiếu khớp.
5. Phụ đề cụm khoảng 5–8 chữ (tối đa theo hồ sơ `captions.short_max_words`) không chồng chữ motion graphic; không thẻ cuối; clip dọc không thanh thời gian.
6. Nhạc từ kho kênh, thấp hơn giọng khoảng 23 dB.
7. Có posting.md (lịch đăng, mốc bìa, mô tả, bình luận ghim) và metrics.md; David không phải sửa lại vì trái luật đã chốt.
8. David chốt cả tập thì clip cuối vào `<tập>/ready-to-post/highlight/` và chạy `ready-to-post.sh send <tên tập>`, rồi dọn file tạm ngay bằng `clean-episode.py --delete` rồi `save-to-drive.sh` lên Drive (khối 17), không hỏi lại; chỉ hỏi phần ⏸ đang làm chưa xong.

## Tài liệu kèm (chỉ đọc khi bước cần, cân nhắc đổi luật hoặc gỡ lỗi)
- `references/changelog.md` — quyết định theo ngày kèm lý do.
- `references/learn-from-20-vietnamese-highlights.md` — 20 đoạn nổi bật Việt đã phân tích (nguồn của luật 13).
- Ví dụ thật (bản chuẩn): `videos/dji-16-0511/2026-11-05-becoming-a-trainer/3-highlights/clip-A|B|C`. Nguồn có người nói chưa có ví dụ đang giữ trên máy.
