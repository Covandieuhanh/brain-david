---
name: video-emphasis-label-text
description: "Chữ nhấn trên người nói không chạm mặt, không nền đen mờ — dùng kiểu nhãn dán đặc màu ở ngực (13/11/2026)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 08c32f05-8920-49a8-8082-45e35103db88
  modified: 2026-11-13T04:03:46.885Z
---

> Đã gộp vào `video-shared-identity` ở tự học tuần 15/11/2026. Bản dưới là lịch sử.

13/11/2026, clip A "Quy chuẩn, hợp pháp" (episode-giao-dich-hang-hoa): David: "không thích phần chữ mô tả bị dính vào mặt của nhân vật và lại còn có nền đen mờ, rất mất thẩm mỹ, chuyển hẳn sang kiểu khác".

**Why:** chữ to cũ (`pow`) canh đáy trên dải phụ đề nên hai dòng chữ cỡ 150 lên tới cằm, kèm dải tối mờ (Scrim) phủ nửa khung.

**How to apply:** luật ở `skills/video-production/asset-library/shared-identity.md` mục 2. Kiểu chuẩn là nhãn dán: mỗi dòng một nhãn đặc (trắng chữ sẫm, dòng cuối cam chữ trắng), canh đáy vào đáy dải phụ đề (phụ đề nhường), không Scrim; `pow` không bị lưới chặn dải phụ đề cắt. Code: `Pow` trong `edit-video-by-style/assets/montage-template/src/show.jsx`. Chụp thử luôn soát khoảng cách chữ ↔ cằm. Liên quan [[video-captions-one-text-spot]], [[video-self-balancing-layout]].
