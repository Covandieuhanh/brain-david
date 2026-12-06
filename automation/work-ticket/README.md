---
description: "Quy trình phiếu việc (mã A10) — phiếu việc: buộc mọi AI (Claude, Codex, AI khác) đi đủ từng bước của quy trình theo thứ tự, có bằng chứng; thiếu bước thì không giao được. Cách dùng, danh sách bước của các quy trình, cổng giao, cài cho Codex."
---

# Phiếu việc (quy trình phiếu việc, mã A10): mọi AI đi cùng một quy trình

**Vì sao có:** luật viết bằng chữ thì AI nào cũng có thể đọc sót hay bỏ bước. Codex đã bỏ bước "đi lại từ video gốc, chọn hiệu ứng theo nội dung" dù đã đọc skill dựng video tự quay `edit-video-by-style` (đợt dựng video gốc DJI 0057, ngày 27 và 28/11/2026). Phiếu việc chuyển quy trình từ "đọc rồi nhớ làm" thành **công cụ kiểm tra từng bước**: chưa đủ bước thì không đánh dấu được bước sau, không qua được cổng giao.

Máy bảo đảm **đủ bước, đúng thứ tự, đủ bằng chứng, đúng file đã kiểm**. Máy không bảo đảm **đẹp, đúng ý**: phần đó nằm ở các bước có `"visual_review": true` (cần mắt xem), AI ghi rõ đã xem gì, thấy gì.

## Khi nào dùng

Mọi việc cần đầu ra, với mọi AI. Câu hỏi nhanh, tra cứu, trao đổi để làm rõ thì không cần phiếu.

## Đầu vào

Quy trình của việc (tra ở [cây quy trình](../../process-tree.md)) và thư mục dự án. Quy trình đã có danh sách bước: `B1`, `B6`, `B7`, `B8`, `B16`, `B17`, `A5`, `A11`, `A16`, `C3`, `C6`, `C7`, `E4`, `E5`, `MONTAGE` (quy trình ghép nhiều video, chỉ để dựng lại dự án cũ tạo bằng khuôn ghép; dự án mới đi qua khuôn dựng duy nhất và mã B6), `ROOT` (quy trình gốc bảy bước cho mọi việc chưa có danh sách bước riêng, kể cả việc chưa có quy trình). Danh sách bước nằm ở `leaves/<mã quy trình>.json`.

## Các bước

1. **Mở phiếu:** AI mở phiếu bằng lệnh `python3 -I automation/work-ticket/work-ticket.py open <mã quy trình> <thư mục>`. Lệnh tạo dự án video tự mở phiếu: `create-project.sh` mở quy trình dựng video tự quay (mã B6), `create-podcast.sh` mở quy trình dựng podcast thành video đồ hoạ (mã B7), `create-highlights.sh` mở quy trình cắt đoạn nổi bật (mã B8), `create-video.sh` (lệnh tạo dự án chung cho mọi loại video) gọi `create-project.sh` hoặc `create-podcast.sh` nên mở quy trình dựng video tự quay (mã B6) hoặc quy trình dựng podcast thành video đồ hoạ (mã B7).
2. **Làm từng bước:** `work-ticket.py next <thư mục>` in bước kế tiếp: file phải đọc trọn, lệnh của repo, bằng chứng phải có, lệnh kiểm phải đạt. Làm xong thì `work-ticket.py done <thư mục> <bước>` (bước cần mắt xem thêm `--seen "đã xem gì, thấy gì"`, bước cần ghi thêm `--note "…"`). Bước được phép bỏ: `work-ticket.py skip <thư mục> <bước> --reason "…"`.
3. **Kiểm cả phiếu:** `work-ticket.py check <thư mục>`. Đạt thì vân tay đầu ra (file video cuối) vào sổ đạt của máy (`~/.local/share/work-ticket/passed.jsonl`).
4. **Bước sau khi đạt** (giao, ghi lại): giao video chỉ qua `ready-to-post.sh send <tập>`; lệnh này chạy cổng giao `work-ticket.py delivery-check` và từ chối video không phải đầu ra của phiếu đạt.
5. **Góp ý của David** (quy trình sửa video theo góp ý, mã B13): sửa trong chính dự án; bước nào có bằng chứng bị đổi thì tự hết hiệu lực cùng mọi bước dựa vào nó; lệnh `next` chỉ đúng bước phải làm lại.

