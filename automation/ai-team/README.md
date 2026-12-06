---
description: "Quy trình đội AI (mã A14): dùng ba gói Claude Max, ChatGPT Plus có Codex, Google AI Plus có Gemini và NotebookLM như một đội; Claude Code là tổng điều phối, tự phân vai mọi việc qua bước Phân vai của phiếu việc, giao, kiểm và tổng hợp; giao Codex soát chỉ đọc qua codex-review.sh, giao Gemini CLI nghiên cứu chỉ đọc qua gemini-research.sh, ChatGPT trên trang ChatGPT trong trình duyệt tách biệt của AI, Gemini, NotebookLM trên web qua Claude in Chrome; bàn giao khi đổi tài khoản Claude."
---

# Đội AI: một đầu mối, nhiều gói (quy trình đội AI, mã A14)

David duyệt ngày 29/11/2026 ("Duyệt" cho kế hoạch dùng ba gói AI như một đội và chuẩn bị đổi tài khoản Claude).

## Khi nào dùng

- **Mọi việc có phiếu việc:** bước Phân vai (`assign-roles`) nằm ngay sau bước đặt mục tiêu của quy trình gốc và của mọi quy trình video; Claude tự phân vai theo mục "Phân vai tự động", David không cần nhắc.
- Một việc cần năng lực mà gói khác làm tốt hơn hoặc cần một lượt kiểm độc lập.
- David nói "giao Codex soát", "nhờ Gemini tìm", "đối chiếu bằng NotebookLM", "dùng đội AI", "tối ưu các gói AI".
- Đổi tài khoản Claude, ChatGPT hoặc Google trên Mac chính.

## Đầu vào

- Việc đã có mục tiêu và tiêu chí đạt (phiếu việc đã mở theo quy trình phiếu việc, mã A10).
- Gói đang có: Claude Max (Claude Code, app Claude), ChatGPT Plus (trò chuyện và tạo ảnh trên trang ChatGPT trong trình duyệt tách biệt; Codex đi kèm app ChatGPT trên máy Mac), Google AI Plus (Gemini CLI trong Terminal; Gemini, NotebookLM và Drive trên Chrome).
- Cài trên Mac chính: Codex đi kèm app ChatGPT; Gemini CLI cài bằng `npm install -g @google/gemini-cli` (gói chính chủ Google); tiện ích Claude in Chrome nối với Chrome đã đăng nhập ChatGPT, Gemini, NotebookLM.

## Phân vai tự động

Claude là **tổng điều phối**: tự quyết định phân vai, ghi lý do vào phiếu việc, giao, kiểm và tổng hợp. Mục tiêu của phân vai là kết quả tốt nhất cho việc đó, không phải dùng cho đủ các AI. Việc chưa có quy trình mà ra kết quả đạt thì viết ngay thành quy trình giải pháp; chưa đạt thì ghi vào [sổ việc phát sinh](../../projects/new-task-log.md) để lần sau làm tiếp.

1. **Dùng cái bộ não đã có trước:** quy trình, skill, script, hình mẫu có sẵn thì Claude tự làm theo.
2. **Giao khi bộ não thiếu hoặc AI khác làm tốt hơn:** chọn công cụ theo bảng vai trò bên dưới và các cách phối hợp đã ghi ở mục "Cách phối hợp đã ra kết quả tốt".
3. **Ghi vào phiếu:** bước `assign-roles`, mỗi phần việc một đoạn, ngăn bằng dấu "·": `<phần việc>: tự làm vì <lý do>` hoặc `<phần việc>: giao <Codex, Gemini, ChatGPT hoặc NotebookLM> vì <lý do>`. Bộ kiểm `automation/work-ticket/check-role-assignment.py` chặn ghi chú thiếu lý do hoặc thiếu tên AI hợp lệ.
4. **Tài khoản AI dùng bình thường.** Khi dùng gặp vấn đề (chưa đăng nhập, hết hạn mức, lỗi, công cụ không chạy): Claude tự làm tiếp phần đó, không dừng việc, rồi báo David trong kết quả để David cập nhật lại "nhân viên AI" đó (đăng nhập, đổi gói, cài lại). Đăng nhập và đổi gói vẫn do David tự làm.
5. **Ghi lại khi phối hợp ra kết quả tốt:** phiếu chấm đạt và phần giao cho AI khác góp vào kết quả thì Claude tự thêm một dòng vào mục "Cách phối hợp đã ra kết quả tốt", không cần hỏi.

### Vai trong việc làm video

Quy trình video đã có skill đủ bước, nên Claude tự dựng. Chỉ giao những phần sau:

