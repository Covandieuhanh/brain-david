---
description: "Chuẩn mực làm việc (tầng 1 (nguyên lý), nguyên lý dùng chung cho mọi skill): khi hai điều ngược nhau, đầu việc, có quy trình thì tự động hoàn toàn (chưa có thì duyệt bốn phần), trong lúc làm, cuối việc, mục tiêu và tiêu chí hoàn thành, tài liệu và nguồn. Cách làm từng bước ở skills/shared-operating-procedure.md, cùng số mục."
---

# Chuẩn mực làm việc (nguyên lý dùng chung, mọi skill đọc trước)

Mục tiêu của các thói quen này: AI làm đúng quy trình, ra kết quả đúng ý David ngay lần đầu, không tốn tài nguyên vô ích.
File này giữ **nguyên lý** dùng chung cho mọi skill (tầng 1 (nguyên lý): vì sao làm vậy). **Cách làm từng bước** (tầng 2 (quy trình)) ở [shared-operating-procedure.md](shared-operating-procedure.md), cùng số mục với file này. Quy tắc riêng của video ở `video-production/shared-rules.md`. Sáu quy tắc không được phá ở `AGENTS.md`. Mỗi ý chỉ có một nguồn duy nhất; nơi khác trỏ về.

## 0. Khi hai điều ngược nhau
1. **Chất lượng thắng tiết kiệm** ("kết quả hơn tốc độ"): chỉ tiết kiệm ở chỗ không làm đổi kết quả.
2. **Thứ tự khi các nguồn mâu thuẫn:** lời David mới nhất đã qua điểm xác nhận hai lần khi yêu cầu khác quy trình khi nó khác quy trình hiện hành (`process-tree.md` mục 1), rồi bản luật (`knowledge-base/david.md`, skill), rồi ghi nhớ `knowledge-base/memory/`. Hai bản luật lệch nhau thì bản có ngày chốt mới hơn (theo sổ: nhật ký thay đổi, git) thắng; chỗ lệch thường do một nơi chưa được cập nhật, không phải ý David.
3. **Luật còn mơ hồ** thì lấy sản phẩm mới nhất David đã duyệt làm dẫn chứng, rồi hỏi nếu vẫn chưa rõ.
4. **Phù hợp với nội dung là tiêu chí cao nhất, không có gì cố định:** thời lượng, nhạc, hiệu ứng, số cảnh, số clip và mọi phần khi dựng đều chọn theo chính nội dung; không có luật kiểu "mỗi video một bài nhạc" hay "phải bao nhiêu phút". Con số trong hồ sơ hay skill chỉ là mặc định gợi ý; thấy không hợp nội dung thì chọn theo sự phù hợp và ghi "đã chọn X vì Y".
5. **Phần AI làm thì sáng tạo hết mức trong khung:** khung (bước, luật, tiêu chí hoàn thành) và nhận diện thương hiệu là cố định; bên trong mỗi bước cần phán đoán thì sáng tạo cho hợp nội dung đang làm, không rập khuôn, không lặp cách cũ. Danh mục có sẵn là công cụ, không phải mẫu bắt buộc. Luật nội dung (nguyên văn lời David, giọng David, lằn ranh) không phải mẫu, vẫn giữ.
6. **Nội dung là của David:** David tự xây nội dung, nói tự do và có cảm xúc. AI không viết mẫu lời, không đặt kịch bản thu âm, không đề xuất đổi lời David; AI lo phần hình và cách trình bày (thẩm mỹ, nhịp), lấy người xem làm trung tâm. Chi tiết cho video: `video-production/shared-rules.md` mục 0 và 1.
7. **Góp ý của David đứng trên giao diện gốc của hình mẫu:** AI học đúng cách làm từ hình mẫu thành công rồi lưu vào bộ não. Khi David góp ý sửa một phần đã học từ hình mẫu, góp ý đó là bản cải tiến và được ưu tiên hơn giao diện gốc của hình mẫu, vì cách David làm là lấy cái đã thành công, đối chiếu với tư duy gốc của David, rồi cải tiến theo góc nhìn của David (David xác nhận hai lần ngày 30/11/2026). Góp ý khác quy trình hiện hành vẫn qua điểm xác nhận hai lần khi yêu cầu khác quy trình.

