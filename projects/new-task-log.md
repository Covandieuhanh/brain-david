---
description: "Sổ việc phát sinh: mỗi loại việc chưa có quy trình một dòng (lần làm, ngày, phiếu chấm, nơi ghi nháp cách làm); cùng loại việc tới lần thứ hai mà phiếu chấm đạt thì AI tự viết thành quy trình và thêm vào cây quy trình."
---

# Sổ việc phát sinh

Luật nằm ở [cây quy trình](../process-tree.md) mục 2: việc chưa có quy trình thì lần làm đầu tiên AI ghi nháp cách làm vào sổ này. Cùng loại việc làm tới lần thứ hai mà phiếu chấm đạt (`knowledge-base/business-model.md` mục 5b "Phiếu chấm ba phạm trù cho mọi đầu ra giao David"), AI tự viết cách làm thành quy trình, thêm vào cây quy trình, chuyển dòng xuống mục "Đã thành quy trình" và báo David trong kết quả.

Cách ghi một dòng:
- **Loại việc:** tên chung của việc, đủ để nhận ra lần sau là cùng loại (ví dụ "tổng hợp nỗi đau khách hàng từ nhiều nguồn").
- **Lần:** số lần đã làm loại việc này.
- **Ngày:** ngày của từng lần.
- **Phiếu chấm:** Đạt hoặc Chưa đạt ở lần mới nhất, kèm thư mục phiếu việc.
- **Nháp cách làm:** các bước đã làm, công cụ và AI đã dùng; hoặc đường dẫn tới tệp nháp trong repo.

Không ghi dữ liệu khách hàng, số điện thoại hay lời nhắn thô: sổ này nằm trong repo công khai.

## Đang theo dõi

