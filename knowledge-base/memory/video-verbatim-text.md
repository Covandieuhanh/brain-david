---
name: video-verbatim-text
description: "Luật video đúng lời David: phụ đề và màn chốt nguyên văn; thẻ chữ, điểm nhấn, chữ trong hình động viết gọn, trọn ý, chỉ nói điều David đã nói ở đúng đoạn đó; không ghép chữ rời rạc, không số đếm chạy, không nhãn kỹ thuật ×1,6 / slow-mo (07/11; gộp 15/11; đổi 01/12)"
metadata:
  node_type: memory type: feedback originSessionId: fbdca2f7-d150-4f29-9b51-a450fb69af85 modified: 2026-11-07T11:46:51.064Z
---

Luật video đúng lời David (nguồn: `AGENTS.md` mục "Sáu luật không được phá"; luật chi tiết ở `skills/video-production/shared-rules.md` mục 1 "Nội dung"):
- Phụ đề và màn chốt lấy nguyên văn từ chính lời David nói. Màn chốt dùng câu David nói ở cuối video, không dùng câu Claude tự viết.
- Chữ đồ hoạ khác trên video (thẻ chữ, điểm nhấn, chữ trong hình động) được viết gọn như các kênh YouTube hình mẫu, nhưng phải trọn một ý, đọc riêng vẫn hiểu, và chỉ nói điều David đã nói ở đúng đoạn đó: không thêm ý, không đổi nghĩa, không ghép các chữ rời rạc.
- Không bỏ chữ làm đổi nghĩa (ví dụ: bỏ "muốn" trong "không muốn làm một mình").
- Không dùng số đếm chạy (từ 0 đến 60) vì các khung hình ở giữa hiện những con số David không nói; chỉ liệt kê đúng các con số David nói.
- Ngoại lệ video AI cho trang Facebook: AI được viết lời mới và dùng giọng đọc AI tiếng Việt khi ý tưởng lấy từ điều David đã nói hoặc đã ghi, David duyệt kịch bản trước khi dựng, phụ đề và màn chốt nguyên văn kịch bản đã duyệt, khi đăng bật nhãn nội dung tạo bằng AI.
- Chữ trên thumbnail, ảnh bìa và tiêu đề là phần đóng gói: được viết mới để đánh trúng nỗi đau hoặc nhu cầu của người xem, không trích nguyên lời trong video (kể cả dòng dẫn nhỏ trên ảnh bìa), nhưng chỉ hứa điều video thật sự giải quyết.

**Why:**
- Ngày 07/11/2026, ở video "Đi bộ hằng ngày", thẻ tiêu đề do Claude tự rút ý có thể lệch điều David muốn nói, và khi rà soát Claude thấy 4 chỗ chữ lệch so với lời nói. Vì vậy chữ đồ hoạ luôn phải chỉ nói điều David đã nói ở đúng đoạn đó.
- Ngày 01/12/2026, ở video sự kiện HDBank, thẻ chữ mở đầu ghép hai mảnh "tập đoàn lớn / công nghệ và AI" từ câu "tập đoàn lớn và công ty lớn cũng tập trung rất mạnh vào công nghệ và AI": vừa thiếu ý vừa khó hiểu. David: "cứ học từ các youtube về việc hiển thị motion, nếu không trích nguyên văn thì cũng được nhưng cần trọn vẹn ý". David xác nhận hai lần, nên luật đổi từ "mọi chữ nguyên văn" sang "phụ đề và màn chốt nguyên văn, chữ đồ hoạ khác gọn và trọn ý".
- Ngày 03/12/2026, David làm rõ chữ trên ảnh bìa: "chỉ có phụ đề thì mới cần đúng chính xác cái lời nói của tôi thôi... tiêu đề ở trên ảnh bìa thì khi người ta nhìn thì người ta phải có cái kích thích và có cái ham muốn vào đúng cái nỗi đau hoặc cái nhu cầu đấy". Câu trích nguyên lời làm chữ ảnh bìa không gây hứng thú cho người chưa xem; tiêu chí chi tiết ở `skills/video-production/modules/15-publishing/packaging-standard.md` mục 2.

- Ngày 03/12/2026, sau nghiên cứu trang Facebook làm bằng AI, David muốn AI tự sáng tạo nội dung mới hoàn toàn: "Tôi lại tưởng bạn nói để tự sáng tạo ra một nội dung hoàn toàn mới". David xác nhận hai lần ("Đồng ý đổi", "Xác nhận, làm đi"), nên thêm ngoại lệ video AI cho trang Facebook; ý tưởng vẫn phải của David để nội dung không bị Meta tính là không nguyên bản.

**How to apply:** trước khi render, Claude đọc từng chữ đồ hoạ cùng lời nói tại cùng mốc thời gian (captions.js) và hỏi ba câu: chữ này đọc riêng có hiểu không, có trọn một ý không, có nói điều gì David không nói ở đoạn đó không. Ví dụ viết gọn đúng cho câu HDBank: "Tập đoàn lớn và công ty lớn cũng tập trung mạnh vào công nghệ và AI" (bỏ "những", "họ", "rất", không thêm chữ nào David không nói). Câu hỏi "Vấn đề / Kết quả" do Claude tự viết chỉ đặt ở bài đăng và bình luận ghim, không đưa lên video. Liên quan [[rule-davids-content]], [[video-storytelling-graphics]].

## Không nhãn kỹ thuật trên video (gộp 15/11/2026)

Video không hiện nhãn tốc độ hay ghi chú kỹ thuật (×1,6, ×0,5, "tua nhanh", "slow-mo", "xem chậm"). Hiệu ứng tua nhanh và phát chậm vẫn được dùng, chỉ không có chú thích.

**Why:** người dùng thấy các ghi chú kỹ thuật là thừa; chữ trên màn hình chỉ nên phục vụ nội dung.
**How to apply:** nguồn của luật `skills/video-production/shared-rules.md` mục 4 (Hình); cách làm ở `skills/video-production/edit-video-by-style/references/multi-segment-video.md`, mẫu bỏ `speed`. Quy tắc áp dụng cho mọi video, kể cả khi Claude tự viết component mới.

Gốc: khối 4 (R&D) của root-thinking.md — chữ tự thêm ý có thể lệch điều David muốn nói; chữ gọn mà trọn ý và chỉ nói điều đã nói thì vừa dễ hiểu vừa không làm sai ý.
