---
description: "Khối 14 thumbnail YouTube 1280×720 cho video ngang và ảnh bìa dọc 1080×1920 cho mọi video dọc, chỉ dùng hình của chính video đó."
---

# Khối 14-thumbnail: Thumbnail YouTube 1280×720 (video ngang đăng YouTube) và ảnh bìa dọc 1080×1920 (mọi video dọc): quay hình = giữ đúng người trong video (mặc định người thật từ khung gốc; AI chỉ vẽ lại người khi mặt rõ và gần chính diện), Claude ghép cảnh nền và chữ, bố cục theo ý tưởng; podcast = nền hoạ tiết + hình + tiêu đề

**Dùng trong:** làm video, ghép vlog, podcast
**Đầu vào:** quay hình: khung của CHÍNH video này / ảnh David gửi riêng cho video này (cảnh nền, biểu tượng do AI vẽ; khung có mặt rõ và gần chính diện mới được gửi AI làm đẹp người) · podcast không mặt: tiêu đề + tên hình
**Đầu ra:** publishing/thumbnail-N.jpg (video ngang) · publishing/cover-vertical-N.jpg (video dọc) · kèm bản @160
**Tham số hồ sơ:** chung: thumbnail.*

**Căn cứ (chấm lại 06/12/2026 theo kết quả của chính sản phẩm):** ảnh bìa kiểu một hộp tối, dòng dẫn nhỏ và dòng chính màu nhấn học từ kênh Sang Huỳnh, mà các video đó có kết quả thấp. Ảnh bìa của video lượt cao đã đo có điểm chung: một ý duy nhất (câu hỏi, trước và sau, hoặc một con số kết quả), mặt người thật, 0–5 chữ, không lặp tiêu đề (`knowledge-base/role-models/2-video-content.md`, mục thumbnail và tiêu đề). Kiểu đang dùng giữ tới khi David quyết vì gắn với bộ nhận diện.
**Sửa khối này thì chạy lại:** —

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/scripts/thumbnail.sh`
- `edit-video-by-style/assets/thumbnail-template/` (khung `thumbnail` 1280×720 và khung `cover-vertical` 1080×1920)
- `edit-video-by-style/scripts/check-cover-image.py` (bộ kiểm ở bước phát hành của phiếu việc: video thiếu ba ảnh bìa dọc, hoặc video ngang thiếu ba thumbnail ngang, thì không qua)

## Luật
- Skill làm thumbnail ngang 1280×720 khi video xuất **ngang** và đăng YouTube (Claude tự quyết theo hướng nội dung và `channel.json`, ghi báo cáo). Skill làm ảnh bìa dọc 1080×1920 cho mọi video xuất **dọc** (mục "Ảnh bìa dọc 1080×1920" bên dưới).
- **Giữ đúng người trong video:** Thumbnail và ảnh bìa phải giữ đúng là người trong video, không được biến thành người khác. Mặc định dùng người thật cắt từ khung hình của chính video. AI chỉ được vẽ lại hoặc làm đẹp người khi mặt trong khung gốc rõ và gần chính diện; mặt nghiêng hoặc mờ thì giữ khung thật. Claude soát bằng cách đặt ảnh bìa cạnh khung gốc và hỏi: nhìn vào có nhận ra ngay đúng người này không; không dùng ngưỡng đo cố định. Cảnh nền và biểu tượng thì AI vẽ thoải mái. Claude ghép hộp chữ và chữ bằng phông thật hỗ trợ tiếng Việt bằng `thumbnail.sh` hoặc trang HTML ghép chữ `automation/image-tools/text-overlay/`.
- Mỗi thumbnail bắt đầu từ nỗi đau hoặc nhu cầu của người xem, một câu hỏi và một cảm xúc; chữ tối đa năm chữ ở dòng chính, viết mới cho người xem khao khát giải pháp, không trích nguyên lời trong video (kể cả dòng dẫn nhỏ), chỉ hứa điều video thật sự giải quyết; bố cục chọn theo ý tưởng (kiểu hộp tối của Sang Huỳnh là một lựa chọn), được thêm mũi tên, vòng khoanh, cảnh nền hay chia khung khi ý tưởng cần; không logo bên khác.
- Cách chọn khung, tách nền, ghép chữ, cách viết chữ và cách soát mặt: **tiêu chuẩn đóng gói** ở `../15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video" (một nguồn chung cho tiêu đề, mô tả và chữ trên thumbnail).
- Chọn khung: xem `frame-sheet.jpg`/`half_XX.jpg`, lấy khoảnh khắc cảm xúc mạnh nhất, mặt rõ, mắt mở, nhìn về phía máy quay; video ngang thì Claude tự quyết có làm thumbnail theo `channel.json`.
- Tiêu đề và thumbnail bổ sung cho nhau, không lặp chữ. Người dựng rà soát bản @160 (cỡ điện thoại); nếu không đọc được chữ thì giảm bớt chữ. Dòng dẫn và dòng chính phải tách rõ: dấu tiếng Việt trên chữ in hoa không chạm dòng dẫn (mẫu `thumbnail.sh` đặt khoảng cách sẵn). Trang HTML ghép chữ: tiêu đề in hoa giãn dòng ít nhất 1,4, chữ thường ít nhất 1,2, vì font cao và hẹp như Barlow Condensed để giãn dòng thấp thì dấu dòng dưới dính dấu dòng trên (David chỉ ra ngày 06/12/2026); `check-cover-image.py` tự chạy công cụ kiểm giãn dòng tiếng Việt trên mọi `publishing/thumbnail-design/*/overlay.html`, ô chỉ có chữ số hay ký hiệu thì ghi chú `vietnamese-line-height: ignore` trong quy tắc.
- **Người tách nền phải trọn trong khung:** bàn tay, ngón tay, đỉnh đầu của người tách nền không được chạm hay vượt mép khung (trừ phần thân dưới cắt ở cạnh đáy), vì mất một ngón tay là lỗi người xem nhận ra ngay (David chỉ ra ở thumbnail 3 Ngày 1 kênh 4 phút mỗi ngày, ngày 06/12/2026). Đổi vị trí hay cỡ người thì soát lại cả khung ngang lẫn khung dọc; vật trang trí còn sót quanh tay sau khi tách nền thì xoá trước khi ghép. Giãn dòng đủ thì vẫn giữ font Barlow Condensed của bộ nhận diện, không cần đổi font.
- **Bố cục theo nội dung, mặt David không bắt buộc:** nhân vật chính là thứ đại diện nhất cho lời hứa (mặt, cảnh thật, màn hình sản phẩm). Không làm mờ dần hay cắt cụt người rồi để lẫn vào nền; khung không cho người tách nền sạch thì dùng khung thật hoặc thẻ ảnh thật bo góc trên nền tối (David chỉ ra ngày 06/12/2026; cách làm ở tiêu chuẩn đóng gói `../15-publishing/packaging-standard.md`, mục "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video").
- **Chỉ hình của chính video đang làm:** thumbnail / ảnh bìa / khung bìa lấy từ khung của chính video này (hoặc ảnh David gửi RIÊNG cho video này) — không bao giờ lấy mặt, cảnh, ảnh từ video / dự án khác, kể cả khi "đẹp hơn" hay thuận tiện (trường hợp thumbnail podcast từng lấy mặt từ vlog Miếu Bà Cam là sai). AI không hỏi "lấy ảnh từ video cũ" như một lựa chọn. Podcast không mặt: theo mẫu dưới (hình vẽ theo nội dung là ngoại lệ duy nhất của luật lấy khung từ video).
- Lệnh ghép hộp tối: `THUMBNAIL_TOP=<px> zsh edit-video-by-style/scripts/thumbnail.sh "$P" <giây | cN@giây | ảnh> "<dòng dẫn>" "<DÒNG CHÍNH>" <số> [left|right] [vị trí] [mức phóng]`; thêm `THUMBNAIL_FRAME=vertical` ở đầu lệnh thì ra ảnh bìa dọc.
- Xuất 1280×720 về `publishing/thumbnail-N.jpg` (ảnh bìa dọc: 1080×1920 về `publishing/cover-vertical-N.jpg`) kèm bản @160.

