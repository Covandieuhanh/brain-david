---
description: "Nhật ký thay đổi skill dựng video theo phong cách: quyết định của David và lý do."
---

# Nhật ký thay đổi — edit-video-by-style (quyết định của người dùng và lý do)


## 06/12/2026: chuyển động đồ hoạ và intro viết lại theo số đo bảy hình mẫu

- Lời David: "riêng phần hiệu ứng và motion giảm tính thẩm mỹ so với trước rất nhiều … tôi cần mềm mại hơn ở khung bo góc và các chuyển động mượt mà theo đúng lời nói"; "tôi không thích mấy phong cách mà bố trí thiết kế làm mờ dần ảnh"; David duyệt kế hoạch sáu bước bằng câu "Duyệt và xác nhận".
- Lý do: hiệu ứng cũ học rời từng kênh, dùng mờ dần, nhoè, phát sáng và vòng nét đứt nên kém rõ ràng; chưa có số đo về nhịp hình hiện so với lời nói.
- Đã sửa: bộ luật mười điều ở đầu `asset-library/motion.js` (số đo ở `layout-design/reference-sources/motion-measurements-2026-12-06.md`); `asset-library/illustration.jsx` và `asset-library/diagram.jsx` viết lại nền đặc, mũi tên vẽ nét, không phát sáng, hình lớn hơn trong khung ngang; thẻ danh sách bước và thẻ trước sau trong `components/overlay.jsx` hiện từng dòng đúng lời, dòng chưa nói thì chưa chiếm chỗ; thẻ toàn cảnh trong khung ngang đặt giữa, rộng 60 %; intro `custom/intro-title.jsx` bỏ chớp sáng, vệt sáng, mờ nhoè, dùng thẻ tên nền đặc bo tròn và chữ trượt trong khe (`modules/06-opening/README.md` sửa theo).

## 06/12/2026: gói đăng kênh 4 phút có thêm mục Facebook cá nhân

- Lời David: "3. đúng rồi, nên bổ sung"; về ảnh xem trước: "video đăng lên facebook thì dù là ngang hay dọc thì ảnh thumbnail của nó vẫn là dọc vì khung cố định xem trước bên ngoài của reels luôn là khung dọc".
- Lý do: David đã xác nhận hai lần cùng ngày cho việc đăng lại video kênh 4 phút lên Facebook cá nhân, AI soạn gói, David tự đăng; quy trình kênh chưa có bước soạn phần chữ cho Facebook. Meta đăng mọi video Facebook dưới dạng Reels từ tháng 6/2025, nên ảnh xem trước luôn là khung dọc.
- Đã sửa: `references/four-minutes-daily-channel.md` bước gói đăng có mục "Facebook cá nhân" (lời bài, câu bình luận dẫn kênh, ảnh bìa dọc cùng phương án với thumbnail đề xuất), tiêu chí nghiệm thu có dòng kiểm mục này; `knowledge-base/career-strategy.md` sửa câu "bản dọc thì đăng dạng Reels" cho đúng.

## 05/12/2026: cột video dọc đặt được sang trái hoặc phải

- Lời David: "hình như bị luật giới hạn là chỉ được để video dọc ở giữa à? có thể đưa video dọc về 2 bên để có nhiều không gian làm motion và hiệu ứng hơn mà."
- Lý do: quy trình đã xác nhận không bắt cột ở giữa, nhưng mã ghi cố định toạ độ giữa ở `layout.js`, `column-background.py` và `check-face-coverage.py`.
- Đã sửa: khoá `column` trong `output.js` ('center', 'left', 'right') dùng chung cho cả ba; cột sát một bên thì có vùng liền `AREA`, `LEFT` và `RIGHT` thành hai nửa của vùng đó nên thành phần cũ vẫn chạy; `backdrop-sides.jsx` có cách bày riêng cho vùng liền; `side-clip.jsx` cho thẻ tư liệu chiếm cả vùng liền.

## 05/12/2026: hai bên cột video dọc luôn có hiệu ứng chạy theo lời

- Lời David: "đang còn rất nhiều khoảng trống làm giảm thẩm mỹ, trong khi mình có rất nhiều hiệu ứng và motion có thể triển khai được, nếu không ghép các đoạn video thì cho vào các khoảng trống vẫn rất là hợp lý."
- Lý do: kiểu nền phông mờ cũ chỉ hiện từ khoá khoảng 4,5 giây và ý đang nói khoảng 3,5 giây rồi tắt, nên hai bên trống phần lớn thời lượng.
- Đã sửa `backdrop-sides.jsx`: thẻ "Đang nói về" luôn hiện và đổi từ khoá bằng chuyển động trượt, có vạch tiến trình và dòng các ý; bên phải là danh sách ý tích dần (tối đa năm ý), nhường chỗ khi cảnh `sideClip` chạy; quầng màu nhấn trôi chậm trên nền.

## 05/12/2026: bỏ khung pillar bắt buộc khi đổi video dọc sang ngang; ghép chồng thì bo tròn góc
- David: "trích xuất hình ảnh hay video để ghép chồng lên nhau thì nên cho vào khung có bo tròn các góc thì trông sẽ thẩm mỹ hơn nhiều nhé"; "trước đây có luật dành cho việc chuyển từ video dọc sang ngang nhỉ, bỏ cái luật đó đi nhé. phối lại các hiệu ứng và motion thế nào cho đẹp là tuỳ ý vào claude làm nhé"; xác nhận hai lần ("Đổi quy trình", "Xác nhận").
- Quyết định: Claude tự phối bố cục, hiệu ứng và chuyển động theo nội dung, chọn trong kho đã duyệt, theo bộ nhận diện chung, không che mặt; hình hoặc video ghép chồng đặt trong khung bo tròn góc; video dọc ở cột giữa với chữ hai bên chỉ còn là một lựa chọn.
- Sửa: cột giữa có lề và bo góc (`layout.js`, `two-sides.jsx`, `column-background.py`, `check-face-coverage.py`); thêm nền mờ từ chính video (`backdrop-sides.jsx`, `SIDES.style: 'backdrop'`), thẻ video cạnh cột (`side-clip.jsx`, cảnh `sideClip`), video ngang phủ kín khung (`wide-clip.jsx`, cảnh `wideClip`); `export-final.py` tự dựng lại nền ngang khi lớp hai bên mới hơn; `lift-frame.py` tự bỏ qua bước nâng khung khi bản xuất là khung ngang (nâng khung làm lộ dải mờ ở đáy cột); luật ở `SKILL.md`, khối khung hình (khối 04), khối cảnh minh hoạ (khối 07), khối dựng và kiểm tra (khối 17), `layout-design/selection-guide.md`, `asset-library/shared-identity.md`.

## 05/12/2026: một màu nhấn duy nhất là màu cam của logo Claude
- David: "tôi muốn màu cam đất tươi hơn, giống với màu của logo claude nhé. lưu lại màu sắc để áp dụng cho video sau"; chọn "Mọi nơi"; xác nhận lần hai: "đồng ý, màu sắc cũng giống như mọi thứ mà tôi đang làm và trao đổi, luôn học từ các hình mẫu thành công mà áp dụng".
- Quyết định: màu nhấn `#D97757` (đo trên logo ngôi sao ở claude.com) dùng chung cho nền tối và nền sáng; màu nhấn đậm `#B85F42`; bỏ `#E79377`, `#C9694C`, `#B5604A`.
- Sửa: `asset-library/design-tokens.js` (ba biến thể), `asset-library/shared-identity.md`, `brand-guide/README.md` mục 3 và `brand-tokens.json`, chuẩn đóng gói thumbnail, mọi khuôn ảnh trong `automation/image-tools/`. Video đã giao trước ngày này giữ màu cũ.

## 03/12/2026: tiêu chí người trên ảnh bìa là giữ đúng người, không cố định cách làm
- David: "Cái lo của tôi nó chỉ là không khiến cho nhân vật bị biến thành nhân vật khác thôi. Còn nếu như AI có thể làm được việc này thì cứ thoải mái… có những video nó là góc nghiêng, hoặc là có những video do nó mờ mặt nhân vật quá nên khi AI vẽ lại thì nó thành nhân vật khác." Xác nhận hai lần: "Đổi theo hướng mới", "Xác nhận, ghi câu này".
- Quyết định: thay luật "người thật 100% từ khung gốc, mặt trùng từng điểm ảnh, ngưỡng 40 dB" bằng: giữ đúng người trong video; mặc định khung thật; AI được vẽ lại hoặc làm đẹp người khi mặt rõ và gần chính diện; mặt nghiêng hoặc mờ thì giữ khung thật; soát bằng cách đặt cạnh khung gốc xem có nhận ra ngay không, không ngưỡng đo cố định.
- Sửa: `packaging-standard.md` mục 5 và bảng kiểm, khối thumbnail (khối 14), khối phát hành (khối 15), bảng phân vai đội AI, quy trình tạo ảnh (mã C3) trong `process-tree.md`, ghi nhớ `rule-image-ai-desktop-app.md`, chú thích `thumbnail.sh`, `text-overlay/README.md`, mục lục.

## 03/12/2026: thumbnail và ảnh bìa giữ nguyên người thật; chữ ảnh bìa đánh vào nỗi đau hoặc nhu cầu
- Quyết định (David xác nhận hai lần): "Thumbnail video ngang và ảnh bìa video dọc giữ nguyên người thật 100% từ khung hình cắt ra từ chính video, không AI nào vẽ lại hay chỉnh khuôn mặt, dáng người, vì AI dễ biến nhân vật thành người khác. Cảnh nền, biểu tượng và các yếu tố khác được dùng AI vẽ thoải mái, rồi Claude ghép người thật (tách nền từ khung gốc) lên trên. Claude ghép hộp chữ và chữ bằng phông thật hỗ trợ tiếng Việt theo tiêu chuẩn đóng gói. Khi soát, khuôn mặt trên ảnh bìa phải trùng từng điểm ảnh với khung gốc." Câu này thay quy trình trước đây: ChatGPT vẽ thumbnail ngang và ảnh bìa dọc từ khung hình thật, `thumbnail.sh` là dự phòng.
- Lý do: trong các ảnh bìa ChatGPT vừa vẽ cho reel Facebook, rất nhiều ảnh vẽ lại làm nhân vật biến thành người khác.
- Làm rõ tiêu chí chữ (không đổi luật video đúng lời David): chữ trên ảnh bìa là phần đóng gói, phải đánh trúng nỗi đau hoặc nhu cầu của người xem để họ khao khát giải pháp và muốn bấm xem; không trích nguyên lời trong video làm chữ ảnh bìa, kể cả dòng dẫn nhỏ; chỉ phụ đề và màn chốt phải đúng nguyên văn; chữ ảnh bìa vẫn chỉ hứa điều video thật sự giải quyết. David: "chỉ có phụ đề thì mới cần đúng chính xác cái lời nói của tôi thôi... tiêu đề ở trên ảnh bìa thì khi người ta nhìn thì người ta phải có cái kích thích và có cái ham muốn vào đúng cái nỗi đau hoặc cái nhu cầu đấy".
- Sửa: `packaging-standard.md` (mục 2 chữ, mục 5 cách làm mới thay khung yêu cầu gửi ChatGPT, bảng kiểm thêm "Mặt thật" và "Chữ gây khao khát"), khối thumbnail (khối 14), khối phát hành (khối 15), mục lục các khối, chú thích `thumbnail.sh`, bảng phân vai đội AI, dòng quy trình tạo ảnh (mã C3) ở cây quy trình, mẫu ghép chữ `automation/image-tools/text-overlay/`, `AGENTS.md` luật video đúng lời David, bước phát hành của phiếu việc quy trình dựng video (mã B6), dựng podcast (mã B7) và cắt highlight (mã B8) đọc thêm `packaging-standard.md`.

## 03/12/2026: ba thumbnail ngang và ba ảnh bìa dọc
- Video xuất ngang có ba thumbnail ngang và ba ảnh bìa dọc; video xuất dọc có ba ảnh bìa dọc (trước đây: thumbnail ngang chỉ khi đăng YouTube, ảnh bìa dọc ít nhất hai và chỉ cho video dọc). Lý do: trên Facebook, video ngang hay dọc đều hiện ảnh bìa khung dọc, và luật ba hướng để chọn. `check-cover-image.py` kiểm theo luật mới (David xác nhận hai lần ngày 03/12/2026).
## 02/12/2026 — Tách khoảng cách dòng dẫn và dòng chính trên thumbnail và ảnh bìa
- David: "2 dòng trên dưới đang bị khá sát và dính vào nhau".
- Sửa: `thumbnail.jsx` tăng khoảng cách dưới dòng dẫn (dọc 18, ngang 12 điểm ảnh) và độ cao dòng chính lên 1,12 để dấu trên chữ in hoa không chạm dòng dẫn; thêm dòng kiểm "Khoảng cách hai dòng chữ" ở `packaging-standard.md` và luật trong khối thumbnail.

## 02/12/2026 — Ảnh bìa dọc cho mọi video xuất dọc
- David: "các video bây giờ làm ra để đăng lên facebook reels thì cũng toàn được hiển thị ảnh bìa khung dọc thôi nên cần bổ sung làm ảnh bìa cho các video khung dọc để đăng lên". Xác nhận hai lần: "Đồng ý đổi", "Xác nhận, làm đi".
- Quyết định: mọi video xuất dọc (bản dài dọc, từng clip highlight dọc, podcast dọc) có ít nhất hai ảnh bìa dọc 1080×1920 khác ý tưởng, là tệp riêng `publishing/cover-vertical-N.jpg` kèm bản @160; không ghép vào đầu video; chữ và mặt nằm trong vùng an toàn của Reels (tránh khoảng 15 phần trăm phía trên và khoảng 25 phần trăm phía dưới); vẫn ghi giây của khung nên chọn làm bìa. Thay luật cũ "video dọc không làm thumbnail, chỉ ghi mốc khung bìa".
- Sửa: `shared-rules.md` mục 7, khối thumbnail (khối 14), khối phát hành (khối 15), `packaging-standard.md` (khung yêu cầu ChatGPT cho ảnh bìa dọc, dòng kiểm vùng an toàn), khối đăng bài (khối 19), `scripts/thumbnail.sh` (`THUMBNAIL_FRAME=vertical`), `assets/thumbnail-template/` (khung `cover-vertical`, bìa podcast dọc), thêm `scripts/check-cover-image.py` vào bước phát hành của phiếu việc quy trình dựng video (mã B6) và quy trình dựng podcast (mã B7). Làm thử đạt trên video dọc "AI livestream demo".

## 01/12/2026 — Nhịp hiện chữ và hình theo lời (mọi video)
- David: "nói một lúc rồi thì motion mới xuất hiện. về logic thì motion phải xuất hiện ngay hoặc thậm chí trước khi nói 1 giây để người xem dễ hiểu, còn sau khi nói xong rồi thì vẫn có thể để lại 1-2 giây … luôn quan trọng nhất mục tiêu là người xem dễ hiểu". Xác nhận hai lần: đổi cho mọi video, và đồng ý câu quy trình.
- Quyết định: chữ và hình hiện ngay khi người nói bắt đầu câu chứa ý đó, được sớm hơn lời tới 1 giây (mặc định 0,4 giây), không hiện sau khi đã nói được một lúc; nói xong, chữ và hình ở lại thêm 1–2 giây (mặc định 1,5 giây) nếu không đè lên nội dung khác hoặc cảnh kế tiếp.
- Sửa: `scripts/match-text-to-speech.py` (chặn chữ trễ hơn lời quá 0,2 giây hoặc sớm hơn lời quá 1 giây, `--fix` dời về trước lời 0,4 giây, chữ phụ có câu nguồn riêng `subtextSourceSpeech`); `scripts/review-scenes.mjs` (mốc `speechMarks` nhận khoảng sớm 1 giây, trễ 0,2 giây); `brand-profiles/shared.json` (`hold_after_seconds` 1,5); `custom/sang-huynh-sample.jsx` (PersonCards có mốc riêng `subtextAt` cho dòng phụ); thêm `scripts/captions-to-word-timestamps.py` vì mốc chữ của bản chép lời gốc lệch khoảng 5 giây so với tiếng trong video này, phụ đề đã khớp tiếng mới là nguồn mốc đúng.

