---
description: "Trục tri thức (tầng 0 (trục)) — cách bộ não David tiếp nhận, xử lý, học và nâng cấp MỌI thông tin, xây dựng theo cách một mô hình AI như Claude được tạo ra: dữ liệu → chưng cất → phản hồi → đánh giá → ra bản. Mọi skill về học, sửa, lưu chỉ trỏ về đây."
---

# Trục tri thức — bộ não David như một bộ não Claude thu nhỏ

Bộ não học thêm bao nhiêu thì **nội dung** tăng lên bấy nhiêu; **trục này không đổi**. Mọi cách học, sửa, lưu ở nơi khác (`working-standards.md` mục 4 "Cuối việc", `continuous-learning`, `restructure`, học video mẫu) là cách áp dụng trục này cho một việc, không đặt ra cách riêng. Mục đích, giá trị, lằn ranh mà mọi thứ phục vụ: `david.md` mục 1–3 và sáu luật `AGENTS.md`. Cách **nghĩ** khi làm bất kỳ việc gì (bóc tách, vòng kết quả hoặc vấn đề, học và thay đổi, kiểm sai) nằm ở [root-thinking.md](root-thinking.md), cùng tầng 0 (trục); trục này là khối 3 (Học và thay đổi) "học và thay đổi" áp dụng vào chính bộ não.

## 0. Gốc: AI dùng bộ não này là ai
[Mục tiêu](goals.md) xác định điều bộ não phục vụ. Khi David cung cấp thông tin hoặc chỉnh cách hiểu, bộ não là đối tượng được đào tạo. AI (Claude, Codex, Gemini…) mỗi phiên **bắt đầu từ số 0** về David; điều AI biết chỉ là những gì đọc được từ file. Vì vậy:
> **Thước không bao giờ đổi:** một AI mới tinh, đọc ít nhất, vẫn làm đúng như David muốn — và lần sau đúng hơn lần trước.

Mọi quyết định lưu gì, lưu ở đâu, viết thế nào đều trả lời câu này. "Người đọc mới" là **bất kỳ ai** — trí tuệ nhân tạo khác, học viên, người chưa biết gì về công nghệ — nên mọi file viết đủ từ, đủ nghĩa, không viết tắt (`AGENTS.md` luật ngôn ngữ chuẩn).

## 1. Mô hình AI được tạo ra thế nào thì bộ não được xây dựng đúng như vậy

| Mô hình AI | Làm gì | Ở bộ não David |
|---|---|---|
| **Dữ liệu huấn luyện** (Pretraining Data) | rất nhiều ví dụ thật, liên tục bổ sung, không sửa dữ liệu cũ | tầng 3 (dữ liệu): lời David, trường hợp thực tế, số liệu, sổ quyết định, nguồn học |
| **Hiến chương** (Constitution) | vài nguyên tắc ngắn ở cấp cao nhất, dùng để đánh giá mọi thứ khác | tầng 0 (trục): trục này + mục đích, giá trị, lằn ranh |
| **Chưng cất** (Distillation) | nén nhiều ví dụ thành quy luật chung, không nhớ từng ví dụ | nhiều trường hợp cùng gốc → một **nguyên lý** + 1–3 trường hợp mẫu (tầng 1 (nguyên lý)) |
| **Tinh chỉnh bằng ví dụ tốt** (Fine-tuning on Demonstrations) | học từ bản mẫu đã được người duyệt | sản phẩm David đã duyệt: trường hợp mẫu, mẫu chuẩn, kịch bản thật |
| **Học từ phản hồi** (Feedback Learning) | nhận xét của người chấm làm thay đổi cách làm | lời David sửa (`signals.jsonl` trường `david_sua`), số liệu người xem |
| **Bộ đánh giá** (Evals) | bài kiểm cố định, chạy trước khi ra bản, **lỗi nào cũng thành một câu kiểm** | bài kiểm từng bộ, mẫu chuẩn, phép thử người đọc mới |
| **Ra bản có số hiệu** (Versioned Release) | chỉ ra bản khi bản mới bằng hoặc tốt hơn; kém hơn thì quay lại bản trước | mốc `upgrades-<n>`, quay về `upgrades-<n>-before` |
| **Cửa sổ ngữ cảnh + truy xuất** (Context Window, Retrieval) | khi làm việc chỉ nạp phần cốt lõi, phần còn lại tra cứu khi cần | luôn đọc tầng 0 (trục) + skill đúng việc; tra tầng 3 (dữ liệu) qua `index-catalog.md` |
| **Quên có chọn lọc** (Pruning) | bỏ phần không hữu ích để phần hữu ích rõ hơn | cắt giảm: phần lâu không dùng / số liệu cho thấy vô ích → lưu trữ vào thư mục `archive/` cạnh tệp đó (`knowledge-base/archive/`, `knowledge-base/memory/archive/`) |

