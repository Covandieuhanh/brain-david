---
description: "Báo cáo trạng thái: chỉ ghi việc còn mở (đang làm chưa xong, chờ David quyết định, câu hỏi mở), mỗi dòng có ngày và bước tiếp theo; việc xong chuyển sang projects/packaged/. Cập nhật cuối mỗi việc."
---

# Trạng thái hiện tại

Cập nhật 25/11/2026 (máy Windows). **Luật của file này:** chỉ giữ việc còn mở, mỗi dòng có ngày và bước tiếp theo; việc đã xong, hoặc quá 14 ngày
không ai cập nhật, thì chuyển sang `projects/packaged/` (bản cũ tới 23/11: [2026-11-25-old-status-report.md](projects/packaged/2026-11-25-old-status-report.md)).
Với video, sổ [projects/content-catalog.md](projects/content-catalog.md) là nguồn đáng tin hơn file này. Khi có máy, AI kiểm tra lại trên máy trước khi báo David.

## Ưu tiên

Tạo doanh thu (David chốt 13/11/2026), ba hướng chạy song song (`knowledge-base/david.md` 4.1, 4.3). Thứ tự khi phải chọn: giải pháp công nghệ AI — gói cá nhân và giải pháp cho tổ chức qua đội đối tác David tổng điều hành từ 18/11 ([technology-package-sales-funnel.md](projects/technology-package-sales-funnel.md)), rồi Giai đoạn 1 trainer (1–3 trường hợp thực tế), rồi kênh tài chính David Trần Official.

## Đang làm chưa xong

