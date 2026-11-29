---
description: "Cây quy trình của bộ não — việc gì cũng đi từ quy trình gốc, xuống nhánh, tới quy trình; bảng tra duy nhất: câu David hay nói, quy trình, điểm duyệt, xong khi."
---

# Cây quy trình — việc gì cũng có quy trình, đi từ gốc lên

Cách **nghĩ** trong mọi bước (bóc tách, vòng kết quả hoặc vấn đề, học và thay đổi, R&D): [root-thinking.md](knowledge-base/root-thinking.md)
(mục 5 chỉ rõ khối nào dùng ở bước nào). Mọi phiên, mọi thiết bị, mọi AI đi cùng một đường để ra cùng một kết quả: đi từ **gốc** (cách làm mọi việc), lên **nhánh** (một mảng việc),
tới **quy trình cụ thể** (một việc cụ thể, có file quy trình, điểm duyệt và tiêu chí hoàn thành). Đây là bảng tra duy nhất; `AGENTS.md`
chỉ trỏ về đây.

## 0. Gốc — mọi việc đều đi đủ 7 bước

Khi tiếp nhận và làm rõ thông tin, trao đổi tự nhiên. Khi nhận nhiệm vụ cần đầu ra, xác định mục tiêu trước rồi bóc tách công việc. Bảy bước vận hành triển khai khung bốn bước của [tư duy gốc](knowledge-base/root-thinking.md#2-khối-hành-động--vòng-kết-quả-hoặc-vấn-đề). Khi đầu ra David yêu cầu là kế hoạch, giao bản bốn phần theo [luật bốn bước làm việc](AGENTS.md#sáu-luật-không-được-phá). Điểm duyệt kế hoạch bốn phần quyết định lúc được bắt đầu thực hiện.

| # | Bước | Làm theo |
|---|---|---|
| 1 | **Nhận yêu cầu, tra cây, mở phiếu việc:** tiếp nhận để hiểu đầu ra, xác định mục tiêu rồi tra quy trình; mở phiếu việc của quy trình (quy trình phiếu việc, mã A10; chưa có danh sách bước riêng thì quy trình gốc (mã ROOT)) và đi theo phiếu ở mọi bước sau; việc có tài nguyên thì tra sổ danh mục (đã làm chưa → làm lại thì bản mới thay bản cũ); tìm quy trình khớp ở mục 3 (David chỉ gửi video hoặc ghi âm không kèm lời thì là quy trình xử lý tài nguyên mới (mã B1)); có quy trình thì làm tự động hoàn toàn (mục 1) | file này |
| 2 | **Đọc đúng phần cần, tra hình mẫu:** tra [bản đồ hình mẫu](knowledge-base/role-models/README.md) cho mục nhỏ của việc; chưa có hoặc chưa đủ (ít nhất 5, việc lớn 10) thì áp dụng quy trình nghiên cứu hình mẫu (mã A8) trước khi làm, kết luận đưa vào kế hoạch; tệp quy trình của việc → chỉ những khối, hồ sơ mà bước đang làm cần; đặt Mục tiêu và Xong khi; được phép làm phần chuẩn bị (mục 1). Thiết bị chưa từng dựng video (chưa có `check-device.sh` đạt và bài kiểm suy luận đạt ít nhất 8/10) thì làm quy trình cài bộ não lên thiết bị mới (mã A2) trước khi dựng thật | `skills/working-standards.md` mục 1 |
| 3 | **Điểm duyệt kế hoạch bốn phần, chỉ cho việc chưa có quy trình: trình bốn phần, dừng chờ David trả lời "duyệt"**; việc đã có quy trình thì bỏ bước này và tự làm trọn (mục 1, "Điểm duyệt, chế độ tự chạy, không lệch quy trình") | `working-standards.md` mục 2 · `skills/requirements-gathering/SKILL.md` |
| 4 | **Làm đúng từng bước của quy trình theo thứ tự**, liên tục không ngắt quãng, không thêm, không bớt, không đổi bước; chỉ dừng ở điểm duyệt gửi tin, tài khoản và xoá, điểm duyệt thông tin về David, điểm xác nhận hai lần khi yêu cầu khác quy trình hoặc chỗ quy trình ghi David cần xem. Gặp vấn đề: ở cách làm thì xử lý ngay; quy trình sai hay thiếu thì sửa quy trình rồi làm tiếp (mục 1); giả định của kế hoạch sai ở việc chưa có quy trình thì trình lại kế hoạch (`root-thinking.md` khối 2) | tệp quy trình của việc · `working-standards.md` mục 3 |
| 5 | **Tự rà soát** theo "Xong khi" của quy trình, `work-ticket.py check` phải đạt, gồm câu "một phiên mới chỉ đọc GitHub có làm ra đúng kết quả này không?" | `working-standards.md` mục 4 |
| 6 | **Giao kết quả kèm báo cáo ngắn:** đã làm gì · đã kiểm gì · chưa kiểm gì · cần David xác nhận gì · đã sửa quy trình chỗ nào · 2–3 dòng so với hình mẫu (giống ở đâu, khác ở đâu, nên chỉnh gì) | quy trình giao kết quả cho David (mã A6) · `working-standards.md` mục 4 |
| 7 | **Ghi lại, đẩy GitHub:** góp ý thì sửa đúng một chỗ và ghi nhật ký, việc mới thì viết thành quy trình (mục 2), `bash automation/sync.sh --push` | `working-standards.md` mục 4 · `AGENTS.md` luật một GitHub công khai giữ toàn bộ bộ não |

## 1. Điểm duyệt, chế độ tự chạy, không lệch quy trình

**Bốn điểm duyệt.** Ba điểm duyệt đầu áp dụng tuỳ quy trình: mỗi quy trình ghi rõ trong bảng ở mục 3 nó dừng ở điểm duyệt nào. Điểm xác nhận hai lần khi yêu cầu khác quy trình áp dụng cho mọi quy trình.
- **Điểm duyệt kế hoạch bốn phần (chỉ cho việc chưa có quy trình):** Claude trình bốn phần và chờ David trả lời "duyệt" trước khi làm. Việc đã có quy trình thì không có điểm duyệt này. Trước khi được duyệt, Claude chỉ được làm **phần chuẩn bị**, không thay đổi gì của David hay của bộ não: đọc, tải tài nguyên về thư mục dự án, chép lời, đo, ghi phiếu lọc hoặc `direction-split.md` trong thư mục dự án, ghi mục nhật ký nội dung (`projects/content-log/`) và dòng "lọc" trong sổ danh mục (đây là ghi chép, không đổi luật). Claude không sửa skill, luật, hồ sơ, không dựng và không render bản thật trước khi được duyệt.
- **Điểm duyệt gửi tin, tài khoản và xoá:** Claude chỉ gửi tin nhắn, trả lời bình luận, thao tác tài khoản mạng xã hội, hay xoá dữ liệu ngoài quy trình dọn khi David nói đúng việc đó. Điểm duyệt này **không bao giờ được bỏ** (luật không tự động vào mạng xã hội và quyền riêng tư trong `AGENTS.md`).
  - **Đăng bài:** Claude không đăng lên mạng xã hội. Claude chuẩn bị đủ gói đăng (bản cuối, tiêu đề, mô tả, bài theo từng kênh, bình luận ghim, ảnh bìa, lịch và thứ tự đăng gợi ý) ở nơi giao và trên Drive; David tự đăng khi muốn, không cần hỏi hay duyệt. Claude không kết thúc báo cáo bằng câu hỏi "đăng bản này?". Khi David báo "đã đăng <tập>" thì Claude ghi sổ danh mục và dọn bản chờ đăng (quy trình ghi nhận đã đăng, mã B11).
  - **Lên Drive, thay bản cũ, xoá bản gốc:** làm ra kết quả là đưa đủ lên Drive ngay; sửa thì tải bản mới nhất lên và xoá bản cũ; David chốt bản cuối thì Claude xoá bản gốc theo quy trình dọn, không hỏi lại. Nguồn duy nhất của cách làm này: `skills/video-production/shared-rules.md`, mục 8 "Quy trình chung".
  - **Người khác xuất hiện trong video** (đối tác, khách, khách của công ty Veltrix): Claude dựng được và giữ nguyên lời nói; Claude ghi vào mục "Ghi chú đăng" của gói phát hành ai xuất hiện và lằn ranh cần lưu ý để David biết, không cần hỏi.
- **Điểm duyệt thông tin về David:** trước khi sửa thông tin về David (`david.md`, hồ sơ, ghi nhớ David đã chốt), màu chủ đạo hay chữ ký nhận diện, Claude luôn trình lại và chờ David trả lời "duyệt". Điểm duyệt này không bỏ ở chế độ tự chạy.
- **Điểm xác nhận hai lần khi yêu cầu khác quy trình** (luật xác nhận hai lần trước khi đổi quy trình trong `AGENTS.md`): yêu cầu của David đi ngược hay khác cách mà một quy trình, skill hay luật đang định (thường do thói quen cũ) thì Claude chưa làm theo yêu cầu đó và chưa sửa quy trình.
  - Lần hỏi thứ nhất: Claude nêu quy trình đang định gì, yêu cầu khác ở đâu, và hỏi David có muốn đổi quy trình không.
  - Lần hỏi thứ hai (khi David đã xác nhận lần thứ nhất): Claude đọc lại đúng câu quy trình sẽ được viết lại và hỏi xác nhận lần cuối.
  - Đủ hai lần xác nhận: Claude sửa chính quy trình ở mọi nơi chép câu đó, rồi làm theo quy trình mới. David không xác nhận, trả lời khác hay chưa trả lời: Claude làm theo quy trình hiện hành.
  - Góp ý cho chính sản phẩm đang làm, trong phạm vi lựa chọn mà quy trình cho phép (đổi chữ, đổi cảnh, sửa lỗi), không cần hỏi xác nhận hai lần. Điểm xác nhận này không bỏ ở chế độ tự chạy.

**Chế độ tự chạy** là mặc định của **mọi việc đã có quy trình**. Với việc chưa có quy trình, Claude chỉ bật chế độ này khi chính lời David trong yêu cầu đó nói rõ, ví dụ "làm tới khi có kết quả, không cần hỏi lại", "tự làm luôn, bỏ qua duyệt".
- Khi chạy, Claude bỏ điểm duyệt kế hoạch bốn phần và các lần dừng chờ giữa chừng để chốt phương án; riêng quy trình nào ghi điểm duyệt kế hoạch bốn phần cho một trường hợp (ví dụ đổi tên hàng loạt trong quy trình đặt tên và đổi tên, mã A11) thì vẫn dừng ở trường hợp đó. Riêng đoạn xem trước (quy trình dựng đoạn xem trước, mã B5) mà David yêu cầu thì vẫn dừng chờ David xem.
- Điểm nào cần chọn thì Claude theo mặc định của skill; skill chưa có mặc định thì theo tiêu chí của skill, và ghi "đã chọn X vì Y" trong báo cáo. Câu nói chạm lằn ranh thì theo mặc định giữ nguyên lời nói (không dùng làm chữ đồ hoạ, tiêu đề, mô tả) và liệt kê trong báo cáo.
- Chế độ tự chạy **vẫn giữ** điểm duyệt gửi tin, tài khoản và xoá; điểm duyệt thông tin về David; và điểm xác nhận hai lần khi yêu cầu khác quy trình.
- Không làm tiếp được (thiếu tệp, nguồn hỏng, không có mặc định cho một lựa chọn làm đổi hẳn kết quả) thì Claude dừng lại và báo David. Render lâu không phải lý do dừng: Claude chạy nền. Báo cáo cuối ghi đã chọn gì và đã sửa quy trình chỗ nào.

**Góp ý của David về sản phẩm là lời duyệt** cho đúng thay đổi đó, gồm cả việc ghi thay đổi vào skill (quy trình sửa video theo góp ý, mã B13): Claude sửa, render lại và giao lại mà không hỏi. Góp ý làm khác quy trình hiện hành thì qua điểm xác nhận hai lần khi yêu cầu khác quy trình. Claude tự thấy cần đổi quy trình ngoài lời góp ý thì sửa và báo trong kết quả, không cần điểm duyệt kế hoạch bốn phần; riêng thông tin về David vẫn qua điểm duyệt thông tin về David, và tầng trục cùng tầng nguyên lý của bộ não chỉ đổi theo luật thăng cấp của trục tri thức.

**Không lệch quy trình:** Claude làm đúng từng bước của quy trình theo thứ tự, đánh dấu từng bước trên phiếu việc (quy trình phiếu việc, mã A10). Giữa chừng thấy quy trình sai, thiếu, hay hai chỗ ngược nhau thì
**sửa đúng chỗ đó của quy trình** (chọn theo thứ tự ưu tiên ở `working-standards.md`, mục "Khi hai điều ngược nhau"), ghi nhật ký thay đổi, rồi làm tiếp theo bản đã sửa và báo trong kết quả;
không làm khác quy trình mà không sửa quy trình.

## 2. Việc chưa có quy trình trong cây

Claude làm theo gốc với khung quy trình dưới đây (điểm duyệt kế hoạch bốn phần áp dụng vì việc chưa có quy trình); xong việc, **trước khi báo xong**, viết cách vừa làm thành một quy trình (file quy trình đặt đúng
nhánh, script đã dùng để ra kết quả đưa vào repo) và thêm một dòng vào mục 3 — cách viết thành skill: `skills/continuous-learning/SKILL.md` Việc 3.
Lần sau việc đó đã có quy trình, phiên nào cũng làm giống nhau.

**Khung một quy trình** (mọi file quy trình có đủ): **Khi nào dùng** · **Đầu vào** · **Các bước** (lệnh, script có trong repo, không
ghi cố định công cụ chỉ một thiết bị có) · **Điểm duyệt** (điểm duyệt gửi tin, tài khoản và xoá / điểm duyệt thông tin về David ở bước nào, chỗ David cần xem nếu có, hoặc "không có"; quy trình đã có thì không có điểm duyệt kế hoạch bốn phần) · **Xong khi** (đo được) · **Kiểm gì** ·
**Lỗi hay gặp** (nếu có). Công cụ kiểm tra `automation/check-process-tree.py` chạy mỗi lần đẩy GitHub: mọi quy trình trỏ tới file có thật, có điểm duyệt và
"Xong khi"; mọi `SKILL.md` dùng chung có mục "Xong khi" và có quy trình trong cây.

## 3. Nhánh và quy trình

### A. Bộ não (cách làm việc, lưu, đồng bộ, học)
| Mã | Việc (David hay nói) | Tệp quy trình | Điểm duyệt | Xong khi |
|---|---|---|---|---|
| A1 | "cập nhật não", đẩy hoặc kéo GitHub | [AGENTS.md, luật một GitHub công khai giữ toàn bộ bộ não](AGENTS.md) · `automation/sync.sh` | không có (lời David là lệnh) | lệnh báo "Đã đẩy lên GitHub", `git status` sạch |
| A2 | cài bộ não lên thiết bị mới (Mac, Windows qua WSL, Linux) | [setup-guide.md](setup-guide.md) · [automation/other-devices/README.md](automation/other-devices/README.md) | không có điểm duyệt kế hoạch bốn phần; mật khẩu thiết bị thì David tự gõ | `check-device.sh` ra "MÁY NÀY DỰNG GIỐNG MAC CHÍNH" |
| A3 | "nhìn lại tuần", "tự học", "học từ kênh X", "học cái này thành quy trình" | [skills/continuous-learning/SKILL.md](skills/continuous-learning/SKILL.md) | không có điểm duyệt kế hoạch bốn phần: phân tích và sửa tự chạy, báo sau; điểm duyệt thông tin về David khi sửa thông tin về David, màu, nhận diện | theo mục "Xong khi" của skill |
| A4 | "nâng cấp", "tái bản", luật chồng chéo, gom luật trùng | [continuous-learning Việc 4 (nâng cấp bộ não)](skills/continuous-learning/SKILL.md) · [skills/restructure/SKILL.md](skills/restructure/SKILL.md) | không có điểm duyệt kế hoạch bốn phần: đo, chưng cất, dọn tự chạy, báo số đo trước và sau khi sửa; cắt giảm (chuyển vào lưu trữ), đưa lên tầng 1 (nguyên lý), cập nhật dần tầng 0 (trục) đều tự chạy theo luật thăng cấp (`knowledge-axis.md` mục 4) | `measure-overlap.py` dưới ngưỡng ở mọi bộ, bản luật không còn câu trùng hay ngược nhau |
| A5 | học, sửa, lưu thông tin mới vào bộ não (ghi nhớ, kiến thức, hồ sơ) | [knowledge-base/knowledge-axis.md](knowledge-base/knowledge-axis.md) · [quy ước liên kết](knowledge-base/link-conventions.md) | không có điểm duyệt kế hoạch bốn phần; thông tin về David thì điểm duyệt thông tin về David; thăng cấp tầng theo luật của trục, tự chạy | mỗi ý ở đúng một nguồn duy nhất, có dòng ở `maps/`, công cụ kiểm tra liên kết đạt |
| A6 | giao kết quả cho David | [multichannel-distribution bước 5](skills/video-production/multichannel-distribution/SKILL.md) | không có: giao, lên Drive ngay; David chốt thì tự dọn, đưa dự án lên Drive, xoá bản gốc theo quy trình | bản cuối ở nơi giao của thiết bị (Mac: trang Chờ đăng và Drive; thiết bị chỉ dựng video: Drive); David theo dõi từ xa thì gửi thêm bản nhẹ dưới 30 MB qua tệp đính kèm |
| A7 | việc chưa có quy trình: hỏi lại khi chưa rõ yêu cầu, trình bốn phần | [skills/requirements-gathering/SKILL.md](skills/requirements-gathering/SKILL.md) | chính là điểm duyệt kế hoạch bốn phần | theo mục "Xong khi" của skill |
| A8 | trước mọi việc chưa có đủ hình mẫu; "nghiên cứu hình mẫu", "xem người ta làm thế nào", "học từ người đã thành công" | [knowledge-base/role-models/research-process.md](knowledge-base/role-models/research-process.md) | không có cho phần nghiên cứu và ghi bản đồ (phần chuẩn bị); đưa vào skill, luật: theo việc chính | mục nhỏ có ít nhất 5 hình mẫu (việc lớn 10) đủ bốn cột, có ngày đo; nhật ký có mục mới; tin giao có 2–3 dòng đối chiếu |
| A9 | lập bảng giao việc, bóc bước thực thi cho các ban | [Lập bảng giao việc](skills/shared-operating-procedure.md#2a-lập-bảng-giao-việc) | lập bảng theo quy trình này; quyết định nghiệp vụ chưa chốt được đưa thành việc cần duyệt | mỗi dòng có hành động, ban, hạn và đầu ra kiểm được; thứ tự đúng phụ thuộc; Kết quả và Vấn đề trống |
| A10 | mọi việc cần đầu ra, với mọi AI: "làm theo đủ quy trình", AI khác bỏ bước | [automation/work-ticket/README.md](automation/work-ticket/README.md) | không có điểm duyệt kế hoạch bốn phần; điểm duyệt gửi tin, tài khoản và xoá, điểm duyệt thông tin về David theo quy trình của việc; quy trình gốc (mã ROOT) có bước `approval` là điểm duyệt kế hoạch bốn phần cho việc chưa có quy trình | `work-ticket.py check` đạt, video giao qua cổng giao `ready-to-post.sh send` |
| A11 | đặt tên file, thư mục, script, cờ dòng lệnh mới; đổi tên, "đổi sang tiếng Anh", "chuẩn tên", "chuẩn hoá", tên bị viết tắt | [automation/rename/README.md](automation/rename/README.md) | điểm duyệt kế hoạch bốn phần khi đổi tên hàng loạt (danh sách đổi, phạm vi máy và Drive); đặt một tên mới theo từ vựng thì không có | `rename.py` chạy lại báo 0 thay đổi, `check-two-layer-language.py --all` đạt, liên kết 0 gãy, dự án mới tạo và chụp khung được, bot chạy lại |
| A12 | dùng bộ não trên thiết bị khác (Mac, Windows, Linux) hay AI khác (Codex, Gemini, Antigravity, Copilot, Cursor); "chạy được ở mọi máy, mọi AI", thêm AI mới | [automation/portability/README.md](automation/portability/README.md) | không có điểm duyệt kế hoạch bốn phần; đăng nhập tài khoản AI mới thì David tự làm | `check-ai-independence.py` đạt, lượt `portability` trên GitHub đạt Ubuntu và macOS, `test-ai.sh` đạt với mọi AI có trên máy |
| A13 | viết hay sửa chữ tiếng Việt trong bộ não; "lời văn chuẩn", "không viết tắt", "câu đứng riêng không hiểu được", mã hay số thứ tự trong câu văn | [automation/wording/README.md](automation/wording/README.md) | không có điểm duyệt kế hoạch bốn phần; câu về thông tin của David qua điểm duyệt thông tin về David | `standalone-wording.py --all` báo không còn chỗ cần sửa; 20 câu ngẫu nhiên đứng riêng vẫn hiểu; bộ kiểm liên kết và cây quy trình đạt |

### B. Sản xuất video (gốc nhánh: `multichannel-distribution` — một tài nguyên vào, đủ bản dài, clip, bài đăng ra)
| Mã | Việc (David hay nói) | Tệp quy trình | Điểm duyệt | Xong khi |
|---|---|---|---|---|
| B1 | gửi video hoặc ghi âm (có hay không kèm lời), "làm video này", "làm bài đăng" | [multichannel-distribution](skills/video-production/multichannel-distribution/SKILL.md) | không có (Claude không đăng, chỉ chuẩn bị gói đăng; David chốt thì tự dọn); quy trình dựng: có hình người nói thì quy trình dựng video tự quay (mã B6), chỉ có tiếng hoặc David gọi là podcast thì quy trình dựng podcast thành video đồ hoạ (mã B7) | theo mục "Xong khi" của skill |
| B2 | gửi liên kết Drive, YouTube, file hoặc thư mục | [receive-resources.md](skills/video-production/multichannel-distribution/references/receive-resources.md) | không có (phần chuẩn bị) | file gốc ở `~/Movies/episode-<tên>/1-source/`, đọc được khung, độ dài, tiếng |
| B3 | lọc có đáng làm không, phân theo ba hướng nghề, ghi nhật ký nội dung | [khối 00 mục 0b](skills/video-production/modules/00-content-screening/README.md) | không có (phần chuẩn bị); kết quả lọc đưa vào kế hoạch của quy trình xử lý tài nguyên mới (mã B1) hoặc quy trình cắt và tách video theo hướng nghề (mã B4) | có `direction-split.md` của tập và mục nhật ký của từng hướng có ý |
| B4 | "cắt đoạn thừa, tách thành các video theo hướng công việc" | [split-by-direction.md](skills/video-production/edit-video-by-style/references/split-by-direction.md) | không có (gói đăng chuẩn bị sẵn, David tự đăng; David chốt thì tự dọn) | mỗi hướng một dự án dựng xong kèm clip ngắn và gói phát hành, đã giao |
| B5 | "render một đoạn ngắn cho tôi xem trước" | [test-segment.md](skills/video-production/edit-video-by-style/references/test-segment.md) | sau bước 6 dừng chờ David xem đoạn thử rồi mới dựng cả video (đây là việc David yêu cầu) | David nhận đoạn thử, nói duyệt hay sửa trước khi dựng cả video |
| B6 | dựng video tự quay (một video, nhiều file một buổi), ghép vlog | [edit-video-by-style](skills/video-production/edit-video-by-style/SKILL.md) | không có (David chốt thì tự dọn) | theo mục "Xong khi" của skill |
| B7 | podcast hoặc ghi âm thành video đồ hoạ | [edit-podcast](skills/video-production/edit-podcast/SKILL.md) | không có (David chốt thì tự dọn) | theo mục "Xong khi" của skill |
| B8 | cắt highlight, clip ngắn | [cut-highlights](skills/video-production/cut-highlights/SKILL.md) | không có (David chốt thì tự dọn) | theo mục "Xong khi" của skill |
| B9 | học cách trình bày từ video mẫu David gửi | [analyze-reference-video](skills/video-production/analyze-reference-video/SKILL.md) | không có điểm duyệt kế hoạch bốn phần: phân tích, phiếu học, đưa vào skill tự chạy, báo sau; đụng màu chủ đạo, chữ ký nhận diện: điểm duyệt thông tin về David | theo mục "Xong khi" của skill |
| B10 | tiêu đề, mô tả, chương, teaser, bài đăng theo giọng David | [khối 15](skills/video-production/modules/15-publishing/README.md) · [giọng David](skills/video-production/brand-profiles/david-brand-voice.md) | không có riêng (nằm trong việc chính) | `publishing/publishing.md` đủ mục, đúng giọng, chữ nguyên văn lời David |
| B11 | "đã đăng <tập>" (David tự đăng) | [khối 15](skills/video-production/modules/15-publishing/README.md) (gói đăng) · [khối 19](skills/video-production/modules/19-posting/README.md) (tạm ngưng: Claude không đăng) | không có | sổ danh mục ghi "đã đăng" kèm liên kết David gửi; bản chờ đăng đã dọn (`ready-to-post.sh done`) |
| B12 | số liệu sau 24 giờ hoặc 7 ngày, hộp thư | [khối 20](skills/video-production/modules/20-inbox-and-metrics/README.md) · [khối 16](skills/video-production/modules/16-metrics-analysis/README.md) | đọc số liệu thì không có; trả lời bình luận, tin nhắn: điểm duyệt gửi tin, tài khoản và xoá; sửa skill theo số liệu: tự sửa, báo sau | `metrics.md` cập nhật kèm 1–3 đề xuất |
| B13 | góp ý trên video đã dựng ("cảnh 2:08 chữ to quá", "bỏ cảnh X") | [edit-video-by-style mục "Sửa theo góp ý"](skills/video-production/edit-video-by-style/SKILL.md) | không có điểm duyệt kế hoạch bốn phần: góp ý trong phạm vi quy trình là lời duyệt cho chính thay đổi đó, kể cả ghi vào skill (mục 1); góp ý làm khác quy trình: điểm xác nhận hai lần khi yêu cầu khác quy trình; màu chủ đạo, chữ ký nhận diện: điểm duyệt thông tin về David; Claude tự thấy cần đổi thêm: sửa quy trình, báo sau, trừ màu chủ đạo, chữ ký nhận diện và thông tin về David luôn qua điểm duyệt thông tin về David | sửa đúng chỗ và sửa skill, render lại toàn bộ, giao lại |
| B15 | "cho tôi thấy hết hiệu ứng trong bộ não", "lấy từ các video gốc từng đoạn phù hợp với từng hiệu ứng" | [effect-library-from-source-videos.md](skills/video-production/layout-design/effect-library-from-source-videos.md) | không có điểm duyệt kế hoạch bốn phần; điểm duyệt thông tin về David khi đụng màu chủ đạo, chữ ký nhận diện | mọi kiểu có code có một cảnh trong bản xem hoặc ghi "chưa có cảnh", có bảng mốc, đã đẩy GitHub |
| B14 | intro thương hiệu DAVID TRẦN, đoạn mở đầu kênh, thay cảnh mới vào intro | [brand-intro.md](skills/video-production/edit-video-by-style/references/brand-intro.md) | không có điểm duyệt kế hoạch bốn phần: chữ, độ dài, khung, logo, nguồn nhạc theo mặc định của quy trình; góp ý sau giao: quy trình sửa video theo góp ý (mã B13) | bản ngang 1920×1080, 10–13 giây kể cả 2 giây nhạc nhỏ dần, ở Chờ đăng và Drive kèm ghi nguồn nhạc, khoảng −14 LUFS, cảnh đẹp nhất, không lộ logo, tên hiện đúng chữ then chốt của câu hát trọn vẹn |

### C. Trang web, trình duyệt
| Mã | Việc (David hay nói) | Tệp quy trình | Điểm duyệt | Xong khi |
|---|---|---|---|---|
| C1 | làm trang cuộn, trang giới thiệu | [scroll-page-design](skills/scroll-page-design/SKILL.md) | không có điểm duyệt kế hoạch bốn phần; Bước 0 chỉ hỏi phần brief còn thiếu mà chỉ David đưa được | theo mục "Xong khi" của skill |
| C2 | điều khiển trình duyệt, thử trang web | [browser-control](skills/browser-control/SKILL.md) | điểm duyệt gửi tin, tài khoản và xoá trước khi gửi biểu mẫu, xoá, nhập dữ liệu cá nhân; không đăng bài | theo mục "Xong khi" của skill |

### D. Hướng tài chính
Nhánh này chưa có việc nào. Việc đầu tiên của hướng tài chính chưa có quy trình riêng, nên AI làm theo quy trình gốc (mục 2), trình David kế hoạch bốn phần chờ duyệt, làm xong thì viết cách làm thành quy trình mới của hướng tài chính để lần sau tự chạy.

### E. Chạy trên Mac chính (bot Telegram, lịch tự chạy)
Các quy trình dưới chỉ chạy trên Mac chính (có bot và lịch); thiết bị khác có đủ tệp trong repo nhưng không chạy.

| Mã | Việc (David hay nói) | Tệp quy trình | Điểm duyệt | Xong khi |
|---|---|---|---|---|
| E1 | "tổng hợp tin", "hôm nay ai nhắn gì", lịch 7:00 sáng | [message-digest](skills/message-digest/SKILL.md) | không có điểm duyệt kế hoạch bốn phần; chỉ đọc tin, không gửi tin thay David (điểm duyệt gửi tin, tài khoản và xoá) | theo mục "Xong khi" của skill |
| E2 | "gom", "đóng gói", lịch 23:00 mỗi đêm và 06:30 thứ 6 | [productize](skills/productize/SKILL.md) | không có điểm duyệt kế hoạch bốn phần; đề xuất gói mới chờ David chọn | theo mục "Xong khi" của skill |
| E3 | bot Sổ nhớ, bot Điều hành, lịch tự chạy, trang xem kết quả: cài, sửa, khởi động lại | [bản đồ Mac chính](maps/main-mac.md) · [notebook-bot/README.md](automation/notebook-bot/README.md) | điểm duyệt gửi tin, tài khoản và xoá trước khi gửi tin thay David | `launchctl list \| grep com.david` đủ ba nhãn, nhật ký bot không có lỗi mới |
