---
description: "Luật chung của bộ skill dựng video (một nguồn cho cả 3 skill), đọc trước mọi skill video."
---

# Luật chung — bộ skill dựng video của David (một nguồn cho cả 3 skill, 4 loại video)

Người dựng đọc file này trước khi dùng mọi skill dựng video. Mỗi SKILL.md chỉ ghi luật RIÊNG của skill đó; khi trùng ý thì file này được ưu tiên, trừ khi SKILL.md ghi rõ là ngoại lệ. Thói quen làm việc chung (hỏi, chạy lệnh, cuối việc) nằm ở `../working-standards.md`. Lý do của từng luật: sổ `<skill>/references/changelog.md`.

## 0. Kim chỉ nam
- **Người xem là trung tâm.** Người dựng học các kênh lớn (The Diary of a CEO, Hormozi, MrBeast, Ali Abdaal, Jay Shetty, Mel Robbins…) về **nhịp và cách trình bày** giữ chân người xem. Mục tiêu mỗi video: người xem **ở lại → HIỂU ý chính → LÀM theo**; đo lại bằng số liệu thực tế ở khối số liệu sau đăng (khối 16).
- **Thẩm mỹ do người dựng lựa chọn theo nội dung và hình mẫu.** Nhận diện David là tài nguyên của kênh. Người dựng có thể phối màu cảnh, chữ, nền, bố cục, âm thanh và chuyển động theo ý đang truyền tải.
- **Dựng đúng hình mẫu:** khi David yêu cầu bám chính xác mẫu, lấy ngôn ngữ hình của mẫu làm chuẩn của cảnh. Bỏ màu, font, dấu góc, khung, bố cục và chuyển động nhận diện nội bộ ở cảnh đó. Tách tư liệu, lời và mốc của David khỏi CSS, font, hình học và đường chuyển động của mẫu. Nếu tác giả chia sẻ template dùng lại được, ưu tiên chạy template đó trước khi tự tái dựng.
- **Mọi lựa chọn được tự thiết lập theo nội dung nguồn**, để phát huy tối đa sức mạnh của AI: mẫu, bố cục, lớp thông tin, kiểu cảnh, thẩm mỹ, nhạc, khung đều do người dựng (AI nào cũng vậy) lập luận từ chính tài nguyên (`layout-design/viewer-needs.md` → `selection-guide.md`), không sao chép từ tập trước, không chờ
  David chỉ định. Công cụ soát nhắc khi chưa ghi chẩn đoán (`review-scenes.mjs`).
- **Dùng kho hình mẫu linh hoạt.** Học bố cục, chuyển động, điểm nhìn, nhịp và âm thanh. Có thể dựng đồ họa phủ lên hình, bám chủ thể, đổi khung, thu phóng hoặc phối nhiều lớp khi chúng làm rõ ý hoặc tăng sức biểu đạt. Tự chuyển thể hoặc viết cảnh mới khi cần. Khi người nói đang hiện trong cảnh, giữ rõ mặt người nói qua cả chuyển động và điểm chuyển cảnh. Lời nói và tư liệu gốc là căn cứ về nội dung.
  Mẫu là điểm tựa, không phải khuôn đo cứng: số đo, vị trí, cỡ chữ của mẫu chỉ là gợi ý. Sau khi phối, người dựng tự nhìn ảnh thử bằng mắt người xem và chỉnh cho cân đối: các khối cùng hàng thì cùng tâm hoặc cùng mép, chữ có thứ bậc rõ (một từ khoá chính, chữ phụ đủ đậm để đọc), khoảng trống hai bên cân nhau, ngắt dòng theo cụm nghĩa (David góp ý 01/12/2026: "thẩm mỹ cho người xem cần cân đối và phù hợp chứ đừng máy móc cố định theo mẫu quá").

