---
description: "Cấu trúc tệp nội dung JSON của bộ slide giảng quy trình: mỗi slide một câu khẳng định làm tiêu đề và một sơ đồ; danh sách các loại sơ đồ và trường cần điền."
---

# Tệp nội dung của bộ slide giảng quy trình

Mỗi gói năng lực có một tệp `content/<tên gói>.json`. Dựng và kiểm bằng `bash ../render-slide-deck.sh <tên gói>` (chạy trong thư mục `slide-deck`).

## Trường của cả bộ

| Trường | Ý nghĩa |
|---|---|
| `name` | tên gói, cũng là tên thư mục kết quả |
| `title` | tiêu đề trang trình duyệt |
| `short_name` | tên ngắn ở chân slide |
| `steps` | tên ngắn các bước của quy trình chung, hiện thành thanh tiến độ trên slide bước |
| `cover_icons` | biểu tượng ở bìa: biểu tượng đầu nằm giữa, các biểu tượng sau xếp vòng quanh |
| `slides` | danh sách slide |

## Trường của một slide

- `kind`: bỏ trống là slide sơ đồ; `cover` là bìa nền tối (có `subtitle`).
- `kicker`: dòng nhỏ phía trên (phần nào của quy trình).
- `title`: **một câu khẳng định trọn ý**, đọc riêng vẫn hiểu; nhiều nhất hai dòng.
- `step`: số thứ tự bước trong `steps` thì hiện thanh tiến độ.
- `visual`: sơ đồ, có trường `type` (bảng dưới).
- `caption`: nhiều nhất một dòng chú thích; dùng `**chữ**` để tô màu.
- `notes`: ghi chú người nói (phím N), phần giải thích chi tiết để người quay video nói thành lời.

## Các loại sơ đồ

| `type` | Dùng khi | Trường |
|---|---|---|
| `flow` | toàn bộ các bước | `steps` (mỗi bước `name`, `hint`, `icon`), `hot` (số bước tô cam) |
| `io` | một bước có đầu vào và đầu ra | `inputs`, `hub` (`name`, `hint`, `icon`), `outputs`, `in_title`, `out_title` |
| `files` | bộ tệp hoặc bộ mẫu | `items` (`name`, `note`, `icon`, `badge`, `tone`), `columns` |
| `chat` | hội thoại, câu lệnh và trả lời | `messages` (`side`: left, right, note; `who`; `text`), `side` (thẻ bên cạnh) |
| `groups` | hai tới bốn nhóm, không gian, vai | `groups` (`name`, `icon`, `items` có `tone`: hot, off), `arrows` |
| `cycle` | vòng lặp giữ mới | `nodes`, `center` |
| `checks` | danh sách kiểm | `items` (`text`, `state`: ok, no, pending; `tail`) |
| `compare` | trước và sau | `left`, `right` (`title`, `items`) |
| `pairs` | lỗi hay gặp và cách sửa | `items` (`wrong`, `right`) |
| `bars` | điểm chấm so với mức đạt | `items` (`label`, `value`, `max`, `goal`, `show`) |
| `categories` | ba phạm trù Tài chính, Thị trường, Con người | `items` (`category`: finance, market, people; `question`, `adds`, `proof`) |
| `metric` | lời hứa đo được | `value`, `share`, `label`, `items` |
| `action` | việc làm ngay hôm nay | `minutes`, `steps`, `result` |
| `funnel` | các tầng thu hẹp | `levels` (`name`, `hint`) |
| `ladder` | các bậc đi lên | `steps` (`name`, `hint`, `icon`) |

Tên biểu tượng dùng được: xem `ICON_PATHS` trong `../build-slide-deck.py`.
