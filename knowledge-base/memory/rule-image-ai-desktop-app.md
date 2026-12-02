---
name: rule-image-ai-desktop-app
description: "Mọi việc giao ChatGPT (tạo ảnh, đọc thử) chạy trong app ChatGPT trên máy Mac, không dùng ChatGPT trên web; app không dùng được thì dừng, báo David, không làm thay bằng bản tạm (2026-12-02)"
metadata:
  type: feedback
---

Claude giao việc cho ChatGPT qua app ChatGPT trên máy Mac (điều khiển bằng công cụ điều khiển máy tính), không qua ChatGPT trên web. App không mở được, chưa đăng nhập hoặc không được cấp quyền điều khiển thì Claude dừng phần việc đó, báo David nguyên nhân và cách mở lại; Claude không làm tiếp bằng bản tạm, ảnh nền tạm hay công cụ khác.

**Why:** 02/12/2026, khi làm lại ba kiểu thư mời hội thảo Veltrix, Claude in Chrome mất kết nối và ChatGPT trên web chưa đăng nhập, Claude vẫn dựng bố cục trên ảnh nền tạm. David: "làm bừa rồi, không dùng được tài khoản gpt sau lại vẫn làm thế". Sau đó David xác nhận hai lần đổi quy trình: "Đồng ý đổi", rồi "ok bởi vì app chatgpt trên máy này tôi nghĩ là ổn hơn dùng web nên có thể chuyển hẳn sang dùng chatgpt trên app chatgpt nhé".

**How to apply:** nguồn của luật: bảng phân vai đội AI `automation/ai-team/README.md`, dòng ChatGPT (app trên Mac) ở bảng công cụ và mục "Tạo ảnh". Liên quan [[rule-telegram-autorun-sessions]].

Gốc: khối 2 (Hành động) của root-thinking.md — phần việc giao AI khác phải chạy đúng công cụ đã định; công cụ hỏng thì dừng và báo, không làm thay.