## 01/12/2026 — Góp ý video "Bóc tách vấn đề kinh doanh theo ba phần": mở đầu, intro, thẻ hiện đúng lúc, đa dạng kiểu
- David: "bạn lấy luôn phần bắt đầu video của tôi chứ không phải là ý đắt giá nhất"; "phần intro cần cho toàn bộ chữ nhỏ lại và 1 dòng thôi … cần thêm các hiệu ứng đặc sắc"; "nếu chưa cần đến thì đừng hiển thị trước … khung nền hiển thị trước bị thừa"; "phần motion bằng sơ đồ tôi thấy cũng chưa hợp lý"; "trong kho thẩm mỹ còn rất nhiều kiểu mà sao toàn bộ video tôi thấy chỉ sử dụng 1-2 kiểu thôi". Về vị trí chữ intro: "hiển thị chữ ở chỗ nào cũng được nhưng phải phù hợp để không bị che mặt"; xác nhận hai lần câu quy trình intro.
- Quyết định:
  - Mở đầu đại diện là ý đắt giá nhất có cả vế nỗi đau và vế giải pháp, không mặc định là câu đầu video.
  - Intro: chữ TRAINER • DAVID CƯỜNG một dòng, cao khoảng 5,5 % chiều cao khung, tự đặt vào vùng trống lớn nhất quanh mặt; hiệu ứng dải đen điện ảnh, chớp sáng, vệt sáng ấm, chữ giãn rồi khít lại. Kênh Jessie Luong (xem ba video ngày 01/12/2026) không đặt chữ trên intro, nên cỡ chữ theo yêu cầu của David.
  - Thẻ không hiện khung trước nội dung: thẻ vào cùng dòng đầu tiên, dòng chưa nói chưa chiếm chỗ, thẻ lớn dần theo dòng.
  - Soát bản cuối lượt này tìm thêm hai lỗi và sửa trong mẫu chung: thẻ chào hai tầng (GreetingCard) đặt bên trái bị dấu góc DAVID che dòng "Thứ nhất", nay thẻ trên cùng nằm dưới dấu góc; câu chốt (StitchLine) rớt một chữ "TÔI" xuống dòng riêng, nay chữ tự cân dòng.
  - Ý đổi trạng thái dùng hình từ thành đặt cạnh ô người (`layout person-box` chứa `diagram from-to`) thay cho sơ đồ hội tụ.
  - Một video dùng nhiều kiểu trong kho; kiểu đã dùng ở mở đầu không lặp lại trong nội dung chính khi có kiểu khác hợp ý.
- Sửa: `custom/intro-title.jsx` (tự đọc `faces.js`, chọn chỗ tránh mặt); `components/layout.jsx` (SideCard và PlainCard không hiện khung trước dòng đầu); `custom/sang-huynh-sample.jsx` (GreetingCard, DarkColumn chỉ hiện phần đã nói, DarkColumn cao vừa nội dung; PersonCards thêm thuộc tính `stepLabel`); khối phần mở đầu (khối 06) dòng chữ intro.

## 01/12/2026 — Bỏ mọi thẻ cuối
- David: "bỏ cái màn hình cuối cùng đi nhé, ghi "bóc tách vấn đề" ý"; xác nhận lần hai: "bỏ hết nhé. các loại video bây giờ đều chung 1 quy trình rồi mà".
- Quyết định: không video nào có thẻ cuối, gồm thẻ nhận diện (chủ đề kèm DAVID) và thẻ dẫn bản đầy đủ của highlight; video kết ở màn chốt nguyên văn; lời dẫn về bản đầy đủ chỉ ở mô tả và bình luận ghim. Màn kết YouTube 15–20 giây vẫn giữ vì David chưa yêu cầu bỏ.
- Sửa: `end-screen.js` chỉ bật lớp kết khi có màn kết YouTube; `end-screen.jsx` chỉ còn màn kết YouTube; `apply-highlights.py` thôi ghi thẻ cuối; luật ở khối kết (khối 08), bộ nhận diện chung, `shared-rules.md`, `cut-highlights`, `edit-podcast`, ghi nhớ bộ nhận diện chung.

## 01/12/2026 — Chữ nằm giữa ô chứa nó
- David: "cái trong cái ô motion đó, chữ tài chính chưa căn giữa ô đó, chứ không phải căn giữa màn hình".
- Lý do: hàng thẻ tối (bản vẽ CardRow) đặt chữ sát đáy ô để nhường chỗ cho ảnh; thẻ không có ảnh thì phần trên trống, chữ trông lệch.
- Sửa: bản vẽ CardRow căn chữ giữa ô khi thẻ không có ảnh; `shared-rules.md` mục 0 thêm ý chữ nằm giữa ô chứa nó khi tự nhìn ảnh thử.

## 01/12/2026 — Hiện logo khi người nói nhắc đúng tên tổ chức hay công cụ
- David: "nói đến hds chả hạn thì có thể đưa logo của hds lên cho khán giả hiểu, nói đến github thì đưa logo github lên"; xác nhận hai lần: "Đổi, có giới hạn", "Xác nhận".
- Lý do: các kênh hình mẫu hiện logo công cụ đúng lúc nhắc tên, người xem nhận ra ngay mà không cần đọc chữ; giới hạn để tránh hiểu nhầm là có hợp tác hay được bảo trợ.
- Câu mới: `shared-rules.md` mục 4 ý "Logo khi nhắc tên"; khối 07 bỏ cấm dùng logo khi thiếu ảnh; `asset-library/shared-identity.md` chỉ cấm logo nền tảng ở thẻ cuối, dấu góc và lời kêu gọi.

## 01/12/2026 — Mẫu là điểm tựa, thẩm mỹ chỉnh theo mắt người xem
- David: "thẩm mỹ cho người xem cần cân đối và phù hợp chứ đừng máy móc cố định theo mẫu quá nhé".
- Lý do: khung thẻ cạnh người bám đúng công thức vùng của khuôn nên lệch tâm so với ô người, chữ phụ mảnh theo cỡ cố định; cần bước tự nhìn và chỉnh sau khi phối.
- Câu mới ở `shared-rules.md` mục 0, ý "Dùng kho hình mẫu linh hoạt": số đo của mẫu chỉ là gợi ý; nhìn ảnh thử rồi chỉnh cân đối (cùng tâm hoặc cùng mép, thứ bậc chữ, khoảng trống cân, ngắt dòng theo cụm nghĩa).

## 01/12/2026 — Ô người thu nhỏ căn giữa khung, dòng chữ thẻ đậm hơn
- David: "nếu có thu nhỏ màn hình lại thì cũng nên cho cân giữa màn hình, tôi thấy nó hơi thấp … font chữ … phải là in đậm hay gì đó, tự cân đối xem".
- Lý do: ô người khung ngang được căn giữa vùng từ dưới dấu góc kênh tới mép an toàn dưới, nên tâm ô thấp hơn tâm khung; dòng thường trên thẻ đậm 500, nhỏ 0,62 lần cỡ gốc nên mảnh, lệch với hình mẫu Sang Huỳnh (chữ đậm, một từ khoá chính rất to).
- David góp ý tiếp: "đã căn giữa màn hình thì cùng căn giữa hết chứ, cái khung motion với chữ bị lệch xuống so với khung màn hình thu nhỏ".
- Sửa ở khuôn `layout.jsx`: ô người khung ngang căn giữa khung theo chiều dọc, kẹp trong vùng an toàn; vùng thẻ chữ cùng tâm dọc với ô người để hai khối thẳng hàng; dòng thường trên thẻ đậm 700, cỡ 0,7; mỗi thẻ nên có một dòng từ khoá chính (`to: true`) để có thứ bậc chữ như mẫu.

## 01/12/2026 — Mở đầu đại diện luôn là một ý trọn, số giây chỉ là mức tham khảo
- David (xác nhận hai lần): "ý đắt nhất thì cũng phải trọn vẹn nữa … hay là do quy định video thời lượng ngắn quá nên phần mở đầu cũng bị quy định số giây?"
- Lý do: luật cũ 5–10 giây cho video 1–3 phút khiến video HDBank chỉ lấy nửa câu "vừa đam mê… vừa đang làm", mất vế "tập đoàn lớn" nên câu mất lý lẽ.
- Câu quy trình mới ở khối 06: mở đầu đại diện luôn là một ý trọn, có cả vế bối cảnh và vế kết luận; độ dài tham khảo dưới 5 giây, tối đa khoảng 15 giây, tối đa khoảng 30 giây theo độ dài video; ý trọn dài hơn thì chọn ý trọn khác ngắn hơn; câu đắt vốn ở đầu video gốc thì dùng luôn, không lặp ngay sau intro.

## 01/12/2026 — Chữ trên intro riêng chỉ có tên TRAINER DAVID CƯỜNG
- David (xác nhận hai lần): "chữ của intro chỉ cần là Trainer David Cường thôi nhé, viết thêm mấy chữ khác như vừa đi làm không thấy hợp lý chút nào trong intro cả".
- Câu quy trình mới ở khối 06: intro riêng 3–6 giây gồm ba đến năm cảnh đắt nhất của chính video; chữ trên intro chỉ có "TRAINER DAVID CƯỜNG", không thêm câu nào khác. Câu đắt chỉ nằm ở đoạn mở đầu đại diện và phụ đề.
- Mã: `IntroTitle` mặc định `title` "TRAINER" rơi vào, `big` "DAVID CƯỜNG" đập to, `eyebrow` trống.

## 30/11/2026 — Khung ba đoạn cho mọi video: mở đầu đại diện, intro riêng, nội dung chính; nhạc nền xoay vòng
- David (xác nhận hai lần): "dù là video nào thì … mở đầu phải là những gì đắt giá và ấn tượng nhất của cả video đó … và tôi cũng muốn các video đều có intro cho chính video đó"; intro "chữ thì có thể hiện thị TRAINER DAVID CƯỜNG"; lần hai "Xác nhận (Recommended)".
- Câu quy trình mới ở khối 06: mọi video theo khung ba đoạn (mở đầu đại diện cùng tông, nguyên văn, chiếu lặp, 2–4 / 5–10 / 15–30 giây theo độ dài video → intro riêng 3–6 giây từ ba đến năm cảnh đẹp nhất của chính video, chữ chỉ có TRAINER DAVID CƯỜNG → nội dung chính); clip dưới 1 phút chỉ có mở đầu đại diện; intro thương hiệu chung DAVID TRẦN không còn chèn vào video.
- Thay luật cũ "không có thẻ tiêu đề mở đầu trừ khi David yêu cầu" ở edit-video-by-style, edit-podcast, cut-highlights; quy trình dựng đoạn mở đầu thương hiệu (mã B14) chỉ còn dùng cho intro đứng riêng.
- Mã: `export-final.py` đọc `project.intro = {a, b}` và tăng nhạc khoảng 10 dB trong cửa sổ intro; chọn bài theo tuyến bằng xoay vòng cố định theo hai cấp thư mục cuối của dự án thay cho luôn lấy bài đầu (David: "trước giờ tôi thấy toàn dùng có mỗi một loại nhạc nền").
- Kho nhạc thêm 14 bài Kevin MacLeod (incompetech.com, CC BY 4.0, David cho phép tải 30/11/2026), ghi nguồn bắt buộc trong mô tả video.
- Mẫu thử: video HDBank "Tập đoàn lớn tập trung vào AI" (mở đầu đại diện 8,5 giây câu "vừa đam mê mà lại vừa đang làm", intro 4,8 giây bốn cảnh sân khấu).

