---
description: "Tách một buổi nói dài (buổi gặp, buổi 1:1, bài giảng) thành nhiều video theo hướng công việc: chọn đoạn, cắt, mỗi video một dự án, dựng, phát hành."
---

# Tách buổi dài thành nhiều video theo hướng (cây quy trình lá B4)

**Khi nào dùng:** David nói "cắt đoạn thừa, phân ra thành các video theo hướng công việc" hoặc David gửi một buổi nói dài nhiều chủ đề. Quy trình này đã chạy thật lần đầu ngày 22/11/2026 (buổi gặp 37 phút thành 3 video); kế hoạch dùng lại được ở [split-video-example.json](split-video-example.json).

**Đầu vào:** video buổi nói (nhận theo lá B2 `multichannel-distribution/references/receive-resources.md`).
Trong các lệnh dưới: `SKILL=<repo bộ não>/skills/video-production/edit-video-by-style` (giống nhau với mọi AI; lối tắt của từng AI trỏ cùng chỗ). Máy Windows: lệnh chạy trong WSL Ubuntu.

**Thứ tự:** bước 1–2 (nhận, làm sạch, chép lời, phân hướng) là phần lọc, làm xong thì dựng luôn, không trình 4 phần, như `multichannel-distribution` bước 0–1; bước 3 trở đi (cắt, dựng, phát hành) làm liền sau đó.

## Các bước

### 1. Làm sạch và chép lời buổi gốc một lần
Công thức "Làm video" bước 1–6 của `SKILL.md` cho cả buổi (một dự án `episode-<buổi>`): làm sạch theo khối 02 (video dài giữ nguyên lời, `shared-rules.md` mục 2), chép lời **theo từng phân đoạn ngắn** (`scripts/transcribe-by-chunks.py`) rồi soát chữ ra `motion/src/captions.js` TRƯỚC khi cắt (làm sau phải render lại). Các video tách ra dùng lại đúng phụ đề này, không chép lời lại.

### 2. Phân hướng theo khối 00 mục 0b (bắt buộc)
Chia đoạn, gán hướng, ghép trọn ý, ghi `<thư mục tập>/direction-split.md` và nhật ký nội dung từng hướng (`projects/content-log/`), đối chiếu kho 100 với hướng trainer: làm đúng [khối 00 mục 0b](../../modules/00-content-screening/README.md). Thêm khi tách từ một buổi dài:
- In lời theo khối 20 giây (mốc và chữ) để đọc hết một lượt; đoạn **thừa** gồm cả đoạn cầm máy cho xem màn hình mà máy quay không thấy.
- Phần đời thường / hành trình của David không thuộc hướng nào thì **không dùng**; chưa xếp được thì hỏi David (`business-model.md` mục 1b). Hành trình dẫn tới phát triển con người thì thuộc hướng 2.
- Mốc mỗi đoạn lấy **đúng đầu / cuối câu** trong phụ đề (in các dòng quanh mốc để chọn).
- **Lằn ranh** (khối 00 mục 3): mặc định giữ lời; liệt kê từng câu trong báo cáo để David biết, muốn cắt thì góp ý (lá B13). David chọn cắt thì tách đoạn bỏ riêng câu đó. Người khác xuất hiện (đối tác, khách): ghi vào mục "Ghi chú đăng" của gói phát hành, không hỏi, kể cả khách của công ty Veltrix
 .
- Ghi vào báo cáo bảng "video · hướng · đoạn · dài" kèm đoạn cắt, lằn ranh và clip ngắn đã làm.

### 3. Cắt và tạo dự án
Viết `split-plan.json` theo mẫu `split-video-example.json`: khoá chung `source` (dự án phân hướng), `padding` (đệm hai đầu đoạn, giây), danh sách `videos`; mỗi video có `segments`, `topic`, `route` (nhạc theo tuyến, khối 09), `youtubeEndSeconds` (màn kết YouTube, khối 15 / 08), rồi:
```bash
python3 -I $SKILL/scripts/split-video.py split-plan.json
```
Mỗi video ra một tập mới cùng thư mục video gốc với tập phân hướng: `~/Movies/videos/<mã video gốc>/<ngày>-<tên>/2-full-version` có sẵn video gốc đã nối (đệm 0,12 s, fade âm 50 ms), phụ đề dời mốc, `projects.js`, `scenes.js` khung có hàm `cutTime()`, `scene-plan.md` khung, `checks/split-video.json`.

