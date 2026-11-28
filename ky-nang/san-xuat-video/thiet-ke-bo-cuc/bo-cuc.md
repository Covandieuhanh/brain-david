---
description: "Danh mục bố cục video để chọn (không phải công thức)."
---

# Danh mục bố cục

Đây là danh mục để chọn, không phải công thức. Người dựng giữ chữ ký nhận diện (`thu-vien-tai-nguyen/nhan-dien-chung.md` mục 0). Chỉ chọn kiểu có hình mẫu và dùng đúng như mẫu; các kiểu tự chế (`illus`, `diagram`, `card`, `action`, `nhan`, `kinetic`, `NhanTram`, phần lớn `DuongMay`…) đã chuyển sang lưu trữ ở `hieu-ung-luu-tru.json`, không chọn cho video mới (David 28/11/2026). Chữ trong thẻ là nguyên văn lời người nói.
Cột "Code": **có** = viết được ngay trong `canh.js` · **chưa** = mới học ý tưởng, cần viết code khi có video cần dùng.

## Người là chính

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| Người + phụ đề | kể chuyện, cảm xúc, lời mời, câu tâm tình | cả hai | có (mặc định) |
| Điểm nhấn trên người (`nhan`): làm tối viền, chữ / biểu tượng cạnh mặt | câu then chốt, điểm chốt cảm xúc | cả hai | có (khối 07) |
| **Thẻ cạnh mặt** (`bocuc` · `the-canh`): người giữ nguyên, thẻ ở phía trống, chữ hiện dần theo lời, có thể gạch chữ | liệt kê ngắn, đổi ý ("không cần A, chỉ cần B"), nêu 2–4 điểm mà vẫn muốn thấy người | ngang tốt nhất; dọc: thẻ dưới cằm, ít dòng | có |

## Người và nội dung cùng hiện

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Người vào ô bo góc** (`bocuc` · `o-nguoi`): người co từ toàn khung vào ô, phần còn lại là nội dung (`illus`, `diagram` hoặc thẻ chữ), hết cảnh thì phóng to trở lại toàn khung | giải thích dài, nhiều bước, so sánh, khung giờ / con số cần nhìn lâu mà vẫn giữ người | ngang: ô cột phải; dọc: ô nửa trên, nội dung nửa dưới | có |
| Người nằm trong một thẻ giữa chuỗi thẻ (thẻ "Bước 2" chứa chính video quay mặt) — `ve` · `NguoiTrongThe` | người nói là một bước của quy trình đang kể | ngang | có (27/11/2026) |
| Màn hình máy tính / ảnh chụp trong khung + chú thích đánh số ở góc dưới ("① Chọn thư mục") — `ve` · `GoLenh` (thẻ lệnh gõ từng chữ) · `SoiSang` (soi một vùng) | hướng dẫn thao tác, cho xem tài liệu | ngang; dọc thì phóng vào phần chính | có (27/11/2026) |

## Nội dung là chính

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| Minh hoạ toàn màn hình (`illus`, `diagram`) | một ý cần hình rõ, người không cần hiện | cả hai | có (khối 07) |
| **Màn chương** (`bocuc` · `chuong`): số to mờ + nhãn nhỏ + tên phần | video dài chuyển sang phần mới | cả hai | có |
| Tiêu đề nhỏ trên + tiêu đề to + hàng thẻ bên dưới (thẻ hiện lần lượt, thẻ đang nói sáng lên, thẻ cũ mờ đi) — `ve` · `HangThe` | tổng quan nhiều mục, kết quả, "trong video này" | ngang | có (27/11/2026) |
| Vòng lặp / chu trình (V1 → góp ý → sửa → V2) | quy trình lặp | cả hai | gần `diagram` `vong` |