| Phần việc | Giao cho | Khi nào |
|---|---|---|
| Nghiên cứu video hình mẫu | Gemini (Chrome) | Kho hình mẫu (`knowledge-base/role-models/2-video-content.md`) chưa đủ cho loại video đang làm |
| Đọc thử tiêu đề, mô tả và kế hoạch cảnh như "người xem lạ" | ChatGPT (trình duyệt tách biệt) | Một lượt cho mỗi video trước khi xuất bản cuối: lượt kiểm độc lập cho phạm trù Thị trường |
| Vẽ cảnh nền, biểu tượng hoặc làm đẹp người cho thumbnail video ngang và ảnh bìa video dọc | ChatGPT (trình duyệt tách biệt) vẽ, Claude ghép người và chữ | Chỉ khi ý tưởng cần. Thumbnail và ảnh bìa phải giữ đúng là người trong video, không được biến thành người khác. Mặc định dùng người thật cắt từ khung hình của chính video. AI chỉ được vẽ lại hoặc làm đẹp người khi mặt trong khung gốc rõ và gần chính diện; mặt nghiêng hoặc mờ thì giữ khung thật. Claude soát bằng cách đặt ảnh bìa cạnh khung gốc và hỏi: nhìn vào có nhận ra ngay đúng người này không; không dùng ngưỡng đo cố định. Cảnh nền và biểu tượng thì AI vẽ thoải mái. Cách làm: tiêu chuẩn đóng gói `skills/video-production/modules/15-publishing/packaging-standard.md` mục 5 "Cách làm thumbnail và ảnh bìa: giữ đúng người trong video" |
| Tạo ảnh minh hoạ | ChatGPT (trình duyệt tách biệt) | Chỉ khi kho ảnh của kênh không có ảnh hợp; làm theo mục "Tạo ảnh" bên dưới |
| Vẽ ảnh nền cho thiệp mời, poster, banner, backdrop, ảnh bài đăng có chữ | ChatGPT (trình duyệt tách biệt) vẽ, Claude ghép chữ | ChatGPT vẽ ảnh không chữ; Claude ghép chữ bằng font thật qua HTML; làm theo mục "Tạo ảnh" bên dưới |
| Soát mã cảnh | Codex (`codex-review.sh`) | Chỉ khi cảnh đồ hoạ chuyển động phức tạp |
| Chạy thử một quy trình viết cho người ngoài (gói năng lực) | Claude Sonnet điều phối và chấm: gọi Claude Haiku làm AI mới chỉ đọc thư mục đầu vào (mỗi vai một AI mới riêng), chấm chặt theo bài kiểm giữ riêng; Claude Sonnet khác sửa câu chữ quy trình, sửa lần lượt khi cùng tệp. Codex (`codex-review.sh`, chỉ đọc) dùng thay Haiku khi cần một mô hình khác hãng | Mô hình nhẹ không có bộ não làm lộ lỗi câu chữ của quy trình; lỗi dịch chuyển giữa các lượt thì gom luật thành một bảng kiểm thay vì thêm luật rời. Đạt ở cả năm năng lực ngày 05/12/2026 |

### Tạo ảnh

Mọi việc tạo ảnh (thiệp mời, poster, banner, backdrop, ảnh bìa, ảnh bài đăng, ảnh minh hoạ) đều giao ChatGPT vẽ trên trang ChatGPT trong trình duyệt tách biệt của AI (Claude dùng trình duyệt có sẵn trong ứng dụng Claude); Claude không tự vẽ ảnh. **Ảnh có chữ** (thiệp mời, poster, banner, backdrop, ảnh bài đăng có chữ) làm theo hai lớp: ChatGPT chỉ vẽ ảnh nền và hình chính, không có chữ, chừa sẵn vùng trống cho chữ theo bố cục Claude định trước; Claude ghép toàn bộ chữ, logo và mã QR bằng font thật có hỗ trợ tiếng Việt qua trang HTML xuất ảnh bằng Chrome (mẫu ở [automation/image-tools/text-overlay/](../image-tools/text-overlay/README.md)), tiêu đề chữ có chân, chi tiết chữ không chân, màu nhấn theo chuẩn thiết kế ảnh; tệp HTML ghép chữ lưu trong thư mục dự án để lần sau sửa chữ không phải tạo lại ảnh. **Ảnh không có chữ** (ảnh minh hoạ) vẫn do ChatGPT vẽ trọn. Thumbnail video ngang và ảnh bìa video dọc là ngoại lệ: phải giữ đúng người trong video, không biến thành người khác; mặc định Claude dùng người thật từ khung gốc, chỉ gửi khung có người cho ChatGPT vẽ lại hoặc làm đẹp khi mặt rõ và gần chính diện, mặt nghiêng hoặc mờ thì giữ khung thật; Claude ghép chữ theo tiêu chuẩn đóng gói (dòng "Vẽ cảnh nền, biểu tượng hoặc làm đẹp người cho thumbnail video ngang và ảnh bìa video dọc" ở bảng trên; David xác nhận hai lần ngày 03/12/2026). (David xác nhận hai lần ngày 02/12/2026 cho việc giao ChatGPT tạo ảnh: "Đồng ý đổi", "ok xác nhận"; và cho cách hai lớp: "Đồng ý đổi", "Ok".)