### 4. Dựng từng video (như "Làm video", từ bước chẩn đoán)
- `scenes.js`: viết mốc theo **video gốc** (đối chiếu phụ đề gốc dễ), bọc bằng `cutTime(giây)`; cảnh tự vẽ dùng `drawing(id, đầu, cuối, {…})`.
- Chẩn đoán và mở kho hình mẫu để chọn cách cho từng ý (`layout-design/selection-guide.md` bước 4d), ghi `Nguồn kho:`; các video cùng buổi được phép chung một kiểu hình (công cụ kiểm tra nhắc P1 "giống tập trước" thì bỏ qua được).
- `node $SKILL/scripts/review-scenes.mjs <dự án>`, rồi `bash $SKILL/scripts/scene-check-images.sh <dự án>` (lưới ảnh mỗi cảnh trên khung thật), soát bằng mắt: không che ai, chữ đọc được.
- Render: `cd <dự án>/motion && node render-layers.mjs`, rồi `python3 -I $SKILL/scripts/export-final.py <dự án>`; video từ đủ dài để cần lời mời xem tiếp thì thêm teaser (Claude tự quyết; số `teaser_when_longer_than_seconds` ở hồ sơ chỉ là gợi ý) `teaser.py <dự án> <từ-đến> …` (mốc trong video đã cắt = `cutTime(giây gốc)`); video ngắn bỏ teaser.

### 5. Clip ngắn, phát hành, giao
- Clip ngắn mỗi video theo `multichannel-distribution` bước 4 (`cut-highlights`), trừ khi David nói không cần.
- Ảnh thu nhỏ: thumbnail và ảnh bìa dọc theo khối thumbnail (khối 14) `../../modules/14-thumbnail/README.md`: kiểu A, D1, D2 dựng bằng `automation/image-tools/identity-template/render-identity-image.py`, kiểu B, C bằng trang HTML ghép chữ (ảnh thật lấy ở giây trong video đã cắt); `publishing/publishing.md`: 3 tiêu đề, mô tả, chương (cộng độ dài teaser trong `publishing/teaser.json`), bình luận ghim, màn kết gắn các video cùng bộ, lịch và thứ tự đăng theo sản phẩm, mục "Ghi chú đăng" (người xuất hiện, lằn ranh, nhạc tạm — để David biết, không hỏi).
- Giao theo cây quy trình lá A6, **đủ hết lên Drive** (lời David: "khi quy trình đã làm ra sản phẩm gì thì đều tải lên drive đầy đủ hết"): mỗi video `ready-to-post.sh send <tập>` (tự làm bản xem nhẹ); kết quả chung của buổi viết `<tập phân hướng>/read-first.md` rồi `ready-to-post.sh session <tên tập phân hướng>` gom vào `<tập phân hướng>/ready-to-post/` và đưa lên Drive cùng đường dẫn.
  `read-first.md` là bảng ba dòng (Hướng · Kết quả · Ở đâu), **kể cả hướng không ra bản** và lý do; một dòng nói thư mục video có gì; một dòng nói thư mục buổi có gì (nội bộ, không đăng); chỗ để video gốc (không tải lên khi file dung lượng quá lớn). Mẫu: Drive `videos/dji-0028-2311/2026-11-24-session/ready-to-post/`.

## Điểm duyệt
- Không có Đ1 (đã có quy trình): sau bước 2 Claude cắt và dựng luôn theo mặc định, bảng video theo hướng ghi trong báo cáo.
- Claude không đăng: gói đăng tự sắp đủ theo sản phẩm, David tự đăng; David chốt thì tự dọn file tạm, đưa dự án lên Drive, xoá bản gốc theo quy trình (`../../shared-rules.md` mục 8).
- Tự chạy là mặc định: lằn ranh theo mặc định giữ lời, ghi lại trong báo cáo; người khác xuất hiện (cả khách Veltrix) thì vẫn dựng, ghi vào "Ghi chú đăng", không hỏi.

## Tiêu chí nghiệm thu
- Có `direction-split.md` của tập và mục nhật ký nội dung từng hướng có ý; Drive `videos/<mã video gốc>/<ngày>-<tập phân hướng>/ready-to-post/` có `read-first.md`, phân hướng, bản chép lời cả buổi, nhật ký ba hướng (và lỗi kỹ năng nếu có), so khớp từng tệp.
- Mỗi video theo hướng là một dự án dựng xong: soát cảnh đạt, lưới ảnh kiểm không che ai, âm lượng −14 LUFS, có clip ngắn (hoặc ghi lý do không có), gói phát hành và ảnh thu nhỏ; đã giao theo lá A6.
- Kế hoạch tách đã dùng nằm ở `checks/split-video.json` của từng dự án (chạy lại ra đúng video cũ).

## Kiểm gì
- Chạy lại `split-video.py` với kế hoạch đã lưu ra đúng thời lượng và phụ đề cũ.
- Mỗi điểm nối không cắt giữa từ; câu trỏ về trước ("như em nói lúc nãy") có kéo theo đoạn được nhắc hoặc đã bỏ.