## Mục lục, nền, chữ nhấn (học theo Ali Abdaal + Joseph Video Editing, 10/11/2026 — `nguon-tham-khao/ali-joseph-2026-11-10.md`)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Mục lục tích luỹ** (`bocuc` · `muc-luc`): người vào ô, danh sách đánh số hiện dần, mục đang nói sáng, mục cũ mờ | "trong video này", nhắc lại các ý đã qua | cả hai | có |
| **Thanh tiến trình ý** (`bocuc` · `tien-trinh`): đường nối nút 1…n, chạy tới ý hiện tại, tên ý dưới nút | video theo danh sách (ý 1, 2, 3…), thay màn chương | cả hai | có |
| **Mạch hình cạnh người** (`bocuc` · `canh-nguoi`): người giữ khung, hình vẽ thẳng vào khoảng trống sát người, không thẻ nền (như bảng phấn) | giải thích dài mà vẫn muốn thấy người; nhiều cảnh vẽ tiếp một mạch; **khoảng trống cạnh người vốn đã tối** (nét phấn trắng của mẫu Ali chỉ đọc được trên nền tối; không thêm mảng tối giả, David 28/11/2026) | ngang (cần khoảng trống ít nhất 26 % bề ngang); thiếu chỗ hoặc nền sáng thì dùng `o-nguoi` | có |
| **Nền người mờ** (`phong: 'nguoi-mo'` ở cảnh toàn màn hình): nền = chính video người nói làm mờ + tối | cảnh toàn màn hình mà không muốn mất liên kết với người nói (giữa câu chuyện) | cả hai | có (FullShell, Illus, Diagram, BoCuc) |
| **Nền hạt** (`phong: 'hat'`): nền tối + hạt nhiễu như giấy ảnh | cảnh trích câu, lắng | cả hai | có |
| **Một từ nhấn kiểu khác** (`*từ*` trong chữ): font phụ có chân, nghiêng, màu cam | một từ mang nghĩa chính trong cụm; tối đa một chỗ mỗi cụm | cả hai | có (mọi chữ đi qua `ChuHien`) |
| Hàng nhãn viên thuốc có biểu tượng (Linux · Cameras · Security) bật quanh người | kể tên nhiều thứ ngắn, công cụ, kỹ năng | cả hai | chưa (gần `nhan` icon) |
| Cảnh đời thường toàn khung + người nói ở ô nhỏ góc, chữ trích dưới trái | có cảnh quay thêm minh hoạ lời kể | ngang | chưa (cần cảnh quay thêm; hợp vlog) |
| Một đường kẻ nối xuyên nhiều cảnh (đường chạy từ cảnh này sang cảnh sau) | mạch ý dài, "nét riêng" của một video | cả hai | chưa (làm bằng cảnh tự vẽ `ve` + `mach.js`) |
| Ảnh tài liệu / bài báo, tô màu dòng đang nói | minh chứng, trích nghiên cứu | ngang | chưa (gần `card` ảnh) |
| Trước / sau hai khung cạnh nhau — `ve` · `HaiThe` (hai thẻ trắng lần lượt tiết lộ) | so sánh kết quả, hai cách / hai thời kỳ | ngang | có (27/11/2026) |
| Người làm mờ phía sau, chữ / vật nổi giữa khung (không cắt sang nền tối) | câu chốt giữa đoạn nói | cả hai | = `phong: 'nguoi-mo'` cho cảnh toàn màn hình |

## Hình dễ hiểu, tinh gọn (học theo Cường Mê AI, 20/11/2026 — `nguon-tham-khao/cuong-me-ai-2026-11-20.md`; khi nào dùng: `huong-dan-lua-chon.md` bước 4a)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Chuỗi bước** (`diagram` · `chuoi`): bước hiện đúng lúc nói, dây chạy từ bước trước tới (chấm sáng chỉ hướng), bước đang nói viền cam, bước cũ mờ | quy trình 3–6 bước kể liền một mạch | cả hai (dọc: cột · ngang: hàng · lồng trong bố cục: cột) | có |
| **Một chỗ sáng** (`mot_diem: true` cho `tang`, `cot`): chỉ mục đang nói sáng cam | các mục được nói lần lượt | cả hai | có |
| **Người nửa dưới, hình nửa trên** (`o-nguoi` · `nguoi_duoi: true`) | khung dọc, giải thích dài vẫn cần thấy người | dọc | có |