| Việc | Tình trạng | Bước tiếp theo |
|---|---|---|
| Đội AI và đổi tài khoản Claude (quy trình đội AI, mã A14; David duyệt 29/11: "Duyệt") | Đã xong: 30/11 lượt thử 3 là việc thật đầu tiên của cả đội (Gemini nghiên cứu, ChatGPT đóng vai khách hàng, Codex soát, Claude kiểm nguồn và tổng hợp), đạt, ghi ở `projects/ai-team/trial-log.md`; Claude Code giao Codex soát chỉ đọc qua `automation/ai-team/codex-review.sh`; lượt thử Codex tìm 7 lỗi thật so với 3 của Claude tự soát, kết luận giữ Codex để kiểm độc lập (`projects/ai-team/trial-log.md`); `check-accounts.sh` có dòng kiểm Codex. Ngày 30/11 cài đủ đường gọi: Gemini CLI và `automation/ai-team/gemini-research.sh` (chỉ đọc), ChatGPT, Gemini, NotebookLM trên Chrome qua Claude in Chrome (đã thử Gemini web đạt) | Gemini CLI không dùng được với tài khoản cá nhân (Google ngừng hỗ trợ 30/11), nghiên cứu giao Gemini trên Chrome đã thử đạt; 30/11 David đã đăng nhập tài khoản Claude mới trong app và Claude in Chrome (đã kiểm nối được), còn Claude trong Terminal chưa đăng nhập (David chạy `claude auth login` để bot và lịch tự chạy dùng được); đổi tài khoản Claude theo `setup-guide.md` mục đổi tài khoản (trước khi đăng xuất, lưu trang Artifact và Claude Docs còn cần); sau đó thử NotebookLM đối chiếu nguồn ba tầng làm chủ |
| Phiếu việc: mọi AI đi đủ quy trình (quy trình phiếu việc, mã A10, David duyệt 29/11: "dù là ai nào sử dụng bộ não thì mục tiêu cũng phải là chạy được theo toàn bộ quy trình giống nhau") | Đã có: `automation/work-ticket/` (quy trình xử lý tài nguyên mới, mã B1; quy trình dựng video tự quay, mã B6; quy trình dựng podcast thành video đồ hoạ, mã B7, quy trình cắt đoạn nổi bật (mã B8), MONTAGE, ROOT), cổng giao trong `ready-to-post.sh send`, dấu xuất chính thức, `check-final.py`, `check-source.py`, nâng khung theo cảnh; Codex trên Mac đã cài (`install-brain.sh --codex`). Độc lập AI: đường dẫn skill tính từ repo, bảng công cụ riêng từng AI, lối vào Gemini/Antigravity/Copilot, tự học từ phiên Codex, `check-ai-independence.py` chặn khi đẩy. Video cũ trong `~/Movies/ready-to-post/` chưa qua phiếu nên `ready-to-post.sh send` chặn nếu gửi lại | David mở Codex, vào `/hooks` chọn Trust cho hai hook mới; lần dựng thật đầu tiên bằng Codex: đối chiếu phiếu với video ra, sửa quy trình nếu còn lọt |
| Hai lớp ngôn ngữ (quy trình đặt tên và đổi tên, mã A11, David duyệt 29/11: "đã chuẩn là chuẩn giống nhau hết từ máy đến drive"; "chuẩn hoá và xoá hết các phần thừa") | Đã xong trên Mac chính, mọi nơi làm việc (David 29/11: "mọi nơi làm việc đều phải chuẩn như vậy"): repo, `~/Documents` (`1-career`, `2-personal`, sổ nhớ `notebook-bot`, Obsidian, tệp lẻ), `~/Movies` (cả tên tập), Drive (tên tập, sao lưu, tên tài liệu Google; trừ Làng Taiga), bộ não Veltrix (`~/Documents/brain-veltrix`), tệp trạng thái bot, kho phiếu, bộ nhớ đệm. Ngoại lệ: tên riêng, mã cảnh dự án cũ, thư mục khoá bot, ứng dụng ngoài (ChatGPT, Codex, Zoom). Công cụ: `rename.py`, `rename-by-map.py` (bảng riêng ngoài repo), `find-old-names.py`; bộ kiểm chặn từ mới chưa có trong từ vựng | Máy khác đã cài trước 29/11 (máy Windows dựng video): chạy một lần `bash automation/rename/migrate-device.sh` (chuyển cả thư mục repo sang `brain-david`). Codex: vào `/hooks` chọn Trust |
| Gom video theo video gốc (quy trình gom video theo video gốc và dọn máy, mã B16; David xác nhận hai lần 29/11: "ok làm và sửa quy trình gom video theo gốc nhé") | Đã xong phần Drive và quy trình: Drive chỉ còn `videos/<mã video gốc>/` (bỏ `deliverables/`, `mac-backup/video/`, `source-footage/`); script tạo dự án, giao, lưu Drive, dọn, trang xem kết quả theo cấu trúc mới | Xoá bản trên Mac sau khi Drive báo tải lên xong; máy Windows chạy `bash automation/rename/migrate-device.sh` để biết thư mục kiểu cũ còn sót |
| Lời văn tự đủ nghĩa (quy trình viết lời văn tự đủ nghĩa, mã A13; David duyệt 29/11: "oke theo đề xuất") | Đã xong: sáu luật có tên đầy đủ; mã điểm duyệt, mã quy trình, số luật, số tầng đứng một mình đã thay bằng tên đầy đủ ở luật, quy trình, skill, ghi nhớ; công cụ `automation/wording/standalone-wording.py` chặn khi đẩy GitHub, trong bộ soát sau việc và lần tự kiểm mỗi sáng | Còn lại: số mục ("mục 2") có kèm tên tệp vẫn giữ làm chỗ trích dẫn; khi sửa một tệp thì thêm tên mục vào sau số mục |
| Một GitHub duy nhất (David duyệt 29/11: "gộp hết mọi thứ vào link github công khai brain-david") | Đã xong: gộp repo riêng (71 tệp giống hệt), bỏ chế độ hai repo, bỏ phần thừa; repo riêng tư bo-nao-david-mac đã xoá trên GitHub | — |
| Độc lập thiết bị và AI (quy trình độc lập thiết bị và AI, mã A12, David duyệt 29/11) | Đã xong: bộ kiểm hệ điều hành; bài thử máy sạch đạt 25/25 trên macOS và Ubuntu (GitHub tự chạy mỗi lần đẩy); Claude chỉ đọc repo và Codex tự đi đủ 7/7 bước phiếu việc | Gemini, Antigravity, Cursor, Copilot chưa cài trên máy nên chưa thử thật: cài và đăng nhập rồi chạy `bash automation/portability/test-ai.sh gemini` |
| Bản xem đủ kho hiệu ứng (quy trình dựng bản xem kho hiệu ứng, mã B15, 28/11) | Bản 2 trên Drive `deliverables/episode-effect-library-2711/`: chỉ hiệu ứng có mẫu, giao diện lấy đúng mẫu; ngang 10:40 (43 cảnh), dọc 1:29 | Chờ David xem; chờ đường dẫn reel MagentX để đo trên dưới, ô tròn, thẻ câu hỏi |
| Bot Sổ nhớ: bộ nhận tin không cần Claude + chuyển tin sang bot Điều hành + tự kiểm hằng ngày (David duyệt 28/11, dừng giữa chừng theo lời David "làm sau nhé") | Đã viết, **chưa bật**: `automation/notebook-bot/receive-messages.py`, `reply.py`, `settings-processing.json`, luật nháp `bot-rules.draft.md`, chế độ `--chuyen` trong `operations-bot/bot.py`, nhánh `MOI` trong `bot-watchdog.sh` (tắt khi chưa có file `.status/new-message-received`). Bot đang chạy vẫn theo cách cũ | Còn: `cai-nhan-tin.sh` (launchd `com.david.notebook-receiver`), `measure-bot.py` đọc `notebook-message.log`, lịch `[TU-KIEM]` 05:30 + bot-watchdog kiểm 06:30, chạy thử, bật công tắc, chép `bot-rules.draft.md` đè `bot-rules.md`, ghi README |
| Ba video bản dài từ buổi DJI_0031 (25/11, máy Windows): hàng hoá 5:10 · tập trung một đường 12:56 · AI may đo 3:39 | Đã xong, nằm trên Drive `deliverables/<tập>/` và `_session-dji0031-2511/`, bản xem nhanh ở `D:\ket-qua-dji0031-2511`; **chưa duyệt** | David xem; David nói "chốt" thì AI xoá bản gốc theo quy trình; gói đăng để sẵn, David tự đăng; phụ đề ở các mốc "cần nghe lại" ghi trong gói đăng |
| Giữ gốc bộ não ổn định (25/11) | Đã xong: sổ dẫn chứng gốc và cổng kiểm soát `root-control-gate.py`, ngôn từ chuẩn toàn bộ não (`check-wording.py`), AI mới làm bài kiểm đạt 21/21 và 10/10 | Theo dõi lần đẩy GitHub tới: cổng kiểm soát chặn đúng; ý mới vào tầng 3 (dữ liệu) trước rồi mới thăng cấp |
| Kiểm chất lượng giữa thiết bị, AI và phiên mới (26/11) | Sau [đợt đánh giá 25–26/11](projects/upgrades/review-2026-11-25.md), đã bổ sung chuẩn bắt buộc, phạm vi sáng tạo và [các trường hợp thực hành](knowledge-base/quiz/practice.md) | Chạy cùng đầu vào trên các cấu hình David dùng; ghi kết quả theo từng tiêu chí và số vòng sửa |

