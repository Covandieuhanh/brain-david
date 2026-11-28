---
description: "Lá A11: hai lớp ngôn ngữ của bộ não (tên máy đọc tiếng Anh đủ chữ, văn bản người đọc tiếng Việt có dấu) và quy trình đổi tên an toàn bằng rename.py, kèm bài học đợt đổi tên 29/11/2026."
---

# Hai lớp ngôn ngữ và quy trình đổi tên (lá A11)

David duyệt ngày 29/11/2026: "đổi luôn, đã chuẩn là chuẩn giống nhau hết từ máy đến drive để đồng bộ cách làm".

## Hai lớp

| Lớp | Gồm | Ngôn ngữ |
|---|---|---|
| Máy đọc | tên file, thư mục, script, tên do script tạo ra, tên trên Drive, tên skill, mã lá, mã bước, lệnh và cờ dòng lệnh | tiếng Anh chuẩn, viết đủ chữ, chữ thường, gạch nối |
| Người đọc | luật, skill, hồ sơ, báo cáo, chú thích trong mã | tiếng Việt có dấu, đủ chữ, không viết tắt (AGENTS.md luật 1) |
| Nội dung | lời video, phụ đề, bài đăng, tên tập (`episode-<tên tập>`) | tiếng Việt, giữ nguyên |

Lý do: mọi AI (Claude, Codex, Gemini, Antigravity…) đọc tên tiếng Anh đủ chữ đúng nghĩa ngay; tên tiếng Việt không dấu bị đọc sai và bị viết tắt thêm.
Định danh và khoá dữ liệu bên trong mã cũ (ví dụ khoá JSON `buoc`, biến `tieu_de`) giữ nguyên vì dữ liệu đã lưu dùng chúng; mã mới đặt tên tiếng Anh.

## Công cụ

- `knowledge-base/rename-table.md`: một nguồn duy nhất, mỗi dòng tên cũ, tên mới, nghĩa tiếng Việt.
- `automation/rename/rename.py <bảng> <thư mục>…` xem trước; thêm `--apply` để đổi; `--names-only` chỉ đổi tên, không sửa nội dung (dữ liệu của David, Drive).
- `automation/check-two-layer-language.py` (chạy trong `sync.sh` và `post-task-review.sh`): chặn tên mới có từ tiếng Việt không dấu, câu văn không dấu và chữ viết tắt trong phần vừa đổi.
- Dòng có chữ `keep-old-name`: công cụ đổi tên và bộ kiểm bỏ qua (bí danh lệnh cũ, thư mục sổ nhớ `so-tay` của David).

## Các bước đổi tên

1. Thêm dòng vào bảng đổi tên cho mọi tên mới (tên có gạch nối thay ở mọi chỗ; tên một từ chỉ thay trong đường dẫn).
2. Chạy xem trước trên repo; sửa bảng tới khi `trùng tên: 0` và mẫu thay đổi đúng nghĩa.
3. **Trước khi `--apply`**: liệt kê mọi đường dẫn mà hook, lịch chạy, bot trên mọi máy đang gọi (`~/.claude/settings.json`, `~/.codex/hooks.json`, `~/Library/LaunchAgents/com.david.*`); tạo lối tắt tương thích ở đường dẫn cũ (thư mục `tu-dong-hoa/` hiện nay) trong **cùng một lệnh** với `--apply`. Hook trỏ vào tệp không còn thì chặn mọi công cụ của AI.
4. `--apply` trên repo. Nếu phải làm lại: sinh lại từ bản gốc trong git (commit trước khi đổi), không vá chồng.
5. Sửa phần công cụ không tự làm, rồi tìm lại bằng lệnh: tên một từ ghép bằng mã (`Path(...) / 'la'`, `os.path.join(P, "checks", "goc")`), thuộc tính của cờ argparse (`options.cau_hinh` khi cờ đã thành `--config`), so khớp chuỗi trạng thái (`startswith('het')`), mã bước và mã lá một từ.
6. Đổi dữ liệu ngoài repo cho khớp mã: `~/Movies` (tên và nội dung), Drive `deliverables`, `source-footage`, `mac-backup` (chỉ tên), sổ nhớ `~/Documents/2-ca-nhan/so-tay` (chỉ tên tệp bên trong; dừng bot trước), kho phiếu `~/.local/share/phieu-viec`. Thư mục riêng của David (`Documents/1-…`, `Documents/2-…`) và tài liệu khác trên Drive không đổi.
7. Cài lại theo tên mới: `install-brain.sh` (hook, lối tắt skill, bộ nhớ), `codex/install-codex.py`, bot (`notebook-bot/install.sh`, `install-viewer-page.sh`, plist của bot Điều hành). Xoá lối tắt cũ đã gãy trong thư mục skill của từng AI (`~/.claude/skills`, `~/.agents/skills`). Máy khác tự cài lại ở lần kéo kế tiếp (`sync.sh --keo`, hàm `tu_sua_hook`).
8. Kiểm: bài kiểm phiếu việc và nâng khung, kiểm liên kết (0 gãy, cả sổ nhớ), độc lập AI, hai lớp ngôn ngữ, cú pháp mọi script; chạy thật `create-project.sh` rồi chụp một khung bằng `preview-stills.mjs`; bot chạy lại (`launchctl list | grep com.david`).
9. Đẩy GitHub bằng `sync.sh --push`; nhắc David chọn Trust cho hook mới trong Codex (`/hooks`).

## Xong khi

- `rename.py` chạy lại trên repo báo 0 tệp đổi tên, 0 tệp đổi nội dung (đã nhất quán).
- `check-two-layer-language.py --all`, kiểm liên kết, độc lập AI, bài kiểm đều đạt; dự án mới tạo được và chụp được khung.
- Không còn hook, lịch, bot nào trỏ vào đường dẫn cũ trên máy này; lối tắt tương thích còn cho máy khác.

## Bài học đợt đổi tên 29/11/2026

- Hook `PreToolUse` trỏ vào tệp đã đổi tên làm mọi công cụ của AI bị chặn; David phải chạy lệnh tạo lối tắt. Từ nay lối tắt tạo cùng lệnh với `--apply` (bước 3).
- Công cụ đổi tên sửa cả chính bảng đổi tên và mã của nó: hai tệp này luôn bị bỏ qua khi sửa nội dung.
- Tên một từ cạnh dấu `/` có thể là câu văn ("đọc/ghi"): cụm có chữ có dấu thì không thay; link Markdown `[chữ có dấu](đường/dẫn)` vẫn thay vì dấu ngoặc ngăn cụm.
- Hook đồng bộ cuối phiên tự đẩy bản giữa chừng khi phiên dừng vì hết lượt: không hỏng, nhưng phải làm tiếp tới khi nhất quán rồi đẩy lại.
