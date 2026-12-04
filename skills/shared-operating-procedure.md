---
description: "Quy trình vận hành chung (tầng 2 (quy trình), cách làm từng bước cho mọi skill), cùng số mục với chuẩn mực làm việc: đầu việc, mẫu bốn phần (việc chưa có quy trình) và câu báo, trong lúc làm (lệnh theo lô, tệp lệnh trên Windows, agent phụ, bước nhẹ), cuối việc (soát, ghi sổ, báo cáo, Telegram, dọn thiết bị, đẩy GitHub), giữ phiên gọn."
---

# Quy trình vận hành chung (cách làm từng bước)

Nguyên lý ở [working-standards.md](working-standards.md), cùng số mục. File này là tầng 2 (quy trình): đổi theo góp ý có dẫn chứng; mỗi bước có lệnh hoặc mẫu cụ thể. Phần ghi "Mac chính" là của bộ tự động hoá chỉ chạy trên Mac chính (`automation/mac-only-list.txt`); máy khác bỏ qua.

## 1. Đầu việc

Khi thuật ngữ ảnh hưởng tới yêu cầu, quyết định hay tiêu chí nghiệm thu, đối chiếu [hệ thuật ngữ](../knowledge-base/glossary.md) ngay khi đọc yêu cầu và dùng cùng nghĩa trong báo cáo bàn giao.
1. Với nhiệm vụ cần đầu ra, xác định mục tiêu trước rồi bóc tách công việc. Ghi một dòng **Mục tiêu** và hai tới bốn dòng **Tiêu chí nghiệm thu** ngay tin nhắn đầu; skill đã có "Tiêu chí nghiệm thu" thì lấy từ đó. Nêu rõ đầu ra bắt buộc, cách kiểm và quyết định AI được tự chọn nếu có.
2. Tra cây quy trình `process-tree.md`: gốc, rồi quy trình đúng việc, rồi tệp quy trình của việc, rồi chỉ những khối và hồ sơ mà bước đang làm cần.
3. Việc có tài nguyên: tra sổ danh mục `~/Movies/_content-catalog/content-catalog.md` (trong repo: `projects/content-catalog.md`) trước tiên.
4. Tra hình mẫu: mở `knowledge-base/role-models/README.md`, tìm mục nhỏ của việc; chưa đủ hình mẫu thì áp dụng quy trình nghiên cứu hình mẫu (mã A8).
5. Không đọc cả repo; không đọc `references/`, nhật ký thay đổi, `learn-from-*` trừ khi cân nhắc đổi luật hoặc gỡ lỗi. `common-errors.md` của skill đọc một lần ở đầu phiên. File dài: tìm bằng `grep` rồi đọc đúng đoạn; đã đọc trong phiên thì không đọc lại.

### Tiếp quản công việc đang dở

1. Xác định đúng việc qua yêu cầu và báo cáo trạng thái; mở nguồn được chỉ định cho việc đó (với video là sổ danh mục) và đối chiếu đầu ra thực tế nếu truy cập được.
2. Người tiếp tục việc xác nhận quyết định mới nhất của David, phần David đã duyệt, phần còn mở và bước có thể làm ngay. Khi các nguồn lệch nhau, áp dụng thứ tự ưu tiên trong [chuẩn mực](working-standards.md) mục 0. Ghi rõ nguồn và mốc của quyết định dùng để tiếp tục.
3. Làm tiếp bước được phép và cập nhật đúng nguồn trạng thái của việc. Chỉ hỏi khi tới điểm duyệt hoặc gặp điều kiện phải dừng theo chuẩn mực. Khi báo, nêu phần vừa hoàn thành và phần còn chờ.

## 2. Bốn phần và câu báo