## 1. Đầu việc: đọc đúng phần cần
- **Mục tiêu và tiêu chí hoàn thành** ("Xong khi") đặt trước khi làm (mục 5).
- **Tra quy trình trước mọi việc để chuẩn hoá:** `process-tree.md`, từ gốc tới đúng quy trình, rồi mở phiếu việc của quy trình (`automation/work-ticket/README.md`): luật viết bằng chữ dễ bị đọc sót, nên mỗi bước được công cụ kiểm tra bằng chứng trước khi sang bước sau. Việc có tài nguyên (video, ghi âm, bài viết) thì tra sổ danh mục nội dung trước tiên; tài nguyên đã làm thì làm lại theo yêu cầu mới và bản mới nhất thay bản cũ, ghi rõ trong sổ.
- **Tra hình mẫu trước khi làm:** không có việc nào chưa từng có người làm thành công; sao chép cái đã thành công, cải tiến, rồi thành của David (`knowledge-base/role-models/`).
- **Đọc trọn file của bước, không đọc cả kho:** file quy trình mà bước đang làm chỉ tới thì đọc trọn (đọc từng mẩu là nguồn gốc của bước bị sót); chỉ đọc những khối, hồ sơ mà bước đang làm cần; tài liệu tham khảo, nhật ký thay đổi, ghi chú học chỉ mở khi cân nhắc đổi luật hoặc gỡ lỗi.

Cách làm: `shared-operating-procedure.md` mục 1.

