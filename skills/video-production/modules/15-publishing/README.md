---
description: "Khối 15 phát hành: 3 tiêu đề, mô tả, thumbnail ngang hoặc ảnh bìa dọc, chương, bài đăng."
---

# Khối 15-publishing: Phát hành: 3 tiêu đề, mô tả, thumbnail ngang hoặc ảnh bìa dọc, chương YouTube, teaser, bình luận ghim

**Dùng trong:** cả 4
**Đầu vào:** final-video.mp4 + kịch bản
**Đầu ra:** publishing/{publishing.md, chapters.txt, teaser.json, thumbnail-N.jpg hoặc cover-vertical-N.jpg} · posting.md (highlight)
**Tham số hồ sơ:** chung: youtube.*
**Sửa khối này thì chạy lại:** teaser.py → chạy lại chapters.py

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/scripts/chapters.py`
- `edit-video-by-style/scripts/teaser.py`

Luật phát hành chung (3 tiêu đề, thumbnail ngang, ảnh bìa dọc, màn kết, chương, teaser): `../../shared-rules.md` mục 7.
**Tiêu chuẩn đóng gói** (tiêu đề, chữ trên thumbnail và ảnh bìa, cách làm thumbnail và ảnh bìa giữ đúng người trong video, mô tả, bảng kiểm): `packaging-standard.md`; đọc trước khi viết `publishing.md`.

## Luật kênh David (`brand-profiles/channel.json`, áp cho mọi bài lên kênh thương hiệu)
- **Lịch:** thứ Ba + thứ Sáu 20:00 giờ Việt Nam (lịch gợi ý; David tự hẹn giờ bằng chức năng có sẵn của nền tảng).
- **Mô tả / caption:** tóm ý theo lời David và câu kết theo kiểu dẫn dắt của bài (khối 08); bài kiểu **Mời** thêm link nhắn tin của trang (`channels.fanpage.message_link`). YouTube thêm chương nếu > 3 phút. Giọng văn + hashtag: `brand-profiles/david-brand-voice.md`.
- **Bình luận ghim (mọi kênh)** theo kiểu dẫn dắt của bài (khối 08); câu mẫu bài Không: "Bạn đang ở đâu? Bình luận **Vấn đề** (vì sao chưa làm được) hoặc **Kết quả** (làm được thì kết quả là gì)." Clip ngắn thêm cuối: "Bản đầy đủ: [link YouTube]". Mẫu đã duyệt: `../19-posting/posting-plan-template.md`.
- **Không ghi lên video:** số tập, ngày ghi âm, thông tin phát hành. **Đo:** số người nhắn "gỡ" (khối 16), không lấy lượt xem làm thước đo chính.

## Cách làm — video thường (làm video, podcast, vlog)
Người dựng ghi `publishing/publishing.md` (3 tiêu đề, mô tả, hashtag, mục "Rà soát chính sách nền tảng" theo bảng kiểm mục 6 của [tiêu chuẩn nội dung trên nền tảng của người khác](../../../platform-policy-standard.md), mục "Ghi chú đăng" ghi ai ngoài David xuất hiện hoặc "không có người khác xuất hiện"; lệnh kiểm phiếu việc chặn khi thiếu hai mục này) · **video xuất ngang**: ba thumbnail ngang khác ý tưởng, giữ đúng người trong video (mặc định người thật từ khung gốc; AI chỉ vẽ lại người khi mặt rõ và gần chính diện), Claude ghép cảnh nền và chữ (khối 14, `packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video"), xem bản @160. Mọi video (ngang và dọc): ba ảnh bìa dọc khác ý tưởng (khối 14), kèm giây của khung nên chọn làm bìa.
 Video dài hơn 3 phút đăng YouTube: `project.youtubeEndSeconds = 20` trước render (màn kết), `teaser.py` (> 10 phút) rồi `chapters.py`.
Chép `video-production/modules/16-metrics-analysis/metrics-form.md` sang `$P/metrics.md` (điền phần đầu).
Gửi `final-video.mp4` kèm thumbnail ngang hoặc ảnh bìa dọc (SendUserFile). Báo cáo ngắn gọn bằng tiếng Việt: danh sách cảnh theo mốc thời gian, nếu có ảnh thì kèm nội dung `image-credits.txt` (dán vào mô tả bài đăng), tên riêng/chữ chưa chắc chính tả, đã kiểm tra gì, chưa kiểm tra gì (ví dụ chưa đăng thử thật). Mẫu báo cáo: `edit-video-by-style/references/handover.md`.

## Cách làm — highlight
Gửi `final-video.mp4` và ảnh bìa dọc của từng clip (SendUserFile). Ghi `$P/posting.md` và báo cáo tiếng Việt (một dòng phiếu chấm Tài chính, Thị trường, Con người cho cả đợt clip, `knowledge-base/business-model.md` mục 5b "Phiếu chấm ba phạm trù cho mọi đầu ra giao David"), **cho từng clip**:
0. **Lịch đăng**: clip mạnh nhất trước (A), đăng sau video dài; khoảng cách giữa các clip theo số liệu của chính kênh (giờ và ngày có lượt xem cao nhất), kênh chưa đủ số liệu thì cách nhau 1–2 ngày (David xác nhận hai lần ngày 06/12/2026); mỗi clip: thẻ tiêu đề (gọn, trọn ý, đúng lời), ba ảnh bìa dọc cho mỗi clip (khối 14), kèm giây của khung nên chọn làm bìa (mặc định 0,3 giây), độ dài. Chép `video-production/modules/16-metrics-analysis/metrics-form.md` sang `$P/metrics.md`, một bảng cho mỗi clip.
1. **Loại video gốc thì loại highlight**, **ý chính + lời kêu gọi chính của cả video**, **kiểu bố trí** + lý do, **tông** từng đoạn,
   **ý được chừa cho bản đầy đủ**, bốn câu chọn ý + lời đọc nối.
2. **Bảng cắt** + **tổng độ dài** + kết quả kiểm lời; mọi chữ trên video kèm mốc gốc của nó.
3. **Mô tả bài đăng** đủ ngắn để hiện trọn trước chữ "xem thêm" trên nền tảng đăng — ghép từ lời nguyên văn trong clip (không thêm ý), kết bằng lời mời bình luận "Vấn đề" / "Kết quả" theo kiểu dẫn dắt, kèm hashtag (giọng văn David).
4. **Bình luận ghim** theo luật kênh ở trên, có "Bản đầy đủ: [link YouTube]".
5. Câu bị loại vì lằn ranh (nếu có), tên riêng chưa chắc chính tả, đã kiểm gì / chưa kiểm gì.
6. Thẻ tít + màn chốt: chữ nào, căn cứ câu gốc nào (mốc), tên tập gốc.

Khi sửa theo góp ý, người dựng làm như "Sửa theo góp ý" của skill dựng tương ứng; khi đổi câu, mốc hoặc bố trí thì sửa options.json, cắt lại, tạo lại dự án dựng.