Các bước:

1. **Tìm bản cũ cùng sự kiện hoặc cùng loại trước khi viết yêu cầu:** tìm trong thư mục dự án, bộ não công ty `~/Documents/brain-veltrix/projects/`, `~/Documents`, `~/Downloads` và Drive (tên tệp có `invitation`, `banner`, `backdrop`, `poster`, `cover`, `thiep`). Có bản cũ thì giữ đúng phong cách đó (màu, bố cục, kiểu chữ, logo) và đính kèm bản cũ vào yêu cầu; nhiều phong cách khác nhau thì hỏi David một câu chọn phong cách. Bản cũ tìm thấy thì chép vào thư mục `sources/` của dự án để lần sau không phải tìm lại.
2. **Viết yêu cầu theo [chuẩn thiết kế ảnh bằng AI](../../skills/image-design-standard.md):** trước khi viết, học hình mẫu cùng loại ở bản đồ hình mẫu (thiếu thì áp dụng quy trình nghiên cứu hình mẫu, mã A8); quyết định một điểm nhấn chính, yếu tố phụ, hoạ tiết nền, ba cấp chữ, màu 60-30-10; viết yêu cầu theo khung có nhãn trong chuẩn đó. Ảnh có chữ: Claude định bố cục chữ trước (vùng nào chữ gì, cỡ nào), yêu cầu ChatGPT vẽ ảnh **không có chữ, không logo**, chừa đúng các vùng trống đó với nền tối trơn đủ tương phản cho chữ. Nội dung chữ (Claude ghép ở bước 5) lấy **đủ** từ bản nội dung đã chốt của dự án (thường là `README.md` của dự án hoặc bản mẫu khách gửi); đổi khung hay đổi phong cách thì đổi cách trình bày, không tự bỏ mục, không đổi tiêu đề theo ảnh cũ (khách yêu cầu 02/12/2026: thiệp phải đủ nội dung chi tiết như bản mẫu, thẩm mỹ thì tự sáng tạo).
3. **Lấy ảnh về (im lặng, không hiện gì trên màn hình David):** trên trang ChatGPT trong trình duyệt tách biệt, chạy JavaScript vẽ ảnh vừa tạo lên canvas và trả về dữ liệu ảnh có dấu `IMAGEDATA` (đoạn mã mẫu nằm đầu tệp `automation/image-tools/save-browser-image.py`); kết quả dài được công cụ ghi ra tệp, rồi lưu ảnh PNG bằng `python3 -I automation/image-tools/save-browser-image.py <tệp kết quả> <thư mục lưu>`. Không dùng thẻ tải xuống trên trang (mở hộp thoại lưu tệp trên màn hình David), không dùng bộ nhớ tạm, token hay cookie; tải thẳng địa chỉ ảnh bằng `curl` không được vì địa chỉ đòi đăng nhập. Ảnh lưu vào thư mục dự án (ảnh có số điện thoại hay dữ liệu riêng thì thư mục đó phải bị `.gitignore` chặn). Claude in Chrome chặn kết quả có dữ liệu ảnh (báo "BLOCKED: Cookie/query string data", thử 04/12/2026), nên bước lấy ảnh chỉ chạy được trong trình duyệt tách biệt có sẵn trong ứng dụng Claude; phiên không có trình duyệt đó thì xoá cuộc trò chuyện và ghi "cần ảnh", không tìm đường vòng.
4. **Soát ảnh nền:** thử nheo mắt xem còn đúng một điểm nhấn chính không; soát bảng dấu hiệu lộ AI ở chuẩn thiết kế ảnh mục "Bớt vẻ AI" (da, ánh sáng, viền sáng, tay, logo); ảnh nền có chữ hay ký tự lạ, hoặc vùng trống bị hoạ tiết lấn vào, thì yêu cầu ChatGPT vẽ lại đúng chỗ đó. Mỗi lần sửa, ChatGPT vẽ lại toàn bộ ảnh, nên phải soát lại cả ảnh. Vệt nhỏ (ký tự lạ, nét thừa) mà ChatGPT sửa lại làm sai thêm thì Claude giữ bản ít lỗi nhất và tô lại bằng màu nền cùng cột bằng Python; phóng to kiểm không lộ vết; lưu tệp lệnh chỉnh trong thư mục dự án (ví dụ `retouch-text-errors.py` của thiệp ngang hội thảo Veltrix 06/12/2026) và báo David.
5. **Ghép chữ và hoàn thiện:** chép mẫu `automation/image-tools/text-overlay/` vào thư mục dự án, đặt ảnh nền là `background.png`, viết chữ vào `overlay.html` theo đúng bố cục đã định (chữ đủ nội dung đã chốt, ba cấp chữ, font có hỗ trợ tiếng Việt), chèn logo gốc và mã QR, xuất bằng `bash render-overlay.sh <thư mục dự án>`; soát từng chữ, từng con số ở độ phóng to 100%, thử nheo mắt lần nữa, kiểm mã QR quét ra đúng nội dung rồi gửi David. Sửa chữ về sau chỉ sửa `overlay.html` rồi xuất lại.
6. **Ảnh bìa trang cá nhân Facebook và Zalo** (một bộ, cùng nội dung): chữ lấy từ bài giới thiệu bản thân bốn phần ở `knowledge-base/career-strategy.md` (nỗi đau, chức danh, ba bước làm việc, khách nhận về) và giá trị nhận diện ở `skills/brand-guide/brand-tokens.json`; chức danh là chữ lớn nhất, in hoa Barlow Condensed; câu nói về việc David làm ghi "David Cường" thay cho "tôi" (luật tự gọi David Cường trong `skills/video-production/brand-profiles/david-brand-voice.md`), không chữ AI. Khung Zalo chỉ đủ chỗ cho chức danh, ba bước và dòng nhận về ở chữ ít nhất 16 điểm ảnh trên khung 640 (chữ nhỏ hơn thì trên điện thoại chỉ còn khoảng 8 điểm ảnh); dòng nỗi đau chỉ đặt trên Facebook. Mẫu ba hướng ở `automation/image-tools/facebook-cover/introduction-directions/` (mỗi hướng một tệp Facebook, một tệp Zalo; ảnh nền `background.png` đặt cạnh tệp). Dựng bằng `bash automation/image-tools/facebook-cover/render-cover.sh <thư mục> <mẫu> [zalo]`; kiểm bằng `python3 preview-cover.py <thư mục>` (đo từ ảnh chụp trang cá nhân Facebook trên iPhone ngày 05/12/2026: điện thoại chỉ thấy cột x 351–1288, phía trên y 235 bị thanh trạng thái và các nút che, giữa có ảnh đại diện tròn tâm khoảng (820, 500) bán kính khoảng 214 và bong bóng "Bạn đang nghĩ gì?", phía dưới y 565 bị thẻ trắng che; nên chữ điện thoại thấy chỉ đặt ở hai vùng hai bên ảnh đại diện, x 370–594 và 1046–1270, y 240–550, chữ ít nhất 17 điểm ảnh; bố cục dùng ba phần đối xứng quanh tâm x 820: cột chữ trái căn phải về phía giữa, cảnh nền đặt đúng giữa (trên điện thoại ảnh đại diện thay chỗ này), cột chữ phải căn trái, dải trên y 240 chỉ để nền, hai dải ngoài cùng x 30–335 và 1305–1610 để trống cho thoáng (David 05/12/2026 chê bản nhồi câu nỗi đau và ba bước vào hai dải ngoài là lộn xộn, không logic); mỗi bản đọc theo một mạch trái → giữa → phải (ai → David → khách nhận gì, hoặc vấn đề → David → người giải); bản chỉ tính máy tính (David 05/12/2026 cho làm thêm) dùng trọn khung để đủ chức danh, câu vấn đề, ba bước, kết quả, đối tác, chỉ tránh nút chỉnh sửa ảnh bìa; vì máy tính hiện ảnh bìa thu nhỏ khoảng một nửa, chức danh ít nhất 70 điểm ảnh, chữ phụ ít nhất 21 điểm ảnh và dùng hết chiều cao khung (David 05/12/2026 chê chữ nhỏ, thừa khoảng trống); mẫu bản an toàn điện thoại là direction-4 tới direction-6, mẫu bản chỉ tính máy tính là direction-7 tới direction-12 (direction-10 tới direction-12 là ba bản mặt trống đồng Ngọc Lũ thật và cờ Việt Nam bay: đối xứng nền tối, nền ngà chữ thường (David chọn 05/12/2026, bản Zalo cùng hướng là `direction-11-zalo.html`), nền đỏ nâu cờ lớn không cán (David 05/12/2026: cờ có cán trông lơ lửng, lưu làm tham khảo); đặt cạnh mẫu các tệp `drum-bronze.svg` hoặc `drum-dark-bronze.svg`, `flag.png` và logo Veltrix); hoạ tiết chỉ đặt ở vùng riêng không có chữ; mặt trống lấy đúng bản vẽ vector mặt trống Ngọc Lũ, không tự vẽ phỏng và không vẽ thêm vành (David 05/12/2026: "đã sử dụng hoạ tiết thì phải lấy chính xác hoạ tiết trống đồng"), sinh mặt trống đổi màu đồng và cờ bay bằng `automation/image-tools/facebook-cover/drum-and-flag.py`; bản vẽ có giấy phép CC BY-SA 3.0 nên khi đăng ảnh bìa có mặt trống phải ghi nguồn "Hoạ tiết mặt trống Ngọc Lũ: Ebaychatter0, Wikimedia Commons, CC BY-SA 3.0" trong mô tả ảnh, đo bản chỉ có chữ để chắc 0 điểm chữ trong vùng hoạ tiết; chức danh chữ hoa có dấu chồng dùng khoảng dòng ít nhất 1.2 để dấu không chạm dòng trên (David 05/12/2026 chê hoạ tiết vướng logo và chữ dính nhau); trang cá nhân chỉ có hai kiểu hiển thị: máy tính hiện gần trọn khung và ảnh đại diện không đè lên ảnh bìa, chỉ tránh nút "Chỉnh sửa ảnh bìa" ở góc phải dưới; điện thoại có ảnh đại diện đè ở giữa) và `python3 preview-zalo-cover.py <thư mục>` (chữ trong x 40–600, y 170–585, 0 điểm chữ trong vòng ảnh đại diện Zalo tâm khoảng (320, 540), bán kính khoảng 116; đo từ ảnh chụp Zalo trên iPhone ngày 04/12/2026: điện thoại thấy cả bề ngang, chỉ dải y 110–590; bố cục Zalo đã kiểm: chức danh, ba bước, kết quả căn giữa phía trên vòng ảnh đại diện, khối đối tác bên phải vòng ảnh đại diện); hai công cụ đo trên bản chỉ có chữ nên đúng cả nền sáng lẫn nền tối. Chỉ đặt logo của đối tác đã đồng ý hợp tác. Xem bản Zalo thu về rộng 390 điểm ảnh để chắc đọc được trên điện thoại, rồi nhờ Codex soát.