## 1. Nội dung
- **Không bịa đặt.** Phụ đề và màn chốt là **trích hoặc bỏ bớt lời người nói**, không diễn đạt lại. Chữ to, thẻ, màn hành động được viết gọn nhưng chỉ nói điều người nói đã nói ở đúng đoạn đó. Tên riêng, con số, vế đối lập, từ phủ định giữ nguyên. Tên chưa chắc chính tả thì xử lý theo khối chép lời (khối 01).
- **Chữ trên video đúng lời David** (luật video đúng lời David). Phụ đề và màn chốt lấy nguyên văn từ chính lời David nói. Chữ đồ hoạ khác (thẻ chữ, điểm nhấn, chữ trong hình động) được viết gọn như các kênh YouTube hình mẫu, nhưng phải trọn một ý, đọc riêng vẫn hiểu, và chỉ nói điều David đã nói ở đúng đoạn đó: không thêm ý, không đổi nghĩa, không ghép các chữ rời rạc. Ví dụ: câu "tập đoàn lớn và công ty lớn cũng tập trung rất mạnh vào công nghệ và AI" không được ghép thành hai mảnh "tập đoàn lớn / công nghệ và AI"; thẻ đúng là "Tập đoàn lớn và công ty lớn cũng tập trung mạnh vào công nghệ và AI" (bỏ "những", "họ", "rất", không thêm chữ nào David không nói). Không bỏ chữ làm đổi nghĩa ("không **muốn** làm một mình"). Hiệu ứng số chạy không hiện số David không nói.
- **Câu Claude tự viết chỉ ở bài đăng**: tiêu đề, thumbnail, mô tả, bình luận ghim — viết đúng ý người nói, không thêm thông tin hay lời hứa ngoài video, không đặt tiêu đề câu khách sai sự thật.
- **Nhãn cố định của khung** (không phải lời): "Bản đầy đủ trên kênh …" ở thẻ cuối dẫn về bản đầy đủ, và **lịch phát hành do David cung cấp** ("Tập mới mỗi thứ 6") — `project.schedule` (1 video), `STAGE.schedule` (podcast), plan.json `"schedule"` (vlog), `"end_card": {"schedule"}` (highlight). Claude không tự đặt lịch.
- **Lằn ranh** (danh sách theo từng hướng: khối lọc nội dung (khối 00) mục 3 "Lằn ranh = CẢNH BÁO, David quyết"; gốc `career-strategy.md` 4.7): đoạn chạm lằn ranh bị loại khỏi chữ trình bày trên video và khỏi clip trích ngắn. Câu chủ chốt liên quan tới lằn ranh thì báo David, không tự sửa lời. Ở video dài: cảnh báo trong phiếu lọc và báo cáo, mặc định giữ lời, David quyết định ở bản cuối (khối 00 mục 3 "Phụ đề").
- Câu do Whisper bịa đặt ở đoạn không có lời ("Hãy subscribe cho kênh…", "Cảm ơn các bạn đã xem") thì bỏ.

## 2. Nhịp
- **Mở đầu 0–3 s** nói ngay video nói về điều gì / đang đặt cược gì, bằng lời thật của David. Thẻ tiêu đề mở đầu: khối mở đầu (khối 06).
- **Video dài (trên 3 phút) không cắt gì**: podcast, tâm sự, thực tế, nói trước camera là BẢN GỐC, để nguyên cả khoảng lặng, "ờ/ừm", ngập ngừng, nói lại, đoạn dẫn dắt, phần đầu/cuối. Những chỗ góc nhìn kỹ thuật coi là lỗi lại là nét tự nhiên của người kể; giá trị của đoạn hay nằm trong cả câu chuyện dẫn tới đoạn đó. Không rút gọn video dài thành các đoạn hay.
  Riêng khi **tập liên quan tới nhiều hướng nghề** (mỗi hướng một bản, khối lọc nội dung (khối 00) mục 0b "Phân hướng từng đoạn, ghép bản theo hướng") hoặc **David yêu cầu bỏ ý** cụ thể ("cắt ý X", "ý chưa trọn thì cắt"): bỏ trọn các đoạn ngoài hướng hoặc các đoạn nói ý đó, phần còn lại giữ theo thứ tự buổi nói và vẫn để nguyên trong từng đoạn (`edit-video-by-style/references/multi-segment-video.md` mục 11).
  Riêng khi **làm lại video cũ**: cắt màn tiêu đề và lời chào hoặc lời giới thiệu kênh cũ (tên kênh cũ, nghề cũ, kinh doanh) và chữ, viền kênh cũ in trong hình — chỉ đúng các đoạn đó (khối 02). Phần lằn ranh David chọn cắt thì chỉ cắt đúng đoạn đó.
