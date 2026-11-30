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

## Bảng tên đầy đủ

Nguồn duy nhất là phần đầu `automation/wording/standalone-wording.py` (biến `PROCESS_NAMES`, `APPROVAL_POINTS`, `RULES`, `LAYERS`, `BLOCKS`, `LEARNING_TASKS`, `COLLECTION_TASKS`). Ví dụ:

| Cách viết tắt cũ | Viết đủ |
|---|---|
| mã điểm duyệt thứ nhất tới thứ tư | điểm duyệt kế hoạch bốn phần · điểm duyệt gửi tin, tài khoản và xoá · điểm duyệt thông tin về David · điểm xác nhận hai lần khi yêu cầu khác quy trình |
| mã quy trình đứng một mình | tên quy trình, mã trong ngoặc: quy trình phiếu việc (mã A10) |
| số luật của `AGENTS.md` | luật ngôn ngữ chuẩn · luật bốn bước làm việc · luật video đúng nguyên văn lời David · luật không tự động vào mạng xã hội và quyền riêng tư · luật xác nhận hai lần trước khi đổi quy trình · luật một GitHub công khai giữ toàn bộ bộ não |
| số tầng của trục tri thức | tầng 0 (trục) · tầng 1 (nguyên lý) · tầng 2 (quy trình) · tầng 3 (dữ liệu) |
| số khối của tư duy gốc | khối 1 (Bóc tách) · khối 2 (Hành động) · khối 3 (Học và thay đổi) · khối 4 (Nghiên cứu và phát triển) |
| "lá" của cây quy trình | quy trình (một việc cụ thể trong cây quy trình) | <!-- keep-old-name -->

Thêm quy trình mới vào cây quy trình thì thêm tên đầy đủ của nó vào biến `PROCESS_NAMES` trong cùng lần sửa.

## Các bước

1. Viết theo chuẩn ở trên ngay từ đầu.
2. Chạy `python3 -I automation/wording/standalone-wording.py` (kiểm tệp mới hoặc vừa sửa). Còn chỗ cần sửa thì chạy `--all --apply`, rồi **đọc lại từng câu vừa thay** như người không có ngữ cảnh, viết lại câu nào còn gượng hay lặp ý.
3. Câu luật quan trọng (luật gốc, điểm duyệt) thì viết lại bằng tay cho tự nhiên, không chỉ dựa vào thay tự động.
4. Không sửa: lời nói nguyên văn của David trong ngoặc kép, lời trong video (luật video đúng nguyên văn lời David), sổ ghi lịch sử (nhật ký, lưu trữ, tài liệu tham khảo, nghiên cứu). Công cụ tự bỏ qua các vùng này.

## Giữ chuẩn tự động

- Mỗi lần đẩy GitHub, `automation/sync.sh` chạy công cụ và chặn khi còn mã đứng một mình.
- Bộ soát sau việc `automation/post-task-review.sh` và lần tự kiểm mỗi sáng `automation/standards-check.sh` cũng chạy công cụ này.

## Điểm duyệt

Không có điểm duyệt kế hoạch bốn phần (đã có quy trình). Câu về thông tin của David, màu chủ đạo, chữ ký nhận diện thì qua điểm duyệt thông tin về David.

## Tiêu chí nghiệm thu

- `python3 -I automation/wording/standalone-wording.py --all` báo không còn chỗ cần sửa.
- Lấy ngẫu nhiên 20 câu ở các tệp luật, đứng riêng vẫn hiểu đúng (một AI chưa tham gia việc chấm).
- Bộ kiểm liên kết, cây quy trình, hai lớp ngôn ngữ đều đạt.