## 30/11/2026 — Một bộ nhận diện cho cả kho hiệu ứng, lấy từ hình mẫu Sang Huỳnh; xoá bộ nhận diện và hiệu ứng thừa
- David (xác nhận hai lần): "duyệt, quy chuẩn phối lại hết theo bộ nhận diện của sang huỳnh, rồi xoá những bộ nhận diện, thẩm mỹ, hiệu ứng, motion thừa đi". Câu quy trình mới: mọi hiệu ứng trong kho dùng chung một bộ nhận diện lấy từ hình mẫu Sang Huỳnh (màu, font, nét, bo góc, bóng, nền); học từ hình mẫu khác chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp, viết lại một lần ở kho, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng; khi dựng, AI chỉ chọn trong kho đã duyệt, không đổi thẩm mỹ từng cảnh.
- Gốc vấn đề: luật giữ trọn thẩm mỹ của từng mẫu (28/11/2026) làm mỗi video chỉ dùng được hiệu ứng của một hai kênh, vì ghép nhiều kênh thì vỡ thẩm mỹ; nhiều hiệu ứng còn bị chặn vì chưa đo màu của mẫu.
- Thay đổi ở mã: `asset-library/design-tokens.js` chỉ còn ba biến thể `channel` (bộ tối: nền #111111, thẻ #30302D, chữ kem #F4F2EE, nhấn đỏ cá hồi #E79377), `sang-huynh-light` (bộ sáng kem: nền #ECE9E5, thẻ trắng, chữ #1C1B1A, nhấn đất nung #B5604A, nền giấy chấm), `sang-huynh-card` (thẻ sáng); xoá các bảng `ali-phan`, `ali-giay`, `joseph-giay`, `joseph-mo`, `doac`, `sang-huynh-dark` và khoá font phụ `NHAN`. Font cố định Barlow Condensed và Be Vietnam Pro. Từ nhấn đổi từ chữ Playfair nghiêng sang chữ `HEAD` đậm 800 màu nhấn gạch chân; xoá `emphasis-fonts.css` và thư mục font Playfair. Thành phần cố định (phụ đề, dấu góc, màn chốt) theo bộ tối qua token; intro và thumbnail giữ nguyên.
- Xoá hiệu ứng thừa: mã cảnh tự vẽ `NhanTram` (`soft-emphasis.jsx`) và `MauMach` (`thread-sample.jsx`); các kiểu tự chế của `StitchLine` (chỉ còn thẻ tên `nameTag` và câu then chốt `quote`). Các loại tự chế mà `edit-podcast` dùng chung khung (`hook`, `kinetic`, `listItem`…) còn mã, nằm trong `layout-design/archived-effects.json` và bị chặn cho video mới.
- `check-effects-have-models.py` bỏ danh sách "chưa đo màu"; chỉ chặn hiệu ứng tự chế không có mẫu và `theme` ngoài ba biến thể. `diagram`, `illus`, `card`, `layout right-or-wrong` dùng được.
- Thay đổi ở luật: `asset-library/shared-identity.md` mục 0 là nguồn duy nhất của câu luật và số đo bộ nhận diện; `layout-design/` (README, selection-guide, layout, viewer-needs, effect-library-from-source-videos, các phiếu trong reference-sources), `analyze-reference-video/SKILL.md`, `references/analyze-style.md`, khối 03, 04, 05, 07, 10, 17, `shared-rules.md`, `skills/working-standards.md` ý 7, ghi nhớ `video-aesthetics-keep-identity-only`, `video-effect-library-single-channel`, `fit-before-learning-and-doing` viết lại theo luật mới.

## 30/11/2026 — Chọn cụm nhấn trên phụ đề là bước bắt buộc, mỗi cụm gắn một hiệu ứng nhấn
- David (duyệt): "phụ đề không nhận diện thêm được các điểm cần chú ý hay tập trung để thêm các motion nhấn mạnh trong video".
- Gốc vấn đề: chọn cụm nhấn trước đây là bước tuỳ chọn và không công cụ nào kiểm, nên phụ đề chạy đều, không có điểm để gắn hiệu ứng nhấn.
- Thay đổi: `modules/03-captions/README.md` ghi chọn cụm nhấn là bước bắt buộc (khoảng 2 đến 4 cụm mỗi phút lời, cụm then chốt gắn với cảnh qua `captionFocus`); `scripts/review-scenes.mjs` báo lỗi chặn ở chế độ chính thức khi phụ đề có ít hơn 2 cụm nhấn mỗi phút lời.
- Sửa kèm: khuôn `layout.jsx` bố cục ô tròn: cảnh có cờ giữ phụ đề (`keepCaptions`) ở khung dọc thì ô tròn dời lên trên vùng phụ đề và lệch trái, vì ô tròn đặt cố định ở 72% chiều cao trùng đúng chỗ phụ đề nên phụ đề đè mặt.

## 30/11/2026 — Hình chèn nằm trong khung bo tròn bốn góc; góp ý của David đứng trên giao diện gốc của hình mẫu
- David (xác nhận hai lần): "nếu có lấy hình hoặc đoạn video để chèn lên video gốc thì nên cho vào khung có bo 4 góc nhé, tôi thích phong cách mềm mại hơn"; "đổi cho mọi video nhé … yêu cầu của tôi luôn cao hơn quy trình".
- Lý do: David học từ hình mẫu thành công rồi cải tiến theo góc nhìn và tư duy gốc của David, nên góp ý sau khi học là bản cải tiến của chính phần đã học.
- Thay đổi: `skills/working-standards.md` mục 0 thêm ý 7 (góp ý của David đứng trên giao diện gốc của hình mẫu); `layout-design/layout.md` thêm mục "Khung bo tròn cho hình chèn"; `selection-guide.md` trỏ tới hai luật này; khuôn `layout.jsx` cho bố cục trên dưới và bố cục ô tròn vẽ hình chèn trong khung bo tròn cách mép, bỏ dải đen giữa hai khung.
- Sửa kèm: `scripts/lift-frame.py` coi mốc trong tệp ghi đè khung (`framing-override.json`) là điểm đổi cảnh, vì máy quay lia chậm sang màn hình demo không tạo điểm cắt cảnh nên bộ dò bỏ sót.

## 30/11/2026 — Học 12 kênh video dọc giải thích để chọn hiệu ứng theo nội dung
- David: "mục tiêu của tôi luôn là làm sao để người xem dễ hiểu ý nhất, số liệu, hình ảnh, minh chứng hay motion đều chỉ là 1 trong số các lựa chọn phù hợp với chính nội dung đang nói đến".
- Lý do: video dọc lặp một kiểu hiệu ứng vì luật 28/11 lưu trữ hiệu ứng không có hình mẫu thật.
- Thay đổi: phiếu học `layout-design/reference-sources/vertical-models-2026-11-30.md` (16 cách có dấu hiệu nội dung); `selection-guide.md` bước 4a và bảng bước 4c thêm tín hiệu chọn; `diagram`, `illus`, `card` chuyển từ lưu trữ sang "chưa đo mẫu" (có mẫu, chờ viết lại mã theo số đo); `check-effects-have-models.py` kiểm cả loại cảnh chưa đo mẫu và nội dung lồng.

## 30/11/2026 — Một quy trình, một khuôn dựng cho mọi video
- David duyệt: mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất có đủ kho hiệu ứng; các video chỉ khác nhau ở tham số (khung, thời lượng, số đoạn ghép, có hình người nói hay chỉ có tiếng).
- Lý do: hai khuôn song song làm hiệu ứng mới học được chỉ vào bản dài, clip nổi bật và vlog vẫn dùng hiệu ứng cũ.
- Thay đổi: lệnh chung `create-video.sh` (nhận một tệp hoặc danh sách đoạn `.tsv` có cột tắt tiếng và tốc độ); hồ sơ tham số theo lớp (`talking-video+highlights`, `talking-video+vlog-montage`); khuôn ghép cũ chuyển vào `archive/` chỉ để dựng lại dự án cũ.
- David: "chèn motion với hiệu ứng vào giữa hình cả video không ổn lắm" và "tôi cần giá trị của AI là để đưa hiệu ứng và motion phù hợp vào nội dung": mỗi ý chọn kiểu hiệu ứng theo nghĩa của ý, không lặp một thẻ giữa hình suốt clip.

## 29/11/2026 — Dùng cụm nhấn cam để đặt chuyển động
- David xác nhận phụ đề đã chọn được trọng tâm. Nối từng cụm nhấn với cảnh đúng mốc và so tác dụng trên bản cuối.

## 29/11/2026 — So giao diện mẫu khi duyệt cảnh
- Ca DJI 0056: đúng tên mẫu DOAC nhưng hộp đặt lệch và chữ ép xuống dòng. Bổ sung đối chiếu trực tiếp bố cục mẫu và chặn xuống dòng thủ công.

## 29/11/2026 — Duyệt chuyển động theo nội dung
- Bổ sung bản đồ ý và biên bản phát MP4 liền mạch ở phiếu B6 sau phản hồi về tập DJI 0056.

## 29/11/2026: phiếu việc, mọi AI đi cùng một quy trình (lá A10)

- David: "dù là ai nào sử dụng bộ não thì mục tiêu cũng phải là chạy được theo toàn bộ quy trình giống nhau". Nguyên nhân gốc (nhật ký phiên Codex 27–28/11, tập DJI 0057): luật chỉ là chữ, AI đọc từng mẩu skill, tự viết script thay lệnh xuất và lệnh chuẩn âm, sửa trên bản dựng cũ thay vì làm từ gốc; công cụ chặn chỉ có `review-scenes.mjs` và chỉ chạy khi render cả video.
- Phiếu việc `automation/work-ticket/` (lá B6, B7, B8, GHEP, B1, GOC): lệnh tạo dự án tự mở phiếu; mỗi bước có bằng chứng, lệnh kiểm, bước cần mắt xem; đổi bằng chứng thì bước đó và bước sau hết hiệu lực; cổng giao trong `ready-to-post.sh send`.
- Xuất chính thức: `export-final.py` chạy `review-scenes.mjs --official` (thiếu chẩn đoán, lập luận là lỗi chặn), ghi ra file tạm, giải mã trọn rồi mới thay bản cuối, ghi dấu xuất `checks/export-stamp.json` (cả `export-show.mjs`, `teaser.py`). Soát bản cuối trên chính file MP4: `check-final.py`. Kiểm chiều hiển thị nguồn: `check-source.py`.
- Nâng khung (góp ý của Codex, đã đối chiếu mã): bỏ nhánh "phóng" (công thức cho hệ số nhỏ hơn 1, phóng với gốc ở mép trên đẩy mặt xuống); kế hoạch khung theo cảnh thay cửa sổ 4 giây, đổi mức ngay tại điểm đổi cảnh; mặt nhỏ (màn hình điện thoại, hậu cảnh) không là chủ thể; hai người giữ cả hai; ghi đè đoạn demo; vân tay nội dung thay giờ sửa file; ảnh soát khung; bài kiểm `tests/test_lift_frame.py`.
- Soát độc lập (tác tử khác) tìm 15 lỗi, đã sửa: thời lượng bản cuối so với nền (không chặn oan thẻ cuối, bìa); bằng chứng không bị bước sau ghi lại (B6, B7); mẫu `**` đệ quy; cổng giao xét lại phiếu hiện tại (sửa sau khi đạt mà không làm lại thì chặn), bản xem nhẹ theo bản dài, kiểm cả file ẩn và mọi đuôi video, nhánh `xong` kiểm file mới; teaser chỉ giữ dấu xuất khi ghép từ đúng bản có dấu; làm sạch lại thì bỏ bản trước nâng khung cũ; không đổi lá khi không có lý do; `SKIP_SCENE_REVIEW` xuất được nhưng không giao được.
- Đường dẫn trong skill tính từ repo (`$SKILL/../edit-video-by-style`), không dùng `~/.claude/skills` (David: "bất kì ai nào sử dụng ... cũng cần đạt được kết quả như đang dùng claude"); `check-ai-independence.py` chặn khi đẩy GitHub.
- Khuôn Remotion tìm skill ở mọi nơi cài (`~/.claude/skills`, `~/.codex/skills`, `~/.agents/skills`, repo), không ghi cố định đường dẫn của một AI.

## 28/11/2026 (khuya): chỉ giữ hiệu ứng có mẫu, dùng đúng như mẫu

- MagentX đo từ reel thành công (David: "phân tích hình mẫu thành công thôi chứ không phải cái gì cũng học"): `top-bottom` (272 nghìn lượt) và `circle-box` (964 nghìn lượt) viết lại đúng mẫu — khung góc vuông không viền, nhãn viên thuốc xanh ngọc / trắng, ô tròn không viền ở y 0,72. `question` học từ reel không thành công nên chuyển lưu trữ. `right-or-wrong` đã đo, mã chưa viết lại; công cụ chặn coi "chưa đo mẫu" là lỗi. Quy trình học mẫu thêm điều 3: chỉ học nhóm dẫn đầu, và học khác dùng — học xong không tự đưa vào video (David: "tôi bảo học thôi chứ chưa bảo dùng ngay"); bản xem giữ nguyên 43 cảnh.
- David: "đã học từ hình mẫu thì mọi thứ chuẩn đúng theo hình mẫu ở cả hiệu ứng và cả motion graphics … giá trị của bạn nằm ở phân tích … đừng sáng tạo và thêm linh tinh nữa"; chọn "Chỉ giữ hiệu ứng có mẫu". Luật: `asset-library/shared-identity.md` mục 0 điều 3–4.
- Hiệu ứng tự chế chuyển sang lưu trữ: `layout-design/archived-effects.json` (illus, diagram, card, action, nhan, kinetic, các kiểu cũ khung dọc, NhanTram, MauMach, DuongMay trừ thẻ tên và câu đắt). Mã giữ để video cũ dựng lại được.
- Công cụ chặn mới `scripts/check-effects-have-models.py <scenes.js>`: báo 0 mới được xuất. Bảng chọn nhanh theo dạng nội dung ở `selection-guide.md` bước 0.
- Thẻ cạnh mặt về đúng mẫu Sang Huỳnh (đo 0:21–0:30): từ khoá chính chữ đen có vạch chân màu nhấn, không tô màu nhấn. Khung dọc: thẻ đặt ở chỗ trống cạnh mặt — mặt thấp tới dải thẻ thì lên khoảng trống giữa dấu góc và đỉnh đầu (bản xem: thẻ che cằm).
- Bỏ các chỗ tự thêm trong ngày: mượn giao diện cho cảnh tự chế (bảng `THEME_OF` chỉ còn loại có mẫu); thẻ lật, kể cả lưới 2 cột tự thêm, nằm trong phần lưu trữ. MagentX (trên dưới, ô tròn, thẻ câu hỏi, đừng / hãy) chưa đo giao diện: chờ đường dẫn reel.

## 28/11/2026 (tối): màu không phải nhận diện, lấy chính xác thẩm mỹ từ mẫu

- David: "nhận diện của kênh không nhất thiết phải là màu cam với nền đen hay nền trắng đâu nhé. dùng bất kì màu sắc nào cũng được" và "học được mẫu nào thì có thể lấy chính xác từ mẫu đấy để thẩm mỹ đẹp nhất, không cần học để phối lại vì tôi thấy phối lại gặp rất nhiều lỗi". Luật ở `asset-library/shared-identity.md` mục 0.
- Giao diện mẫu trả về màu nhấn gốc: Sang Huỳnh #B5604A / #E79377. Thêm giao diện đo từ khung gốc: `ali-giay` (mục lục, tiến trình), `ali-phan` (hình cạnh người), `joseph-giay` (phông hạt), `joseph-mo` (phông người mờ). Số đo: `layout-design/reference-sources/ali-joseph-2026-11-10.md` mục "Giao diện đo".
- Giao diện đổi được cả font: `HEAD` / `BODY` là liên kết sống, `applyTheme` gọi `setFonts`. Thêm Playfair Display 700 đứng (chữ có chân đậm của Ali).
- Cảnh tự vẽ và cảnh chưa đo mẫu (thẻ đánh số, chữ nhấn, ô tròn, trên dưới, thẻ câu hỏi, thẻ ý) mượn giao diện mẫu gần nhất qua `THEME_OF`; quầng sáng cam viết cứng trong thành phần hiệu ứng đổi sang `C.accentRgb`.
- Thẻ lật: tít một dòng vừa tấm, từ 4 ý xếp lưới 2 cột. Hình cạnh người: chuỗi ngắn không bị thu nhỏ, mảng tối mềm hình bầu dục.
- `combine-effect-library-segments.py --ve-doan <scenes.js>`: ghi ngược cảnh sửa tay về `segments.json`.
- Giao diện `doac` (thẻ tên chữ trắng không nền, dòng khách vàng; câu đắt hộp trắng chữ đen) đo từ short The Diary Of A CEO.
- Màu từ nhấn `*từ*` tính lúc vẽ (`emphasisStyle()` trong `library/word-reveal.jsx`), trước đây luôn là cam do tính lúc nạp mã.
- Bỏ mảng tối giả dưới hình cạnh người (David: "motion màu xanh … hiển thị trên vết loang màu đen khá xấu"): `beside-person` chỉ dùng khi chỗ trống cạnh người vốn đã tối; nền sáng thì dùng `person-box`.

## 28/11/2026: hiệu ứng sinh ra từ nội dung, chữ hiện đúng lúc nói
- David: *"quan trọng nhất là … nhận diện được là nội dung này thì nên dùng hiệu ứng nào cho hợp lý … quan trọng nhất là tính áp dụng phù hợp"*
  (bản xem kho hiệu ứng đầu tiên đặt tám hiệu ứng lên cùng một đoạn lời).
- Luật: `layout-design/selection-guide.md` ("Hiệu ứng sinh ra từ ý, thước đo là độ hợp"), lá B15 bước 4. Thước đo là độ hợp, không phải số
  lần dùng một đoạn; `combine-effect-library-segments.py` chỉ cảnh báo đoạn dùng chung.
- Đo thấy chữ hiện sớm hơn lời 1–5 giây ở gần mọi cảnh (mốc theo đầu câu; bản chép lời cả video ghép trôi khoảng 1,3 giây; bản chép lời
  nguồn đã làm sạch lệch 1 giây). Thêm `scripts/match-text-to-speech.py` (dò và dời mốc về lúc nói, đọc cả `scenes.js` viết tay, giữ chú thích) và
  `combine-effect-library-segments.py --transcribe --canh-js` (chép lời từng đoạn, ghi cảnh, khớp lời, ghi ngược về `segments.json`).
- David (cùng ngày): hiệu ứng giữ nguyên mẫu nền sáng thì chuẩn, hiệu ứng phối lại đen cam thì lỗi thẩm mỹ và che mặt; chọn "giữ nguyên mẫu".
  Luật viết lại ở `asset-library/shared-identity.md` mục 0 (nhận diện kênh nằm ở thành phần cố định; hiệu ứng học từ mẫu giữ thẩm mỹ của mẫu).
  Mã: `design-tokens.js` `THEMES` (`channel`, `sang-huynh-light`, `sang-huynh-dark`, màu đo từ khung hình gốc) + `THEME_OF`; `theme.js`
  `applyTheme` (source.jsx gọi cho từng cảnh); 47 màu viết cứng trong `diagram`, `illustration`, `layout`, `stitch-line` thành biến; nền giấy ở
  `full-screen.jsx`; `RONG_KIEU` cho bề ngang thật từng kiểu sơ đồ. Công cụ mới `scripts/check-face-coverage.py`.
- Che mặt người ngồi nghiêng: `face-recognition.swift` thêm dò dáng người (Vision, nửa thân trên) và ước vùng đầu (`"u": 1`) khi
  không dò được mặt; `emphasis-position.py` đếm số người riêng từng cảnh (video ghép nhiều nguồn trước đó gộp mất người thứ hai). Bản dò mặt
  ngoài Mac (`face-recognition.py`) chưa có bước dò dáng người.
- Sửa khung: `layout.jsx` `vungNoi()` (sơ đồ, minh hoạ trong ô người và cạnh người khung ngang không còn tràn mép phải);
  `stitch-line.jsx` `fitFontSize()` (chữ thẻ lật, gạch thay, câu đắt xuống dòng thay vì teo nhỏ).

## 22/11/2026 (khuya, sau): điểm duyệt rõ ở từng lá, chế độ tự chạy, không lệch quy trình
- David: *"Phần nào đến bước duyệt thì vẫn phải chờ duyệt … tự động làm video cho đến khi ra kết quả luôn và bỏ qua các bước duyệt thì mới
  bỏ qua thôi, chứ còn không có trường hợp nào mà chạy lệch quy trình cả"*.
- `process-tree.md` mục 1: Đ1 / Đ2 / Đ3, chế độ tự chạy, không lệch; cột "Điểm duyệt" cho 22 lá; công cụ kiểm tra chặn lá thiếu điểm duyệt.
- Skill này: bước 12 sửa thành "giao ngay khi xong, David chốt rồi mới dọn (Đ2)"; nhờ đó không còn lệch với `multichannel-distribution` ("không cổng duyệt nào
  trước khi xong"); `split-by-direction.md`, `test-segment.md` có mục "Điểm duyệt"; `create-project.sh` chỉ thêm đường dẫn Homebrew khi máy có.

## 22/11/2026 (khuya): việc gì cũng có quy trình — cây quy trình của bộ não
- David: *"Tất cả phần chung phải có quy trình. Quy trình từ gốc rồi đến các phần khác đều phải có. Luôn đi từ gốc phát triển lên"*
  (sổ chung: `knowledge-base/memory/rule-every-task-has-a-process.md`).
- Skill này: thêm lá B5 `references/test-segment.md` (đoạn thử trước khi dựng cả video); `split-by-direction.md` viết lại theo khung lá (thứ tự
  với 4 phần, lằn ranh mặc định giữ lời, `$SKILL`, clip ngắn, giao theo lá A6); SKILL.md định nghĩa `$SKILL`.
- Phiên thử chỉ đọc GitHub đã tự đi đúng từ gốc tới lá B4, B2, B3; các chỗ mơ hồ phiên đó chỉ ra đã được sửa, phần còn lại ghi ở báo cáo cho David.

## 22/11/2026 (đêm): GitHub luôn dựng lại được kết quả mới nhất
- David: *"luôn luôn ở các phiên mới hoặc ai mới hay thiết bị mới hoàn toàn khi đọc được github là có thể làm ra ngay được kết quả như
  những trao đổi mới nhất. Luôn luôn như vậy"*.
- Lỗ hổng phát hiện: script tách video, chụp ảnh kiểm tra, xuất chỉ nằm ở thư mục tạm của phiên; 6 script ghi cố định `h264_videotoolbox` (chỉ chạy trên Mac)
  nên máy Windows / Linux bị lỗi ở các bước làm sạch, đổi khung, nâng lớp, highlight; phiếu `direction-split.md` và nhật ký nội dung (khối 00) chưa làm cho buổi này.
- Sửa: `scripts/split-video.py` (cắt, tạo dự án, phụ đề dời mốc, `scenes.js` khung có `g()`), `scripts/scene-check-images.sh`,
  `references/split-by-direction.md` (nối khối 00), `references/split-video-example.json`; `_shared.py` `ma_hoa_h264()` tự chọn videotoolbox /
  nvenc / libx264, thay thế ở 6 script; SKILL.md bảng chế độ thêm dòng tách theo hướng. Luật: `AGENTS.md` luật 6 và `working-standards.md` mục 4 (5).
- Kiểm tra: chạy lại `split-video.py` với kế hoạch hôm nay thì ra 3 video cùng thời lượng (330,6 · 259,4 · 139,1 s), phụ đề giống từng chữ; khung
  `scenes.js` chạy được; dự án thử đã xoá. Đã ghi `~/Movies/episode-dji0022-2111/direction-split.md` và nhật ký nội dung hướng 2, 3.

## 22/11/2026 (tối): tách buổi gặp dài thành nhiều video theo hướng công việc
- David: *"làm lại cả toàn bộ video đi. Cắt những đoạn thừa và phân ra thành các đoạn video theo các hướng công việc"*; áp duyệt mặc định
  (cắt giá / phí / hoa hồng, công dụng sản phẩm sức khoẻ, xem số theo ngày sinh; giữ lời "Chữa Lành Doanh Nhân", "tự do tài chính" nhưng
  không làm hình, quyết định trước khi đăng).
- Cách làm (dùng lại được): đọc lời cả buổi theo khối 20 giây, rồi gán mỗi đoạn vào một hướng (`david.md` mục 1: tài chính · trainer con
  người · giải pháp công nghệ AI; buổi này không có tài chính), rồi cắt theo mốc phụ đề đã soát, đệm 0,12 s, fade âm 50 ms, mỗi video là một dự án,
  phụ đề dời theo đoạn cắt (không chép lời lại); `scenes.js` viết mốc theo video gốc, hàm `g()` đổi sang mốc đã cắt.
  Kết quả ra 3 video: `episode-tailored-solution` 5:31 · `episode-connecting-business-owners` 4:19 · `episode-david-journey` 2:19.
- Kho bổ sung 5 dạng trong `custom/stitch-line.jsx` (mỗi dạng ghi nguồn): câu then chốt (The Diary Of A CEO trường hợp 1), lời nhắc gửi AI dạng bong bóng
  (Sang Huỳnh #5), khuôn áo và mảnh ghép (vẽ đúng vật — Ali Abdaal trường hợp 13), thẻ tên và vai trò (The Diary Of A CEO trường hợp 10).

## 22/11/2026 (chiều): không có luật bắt buộc — tận dụng tối đa kho, kho hình mẫu là thực đơn mở ra mỗi lần chọn hình
- David: *"không cần tạo ra những cái luật cố định … nguyên tắc là khi đang hiển thị nội dung, con người đang trao đổi, thì không che nội
  dung chính … motion graphics có thể tuỳ biến tự do"*; rồi *"kiểm tra trong kho dữ liệu … skill tự học được rất nhiều từ các kênh là các
  hình mẫu thành công cho từng thể loại"*; duyệt làm lại đoạn thử: *"tận dụng được tối đa toàn bộ các thẩm mỹ ở trong kho học, nhưng phải
  đưa vào cho phù hợp với nội dung, chứ không phải nhét thật nhiều … đơn giản và tinh gọn … gây ấn tượng cho người xem một cách nhẹ nhàng"*.
- Nguyên nhân: bản thử đầu chỉ dùng một kiểu (chuỗi nút) và hiệu ứng tự nghĩ ra, không mở `solved-cases.md` (8 kênh, 19 trường hợp) và `reference-sources/`
  (Ali Abdaal và Joseph, MagentX, Sang Huỳnh, Cường Mê AI); kho có sẵn nhưng quy trình không bắt buộc mở ra.
- Sửa: `shared-rules.md` mục 0 (chỉ giữ một điều: không che nội dung chính; mở kho hình mẫu mỗi lần chọn hình) · `selection-guide.md` bước 4d
  (thực đơn kho, cách đổi kiểu theo loại ý, dòng `Nguồn kho:`) · `review-scenes.mjs` nhắc khi thiếu `Nguồn kho:` hoặc có ít nhất 4 cảnh hình mà chỉ một nguồn ·
  `custom/stitch-line.jsx` thêm chương lớn (Sang Huỳnh #4), gạch thay (#1), thẻ lật (#6), số mốc (MagentX C và thanh tiến trình của Ali) ·
  `custom/effects.jsx` vào / ra đổi qua cảnh (trượt, lật 3D, xoay 3D, mở màn, phóng, nhoè) và vệt sáng · `export-final.py` đọc
  `props.tieng` (tiếng nhẹ lúc thẻ hiện / nối cảnh — Sang Huỳnh).
- Đoạn thử lần 2: `episode-thu-tham-my` (1:50), 6 cảnh, 5 nguồn kho, không che ai. Video đầy đủ 38 phút chờ David duyệt đoạn thử.

## 22/11/2026: không che, không làm mờ người đang nói; khung nhiều người giữ mọi người; thẩm mỹ đã học phải được dùng
- Tập buổi gặp đối tác (episode-dji0022-2111, 37 phút, ba người) được dựng bằng màn toàn khung nền người mờ và "người vào ô". David: *"Học nhiều
  kiểu thẩm mỹ trong skill mà không thấy được ứng dụng nhỉ. Đều là các motion graphics rất cũ. Màn hình mờ lại còn che nhân vật là hoàn
  toàn không đúng. Tôi đang nói với các đối tác trong video thì có nên chỉ hiện một mình tôi không? … Sự tự động chọn thẩm mỹ ở đâu rồi
  nhỉ?"*; đây là lần thứ hai David góp ý về màn mờ (lần đầu 21/11, tập tham quan, chỉ được ghi ở kế hoạch tập nên chưa thành luật).
- Sửa luật: `shared-rules.md` mục 4 (ba gạch đầu dòng mới), khối 05 (không có chỗ thì vẽ vào chỗ trống thật, không tự chuyển sang toàn màn hình),
  khối 07 (`backgroundStyle` chỉ khi không có người trên hình), `selection-guide.md` bước 2b + 4c (cột "toàn màn hình" chỉ khi không có người; dòng `Kiểu mới:`).
- Công cụ soát (`review-scenes.mjs`) chặn: cảnh toàn khung / nền người mờ / màn chương toàn khung khi người còn trên hình (trừ `noPerson: true`);
  `person-box`, `circle-box` khi `faces.js` có từ 2 người; `lower` ở khung ngang; ít hơn 2 kiểu mới so với 3 tập gần nhất. Cảnh tự vẽ tính kiểu theo
  tên component + `props.variant`.
- Bộ mẫu Remotion thêm mẫu cảnh tự vẽ dùng lại được: `custom/soft-emphasis.jsx` (nhãn ở chỗ trống, David duyệt 21/11) và `custom/stitch-line.jsx` (dải chương
  mỏng, mạch "đường may" vẽ tiếp, bộ vét khâu dần; tấm tối có hạt, không làm mờ hình).
- David: *"render ra 1 đoạn ngắn cho tôi xem có áp dụng được thẩm mỹ mới nào không thôi chứ đừng render lại cả video vội"*; Claude làm đoạn thử
  `episode-thu-tham-my` (11:11–13:01).

## Tái bản 4 — 20/11/2026: gom ý trùng giữa các file, bảng projects/upgrades/upgrade-4.md
- Ngày và lời David trong bản luật chuyển về đây (luật giữ nguyên nghĩa):
  - 19/11/2026 · `shared-rules.md` mục 0 "Mọi lựa chọn tự setup theo nội dung nguồn" — David: *"mọi thứ cần phát huy tối đa được sức mạnh của AI, mọi lựa chọn đều phải được tự động setup phù hợp với nội dung của tài nguyên nguồn"*.
  - 19/11/2026 · công thức "Nhiều file của cùng một buổi nói thì nối thành một video gốc" (mẫu 1 video có đủ kho).
  - 19/11/2026 · khối 17: công cụ soát cảnh tự chạy trong `render-layers.mjs`, `export-show.mjs`.
  - 19/11/2026 · khối 01 (chép lại đoạn ở nơi ồn), khối 02 (điểm cắt theo chỗ ngắt tiếng), khối 03 (khớp tiếng: tập marketing lệch 14 s, phát hiện sau render 54 phút), khối 04 (hai người ngồi xa máy: đoán bằng miệng và pyannote đều sai nhiều).
  - 19/11/2026 · khối 00 mục 0b phân hướng từng đoạn, ghép bản theo hướng.

## 18/11/2026: bản dài từ nhiều file của một buổi, cắt theo ý
- David: "làm 1 video dài từ 2 video gốc, cắt đi những ý liên quan đến công thức, ở phần gần cuối nếu là ý chưa trọn vẹn thì cũng cắt đi, để trở thành 1 cuộc nói chuyện giữa 2 người nhé. Cũng có làm intro cho video dài này" nên Claude sửa `references/multi-segment-video.md` mục 11 (chọn đoạn theo ý, một nguồn ghép, phụ đề từ bản lời theo câu và soát hết, nhạc luân phiên, màn kết YouTube).
- Mẫu ghép: `bundle-light.mjs` (không chép video vào thư mục tạm, vì bundle chép 4,7 GB làm đầy ổ đĩa); thẻ nhận diện cuối đặt đúng ở khung ngang (`top` theo K.V).
- `hallucinated-transcript.py`: khi chép lại phân đoạn bị ảo giác, thử thêm cửa sổ lùi 4 s / 12 s (5 phân đoạn chép từ đúng đầu phân đoạn vẫn bị ảo giác).

## 14/11/2026: phạm vi luật không zoom
- David trả lời câu hỏi tái bản 3, chọn đề xuất "Chỉ cấm hình quay": luật "không zoom vào / zoom ra" chỉ áp dụng cho hình quay (video người nói); ảnh minh hoạ (Ken Burns trôi chậm) và chuyển động bên trong motion graphic (đẩy khung) vẫn được dùng. Lý do: luật 13/11 nhắm vào hiệu ứng zoom trên người nói, không nhắm vào đồ hoạ. Nguồn luật: shared-rules mục 2; khối 07 mục 4, scene-design trỏ về đó. Đã xoá dòng gotchas "chụp thử nhan không thấy zoom" (emphasis.jsx đã bỏ zoom).

## Tái bản 3 — 14/11/2026: bản luật viết lại từ bảng projects/upgrades/republish-3-video.md
- Đã bỏ dấu ngày, lời kể, chỗ mâu thuẫn với luật khỏi bản luật; mục "Nhật ký" ở cuối SKILL.md chuyển về đây:
- 2026-11-11 · David: "học rất nhiều… các skill phải tự động chọn ra được cách nào phù hợp với nội dung"; video cuộc gọi mất 4–5 giờ, "tập trung vào điện thoại" mà vẫn còn phần thừa. Claude thêm bước 6b chẩn đoán rồi tự chọn (`layout-design/selection-guide.md`, `diagnosis.py`), khung chủ thể (`subject-frame.py`), bảng ghi chú chạy (`NOTES`), mục Nhịp làm; sửa chuẩn âm, khoá render, soát cảnh chặn kiểu lỗi khung ngang và màn trống đầu cảnh.
- 2026-11-11 · David: "mục tiêu cuối cùng của tôi luôn là đưa tài nguyên vào và chờ kết quả là xong". Claude bỏ "hỏi một lần ở đầu"; khung xuất chỉ đổi khi David nói rõ khung (Claude đã tự đổi từ ngang sang dọc vì "tập trung vào khu vực điện thoại").
- 2026-11-09 · David chốt: motion graphic kể chuyện, tự do sáng tạo (luật 1 mới, khối 07); thêm cảnh tự vẽ `drawing` + thư mục `motion/src/custom/` + mạch hình `library/visual-thread.js`; chuyển động dùng chung `library/motion.js`.
- 2026-11-08 · chuẩn hoá (`projects/standardize-skills.md` bước 3): hỏi một lần đầu thay "chạy một mạch không hỏi" (N1); bỏ con số cố định (N6), thẻ tiêu đề mặc định (N2), chữ "2 trạng thái" (C3), ví dụ cũ hướng sức khoẻ; màn chốt nguyên văn, không tự đặt câu kêu gọi (N4); đọc trước 3 file, luật chung trỏ `shared-rules`; đánh dấu bước nhẹ 1·2·5; rút gọn mô tả; thêm "Tiêu chí nghiệm thu"; video mẫu chỉ có link thì được tải 720p chỉ để học, học xong thì xoá (khớp `layout-design`). Chi tiết các quyết định trước: `references/changelog.md`.


## 11/11/2026: tự chọn theo nội dung + khung chủ thể + bảng ghi chú chạy
- David: "cái quan trọng nhất là học rất nhiều, tôi cần các skill phải tự động chọn ra được cách nào phù hợp với nội dung của video"; video cuộc gọi mất 4–5 giờ, "tập trung vào điện thoại" mà vẫn còn phần thừa, video nhiều nội dung cần hiện nhiều thông tin hơn. Claude thêm `layout-design/selection-guide.md` và `diagnosis.py` (bước 6b), `subject-frame.py` (kèm `--thu`), `notes-panel.jsx` (`NOTES`), `frames.js`; sửa `normalize-loudness.py`, khoá render, `review-scenes.mjs`, `preview-stills.mjs`, `emphasis-position.py`; mục Nhịp làm; bảng lỗi ở gotchas.

## 11/11/2026: xong tập thì đưa lên Drive, xoá trên Mac
- David: "máy mac này chỉ còn đóng mỗi vai trò là khi đang thực thi cái gì thì có dữ liệu và tài nguyên của cái đó thôi"; "nhớ lưu lại để lần sau tự động làm việc cho gọn và nhẹ máy mac". Lý do: ổ Mac 228 GB đã đầy. `clean-episode.py --delete` xoá hẳn file tạm (bỏ Thùng rác), rồi `save-to-drive.sh` (mới, kèm `check-drive-upload.swift`, `free-drive-space.swift`) đưa tập lên Drive `mac-backup/video`, chờ lên mây, so khớp, giải phóng cache Drive, xoá trên Mac. Đã sửa SKILL bước 12 và Tiêu chí nghiệm thu 8, khối 17, shared-rules 8, cat-highlight, podcast, overview.
## Tái bản 2 — 10/11/2026: bản luật viết lại từ bảng projects/upgrades/restructure-2-video.md
- Nguồn luật bỏ phóng xen kẽ ở điểm cắt là shared-rules mục 2 (kèm lý do); khối 02, brand-profiles/highlights.md, cat-highlight luật 8 trỏ về đó. shared-rules mục 8 trỏ về thói quen chung (hỏi, lệnh nền, mật khẩu, báo cáo), chỉ giữ phần riêng của video. Đã bỏ câu sao chép ở gotchas, multichannel-distribution; sửa đường trỏ "hình của chính video" về khối 14. Đã viết lại 6 câu bị công cụ đo phát hiện nhầm ("thay cho", "THAY", tên file có ngày).

## 10/11/2026 — Bỏ phóng xen kẽ 1,08× ở điểm cắt
- David xem đoạn thử episode-thu-tai-ban-video-1: "tôi không thích mấy đoạn zoom giật ra giật vào" rồi chốt "bỏ 1 giữ 2": bỏ mặc định phóng xen kẽ 1,08× ở mỗi điểm cắt (mọi loại video), giữ zoom dồn chậm vào mặt ở câu then chốt (`emphasis` zoom, câu `"zoom": true`). Sửa: shared-rules §2, khối 02, `apply-cleanup.py` + `propose-cleanup.py` mặc định `zoom: "none"`.

## Tái bản 1 — 10/11/2026: bản luật viết lại từ bảng projects/upgrades/restructure-video-1.md
- Gom bản luật cả bộ video: mỗi luật một nguồn duy nhất, bỏ dấu ngày và câu "thay luật cũ"; luật cũ đã bị thay (hook mặc định, câu chốt tự viết, con số mật độ, nhạc 20/30 LU, chép màu/font từ mẫu, nút phát ở thẻ cuối) bỏ hẳn khỏi bản luật.
- David trả lời 5 câu: "Đồng ý cả 5", nên: (1) mọi video có điểm nhấn nhưng chỉ vài kiểu hợp nội dung, bỏ "trộn nhiều loại" và ví dụ "khoảng 3 illus + khoảng 4 nhan"; (3) vlog: thẻ tiêu đề chỉ tên chương trình / tên nơi / lời nguyên văn, bỏ "TẬP NÀY CÓ GÌ?" và lời mời tự viết ở kết; (4) analyze-reference-video "Tiêu chí nghiệm thu" 2 là chữ ký nhận diện không đổi; (5) việc thật được chấm bằng một đoạn ngắn từ episode-five-money-principles.
- Claude tự phân xử theo ngày / mẫu đã duyệt: hashtag 2–3; bình luận ghim theo kiểu dẫn dắt (bỏ mẫu "Làm thử trong 48 giờ"); không hỏi câu chốt ở lần hỏi đầu.

## 2026-11-01
- Skill được tạo từ dự án DJI (12 nghề). Phong cách mặc định: nền tối, nhấn cam, Barlow Condensed in hoa và Be Vietnam Pro; phong cách này đã được duyệt.
- Làm sạch: cắt phần thừa đầu/cuối và câu nói lại; KHÔNG cắt ngập ngừng/khoảng lặng ("muốn video thực tế nhất").
- Đổi khung: dọc sang ngang là video ở giữa và chữ hai bên (pillar); ngang sang dọc là khung bám người nói, nhảy cắt.
- Bỏ màn hình nguồn ảnh 5 s ở cuối, thay bằng `image-credits.txt`. Bỏ nhãn kỹ thuật (×1,6, slow-mo).
- Phụ đề đầy đủ ở đáy vùng an toàn; lớp phủ thu 78% ngay trên phụ đề. Chữ hiệu ứng chỉ trích, không diễn đạt lại ("Haruku").

## 2026-11-02
- **Lớp phủ không được che người nói**, vị trí không cố định nên dùng `face-position.sh` (dò mặt Vision, neo đáy/đỉnh). Nguyên nhân: video
  IMG_0499 quay trong xe, thẻ ở đáy che cằm/miệng.
- **Dự án CapCut** khi được yêu cầu thì dùng `build_capcut.py` (pycapcut). CapCut Mac đọc `draft_info.json` + đường dẫn kiểu
  `/Users/<tên>/Movies/CapCut/...`; phụ đề là chữ CapCut, font Be Vietnam Pro (người dùng thích font này). Dự án đã mở được.
- Template thêm kiểu cảnh: card `vs`, `ages`, `quote`; `steps` có nhãn `n`; montage `kicker`; toàn màn hình `gens`, `build`.
- Template dùng chung với skill mới **edit-podcast** (Stage, Timeline, podframe, FullScreenLand); chỉ bật khi `project.podcast`.
- **Chữ to tiếng Việt đủ dấu, không chồng dòng** (`VN` trong podcast-frame.js) bật cho cả skill gốc: giãn dòng 1,14, chừa chỗ dấu
  theo cỡ chữ, chữ to tối đa 120 px, hook tối đa 118 px. Đã thử trên IMG_0499: vẫn gọn trong dải lớp phủ.
- `export-final.py` ghép `cover.mp4` (nếu có) trước video; dùng cho bìa podcast (`COVER`, `cover-image.jsx`).
- **Chữ to sau một dòng khác chừa chỗ dấu** (`aboveGap` = 0,4 cỡ chữ) và chữ không đặt sát khung ảnh; người dùng chỉ ra
  "GỐC RỄ" đè dòng "Phải nuôi đến cả năm trời", dòng đó chạm ảnh. Áp dụng cho montage (dọc + ngang), tên người nói, "BƯỚC n".
- **Lớp phủ không bao giờ đè/nằm dưới phụ đề**: mép chặn bắt buộc ở đỉnh dải phụ đề trong `Place` (người dùng chỉ ra ô bị phụ đề đè).
- **GIỮ Ô CHỮ HIGHLIGHT** (thẻ, chữ to); Claude đã thử thay toàn bộ ô chữ tóm ý bằng hình động (biểu tượng + mũi tên + ✓/✗, chữ chỉ còn
  tên riêng và số; bản thử `~/Movies/edit-img3196-hinh-dong`). Người dùng xem và **không thích bằng bản ô chữ**: "vẫn nên để ô
  highlight chữ thì đẹp hơn". Vì vậy Claude KHÔNG đề xuất lại kiểu chỉ-hình-động; biểu tượng vẽ chỉ dùng thay ẢNH trong thẻ/montage.
- **Thẻ là màn hình toàn cảnh** (sau khi giữ ô chữ): người dùng muốn mọi ô thẻ thành một màn toàn cảnh có hình động (giống tinh
  thần cảnh "cái quả", không học theo y hệt); chỉ áp dụng cho ô thẻ; chữ to không nền, hook, tên người nói vẫn trên video. Chữ trên màn
  toàn cảnh là **nguyên văn đầy đủ** câu nói ("không được tự tóm tắt hay nói ý khác") vì toàn cảnh dễ đọc. Mỗi cảnh 4–8 s (người
  dùng chọn rút ngắn để mặt vẫn hiện khoảng 60%). Code: `full-screen-card.jsx` (dùng lại variant thẻ, `CardInline`), `card` trong `FULL`.
- **Tinh gọn** (người dùng: "tối giản và tinh gọn nhất nhưng vẫn thể hiện được ý chính"): phụ đề ẩn khi thẻ toàn cảnh hiện câu
  nguyên văn (không đọc 2 lần); khung thẻ có quote chỉ giữ hình động + nhãn; khoảng 1 hiệu ứng / 15–20 s, chữ to tối đa 3–4 lần, nghỉ ít nhất 5 s
  giữa hai cảnh chữ; podcast: ý đang bàn đổi 40–90 s. Lý do: bản Haruku có 22 cảnh / 4:28, cộng thêm phụ đề và câu trích, nên có quá nhiều chữ.
- Khe giữa 2 dòng chữ to nới 0,1 thành 0,24 cỡ chữ (dấu dòng trên/dưới chạm nhau ở "ý đang bàn" podcast); áp dụng cho sân khấu, chữ to,
  bìa, nhãn tự xuống dòng; ô màu hook giữ khe nhỏ.
- **Một chuẩn hiển thị cho mọi chế độ**: phụ đề chế độ ghép trước đây là chữ rời không nền, các dòng sát vào nhau; nay đọc chung
  `caption-styles.js` với chế độ 1 video/podcast (hộp nền tối, giãn 1,28, đáy vùng an toàn); chữ to ở chế độ ghép (Rise, chữ nổ,
  lời kết, tiêu đề) dùng cùng chuẩn chừa dấu/giãn dòng. Khung trích dẫn clip giữ nguyên (người dùng khen chuẩn).
- **Minh hoạ mặc định là biểu tượng vẽ** (`icons.jsx`, khoảng 45 hình) thay ảnh; người dùng so sánh 2 bản DJI và chọn bản không ảnh. Ảnh
  thật chỉ cho: địa danh cụ thể, nhân vật có thật/lịch sử, tư liệu quá khứ, minh chứng xác thực, sản phẩm cụ thể. Số liệu
  luôn bằng hiệu ứng, đúng con số người nói.
- **Nâng khung** (dự án ghép 9515): nhiều đoạn nhân vật tụt xuống nửa dưới, nửa trên trống, phụ đề/thanh nút che mất hình chính, nên
  đẩy hình lên tối đa 400 px và lấp đáy bằng hình mờ (phóng tối đa 1,25× khi cần hơn). `scripts/lift-frame.py` tự tính theo mặt; chế độ ghép thì dùng `layer-lift.js`
  (đặt thủ công `lift` trong cut-list.js cho đoạn đồ vật), chế độ 1 video thì ghi cố định vào source-video.mp4 sau bước làm sạch (3b').
- **Mục tiêu video là hiểu và làm theo** (người dùng chốt): câu hành động trong lời thì màn `action` tự sinh (biểu tượng, dấu tick và nguyên
  văn câu); MỌI video kết bằng màn chốt `cta` khoảng 4 s ("David rất mong có được sự góp ý của bạn tại phần bình luận!", call-to-action.js); hình
  lùi vào khung để vẫn thấy vẫy tay/like. Lý do: đánh giá cho thấy video giúp hiểu nhưng chưa thúc đẩy người xem hành động.
- **Câu màn chốt không cố định** (người dùng chốt): Claude tự sáng tạo câu chốt phù hợp với từng video sau khi nắm nội dung — một hành động (bình luận/lưu/theo dõi/chia sẻ, biểu tượng theo kiểu), giọng David, không bịa đặt; câu cố định trong call-to-action.js chỉ còn là dự phòng.
- **Tick + "ting" ở màn chốt** (người dùng yêu cầu): câu chốt hiện xong thì dấu tick nhỏ bật nảy ở góc biểu tượng, kèm tiếng chuông ting (assets/sound-effects/ting.wav, tự tổng hợp, không bản quyền) để kích thích người xem hành động.

## 2026-11-03 — ghép nhiều clip: thời lượng theo nội dung
- Người dùng chốt: thời lượng video ghép **tự cân theo nội dung**, không cắt theo tỉ lệ/con số mặc định; có khi chỉ giữ 50%
  (quay trong túi, tối đen, cảnh không rõ), có khi giữ 100% (cảnh nào cũng rõ, không trùng). Ghép khác highlight: không tự rút
  thành bản 3–5 phút hay video ngắn. Bỏ trùng lặp theo bước 2b sẵn có.
- **Tiêu chí giữ/bỏ cảnh** (Claude đề xuất, người dùng chốt 5 điểm) được ghi vào multi-segment-video.md mục 2c: ưu tiên cảm xúc > câu chuyện >
  nhịp > hình đẹp; người khác trong khung giữ hết ("vlog không chỉ một mình mình"); đoạn trầm quá thì tua (video cần nhịp);
  quay lại cùng câu/cảnh thì Claude tự chọn lần tốt nhất; có cảm xúc là giữ dù rung; cảnh tâm linh giữ, **tông bắt buộc khớp cảnh**.

## 2026-11-03 (học từ 10 Shorts top lượt xem — xem cut-highlights/references/learn-from-leading-videos.md)
- Chế độ ghép clip: nhịp cắt mục tiêu, cảnh phản ứng, viền ô phụ đề theo người nói (`who` trong `SUB`), bằng chứng thật cho
  kết quả/con số (multi-segment-video.md mục 2c, 4). Thẻ cuối `ENDCARD` cho highlight (mục 10). Vị trí phụ đề KHÔNG đổi (người dùng chốt).

## 2026-11-04 (vlog leo núi — người dùng chỉ ra sau khi xem bản render)
- Thẻ địa điểm đè phụ đề 2 dòng (Location top 1060 cố định). Montage show.jsx: thêm `CAP_H = 140` / `CAP_TOP` / `LOW_Y` (như
  CAP_H chế độ 1 video); Location, NameCard, Replay canh ĐÁY vào `LOW_Y`; Chips mặc định tính từ `LOW_Y`.
- 4:15–4:33 (c13 119,5 s đến hết): giữ vì có lời hỏi đường, nhưng hình còn trong túi rồi lật ngang/lộn ngược nên phải cắt.
  speech-frame.py: ngưỡng TÚI/CHE 30 thành 60 (clip thường không khung nào < 60), gộp khoảng cách < 1 s. vlog-cut-list.py: cảnh báo ⚠ khi đoạn giữ trùng với
  speech-frame.txt, kèm tờ soát `checks/segments/` 1 khung/giây, xem hết trước khi render. Luật: hình hỏng thì bỏ kể cả có lời.

## 2026-11-04 (khung vlog theo kênh Jessie Luong — người dùng chọn làm chuẩn)
- Học 13 vlog của kênh (2021 đến 2026), theo kiểu GẦN ĐÂY: mở đầu là đoạn ghép 9–20 s gồm các cảnh ấn tượng nhất cả chuyến và thẻ tiêu đề trên đoạn
  ghép, rồi chào + bối cảnh, hành trình theo thời gian, kết bằng lời tổng kết của người quay. Claude tự chọn kiểu 1/2 theo nội dung.
  multi-segment-video.md 2d; vlog-cut-list.py `intro` (cảnh m1…, `voice`, `{"montage": true}` cho kiểu 2), tiêu đề `over` (nền mỏng) tự nằm ở dải
  cảnh câm. Luật: đoạn ghép đa dạng, tối đa 2 cảnh mặt cận (lần chạy thử đầu ra 6/9 cảnh selfie giống nhau).
- vlog-cut-list.py: biến `n` (đếm đoạn) bị ghi đè khi chia dòng phụ đề, dẫn tới trùng id đoạn (c12_2, c20_3…), nên phụ đề/thẻ của đoạn trùng có thể
  lệch giờ (bản vlog leo núi đã render mắc lỗi này). Đã đổi tên thành `nl`; id đánh số liên tục theo clip (clip tách hai mục vẫn không trùng).
- Nhạc đoạn ghép mở đầu vlog: 2 bài riêng `intro-lively` (Upbeat — alex-morgan) / `intro-calm` (Inspiring Documentary — AtlasAudio), Claude
  chọn theo nội dung (`intro.music`). Cảnh câm mặc định dài 2 phách, điểm vào bài canh cho điểm cắt rơi đúng phách; nhạc to hơn ở dải
  cảnh câm (loudRanges). Không lấy nhạc của kênh mẫu (bản quyền / Content ID + luật không tải từ YouTube).
- export-show.mjs: `node export-show.mjs <từ s> <đến s> <tên.mp4>` render riêng một đoạn để xem thử.
- Tiêu đề trên đoạn ghép (`over`): một dòng gọn tối đa 130 px, canh đáy vào LOW_Y, bỏ nền lưới; khi chạy thử 3 video Haruku (toàn selfie,
  mặt ở nửa trên khung) thì tiêu đề 2 dòng 250 px che mặt. Vlog toàn cảnh tự quay mặt: đa dạng bằng nền / trang phục / cử chỉ.
- Độ dài intro không cố định (người dùng chốt): theo chất liệu và cảm xúc; chỉ dùng cảnh thật sự khác nhau; video tự quay mặt nói khoảng 5–8 s
  (1 câu then chốt và tiêu đề trên 1–2 cảnh). Intro Haruku 16,7 s theo luật này còn khoảng 7 s.
- vlog-cut-list.py phụ đề (vlog Haruku 2026-11-04): (1) mốc TỪNG CHỮ khớp word-timestamps.srt bằng difflib, chữ ngoài đoạn giữ bị bỏ; trước đó
  câu nối dài làm tràn chữ của đoạn đã cắt ("…tốt lành thật ra", "David xin chào…"); (2) nối dòng Whisper: chữ hoa không phải tên
  riêng (PROPER = chữ hoa giữa dòng) thì câu mới ". "; (3) ngắt dòng ưu tiên khoảng ngừng giọng nói, cấm kết dòng bằng từ đệm/nối
  (END_BAD) và cấm tách cặp chữ lặp ít nhất 2 lần / chữ trong `fix` (COMPOUND: bí mật, đi bộ, phạm trù…). Từ ghép chỉ xuất hiện 1 lần vẫn
  có thể bị tách ("giải / trình"), nên cần soát bằng mắt.
- Âm lượng vlog ghép (người dùng chỉ ra 2026-11-04, Haruku): (1) create-montage.sh cân GIỌNG từng clip về −20 LUFS (gain tuyến
  tính + alimiter, tối đa +18 dB), vì 3 clip gốc −17 / −34 / −23 LUFS nghe chỗ to chỗ nhỏ; (2) vlog-cut-list.py đo giọng thật rồi đặt
  mức nhạc khi có lời thấp hơn giọng 20 LU (duck), chỗ ngừng nói ×1,6 (×2,5 nghe lên xuống thất thường). Intro giữ mức `loud` 0,3.
- Hiệu ứng trong vlog ghép (người dùng chỉ ra: "không thấy hiệu ứng, animation"): plan.json `fx` — pow (chữ to trích lời, tự canh
  đáy LOW_Y), chips (danh sách hiện theo lời), action (thẻ câu hành động), zoom (dồn rồi tự nhả sau `hold` 2,5 s); khoảng 1 / 20–30 s.

## 2026-11-04 — BỘ NHẬN DIỆN DAVID (người dùng chốt: "xem bất kỳ thể loại nào cũng nhận ra cùng một người làm")
- brand.json (remotion-template/src, nguồn duy nhất; create-montage.sh chép sang dự án ghép). Dấu góc ● DAVID │ chủ đề: BrandMark
  (overlay.jsx cho Captions 1 video, Stage podcast) + Hud (chế độ ghép, highlight người nói). Hook đổi sang mẫu tiêu đề chung (dòng
  nhỏ cam + gạch cam + chữ trắng/cam, bỏ ô nền màu). Tiếng ký hiệu sting.wav ở tiêu đề mở đầu (export-final.py · vlog-cut-list.py · highlight-cut-list.py).
- Video 1 người / podcast: nhạc kênh rất nhỏ (thấp hơn giọng 22 LU, `project.music` đổi bài / '' tắt) và loudnorm −14 LUFS bản cuối.
- Thẻ cuối nhận diện (chủ đề + DAVID, không nút phát) cho mọi video có chủ đề (end-screen.js ENDCARD_ON); highlight giữ thẻ dẫn bản đầy đủ.
- Chế độ ghép: cảnh minh hoạ VẼ `scene` (icons.jsx dùng chung, sed import sang brand.js) — 3–4 cảnh / video, câu nguyên văn sáng dần.
- Chống chữ đè phụ đề TẬN GỐC ở chế độ ghép (người dùng: "bị rất nhiều lần rồi mà vẫn chưa khắc phục"): Chips neo đáy + tự thu cỡ một
  dòng; show.jsx cắt mọi lớp không toàn màn hình ở CAP_TOP; phụ đề ẩn dưới mọi lớp toàn màn hình (FULLSCREEN); vlog-cut-list.py in lệnh chụp
  soát ở cuối từng lớp chữ. Chế độ 1 video (layout.js Clip) và podcast (PF.contentBottom) đã có chặn bắt buộc từ trước.

## 2026-11-04 — NGƯỜI XEM LÀ TRUNG TÂM (David: "các kênh lớn là hình mẫu thành công đã đạt được điều này rồi thì sao chép luôn")
Sau bản đánh giá đối chiếu với kênh lớn (thể loại nói trước camera, highlight, vlog, podcast), David duyệt kế hoạch 5 pha:
- `shared-rules.md` (thư mục video-production): nguồn duy nhất của luật chung; SKILL.md chỉ giữ luật riêng. `metrics-template.md`: vòng số liệu sau 7 ngày.
- **Phát hành** mọi video: 3 tiêu đề và 2 thumbnail 1280×720 (`scripts/thumbnail.sh`, `assets/thumbnail-template/`: mặt có cảm xúc, tối đa 4
  chữ, nhận diện David; nguồn quay dọc tự thành khung một bên). Video ngắn không ghép bìa trước video.
- **Phụ đề video ngắn** 1–3 chữ to mỗi nhịp ngang ngực (`caption-styles.js` `ShortLine`, chuẩn Hormozi/DOAC), thay quyết định cũ "giữ
  phụ đề đáy" (bỏ đề xuất K ngày 03/11) vì David đổi nguyên tắc định hướng. Video dài / vlog / podcast giữ hộp tối.
- **Làm sạch cắt khoảng lặng ít nhất 0,45 s và tiếng đệm "ờ/ừm"** mặc định (`propose-cleanup.py`, `loudness-005s.txt` trong analyze-cleanup.sh),
  thay luật cũ "không cắt ngập ngừng" (2026-11-01, "muốn video thực tế nhất"). Bản tự nhiên: `analyze-cleanup.sh <dự án> natural`.
  Vlog ghép giữ nhịp tự nhiên. Thử trên IMG3196 (46,7 s): 8 khoảng lặng 0,5–0,8 s được cắt.
- Montage (highlight): `SHORT` trong cut-list.js bật phụ đề nhịp chữ, bỏ chớp trắng ở điểm cắt; `HL.bar = false` tắt thanh tập gốc.
- **Thumbnail chỉ khi video xuất NGANG và đăng YouTube** (David chốt cùng ngày: "chỉ có đăng video youtube thì mới cần ảnh bìa ngang, mà còn phải là video ngang"). Video xuất ngang thì hỏi "có đăng YouTube không?" lúc đầu; video dọc chỉ có mốc khung bìa.

## 2026-11-04 (học 80 video Việt)
- Học 20 video nói trước camera + 20 vlog Việt (David duyệt ưu tiên 1+2): màn kết YouTube 15–20 s (`youtube-end-screen.jsx`, `project.ytEnd`, plan.json `ytEnd`, nhạc kênh nhỏ trong export-final.py / show.jsx); thumbnail kiểu Việt (`THUMB_L3`, `THUMB_NUM`, `THUMB_BADGE`); nhãn số `listItem`; màu theo nghĩa `+`/`-` trong hl (caption-styles.js); thẻ tóm tắt để lưu; `CHAPTERS` + `chapters.py`; `teaser.py`; vlog: kiểu mở 3 "nhiệm vụ", thẻ vòng chỉ cho vlog thử thách, flycam mở nơi mới, nhãn giá/con số, tách phần > 25 phút. Cảnh câm intro 2 phách khoảng 1,06 s đã đúng nhịp video Việt nên giữ. Chưa áp dụng TH-1 (cắt khoảng lặng nhẹ hơn cho video dài), chờ David.
- Đã áp dụng TH-1 (David duyệt): video dài hơn 3 phút chỉ cắt khoảng lặng từ 1,2 s trở lên, rút còn 0,5 s, giữ tiếng đệm (propose-cleanup.py); tối đa 3 phút giữ 0,45 s. PO-6: lịch phát `project.schedule` / plan.json `schedule` trên thẻ cuối + màn kết YouTube.
- Sửa sau khi dựng tờ mẫu (2026-11-04): phụ đề nhịp chữ giữ liền cụm từ khoá trong `hl` (không tách "TỎ / RÕ"), không gộp nhịp quá 16 ký tự (không còn rớt dòng).
- **Che mặt / thân trên thì toàn màn hình** (David chốt 2026-11-04): face-position.py coi đầu, cổ, vai, ngực là vùng cấm; không có chỗ trống thì `full: true` + `end` tối đa 4 s trong position.js (layout.js Place vẽ nền + phóng giữa, source.jsx rút thời lượng). Chế độ ghép: `protect-overlay.py` ghi vào protection.js (show.jsx `FullOv`), tiêu đề ghim che đầu thì ẩn. Thử trên Haruku: thẻ hook 1 video và thẻ tiêu đề highlight chuyển thành toàn màn hình, tiêu đề ghim ẩn (che đầu 86/95 mốc).

## 2026-11-04 — TÁI CẤU TRÚC (David: "tách nhỏ để sửa một chỗ")
- Kiến trúc 5 lớp: guidelines · identity · profile (tham số từ hình mẫu, script + khung dựng đọc) · khoi (18 khối, nội dung SKILL.md cũ chuyển nguyên văn vào) · asset-library (một bộ thành phần hình) + standard-samples (check-sample.py). SKILL.md trở thành công thức gọn (thứ tự khối, bảng phụ thuộc, tiêu chí đạt).
- 2 TRẠNG THÁI: cảnh `illus` (single/flow/vs/count/list, nhãn tối đa 3 chữ) ở cả 2 khung dựng; lớp chữ đè người tự vẽ toàn màn hình tối đa 4 s; thẻ/hành động bỏ câu trích dài; tiêu đề ghim tắt (hồ sơ highlight `pinned_title: false`). Thêm 11 biểu tượng. Sao lưu trước tái cấu trúc: `~/.claude/skills/video-production.bak-2026-11-04b`.

## 2026-11-05
- **Thumbnail / ảnh bìa chỉ dùng hình của CHÍNH video đang làm** (David chỉ ra: thumbnail podcast "Mục tiêu và sứ mệnh" lấy mặt từ vlog Miếu Bà Cam nên sai). Podcast không mặt thì nền là khung đồ hoạ của chính podcast; ảnh người nói chỉ khi David gửi riêng cho tập đó. Không đưa "lấy ảnh từ video cũ" thành lựa chọn khi hỏi. Luật ghi ở shared-rules 7, khối 14, podcast SKILL, thumbnail.sh.
- **Nhạc nền theo tuyến nội dung + nhạc nhỏ khi nói** (David: "nhạc nền hơi to… tông chưa phù hợp… phải tự chọn được nhạc theo tuyến nội dung"). Hồ sơ chung `music`: bảng tuyến ứng với bài, `project.route` bắt buộc (render_preview dừng nếu thiếu — bỏ mặc định lively-1); nén theo giọng tương đối (ngưỡng giọng − 14 dB, tỉ lệ 20, nhả 1,5 s): nhạc khi nói 17 thành 30–33 LU dưới giọng. Tuyến kiến thức chờ David tải 1 bài ambient.

## 2026-11-06
- **Podcast: hình phủ khoảng 30% thời lượng**, cân theo nội dung (David, sau khi xem video dài chỉ phủ 12%). Mẫu: `~/Movies/podcast-dji-20261105`, 30 cảnh, 34%.
- **Chuẩn âm lượng chung mọi đầu ra** (David): mức của 3 clip Đi trainer thành hồ sơ chung, thêm `normalize-loudness.py` chạy cuối mỗi lần xuất (khối 09). Màn kết YouTube đổi từ mức nhạc cố định sang mức tính theo giọng.
- `project.sting: false` bỏ tiếng ký hiệu đầu video khi lời vào ngay giây đầu (David chọn cho video dài "Đi trainer").
- **Mẫu ảnh bìa podcast không mặt** (David duyệt sau khi xem 3 bản): nền hoạ tiết, một hình vẽ, tiêu đề ngắn, "DAVID · PODCAST". Bỏ bản micro vì chỉ nói định dạng; bỏ bản liệt kê 3 bước vì lộ giải pháp. `thumbnail.sh` thêm nguồn `-`, `THUMB_HINH`, `THUMB_TAG`.
- **Học từ HyperFrames + Motion Studio, không cài** (David duyệt): bỏ lơ lửng, vòng xoay, quầng nhấp nháy; hiệu ứng ra ngắn hơn hiệu ứng vào; kiểu vào theo ý câu (khối 07). Thêm sơ đồ `build-layers`, `state-change`, `handoff`. Thêm `scripts/review-scenes.mjs` (khối 17) và `scripts/on-screen-text.mjs` (khối 03). Bản trước: `~/.claude/skills/video-production.bak-2026-11-06-hoc-motion`.

## 2026-11-07
- **Điểm nhấn trên người** (David: "mọi video đều phải có motion graphics, nhiều loại, không chỉ toàn màn hình"): cảnh `emphasis` (components/emphasis.jsx) — zoom dồn vào mặt (export-final.py, zoompan theo `faces.js`), làm tối viền, chữ nhấn / biểu tượng cạnh mặt. `emphasis-position.py` tính vị trí mặt (chạy trong face-position.sh, cả khung ngang). Nới luật 2 trạng thái: `emphasis` thuộc TWO_KEEP. soat_canh kiểm cảnh `emphasis`. Vlog / highlight: dùng `zoom` + `pow` sẵn có của khung ghép (đặt `keep: true` để không bị đổi toàn màn hình).
- `apply-cleanup.py`: file DJI có luồng phụ làm ffprobe in thêm dòng thì lấy dòng đầu.
- Màn chốt `cta` có bản khung ngang (action.jsx): ô video 16:9 rộng 56% giữa trên + câu chốt bên dưới (bản dọc làm câu chốt rơi khỏi khung ngang).
- **Chữ trên video là nguyên văn lời David** (David: "không được sáng tạo sai lời chính xác của tôi"): bỏ thẻ tiêu đề mặc định, màn chốt dùng câu David nói cuối video, không số chạy, không bỏ chữ đổi nghĩa. shared-rules 1, khối 06, 08.

## 2026-11-08 · nhạc (vlog The View Vũng Tàu)
- David: "đã tải rất nhiều nhạc để phù hợp với từng nội dung… sao không tự đánh giá để tự ghép nhạc phù hợp". Claude tự chọn nhạc theo tuyến, không hỏi, bỏ câu "nhạc nghe điện tử" (multi-segment-video.md 8).
- Kho nhạc thêm 5 bài từ `~/Music/background-music`: travel-1/2, explore-1/2, sightseeing-1; tuyến mới travel, exploration, sightseeing (`brand-profiles/shared.json`).
- Mức cân từng bài gom về nguồn duy nhất `music.level` (vlog_edl, render_preview, hl_edl, hl_apply); show.jsx ghép tự lấy khi edl không ghi gain; nguyên nhân gốc: edl viết thủ công thiếu gain thì nhạc to gấp đôi.
- vlog-cut-list.py: plan.json `route` chọn bài đoạn sôi, `music: {lively, calm}` chỉ định thủ công.

## 2026-11-08 · dọn file tạm
- David: "cập nhật vào quy trình dọn để lần sau không cần hỏi lại tôi nữa trừ khi vướng vào file đang làm dở của phiên khác". David chốt nên `clean-episode.py --delete` chạy trực tiếp.
- clean-episode.py nhận cả `~/Movies/vlog/<tên>`; tự bỏ qua (⏸, hỏi David) khi có tiến trình chạy trong dự án, kịch bản sửa sau bản cuối, hoặc chưa có bản cuối.

## 2026-11-08 · nhiều người trong khung + người đang nói (David: "tất cả motion graphics không có gì cố định, bố trí tự động cho phù hợp nhất")
- `emphasis-position.py` viết lại: mọi người trong khung (k-means chỗ ngồi, người quay nghiêng vẫn được tính) + người đang nói (pyannote tự chạy
  khi ít nhất 2 người, ghép giọng với miệng). Khoá cũ cx/cy/w/h/l/r chỉ vị trí người đang nói, nên zoom dồn đúng người nói.
- `src/library/person-space.js` (mới): khoảng trống quanh mọi người; chọn chỗ sát người đang nói, chữ nhỏ lại trước khi phải rời người đó.
- emphasis.jsx: bỏ chọn phía theo một mặt; thêm `anchor`. layout.jsx: `person-box` tỉ lệ tự do, không cắt ngang mặt, ô ở phía người ngồi;
  `side-card` co theo khoảng trống, hết chỗ thì thành `person-box`. teaser.py không còn tràn bộ nhớ.
- Nguyên nhân: video phỏng vấn "5 nguyên tắc": thẻ đè mặt khách, ô thu nhỏ cắt mặt khách. David duyệt 7 cảnh mẫu trước khi sửa skill.


## 2026-11-09 · thẻ cạnh mặt xuống dòng cân (app dựng video, bản thử "Sự tập trung")
- Lỗi: chữ trong thẻ `layout` (side-card / ô người + thẻ) tự ngắt ở chỗ vô nghĩa, để một chữ đứng lẻ ("LUYỆN TẬP LẠI THÓI / QUEN").
- Sửa `components/layout.jsx`: `textWrap: 'balance'` (dòng đều nhau) và `whiteSpace: 'pre-line'` (kịch bản đặt `\n` theo cụm nghĩa).
  Dự án cũ muốn áp dụng thì bấm "Cập nhật khung dựng" trong app (hoặc chép lại layout.jsx) rồi render lại cảnh bocuc.

## 2026-11-09 · khung ghép clip (highlight người nói, vlog) — lớp phủ toàn màn hình căn giữa, màn chốt theo luật 4
- Lỗi (app dựng video, thử 2 đoạn ngắn; Claude tự duyệt hình chỉ ra): lớp phủ bị overlay_guard đổi sang toàn màn hình chỉ bị đẩy lên và
  phóng 1,12 nên chữ/biểu tượng sát mép trái, chữ dài tràn khung; pow chia theo từ, không theo cụm; dấu góc highlight lấy tên tập dài
  ("…ĐẾN MỨC KHÔN…"); highlight-cut-list.py luôn lấy câu cuối làm màn chốt (mâu thuẫn với luật 4).
- Sửa: `montage-template/src/show.jsx` thêm CHẾ ĐỘ GIỮA (GiuaCtx) cho pow · chips · nameCard · location khi toàn màn hình — căn giữa trong
  vùng an toàn, không phóng; pow nhận `\n` theo cụm nghĩa và cỡ chữ tự co theo dòng dài nhất; location tự co + textWrap balance.
  `highlight-cut-list.py`: màn chốt chỉ khi có câu `cta` / KEUGOI nguyên văn (không có thì CTA = null, kết ở câu chốt ý và thẻ cuối); dấu góc dùng
  `topic` ngắn của phương án (tối đa 3 chữ) trước tên tập.

## 2026-11-10 · Chữ nhấn dưới cằm đè miệng khi mặt nằm thấp
- Lỗi: video vòng đồng xu (mặt thấp, khung dọc hẹp) — `emphasis.jsx` kẹp ô "dưới cằm" lên trên dải phụ đề thì ô chữ đè miệng/cằm.
- Sửa: `remotion-template/src/components/emphasis.jsx`: khi ô dưới cằm bị kẹp lên quá cằm, đưa ô lên **trên đầu** (dưới dấu góc);
  không đủ chỗ trên đầu thì giữ cách cũ.
- 2026-11-10 · David chốt: video dọc ngắn bỏ thanh thời gian và thẻ cuối, màn chốt trên hình (shared-rules 5); thêm `isShortVertical()` (brand-identity.js), `SHORT_VERTICAL` (progress-bar.js), Cta dọc ngắn trong action.jsx / show.jsx.

## 2026-11-10 · Học từ scroll-page-design: đường cảm xúc, không lặp kiểu cảnh, kiểm cảm nhận (David chốt)
- Lý do: video dễ giống nhau và thiếu một khoảnh khắc người xem nhớ; bộ skill mới kiểm kỹ thuật, chưa kiểm cảm nhận.
- `shared-rules.md` mục 2: **đường cảm xúc và một đỉnh** cho mọi loại video (video dài vẫn không cắt; vlog ghép bỏ đoạn trùng cảm xúc liền nhau; highlight giữ 4 câu).
- Khối 07: cách viết đường cảm xúc trong `scene-plan.md`; **không hai cảnh cùng kiểu liền nhau**, không con số tối thiểu, ngoại lệ vẽ tiếp `tu_buoc`.
- Khối 17: **kiểm cảm nhận** (Claude tự làm, xem với góc nhìn mới rồi so đường dự định, lệch thì sửa cảnh), ghi `checks/impression-check.md`.
- `review-scenes.mjs`: thêm P2 "cùng kiểu với cảnh liền trước". Thử trên episode-five-money-principles (4), episode-becoming-a-trainer (16), vlog the-view-vung-tau (1); công cụ báo đúng.
- Không lấy: tạo ảnh AI, phỏng vấn 8 câu, con số "ít nhất 4 kiểu" (mâu thuẫn với "bố cục tự cân").

## 2026-11-10 · Thẩm mỹ chỉ giữ chữ ký nhận diện + học Ali Abdaal / Joseph Video Editing (David chốt)
- David: thẩm mỹ chỉ cần người xem nhận ra mọi video là của cùng một người; sáng tạo theo nội dung thì thoải mái; học càng nhiều tài nguyên càng tốt.
  Vì vậy ý này được ghi vào `asset-library/shared-identity.md` mục 0 "Chữ ký nhận diện" (bộ nhận diện chung, cam nhấn, HEAD/BODY); sửa shared-rules §0, khối 07, layout-design README, analyze-reference-video, BoCuc, rieng.
- Thành phần mới (có code): `chusau` (chữ sau người, `bong` bóng người) + `scripts/tach_nguoi.{swift,py}` (Vision tách người từng khung thì public/nguoi/<id>/, src/nguoi.js);
  `layout` `contents`, `progress`, `beside-person`; `backgroundStyle: 'blurred-person'|'grain'` (lib/scene-background.jsx, FullShell/Illus/Diagram); `*từ*` font phụ NHAN = Playfair Display nghiêng (file font trong asset-library/font, lib/emphasis-fonts.css — không cần cài gói; kiểm mẫu chuẩn bắt lỗi khi còn dùng gói npm).
- Place / TWO_KEEP / face_place / nhan_place nhận 'chusau'; soat_canh: P0 chưa tách người / thiếu khung, P1 chữ sau người > 6 chữ, bỏ dấu * khi đếm chữ.
- Lỗi đã gặp khi thử: lớp chusau bị Place thu nhỏ như lớp phủ nên người nhân đôi lệch; sửa bằng cách để nguyên khung. Chữ dòng 2 bị thân người che nên đáy khối chữ ngang mắt, thêm `height`.
- Kiểm tra không làm hỏng phần cũ: 10 cảnh cũ ngang + dọc trùng từng điểm ảnh với skill trước khi sửa. Phiếu: `layout-design/reference-sources/ali-joseph-2026-11-10.md`.

## 2026-11-10 · Gỡ chữ sau người + bóng người; luật "hiểu hơn cầu kì" (David chốt)
- David xem ảnh thử: "hiệu ứng chữ sau người là không cần, nhiều hiệu ứng quá là bị rối, nhìn ảnh toàn lỗi". Claude gỡ `ChuSau.jsx`, `tach_nguoi.{swift,py}`,
  `people.js` và mọi chỗ nhắc (layout, Root, face_place, nhan_place, soat_canh, layout, khối 07/17, shared-identity). Giữ: contents, progress, beside-person, phong, `*từ*`.
- David: "học nhiều là để ứng dụng cho phù hợp với tuỳ mỗi loại nội dung chứ không cần nhét hết vào cùng 1 video… quan trọng nhất là truyền tải cho người xem hiểu chứ không phải cầu kì".
  Vì vậy thêm shared-rules §0 "Hiểu hơn cầu kì"; khối 07 nới luật không lặp (giữ cùng kiểu được khi giúp dễ theo); khối 17 thêm câu soát "video có rối không".

## 2026-11-10 · Sửa 2 lỗi code lộ khi dựng đoạn thử tái bản 1 (David chọn cách sửa)
- `render-layers.mjs` dừng ở bước thẻ cuối trên Node 24: `end-screen.js` kéo `progress-bar.js`, file này nạp `profile.json` không có `with {type: 'json'}` (ERR_IMPORT_ATTRIBUTE_MISSING) và nạp `./podcast-frame` thiếu đuôi `.js`.
  Chỉ sửa `progress-bar.js` (file duy nhất Node dùng tới; các `.jsx` nạp json chỉ chạy trong bundle nên giữ nguyên). Đã thử: `with` chạy được cả Node lẫn webpack của Remotion.
- `normalize-loudness.py` ra −14,8 LUFS khi render_preview tự gọi: bộ chặn đỉnh làm bài nhỏ đi sau khi kéo mức. Nay công cụ đo lại bản ra, bù phần thiếu, xuất lại TỪ BẢN TRƯỚC KHI CHỈNH (không nén AAC chồng), tối đa 3 lượt.
- Thử trên `episode-thu-tai-ban-video-1/2-full-version`: render-layers.mjs chạy trọn (có end-card), bản cuối từ −17,2 lên −14,2 LUFS, đỉnh −1,5 dBTP, 2 lượt, ngay lần đầu.
- 2026-11-12 · David góp ý video giao dịch hàng hoá: "nhân vật chiếm rất ít không gian, đây là video chia sẻ thông tin kiến thức… nên đưa nhân vật vào khung và phần còn lại để bảng hiển thị nội dung thông tin và các hình ảnh"; "bạn vẫn chưa chọn được thể loại phù hợp với nội dung". Claude đã giữ khung gốc dù công cụ báo DÀY THÔNG TIN (215 chữ/phút). Claude sửa `layout-design/selection-guide.md` bước 2–3 (video kiến thức có người chiếm dưới khoảng 50 % khung thì dùng khung chủ thể quanh người kèm bảng; công cụ báo dày thì không tự bỏ bảng) và gợi ý trong `diagnosis.py`. Cùng lần: bỏ mọi nền đen mờ sau chữ (thẻ cạnh người, chữ nhấn `emphasis`, phụ đề, thanh thời gian, dải tối sau lớp phủ) nên dùng nền sẫm đặc `C.card` / `C.background`; dấu góc DAVID có ô nền sẫm đặc (David: "chữ trắng trên nền sáng thì đâu có thấy").
- 2026-11-13 · David xem bản render 2 episode-commodity-trading: "bỏ hiệu ứng zoom ra zoom vào, không thẩm mỹ" nên bỏ zoom ở mọi loại video (export-final.py, emphasis.jsx, vlog-cut-list.py, montage show.jsx, highlight-cut-list.py, cut-highlights.py; tài liệu khối 07, scene-design, layout, shared-rules, cat-highlight). "Ảnh vuông mà khung chữ nhật thừa ra ngoài" nên màn chốt (Cta, action.jsx) có khung chủ thể thì chỉ cắt đúng ô người, cùng tỉ lệ, ô trượt từ chỗ cũ vào giữa.
- 2026-11-13 · David: "nhiều hình ảnh để mô tả hơn, chỉ lấy tại Việt Nam, liên quan người Việt Nam" nên Claude sửa shared-rules (ảnh thật nhiều hơn, chỉ ảnh Việt Nam, không có thì biểu tượng vẽ); `openverse-image-library.py` tự thêm "Vietnam" vào từ khoá; thêm biểu tượng `gold-bars` (thỏi kim loại); bỏ zoom chậm trên ảnh (Diagram `kb`). Bỏ cổng 1, cổng 2: làm liên tục tới hết, có góp ý thì render lại toàn bộ; trang xem kết quả `automation/results-viewer.py` (localhost:8765, chỉ đọc Drive deliverables). `cut-highlights.py` tự tạo thư mục `cuts/`.
- 2026-11-19 · David: video nào cũng một kiểu thẩm mỹ, bố cục; "mọi lựa chọn đều phải được tự động setup phù hợp với nội dung của tài nguyên nguồn" (duyệt đường A) nên chọn mẫu theo nguồn (nhiều file cùng buổi nói thì nối, mẫu 1 video); selection-guide.md bước 0 và 2b (thẩm mỹ); cổng chặn render trong render-layers.mjs / export-show.mjs (review-scenes: chưa chẩn đoán, chỉ một kiểu thì là P0); diagnosis.py đọc mẫu ghép + tín hiệu so sánh, nhân quả, thẩm mỹ; highlight-cut-list.py ghi style-suggestions.md; mẫu ghép có nền `backgroundStyle: 'grain'`; sửa review-scenes tính sai độ dài mẫu ghép (chia FPS hai lần).
- 2026-11-19 · Lỗi đợt marketing: phụ đề lệch tới 14 s nên dùng `check-caption-sync.py` trước render (khối 03, 17) · whisper ảo giác ở quán ồn nên chép theo phân đoạn, bản gốc trước (khối 01) · điểm cắt theo mốc từ cụt chữ nên dùng `break-points.py` (khối 02, 13) · đoán người nói sai khi hai người ngồi xa nên dùng khung cố định + follow (khối 04) · `trim=` trên nguồn dài chậm nên dùng `-ss` từng đoạn (khối 02) · stills.mjs lỗi để lại thư mục tạm nên dùng try/finally, bỏ mốc quá độ dài · bảng thời gian render thật (khối 17).
- 2026-11-20 · Học kênh MagentX (David duyệt "đồng ý hết"): `layout` thêm `right-or-wrong`, `top-bottom`, `circle-box`, `question`, `side-card` `number`; phụ đề dọc ngắn `hl` "^" là từ khoá to; `review-scenes.mjs` báo P1 khi kiểu học mới thiếu dấu hiệu trong Chẩn đoán. Kiểm tra: phần cũ SSIM 1,000 (10/10) cả hai khung.
- 2026-11-20 · David: học phải thành "tư duy logic về việc xây dựng video chứ không phải áp dụng code máy móc"; "khi không có claude mà chỉ cần dựa vào các file thì máy nào cũng có thể dùng bất kì ai nào để làm ra được video" (máy Windows chỉ có GitHub). Phỏng vấn `projects/interviews/2026-11-20-video-editing-thinking.md`, đợt 1: tầng `layout-design/viewer-needs.md` (loại nội dung, 12 nguyên lý Mayer và 4 nguyên lý ngoài Mayer), `selection-guide.md` viết lại theo nguyên lý (bỏ các câu trích, ngày trong bản luật: lời 19/11 "mọi lựa chọn đều phải được tự động setup…" và 20/11 "motion graphics ngày càng thể hiện rõ… tinh gọn" ghi ở đây), `review-scenes.mjs` chặn khi thiếu `Loại:` / `Cần:` (dự án cũ không có `request.md` chỉ nhắc), `request.md` và `added-images/` tạo sẵn trong dự án mới, ảnh mẫu từng kiểu.
- 2026-11-20 · Đợt 2 tư duy dựng video. David: "không cần dựa trên những nội dung tôi nói, mà hãy dựa trên những hình mẫu đã rất thành công của cùng thể loại" nên Claude đo 23 kênh, David đồng ý 8 hình mẫu, rồi Claude viết `layout-design/solved-cases.md` (19 trường hợp) và `layout-design/quiz/` (10 đoạn, `grade.py`, đạt ít nhất 8/10).
- 2026-11-24 · Rà soát để máy mới (Windows qua WSL) làm đúng chỉ từ GitHub (David duyệt 4 phần): tên script cũ trong tài liệu và ghi chú đổi sang tên thật (render_preview → export-final.py, clean_apply → apply-cleanup.py, rekhung-* → analyze-reframe.sh + reframe-plan.py…); teaser một ngưỡng > 10 phút; đỉnh âm −1,5 dB; mẫu scenes.js bỏ chữ "thẻ tít bắt buộc"; ghép vlog ghi rõ bước diagnosis.py; khối 05 ghi rõ code vẫn tự chuyển toàn màn hình (chưa đổi code, chờ David quyết định trên Mac); drive-shared.sh dò thêm Drive kiểu phản chiếu + câu hướng dẫn khi thiếu Drive; check-environment.sh cảnh báo thiếu Drive.
- 2026-11-26 · David góp ý trên thẻ liệt kê (tập AI sản xuất video): "các dòng như thế này cần có khoảng cách trên dưới giữa các ý, chữ đầu cần viết hoa, gạch đầu dòng để rõ ý khi trình bày" nên thêm luật ở `shared-rules.md` mục 4, sửa mẫu `layout.jsx` (thẻ chữ) và `custom/soft-emphasis.jsx`. Cùng ngày: `hallucinated-transcript.py` tự bỏ câu bịa ở đuôi không lời (tối đa 1,5 s) thay vì dừng quy trình.
- 2026-11-26 · David yêu cầu bảo đảm máy Windows đủ quyền với Drive khi làm từ xa: thêm `drive-upload.py` để lệnh giao kết quả chỉ báo hoàn thành khi từng tệp đã lên mây (mã thật, dung lượng, MD5).
- 2026-11-26 · David thấy đường `rclone` phức tạp, chọn "cứ để đăng nhập drive nhưng không đồng bộ về máy này": bỏ `rclone` và `ket-noi-drive.*`; `ready-to-post.sh`, `save-to-drive.sh` chép bằng robocopy từ phía Windows, Ubuntu không gắn ổ Drive. Hai dòng dưới về đường tải lên và việc không dùng ổ Drive là cách cũ.
- 2026-11-26 · David hay làm việc từ xa, cần máy Windows đưa đủ kết quả lên Drive; duyệt đường tải lên bằng `rclone` (quyền `drive.file`, thư mục `thanh-pham-may-windows/`), thêm `ket-noi-drive.sh`. `save-to-drive.sh` dùng `${1:a}` vì dự án trên máy này là đường dẫn tắt sang ổ D.
- 2026-11-26 · David: không đồng bộ Drive vào ổ G trên máy Windows; Drive chỉ để tải video gốc về hoặc tải lên. `drive-shared.sh` ngoài Mac không tự tìm ổ Drive nữa, `ready-to-post.sh` giữ kết quả trên máy; luật ở `projects/drive-storage.md` mục "Máy Windows". Việc mở lại ứng dụng Google Drive ghi ở dòng dưới là làm sai, không lặp lại.
- 2026-11-26 · Video cho xem màn hình máy tính lộ link thư mục Drive và tên phiên làm việc nên thêm `blur-private-areas.py` và mục làm mờ ở khối 05. Ổ Drive trong WSL mất kết nối giữa việc (ứng dụng Google Drive tắt): mở lại ứng dụng, đóng gói trong WSL rồi chép bằng `robocopy` từ phía Windows (thư mục thật của `~/Movies/ready-to-post` là ổ D), so khớp từng tệp, không cần khởi động lại WSL.
- 2026-11-27 · David: "từ các đoạn trong tất cả các video gốc lấy ra từng đoạn nội dung phù hợp với từng cảnh hiệu ứng… để tôi thấy được hết mọi hiệu ứng" (chọn tải thêm nguồn từ Drive). Thêm lá B15 `layout-design/effect-library-from-source-videos.md`, script `scripts/combine-effect-library-segments.py` (ghép đoạn, đổi mốc cảnh, bảng mốc), 10 cảnh `drawing` từ mẫu Sang Huỳnh và mã gốc aislop trong `custom/sang-huynh-sample.jsx` (ToaNhanh, HoiTu, SoVang, SoiSang, GoLenh, HangThe, HaiThe, TheChao, NguoiTrongThe, TheDocToi); `render-layers.mjs` giảm luồng cho cảnh `drawing` có chiếu video gốc. Phiếu Sang Huỳnh có mục "Đo để dựng"; câu "màu kem / đỏ cam không dùng" viết lại cho khớp mục 4a (chỉ dựng thường).
- 2026-11-27 · Lỗi tìm được khi dựng bản xem đủ kho hiệu ứng: `face-position.py` cho lớp phủ khung dọc lên tới 210 px nên chữ động đè dấu góc ● DAVID (228–292 px) — nay đặt từ `TOP_PHU` = 308 px. Ghi ở lá B15 các kiểu cũ chỉ dọc (`lower`, `kinetic`, `converge`, `action`) và cách đưa `illus` / `diagram` vào `person-box` theo luật giữ hình gốc.

- 2026-11-30 · Gắn cảnh với đoạn ý và mốc chạy thật, buộc thử cách khác khi bố cục lặp qua nhiều ý, dùng chung bằng chứng duyệt MP4 cho podcast và video tự quay. Lý do: David gặp nhiều video lặp cách dựng hoặc hiệu ứng lệch ý, dù kho đã có mẫu.

- 2026-11-30 · Trả mã thành công khi bước định vị lớp phủ dọc bỏ qua đúng chủ đích trên khung ngang. Lượt dựng lại Clip A đã dò mặt đủ nhưng bị dừng vì mã thoát lỗi ở nhánh này.

- 2026-11-30 · Câu đắt cho phép chỉnh cỡ chữ và khoảng đệm riêng theo cảnh. Clip A giảm chữ ở câu chốt và tăng khoảng đệm vì David thấy chữ chiếm quá nhiều phần hộp.

- 2026-11-30 · Bước lựa chọn hiệu ứng yêu cầu mẫu đúng khung xuất; cổng dựng chặn hộp câu đắt và thẻ tên The Diary Of A CEO ngoài khung dọc. Lý do: Clip A ngang đã dùng nhầm giao diện đo từ Short dọc i2EyQ1eo6O0.

- 2026-11-30 · Bố cục thu khung toàn cảnh giữ hình rõ ở điểm vào và ra, chữ chỉ hiện khi khung hình đã nhường chỗ. Lý do: dải khung Clip A cho thấy mờ chồng mặt khi chuyển và David thấy mặt bị che.

- 2026-11-30 · Tăng thời gian chờ Chromium tải cảnh lên 60 giây. Lượt dựng Trước khi giúp vượt giới hạn mặc định 28 giây; chụp lại và xuất đúng quy trình đã đạt.

- 2026-11-30 · Thumbnail video ngang: ChatGPT tạo từ khung hình thật của chính video, kiểu ảnh bìa video ngắn Sang Huỳnh (một hộp tối, dòng dẫn nhỏ, dòng chính tối đa năm chữ màu nhấn); bỏ viền chữ đen dày, dấu DAVID, ba tầng chữ, số khổng lồ, nhãn series; `thumbnail.sh` thành bản dự phòng cùng kiểu; thêm tiêu chuẩn đóng gói chung cho tiêu đề, mô tả, chữ trên thumbnail. Lý do: David chê thumbnail cũ "quá xấu", thấy ChatGPT tạo ảnh tốt hơn; David xác nhận hai lần ("Đổi theo hướng mới", "Xác nhận").
- 2026-11-30 (bổ sung): đọc thêm ba video Aprilynne Alter (`KE4zqD0ONDI`, `CUft-1LV34Y`, `6YiBI17oICI`) theo câu hỏi của David "không học được từ các nội dung kênh về tiêu đề đặt thumnail sao cho thu hút à?"; tiêu chuẩn đóng gói thêm bước câu hỏi và cảm xúc, hình tham khảo, chữ ở một phần ba phía trên (bài kiểm năm mươi phần trăm), ba phương án chữ, cách tìm cụm từ khoá cho tiêu đề; bản dự phòng `thumbnail.sh` đổi mặc định THUMB_TOP từ 240 thành 90.
- 2026-11-30 · Thumbnail và tiêu đề được sáng tạo: chữ trên thumbnail và tiêu đề là phần đóng gói, được viết lại cho gợi tò mò hoặc cảm xúc nhưng chỉ nói điều có trong video (thêm vào luật video đúng nguyên văn lời David trong `AGENTS.md`); mỗi thumbnail bắt đầu từ một câu hỏi và một cảm xúc; bố cục chọn theo ý tưởng, được thêm mũi tên, vòng khoanh, cảnh nền, chia khung; kiểu hộp tối Sang Huỳnh chỉ là một lựa chọn. Lý do: David thấy thumbnail và tiêu đề "không có sự chú ý nào cả", hỏi có điều nào trong skill không cho sáng tạo; chẩn đoán ra ba điều chặn (chữ phải nguyên văn, khuôn hộp cố định, cấm mũi tên); David xác nhận hai lần ("Đổi theo đề xuất", "Xác nhận"). Mẫu thử: video HDBank, hai phương án "HỌ ĐÃ CHỌN AI" và "CÒN MÌNH THÌ SAO?".
- 2026-12-01 · Luật video đúng lời David (đổi tên từ "luật video đúng nguyên văn lời David"): phụ đề và màn chốt lấy nguyên văn từ chính lời David nói; chữ đồ hoạ khác trên video (thẻ chữ, điểm nhấn, chữ trong hình động) được viết gọn như các kênh YouTube hình mẫu, nhưng phải trọn một ý, đọc riêng vẫn hiểu, và chỉ nói điều David đã nói ở đúng đoạn đó: không thêm ý, không đổi nghĩa, không ghép các chữ rời rạc. Đã sửa `AGENTS.md`, `shared-rules.md` mục 1 "Nội dung", ghi nhớ `video-verbatim-text` và mọi skill, khối, chú thích mã chép luật cũ; thẻ tiêu đề clip nổi bật đổi từ "cụm then chốt nhất nguyên văn" sang "ý then chốt nhất viết gọn, trọn ý". Lý do: video sự kiện HDBank có thẻ chữ mở đầu ghép "tập đoàn lớn / công nghệ và AI" từ câu "tập đoàn lớn và công ty lớn cũng tập trung rất mạnh vào công nghệ và AI": vừa thiếu vừa khó hiểu. David: "cứ học từ các youtube về việc hiển thị motion, nếu không trích nguyên văn thì cũng được nhưng cần trọn vẹn ý"; David xác nhận hai lần ngày 01/12/2026.