- **Rút khoảng lặng chỉ áp dụng cho video tối đa 3 phút và đoạn nổi bật**: khoảng lặng ít nhất 0,45 s thì rút còn khoảng 0,24 s, và cắt cứng bỏ tiếng đệm "ờ", "ừm" đứng riêng. Chọn chuyển động theo ý và kiểm tra mặt khi thay đổi cỡ khung. giữ 1 s lặng sau câu hỏi kêu gọi. Clip ngắn luôn trích từ bản gốc, ưu tiên dẫn người xem về video dài trên YouTube; người xem không chuyển sang thì clip vẫn cần tạo tương tác / tin nhắn trên Facebook, TikTok. **Vlog ghép** giữ nhịp tự nhiên.
- Nhịp cắt và nhịp hiệu ứng đi theo ý, cách nói và hình gốc.
- Mỗi màn gồm một ý, một hình, một câu. Không chồng 2 lớp phủ.
- **Đường cảm xúc và một đỉnh** (mọi loại video): trước khi lên cảnh, viết cảm xúc từng đoạn (với mỗi cảm xúc, ghi yếu tố nào trên màn hình gây ra cảm xúc đó) và chọn **một** đỉnh. Đỉnh nhận motion graphic lớn nhất; đoạn ngay trước đỉnh để ít hình (phụ đề vẫn chạy). Video dài vẫn không cắt: đường cảm xúc chỉ dùng để đặt motion graphic. Vlog ghép: hai đoạn liền nhau cùng cảm xúc thì bỏ hoặc đổi một đoạn. Highlight vẫn chọn theo 4 câu (khối 13). Cách làm: khối cảnh minh hoạ (khối 07); kiểm cảm nhận: khối dựng và kiểm tra (khối 17).

## 3. Phụ đề (một nguồn: `asset-library/caption-styles.js`; cách làm: khối 03)
- **Video ngắn** — highlight, podcast dọc (mọi độ dài), video 1 người dọc tối đa 90 s: mỗi lần hiện **một cụm trọn ý khoảng 5–8 chữ** (tối đa
  2 dòng), **cỡ bằng chữ trong thẻ motion graphic** (`short_font_size` 58), chữ thường, viền đen mảnh, không hộp nền, từ khoá màu nhấn, ngay trên
  thanh thời gian (`ShortLine`). Chế độ này tự bật; chỉ định thủ công `project.short = true|false` (1 video) hoặc `SHORT` trong cut-list.js (ghép).
- **Video dài, vlog, podcast ngang**: hộp tối, đầy đủ câu, ở đáy vùng an toàn (`CAPTION_STYLE`).
- **Podcast đồ hoạ dọc trích ngắn**: không có dải phụ đề; cả câu đang nói hiện to giữa khung làm đồ hoạ (`main_text`).
- **Mỗi thời điểm một vị trí chữ** (mọi loại, mọi khung): lớp motion graphic có chữ (chữ to, thẻ, nhãn, ô liệt kê, sơ đồ, màn hành động, thẻ tiêu đề, màn chốt) đang hiện thì **phụ đề nhường**; hết lớp đó thì phụ đề hiện tiếp đúng cụm đang nói. Không tính dấu góc, tiêu đề ghim, thanh thời gian. Cảnh không có chữ: `props.keepCaptions = true` để giữ phụ đề. Lý do: người xem không đọc được hai vị trí cùng lúc.
- **Màu theo nghĩa**: trong `highlights`, mục bắt đầu bằng `+` là nên làm (xanh quy trình), `-` là tránh (đỏ), còn lại màu nhấn — chỉ khi lời có cặp nên/tránh.
- Phụ đề luôn đầy đủ, đúng từng chữ. Không gắn cố định phụ đề vào hình (burn-in) bằng ffmpeg (không có libass).

