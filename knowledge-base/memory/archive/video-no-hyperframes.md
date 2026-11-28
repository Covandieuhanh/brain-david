---
name: video-no-hyperframes
description: "Không cài HyperFrames / Motion Studio, giữ Remotion; chỉ học ý rồi tự viết lại vào bộ skill video (2026-11-06)"
metadata:
  node_type: memory
  type: project
  originSessionId: 88e1bae0-b4c3-4bf2-a96a-d1b1c18c7a55
  modified: 2026-11-06T06:23:59.402Z
---

> Đã gộp vào `video-app-kit` ở tự học tuần 15/11/2026. Bản dưới là lịch sử.

David chốt 2026-11-06: **không cài** HyperFrames + Motion Studio, bộ skill video vẫn dùng Remotion. Đã học ý và tự viết lại, không chép code: luật chuyển động "đã vào là đứng yên" (khối 07), 3 sơ đồ `build-layers`, `state-change`, `handoff`, `review-scenes.mjs` (khối 17), `on-screen-text.mjs` (khối 03).

**Why:** cùng cách render (Chrome chạy ngầm + FFmpeg), tốc độ gần bằng nhau; bộ hiện tại đã mạnh hơn ở dấu tiếng Việt, tránh che mặt và trọn quy trình. Motion Studio tự kích hoạt khi nhắn làm video nên xung đột với skill hiện có, còn thêm hook vào cài đặt Claude Code và khóa HyperFrames ở bản cũ.

**How to apply:** không đề xuất đổi công cụ dựng trừ khi David thấy hình còn thiếu rõ ràng; kiểu chuyển động mới vẽ vào `asset-library/`. Liên quan [[video-skill-architecture]].

Nguồn của luật: `skills/video-production/layout-design/README.md` mục 4 điểm 10. Ghi nhớ này giữ ngày, lời David, lý do.
