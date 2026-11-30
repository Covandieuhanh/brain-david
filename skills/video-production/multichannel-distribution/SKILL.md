---
name: multichannel-distribution
description: Quy trình trọn gói của David — từ MỘT tài nguyên (video quay, ghi âm, bài nói tự phát; thường không kèm yêu cầu), Claude tự lọc theo hồ sơ David, quyết định có đáng làm không và làm thành sản phẩm gì, rồi tự làm trọn không dừng giữa chừng (đã có quy trình nên tự động hoàn toàn): dựng bản dài và clip ngắn, soạn bài theo giọng David cho từng kênh, bàn giao lên Drive và trang xem kết quả (localhost:8765); khi có góp ý thì Claude render lại toàn bộ; Claude không đăng: gói đăng chuẩn bị đủ cho YouTube, trang Facebook, TikTok, David tự đăng; sau khi David đăng thì Claude đọc số liệu. Dùng khi David gửi video hoặc ghi âm mới, bỏ file vào thư mục video gốc trên Drive (videos/<mã video gốc>/source), nói "có video mới", "đăng giúp", "đăng lên các kênh", "làm bài đăng", "lọc nội dung này", "/multichannel-distribution" — kể cả khi chỉ gửi file mà không nói gì.
---

# Đăng đa kênh — một lần nói thì đủ bài cho mọi kênh

> **Thẻ bước (bắt buộc với mọi AI, quy trình phiếu việc (mã A10)):** dự án tạo bằng tay: `work-ticket.py open B1 ~/Movies/videos/<mã video gốc>/<ngày>-<tên>` ngay khi nhận tài nguyên; bản dài và clip có phiếu riêng thì phiếu việc quy trình **quy trình xử lý tài nguyên mới (mã B1)** tự mở. Mỗi bước: `python3 -I <repo>/automation/work-ticket/work-ticket.py next <dự án>` → đọc trọn file nó chỉ → chạy đúng lệnh của repo → `work-ticket.py done <dự án> <bước>`. Thứ tự bước, bằng chứng và lệnh kiểm: `automation/work-ticket/leaves/B1.json`. Không báo hoàn thành khi `work-ticket.py check <dự án>` chưa đạt; giao chỉ qua `ready-to-post.sh send`. Làm từ video gốc trong dự án mới; chỉ sửa bản cũ khi David nói "sửa". Không viết script thay lệnh xuất (`export-final.py`, `export-show.mjs`) hay lệnh chuẩn âm.

**Đọc trước:** `../../working-standards.md` · `../shared-rules.md`. File khác chỉ đọc ở đúng bước cần (cột cuối bảng quy trình).

**Vai trò:** nội dung là của David (nói tự do, có cảm xúc, không theo mẫu). Claude phụ trách nhận diện, lọc, thẩm mỹ, nhịp,
phân phối, đăng và đo lường. Mọi bài có mục tiêu: tạo tương tác đúng nền tảng, dẫn tới chuyển đổi, cuối cùng là người xem nhắn "gỡ".

## Mục tiêu
Khi nhận một tài nguyên, Claude làm liên tục tới **kết quả xem được**: bản dài, clip ngắn, thumbnail, bài đăng, nằm sẵn trên trang
xem kết quả (`python3 automation/results-viewer.py` mở localhost:8765; trang tự tổng hợp các tập trong `~/Movies/videos/` và Drive `videos/` (gom theo video gốc, cùng đường dẫn),
cả thư mục `ready-to-post/` của từng tập, và sổ danh mục; giữ đúng tên `2-full-version/publishing/`, `3-highlights/clip-X/`, `cuts/X.md`, `posting.md` thì trang hiện đủ). Đây là quy trình đã có nên Claude không trình bốn phần, không dừng chờ ở bước nào trước khi xong: nếu David
chưa hài lòng thì David góp ý, rồi Claude render lại toàn bộ. Claude **không đăng** lên mạng xã hội (AGENTS, luật không tự động vào mạng xã hội và quyền riêng tư): gói đăng Claude tự sắp xếp đủ theo sản phẩm, David tự đăng. **Dọn sau khi bàn giao** làm khi David nói "chốt" (`process-tree.md` mục 1), không hỏi lại.

**Không có bước duyệt bốn phần** (`working-standards.md` mục 2): nhận tài nguyên và lọc (bước 0–1 dưới) xong thì Claude dựng luôn theo phiếu lọc (làm thành gì, khung, số clip, kênh theo mặc định của skill), chạy liên tục như dưới; phiếu lọc ghi vào báo cáo.

