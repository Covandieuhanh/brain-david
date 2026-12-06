---
description: "Quy trình phiếu việc (mã A10) — phiếu việc: buộc mọi AI (Claude, Codex, AI khác) đi đủ từng bước của quy trình theo thứ tự, có bằng chứng; thiếu bước thì không giao được. Cách dùng, danh sách bước của các quy trình, cổng giao, cài cho Codex."
---

# Phiếu việc (quy trình phiếu việc, mã A10): mọi AI đi cùng một quy trình

**Vì sao có:** luật viết bằng chữ thì AI nào cũng có thể đọc sót hay bỏ bước. Codex đã bỏ bước "đi lại từ video gốc, chọn hiệu ứng theo nội dung" dù đã đọc skill dựng video tự quay `edit-video-by-style` (đợt dựng video gốc DJI 0057, ngày 27 và 28/11/2026). Phiếu việc chuyển quy trình từ "đọc rồi nhớ làm" thành **công cụ kiểm tra từng bước**: chưa đủ bước thì không đánh dấu được bước sau, không qua được cổng giao.

Máy bảo đảm **đủ bước, đúng thứ tự, đủ bằng chứng, đúng file đã kiểm**. Máy không bảo đảm **đẹp, đúng ý**: phần đó nằm ở các bước có `"visual_review": true` (cần mắt xem), AI ghi rõ đã xem gì, thấy gì.

## Khi nào dùng

Mọi việc cần đầu ra, với mọi AI. Câu hỏi nhanh, tra cứu, trao đổi để làm rõ thì không cần phiếu.

## Đầu vào

Quy trình của việc (tra ở [cây quy trình](../../process-tree.md)) và thư mục dự án. Quy trình đã có danh sách bước: xem bảng "Quy trình nào có danh sách bước riêng" ngay dưới, cùng `MONTAGE` (quy trình ghép nhiều video, chỉ để dựng lại dự án cũ tạo bằng khuôn ghép; dự án mới đi qua khuôn dựng duy nhất và mã B6), `ROOT` (quy trình gốc bảy bước cho mọi việc chưa có danh sách bước riêng, kể cả việc chưa có quy trình). Danh sách bước nằm ở `leaves/<mã quy trình>.json`.

## Quy trình nào có danh sách bước riêng

Xếp theo hai không gian làm việc ([cách nghĩ gốc](../../knowledge-base/root-thinking.md#hai-không-gian-làm-việc)): quy trình thuộc không gian quy trình (cùng đầu vào phải ra cùng kết quả, hoặc sai thì gây hại) có danh sách bước riêng hay có script chặn; quy trình thuộc không gian thế mạnh của AI đi qua phiếu quy trình gốc (`ROOT`), phần sáng tạo viết bằng mục đích, tiêu chí và ví dụ trong tệp quy trình.

| Nhóm | Quy trình | Cách giữ đúng |
|---|---|---|
| Không gian quy trình, có danh sách bước riêng | cài bộ não lên thiết bị mới (mã A2), nâng cấp bộ não (mã A4), học và lưu vào bộ não (mã A5), nghiên cứu hình mẫu (mã A8), đặt tên và đổi tên (mã A11), dùng bộ não trên thiết bị hay AI khác (mã A12), đóng năng lực thành gói (mã A15), đổi quy trình (mã A16), tổng hợp nỗi đau khách hàng (mã A17), đóng gói sản phẩm bán (mã A18), xử lý tài nguyên mới (mã B1), dựng video (mã B6), dựng podcast thành video đồ hoạ (mã B7), cắt đoạn nổi bật (mã B8), học từ video mẫu (mã B9), sắp xếp thư mục video (mã B16), kênh "4 phút mỗi ngày cùng David Cường" (mã B17), thiết lập kênh YouTube (mã B18), tạo ảnh (mã C3), góp ý ứng dụng web (mã C4), xây ứng dụng web (mã C5), thiết kế giao diện (mã C6), dữ liệu trên ứng dụng giao việc (mã C7), trang thiết kế giải pháp (mã C8), tổng hợp tin nhắn (mã E1), bot Sổ nhớ và lịch tự chạy (mã E3), trang Facebook (mã E4), truy cập từ xa (mã E5), ghép nhiều video cũ (`MONTAGE`) | `leaves/<mã quy trình>.json` |
| Không gian quy trình, script chặn thay cho phiếu | quy trình đồng bộ GitHub (mã A1), quy trình kiểm lời văn tự đủ nghĩa (mã A13), quy trình phiếu việc (mã A10, chính là công cụ này) | `automation/sync.sh`, `work-ticket.py` và các lệnh kiểm lời văn chạy trước mỗi lần đẩy GitHub; đẩy không qua được thì việc chưa xong |
| Nằm trong danh sách bước của quy trình khác | quy trình giao kết quả (mã A6), quy trình nhận tài nguyên (mã B2), quy trình lọc nội dung (mã B3), quy trình chuẩn bị gói đăng (mã B10), quy trình sửa video theo góp ý (mã B13) | giao kết quả là bước `deliver` của mọi phiếu; nhận tài nguyên và lọc nội dung là bước của quy trình xử lý tài nguyên mới (mã B1); gói đăng là bước đăng của quy trình dựng video; sửa theo góp ý làm trong chính phiếu dựng video |
| Không gian thế mạnh của AI hoặc việc hiếm | tự học và nhìn lại tuần (mã A3), hỏi lại và trình bốn phần (mã A7), lập bảng giao việc (mã A9), dùng đội AI (mã A14), tách video theo hướng công việc (mã B4), render đoạn thử (mã B5), ghi nhận video đã đăng (mã B11), đọc số liệu và hộp thư (mã B12), intro thương hiệu (mã B14), xem kho hiệu ứng (mã B15), trang cuộn (mã C1), điều khiển trình duyệt (mã C2), gom và đóng gói (mã E2) | phiếu quy trình gốc (`ROOT`): mục tiêu, phân vai, soát phần định giữ nguyên, soát độc lập, phiếu chấm ba phạm trù |

Quy trình mới thêm vào cây quy trình thì xếp vào một dòng của bảng này: thuộc không gian quy trình thì viết danh sách bước ngay khi quy trình đạt phiếu chấm lần đầu.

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