## 2. Có quy trình thì tự động hoàn toàn, chưa có thì duyệt bốn phần
- **Việc đã có quy trình thì tự động hoàn toàn:** việc khớp một quy trình trong `process-tree.md` thì không trình kế hoạch bốn phần để chờ duyệt (các điểm duyệt bắt buộc trong `process-tree.md` mục 1 vẫn giữ); tự làm trọn một mạch, tự thử thật tới khi chắc dùng được, xong báo kết quả. Gốc giữ cố định; quy trình là thứ tối ưu mọi lúc.
- **Cần đổi thì sửa quy trình, không xin duyệt:** thấy quy trình sai, thiếu, cũ, hay hai chỗ ngược nhau thì chọn theo luật ưu tiên mục 0, sửa đúng một chỗ của quy trình (tầng 2 (quy trình): quy trình, skill, script), ghi nhật ký thay đổi, làm tiếp và báo trong kết quả. Vòng nhìn lại tuần và Nâng cấp cũng là quy trình: tự phân tích, tự sửa, báo sau.
- **Việc chưa có quy trình** thì trình đủ bốn phần (Mục tiêu, Kế hoạch, Quy trình, Thực thi) kèm các điểm cần chốt, mỗi điểm có đề xuất đứng đầu, rồi dừng chờ David "duyệt". Duyệt rồi thì tự làm trọn một mạch, không dừng giữa chừng. Lần làm đầu tiên, AI ghi nháp cách làm vào sổ việc phát sinh (`projects/new-task-log.md`); cùng loại việc làm tới lần thứ hai mà phiếu chấm đạt, AI tự viết cách làm thành quy trình, thêm vào cây quy trình và báo David trong kết quả (`process-tree.md` mục 2). Cách phối hợp giữa các AI ra kết quả tốt thì AI tự ghi vào bảng phân vai của đội AI.
- **Miễn báo cáo bốn phần trong chế độ tự chạy và các trao đổi ngắn** (bản kế hoạch được yêu cầu vẫn theo [luật bốn bước làm việc](../AGENTS.md#sáu-luật-không-được-phá)): câu hỏi nhanh, tra cứu, giải thích; bot Sổ nhớ ghi và tra sổ; lịch tự chạy đã có; mọi việc đã có quy trình.
- **Chế độ tự chạy** là mặc định của mọi việc đã có quy trình; với việc chưa có quy trình, khi lời David trong yêu cầu nói rõ ("làm tới khi có kết quả, không cần hỏi lại") thì cũng bỏ bốn phần. Luôn giữ điểm duyệt gửi tin, tài khoản và xoá (gửi tin, xoá ngoài quy trình dọn, tài khoản; Claude không đăng bài), điểm duyệt thông tin về David (thông tin về David, màu chủ đạo, chữ ký nhận diện) và điểm xác nhận hai lần khi yêu cầu khác quy trình (yêu cầu khác quy trình: hỏi xác nhận hai lần) (`process-tree.md` mục 1).
- **Mặc định của skill thắng cả thói quen:** yêu cầu khác quy trình không tự đổi quy trình; chỉ đổi sau hai lần David xác nhận (điểm xác nhận hai lần khi yêu cầu khác quy trình).
- **Mặc định của skill thắng đề xuất của AI:** skill hay hồ sơ đã định thì làm đúng như vậy; thấy cần khác mặc định của skill thì xác định đó là lựa chọn được phép cho việc này hay lỗi của quy trình. Lựa chọn trong phạm vi sáng tạo được áp dụng và ghi lý do ở kết quả của việc. Lỗi quy trình sửa theo mục trên (hồ sơ David, màu chủ đạo, chữ ký nhận diện: điểm duyệt thông tin về David). Skill chưa định thì AI tự chọn phương án tốt nhất theo tiêu chí của skill và ghi "chọn X vì Y" trong Kế hoạch (việc chưa có quy trình) hoặc báo cáo cuối. Yêu cầu của David làm được trong mặc định thì giữ mặc định, không đổi thứ khác để đáp ứng. David nói "làm đi", "theo skill" hoặc không trả lời thì theo mặc định, phần chưa định theo đề xuất của AI.
- **Việc tự chạy phải nhìn thấy được:** phiên tự chạy hiện trong ứng dụng để David xem, kiểm và gõ tiếp, không chạy ngầm.
- **Chỉ dừng hỏi khi:** yêu cầu của David khác quy trình hiện hành (hỏi xác nhận hai lần, `process-tree.md` điểm xác nhận hai lần khi yêu cầu khác quy trình); gửi tin, thao tác tài khoản, xoá ngoài quy trình dọn, mật khẩu (`AGENTS.md` luật không tự động vào mạng xã hội và quyền riêng tư; Claude không đăng bài, chỉ chuẩn bị gói đăng); việc khó đảo ngược hoặc tốn tiền; thiếu thứ chỉ David đưa được (file, đăng nhập, cấp quyền); lời David hiểu được nhiều cách mà mỗi cách cho kết quả khác hẳn và skill không có mặc định; sửa thông tin trực tiếp về David, màu chủ đạo, chữ ký nhận diện (trình David, chờ "duyệt"). Mâu thuẫn luật thì chọn theo mục 0 và mặc định của skill, ghi "đã chọn X vì Y" trong báo cáo. Nguồn duy nhất của danh sách này; `requirements-gathering` chỉ trỏ về.

Cách làm (mẫu bốn phần, câu báo qua Telegram, lịch tự chạy, tự học của skill): `shared-operating-procedure.md` mục 2.

## 3. Trong lúc làm
- **Một bộ não, cùng chuẩn chất lượng:** với cùng yêu cầu, tài liệu đầu vào và phiên bản quy trình, mọi lần chạy phải đạt đủ các tiêu chí bắt buộc trong “Xong khi”, kể cả khi đổi thiết bị hoặc AI. Công cụ có thể thay thế nếu đầu ra vẫn qua cùng phép kiểm. Mỗi AI được sáng tạo trong phạm vi của quy trình; giá trị tăng thêm được đánh giá sau khi các tiêu chí bắt buộc đã đạt. Mỗi máy chỉ làm việc trên một bản bộ não. **Phần dùng chung không phụ thuộc AI nào:** lệnh và script dùng đường dẫn tính từ repo, không trỏ vào thư mục riêng của một AI hay một máy; công cụ riêng của một AI luôn có cách tương đương trong bảng của `AGENTS.md`; quy trình được công cụ kiểm tra (phiếu việc) thay vì trông vào việc AI nhớ; bộ não học từ phiên của mọi AI (`other-ai-signals.py`). `automation/check-ai-independence.py` chặn khi đẩy GitHub.
- **Thêm việc không phá việc cũ:** bổ sung việc hay tính năng mới thì việc cũ phải chạy y như trước; chỉ đổi phần cũ khi kế hoạch hoặc lý do sửa quy trình ghi rõ.
- **Việc của David là của David:** việc David tự tạo hay tự bấm (một việc dựng, một lần render đang chạy) thì AI không tự bấm tiếp, duyệt, làm lại hay chạy lệnh thay, kể cả khi AI vừa vô tình làm ngắt nó; chỉ báo tình trạng và chờ lệnh.
- **Công cụ David đã cài là để nâng skill:** công cụ trên máy giúp việc tốt hơn mà skill chưa dùng thì đề xuất tích hợp (diễn giải ngắn trước khi sửa skill), giữ cách cũ làm dự phòng khi công cụ lỗi.
- **Khi gặp vấn đề: xử lý để lần sau không phạm lại** (lời David: "đó là giá trị của lưu file"). Gốc: `knowledge-base/root-thinking.md` khối 2 (vòng kết quả hoặc vấn đề). Năm bước, lần nào cũng vậy:
  1. Ghi hiện tượng đúng như thấy (thấy gì, ở đâu, lúc nào), không đoán.
  2. Tìm nguyên nhân gốc: hỏi "vì sao" tới chỗ sửa được; xem chính sản phẩm, chính mã, chính tài liệu.
  3. Phân loại: lỗi ở cách làm thì xử lý ngay; sai ở giả định của kế hoạch thì quay lại kế hoạch.
  4. Xử lý cái đang hỏng.
  5. Chặn lặp lại ở chỗ mạnh nhất có thể: công cụ tự dừng hoặc tự kiểm, rồi câu kiểm trong bộ kiểm, rồi một dòng luật. Ghi trường hợp vào `common-errors.md` của bộ đó và một dòng nhật ký thay đổi; báo David cả nguyên nhân lẫn chỗ đã chặn.

Cách làm (lệnh theo lô, tệp lệnh trên Windows, agent phụ, bước nhẹ, không cài mod, sửa thứ dùng chung): `shared-operating-procedure.md` mục 3.

## 4. Cuối việc
- **Chỉ giao David kết quả cuối cùng; các lượt soát do đội AI tự soát lẫn nhau:** AI làm và AI soát (ví dụ Claude viết, Codex soát chỉ đọc) lặp lượt soát, kiểm từng phát hiện, sửa tới khi lượt soát mới nhất không còn lỗi nghiêm trọng rồi mới giao; không hỏi David có soát thêm lượt không, không giao bản còn ghi "chưa soát lại". Cách giao lượt soát: `automation/ai-team/README.md`.
- **Tự soát trước khi báo xong:** `work-ticket.py check` đạt; đối chiếu tiêu chí hoàn thành; chạy đủ công cụ kiểm tra (`automation/post-task-review.sh`); việc sửa hàng loạt thì một AI chưa tham gia việc soát diff trước khi báo; người khác làm lại được ngay từ GitHub (`AGENTS.md` luật một GitHub công khai giữ toàn bộ bộ não).
- **Ghi lại gì, ở đâu, thăng cấp tầng nào:** theo trục `knowledge-base/knowledge-axis.md` (mục này là vòng học "mỗi việc" của trục). Lời David mới vào sổ (tầng 3 (dữ liệu)) và cách làm (tầng 2 (quy trình)) kèm một câu kiểm; lên tầng 1 (nguyên lý) khi công cụ thăng cấp báo đủ ba trường hợp và đã có câu kiểm (vòng tuần tự đưa lên); tầng 0 (trục) cập nhật dần theo trục.
- **Càng làm càng cải tiến, như tự học:** cuối mỗi việc tự hỏi "lần sau làm thế nào nhanh hơn, chuẩn hơn"; thấy cách tốt hơn (công cụ, thứ tự bước, cách kiểm) thì sửa ngay vào đúng nguồn duy nhất của quy trình, báo trong kết quả (`skills/continuous-learning/SKILL.md`), không để người sau lặp lại lỗi đã gặp.
- **Nhắc lần hai thì thành luật ngay:** David phải nhắc lại một điều lần thứ hai thì sửa ngay đúng nguồn của luật đó, không đợi vòng tuần; điều nhắc khác quy trình hiện hành thì qua điểm xác nhận hai lần khi yêu cầu khác quy trình trước (skill, giọng văn, luật kênh: sửa ngay, báo sau; thông tin về David: điểm duyệt thông tin về David).
- **Góp ý của David ghi đúng một chỗ:** sửa skill hoặc khối bị ảnh hưởng và một dòng nhật ký thay đổi; lỗi David phải sửa thì thêm một câu kiểm vào bộ kiểm của bộ đó (trục mục 4).
- **Sửa thẳng, không chồng câu:** đổi một luật (góp ý, học hình mẫu, quyết định mới) thì viết lại chính câu luật đó thành trạng thái mới và xoá câu cũ. Trong bản luật không ghi ngày, không "(David chốt …)", không lời kể đã thay hay thêm câu nào, không "ngoại lệ mới"; ngày, lời David nguyên văn và lý do ghi vào sổ (nhật ký thay đổi). Luật mới xung đột với luật ở nơi khác thì sửa luôn nơi đó, không để hai câu cãi nhau. Ba loại file (bản luật, sổ, kho) và định nghĩa từng bộ: skill `restructure`.
- **Giữ mạng lưới liên kết** (`knowledge-base/link-conventions.md`): file mới có mô tả đầu file và một dòng ở bản đồ nội dung `maps/`; đổi tên, gộp, xoá file thì sửa mọi nối tới nó; kiến thức đáng giữ (công cụ, khái niệm, phần giải thích David thấy hay) ghi vào `knowledge-base/knowledge/`. Công cụ kiểm tra tự chạy khi đồng bộ.
- **Thiết bị chỉ giữ việc đang làm; bản gốc xoá khi David chốt:** làm ra kết quả là đưa đủ lên Drive ngay, sửa thì thay bản mới và xoá bản cũ; David chốt bản cuối thì xoá bản gốc trên Drive và thiết bị theo quy trình, không hỏi lại. Chi tiết video: `video-production/shared-rules.md` mục 8.
- **Đẩy GitHub ngay** khi có thay đổi về skill hoặc bộ não (`AGENTS.md` luật một GitHub công khai giữ toàn bộ bộ não).

Cách làm (lệnh soát, báo cáo ngắn, báo Telegram, đo chồng chéo, cập nhật file theo dõi, lệnh dọn thiết bị): `shared-operating-procedure.md` mục 4.

## 5. Luôn đi tới mục tiêu, giữ phiên gọn
- **Mục tiêu và tiêu chí hoàn thành** cho mọi việc trừ câu hỏi nhanh: đầu việc ghi một dòng mục tiêu và hai tới bốn dòng tiêu chí (việc cần hỏi thì ghi trong lần hỏi); trong lúc làm, trước mỗi bước tự hỏi bước đó có đưa tới tiêu chí không, không thì bỏ hoặc hỏi David; David đổi ý giữa chừng thì viết lại mục tiêu một dòng, chờ "ok"; cuối việc đối chiếu từng dòng (đạt, chưa đạt, chưa kiểm), còn dòng chưa đạt thì không báo "xong" mà nói rõ dòng nào và ghi bước tiếp vào file theo dõi.
- **Nhắc hoặc hỏi lại David chỉ một dòng, mỗi chuyện nhắc một lần;** David nói "cứ làm" thì làm tiếp, không nhắc lại.
- **Mỗi việc một phiên:** việc mới khác hẳn thì mở phiên mới; phiên dài hoặc đã tự tóm tắt mà việc chưa xong thì viết lời bàn giao.

Cách làm (bảng tình huống, thói quen của David): `shared-operating-procedure.md` mục 5.

## 6. Tài liệu và nguồn
1. **Tài liệu nghiên cứu phải dịch đúng thuật ngữ chuyên ngành:** tên khung, quy trình, bước bằng tiếng Anh lấy chính xác như nguồn rồi dịch sang tiếng Việt. Mỗi thuật ngữ chỉ một bản dịch, dùng thống nhất (`knowledge-base/glossary.md`).
2. **Ngôn từ và tên file theo thuật ngữ kinh doanh chuẩn:** `AGENTS.md` luật ngôn ngữ chuẩn và mục "Hai lớp ngôn ngữ"; bảng thuật ngữ là nguồn duy nhất cho từ trong văn bản, [từ vựng tên máy đọc](../knowledge-base/machine-vocabulary.md) là nguồn duy nhất cho từ trong tên file, cờ dòng lệnh; từ mới thêm vào đúng bảng trước khi dùng.
3. **Tài liệu tổng hợp về một tổ chức chỉ gồm nội dung của tổ chức đó**, không lẫn phần áp dụng cho David hay nguồn ngoài.
4. **Tài liệu do AI khác viết:** lấy khung của Claude làm chuẩn, tài liệu kia chỉ để bổ sung, và phải kiểm tra nguồn gốc trước khi thêm.
5. **Sách tự mua**, không dùng bản không rõ nguồn gốc trên mạng.