### Bảng vai trò của từng công cụ

| Công cụ | Gọi khi | Cách gọi |
|---|---|---|
| Claude Code | Việc nhiều bước, cần đọc bộ não, phối hợp đầu ra, nghiệm thu | Đầu mối mặc định: nhận việc, giao phần cần hỗ trợ, kiểm, tổng hợp |
| Bot Thư ký (Telegram) | Giao tiếp từ xa với David: nhận tin, ghi sổ của thư ký, nhắc, tra cứu, báo cáo, soạn nháp | Chạy trong thư mục sổ nhớ theo `automation/notebook-bot/bot-rules.md`. Chỉ giữ vai trò thư ký: mọi việc thực thi và mọi thay đổi khác làm trên Claude Code; việc bên Claude Code thì thư ký chỉ báo như báo cáo (David 05/12/2026) |
| Codex | Soát kỹ thuật độc lập; sau này sửa mã, chạy kiểm thử | `bash automation/ai-team/codex-review.sh` (chỉ đọc). Giao quyền ghi chỉ khi David duyệt riêng |
| Gemini CLI (Terminal) | Nghiên cứu bên ngoài có tìm Google, khảo sát phương án, đọc tệp dài trong một thư mục | `bash automation/ai-team/gemini-research.sh` (chỉ đọc, `--approval-mode plan`); kết quả về thì Claude kiểm nguồn trước khi dùng. Từ 30/11/2026 Google không cho tài khoản cá nhân dùng Gemini CLI (mã thoát 8): chỉ chạy được khi David tự đặt khoá API của Google AI Studio vào biến `GEMINI_API_KEY`; không có khoá thì giao nghiên cứu cho Gemini trên Chrome |
| ChatGPT (trình duyệt tách biệt) | Tạo ảnh, thử phương án trình bày, đọc thử như người dùng | Claude mở trang ChatGPT trong trình duyệt tách biệt của AI (Claude dùng trình duyệt có sẵn trong ứng dụng Claude), mở cuộc trò chuyện mới, dán yêu cầu đủ ngữ cảnh, tải tệp lên khi cần, chờ kết quả, đọc chữ hoặc lấy địa chỉ ảnh trên trang rồi tải ảnh về tệp. Trình duyệt đó tách biệt với máy David đang dùng: Claude không điều khiển ứng dụng ChatGPT trên Mac, không chiếm màn hình, chuột, bàn phím hay Chrome của David, vì David vẫn làm việc của mình trên máy cùng lúc. Ngoại lệ: việc cần tải tệp lên ChatGPT (khung hình, ảnh mẫu) thì Claude dùng Claude in Chrome, vì trình duyệt có sẵn trong ứng dụng Claude không có lệnh tải tệp lên; Claude làm trong một thẻ riêng, không chiếm màn hình, chuột, bàn phím, không đụng thẻ khác của David, xong việc thì đóng thẻ (David xác nhận hai lần ngày 03/12/2026: "Dùng Chrome của David", "Xác nhận, ghi câu này"). Trang ChatGPT chưa đăng nhập hoặc không dùng được thì Claude dừng phần việc đó, báo David nguyên nhân (lần đầu David tự đăng nhập ChatGPT trong trình duyệt đó); Claude không làm thay bằng bản tạm, ảnh nền tạm hay công cụ khác (David xác nhận hai lần ngày 02/12/2026: "chọn phương án nào tốt nhất mà không ảnh hưởng đến tôi", "Xác nhận, ghi câu này") |
| Gemini (Chrome) | Việc cần giao diện web: Deep Research, tạo ảnh, Gem đã lưu | Như ChatGPT, ở gemini.google.com |
| NotebookLM (Chrome) | Đối chiếu sách, tài liệu, biên bản, truy lại đoạn gốc | Claude in Chrome mở notebooklm.google.com (chuyển sang notebook.google.com), mở đúng sổ nguồn của việc; yêu cầu trả nhận định kèm đoạn dẫn và vị trí. Không có dòng lệnh chính chủ nên không dùng công cụ ngoài để gọi |
| Drive, Google Docs | Lấy và lưu tệp của việc | Kết nối Drive sẵn có của Claude; không có thì Chrome |