## Đối chiếu, mốc, minh chứng (học theo kênh MagentX — `nguon-tham-khao/magentx-2026-11-20.md`; dùng tự do ở mọi video, `quy-tac-chung.md` mục 0)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Cặp đừng / hãy lặp mẫu** (`bocuc` · `dung-hay`, MagentX 174 nghìn lượt): nhãn mục trắng, ĐỪNG đỏ #C81032 / HÃY xanh ngọc #00C890, ảnh bo góc nhỏ có dấu ✗ / ✓, cả cụm trên đầu người | lời có ít nhất 2 cặp "đừng… hãy…" nối nhau **và có ảnh cho từng vế** · với David: hiếm, chưa có đoạn nào đúng dạng | dọc: trên đầu người · ngang: cạnh người | đã đo, **mã chưa viết lại theo mẫu** (chặn) |
| **Trên / dưới đối chiếu** (`bocuc` · `tren-duoi`, MagentX 272 nghìn lượt): hai khung tràn ngang góc vuông, dải đen giữa, nhãn viên thuốc nghiêng (kết quả xanh ngọc, gốc trắng) | có hai nguồn hình cùng lúc (gốc / kết quả). **Với David: chỉ video hướng giải pháp công nghệ AI có hình kết quả AI làm ra.** Không dùng cho video trainer phát triển bản thân (không có hai nguồn hình, thẩm mỹ quảng cáo lệch giọng) | dọc: trên/dưới (mẫu) · ngang: trái/phải | có |
| **Hình toàn khung + người ô tròn** (`bocuc` · `o-tron`, MagentX 964 nghìn lượt): hình tràn khung, ô tròn không viền ở giữa ngang y 0,72 | lời tả chi tiết một thứ cần nhìn kỹ **và có cảnh quay chính thứ đó** (màn hình, sản phẩm, nơi chốn). **Với David: thỉnh thoảng**; không có cảnh quay vật thì không dùng | dọc: giữa, y 0,72 (mẫu) · ngang: góc dưới phải | có |
| ~~Thẻ câu hỏi~~ (`bocuc` · `cau-hoi`): **lưu trữ** — học từ reel lời chứng không thuộc nhóm thành công (28/11/2026) | — | — | lưu trữ |
| **Số thứ tự to** (`the-canh` · `so: 1`): số cam to đứng trước thẻ làm mốc danh sách | lời đếm ít nhất 3 mục, mỗi mục nói ít nhất khoảng 5 s | cả hai | có |
| **Từ khoá to trong phụ đề** (`hl: ['^5 lần']`): một chữ quyết định nghĩa to khoảng 1,6 lần, màu nhấn; ghép được `^+` / `^-` | cụm có con số hoặc chữ đổi nghĩa; tối đa một chỗ mỗi dòng | chỉ phụ đề dọc ngắn | có |
| **Kết quả trước, cách làm sau**: mở bằng thành quả, rồi mới cho xem bản gốc / quá trình | video trình bày một thành quả có bản gốc đi kèm | cả hai | không cần code (thứ tự cảnh) |

## Mẫu Sang Huỳnh và kho aislop (27/11/2026 — `nguon-tham-khao/sang-huynh-claude-do-hoa-2026-11-07.md` mục "Đo để dựng"; mã `rieng/mau-sang-huynh.jsx`)

| Kiểu (`ve`) | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Toả nhánh** `ToaNhanh`: điểm sáng, nhiều đường mảnh toả ra, nét đậm cho đường được chọn, đường đúng / sai | một điểm xuất phát nhiều lựa chọn, "ngó bên này bên kia" rồi chọn một | ngang | có |
| **Hội tụ** `HoiTu`: hai đầu vào hội tụ vào công cụ rồi đi xuống đầu ra | hai đầu vào cùng tạo một kết quả | ngang | có |
| **Số vang** `SoVang`: số lớn có lớp chữ viền vang ra, người nói nửa phải, có thể kèm thanh | một con số quyết định nghĩa, có người nói | ngang | có |
| **Soi sáng** `SoiSang`: màn hình làm tối, viền vàng vẽ quanh vùng, phóng vùng, nhãn + đường chỉ | quay màn hình, chỉ đúng nút / đường dẫn đang nói | ngang | có |
| **Gõ lệnh** `GoLenh`: thẻ câu lệnh gõ từng chữ trên màn hình làm tối | người nói đọc câu lệnh gửi AI | ngang | có |
| **Thẻ chào** `TheChao`: hai thẻ kem cạnh người, chữ đậm hai tầng | câu chào, câu hẹn cuối video | ngang | có |
| **Thẻ dọc tối** `TheDocToi`: thẻ dọc cạnh người, hình thu nhỏ và nhãn tăng dần | giới thiệu các ví dụ có hình | ngang | có |