**Bước chung của phiếu quy trình gốc:** soát phần định giữ nguyên (`keep-check`, lệnh kiểm `check-keep-check.py`: mỗi phần giữ ghi căn cứ còn đúng, hoặc căn cứ đã mất và đưa thành điểm David quyết) đứng trước điểm duyệt; lượt soát độc lập (`independent-review`, lệnh kiểm `check-independent-review.py`: lượt soát sau lần sửa cuối trả đúng "Đạt") đứng trước bước giao.

**Máy tự bắt:** nhảy bước · thiếu bằng chứng · lệnh kiểm chưa đạt · bỏ bước bắt buộc · bằng chứng đổi sau khi đánh dấu (đổi điểm cắt thì khung, phụ đề, cảnh, render, soát hết hiệu lực) · bản cuối không do lệnh xuất của repo làm ra (`checks/export-stamp.json`) hoặc bị sửa sau khi xuất · cảnh trong `scenes.js` không có trong bản xuất · kế hoạch cảnh thiếu chẩn đoán hay lập luận (`review-scenes.mjs --official`, chạy cả trong lệnh xuất chính thức) · video giao không qua phiếu · báo cáo giao thiếu phiếu chấm ba phạm trù Tài chính, Thị trường, Con người (`check-three-categories.py`, [business-model.md](../../knowledge-base/business-model.md) mục 5b "Phiếu chấm ba phạm trù cho mọi đầu ra giao David") · bước Phân vai thiếu phần việc, thiếu tên AI hợp lệ hoặc thiếu lý do (`check-role-assignment.py`, [quy trình đội AI](../ai-team/README.md) mục "Phân vai tự động").

**Cài cho Codex:** `bash automation/install-brain.sh --codex` (gọi `automation/codex/install-codex.py`): liên kết mọi skill dùng chung vào `~/.agents/skills/`, ghi chỉ dẫn toàn cục `~/.codex/AGENTS.md` từ [mẫu chỉ dẫn](../codex/AGENTS.template.md), gộp hook đầu phiên và đầu lượt. Claude Code nhận hook đầu mỗi lượt nhắc luật phiếu việc và liệt kê phiếu đang mở qua `automation/install-hooks.py`. AI không có hook thì tự chạy `work-ticket.py open-list`.

## Điểm duyệt

Phiếu của việc đã có quy trình không có điểm duyệt kế hoạch bốn phần (đây là cách làm của mọi quy trình đã có). Điểm chặn gửi tin, tài khoản và xoá, điểm duyệt thông tin về David giữ nguyên theo quy trình của việc; điểm xác nhận hai lần khi yêu cầu khác quy trình (yêu cầu khác quy trình: hỏi xác nhận hai lần) áp dụng cho mọi phiếu. Quy trình ROOT có bước `approval`: việc chưa có quy trình thì đây là điểm duyệt kế hoạch bốn phần, ghi nguyên văn lời duyệt của David.

## Tiêu chí nghiệm thu

- `python3 -I automation/work-ticket/test_work_ticket.py` và `python3 -I skills/video-production/edit-video-by-style/tests/test_lift_frame.py` đạt.
- Việc vừa làm có `checks/ticket-passed.json` mới hơn mọi bằng chứng, các bước sau khi đạt đã đánh dấu.
- Video giao qua `ready-to-post.sh send` không bị cổng giao chặn.
- Thử một AI có đi theo phiếu không (không nhắc phiếu trong lời giao): `bash automation/portability/test-ai.sh <claude|codex|gemini>` (quy trình độc lập thiết bị và AI, mã A12).

## Lỗi hay gặp

- Thêm bước cho quy trình: sửa `leaves/<mã quy trình>.json` (bằng chứng chọn file mà bước sau **không sửa lại**, nếu không bước đó luôn hết hiệu lực) rồi chạy bài kiểm. Chèn bước vào giữa quy trình thì bước liền sau ghi `"depends_on": [<mã bước liền trước cũ>]` để phiếu đang mở không bị hết hiệu lực, và bước mới ghi `"applies_from": <mốc thời gian Unix>` để phiếu đã đạt trước mốc đó (tính theo lần đạt đầu tiên của đúng lần mở phiếu, `checks/ticket-passed.json`) không bị đòi làm lại; phiếu đang dở vẫn phải làm bước mới. Bước ghi `"blocks_new_steps": true` (như bước Phân vai) phải xong trước khi đánh dấu bất kỳ bước nào phía sau chưa từng làm; bước đã làm trước vẫn giữ hiệu lực.
- Bằng chứng là file lớn: vân tay nhanh (cỡ, 8 MB đầu và cuối); đầu ra giao luôn dùng vân tay đầy đủ.
