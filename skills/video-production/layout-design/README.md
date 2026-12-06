---
description: "Lớp trình bày video: tiêu chí gốc để học mọi loại video mới, giữ chữ ký nhận diện."
---

# Lớp trình bày — khung gốc để học mọi loại video mới

File này là **tiêu chí gốc**: dù học thêm loại video nào, mọi thứ học được đều đi qua đây, để kiến thức ngày càng phong phú trong khi người xem vẫn nhận ra video của David.

## 1. Tài nguyên nhận diện và tài nguyên sáng tạo

| Lớp | Gồm | Ở đâu | Khi học video mẫu |
|---|---|---|---|
| **Bộ nhận diện chung** | một bộ lấy từ hình mẫu Sang Huỳnh cho mọi hiệu ứng và thành phần cố định: màu (ba biến thể tối, sáng kem, thẻ sáng), font Barlow Condensed và Be Vietnam Pro, nét, bo góc, bóng, nền; nhạc kênh | `asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho", `design-tokens.js`, `brand.json` | Không đổi theo mẫu; số đo màu và font của mẫu chỉ là tư liệu. Ngoại lệ duy nhất: clip sự kiện không lời dùng biến thể vàng kim `event-gold` (`shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho") |
| **Phần học từ mẫu** | bố cục, vị trí so với người, thứ tự thông tin hiện ra, cách nối cảnh, chuyển động, nhịp, chỗ đặt hiệu ứng âm thanh — đúng như mẫu, không thêm | thư mục này + `layout.jsx`, `asset-library/` | **Chỉ thêm từ mẫu.** Mỗi điều học được viết lại một lần trong kho theo bộ nhận diện chung, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng; khi dựng Claude chỉ chọn mục đã duyệt hợp nội dung |

Học càng nhiều thì càng có nhiều tài nguyên để chọn; khi dựng, người dựng chọn các cách thể hiện theo nội dung (`shared-rules.md` mục 0 "Kim chỉ nam", hiểu hơn cầu kì).

## 2. Thước đo duy nhất: hợp nội dung, người xem dễ nhận

- **Không có con số bắt buộc** về bố cục, ví dụ độ dài cảnh, tỷ lệ mặt / đồ hoạ, số cảnh, số chữ nhãn. Mỗi đoạn, Claude tự hỏi:
  1. Đoạn này người xem cần **thấy người** (cảm xúc, chuyện kể, lời mời) hay cần **thấy ý** (giải thích, bước, so sánh, con số)?
  2. Ý này **dài hay ngắn**? Nếu dài và nhiều bước, nội dung cần chiếm chỗ lâu hơn.
  3. Khung này **còn chỗ** không? Ngang có nhiều chỗ; dọc thì xem trên điện thoại.
  4. **Ngay trước và ngay sau** là gì? Tránh lặp một bố cục quá lâu, và nối cảnh cho liền mạch.
- **Video ngang:** tự do bố trí, nhiều chỗ để người và nội dung cùng hiện.
- **Video dọc:** người xem dùng điện thoại, nên **mỗi lúc chỉ hiện ít thứ**. Mỗi lúc một điểm nhìn chính và chữ to vừa đọc kịp.
- Con số còn trong hồ sơ là **thẩm mỹ** (nhịp hiện / ẩn, cỡ phụ đề) và **kỹ thuật** (âm lượng −14 LUFS, nhạc thấp hơn giọng khoảng 23 dB, màn kết YouTube). Đây không phải luật bố cục.

## 3. Luật bắt buộc vẫn giữ (không phải con số)

- Không che mặt người nói. Thu người vào ô bo góc không tính là che.
- Chữ trên màn hình **đúng lời David** (`shared-rules.md` mục 1 "Nội dung"): phụ đề và màn chốt nguyên văn; thẻ chữ, điểm nhấn, chữ trong hình động viết gọn, trọn ý, chỉ nói điều David đã nói ở đúng đoạn đó; không thêm ý, không bỏ chữ làm đổi nghĩa, không ghép chữ rời rạc.
- Phụ đề luôn chạy. Không ghi chú kỹ thuật trên hình.
- Chuẩn âm lượng chung (khối 09).
- Với vài video đầu tiên dùng bố cục mới, Claude chụp đủ lớp để tự rà soát kỹ trước khi render (`checks/stills.jpg`).