## Quy trình (làm liên tục, không dừng chờ)
| # | Bước | Đọc / dùng |
|---|---|---|
| 0 | **Nhận tài nguyên** (link Drive / YouTube, file trong chat, thư mục `source/` trên Drive: `references/receive-resources.md`) → `~/Movies/videos/<mã video gốc>/source/` (mã video gốc: `storage-location.sh`). Chép lời **theo từng phân đoạn ngắn rồi hợp nhất** (`edit-video-by-style/scripts/transcribe-by-chunks.py`, chính xác hơn chép cả file nhất là nơi ồn); đo độ dài, khung, chất lượng | khối 01 |
| 1 | **Lọc + phân hướng** (ghi phiếu vào dự án; phiếu là nguồn của kế hoạch dựng, không có cổng duyệt): chia đoạn theo ý, gán đủ ba hướng, mỗi hướng có ý trọn ra một bản riêng (khối 00 mục 0b) → ghi `direction-split.md` của tập + mục nhật ký từng hướng `projects/content-log/` (luôn ghi, kể cả tập không dựng); đối chiếu kho 100 video, 5 tiêu chí, lằn ranh, kết luận, kênh, giờ, loại dựng. Bước 2–4 làm cho từng bản theo hướng. ⛔ / 👤 / 🗂 → không dựng, chỉ ghi sổ, báo một dòng; lằn ranh → không lấy đoạn đó làm chữ đồ hoạ, tiêu đề, mô tả | khối 00 · `projects/content-plan-100-videos.md` · `../brand-profiles/channel.json` · sổ `~/Movies/_content-catalog/content-catalog.md` |
| 2 | **Dựng bản dài** theo loại (`edit-video-by-style` / `edit-podcast`); nhiều file cùng một buổi nói → nối file, dựng mẫu 1 video; mỗi bản theo hướng chẩn đoán riêng (`../layout-design/selection-guide.md`, không chép kịch bản bản khác). Trong lúc render chạy nền: soạn bài đăng (bước 3) và chọn ý clip ngắn | skill dựng |
| 3 | **Bài đăng** từng kênh vào `publishing/publishing.md`: YouTube (3 tiêu đề, mô tả, chương, thumbnail nếu ngang) · Reels / bài trang · TikTok caption · câu chia sẻ Facebook cá nhân · bình luận ghim · bài Mời "gỡ" theo tỉ lệ | khối 15 · `../brand-profiles/david-brand-voice.md` |
| 4 | **Clip ngắn**: chọn ý trọn then chốt nhất theo bốn câu hỏi (luôn có, hoặc ghi lý do không có) và **dựng luôn** sau khi bản dài render xong (render nối tiếp, không song song) | `cut-highlights` |
| 5 | **Kiểm + giao**: khung hình, âm lượng (khối 17, 09); chép bản cuối (bản dài, clip, thumbnail, `publishing.md`, `posting.md`) vào `<tập>/ready-to-post/long-version|highlight/` rồi `ready-to-post.sh send <tên>` (tự làm bản xem nhẹ, lên Drive cùng đường dẫn giống hệt, trang xem kết quả đọc từ đây); buổi tách nhiều hướng thì thêm `ready-to-post.sh session <buổi>` (kết quả chung của buổi, `../edit-video-by-style/references/split-by-direction.md` bước 5). **Làm ra gì thì lên Drive đủ hết**, so khớp rồi mới báo; gửi bản xem < 30 MB; khi David chốt bản cuối (điểm duyệt gửi tin, tài khoản và xoá) mới chuyển dự án dựng lên Drive bằng `save-to-drive.sh` — **Mac chỉ giữ bản cuối chưa đăng**; ghi sổ; báo Telegram một lần | khối 17 · ghi nhớ `video-transfer-via-drive` · `../edit-video-by-style/scripts/ready-to-post.sh` |
| 6 | **Góp ý của David** (góp ý trong phạm vi quy trình là lời duyệt cho chính thay đổi đó; góp ý làm khác quy trình qua điểm xác nhận hai lần khi yêu cầu khác quy trình, đổi màu chủ đạo hay chữ ký nhận diện qua điểm duyệt thông tin về David; `process-tree.md` mục 1) → sửa skill / kịch bản đúng chỗ rồi **render lại toàn bộ luôn**, giao lại như bước 5 (không chờ chữ "render") | `../shared-rules.md` mục 8 |
| 7 | **David tự đăng** (Claude không đăng): gói đăng đủ ở `<tập>/ready-to-post/` trên máy và trên Drive cùng đường dẫn (bản cuối, `posting.md`: tiêu đề, mô tả, bài từng kênh, bình luận ghim, ảnh bìa, lịch gợi ý). David báo "đã đăng <tập>" → ghi liên kết vào sổ danh mục, `ready-to-post.sh done episode-<name>` (kiểm Drive rồi mới xoá bản Mac) | khối 15 |
| 8 | **Sau 24 giờ / 7 ngày** *(bước nhẹ)*: hộp thư, số "gỡ", số liệu → `metrics.md` + sổ → 1–3 đề xuất | khối 20, 16 |