## 2. Bốn tầng — tầng càng cao càng ít đổi, muốn đổi phải có bằng chứng càng mạnh

| Tầng | Chứa | Đổi khi | Ví dụ |
|---|---|---|---|
| **0 · Trục / gốc** | file này, `root-thinking.md`, khung `business-model.md`, mục đích, giá trị, lằn ranh, sáu luật | **nâng cấp** (làm rõ, thêm ví dụ, liên kết thêm, không đổi nghĩa) được; **đổi gốc** (đổi nghĩa) đi dần từng câu, khi dẫn chứng tích luỹ ở tầng ngoài đủ trong `root-evidence-log.md` (nhiều trường hợp, ít nhất 3 ngày khác nhau), không đổi hẳn một lần | `knowledge-axis.md`, `david.md` mục 1–3, `AGENTS.md` sáu luật |
| **1 · Nguyên lý** | lý do làm như vậy; áp dụng được cho nhiều việc | vòng Nâng cấp, khi nhiều trường hợp cùng gốc | `layout-design/viewer-needs.md`, `working-standards.md` |
| **2 · Quy trình** | các bước của một loại việc | theo tuần, theo góp ý có bằng chứng | các `SKILL.md`, khối `modules/`, hồ sơ tham số |
| **3 · Dữ liệu** | trường hợp thực tế, số liệu, nguồn học, sổ, ghi nhớ, kho | thêm hằng ngày; **chỉ thêm**, không sửa nghĩa dữ liệu cũ | `solved-cases.md`, `metrics.md`, `changelog.md`, `memory/`, `layout.md` |

Trong tầng 1 đến tầng 2 (nguyên lý, quy trình), mỗi ý chỉ có **một nguồn duy nhất**; nơi khác chỉ có một dòng trỏ về. Tầng 3 được phép có nhiều nguồn, vì là dữ liệu.
Tầng của từng file: bảng [layers.json](layers.json) (mẫu đường dẫn ứng với tầng; chỉ mục `index-catalog.md` hiện tầng). Bộ đánh giá toàn bộ não: [quiz/](quiz/README.md).