## 4. Quy trình học một video mẫu mới

Học là **bổ sung** (`rule-learning-is-additive`; trục `knowledge-base/knowledge-axis.md`: nguồn mới vào kho / tầng 3 (dữ liệu) trước): không xoá, không sửa nghĩa phần đã có. Skill `analyze-reference-video` tự kích hoạt khi David gửi video và nói "học cái này"; skill đó chỉ trỏ về đây.

Bước nhẹ (1–3): khi tới các bước đó, Claude nhắc một dòng để David tự đổi sang mô hình chi phí thấp hơn; Claude không tự đổi.

1. **Lấy mẫu** *(bước nhẹ)*: khi David gửi file thì dùng file đó. Khi chỉ có link thì tải bản 720p **chỉ để học** vào thư mục tạm (không đưa lên repo, **học xong thì xoá**), đọc mô tả và danh sách chương (`yt-dlp --dump-json`).
2. **Cắt khung** *(bước nhẹ)*: bảng khung theo nhịp 1,5–3 s (`ffmpeg … fps=1/2,scale=480:-1,tile=4x4`) ở đoạn mở đầu và đoạn đúng loại cần học.
3. **Nghe** *(bước nhẹ)*: vẽ phổ âm (`showspectrumpic`) để thấy chỗ có tiếng hiệu ứng, nhạc nền, nốt chuyển chương.
4. **Rút ra cách kể và thẩm mỹ:** xem hình mẫu tổ chức cả khung, hướng mắt, thay đổi nhịp và tạo cảm xúc như thế nào. Ghi nguồn, điều kiện dùng và một cách chuyển thể sang tư liệu của David. Đưa cả nguyên lý và kỹ thuật có tác dụng thẩm mỹ vào kho.
5. **Phiếu học** (Claude điền, báo David) (mẫu ở `learning-sheet-template.md`): học được gì, dùng cho loại video nào, thêm thành phần nào, mỗi thành phần đối chiếu với các quy tắc chặn đã có thế nào. Không có cổng hỏi: điểm cần chọn thì Claude tự chọn theo nội dung và ghi "đã chọn X vì Y" trong phiếu học (skill học từ video mẫu `analyze-reference-video`, bước 2); riêng màu chủ đạo và chữ ký nhận diện thì chờ David duyệt.
   **Claude sửa skill luôn, báo David; liên quan tới màu chủ đạo, chữ ký nhận diện thì chờ "duyệt" (điểm duyệt thông tin về David).**
6. **Ghi vào kho** (kho là thực đơn, không phải luật). Khi điều học được làm **đổi luật**, Claude sửa trực tiếp câu luật đó, ghi lý do vào sổ (thoi-quen mục 4 "Quy trình học một video mẫu mới"), không thêm câu chồng lên.
   **Cách ghi kho:** một file `reference-sources/<source-name>-<ngay>.md` kể học gì từ đâu. Mỗi cách mới thêm một dòng ở `layout.md` hoặc `audio.md`, ghi rõ "đã có code" hay "chưa có code", **thêm vào dòng "Đã học" của nguyên lý ở `viewer-needs.md` và một dòng "dạng câu / hình thì cách thể hiện" dưới đúng nguyên lý ở bảng 4c của `selection-guide.md`** (cách nào không có dòng ở đó thì không bao giờ được chọn). Không xoá, không sửa nghĩa dòng cũ.
7. **Viết code khi cần:** thêm `variant` mới trong `edit-video-by-style/assets/remotion-template/src/components/layout.jsx` (màu nhấn và font lấy từ `COLORS`, `HEAD`, `BODY`; hình động dùng `ease`, `popSpring`, `Illustration`, `Diagram`, `Icon` hoặc `asset-library/motion.js`). Vị trí lấy từ hằng số chung (`SAFE`, `BRAND_TOP`/`BRAND_BOT`, `PODCAST_FRAME`, `CAPTION_HEIGHT`), **không viết số vị trí riêng**.
8. **Kiểm tra không làm hỏng phần cũ** (bắt buộc trước khi dùng vào video thật):
   - Thành phần mới phải qua đủ các quy tắc chặn đã có: không che mặt · không đè phụ đề · nằm dưới dấu góc · trên thanh thời gian · trong vùng an toàn · chữ tiếng Việt đủ dấu, không chồng dòng · chữ đúng lời David.
   - Chụp thử **đủ lớp** (cảnh + `captions@<giây>` có dấu góc, phụ đề, thanh thời gian) ở **cả khung ngang lẫn dọc**, trên ít nhất một dự án cũ đã duyệt. So với ảnh trước khi thêm: phần cũ phải giữ nguyên.
   - Chạy `review-scenes.mjs` và `python3 -I ../standard-samples/check-sample.py` (mẫu chuẩn); nếu có lệch thì sửa thành phần mới, không sửa phần cũ cho vừa.
