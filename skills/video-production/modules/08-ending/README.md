---
description: "Khối kết (khối 08) phần kết: màn chốt nguyên văn, không thẻ cuối, màn kết YouTube, lịch phát hành."
---

# Khối 08-ending: Kết: màn chốt (callToAction) · màn kết YouTube 15–20 s · lịch phát hành (không có thẻ cuối)

**Dùng trong:** cả 4
**Đầu vào:** câu chốt, tên chủ đề/tập, lịch do David cung cấp
**Đầu ra:** cảnh callToAction · composition end-card (chỉ chứa màn kết YouTube)
**Tham số hồ sơ:** chung: youtube.end_screen_seconds
**Sửa khối này thì chạy lại:** 17

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/assets/remotion-template/src/call-to-action.js`
- `…/components/action.jsx (CallToAction)`
- `…/components/end-screen.jsx`
- `…/components/youtube-end-screen.jsx`
- `montage show.jsx (CtaEnd, EndCard)`

## Luật
- **Màn chốt** (`callToAction`, khoảng 4 s cuối mọi video): video thu vào khung bo góc, một câu + biểu tượng + tick + "ting".
  Câu là **NGUYÊN VĂN lời người nói**: video của David dùng câu David nói ở cuối (lời kêu gọi, lời chào…); highlight và podcast dọc trích ngắn theo `cut-highlights` luật không tự động vào mạng xã hội và quyền riêng tư (có câu kêu gọi nguyên văn thì màn chốt dùng câu đó; không có thì kết ở câu chốt ý). Claude không tự viết; `kind` theo ý của câu (`comment` · `save` · `follow` · `share` · `invite`). Claude không hỏi David chọn câu chốt — quy trình đã định sẵn; Claude nêu câu đã dùng trong báo cáo.
- **Video dọc ngắn** (luật ở `asset-library/shared-identity.md` mục 1 "Thành phần cố định"): màn chốt không thu nhỏ video — ô câu nguyên văn nằm trên khung hình, ở đáy vùng an toàn; video kết thúc ở chữ cuối để tự lặp.
- **Dẫn dắt theo luật kênh** (`brand-profiles/channel.json`): câu do Claude tự soạn **không đưa lên video**, chỉ nằm ở **mô tả + bình luận ghim**. Kiểu dẫn dắt của bài do phiếu lọc (khối 00) gán theo tỉ lệ **4 Không · 4 Gợi mở · 2 Mời** (bài thứ 5 và thứ 10 trong mỗi chục bài là Mời):
  - **Không** thì mô tả + bình luận ghim mời người xem bình luận đúng một trong hai từ: "**Vấn đề**" (đang vướng mắc) / "**Kết quả**" (đã làm được).
  - **Gợi mở** thì mô tả + bình luận ghim: một câu hỏi tự xét bản thân gắn với bài + mời bình luận "Vấn đề" / "Kết quả".
  - **Mời** thì mô tả + bình luận ghim: bài con người "Nhắn mình một chữ **'gỡ'**…", bài công nghệ "nhắn mình hai chữ **'số hoá'**" — không hứa kết quả; bài con người không nói giá, không nói gói; bài công nghệ (hướng 3) được nói giá sản phẩm công nghệ.
  Khi David tự nói câu mời / câu hỏi trong video thì màn chốt dùng đúng câu đó. Bài Facebook cá nhân (đời thường) không cần dẫn dắt theo kiểu kênh.
- **Không có thẻ cuối:** Không video nào có thẻ cuối (không thẻ nhận diện chủ đề kèm DAVID, không thẻ dẫn bản đầy đủ): video kết ở màn chốt nguyên văn; lời dẫn về bản đầy đủ chỉ nằm ở mô tả và bình luận ghim (David xác nhận hai lần 01/12/2026: "bỏ hết nhé. các loại video bây giờ đều chung 1 quy trình rồi mà").
- **Màn kết YouTube** (video dài hơn 3 phút đăng YouTube): `project.youtubeEndSeconds = 20` (1 video/podcast, ghi sau bước làm sạch) · plan.json `"youtube_end_seconds": 20` (vlog) — khung chừa 2 ô video + nút đăng ký, nhạc kênh nhỏ; David tự gắn phần tử trong YouTube Studio.
- **Lịch phát hành** do David cung cấp: `project.schedule` / `STAGE.schedule` / plan.json `"schedule"` — Claude không tự đặt.