## Ảnh bìa dọc 1080×1920 (mọi video)
Facebook (cả video ngang lẫn dọc), Reels, TikTok và Shorts hiện ảnh bìa khung dọc, nên mọi video có ba ảnh bìa dọc, mỗi ảnh một ý tưởng khác nhau; video xuất ngang có thêm ba thumbnail ngang 1280×720 (luật thumbnail và ảnh bìa trong `../../shared-rules.md`).
- **Video quay hình:** giữ đúng người trong video, mặc định người thật từ khung gốc (luật ở mục "Luật" bên trên), theo kiểu ảnh bìa video ngắn của Sang Huỳnh (`../../layout-design/reference-sources/sang-huynh-thumbnail-2026-11-30.md`). Kiểu đó gồm hình thật sạch, một hộp tối bo góc nằm phía trên đầu, một dòng dẫn nhỏ chữ thường, một dòng chính chữ hẹp đậm in hoa màu nhấn, tối đa năm chữ. Bố cục khác được dùng khi ý tưởng cần. Cách làm: `../15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video".
- **Podcast dọc không có mặt người:** dùng mẫu bìa podcast không mặt ở mục dưới, đổi sang khung dọc (`THUMBNAIL_FRAME=vertical`).
- **Vùng an toàn của Reels:** chữ và mặt không nằm trong khoảng 15 phần trăm phía trên và khoảng 25 phần trăm phía dưới, vì tên trang, chú thích và các nút che hai vùng đó. Chữ đặt ở một phần ba phía trên của vùng giữa.
- Ảnh bìa là tệp riêng, David tải lên làm ảnh bìa khi đăng; ảnh bìa không ghép vào đầu video. Claude vẫn ghi thêm giây của khung nên chọn làm bìa, dùng cho nền tảng chỉ cho chọn khung có sẵn trong video.
- Ảnh lưu thành `publishing/cover-vertical-N.jpg`, kèm bản thu nhỏ `@160` để kiểm trên điện thoại. Lệnh ghép hộp tối trên khung gốc:

```bash
THUMBNAIL_FRAME=vertical zsh edit-video-by-style/scripts/thumbnail.sh "$P" <giây | cN@giây | ảnh> "<dòng dẫn>" "<DÒNG CHÍNH>" <số>
```

Khung dọc tự căn hộp chữ giữa bề ngang, đặt hộp ngay dưới vùng tên trang (`THUMBNAIL_TOP` không nhỏ hơn 290 điểm ảnh), ảnh phủ kín khung (vị trí mặc định "50% 35%", mức phóng mặc định 1).

## Mẫu ảnh bìa podcast không mặt (mẫu: `standard-samples/thumbnail-podcast/standard.jpg`)
Video chỉ có tiếng thì bìa **không có mặt người**, kể cả ảnh chụp riêng: bìa phải khớp thứ có trong video. Luật mặt người ở trên chỉ dùng cho video quay hình.

**Công thức:** nền hoạ tiết + một hình đại diện cho ý + tiêu đề ngắn + góc "DAVID · PODCAST".
- **Tiêu đề 2–6 từ:** ưu tiên câu hỏi người xem đang tự hỏi hoặc giải pháp ở mức gợi; có góc nhìn ngược số đông thì dùng câu đảo niềm tin. Nỗi đau dùng ít, nên kèm hướng gỡ. Không chép lại tiêu đề video.
- **Hình:** một hình vẽ theo ý của tập, không chữ. Hình nói về nội dung, không nói về định dạng: **không dùng micro, sóng âm làm hình chính**.
- **Không lộ giải pháp:** không liệt kê các bước lên bìa. Nếu bìa lộ hết giải pháp thì người xem không xem video nữa.
- **Chữ "PODCAST":** chỉ ghi nhỏ ở góc. Không ghi số tập. Giữ cùng mẫu ở mọi tập, chỉ đổi chữ + hình.
- **Đúng nội dung:** điều trên bìa phải có thật trong video. Không giật gân.
- Rà soát bản @160: người xem đọc được tiêu đề và nhận ra hình.

```bash
THUMBNAIL_ICON=list THUMBNAIL_TAG=PODCAST zsh edit-video-by-style/scripts/thumbnail.sh "$P" - "MÌNH GIỎI" "CÁI GÌ?" 1
# podcast dọc: thêm THUMBNAIL_FRAME=vertical, hình đặt giữa vùng an toàn, chữ phía trên hình
```

`THUMBNAIL_ICON` = `list` hoặc tên trong `ICONS` của `asset-library/icons.jsx` (puzzle, target, people, tree...). Khi thiếu hình phù hợp, người dựng vẽ thêm vào `ICONS`. Nền và hình nằm ở `assets/thumbnail-template/podcast-visuals.jsx`.

**Căn cứ:** chưa đo theo kết quả của chính tập (chấm lại 06/12/2026): 5 kênh podcast không mặt (Better Version, Tri Kỷ Cảm Xúc, Hieu Nguyen, Vì sao thế nhỉ!, Tư Duy Và Sách) dùng hình theo nội dung cộng câu ngắn, nhưng chưa ghi tập cụ thể và số đo của tập; Tri Kỷ Cảm Xúc đã bị loại ở mục bộ nhận diện kênh. Chỉ là mẫu nhỏ, có thể thử thêm bằng Test & Compare của YouTube.