## Nền và lớp thông tin (11/11/2026 — chọn theo `huong-dan-lua-chon.md`)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Khung chủ thể** (`khung-chu-the.py`): chủ thể tách thành khung bo góc trên nền kênh | quay màn hình điện thoại / laptop, vật, người nhỏ giữa nhiều chi tiết thừa | ngang (dọc: chưa thử) | có |
| **Bảng ghi chú chạy** (`GHI_CHU` trong canh.js): tên phần + ý nguyên văn cộng dồn, luôn hiện ở phần khung trống, khi cảnh hiện thì bảng nhường chỗ | video nhiều thông tin, cuộc gọi, bài giảng, người nói không nhìn camera | ngang (dọc: chưa thử) | có |

## Cách nối giữa bố cục

| Cách | Hợp khi | Code |
|---|---|---|
| Người co vào ô rồi nở lại (liền một hình, không cắt) | vào và ra `o-nguoi` | có |
| Thẻ trượt vào từ phía trống | vào `the-canh` | có |
| Video thu nhỏ bay vào thẻ / thẻ phóng ra thành toàn khung | từ màn chương sang người, từ tổng quan sang chi tiết | chưa |

## Ảnh mẫu từng kiểu (`anh-mau/`)

Ảnh được chụp trên mẫu thử với người giả (không mặt thật), cả khung dọc lẫn ngang, để người dựng (AI hay người) xem trước khi chọn. Cột
"Nguyên lý" là nguyên lý chính mà kiểu đó giải quyết (`nhu-cau-nguoi-xem.md`). Khi kiểu mới đã có code, người làm thêm một dòng ở
`anh-mau/cong-cu/canh-mau.mjs`, chạy `zsh anh-mau/cong-cu/chup-anh-mau.sh <id>` (cần node, ffmpeg, Pillow), rồi thêm một dòng vào bảng.