## 3. Quy trình cố định cho mọi thông tin mới (6 câu, lần nào cũng áp dụng)
1. **Là gì?** dữ kiện · quyết định của David · cách làm · ví dụ / số liệu; câu trả lời quyết định tầng và loại file.
2. **Thông tin mới phục vụ mục đích nào ở tầng 0 (trục), và có hợp không?** Thông tin không gắn được với mục đích nào thì không lưu (hoặc chỉ ghi `projects/idea-list.md`).
   **Sự phù hợp là điều quan trọng nhất** (David 29/11/2026: *"sự phù hợp mới là quan trọng chứ không phải là tôi nói gì bảo gì cũng cứ thế làm.
   khuôn mẫu của bộ não, tư duy của bộ não, mọi nội dung đang có là để làm cơ sở đối chiếu cho sự học và mọi thông tin sau này"*).
   Đối chiếu thông tin mới — kể cả hình mẫu David đưa và việc David giao — với hồ sơ David, ba hướng nghề, tư duy gốc, nội dung đang có:
   hợp ở đâu, không hợp ở đâu, vì sao. Học thì ghi kèm **điều kiện dùng / không dùng** theo nội dung của David; phần không hợp thì nói rõ và đề xuất, không học hay làm máy móc. David đã cân nhắc và quyết thì làm theo quyết định đó (luật xác nhận hai lần trước khi đổi quy trình).
3. **Đã có nguồn duy nhất chưa?** Nếu có thì bổ sung hoặc sửa trực tiếp đúng nguồn đó. Nếu chưa thì tạo nguồn mới ở **tầng 3 (dữ liệu) trước**.
4. **Gốc là gì?** Liên kết với khối nào của [root-thinking.md](root-thinking.md), gốc nào trong khung. Ghi ngắn lý do đúng (lý do giúp AI làm đúng thì viết trong luật; ngày và lời David thì ghi vào sổ).
5. **Liên kết với đâu?** Liên kết tới nguyên lý / nơi dùng, một dòng ở `maps/` (quy ước: `link-conventions.md`). Thông tin không được liên kết tới thì coi như không tồn tại.
6. **Kiểm thế nào?** Câu kiểm, mẫu chuẩn, hay số liệu nào sẽ cho biết thông tin đó hữu ích? Chưa có thì ghi giả thuyết "kỳ vọng Y, đo lại sau N lần".

Khi nguồn mới có thuật ngữ trùng tên, khác tên hoặc có thể đổi nghĩa hiện hành, đối chiếu [hệ thuật ngữ](glossary.md#áp-dụng-khi-trao-đổi-và-học-từ-nguồn-mới) trước khi xếp tầng.

## 4. Luật thăng cấp (như não ngủ để củng cố)
- Thông tin mới **luôn vào tầng 3 (dữ liệu) trước**. Thông tin thăng cấp lên tầng 2 (quy trình) khi **lặp ít nhất 2 lần** hoặc David nói thành cách làm. Thăng cấp lên tầng 1 (nguyên lý) khi có **ít nhất 3 trường hợp cùng gốc** và đã có câu kiểm. Thăng cấp lên tầng 0 (trục) đi dần, như bộ não người hiểu sâu dần qua các trường hợp thực tế: nguyên lý tầng 1 (nguyên lý) được xác nhận qua nhiều trường hợp ở ít nhất 3 ngày khác nhau thì làm rõ hoặc bổ sung vào câu gốc, có dòng sổ dẫn chứng. Luật thăng cấp áp dụng cho điều AI tự rút ra từ các trường hợp; lời David nói thẳng để đổi luật thì áp dụng sau khi David xác nhận đủ hai lần (luật xác nhận hai lần trước khi đổi quy trình, điểm xác nhận hai lần khi yêu cầu khác quy trình), ghi sổ dẫn chứng. Thông tin về David (`david.md`, hồ sơ) thì vẫn chờ David duyệt. Luật 4 (mạng xã hội, mật khẩu, quyền riêng tư) và các điểm duyệt: điểm chặn gửi tin, tài khoản và xoá, điểm duyệt thông tin về David, điểm xác nhận hai lần khi yêu cầu khác quy trình không tự đổi; chỉ đổi khi David nói thẳng.
- **Lời David mới được xếp vào tầng theo bậc:** ghi sổ (tầng 3 (dữ liệu)) và cách làm (tầng 2 (quy trình)) kèm một câu kiểm ngay trong ngày; thăng cấp lên tầng 1 (nguyên lý) chỉ khi công cụ thăng cấp (`automation/continuous-learning/promotion.py`) báo đủ ba trường hợp cùng gốc và đã có câu kiểm thì vòng tuần tự đưa lên, báo David sau. AI không đưa một lời nói đơn lẻ trực tiếp vào tầng 1 (nguyên lý)
  (trường hợp 25/11/2026: năm luật được đưa vào tầng 1 (nguyên lý) trong một ngày).
- **Lỗi nào David phải sửa cũng thành một câu kiểm** của bộ đó (video: `skills/video-production/layout-design/quiz/questions.json`), để bản sau không lặp lại. Bộ kiểm chỉ tăng thêm, không bỏ câu khi chưa có lý do ghi sổ.
- Chiều ngược lại cũng có luật: luật tầng 1 đến tầng 2 (nguyên lý, quy trình) lâu không dùng hoặc số liệu cho thấy không hữu ích thì AI tự cắt giảm: chuyển vào thư mục `archive/` cạnh tệp đó, ví dụ `knowledge-base/memory/archive/` (không xoá), báo David sau.

## 5. Ba vòng học (cùng một trục, khác nhịp)
| Vòng | Như AI | Khi | Làm | Ở đâu |
|---|---|---|---|---|
| **Mỗi việc** | phản hồi tức thì | khi xong một việc | David sửa gì → sửa trực tiếp đúng nguồn + một dòng sổ; lỗi → câu kiểm | `working-standards.md` mục 4 "Cuối việc" |
| **Mỗi tuần** | tinh chỉnh nhỏ | sáng thứ 6 | gom tín hiệu lặp, học hình mẫu có số liệu, sửa quy trình | `continuous-learning` Việc 1–3 |
| **Nâng cấp** | một vòng huấn luyện + đánh giá + ra bản | công cụ đo báo trùng / rối, ít nhất 10 video có số liệu mới, hoặc David yêu cầu | đo trước → chưng cất → cắt giảm → dọn dẹp → đo sau → ra bản | `continuous-learning` Việc 4, dọn dẹp: `restructure` |

## 6. Bốn thước đo không đổi (dùng để chấm mọi bản)
1. **Người đọc mới làm đúng** — bài kiểm của bộ đạt, không thấp hơn bản trước.
2. **Kết quả thực tế tốt lên** — người xem (nhắn "gỡ", giữ chân), David phải sửa ít đi.
3. **Một ý một nguồn duy nhất** — công cụ đo chồng chéo của bộ não (`skills/restructure/measure-overlap.py`) không báo ý nào bị trùng hay rối.
4. **Bằng chứng thắng** — lời David mới nhất thắng khi đã qua điểm xác nhận hai lần khi yêu cầu khác quy trình (yêu cầu khác quy trình phải xác nhận hai lần); tầng càng cao càng cần bằng chứng mạnh; không có bằng chứng thì ghi giả thuyết, không đoán.

## 7. Đổi trục
**Nâng cấp khác đổi gốc** (David 25/11/2026: "đã là gốc rồi thì sẽ rất ít khi thay đổi, chỉ có nâng cấp và cải tiến để tối ưu hơn thôi, còn để dẫn đến trường hợp thay đổi vào gốc thì phải dựa vào rất nhiều lần tương tác và các dẫn chứng cụ thể"):
- **Nâng cấp:** làm rõ câu chữ, thêm ví dụ, thêm liên kết, gắn thêm một lớp lên gốc có sẵn (như gắn ba hướng nghề lên ba phạm trù). Nghĩa cũ được giữ nguyên.
- **Đổi gốc:** đổi nghĩa một câu gốc. Việc này đi dần qua nhiều lần tương tác, có dẫn chứng cụ thể ghi ở [root-evidence-log.md](root-evidence-log.md) từ ít nhất 3 ngày khác nhau; mỗi lần đổi một câu, không đổi hẳn một lần; báo David sau.
- **Cổng kiểm soát gốc:** `automation/root-control-gate.py` chạy trong `sync.sh --push`: file tầng 0 (trục) thay đổi mà sổ dẫn chứng không có dòng tương ứng (ngày, file, loại, lời David) thì không cho push.

Trục đổi theo hai đường: David xác nhận đủ hai lần thì là luật hiện hành ngay (luật xác nhận hai lần trước khi đổi quy trình, điểm xác nhận hai lần khi yêu cầu khác quy trình); còn lại đổi dần theo luật thăng cấp mục 4; khi đổi thì viết lại đúng câu ở đây, lý do ghi vào ghi nhớ `rule-knowledge-axis`.
Mọi thay đổi khác của bộ não (học nguồn mới, đổi luật, thêm skill) đi **qua** trục, không sửa trục.