## 4. Hình
- **Mọi video đều có điểm nhấn** (motion graphics hiểu theo nghĩa rộng: yếu tố thu hút ánh nhìn người xem vào ý đang nói) — kể cả video dựng ít hiệu ứng cũng vẫn có điểm nhấn. Có nhiều loại: hình vẽ, chữ nhấn cụm then chốt, sơ đồ, đường vẽ tiếp, cảnh toàn màn hình. Thay đổi kiểu và chuyển cảnh qua các cảnh, giữ gọn (mục 0 "Kim chỉ nam"). Cách chọn: khối cảnh minh hoạ (khối 07).
- **Có hình quay thì ưu tiên hình gốc cùng motion graphics.** Giữ toàn cảnh nếu địa điểm, vật thể hoặc cử chỉ đang mang thông tin. Đặt đồ họa cạnh người hoặc chia khung và giữ video đang chạy khi vùng trống không đủ. Chỉ thay toàn khung bằng đồ họa khi số liệu hoặc quan hệ giữa các số khó đọc ngay cả trong bố cục chia khung. Giữ đoạn thay hình ngắn và trở về hình gốc khi người xem đã nắm được số liệu. Áp dụng [mục 4a](layout-design/README.md#4a-tái-dựng-theo-đúng-video-mẫu) khi dựng theo mẫu hoặc làm bản trình diễn kho.
- **Bố cục tự cân đối** theo thước đo ở `layout-design/README.md` mục 2, chọn từ `layout-design/layout.md`.
- **Tự chọn trước kế hoạch cảnh** (cả ba skill dựng: edit-video-by-style, edit-podcast, cut-highlights): yêu cầu người dùng → chẩn đoán → loại nội dung → bố cục nền, lớp thông tin → mỗi cảnh "Cần · Vì · Làm" (cảnh cần gì, vì sao cần, làm bằng cách nào) theo `layout-design/viewer-needs.md` và `selection-guide.md` (`diagnosis.py`); ghi vào `scene-plan.md`.
- **Giữ rõ mặt người đang nói.** Người dựng có thể tác động đến nền, thân người, kích thước và vị trí khung. Khi cắt sang tư liệu, màn hình hoặc đồ họa theo mạch kể, kiểm tra điểm chuyển để lời và hình vẫn liền ý. Khi trở lại hình người nói, giữ mặt rõ, kể cả khi có lớp chuyển động hoặc đang đổi khung. Xem thử tại các thời điểm hiệu ứng vào, đang chạy và ra trong kích thước phát hành.
- **Trình bày ý trong thẻ** (mọi thẻ từ 2 dòng ý, kể cả cảnh tự vẽ): mỗi ý có **gạch đầu dòng**, **viết hoa chữ đầu**, giữa hai ý có **khoảng cách rõ** (lớn hơn hẳn khoảng cách giữa hai dòng của cùng một ý), dòng xuống hàng thụt theo chữ — người xem nhìn là đếm được có mấy ý. Mẫu đã làm sẵn:
  thẻ `side-card` / `card` (`layout.jsx`); người viết kịch bản không tự gõ ký hiệu gạch vào chữ.
- Chữ tiếng Việt đủ dấu, không chồng dòng (`VIETNAMESE_LINE_METRICS`, chừa 0,5 em trên / 0,32 em dưới).
- **Nhiều ảnh thật minh hoạ**: mỗi khi lời nhắc tới một nơi, người, vật, việc cụ thể thì ưu tiên ảnh thật, dùng biểu tượng vẽ cho ý trừu tượng. **Ảnh chỉ được chụp tại Việt Nam, liên quan người Việt Nam** (đọc mô tả / danh mục ảnh để chắc chắn; tìm kèm "Vietnam" / tên tiếng Việt). Không có ảnh Việt Nam hợp giấy phép thì dùng biểu tượng vẽ, không dùng ảnh nước ngoài. Nguồn ghi vào `image-credits.txt`.
  Số liệu luôn thể hiện bằng hiệu ứng, đúng con số người nói. Kết quả, con số mà clip gốc có bằng chứng thật (ảnh giá, hoá đơn) thì ưu tiên trình chiếu.
- Không ghi chú kỹ thuật trên video (×1,6, slow-mo…). Không đặt màn nguồn ảnh ở cuối video; nguồn ghi vào `image-credits.txt`.
- **Video gốc khung nào thì mọi kết quả ra khung đó** (bản dài, clip ngắn, highlight, bản theo hướng, mọi kênh đăng). Chỉ đổi khung (ngang ↔ dọc)
  khi David yêu cầu rõ trong chính việc đang làm; kênh đăng quen dùng video dọc không phải là lý do đổi khung. Nguồn không có hình (chỉ có âm thanh) thì chọn khung theo `edit-podcast`.

## 5. Bộ nhận diện
Một nguồn: `asset-library/shared-identity.md` — chữ ký nhận diện, vị trí và luật của thành phần cố định (vùng an toàn, dấu góc, thanh thời gian, phụ đề, màn chốt, thẻ cuối, màn kết YouTube), video dọc ngắn. Âm thanh nhận diện (tiếng ký hiệu, nhạc kênh, mức âm lượng):
khối âm thanh (khối 09). Khi sửa nhận diện thì giữ đồng bộ cả 4 loại.

## 6. Lời kêu gọi
- Ưu tiên **câu mệnh lệnh nằm sẵn trong lời** ("Hãy chọn…", "thử làm…") — các video dẫn đầu gần như không có câu "hãy bình luận".
- Màn hành động (`action`) xuất hiện đúng lúc người nói giao một việc làm được; mỗi video có một đến hai lần màn hành động.
- Màn chốt nằm ở khoảng 4 s cuối mọi video, câu là nguyên văn lời người nói (khối 08). Câu mời bình luận / "gỡ" theo luật kênh nằm ở mô tả và bình luận ghim, chỉ đưa lên video khi David tự nói trong video.

## 7. Phát hành (bước cuối của MỌI skill — chuẩn MrBeast / Paddy Galloway; cách làm: khối 15)
Ghi `<dự án>/publishing/publishing.md`:
- **3 tiêu đề** (tối đa 60 ký tự, một ý, gây tò mò nhưng đúng ý video) xếp theo độ mạnh; tiêu đề và thumbnail **bổ sung** cho nhau, không lặp chữ. Cách viết tiêu đề, chữ trên thumbnail, mô tả: `modules/15-publishing/packaging-standard.md`.
- **Thumbnail** chỉ làm khi video xuất ngang VÀ đăng YouTube; luật và mẫu ở khối thumbnail (khối 14). **Video dọc**: không ghép bìa trước video (giây đầu dành cho câu mở); ghi **mốc khung bìa đề xuất** (giây) để David chọn khi đăng.
- **Video trên 3 phút đăng YouTube** (với mọi video trên 3 phút, ngang hay dọc, Claude tự quyết theo hướng nội dung và `brand-profiles/channel.json`, ghi trong báo cáo):
  - **Màn kết YouTube 15–20 s**: 1 video/podcast `project.youtubeEndSeconds = 20` (ghi sau bước làm sạch — apply-cleanup.py viết lại projects.js);
    vlog ghép `"youtube_end_seconds": 20` trong plan.json. Ghi vào publishing.md: "gắn màn kết trong YouTube Studio: 2 video (trái/phải hoặc trên/dưới) + nút đăng ký (tròn giữa dưới)".
  - **Chương YouTube**: `python3 -I edit-video-by-style/scripts/chapters.py <dự án>` → `publishing/chapters.txt` dán vào mô tả.
  - **Teaser** (câu then chốt, trọn câu, nguyên văn; số câu và độ dài do Claude tự chọn theo nội dung) khi video đủ dài để người xem cần một lời mời xem tiếp (podcast, nói trước camera, vlog nói chuyện): sau render, chọn các câu then chốt (trọn câu, nguyên văn) → `python3 -I edit-video-by-style/scripts/teaser.py <dự án> <từ-đến> …` (chạy TRƯỚC chapters.py).
- Mô tả bài đăng và bình luận ghim theo luật kênh (khối 15), hashtag theo `brand-profiles/david-brand-voice.md`.
- Gửi David: video, thumbnail (SendUserFile), tiêu đề.

## 8. Quy trình chung

- **Một quy trình, một khuôn dựng** (David duyệt 30/11/2026): Mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất có đủ kho hiệu ứng. Các video chỉ khác nhau ở tham số: khung dọc hay ngang, thời lượng dài hay ngắn, số đoạn ghép nhiều hay ít, và nguồn có hình người nói hay chỉ có tiếng. Hiệu ứng mới học được nối vào khuôn duy nhất đó, nên mọi loại video dùng được ngay. Lệnh tạo dự án chung: `edit-video-by-style/scripts/create-video.sh <tên ngắn> <nguồn> [audio]` (nguồn là một tệp video, một tệp âm thanh, hoặc danh sách đoạn `.tsv`); khuôn: `edit-video-by-style/assets/remotion-template`.

**Máy Windows** (David 26/11/2026): cách đưa lên Drive và giới hạn khi dọn trên máy đó theo `projects/drive-storage.md` mục "Máy Windows".
- **Phiếu việc và làm từ gốc** (mọi skill dựng, mọi AI; quy trình phiếu việc (mã A10)): lệnh tạo dự án tự mở phiếu việc, đi đủ từng bước theo `work-ticket.py next`, bản cuối chỉ do lệnh xuất của repo làm ra và chỉ giao qua `ready-to-post.sh send` khi phiếu đạt. "Làm video này" (kể cả tài nguyên đã làm) là dựng lại từ video gốc trong dự án mới theo skill hiện hành; chỉ sửa trên bản dựng cũ khi David nói rõ "sửa" (quy trình sửa video theo góp ý, mã B13): khi đó phiếu của dự án cũ tự đánh dấu bước bị ảnh hưởng là hết hiệu lực.
- **Cách chạy một công thức** (mọi skill dựng: `edit-video-by-style`, `edit-podcast`, `cut-highlights`):
  - SKILL.md là **công thức**: thứ tự khối, quyết định riêng của loại, tiêu chí đạt. Cách làm từng bước ở README của khối; sửa cách làm thì sửa khối, không sửa công thức. Con số lấy ở hồ sơ `brand-profiles/`, không ghi cố định.
  - Đọc trước: `../working-standards.md` · file này · hồ sơ của loại; `references/common-errors.md` của skill (và của skill gốc khi dùng chung template) đọc một lần ở đầu phiên. File khác chỉ đọc ở đúng bước cần (cột "Khối" của công thức).
  - Bước đánh dấu *(bước nhẹ)*: nhắc đổi sang mô hình chi phí thấp hơn theo `../working-standards.md` mục 3.
  - AI ghi góp ý của David đúng một chỗ: khối dựng video hoặc skill bị ảnh hưởng, kèm một dòng ở sổ `references/changelog.md` của skill.
- Hỏi, chạy liên tục, lệnh nền, báo cáo cuối: `../working-standards.md` mục 2–4; mật khẩu: `AGENTS.md` luật không tự động vào mạng xã hội và quyền riêng tư. Riêng video: đã có quy trình nên không có điểm dừng duyệt giữa chừng (`process-tree.md` mục 1 "Điểm duyệt, chế độ tự chạy, không lệch quy trình") (kể cả kế hoạch ghép vlog); báo cáo cuối thêm "đã chọn X vì Y" và tên riêng cần xác nhận.
- Không tải video từ YouTube/TikTok để dựng (đề nghị David gửi file); tải để học mẫu: `layout-design/README.md` mục 4.
- Chụp thử (stills) trước khi render để Claude tự rà soát, không gửi David chốt; kiểm bản cuối theo khối dựng và kiểm tra (khối 17) và khối âm thanh (khối 09). **Chụp có giới hạn:** chụp đúng mốc dễ lỗi (khung mới lần đầu, chỗ chồng lớp, điểm cắt, màn chốt, thẻ cuối, chỗ David góp ý), không chụp từng cảnh; xem bố cục thì dùng ảnh thu nhỏ.
- **Khi có góp ý, Claude sửa rồi render lại toàn bộ ngay**, không chờ chữ "render"; bàn giao lại như lần đầu (Drive + trang xem kết quả). Render nối tiếp, không song song. Claude làm liên tục từ đầu tới khi giao video, không dừng chờ duyệt ở bước nào (các điểm duyệt bắt buộc vẫn giữ); Claude không đăng (David tự đăng), dọn dẹp làm khi David nói "chốt".
- **Tự lựa chọn thẩm mỹ:** người dựng chọn nhận diện trong cảnh, dấu góc, màn chốt, thẻ cuối, nhạc và mức đồ họa theo nội dung. Chuẩn âm lượng và nơi giao file theo yêu cầu dự án. Tên riêng chưa chắc chắn thì kiểm lại với nguồn.
- **Thử skill bằng đoạn ngắn trọn một ý:** cắt từ đầu tới cuối một ý của video nguồn (không cố định số giây, không chạy cả video dài)
  vào thư mục thử riêng `episode-thu-…`, chạy theo skill, cho David xem bản cuối, xong thì dọn dẹp. Đoạn ngắn trọn ý cho kết quả tốt thì video dài cũng tốt.
- **Dựng ngay trong phiên Claude** theo skill (`multichannel-distribution` → skill dựng). Claude không đề xuất dựng ứng dụng hay công cụ riêng để tự động dựng video trừ khi David yêu cầu, vì chạy app tốn nhiều token hơn.
- **Mọi sản phẩm làm ra đều tải đủ lên Drive** (lời David: "khi quy trình đã làm ra sản phẩm gì thì đều tải lên drive đầy đủ hết"): làm xong thì chạy `ready-to-post.sh send <tên tập>` (bản dài, bản xem nhẹ, clip, ảnh thu nhỏ, bài đăng, chương, số liệu) và, khi tách buổi theo hướng, `ready-to-post.sh session <buổi>`; so khớp từng tệp rồi mới báo. Chỉ video gốc dung lượng quá lớn thì không tải, ghi vị trí lưu.
- **Lên Drive ngay, thay bản cũ, xoá bản gốc khi chốt**: làm ra kết quả là tải đủ lên Drive ngay (bản xem trước vẫn gửi trong Claude); sửa thì tải bản mới nhất lên và xoá bản cũ trên Drive. David chốt bản cuối thì Claude xoá bản gốc (video gốc và file trung gian) trên Drive và mọi thiết bị theo quy trình, không hỏi lại; dự án dựng (kịch bản, phụ đề, nhật ký) vẫn lên Drive trong thư mục tập `videos/<mã video gốc>/<ngày>-<tên>/`. Điều kiện xoá: tài nguyên đã phân đủ ba hướng và mọi hướng có ý đều đã có kết quả trên Drive, đã so khớp; nhật ký nội dung từng hướng đã ghi; mọi ý tưởng của video gốc đã ghi lại. Xoá trên Drive vào thùng rác (khôi phục được 30 ngày), báo đã xoá gì. Chưa chốt thì giữ bản gốc. Thiết bị Windows không truy vấn được trạng thái đồng bộ lên đám mây: chỉ xoá khi David đã xác nhận Drive đồng bộ xong. Khi làm lại cùng một tài nguyên thì bản mới nhất thay bản cũ: bỏ kết quả cũ của đúng tài nguyên đó sau khi bản mới đã lên Drive đủ, kiểm nguồn trước, không bỏ nhầm kết quả của buổi khác.
- **Mỗi video gốc một thư mục, giống hệt trên máy và trên Drive** (David xác nhận hai lần ngày 29/11/2026: "ok làm và sửa quy trình gom video theo gốc nhé"): mọi kết quả từ cùng một video gốc nằm chung trong `videos/<mã video gốc>/`.
  - Trên máy, thư mục này nằm ở `~/Movies/videos/`. Trên Drive, nó nằm ở `videos/`.
  - Mã video gốc là tên máy quay viết chữ thường kèm ngày quay, ví dụ `dji-0056-2511`. Không đọc được tên máy quay thì dùng tên tệp gốc viết gọn (bỏ dấu, chữ thường, gạch nối).
  - Trong thư mục có `source/` chứa video gốc, rồi mỗi lần dựng một thư mục con `<ngày dựng>-<tên lần dựng>/` (gọi là "tập"). Thư mục tập chứa dự án (kịch bản, phụ đề, nhật ký) ở `2-full-version/`, đoạn nổi bật ở `3-highlights/`, và bản dài, đoạn nổi bật, gói đăng để đăng ở `ready-to-post/`.
  - Video ghép từ nhiều video gốc thì đặt thư mục theo tên sản phẩm, ví dụ `videos/effect-library/`, và ghi danh sách video gốc trong tệp `sources.md`. Vlog nằm ở `videos/vlog/<tên>/`.
  - Trang Chờ đăng đọc bản cuối từ thư mục `ready-to-post/` của từng tập. Script lấy đường dẫn từ một nguồn duy nhất: `edit-video-by-style/scripts/storage-location.sh`. Cách gom dữ liệu kiểu cũ về cấu trúc này: [automation/videos/README.md](../../automation/videos/README.md).
- Video đã chốt (David nói "chốt" là lệnh dọn dẹp và xoá bản gốc theo dòng trên): bản cuối vào `<tập>/ready-to-post/` + `ready-to-post.sh send <tên tập>` (Drive cùng đường dẫn, giống hệt), dọn file tạm rồi đưa dự án lên Drive, xoá trên Mac theo khối 17 (`clean-episode.py --delete` → `save-to-drive.sh`, không hỏi lại; chỉ hỏi phần ⏸ đang làm chưa xong). Đăng xong: `ready-to-post.sh done <tên tập>`. Mac chỉ giữ việc đang làm và bản cuối chưa đăng: ghi nhớ `video-transfer-via-drive`.