| Kiểu | Nguyên lý | Dọc | Ngang |
|---|---|---|---|
| `bocuc · canh-nguoi` | Lời kèm hình | [dọc](anh-mau/bocuc-canh-nguoi-doc.jpg) | [ngang](anh-mau/bocuc-canh-nguoi-ngang.jpg) |
| `bocuc · cau-hoi` | Báo hiệu | [dọc](anh-mau/bocuc-cau-hoi-doc.jpg) | [ngang](anh-mau/bocuc-cau-hoi-ngang.jpg) |
| `bocuc · chuong` | Chia đoạn | [dọc](anh-mau/bocuc-chuong-doc.jpg) | [ngang](anh-mau/bocuc-chuong-ngang.jpg) |
| `bocuc · dung-hay` | Chia đoạn | [dọc](anh-mau/bocuc-dung-hay-doc.jpg) | [ngang](anh-mau/bocuc-dung-hay-ngang.jpg) |
| `bocuc · muc-luc` | Biết trước · Chia đoạn | [dọc](anh-mau/bocuc-muc-luc-doc.jpg) | [ngang](anh-mau/bocuc-muc-luc-ngang.jpg) |
| `bocuc · o-nguoi` | Mặt người nói | [dọc](anh-mau/bocuc-o-nguoi-doc.jpg) | [ngang](anh-mau/bocuc-o-nguoi-ngang.jpg) |
| `bocuc · o-nguoi-duoi` | Mặt người nói | [dọc](anh-mau/bocuc-o-nguoi-duoi-doc.jpg) | [ngang](anh-mau/bocuc-o-nguoi-duoi-ngang.jpg) |
| `bocuc · o-tron` | Mặt người nói · Lời kèm hình | [dọc](anh-mau/bocuc-o-tron-doc.jpg) | [ngang](anh-mau/bocuc-o-tron-ngang.jpg) |
| `bocuc · the-canh` | Báo hiệu | [dọc](anh-mau/bocuc-the-canh-doc.jpg) | [ngang](anh-mau/bocuc-the-canh-ngang.jpg) |
| `bocuc · the-canh-so` | Báo hiệu | [dọc](anh-mau/bocuc-the-canh-so-doc.jpg) | [ngang](anh-mau/bocuc-the-canh-so-ngang.jpg) |
| `bocuc · tien-trinh` | Chia đoạn · Báo hiệu | [dọc](anh-mau/bocuc-tien-trinh-doc.jpg) | [ngang](anh-mau/bocuc-tien-trinh-ngang.jpg) |
| `bocuc · tren-duoi` | Gần chỗ | [dọc](anh-mau/bocuc-tren-duoi-doc.jpg) | [ngang](anh-mau/bocuc-tren-duoi-ngang.jpg) |
| `diagram · chuoi` | Chia đoạn | [dọc](anh-mau/diagram-chuoi-doc.jpg) | [ngang](anh-mau/diagram-chuoi-ngang.jpg) |
| `diagram · chuyen-giao` | Lời kèm hình | [dọc](anh-mau/diagram-chuyen-giao-doc.jpg) | [ngang](anh-mau/diagram-chuyen-giao-ngang.jpg) |
| `diagram · cot` | Lời kèm hình | [dọc](anh-mau/diagram-cot-doc.jpg) | [ngang](anh-mau/diagram-cot-ngang.jpg) |
| `diagram · doi-trang-thai` | Lời kèm hình | [dọc](anh-mau/diagram-doi-trang-thai-doc.jpg) | [ngang](anh-mau/diagram-doi-trang-thai-ngang.jpg) |
| `diagram · luoi` | Lời kèm hình | [dọc](anh-mau/diagram-luoi-doc.jpg) | [ngang](anh-mau/diagram-luoi-ngang.jpg) |
| `diagram · moc` | Lời kèm hình | [dọc](anh-mau/diagram-moc-doc.jpg) | [ngang](anh-mau/diagram-moc-ngang.jpg) |
| `diagram · tang` | Lời kèm hình | [dọc](anh-mau/diagram-tang-doc.jpg) | [ngang](anh-mau/diagram-tang-ngang.jpg) |
| `diagram · tu-thanh` | Lời kèm hình | [dọc](anh-mau/diagram-tu-thanh-doc.jpg) | [ngang](anh-mau/diagram-tu-thanh-ngang.jpg) |
| `diagram · vong` | Lời kèm hình | [dọc](anh-mau/diagram-vong-doc.jpg) | [ngang](anh-mau/diagram-vong-ngang.jpg) |
| `diagram · xay-tang` | Lời kèm hình | [dọc](anh-mau/diagram-xay-tang-doc.jpg) | [ngang](anh-mau/diagram-xay-tang-ngang.jpg) |
| `illus · count` | Lời kèm hình | [dọc](anh-mau/illus-count-doc.jpg) | [ngang](anh-mau/illus-count-ngang.jpg) |
| `illus · flow` | Lời kèm hình | [dọc](anh-mau/illus-flow-doc.jpg) | [ngang](anh-mau/illus-flow-ngang.jpg) |
| `illus · list` | Chia đoạn | [dọc](anh-mau/illus-list-doc.jpg) | [ngang](anh-mau/illus-list-ngang.jpg) |
| `illus · single` | Lời kèm hình | [dọc](anh-mau/illus-single-doc.jpg) | [ngang](anh-mau/illus-single-ngang.jpg) |
| `illus · vs` | Gần chỗ | [dọc](anh-mau/illus-vs-doc.jpg) | [ngang](anh-mau/illus-vs-ngang.jpg) |
| `phu-de-tu-khoa-to` | Báo hiệu | [dọc](anh-mau/phu-de-tu-khoa-to-doc.jpg) | — |

## Viết trong `canh.js` (video 1 người)