## Chờ David quyết định (câu hỏi mở từ trước, chưa thấy trả lời)

- (05–07/11) Cắt lại Clip 1 và 2 của "Đi trainer" theo luật mới? · "bạn ấy" hay "bạn em" ở khoảng 5:12 video dài "Mục tiêu"? · kế hoạch đăng "Đi trainer".
- (19/11) Trên Mac chạy một lần lệnh `! sudo pmset repeat wakeorpoweron MTWRFSU 06:55:00` để lịch 7:00 chạy được khi Mac ngủ.
- Fanpage: đổi tên thành "David Trần - Trainer định hướng", ảnh bìa còn chữ kinh doanh cũ · TikTok: gỡ liên kết ahasale, quyết định ẩn hay giữ video cũ chạm lằn ranh.

## Việc phải nhớ về sau

- 17/11: việc tổng hợp tin nhắn giao qua Telegram tự mở phiên kèm `--chrome` (assign-task.sh nhận các từ khoá: tổng hợp tin, message-digest, Zalo, Messenger). Phiên lịch 7:00 vốn đã có Chrome.

- Việc sang Đức chỉ là dự định, AI không tính vào việc đang làm tới khi David khẳng định. AI không tư vấn thuế hay pháp lý thay họ.
- Cần tìm: người giữ nhịp kênh video.
- Sách CCL Press do David tự mua, không dùng bản không rõ nguồn gốc.
- Bot Sổ nhớ: máy gõ tin vào bot bằng bộ đệm screen (`stuff` âm thầm làm mất tin dài hơn khoảng 1024 byte, từng làm rơi khung hỏi thói quen 11:00 và 16:00 ngày 14/11). Tin dạng thẻ do máy gửi chỉ tính là đã gửi khi bot nhận; sổ trên máy ghi "bot da nhan" / "gui thang" trong `.status/bot-watchdog.log`.

## Sao lưu

Xem [setup-guide.md](setup-guide.md) mục 1 và 5. Repo chỉ giữ bộ não, việc làm chưa xong và mẫu; thành phẩm nằm ở Drive `deliverables/`.
