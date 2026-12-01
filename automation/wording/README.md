---
description: "Quy trình viết lời văn tự đủ nghĩa (mã A13): mọi chữ tiếng Việt trong bộ não gọi đủ tên, từng câu, từng dòng, từng ô bảng tách riêng vẫn hiểu đúng; bảng tên đầy đủ cho mã điểm duyệt, mã quy trình, số luật, số tầng; công cụ standalone-wording.py thay và chặn."
---

# Quy trình viết lời văn tự đủ nghĩa (mã A13)

David duyệt ngày 29/11/2026: "cần lời văn quy chuẩn để không cần ngữ cảnh cũng hiểu được … dùng từ ngữ tiếng Việt cũng phải chuẩn để nếu từng ý nhỏ trong đó đứng riêng thì cũng phải hiểu được vấn đề đang truyền tải".

## Khi nào dùng

- Viết hoặc sửa bất kỳ chữ tiếng Việt nào trong bộ não: luật, quy trình, skill, ghi nhớ, báo cáo, câu do script in ra cho David đọc, bài giảng bán cho khách.
- David thấy một câu khó hiểu, có mã hay cách gọi tắt.

## Chuẩn lời văn

1. **Mỗi ý tự đủ nghĩa:** một câu, một dòng hay một ô bảng tách riêng ra vẫn hiểu đúng điều đang nói, không cần đọc câu trước hay tệp khác.
2. **Gọi đủ tên đối tượng**, không dùng mã, số thứ tự, đại từ trỏ ngược ("cái này", "như trên") hay cụm rút gọn chỉ người trong cuộc mới hiểu.
3. **Mã máy đọc chỉ đứng sau tên đầy đủ, trong ngoặc:** "quy trình đặt tên và đổi tên (mã A11)". Trong lệnh, đường dẫn, cột mã đầu bảng thì mã giữ nguyên.
4. **Chủ ngữ rõ:** câu luật nêu ai làm (AI, Claude, David, công cụ), làm gì, khi nào.
5. **Từ ngữ chuẩn:** thuật ngữ kinh doanh chuẩn quốc tế dịch sang tiếng Việt, tra [hệ thuật ngữ](../../knowledge-base/glossary.md); không viết tắt, không dùng ký hiệu thay chữ trong câu văn (luật ngôn ngữ chuẩn trong `AGENTS.md`).
6. **Người đọc chuẩn để chấm "đứng riêng hiểu được":** một người hay một AI đã đọc [hệ thuật ngữ](../../knowledge-base/glossary.md) và hồ sơ David (`knowledge-base/david.md`), nhưng chưa đọc câu đứng trước, câu đứng sau hay tệp đang chứa câu. Thuật ngữ đã định nghĩa trong hệ thuật ngữ (phiếu việc, cây quy trình, gói phát hành, skill) thì không phải giải thích lại trong từng câu. Câu vẫn chưa đạt khi người đọc chuẩn không biết câu nói về đối tượng nào: "danh sách này", "file này", "bước 4", "Việc 2", "dựng nhẹ", hay thiếu chủ ngữ. Chuẩn này có vì lần tra soát chéo ngày 01/12/2026: Gemini chấm như người chưa biết gì về bộ não nên báo 19 trên 20 câu là thiếu, còn Claude chấm như người đã biết hệ thuật ngữ nên chỉ báo 5 câu; hai cách chấm khác mức thì không so được với nhau. Lượt tra soát thứ hai cùng ngày thêm hai điều: câu giao việc ghi rõ người làm ("AI đẩy lên GitHub", "David tự đăng"), vì Gemini và Claude cùng báo thiếu khi câu chỉ có động từ; và một câu không được ngắt sang dòng mới giữa chừng, vì dòng sau đứng riêng thành câu cụt.

## Bảng tên đầy đủ

Nguồn duy nhất là phần đầu `automation/wording/standalone-wording.py` (biến `PROCESS_NAMES`, `APPROVAL_POINTS`, `RULES`, `LAYERS`, `BLOCKS`, `LEARNING_TASKS`, `COLLECTION_TASKS`, `VIDEO_MODULES`). Ví dụ:

| Cách viết tắt cũ | Viết đủ |
|---|---|
| mã điểm duyệt thứ nhất tới thứ tư | điểm duyệt kế hoạch bốn phần · điểm chặn gửi tin, tài khoản và xoá · điểm duyệt thông tin về David · điểm xác nhận hai lần khi yêu cầu khác quy trình |
| mã quy trình đứng một mình | tên quy trình, mã trong ngoặc: quy trình phiếu việc (mã A10) |
| số luật của `AGENTS.md` | luật ngôn ngữ chuẩn · luật bốn bước làm việc · luật video đúng nguyên văn lời David · luật không tự động vào mạng xã hội và quyền riêng tư · luật xác nhận hai lần trước khi đổi quy trình · luật một GitHub công khai giữ toàn bộ bộ não |
| số tầng của trục tri thức | tầng 0 (trục) · tầng 1 (nguyên lý) · tầng 2 (quy trình) · tầng 3 (dữ liệu) |
| số khối của tư duy gốc | khối 1 (Bóc tách) · khối 2 (Hành động) · khối 3 (Học và thay đổi) · khối 4 (Nghiên cứu và phát triển) |
| số khối dựng video | tên khối, số trong ngoặc: khối làm sạch (khối 02) · khối phụ đề (khối 03) · khối dựng và kiểm tra (khối 17) (bảng đủ ở biến `VIDEO_MODULES`) |
| số mục của một tệp | tên mục trong ngoặc kép sau số: `shared-rules.md` mục 8 "Quy trình chung" (công cụ tự lấy từ tiêu đề mục của tệp đó) |
| "lá" của cây quy trình | quy trình (một việc cụ thể trong cây quy trình) | <!-- keep-old-name -->

Thêm quy trình mới vào cây quy trình thì thêm tên đầy đủ của nó vào biến `PROCESS_NAMES` trong công cụ `automation/wording/standalone-wording.py`, trong cùng lần sửa.

## Các bước

1. Viết theo chuẩn ở trên ngay từ đầu.
2. Chạy `python3 -I automation/wording/standalone-wording.py` (kiểm tệp mới hoặc vừa sửa). Còn chỗ cần sửa thì chạy `--all --apply`, rồi **đọc lại từng câu vừa thay** như người không có ngữ cảnh, viết lại câu nào còn gượng hay lặp ý.
3. Câu luật quan trọng (luật gốc, điểm duyệt) thì viết lại thủ công cho tự nhiên, không chỉ dựa vào thay tự động.
4. Không sửa: lời nói nguyên văn của David trong ngoặc kép, lời trong video (luật video đúng nguyên văn lời David), sổ ghi lịch sử (nhật ký, lưu trữ, tài liệu tham khảo, nghiên cứu). Công cụ tự bỏ qua các vùng này.

5. **Tra soát chéo giữa các AI** (khi sửa nhiều câu luật, hoặc định kỳ): lấy ngẫu nhiên 20 câu ở các tệp luật, giao cho ít nhất một AI khác (Codex qua `automation/ai-team/codex-review.sh`, Gemini trên Chrome khi Gemini dòng lệnh không dùng được) cùng mẫu trả lời: mỗi câu một dòng "Nghĩa: … · Đứng riêng: ĐỦ NGHĨA hoặc THIẾU (thiếu gì)", chấm theo người đọc chuẩn ở mục "Chuẩn lời văn". Claude ghi câu trả lời của mình trước khi đọc câu trả lời của AI khác, rồi so: câu nào hai bên hiểu nghĩa khác nhau, hoặc ít nhất một bên báo thiếu, thì viết lại câu đó. Ghi kết quả vào `projects/ai-team/trial-log.md`.

## Giữ chuẩn tự động

- Mỗi lần đẩy GitHub, `automation/sync.sh` chạy công cụ và chặn khi còn mã đứng một mình.
- Tên trong mã (tên biến, tên hàm, tên lớp giao diện) do bộ kiểm tên trong mã `automation/wording/check-code-names.py` giữ, theo quy trình đặt tên và đổi tên (mã A11).
- Bộ soát sau việc `automation/post-task-review.sh` và lần tự kiểm mỗi sáng `automation/standards-check.sh` cũng chạy công cụ này.
- Công cụ nối dòng `automation/wording/join-wrapped-lines.py` giữ chuẩn mỗi dòng là trọn câu: chạy không có cờ thì liệt kê dòng bị ngắt giữa câu, chạy với `--apply` thì nối lại. `sync.sh`, `post-task-review.sh` và `standards-check.sh` chặn khi còn dòng bị ngắt giữa câu.

## Điểm duyệt

Không có điểm duyệt kế hoạch bốn phần (đã có quy trình). Câu về thông tin của David, màu chủ đạo, chữ ký nhận diện thì qua điểm duyệt thông tin về David.

## Tiêu chí nghiệm thu

- `python3 -I automation/wording/standalone-wording.py --all` báo không còn chỗ cần sửa.
- Lấy ngẫu nhiên 20 câu ở các tệp luật, đứng riêng vẫn hiểu đúng (một AI chưa tham gia việc chấm).
- Bộ kiểm liên kết, cây quy trình, hai lớp ngôn ngữ đều đạt.