```js
// cặp đừng / hãy (≥ 2 cặp) — ô: {photo} · {video: 'goc', tu} · {text}
{id: 'b2', type: 'bocuc', start: 30, end: 42, props: {kieu: 'dung-hay', cap: [
  {nhan: 'Character', at: 30.2, at_hay: 32, dung: {photo: 'selfie.jpg'}, hay: {photo: 'character-sheet.jpg'}},
  {nhan: 'Prompt', at: 36, at_hay: 38.5, dung: {text: 'dán prompt trên mạng'}, hay: {text: 'nói chuyện với AI'}}]}},
// trên / dưới đối chiếu · hình toàn khung + người ô tròn · thẻ câu hỏi · số thứ tự to
{id: 'b3', type: 'bocuc', start: 50, end: 56, props: {kieu: 'tren-duoi', giuPhuDe: true, tren: {photo: 'ket-qua.jpg', nhan: 'AI video'}, duoi: {video: 'goc', tu: 50, nhan: 'Gốc'}}},
{id: 'b4', type: 'bocuc', start: 60, end: 66, props: {kieu: 'o-tron', hinh: {photo: 'doi-mat.jpg'}}},
{id: 'b5', type: 'bocuc', start: 70, end: 76, props: {kieu: 'cau-hoi', cau: 'Lý do nào khiến anh chọn khoá này?', at: 70.3}},
{id: 'b6', type: 'bocuc', start: 80, end: 86, props: {kieu: 'the-canh', so: 1, tieu_de: 'yếu tố', dong: [{text: 'khuôn mặt', at: 80.5, to: true}]}},
// phụ đề dọc ngắn (phu-de.js): {start, end, text, hl: ['^5 lần']}
// thẻ cạnh mặt
{id: 'b1', type: 'bocuc', start: 89.3, end: 101.0, props: {kieu: 'the-canh', tieu_de: 'Đi cùng những ai',
  dong: [{text: 'sức khỏe đang bị nền tảng kém', at: 94.2}, {text: 'MÌNH XUẤT HIỆN', at: 100.2, to: true}]}},
// người vào ô + minh hoạ
{id: 'b2', type: 'bocuc', start: 127.6, end: 138.6, props: {kieu: 'o-nguoi', noi_dung: {type: 'illus', props: {mode: 'flow', items: [...]}}}},
// người vào ô + thẻ chữ (gach = giây bắt đầu gạch)
{id: 'b4', type: 'bocuc', start: 154.1, end: 206.3, props: {kieu: 'o-nguoi', noi_dung: {type: 'the', props: {tieu_de: 'Chọn giờ nắng',
  dong: [{text: '10 GIỜ SÁNG', at: 161.6, to: true, gach: 165.4}, {text: '7 GIỜ ĐẾN 9 GIỜ SÁNG', at: 198.2, to: true}]}}}},
// màn chương
{id: 'c2', type: 'bocuc', start: 143.8, end: 147.5, props: {kieu: 'chuong', so: 2, nhan: 'hằng ngày', ten: 'ĐI BỘ\nNGOÀI NẮNG'}},
```

- **Không có gì cố định (David chốt 08/11/2026):** vị trí, cỡ, tỉ lệ ô, phía đặt thẻ đều tự tính theo người trong khung và nội dung.
  `o-nguoi`: tỉ lệ ô tự do theo khung cắt quanh người đang nói, ô nằm đúng phía người đó ngồi, không cắt ngang mặt ai (`khung: 'ca-hai'`
  khi muốn ô chứa mọi người). `the-canh`: thẻ vào khoảng trống sát người đang nói, co theo khoảng trống, hết chỗ thì tự chuyển thành `o-nguoi`.
  `bam: 'trai'|'phai'` khi graphic nói về một người cụ thể (thẻ tên khách). `o: {x, y, w, h}` chỉ khi thật cần chỉ định thủ công.
- Vị trí người lấy từ `mat.js`, do `vi-tri-khuon-mat.sh` rồi `vi-tri-nhan.py` tự ghi cho mọi cảnh `nhan` và `bocuc`: **mọi người** trong khung
  (kể cả người quay nghiêng mà máy không thấy rõ mặt) + **người đang nói** (pyannote + cử động miệng). Graphic đặt qua `src/thu-vien/cho.js`:
  không đè, không làm mờ bất kỳ ai.
- Ô người dùng video gốc (`public/goc.mp4`, xuat-video.mjs tự nối), nên cảnh `o-nguoi` / `chuong` là lớp phủ kín, ghép đè được như cảnh toàn màn hình.
- Các bố cục này chưa làm cho podcast (không có mặt) và vlog ghép (`mau-dung-ghep`). Khi cần, người làm thêm theo cùng kiểu.

```js
// mục lục tích luỹ · thanh tiến trình ý · mạch hình cạnh người
{id: 'l1', type: 'bocuc', start: 56, end: 70, props: {kieu: 'muc-luc', tieu_de: '5 nguyên tắc', muc: [{text: 'Tiền phải tiết kiệm', at: 57}, …]}},
{id: 't2', type: 'bocuc', start: 250.9, end: 254.5, props: {kieu: 'tien-trinh', so: 2, tong: 5, nhan: 'Nguyên tắc 2', ten: 'Đầu tư vào *bản thân*'}},
{id: 'k1', type: 'bocuc', start: 338.9, end: 353.1, props: {kieu: 'canh-nguoi', noi_dung: {type: 'illus', props: {mode: 'flow', items: [...]}}}},
// cảnh toàn màn hình trên nền người mờ
{id: 'm1', type: 'illus', start: 132.6, end: 137.7, props: {mode: 'count', …, phong: 'nguoi-mo'}},
```

