---
name: edit-video-by-style
description: Dựng video tự quay thành bản đăng được ngay (Reels/TikTok/Shorts/YouTube) theo phong cách video mẫu hoặc dự án cũ. Skill có hai chế độ, tự chọn — (1) MỘT video nói trước camera: làm sạch (video ngắn: cắt phần thừa, câu nói lại, khoảng lặng; sửa video lộn ngược, nằm ngang, lật gương) rồi phủ motion graphics: điểm nhấn trên người, cảnh minh hoạ toàn màn hình bằng biểu tượng vẽ, thẻ, màn chốt bằng nguyên văn lời người nói; đổi khung khi cần (dọc sang ngang, ngang sang dọc bám theo người nói); (2) NHIỀU video gốc / cảnh vlog: chọn cảnh, ghép thành vlog theo kiểu chương trình có teaser, chia vòng, phụ đề, âm thanh. Skill kết thúc bằng bước phát hành: tiêu đề, thumbnail khi video ngang, ảnh bìa dọc khi video dọc, mẫu số liệu. Skill không làm bản cho app chỉnh sửa (DaVinci/CapCut). Dùng khi người dùng đưa một hay nhiều video gốc (kèm hoặc không kèm mẫu) và muốn edit, dựng, ghép, làm vlog, thêm hiệu ứng, chữ, ảnh minh hoạ, "giống video này", "theo style này", "edit như mẫu", "ghép mấy video này", "/edit-video-by-style" — kể cả khi chỉ gửi file mà không nói rõ.
---
# Dựng video theo phong cách mẫu

> **Thẻ bước (bắt buộc với mọi AI, quy trình phiếu việc (mã A10)):** dự án tạo bằng `create-video.sh` (lệnh tạo dự án chung cho mọi loại video, gọi `create-project.sh`) thì phiếu việc quy trình **quy trình dựng video tự quay (mã B6)** tự mở. Mỗi bước: `python3 -I <repo>/automation/work-ticket/work-ticket.py next <dự án>` → đọc trọn file nó chỉ → chạy đúng lệnh của repo → `work-ticket.py done <dự án> <bước>`. Thứ tự bước, bằng chứng và lệnh kiểm: `automation/work-ticket/leaves/B6.json`. Không báo hoàn thành khi `work-ticket.py check <dự án>` chưa đạt; giao chỉ qua `ready-to-post.sh send`. Làm từ video gốc trong dự án mới; chỉ sửa bản cũ khi David nói "sửa". Không viết script thay lệnh xuất (`export-final.py`, `export-show.mjs`) hay lệnh chuẩn âm.

**Chọn hiệu ứng trước khi viết cảnh** (thẩm mỹ theo bộ nhận diện chung). Áp dụng [hướng dẫn dùng chung](../layout-design/selection-guide.md) bước 2b (biến thể của bộ nhận diện) và 4d cho đầu vào này. Chọn bố cục, hiệu ứng và nhịp theo ý và hình mẫu. Xem thử để kiểm tra mặt người nói ở các điểm chuyển. Nếu mẫu thiếu công cụ, chuyển thể hoặc ghi lý do chọn ứng viên khác. Xem các cảnh liên tiếp trên video thử để xác nhận bố cục, nhịp và vùng an toàn.

**Đọc trước:** `../shared-rules.md` (mục 8) · hồ sơ `../brand-profiles/talking-video.md` (hoặc `vlog-montage.md`).

Người dùng đưa **video gốc** (thường là dọc 9:16, tiếng Việt) và có thể kèm **video mẫu**. Mục tiêu: video **đăng được ngay**, khớp từng câu nói; David không cần bản cho app chỉnh sửa (CapCut/DaVinci). Cách làm cốt lõi: **viết code hoạt hình** (Remotion/React) theo token phong cách, gắn cảnh vào mốc thời gian lời nói từ Whisper, render clip nền trong suốt rồi ghép lên video gốc.