Trao đổi để làm rõ thông tin được trình bày tự nhiên. Khi nhiệm vụ lớn có việc nhỏ, ghi mục tiêu và tiêu chí nghiệm thu của việc nhỏ tại đúng bước Thực thi của việc lớn.
- **Bốn phần** (khi David yêu cầu bản kế hoạch hoặc khi cần qua điểm duyệt kế hoạch bốn phần, theo [luật bốn bước làm việc](../AGENTS.md#sáu-luật-không-được-phá)): Mục tiêu (kết quả, đo bằng gì) · Kế hoạch (làm gì, ở đâu, chọn gì vì sao) · Quy trình (từng bước) · Thực thi (danh sách kiểm nhỏ nhất, có mốc làm ngay). Kèm các điểm cần chốt, mỗi điểm có đề xuất đứng đầu. Trước khi gửi bản kế hoạch, rà đủ bốn đề mục theo thứ tự, tiêu chí nghiệm thu và trạng thái thực thi. Sửa phần nào thì trình lại phần đó.
- **Phiên giao qua Telegram** (Mac chính): việc đã có quy trình thì làm trọn rồi báo kết quả một tin tối đa 3 dòng `report.sh "#N ✅ …"` (David giao nên David cần xem kết quả); việc chưa có quy trình thì gửi bốn phần bằng `report.sh "#N ❓ Chờ anh duyệt bốn phần: …"`.
- **Lịch tự chạy đã duyệt** (Mac chính, `automation/schedule/run-schedule-table.md`, `[TU-HOC]`): chạy theo lời giao đã duyệt, không trình lại mỗi lần.
- **Phiên tự chạy nhìn thấy được** (Mac chính): lịch và việc giao qua Telegram mở thành phiên hiện trong ứng dụng Claude (Remote Control); cách làm: `automation/schedule/run-schedule-table.md`, `automation/notebook-bot/README.md`.
- **Tự học của skill:** skill, giọng văn, luật kênh tự học theo hình mẫu có số liệu (`skills/continuous-learning/SKILL.md`); phân tích và sửa đều tự chạy trong buổi nhìn lại tuần, báo David sau.
- Phần cứng của video: `video-production/shared-rules.md` mục 8.

### 2a. Lập bảng giao việc

1. **Mục tiêu.** Đọc tài liệu nguồn và yêu cầu mới nhất của David. Ghi điều cần đạt, cách đo, mốc đo và các điều kiện đã chốt. Khi thiếu thông tin làm đổi mục tiêu, phạm vi hoặc cách làm, dùng [thu thập yêu cầu](requirements-gathering/SKILL.md). Ghi rõ mốc đề xuất. Biến quyết định chưa chốt thành việc cần duyệt trước khi thực hiện việc phụ thuộc.
2. **Kế hoạch.** Chọn các nhóm việc đủ để đạt mục tiêu. Xếp theo giai đoạn thật của công việc. Hội thảo dùng trước, trong và sau sự kiện.
3. **Quy trình.** Trong từng nhóm, nêu các bước theo quan hệ phụ thuộc. Tách các bước soạn, kiểm tra, duyệt, bàn giao, thực hiện và theo dõi khi mỗi bước có đầu ra hoặc ban chịu trách nhiệm riêng.
4. **Thực thi.** Mỗi dòng ghi một hành động có đối tượng cụ thể, một ban chịu trách nhiệm, một hạn xong và một đầu ra kiểm được. Xếp theo trình tự thực hiện và giữ tên hoặc số bước để tìm về quy trình. Bảng chỉ giao cho Vận hành, Đối tác hoặc Marketing, theo phạm vi tại [mô hình kinh doanh, mục 2](../knowledge-base/business-model.md#2-ba-phần-của-doanh-nghiệp). Tên người đã được chỉ định làm một thao tác cụ thể được phép ghi trong phần mô tả nội dung việc, còn cột giao việc chỉ ghi tên ban. Mỗi việc có một hạng mục chính trong Tiền, Thị trường, Con người. Trong Excel dùng màu nhất quán cho hạng mục và hiện tên ban.
5. **Kết quả** và **Vấn đề** là hai cột ghi nhận sau thực thi. Để cả hai trống khi giao bảng. Khi làm, ghi đầu ra thực tế hoặc nguyên nhân cản trở. Nếu người làm vướng vì giả định của kế hoạch sai, người làm quay lại bước Kế hoạch theo [vòng hành động gốc](../knowledge-base/root-thinking.md#2-khối-hành-động--vòng-kết-quả-hoặc-vấn-đề).

**Tiêu chí nghiệm thu:** người nhận đọc một dòng và biết làm gì, ban nào làm, bao giờ xong và kiểm đầu ra bằng gì. Soát các mốc bàn giao, phân ban theo mô hình gốc, đối chiếu dữ kiện đã chốt và mở lại tệp xuất để kiểm hai cột ghi nhận. [Trường hợp hội thảo và phép thử dùng lại](../projects/continuous-learning/2026-11-26.md#trường-hợp-lập-bảng-giao-việc-hội-thảo).

## 3. Trong lúc làm
- **Lệnh theo lô:** các lệnh không phụ thuộc nhau gộp vào một lần gọi; lệnh quá 2 phút chạy nền, không thăm dò.
- **Trên Windows:** lệnh dài hoặc có đường dẫn tiếng Việt, khoảng trắng thì viết thành tệp lệnh (.sh hoặc .py, mã hoá UTF-8) rồi chạy bằng một lệnh ngắn trong WSL; không gõ chuỗi dài qua PowerShell. Đầu phiên: `bash automation/sync.sh --pull` rồi `check-environment.sh`; máy mới chạy `automation/other-devices/check-device.sh`. Bản bộ não để làm việc trên Windows là bản trong WSL (`~/Documents/brain-david`); bản ở thư mục Windows chỉ để đọc. Python trên Windows mặc định in chữ bằng bảng mã cp1258 nên dừng đột ngột khi gặp chữ Việt: máy Windows đặt biến người dùng `PYTHONUTF8=1` (`install-video-tools.sh` tự đặt, `check-device.sh` tự kiểm); chạy Python phía Windows với cờ `-I` thì thêm `-X utf8` (`python -I -X utf8 …`), vì `-I` bỏ qua mọi biến môi trường (đã thử 26/11/2026); script tự ghi file thì luôn ghi rõ `encoding='utf-8'`.
- **Thiết bị nào cũng một quy trình:** khi nhận nhiệm vụ, áp dụng [kiểm tra khả năng thực thi](../setup-guide.md#kiểm-tra-khả-năng-thực-thi). luật, ghi nhớ, cách làm học được trên thiết bị nào cũng ghi vào bộ não (`knowledge-base/memory/`, skill) rồi đẩy GitHub, không để ở ghi nhớ riêng của thiết bị; thiết bị thiếu công cụ (Drive, trình duyệt, gói phần mềm) thì Claude tự cài hoặc dùng cách khác có sẵn để làm trọn việc, chỉ nhờ David phần chỉ David làm được (đăng nhập, mật khẩu, cấp quyền).
- **Agent phụ** chỉ khi David cho phép; việc chỉ đọc, tìm, tóm tắt nhiều thì dùng agent `research` (mô hình nhỏ, `agents/research.md`); phần suy nghĩ và quyết định vẫn ở phiên chính.
- **Bước nhẹ:** skill ghi rõ bước nào nhẹ (chép, đổi tên, chạy lệnh có sẵn); tới đó nhắc một dòng "bước này nhẹ, bạn có thể đổi mô hình rẻ hơn", không tự đổi.
- **Việc thử của AI** đặt tên riêng (`thu-…`) và chỉ thao tác trên việc đó; trước khi tắt hay chạy lại thứ dùng chung (render, tiến trình nền), kiểm có việc của David hoặc phiên khác đang chạy không, có thì hỏi trước.
- **Không dùng mod giao diện:** không cài mod, plugin vẽ bảng hay thanh tiến độ, dòng trên ô nhập; chỉ giữ plugin Telegram; muốn mod mới thì hỏi David trước.
- **Sửa thứ dùng chung** (script lịch, bot, hook): báo trước một dòng, giữ bản cũ chạy được tới khi bản mới đã thử.
- Không đăng bài (chỉ chuẩn bị gói đăng, David tự đăng); gửi tin, xoá ngoài quy trình dọn, mật khẩu: `AGENTS.md` luật không tự động vào mạng xã hội và quyền riêng tư.

## 4. Cuối việc
1. **Soát:** đối chiếu "Tiêu chí nghiệm thu"; chạy `bash automation/post-task-review.sh` (liên kết, cây quy trình, cổng gốc, quét bí mật, ngôn từ, chồng chéo, bài kiểm, cú pháp mã); đổi tên, đổi cấu trúc, đổi luồng thì chạy thử trọn một quy trình thật (video: `automation/other-devices/check-device.sh`); việc sửa hàng loạt thì đề nghị một AI chưa tham gia soát diff (David cho phép agent phụ, mục 3 "Trong lúc làm").
2. **Người khác làm lại được từ GitHub:** quét thư mục tạm của phiên và bộ nhớ riêng của AI; script, mẫu, cách làm, luật vừa dùng ra kết quả mà repo chưa có thì đưa vào đúng skill (file và một dòng chỉ đường trong SKILL.md hoặc khối), thay phần ghi cứng của một máy bằng phần tự nhận máy. Tự hỏi: "một phiên mới chỉ đọc repo có làm ra đúng kết quả này không?"
3. **Ghi sổ:** góp ý của David sửa vào đúng nguồn duy nhất và một dòng nhật ký thay đổi của skill; lỗi David phải sửa thì thêm một câu kiểm (`knowledge-base/quiz/questions.json` hoặc bộ kiểm video); lời David mới vào sổ (tầng 3 (dữ liệu)) và cách làm (tầng 2 (quy trình)); file tầng 0 (trục) thay đổi thì ghi `knowledge-base/root-evidence-log.md`. Chỉ luật dùng chung cho nhiều skill mới vào `knowledge-base/memory/`; có ghi nhớ gần giống thì sửa ghi nhớ đó, không tạo cái mới. `knowledge-base/david.md` chỉ ghi điều cố định đã chốt; ý tưởng, góp ý đang cân nhắc ghi `projects/idea-list.md` (hoặc file `projects/` phù hợp), David chốt rồi mới đưa vào `david.md` (điểm duyệt thông tin về David).
4. **Đo chồng chéo** sau mỗi việc có sửa bản luật: `python3 -I skills/restructure/measure-overlap.py`; báo "NÊN NÂNG CẤP" thì nhắc David một dòng; David đồng ý thì nâng cấp cả bộ não một đợt (`continuous-learning` Việc 4).
5. **Cập nhật file theo dõi:** `status-report.md` (chỉ việc còn sống), file `projects/` liên quan, bản đồ nội dung `maps/` khi có file mới; kiến thức đáng giữ vào `knowledge-base/knowledge/`, nối tới ý tưởng, dự án, skill liên quan.
6. **Báo cáo ngắn, tiếng Việt:** đã làm gì · đã kiểm gì · chưa kiểm gì · điều cần David xác nhận · phiếu chấm ba phạm trù Tài chính, Thị trường, Con người kèm bằng chứng, theo một trong hai cách chấm (xử lý vấn đề hoặc nội dung) ở [business-model.md](../knowledge-base/business-model.md) mục 5b "Phiếu chấm ba phạm trù cho mọi đầu ra giao David" · hai tới ba dòng so với hình mẫu (giống ở đâu, khác ở đâu, nên chỉnh gì). Học thêm được gì về hình mẫu hay về David thì ghi bản đồ hình mẫu và nhật ký của nó.
7. **Báo lên Telegram** (Mac chính) theo luật báo gọn (`automation/notebook-bot/README.md`): chỉ nhắn khi David cần làm gì (quyết, duyệt, xem kết quả, lỗi AI không tự sửa được), tối đa 3 dòng: `bash automation/notebook-bot/report.sh "✅ Xong: … · Ở đâu: …"` hoặc `"❓ Chờ anh: …"`; việc tự chạy đã xử lý xong thì chỉ ghi sổ bằng `report.sh --log-only "…"`; việc giao qua Telegram mở đầu bằng số việc `#N`. Máy chỉ dựng video (cài bằng `install-brain.sh --video-only`) không có `report.sh`: báo trong chat. Chi tiết: `automation/notebook-bot/README.md` (Mac chính).
8. **Dọn thiết bị sau khi David duyệt** (video): render xong chạy `ready-to-post.sh send`; David nói "chốt" thì `clean-episode.py --delete` rồi `save-to-drive.sh` (chép cả tập lên Drive, so khớp, mới xoá); "đã đăng <tập>" thì `ready-to-post.sh done`; không tự xoá bằng `find … -delete` (`-delete` làm mất tác dụng `-prune`, ngày 20/11/2026 đã xoá mất bản gốc DJI_0030). Thiết bị chỉ giữ bản cuối chưa đăng ở `<tập>/ready-to-post/`; bản gốc và dự án dựng chỉ ở Drive. Kiểm nhanh trên Mac chính: trang `localhost:8765/mac` hoặc `python3 automation/check-mac-videos.py` (chỉ đọc); David nói "kiểm video" thì chạy lệnh này, "dọn Mac" thì chạy `save-to-drive.sh` cho các dự án đã chốt. File tải về, dữ liệu ứng dụng, đồ cá nhân không đồng bộ: muốn xoá thì hỏi trước. Chi tiết: `video-production/shared-rules.md` mục 8 "Quy trình chung", ghi nhớ `video-transfer-via-drive`.
9. **Đẩy GitHub:** `bash automation/sync.sh --push`; David nói "cập nhật não" cũng chạy lệnh này.

## 5. Giữ phiên gọn

| Khi | AI làm |
|---|---|
| Việc tiếp theo lớn, hoặc David đưa việc mới khác hẳn việc đang làm | Đề nghị mở phiên mới, ghi sẵn bước tiếp ở file theo dõi |
| Phiên đã dài, hoặc đã tự tóm tắt mà việc chưa xong | Viết lời bàn giao trong một khung để dán vào phiên mới: đã xong · còn lại theo thứ tự · file ở đâu · đã chốt kèm lý do |
| Việc chính của phiên đã xong hoàn chỉnh (đã lưu file, đã đẩy GitHub) | Hỏi David một dòng "Xong rồi, đóng phiên này nhé?"; David đồng ý thì đóng (việc `#N`: `assign-task.sh --stop N`, Mac chính) |
| David quay lại phiên cũ sau nhiều giờ để làm việc mới | Đề nghị phiên mới, vì phiên cũ nạp lại tốn hơn |
| Tin nhắn thiếu một trong ba điều: việc gì, file nào, muốn ra cái gì | Tự suy từ tài nguyên và skill (mục 2 "Bốn phần và câu báo"); chỉ hỏi khi không đoán được việc gì |
| David dán nhật ký hoặc văn bản dài | Vẫn làm; cuối việc nhắc lần sau chỉ cần đưa đường dẫn file |
| Tới bước nhẹ | Nhắc đổi mô hình rẻ hơn (mục 3 "Trong lúc làm") |
| Buổi nhìn lại cuối tuần, hoặc `knowledge-base/memory/` quá 40 ghi nhớ | Đề nghị "dọn bộ nhớ" (skill `consolidate-memory`) |
| Công cụ đo chồng chéo báo "NÊN NÂNG CẤP", hoặc đã có ít nhất 10 video có số liệu từ lần nâng cấp trước | Nhắc một dòng (mục 4 "Cuối việc") |
| Vòng tuần quá 7 ngày (`sync.sh` nhắc) | Chạy `bash automation/continuous-learning/weekly-cycle.sh` rồi làm `continuous-learning` Việc 1 |
| David hỏi phiên tốn vào đâu | Chạy "giải thích mức dùng" (skill `explain-usage`) |

**Thói quen của David** (để AI biết mà nhắc): mỗi việc một phiên · xong thì "cập nhật não" rồi đóng · làm liền một mạch · nói đủ việc, file, kết quả trong một tin nhắn · gộp việc nhỏ · trả lời gộp ("đồng ý cả 5", chỉ nêu câu muốn đổi) · đưa đường dẫn thay vì dán · nói "chỉ chụp 2–3 khung" khi muốn kiểm nhanh.