Việc đơn giản chỉ cần một công cụ: Claude tự làm, không giao cho có.

### Cách phối hợp đã ra kết quả tốt

Mỗi dòng là một cách phối hợp có phiếu chấm đạt; lần sau gặp loại việc giống vậy thì Claude dùng lại.

| Loại việc | Cách phối hợp | Phiếu việc chứng minh |
|---|---|---|
| Soát lời văn tự đủ nghĩa và cách hiểu chung của các AI | Claude chấm trước 20 câu ngẫu nhiên và trả lời câu hỏi khái niệm · Gemini trên Chrome và Codex chấm cùng câu theo người đọc chuẩn, Codex đọc thêm diff tìm chỗ bộ kiểm cho lọt · Claude so từng câu, viết lại mọi câu ít nhất một bên báo thiếu | phiếu `full-wording-standalone-audit` (01/12/2026), sổ `projects/ai-team/trial-log.md` |
| Tổng hợp nỗi đau khách hàng từ nhiều nguồn | Gemini tìm số liệu thị trường kèm nguồn · ChatGPT đóng vai khách hàng để nói nỗi đau · Claude tổng hợp, đối chiếu tài liệu sản phẩm · Codex soát bản tổng hợp, chỉ ra nhận định thiếu căn cứ | `veltrix-customer-pain-points` (30/11/2026) |
| Sửa luật và bộ kiểm của bộ não | Claude sửa và viết bài kiểm · Codex soát chỉ đọc, tìm trường hợp bộ kiểm cho lọt | `output-evaluation-three-categories` (30/11/2026) · nhìn lại tuần 04/12/2026 (Codex soát bảy lượt, tìm ra lỗi tin không kèm tên tệp làm script tải tệp lớn thoát sớm) |
| Soát bảo mật trang web trước khi mở ra Internet | Claude viết mã và tự thử bằng curl, socket thô · Codex soát chỉ đọc theo bốn câu (đọc tệp và chiếm tài nguyên, chèn mã vào trang, dữ liệu nhập bị ghi lại, tiêu đề bảo mật); mỗi lượt Claude đối chiếu từng phát hiện với mã rồi sửa; yêu cầu tách rủi ro chỉ xử lý ở Cloudflare và gợi ý không có đường khai thác ra khỏi kết luận để vòng soát hội tụ | phiếu `~/Documents/1-career/number-field-website` (04/12/2026), sáu lượt Codex tới Đạt |
| Soát luồng nghiệp vụ của một ứng dụng web nhiều vai | Claude viết mã và bài thử qua giao diện web · Codex soát chỉ đọc: đối chiếu từng luật trong README với mã, thử lớp luật trên cơ sở dữ liệu trong bộ nhớ · một tác tử Claude độc lập tấn công thật qua web bằng cơ sở dữ liệu tạm · tệp yêu cầu soát có định nghĩa lỗi nghiêm trọng và mục "Điểm đã biết" ghi quy ước đã chốt · lặp tới khi cả hai trả "Đạt" trên bản sau lần sửa cuối | `~/Documents/1-career/four-steps-work/organization-chart` (06/12/2026: Codex đạt ở lượt 18, bắt được các ca hai thẻ cùng sửa, trùng dấu phiên bản, chuyển việc khi người nghỉ mà bài thử tự viết bỏ sót) |