**Đã có quy trình nên tự động hoàn toàn** (`../../working-standards.md` mục 2 "Có quy trình thì tự động hoàn toàn, chưa có thì duyệt bốn phần"): Claude không trình bốn phần, không hỏi thêm, chạy liên tục từ video gốc tới bản cuối. Khung xuất bằng khung gốc (bảng "Khung xuất");
video dài hơn 3 phút làm đủ gói YouTube (màn kết, chương, thumbnail khi ngang; teaser khi video đủ dài, Claude tự quyết định); chữ bìa, cảnh minh hoạ chính, tuyến nhạc do Claude tự chọn theo khối. Luật về dừng giữa chừng, về báo cáo "đã chọn X vì Y" và về render lại toàn bộ khi có góp ý: `shared-rules.md` mục 8.

**Khi David yêu cầu bám đúng video mẫu hoặc dựng đủ kho hiệu ứng:** dùng [mục 4a](../layout-design/README.md#4a-tái-dựng-theo-đúng-video-mẫu) để thay bước chọn phong cách và cảnh bằng đối chiếu trực tiếp với từng mẫu. Bản trình diễn là tập hợp các trích đoạn nguồn đã ghép, mỗi chương có bằng chứng phù hợp và mốc kiểm. Bàn giao theo vị trí David yêu cầu.

**Giữ hình gốc trong thân video** theo [quy tắc hình](../shared-rules.md#4-hình). Đặt sơ đồ hoặc thẻ vào `layout beside-person` hay `layout person-box`, truyền `frame: 'full-view'` khi cần giữ trọn vùng quay. Dự án mới mặc định bật `keepOriginalFrame` trong `projects.js`; khi cập nhật bản dựng đã có, bật lại cờ này trước khi chạy kiểm. Với cảnh đồ họa toàn khung, `props.fullFrameData` ghi số liệu và lý do chúng cần trọn khung. Cảnh tự vẽ khai `props.originalFrame: false` nếu che hết hình quay.

## Nhịp làm việc

Làm một mạch theo thứ tự các bước, không dừng chờ ở bước không cần David. Thời gian là số đo để tìm bước chậm, không phải hạn chót; kết quả hơn tốc độ (lần đo trước: video 10 phút khoảng 1 giờ; David xác nhận hai lần ngày 06/12/2026).

- **Tự chọn trước, không thử bằng render** (`../layout-design/viewer-needs.md` → `../layout-design/selection-guide.md`): đọc `request.md` + `added-images/` → chẩn đoán → loại nội dung → bố cục nền, lớp thông tin → mỗi cảnh lập luận "Cần · Vì · Làm" → `review-scenes.mjs` chặn kiểu lỗi theo khung → chụp thử đủ lớp → render một lần.
- Render và ghép chạy nền; `export-final.py` tự dừng khi render còn đang chạy hoặc thiếu lớp (không ghép khi thiếu lớp).
- **Lỗi skill gặp giữa chừng không phân tích sâu tại chỗ**: Claude ghi một dòng vào `checks/skill-errors.md`, làm tiếp bằng cách đơn giản nhất để ra đúng kết quả, cuối việc báo David + đề xuất sửa skill.
- Claude báo mốc giờ ở mỗi bước dài (render, ghép); khi vượt quá 1,5 lần thời gian dự kiến thì nêu lý do.

## Luật riêng (kiểm lại trước khi bàn giao)

Luật chung về video ở `../shared-rules.md`: chữ đúng lời David (1), video dài không cắt (2), không ghi chú kỹ thuật trên video (4), hình, bộ nhận diện, phát hành. Dưới đây chỉ là luật RIÊNG của skill này.

1. **Motion graphic kể chuyện, tự do sáng tạo** (khối 07 mục 1): chỉ giữ chữ ký nhận diện; phần còn lại AI sáng tạo theo video — một hình có thể diễn tả 1–2 ý hoặc cả video; khi ý quay lại thì vẽ tiếp lên hình đã có (mạch hình, cảnh tự vẽ `drawing`). Không có con số cố định.
2. **Khung ba đoạn** (khối 06): mở đầu đại diện (khoảnh khắc đắt giá nhất, một ý trọn có cả bối cảnh và kết luận, cùng tông, nguyên văn, chiếu lặp) → intro riêng 3–6 giây (ba đến năm cảnh câm đẹp nhất, `IntroTitle` chỉ có chữ "TRAINER DAVID CƯỜNG", `intro: {start, end}` trong `projects.js`) → nội dung chính; video dưới 1 phút chỉ có mở đầu đại diện. `projects.js` ghi `topic: '<CHỦ ĐỀ>'` (tối đa 3 chữ, trích từ lời nói) cho dấu góc + thẻ cuối.
3. **Bố cục tự chọn theo nội dung** (`../layout-design/selection-guide.md`, rồi khối cảnh minh hoạ (khối 07) + `../layout-design/layout.md`): danh mục có sẵn (dùng khi phù hợp, không bắt buộc — khi cần hình riêng thì viết cảnh tự vẽ `drawing`) — người + phụ đề, `emphasis`, `layout` (`side-card` thẻ cạnh mặt · `person-box` người vào ô bo góc + nội dung · `chapter` màn chương), `illustration` / `diagram` toàn màn hình.
   Phù hợp nội dung, người xem dễ nhận biết; khung dọc mỗi lúc ít thành phần. **Điểm nhấn trên người** (`emphasis`): làm tối viền / chữ nhấn hoặc biểu tượng cạnh mặt ở câu then chốt, giữ rõ mặt người đang nói. Có thể đổi khung, thu phóng hoặc tác động lên hình nếu hợp với ý.
4. **Màn hành động** (`action`: biểu tượng + tick + `label` cụm việc gọn, trọn ý, đúng lời) xuất hiện đúng lúc người nói giao việc cụ thể.
   **Màn chốt** (`callToAction`, cuối mọi video): video thu vào khung bo góc, chữ là **nguyên văn câu David nói cuối video** (shared-rules 1).
   "Vấn đề / Kết quả" và "gỡ" chỉ đưa lên video khi David tự nói trong video; nếu không thì chỉ dùng ở bài đăng. Claude không tự đặt câu hỏi kêu gọi, không hứa "tập sau" khi người nói không hẹn. Claude ghi câu + lý do vào `scene-plan.md`.
5. **Làm sạch:** video dài không cắt (shared-rules 2), chỉ sửa chiều hình; video ngắn: cắt phần thừa đầu/cuối, câu nói lại (giữ lần nói sau cùng), khoảng lặng + tiếng đệm theo hồ sơ; giữ cảnh vẫy tay chào cuối.
6. **Lớp phủ không che mặt** (`face-position.sh`, chạy trên khung đã nâng); nhân vật nằm thấp trong khung thì nâng khung (`lift-frame.py`) theo **chủ thể từng cảnh**: đoạn một người chọn mặt người nói, hai người giữ cả hai, đoạn demo giữ trọn màn hình (mặt trên màn hình, người hậu cảnh không tính); đổi mức ngay tại điểm đổi cảnh; mức nâng theo hồ sơ.
7. Claude không làm bản cho app chỉnh sửa (DaVinci/CapCut…), không nhắc tới trong báo cáo — David chỉ dùng bản render cuối.
   Thư mục `media/` chỉ là tên lịch sử, chứa video nguồn và clip trung gian; dọn sau khi David chốt (bước 12).
8. **Học từ 20 video nói trước camera tiếng Việt** (`references/learn-from-20-vietnamese-talking-head-videos.md`):
   - **Nhãn số danh sách** (`listItem` {n, of?, text}): khi người nói đếm từ 3 ý trở lên thì mỗi ý có một nhãn đúng lúc nói, text là cụm việc viết gọn, trọn ý, đúng lời ở đoạn đó.
   - **Thẻ tóm tắt để lưu**: video danh sách / hướng dẫn thì dùng `card` variant `steps` ngay trước màn chốt, liệt kê các ý người nói đã nói, viết gọn và trọn ý.
   - **Thẻ chương + chương YouTube** cho video dài có ý lớn: `CHAPTERS` trong scenes.js (mốc + tên trích từ lời nói), rồi chạy `chapters.py`.

## Chọn chế độ (làm đầu tiên)

**Một quy trình, một khuôn dựng** (`../shared-rules.md` mục 8 "Quy trình chung"): mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất (`assets/remotion-template`) có đủ kho hiệu ứng. Các chế độ dưới chỉ khác tham số: khung dọc hay ngang, thời lượng dài hay ngắn, số đoạn ghép nhiều hay ít, nguồn có hình người nói hay chỉ có tiếng. Lệnh tạo dự án: `zsh scripts/create-video.sh <tên ngắn> <tệp video | tệp âm thanh | danh sách đoạn .tsv>`.

| Đầu vào | Chế độ | Làm theo |
|---|---|---|
| **1 video gốc** có người nói trước camera | Phủ đồ hoạ lên video gốc (giữ nguyên hình) | Công thức "Làm video" bên dưới |
| **Nhiều file của cùng một buổi nói / cùng cảnh** (máy quay tách file, buổi 1:1, bài giảng) | **Nối file thành một video gốc** (`ffmpeg -f concat`, bỏ đoạn theo `direction-split.md` của tập — khối 00) rồi làm như 1 video — mẫu này có đủ kho | Công thức "Làm video" |
| **Một buổi nói dài nhiều chủ đề**, cần cắt đoạn thừa và **tách thành nhiều video theo hướng công việc** | Làm sạch + chép lời cả buổi một lần → phân hướng (`direction-split.md`, khối 00) → `split-video.py` → mỗi video một dự án, dựng như 1 video | `references/split-by-direction.md` |
| **Nhiều cảnh khác nhau** (vlog, sự kiện, clip minh hoạ chen vào lời nói), hoặc clip không nói trước camera | **Ghép nhiều clip**: tự sắp mạch, clip minh hoạ trích đúng câu nói liên quan, ghi thành danh sách đoạn `.tsv` rồi `create-video.sh` nối thành một nguồn và dựng như 1 video | `references/multi-segment-video.md` (khối 11, chọn cảnh) |

Mọi chế độ đều qua bước **chẩn đoán → tự chọn** (`../layout-design/selection-guide.md`, bước 0: không chép kịch bản tập trước). Chạy `review-scenes.mjs` và xem bản thử trước khi xuất.

Video mẫu không tính vào số video gốc. Khi người dùng gửi cả thư mục thì mọi video trong đó là video gốc theo thứ tự tên file (chế độ ghép); Claude chỉ hỏi khi không rõ file nào là mẫu. Với yêu cầu "Giống video trước", Claude lấy token phong cách từ `~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version/motion/src` của dự án đó.

## Đầu vào

- **Video gốc**: đường dẫn file (chế độ ghép: nhiều file).
- **Video mẫu**: file video hoặc bản quay màn hình. Khi chỉ có link YouTube/TikTok thì Claude tải bản 720p **chỉ để học** vào thư mục tạm, học xong thì xoá (`../layout-design/README.md` mục 4); hoặc dùng 4–8 ảnh chụp các cảnh tiêu biểu. Không có mẫu thì chọn trong kho đã duyệt theo nội dung. Có mẫu thì chỉ học bố cục, thứ tự hiện, chuyển động, nhịp; thẩm mỹ (màu, font, nét, bo góc, bóng, nền) luôn theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`../asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho", khối 10).
- Yêu cầu thêm của David (thông điệp chính, tên, chỗ muốn nhấn) luôn được ưu tiên hơn suy luận.
- **Khung xuất**: cùng khung với video gốc; chỉ đổi khi David **nói rõ khung** ("làm dọc", "xuất ngang"). Yêu cầu khác làm trong khung gốc — yêu cầu **tập trung vào một vùng / bỏ phần thừa quanh chủ thể** (màn hình điện thoại, laptop, vật) thì dùng **khung chủ thể** (khối 04), không cắt và phóng to cả khung:

| Gốc → xuất | Cách làm | Ở đâu |
|---|---|---|
| dọc → dọc, ngang → ngang | Bình thường | — |
| **dọc → ngang** | Video dọc đổi sang khung ngang 1920×1080: Claude tự phối bố cục, hiệu ứng và chuyển động theo nội dung sao cho đẹp, chọn trong kho đã duyệt, theo bộ nhận diện chung, không che mặt; hình hoặc video ghép chồng lên nhau đặt trong khung bo tròn góc. Video dọc ở cột giữa với chữ hai bên chỉ còn là một lựa chọn, không bắt buộc. (David xác nhận hai lần ngày 05/12/2026.) Vị trí cột video dọc: giữa, trái hoặc phải (khoá `column` trong `output.js`); cột sát một bên thì phần còn lại thành một vùng liền rộng cho hiệu ứng, hợp video ít tư liệu ghép. Các lựa chọn trong kho: nền mờ từ chính video với từ khoá và ý đang nói (`SIDES.style: 'backdrop'`), nền kênh với chữ hai bên (`SIDES` mặc định), thẻ video bo góc cạnh cột (`sideClip`), video ngang phủ kín khung (`wideClip`) | Khối khung hình (khối 04), khối cảnh minh hoạ (khối 07), khối dựng và kiểm tra (khối 17) |
| **ngang → dọc** (reframe) | Cắt khung 9:16 bám **người đang nói**, cắt nhảy khi lượt lời chuyển (không chia đôi). **Giữ nguyên thời lượng và mọi lời nói** (vẫn làm sạch ở bước 3). Cảnh không có người / phải thấy cả khung → `wide`: cả khung ngang đặt giữa nền mờ | Khối khung hình (khối 04) |

## Công thức — Làm video (1 video nói trước camera) · hồ sơ `talking-video`
| # | Bước | Khối | Lệnh chính |
|---|---|---|---|
| 1 | Môi trường *(bước nhẹ)* | [01](../modules/01-transcription/README.md) | `zsh $SKILL/scripts/check-environment.sh` |
| 2 | Tạo dự án *(bước nhẹ)* | — | `zsh $SKILL/scripts/create-project.sh "<video gốc>" "<video mẫu>" <tên>` (mục dưới) |
| 3 | Làm sạch (luật xác nhận hai lần trước khi đổi quy trình) | [02](../modules/02-cleanup/README.md) | `analyze-cleanup.sh` → sửa cut-points.json → `apply-cleanup.py` |
| 4 | Đổi khung (nếu cần) + kế hoạch khung theo chủ thể từng cảnh (`checks/faces/framing-plan.json`; đoạn demo, khóa 0: `framing-override.json`) + nâng khung | [04](../modules/04-framing/README.md) | `analyze-reframe.sh` + `reframe-plan.py sheet|apply` / `set-output.py` · `lift-frame.py "$P"` → `lift-frame.py "$P" apply` → xem `framing-check.jpg` |
| 5 | Chép lời + hiểu video *(bước nhẹ)* | [01](../modules/01-transcription/README.md) | `analyze-video.sh` |
| 6 | Phụ đề | [03](../modules/03-captions/README.md) | `captions.py` → sửa từng dòng |
| 6b | **Chẩn đoán → tự chọn**: yêu cầu người dùng, loại nội dung, bố cục nền (khung gốc / khung chủ thể / pillar), lớp thông tin (bảng ghi chú chạy `NOTES`, chương), mỗi cảnh Cần · Vì · Làm | [`viewer-needs.md`](../layout-design/viewer-needs.md) · [`selection-guide.md`](../layout-design/selection-guide.md) · [04](../modules/04-framing/README.md) | `diagnosis.py` → (`subject-frame.py grid` → `apply`) |
| 7 | Phong cách (video mẫu / dự án cũ) · **tuyến nội dung → nhạc** (`project.route`, bắt buộc, ghi sau apply-cleanup.py) | [10](../modules/10-brand-identity/README.md) · [09](../modules/09-audio/README.md) | style.md → theme.js |
| 8 | Kịch bản: bố cục tự cân · điểm nhấn · màn chốt nguyên văn | [07](../modules/07-illustration-scenes/README.md) · [08](../modules/08-ending/README.md) · ([06](../modules/06-opening/README.md) chỉ khi được yêu cầu) | scenes.js + scene-plan.md |
| 9 | Tránh che người | [05](../modules/05-avoid-covering-subject/README.md) | `face-position.sh` |
| 10 | Chụp thử → render → xuất chính thức (soát cảnh chặn, dấu xuất) → soát trên file MP4 cuối (+ âm thanh) | [17](../modules/17-quality-control/README.md) · [09](../modules/09-audio/README.md) | `preview-stills.mjs` → `render-layers.mjs` → `export-final.py` → `check-final.py` (bảng ảnh `checks/final/contact-sheet.jpg`) |
| 11 | Phát hành: tiêu đề, màn kết/chương/teaser (YouTube video dài), thumbnail (ngang) hoặc ảnh bìa dọc (dọc), số liệu | [15](../modules/15-publishing/README.md) · [08](../modules/08-ending/README.md) · [14](../modules/14-thumbnail/README.md) · [16](../modules/16-metrics-analysis/README.md) | `teaser.py` · `chapters.py` · `automation/image-tools/identity-template/render-identity-image.py` (kiểu A, D1, D2) · trang HTML ghép chữ (kiểu B, C) · `thumbnail.sh` (chỉ ảnh bìa podcast không mặt) |
| 12 | Bàn giao bản cuối ngay khi hoàn thành, **tải đủ toàn bộ lên Drive** (David 25/11/2026; không chờ duyệt trước khi bàn giao, cây quy trình giao kết quả cho David (mã A6)) → David góp ý (quy trình sửa video theo góp ý, mã B13: sửa, tải bản mới lên, xoá bản cũ) hoặc chốt → David chốt thì tự dọn dẹp, đưa dự án lên Drive, xoá bản gốc theo quy trình (`../shared-rules.md` mục 8 "Quy trình chung") | [17](../modules/17-quality-control/README.md) | `ready-to-post.sh send <tên tập>` → `clean-episode.py --delete <dự án>` → `save-to-drive.sh <dự án>` (nền) |

### Tạo dự án
`$SKILL` trong mọi lệnh của skill này: thư mục chứa file này, tức `<repo bộ não>/skills/video-production/edit-video-by-style` (đường dẫn tính từ repo, giống nhau với mọi AI và mọi máy; lối tắt của từng AI như `~/.claude/skills/`, `~/.agents/skills/` cũng trỏ về đây). Khi không có video mẫu thì để `""`.

```bash
zsh $SKILL/scripts/create-project.sh "<video gốc>" "<video mẫu>" <tên-ngắn>
```
Script tạo `~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version/` (gốc tự đặt vào `<mã video gốc>/source/`; tên `vlog-…` thì vào `~/Movies/videos/vlog/<tên>/`) với cấu trúc chuẩn (cuối file), chép video, chép template Remotion vào `motion/`, điền thông số vào `motion/src/projects.js`, cài gói npm. Dòng cuối là `$P`.

## Bảng phụ thuộc (sửa X thì chạy lại Y)
| Sửa | Chạy lại |
|---|---|
| cut-points.json (làm sạch) | apply-cleanup.py → lift-frame.py apply → analyze-video.sh → captions.py → dời mốc scenes.js → face-position.sh → render |
| scenes.js (mốc / loại cảnh) | face-position.sh → `node render-layers.mjs <id>` → export-final.py |
| captions.js | `node render-layers.mjs captions` → export-final.py |
| theme.js / brand | render lại tất cả |
| projects.js (topic, youtubeEndSeconds, schedule) — ghi lại SAU apply-cleanup.py (script này ghi đè projects.js) | `node render-layers.mjs end-card` (màn kết YouTube) → export-final.py |
| final-video (teaser) | chapters.py |
| hồ sơ talking-video | chạy lại khối dùng khoá đó (bảng khoá trong brand-profiles/talking-video.md) |

## Tiêu chí đạt (rà soát trước khi bàn giao)
- Khung ba đoạn đúng khối 06 (mở đầu đại diện là một ý trọn trong mức độ dài tham khảo, intro riêng 3–6 giây khi video từ 1 phút, không còn intro thương hiệu chung) · có điểm nhấn, vài kiểu phù hợp nội dung, video không rối · không che mặt, không có chữ lớn tự do đè lên người
- Bố cục phù hợp nội dung (xem ảnh tĩnh: người / ý có rõ không) · phụ đề đúng chữ, không bị đè · tiếng Việt đủ dấu · không có gì tràn vùng đỏ
- Màn chốt nguyên văn, không thẻ cuối (video dọc ngắn: màn chốt trên hình, không thanh thời gian — `../asset-library/shared-identity.md` mục 1 "Thành phần cố định") · (YouTube video dài) màn kết, chương, teaser · thumbnail nếu xuất ngang · publishing.md + metrics.md
- Âm lượng theo chuẩn chung, tiếng rè không tăng so với nguồn; thời lượng đúng

## Điều kiện duyệt chuyển động

Lập bản đồ từ toàn bộ mạch lời trước khi chọn cảnh. Mỗi đoạn ý cần chỉ ra người xem cần hiểu, nhớ hoặc kiểm chứng điều gì, và hình hoặc chuyển động giúp gì ở đúng thời điểm. Có thể giữ người nói và phụ đề khi ánh mắt, cử chỉ hoặc chính câu nói đủ truyền ý. Giải thích lựa chọn đó theo từng đoạn. Mật độ cảnh theo nội dung. Thẻ nhận diện, phụ đề và màn chốt phục vụ vai trò riêng của chúng.

Phiếu quy trình dựng video tự quay (mã B6) yêu cầu bản đồ ý trước khi xuất và biên bản phát liền mạch trên chính MP4 cuối. Dùng định dạng ở [khối dựng và kiểm tra (khối 17)](../modules/17-quality-control/README.md#kiểm-cảm-nhận).

## Sửa theo góp ý

David thường góp ý kiểu "cảnh 2:08 chữ to quá", "đổi hình thợ hồ", "bỏ cảnh AI". Claude sửa đúng chỗ trong `scenes.js`/component/ảnh;
nếu đổi mốc thì chạy lại `python3 -I $SKILL/scripts/face-position.py "$P"`; sau đó chạy `node render-layers.mjs <id>` (chỉ cảnh đó), rồi `export-final.py`, rồi kiểm khung hình quanh mốc đó. Đổi phong cách toàn bộ thì sửa `theme.js`, render lại tất cả.
Với yêu cầu "Giữ lại đoạn bị cắt"/"cắt thêm đoạn X", Claude đổi mốc bản cuối sang mốc thô bằng `segments.json`, sửa `cut-points.json`, lưu bản `segments.json` cũ, chạy `apply-cleanup.py`, dời mốc mọi cảnh (`start`, `end`, `at`…) theo bảng mới. Chỉ render lại cảnh có điểm thay đổi nằm **bên trong** cảnh đó, rồi chạy `export-final.py`.

## Cấu trúc dự án

```
~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version/
├── media/           # source-video.mp4 (bản sạch), source-video-raw.*, <id>.mov (ProRes 4444 alpha), safe-area.png
├── motion/                  # dự án Remotion (src/scenes.js, theme.js, fonts.js, components/, public/images/)
├── images/                  # search-keywords.json, candidates.json, small-images/, contact-sheet/, chosen-images.json, credits.tsv
├── references/                     # video mẫu + phân tích
├── checks/                   # khung kiểm tra; reframe/ = plan.json, camera-shots.jpg; cleanup/ = cut-points.json, cut-points.md, segments.json
├── publishing/              # publishing.md (tiêu đề, mô tả) · thumbnail-1.jpg · thumbnail-2.jpg (+ @160 xem cỡ điện thoại)
├── style.md · scene-plan.md · image-credits.txt (nguồn ảnh để dán vào mô tả bài đăng) · metrics.md
└── final-video.mp4          # BẢN CUỐI
```

## Tiêu chí nghiệm thu

**Chuẩn bắt buộc** gồm các mục dưới đây. Với bản cuối, đối chiếu đoạn cắt với âm thanh gốc tại chỗ nối và các câu có điều kiện, phủ định hoặc số liệu. Xem lại các mốc đồ họa xuất hiện để xác nhận nhân vật, vật thể hoặc chữ đang mang thông tin vẫn nhìn rõ. Ghi mốc đã kiểm trong bàn giao.

**Phạm vi sáng tạo** gồm cách minh họa, bố cục và nhịp xuất hiện đồ họa theo nội dung, trong giới hạn nhận diện và vùng an toàn. Ghi lựa chọn đáng kể cùng lý do giúp người xem, sau khi bản cuối qua chuẩn bắt buộc.

1. Claude không hỏi giữa chừng, trừ khi có tín hiệu nặng; khung xuất đúng khung gốc trừ khi David yêu cầu đổi; báo cáo có "đã chọn X vì Y".
2. Phụ đề và màn chốt nguyên văn lời David; chữ đồ hoạ khác gọn, trọn ý, chỉ nói điều David đã nói ở đúng đoạn đó; chữ intro riêng chỉ có tên TRAINER DAVID CƯỜNG.
3. Video dài được để nguyên; video ngắn được làm sạch mà không mất ý.
4. Có motion graphics phù hợp nội dung (vài kiểu, không rối), bố cục tự cân, không che mặt, không có gì tràn vùng đỏ.
5. Phụ đề đúng chữ, đủ dấu, không bị đè; âm lượng đạt chuẩn chung.
6. Đã chụp kiểm tra đúng các mốc dễ lỗi trước khi bàn giao.
7. Đủ gói phát hành (tiêu đề, ba ảnh bìa dọc, thêm ba thumbnail ngang nếu xuất ngang, mẫu số liệu); David không phải sửa lại vì vi phạm luật đã chốt.
8. Đã bàn giao bản cuối ngay khi hoàn thành, tải đủ toàn bộ lên Drive `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/` (cả bản xem dung lượng thấp; kết quả chung của buổi trong tập phân hướng khi tách theo hướng), đã so khớp. Sau khi David chốt: bản cuối ở `<tập>/ready-to-post/` và Drive `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/` (✅ trên trang `localhost:8765/mac`); đã chạy `clean-episode.py --delete` rồi `save-to-drive.sh`; tập đã lên Drive `videos/<mã video gốc>/<ngày>-<tên>/`, đã xoá trên Mac, đã ghi loại vào `projects/drive-storage.md`; phần ⏸ (làm chưa xong) đã hỏi David.

## Tài liệu kèm (chỉ đọc khi bước cần, khi cân nhắc đổi luật hoặc gỡ lỗi)

- `references/common-errors.md` — lỗi đã gặp và cách tránh (đọc một lần ở đầu phiên).
- `references/test-segment.md` — dựng đoạn thử ngắn cho David xem trước khi dựng cả video.
- `references/split-by-direction.md` — tách một buổi dài thành nhiều video theo hướng (`split-video.py`).
- `references/analyze-style.md` — đọc video mẫu thành token phong cách; bảng font Google có tiếng Việt.
- `references/scene-design.md` — các loại cảnh có sẵn, khi nào dùng loại nào, vùng an toàn.
- `references/scene-example.js` — kịch bản 17 cảnh thật đã duyệt.
- `references/changelog.md` — sổ quyết định theo ngày + lý do.
- `references/handover.md` — mẫu báo cáo.
- `references/multi-segment-video.md` — chọn và sắp cảnh khi ghép nhiều clip (việc dựng đi qua khuôn dựng duy nhất).
- `../modules/16-metrics-analysis/metrics-form.md` — mẫu số liệu sau khi đăng.
- Template Remotion dùng chung với **edit-podcast**: `stage.jsx`, composition `background`, `speakers.js`, `audio-envelope.js`, nhánh `project.podcast` trong layout.js — chỉ bật khi `project.podcast`; khi sửa template thì giữ nguyên các phần này.
- `scripts/create-video.sh` — lệnh tạo dự án chung (một tệp, danh sách đoạn `.tsv`, hoặc âm thanh) cho khuôn dựng duy nhất `assets/remotion-template`.