9. **Xoá file mẫu đã tải**, **đẩy lên GitHub** và báo David: thêm gì, đã kiểm gì, chưa kiểm gì.
10. **Không chép công cụ của nguồn** (HyperFrames…): giữ Remotion, chỉ học ý (`video-app-kit`).

## 4a. Tái dựng theo đúng video mẫu

Dùng chế độ này khi David yêu cầu bản gốc bám sát mẫu hoặc muốn xem đủ những hiệu ứng đã học. Bản thử lấy bố cục, thứ tự hiện, chuyển động và nhịp của từng mẫu làm chuẩn; màu, font, nét, bo góc, bóng, nền vẫn theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`../asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"). Góp ý cho các cảnh cụ thể được áp dụng vào lần chỉnh cảnh sau khi có bản đối chiếu.

1. **Kiểm kê từ video mẫu.** Mở toàn bộ phạm vi video đã xác định, ghi từng kiểu chuyển động riêng theo liên kết hoặc file, mốc vào, mốc chính và mốc ra. Lần lặp dùng chung mã nếu cấu tạo và cách dùng giống nhau. Khi thay đổi kết cấu, hành vi hoặc tình huống dùng thì ghi biến thể riêng. Ghi rõ phạm vi chưa xem. Các mục chỉ thấy trong phiếu cũ hoặc bộ template cần nối lại đúng mốc trong video mẫu trước khi tính là đã đối chiếu.
2. **Đo những gì cần dựng.** Đo vị trí theo tỷ lệ khung, điểm neo, tỷ lệ và vùng cắt, thứ tự lớp, độ mờ, quỹ đạo, tốc độ và mốc tiếng. Màu, chữ, bo góc, viền, bóng của mẫu ghi làm tư liệu, không dùng để vẽ. Ghi trạng thái trước, giữa và sau chuyển động. Dùng mã gốc do tác giả cung cấp nếu khớp với đoạn mẫu và chạy được, rồi đổi phần thẩm mỹ sang token của bộ nhận diện chung. Nếu tự dựng, giữ các đặc điểm bố cục và chuyển động quan sát được và khai báo chi tiết nào chưa xác định hoặc thay thế do tiếng Việt, tư liệu và tỷ lệ khung khác.
3. **Chọn cảnh từ tư liệu gốc.** Rà các video được phép dùng theo lời và hình. Với mỗi hiệu ứng, lưu điều kiện bắt buộc, dấu hiệu trong lời hoặc hình, trường hợp loại, và thời điểm bắt đầu hiệu ứng so với dấu hiệu trong mẫu. Chọn cảnh đáp ứng đầy đủ, lấy mốc từ âm thanh và hình của đúng file sẽ ghép. Ví dụ, phóng một đường dẫn khi đường dẫn thật đang hiện và được nhắc đến. Mở sơ đồ theo nhánh khi lời thực sự phân các ý cùng cấp. Thu người vào khung khi thông tin chính đã chuyển sang đồ họa và hình thu vẫn đọc được. Thẻ đối chiếu cần hai vế có quan hệ rõ ràng. Nếu hiệu ứng cần đối tượng hay dữ kiện không có, tiếp tục tìm ở nguồn khác được phép dùng.
4. **Dựng bản thử có hình và tiếng nguồn.** Dùng nguyên tắc giữ hình ở [quy tắc chung, mục 4](../shared-rules.md#4-hình). Giữ bố cục, thứ tự hiện, nhịp và chuyển động riêng của mẫu; vẽ theo bộ nhận diện chung. Nếu mẫu dùng đồ họa toàn màn hình, chuyển đồ họa sang vùng riêng có đủ diện tích để hình gốc vẫn chạy. Giữ toàn khung đồ họa khi đoạn số liệu khó hiểu cần thêm diện tích đọc. Đưa ảnh, video và nội dung thật của cảnh vào đúng vai trò của mẫu. Khi lời hoặc hình của nguồn kích hoạt hiệu ứng, giữ quan hệ trước, cùng lúc hoặc sau như đã đo ở mẫu. Cảnh có nhiều nhánh thì neo từng nhánh vào cụm lời riêng. Lưu đường dẫn gốc, đoạn chọn và mốc kích hoạt vào kế hoạch cảnh.
5. **Kiểm bản xuất và độ phủ.** Xem đoạn mẫu và bản xuất từ khung trước chuyển động đến lúc ra, kiểm tiếng Việt, mạch lời, khả năng nhìn chủ thể và độ đọc. Với mỗi mục kho, ghi mốc trong video bàn giao nếu đã ghép và kiểm. Mục còn thiếu ghi cụ thể là chưa lấy được mẫu, chưa tìm thấy cảnh đủ điều kiện, chưa dựng hay chưa kiểm. Chỉ kết luận đã đủ khi phạm vi mẫu đã được xem hết và mọi hiệu ứng trong phạm vi đó có cảnh ghép phù hợp đã kiểm trên bản xuất. Khi người dùng chỉ yêu cầu video trên máy, lưu video và bảng mốc cục bộ.

6. **Khóa bản dựng để chạy lại.** Lưu mã cảnh, mốc, thứ tự chương, tỉ lệ, tài nguyên và phiên bản công cụ cùng một lệnh xuất. Cùng nguồn thì dùng lại chính mã dựng và phông đã khóa. Đối chiếu vân tay của luồng hình và tiếng đã giải mã trên một lần kết xuất mới. Nếu khác môi trường mã hóa, kiểm cả mốc và các khung đại diện trước khi xác nhận hai bản khớp. Xem [cách mở lại trên Claude Code](../../../setup-guide.md#dựng-lại-một-bản-đối-chiếu-motion-graphics).

## 5. Dùng khi dựng

- Trước khi viết kịch bản cảnh: lập luận theo **`viewer-needs.md`** rồi làm các bước của **`selection-guide.md`** (`diagnosis.py`), kết hợp 4 câu hỏi ở mục 2.
  Mỗi cảnh một dòng `Cần · Vì · Làm` trong `scene-plan.md` của dự án.
- Danh mục là **kho để chọn**, không phải công thức. Một video có thể chỉ dùng hai kiểu, cũng có thể dùng năm kiểu, tuỳ nội dung.

## Các file

| File | Nội dung |
|---|---|
| [viewer-needs.md](viewer-needs.md) | **điểm vào tư duy**: loại nội dung → cái khó của người xem → nguyên lý (12 nguyên lý Mayer + 4 ngoài Mayer) |
| [principles.json](principles.json) | tên loại / nguyên lý hợp lệ (công cụ kiểm tra đọc) |
| [solved-cases.md](solved-cases.md) | 19 trường hợp giải từ 8 hình mẫu thành công cùng thể loại (số liệu đo) |
| [quiz/](quiz/README.md) | bài kiểm suy luận 10 đoạn + công cụ chấm, chạy khi có thiết bị mới / đổi luật |
| [selection-guide.md](selection-guide.md) | **các bước tự chọn** + kho cách thể hiện xếp theo nguyên lý |
| [layout.md](layout.md) | danh mục bố cục: dùng khi nào, viết thế nào, có code chưa |
| [audio.md](audio.md) | cách đặt tiếng hiệu ứng / nhạc theo bố cục |
| [reference-sources/](reference-sources/) | mỗi nguồn đã học một file: học gì, ở phút nào |
| [learning-sheet-template.md](learning-sheet-template.md) | mẫu phiếu học Claude điền trước khi sửa skill |
| [effect-library-from-source-videos.md](effect-library-from-source-videos.md) | quy trình dựng bản xem kho hiệu ứng (mã B15): bản xem đủ kho hiệu ứng, mỗi hiệu ứng một đoạn video gốc phù hợp |