## Các bước

1. **Chọn công cụ theo phần khó nhất của việc** (mục "Phân vai tự động"), ghi vào bước Phân vai của phiếu. Claude đủ năng lực thì tự làm.
2. **Giao một phần việc rõ:** mục tiêu, dữ liệu được dùng, phạm vi thao tác, đầu ra cần trả, tiêu chí đạt. Với Codex: chép [mẫu yêu cầu soát](review-request-template.md) vào thư mục phiếu việc, điền, rồi chạy:
   `bash automation/ai-team/codex-review.sh <thư mục cần soát> <tệp yêu cầu> <thư mục kết quả>`
   Script tự tìm Codex (đường dẫn lệnh, hoặc đi kèm app ChatGPT trên macOS), dùng phiên đăng nhập sẵn có, chạy `codex exec --sandbox read-only`, ghi thời gian, token và trạng thái vào `codex-runs.tsv`.
3. **Kiểm lại trước khi báo David:** Claude mở đúng `tệp:dòng` của từng phát hiện, giữ phát hiện có bằng chứng, bỏ phát hiện sai và ghi lý do. Kết quả là bằng chứng cho bước liên quan trên phiếu việc.
   Với Gemini CLI: chép cùng mẫu, đổi phần đầu ra thành nhận định kèm đường dẫn nguồn, rồi chạy:
   `bash automation/ai-team/gemini-research.sh <thư mục làm việc> <tệp yêu cầu> <thư mục kết quả>`
   Script dùng phiên đăng nhập Google đã lưu, chạy `gemini --approval-mode plan -o json`, ghi `gemini-answer.md` và dòng vào `gemini-runs.tsv`.
   Với ChatGPT trong trình duyệt tách biệt: mỗi lượt một cuộc trò chuyện mới, chỉ gõ yêu cầu và đọc kết quả, không đổi cài đặt tài khoản, không xoá cuộc trò chuyện có sẵn. Với Gemini, NotebookLM trên web: mỗi lượt một thẻ Chrome riêng, chỉ gõ yêu cầu và đọc kết quả; với Gemini bật "Cuộc trò chuyện tạm thời" để lượt thử không vào lịch sử; không đổi cài đặt tài khoản, không xoá cuộc trò chuyện hay sổ nguồn có sẵn, đóng thẻ khi xong.
