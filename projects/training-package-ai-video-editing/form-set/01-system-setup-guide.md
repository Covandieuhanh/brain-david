---
description: "Biểu mẫu 01 cho học viên: hướng dẫn thiết lập hệ thống (cài công cụ dựng video AI trên máy)."
---

# Biểu mẫu 01 · Hướng dẫn thiết lập hệ thống (System Setup Guide) (Bài 1)

> Lệnh và tên gói đổi theo thời gian: **trainer kiểm lại trang chính thức của từng công cụ trước mỗi khoá**.

## Cần những gì, để làm gì
| Công cụ | Việc | Giá |
|---|---|---|
| **Trợ lý AI chạy lệnh**: chọn 1 (Claude Code · Codex CLI · Gemini CLI…) | đọc quy trình vận hành chuẩn (SOP), chạy các công cụ dưới, làm trọn 8 bước | theo gói AI học viên đang trả |
| **ffmpeg** | cắt, ghép, đổi khung, gắn phụ đề, chuẩn âm lượng | miễn phí |
| **Whisper** | chép lời có mốc thời gian (chạy trên máy) | miễn phí |
| **Node.js** | chạy trợ lý AI và Remotion | miễn phí |
| **Python** | các bước tự động nhỏ | miễn phí |
| **Remotion** (khi cần đồ hoạ đẹp) | dựng chữ, hình minh hoạ bằng code | miễn phí cho cá nhân, công ty tối đa 3 người; lớn hơn cần giấy phép |

## Cách 1 (khuyên dùng): để AI tự cài
1. Cài Node.js từ trang chính thức nodejs.org (bản LTS).
2. Cài trợ lý AI theo trang chính thức của nó, đăng nhập bằng tài khoản của học viên (học viên tự gõ mật khẩu, không đưa cho ai).
3. Tạo thư mục `talking-video`, mở trợ lý AI trong thư mục đó, dán:
```
Kiểm tra máy tôi đã có ffmpeg, Python, Whisper chưa. Thiếu cái nào thì cài,
GIẢI THÍCH từng lệnh trước khi chạy và hỏi tôi đồng ý. Xong thì chạy thử:
chép lời một file mẫu 10 giây và báo kết quả.
```

## Cách 2: tự cài bằng lệnh
**Mac** (mở Terminal):
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
```bash
brew install ffmpeg node python pipx
```
```bash
pipx install openai-whisper
```

**Windows** (mở PowerShell):
```powershell
winget install Gyan.FFmpeg
```
```powershell
winget install OpenJS.NodeJS.LTS
```
```powershell
winget install Python.Python.3.12
```
```powershell
pip install -U openai-whisper
```

**Trợ lý AI** (chọn 1, kiểm lại lệnh trên trang chính thức):
```bash
npm install -g @anthropic-ai/claude-code
```
```bash
npm install -g @openai/codex
```
```bash
npm install -g @google/gemini-cli
```

## Kiểm tra cài xong
```bash
ffmpeg -version
```
```bash
whisper --help
```
Nếu cài bản whisper.cpp thì lệnh kiểm tra là:
```bash
whisper-cli --help
```
Cả hai lệnh in ra chữ, không báo lỗi thì đạt. Sau đó học viên chép biểu mẫu 02 vào thư mục `talking-video` (Bài 2).

## Lỗi thường gặp
- **"command not found"**: đóng rồi mở lại Terminal / PowerShell; vẫn lỗi thì học viên nhờ trợ lý AI sửa đường dẫn.
- **Whisper chậm**: dùng mô hình nhỏ hơn (`--model small`) khi thử, `medium` khi làm thật.
- **Không tìm thấy file vừa làm, không biết đường dẫn**: kéo thả file hay thư mục vào cửa sổ Terminal / PowerShell thì đường dẫn hiện ra; hoặc nói với trợ lý AI "mở thư mục 3-export của episode-…" (Mac: `open`, Windows: `explorer`). Học viên đặt tên thư mục bằng tiếng Anh viết đủ chữ, chữ thường, gạch nối để AI và người cùng tìm ra.
- **Hết ổ đĩa**: trước khi xuất bản dài, học viên nhờ AI kiểm tra ổ trống (ít nhất gấp 3 dung lượng bản xuất); AI xoá file tạm ngay khi xong mỗi bước; mỗi tập xong chỉ giữ bản gốc + bản cuối. Mọi kết quả của cùng một video gốc nằm chung một thư mục `episode-…`; bản cuối đã lưu lên ổ đám mây (Google Drive, iCloud) và mở xem được thì xoá bản cuối trên máy cho nhẹ.
- **Trang nhạc miễn phí chặn AI tải tự động**: học viên tự tải nhạc bằng trình duyệt vào thư mục `music/`, chép kèm tên bài, tác giả, loại giấy phép vào một file chữ cùng tên; nhạc có lời dùng cho kênh kinh doanh thì chọn giấy phép CC BY và ghi tên tác giả ở mô tả.
- **AI hết hạn mức khi đang làm chưa xong**: tài khoản AI thường có hai hạn mức, một theo phiên vài giờ và một theo tuần (giờ mở lại xem trong phần mức dùng của app). Trước khi giao việc dài, học viên dặn AI ghi tiến độ vào `2-work/plan.md` sau mỗi bước; hết hạn mức thì chờ mở lại rồi nói "đọc plan.md, làm tiếp", không phải làm lại từ đầu.

## Câu hỏi thường gặp
- **"Dùng công cụ nào làm video đó?"**: không có một ứng dụng làm hết. Video do trợ lý AI chạy lệnh trên máy làm theo quy trình vận hành chuẩn (biểu mẫu 02), gọi ffmpeg, Whisper, Remotion trong bảng đầu trang. Công cụ đổi được; thứ giữ chất lượng đều là quy trình. Trainer trả lời bằng cách mở cho người hỏi xem thư mục `episode-…` và quy trình vận hành chuẩn của chính video đó.