Với bước có nhãn *(bước nhẹ)*, Claude nhắc đổi sang mô hình chi phí thấp hơn (`../../working-standards.md` mục 3).

## Luật riêng của skill
- Chung (tiết kiệm, lệnh nền, báo cáo): `working-standards.md`. Video (nhạc, chữ nguyên văn, video dài không cắt, ảnh chỉ Việt Nam): `shared-rules.md`; hình của chính video: khối 14.
- Claude không đăng bài, không đụng mật khẩu, cài đặt tài khoản mạng xã hội (AGENTS, luật không tự động vào mạng xã hội và quyền riêng tư); khối 19 tạm ngưng.
- **Sổ danh mục là nơi duy nhất ghi trạng thái** (lọc → dựng → xong → đã đăng + link).
- **Thiết bị chỉ dựng video** (cài bằng `install-brain.sh --video-only`: Windows qua WSL2, Mac khác): bước 0–6 làm giống hệt Mac chính. Bàn giao bằng `ready-to-post.sh send <tên>`; máy Windows này giữ đăng nhập Google Drive nhưng không đồng bộ về máy (`projects/drive-storage.md` mục "Máy Windows": lệnh tự chép từ phía Windows lên `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/`, dự án bằng `save-to-drive.sh`); không có trang xem kết quả và không có bot Telegram (`report.sh` chỉ chạy trên Mac chính, `automation/mac-only-list.txt`): bỏ bước báo Telegram, báo kết quả ngay trong chat. Bước 7: gói đăng ở `<tập>/ready-to-post/`, David tự đăng. Video gốc tải bằng link David gửi.
- **Xác định David trong khung trước khi gắn nhãn** (lời David: đã có rất nhiều ảnh và video mặt David thì không được để "chưa phân biệt được ai là David"): trước phân hướng, mở ảnh mẫu mặt David ở Drive `Tài nguyên làm video/mau-mat-david/` (và khung các tập cũ đã dựng) rồi so với khung của tập; ghi vào `direction-split.md` "David là người … (vị trí, đặc điểm)". Người còn lại là người khác (đối tác / khách). Claude không suy luận từ nội dung lời nói khi đã so sánh được bằng hình.
- Báo cáo cuối ngắn gọn: ở đâu (trang xem kết quả + Drive), phiếu chấm Tài chính, Thị trường, Con người (`knowledge-base/business-model.md` mục 5b), đã chọn X vì Y, tên riêng cần xác nhận, cảnh báo (lệch nhánh, thiếu bài Mời, kho < 4 video, lịch trống).

## Tiêu chí nghiệm thu
1. Bản dài + bản xem nhẹ + clip ngắn + thumbnail (khi ngang) + `publishing.md` (và kết quả chung của buổi trong `ready-to-post/` của tập phân hướng khi tách theo hướng, lệnh `ready-to-post.sh session`) đều có trên Drive `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/` và ở `<tập>/ready-to-post/`, hiện trên trang xem kết quả và trang Chờ đăng (`localhost:8765/mac`, cột ✅). Thiết bị chỉ dựng video: chỉ cần có trên Drive `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/` và `<tập>/ready-to-post/` (chưa lên được thì báo rõ vì sao).
2. Không dừng hỏi giữa chừng (trừ điểm duyệt gửi tin, tài khoản và xoá, điểm duyệt thông tin về David, điểm xác nhận hai lần khi yêu cầu khác quy trình; quy trình sai thì sửa quy trình rồi làm tiếp); mọi lựa chọn ghi "đã chọn X vì Y" trong báo cáo cuối.
3. Bài đủ kênh theo kết luận, đúng giọng David, kiểu dẫn dắt khớp tỉ lệ.
4. Khi có góp ý, Claude đã render lại toàn bộ và bàn giao lại, không chờ nhắc.
5. Claude không đăng nội dung nào; gói đăng đủ để David tự đăng, có ở nơi giao và Drive.
6. Sổ danh mục và cột Trạng thái trong kho 100 video đúng ở từng bước.

## Tài liệu kèm
- [references/changelog.md](references/changelog.md) — sổ quyết định theo ngày + lý do (không đọc lúc làm việc).