4. **Trạng thái gián đoạn** (mã thoát của hai script): không tìm thấy công cụ (3) · chưa đăng nhập (4, David tự đăng nhập) · hết hạn mức (5) · quá giờ (6, chia nhỏ yêu cầu) · lỗi khác (7, đọc `codex-log.txt` hoặc `gemini-log.txt`) · Google không cho tài khoản dùng Gemini CLI (8, chỉ `gemini-research.sh`; chuyển sang Gemini trên Chrome). Mọi trạng thái gián đoạn: Claude tự làm tiếp phần đó rồi báo David trong kết quả (mục "Phân vai tự động" ý 4). Phần đã làm giữ nguyên.
5. **Ghi số đo** vào [nhật ký thử đội AI](../../projects/ai-team/trial-log.md) khi thử cách vận hành mới: phát hiện có bằng chứng, thời gian, số lần David can thiệp, token hoặc hạn mức hiển thị.

## Đổi tài khoản Claude

Nguồn duy nhất của các bước: [setup-guide.md](../../setup-guide.md), mục đổi tài khoản. Sau khi đăng nhập tài khoản mới, chạy `bash automation/check-accounts.sh` (đã gồm dòng kiểm Codex). Codex, ChatGPT, Gemini, NotebookLM dùng tài khoản riêng của OpenAI và Google, không bị ảnh hưởng khi đổi tài khoản Claude.