| Loại việc | Lần | Ngày | Phiếu chấm | Nháp cách làm |
|---|---|---|---|---|
| Tổng hợp nỗi đau khách hàng từ nhiều nguồn và nhiều AI | 1 | 30/11/2026 | Đạt, phiếu `veltrix-customer-pain-points` | Gemini nghiên cứu số liệu, ChatGPT đóng vai khách hàng, Codex soát bản tổng hợp, Claude tổng hợp và đối chiếu catalog; kết quả ghi ở bộ não Veltrix |
| Viết bản đặc tả góp ý cho đối tác sửa một ứng dụng theo quy trình bốn bước (đủ chi tiết để AI bên đối tác viết mã nguyên văn) | 1 | 30/11/2026 | Đạt, phiếu `brain-veltrix/projects/work-app-review` | Claude đi hết màn hình bằng trình duyệt đã đăng nhập, chốt quy ước với David, viết đặc tả 14 mục (dữ liệu, trạng thái, quy tắc duyệt có mã giả, hai quy trình theo vai, màn hình, bảng ảnh hưởng, kịch bản kiểm thử), Codex soát chỉ đọc nhiều lượt tới khi hết phát hiện, xuất PDF bằng Chrome chạy ngầm; cách làm chi tiết ở README dự án trong bộ não Veltrix |
| Phối lại toàn bộ kho hiệu ứng video theo một bộ nhận diện của hình mẫu và xoá bộ nhận diện, hiệu ứng thừa | 1 | 30/11/2026 | Chờ David duyệt ảnh thử, phiếu `sang-huynh-identity` | Đo màu và font từ video top của hình mẫu bằng ffmpeg; gom bảng màu về `asset-library/design-tokens.js`; thay mã màu cứng trong mọi component bằng token; xoá bảng màu, font và mã hiệu ứng thừa (`git rm`); sửa `check-effects-have-models.py` và `archived-effects.json`; tác tử phụ viết lại các tệp luật; chụp ảnh thử dọc và ngang bằng `capture-sample-images.sh` rồi tự soi mặt và độ đọc |
| Chuyển một dự án video dựng trước đợt đổi tên trong mã sang tên tiếng Anh mới của mẫu dựng để cổng giao và phiếu việc chạy được | 1 | 01/12/2026 | Đạt khi phiếu việc dự án đạt, phiếu `hdbank-global-capital-summit-2026/2026-11-30-big-groups-ai/2-full-version` | Sao lưu tệp kế hoạch, tệp mặt người và ảnh thử cũ trong `checks/`; dò tên cũ sang tên mới bằng worktree của phiên bản bộ não trước đợt đổi tên; lấy `scenes.js` của mẫu hiện hành rồi chỉ thay khối cảnh; đổi khoá theo bảng đổi tên (`layout`, `drawing`, `variant`, `lines`, `nameTag`, `quote`, `highlights`, `route`, loại màn chốt `callToAction`); sinh lại tệp mặt người bằng `face-position.sh` thay vì đổi tay; màn chốt là cảnh cố định nên không ghi trong bản đồ ý `motion-plan.json`; chép lại ảnh so sánh phương án vào `checks/motion/alternatives`; đánh dấu lại phiếu từ bước kế hoạch cảnh |
| Làm ảnh bìa trang cá nhân Facebook (xem đúng trên máy tính và điện thoại) | 4 | 02/12/2026 | Lần bốn chỉ đổi chữ thành "tái cấu trúc mô hình kinh doanh cá nhân"; David nhận xét bản ba "ảnh khá đẹp rồi"; phiếu `~/Documents/1-career/facebook-cover-executive-advisor/version-4`, David chọn ảnh nền bàn cố vấn; chờ David đăng thật rồi viết thành quy trình | ChatGPT trên Chrome (trò chuyện thường, vì trò chuyện tạm thời không tạo ảnh) tạo ảnh nền không có người, tông sang trọng hợp nghề (nửa phải tối trống, không chữ); Claude đặt chữ bằng `automation/image-tools/facebook-cover/cover-template.html` rồi xuất bằng `render-cover.sh` (Chrome chạy ẩn, 1640×624 và bản gấp đôi); vùng an toàn: mặt và chữ trong x 280–1360, mặt trên y 380, chữ bên phải vì ảnh đại diện đè góc dưới trái; mô phỏng máy tính và điện thoại bằng `preview-cover.py`; Codex soát chỉ đọc. Bài học: không tự dựng ảnh từ ảnh thật tách nền độ phân giải thấp (David chê xấu), tạo ảnh là việc của ChatGPT; ảnh bìa không cần mặt và tên vì đã có ảnh đại diện và tên, chức danh là chữ lớn nhất, tông sang trọng, ảnh nền phải gợi được công việc; thử nhiều hướng nền rồi cho David chọn; chi tiết nền không chạm chữ |
| Làm ảnh bìa Zalo cá nhân (cùng bộ với ảnh bìa Facebook) | 1 | 02/12/2026 | Lần một đạt Codex soát, chờ David tải lên và chụp màn hình Zalo để kiểm vị trí cắt thật; phiếu `~/Documents/1-career/zalo-cover-executive-advisor/version-1` | Cùng cách làm ảnh bìa Facebook: ChatGPT vẽ lại ảnh nền đã chọn ở khung vuông (tải ảnh nền cũ lên, yêu cầu cột giữa tối trống, đồ vật ở hai mép nửa dưới); Claude đặt chữ căn giữa bằng `automation/image-tools/facebook-cover/zalo-cover-template.html`, dựng bằng `render-cover.sh <thư mục> "" zalo` (ra PNG 640x700, 1280x1400 và JPG dưới 1 MB), đo khung chữ và mô phỏng bằng `python3 preview-zalo-cover.py <thư mục>` (chữ trong dải giữa y 180–450, ảnh đại diện giữa mép dưới); Codex soát. Kích thước Zalo chỉ theo các trang hướng dẫn, chưa có nguồn chính thức. |
| Sửa bot Telegram Thư ký nhận tệp trên 20 MB (giới hạn tải của Bot API) và chép lời bản ghi dài | 1 | 02/12/2026 | Đạt, phiếu `telegram-large-file`; còn chờ David nhắn thử một tin để kiểm bot nhận tin thường sau lần tải | Tải qua giao thức gốc MTProto bằng Telethon đăng nhập bằng token bot (`receive_updates=False` để không giành tin của bot), môi trường Python riêng `~/.local/share/notebook-bot-environment`; mã ứng dụng do David tự nhập bằng `automation/notebook-bot/set-telegram-application.sh`, AI không chạm; đường lùi tìm tệp trên Mac (Spotlight, 7 ngày); chép lời từng đoạn 30 giây bằng `transcribe-by-chunks.py` và chỉ báo đạt khi ít nhất 70% số phút có lời, vì chép cả tệp dài một lần thì whisper bịa câu; luật cho bot ở `automation/notebook-bot/bot-rules.md` bước "Tin thoại" |

## Đã thành quy trình

| Loại việc | Quy trình mới | Ngày |
|---|---|---|
| Làm thiệp mời, thư mời sự kiện dạng ảnh dọc từ bản mẫu | 1 | 02/12/2026 | Đã thành quy trình tạo ảnh (mã C3) trong cây quy trình, ngày 02/12/2026 | Bản dựng bằng HTML bị David chê không đẹp; David xác nhận hai lần: mọi việc tạo ảnh giao ChatGPT trên Chrome, Claude soát chữ và chèn mã QR. Cách làm ở `automation/ai-team/README.md`, mục "Tạo ảnh"; bài học: phải tìm bản cũ cùng sự kiện trước khi tạo |