## Điểm duyệt

- Điểm chặn gửi tin, tài khoản và xoá: đăng nhập, đổi gói, bật quyền tài khoản cho bất kỳ AI nào thì David tự làm; đề xuất phát sinh phí thì David chốt.
- Giao Codex quyền ghi tệp (`--sandbox workspace-write`) lần đầu: David duyệt riêng.
- Không có điểm duyệt kế hoạch bốn phần cho lượt soát chỉ đọc.

## Tiêu chí nghiệm thu

- Bước Phân vai của phiếu việc đạt bộ kiểm `check-role-assignment.py`.
- Script của công cụ đã giao trả trạng thái "đạt" (`codex-answer.md` hoặc `gemini-answer.md`), hoặc lượt trên Chrome có kết quả chép về thư mục phiếu việc.
- Claude đã kiểm từng phát hiện và ghi giữ hay bỏ kèm lý do.
- Lượt soát mới nhất trên bản sẽ giao trả "Đạt" (không còn lỗi nghiêm trọng); còn phát hiện thì Claude sửa rồi giao lượt soát tiếp, không đưa David quyết có soát thêm hay không.
- Lượt thử cách vận hành mới có một dòng trong `projects/ai-team/trial-log.md`.

## Kiểm gì

- `bash -n` đạt với `codex-review.sh` và `gemini-research.sh`; `check-ai-independence.py` đạt.
- Không phát hiện nào được báo David khi Claude chưa mở đúng vị trí để xác nhận.

## Lỗi hay gặp

- Gemini CLI báo "This client is no longer supported for Gemini Code Assist for individuals" dù đã đăng nhập Google: Google đã ngừng cho tài khoản cá nhân (kể cả gói Google AI Plus) dùng Gemini CLI và chuyển sang bộ Antigravity. Script trả mã 8. Cách đi tiếp: giao nghiên cứu cho Gemini trên Chrome qua Claude in Chrome (đã chạy được), hoặc David tự tạo khoá API ở Google AI Studio và tự đặt biến `GEMINI_API_KEY` (AI không chạm khoá).

- Lệnh `codex` không có trong đường dẫn lệnh khi Codex chỉ cài qua app ChatGPT: script tự tìm trong app; muốn chỉ định thì đặt biến `CODEX_BIN`.
- Đăng nhập Gemini CLI trong bảng Terminal của app Claude báo "Authentication consent could not be obtained" và phiên không được lưu: chạy `GEMINI_FORCE_FILE_STORAGE=true NO_BROWSER=true gemini` (phiên lưu ở tệp trong `~/.gemini` thay cho Keychain, vì lượt chạy nền không đọc lại được Keychain; lối tắt `~/.local/bin/gemini` và `gemini-research.sh` cùng đặt biến này), David mở đường dẫn Google in ra, cho phép, chép mã về dán vào Terminal. Đăng nhập đã lưu khi `~/.gemini/google_accounts.json` có tài khoản ở khoá `active`; script dừng ngay (mã 4) nếu Gemini còn hỏi mở trang đăng nhập.
- Gemini dòng lệnh (Gemini CLI) chưa chọn cách đăng nhập thì báo "Please set an Auth method"; Claude đặt trong tệp `~/.gemini/settings.json` đặt `security.auth.selectedType` là `oauth-personal`, rồi David chạy `gemini` một lần để đăng nhập Google. Lệnh `gemini` nằm trong thư mục Node của nvm nên Terminal không nạp nvm báo "command not found": tạo lối tắt `~/.local/bin/gemini` là một tệp bash gọi thẳng `node` và `gemini.js` trong thư mục nvm mới nhất (lối tắt liên kết thường không đủ vì tệp gốc cần `node` trong đường dẫn lệnh).
- Codex hết hạn mức giữa vòng soát: Claude giao một tác tử phụ mới (không mang kết luận của phiên chính) soát cùng tệp yêu cầu, bắt buộc tự mở ảnh và tự đo lại; sau mỗi lần sửa, dù chỉ lỗi nhỏ, giao lại tác tử đó soát đúng chỗ sửa tới khi trả "Đạt" (làm tốt ở việc làm mới bộ nhận diện 06/12/2026).
- Nhật ký Codex chứa nội dung tệp đã đọc, nên chữ "rate limit" trong tệp không được coi là hết hạn mức khi lượt chạy đã đạt.
