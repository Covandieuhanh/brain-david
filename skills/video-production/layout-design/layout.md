---
description: "Danh mục bố cục video để chọn (không phải công thức)."
---

# Danh mục bố cục

Đây là danh mục để chọn, không phải công thức. Mọi kiểu vẽ theo một bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"); người dựng chỉ chọn kiểu trong kho đã duyệt, không đổi thẩm mỹ từng cảnh. `diagram`, `illustration`, `card` và `layout right-or-wrong` dùng được: bố cục có hình mẫu, thẩm mỹ theo bộ chung. Các kiểu tự chế (`action`, `emphasis`, `kinetic`, `hook`, `listItem`…, các kiểu `StitchLine` ngoài thẻ tên và câu then chốt) nằm ở `archived-effects.json`, không chọn cho video mới. Chữ trong thẻ viết gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó.
Cột "Code": **có** = viết được ngay trong `scenes.js` · **chưa** = mới học ý tưởng, cần viết code khi có video cần dùng.

## Khung bo tròn cho hình chèn

**Hình ảnh và đoạn video chèn lên video gốc luôn nằm trong khung bo tròn bốn góc:** khung cách mép khung hình một khoảng nhỏ; luật này áp dụng cho mọi video, kể cả bố cục học từ hình mẫu như bố cục ô tròn và bố cục trên dưới, vì David thích phong cách mềm mại (David xác nhận hai lần ngày 30/11/2026). Khuôn dựng chung `layout.jsx` đã vẽ sẵn khung này cho bố cục trên dưới (`top-bottom`) và bố cục ô tròn (`circle-box`); ô tròn chứa người nói giữ hình tròn.

## Người là chính

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| Người + phụ đề | kể chuyện, cảm xúc, lời mời, câu tâm tình | cả hai | có (mặc định) |
| Điểm nhấn trên người (`emphasis`): làm tối viền, chữ / biểu tượng cạnh mặt | câu then chốt, điểm chốt cảm xúc | cả hai | có (khối 07) |
| **Thẻ cạnh mặt** (`layout` · `side-card`): người giữ nguyên, thẻ ở phía trống, chữ hiện dần theo lời, có thể gạch chữ | liệt kê ngắn, đổi ý ("không cần A, chỉ cần B"), nêu 2–4 điểm mà vẫn muốn thấy người | ngang tốt nhất; dọc: thẻ dưới cằm, ít dòng | có |

## Người và nội dung cùng hiện

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Người vào ô bo góc** (`layout` · `person-box`): người co từ toàn khung vào ô, phần còn lại là nội dung (`illustration`, `diagram` hoặc thẻ chữ), hết cảnh thì phóng to trở lại toàn khung | giải thích dài, nhiều bước, so sánh, khung giờ / con số cần nhìn lâu mà vẫn giữ người | ngang: ô cột phải; dọc: ô nửa trên, nội dung nửa dưới | có |
| Người nằm trong một thẻ giữa chuỗi thẻ (thẻ "Bước 2" chứa chính video quay mặt) — `drawing` · `PersonCards` | người nói là một bước của quy trình đang kể | ngang | có (27/11/2026) |
| Màn hình máy tính / ảnh chụp trong khung + chú thích đánh số ở góc dưới ("① Chọn thư mục") — `drawing` · `TypedPrompt` (thẻ lệnh gõ từng chữ) · `Spotlight` (soi một vùng) | hướng dẫn thao tác, cho xem tài liệu | ngang; dọc thì phóng vào phần chính | có (27/11/2026) |

## Nội dung là chính

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| Minh hoạ toàn màn hình (`illustration`, `diagram`) | một ý cần hình rõ, người không cần hiện | cả hai | có (khối 07) |
| **Màn chương** (`layout` · `chapter`): số to mờ + nhãn nhỏ + tên phần | video dài chuyển sang phần mới | cả hai | có |
| Tiêu đề nhỏ trên + tiêu đề to + hàng thẻ bên dưới (thẻ hiện lần lượt, thẻ đang nói sáng lên, thẻ cũ mờ đi) — `drawing` · `CardRow` | tổng quan nhiều mục, kết quả, "trong video này" | ngang | có (27/11/2026) |
| Vòng lặp / chu trình (V1 → góp ý → sửa → V2) | quy trình lặp | cả hai | gần `diagram` `rings` |

## Mục lục, nền, chữ nhấn (học theo Ali Abdaal + Joseph Video Editing, 10/11/2026 — `reference-sources/ali-joseph-2026-11-10.md`)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Mục lục tích luỹ** (`layout` · `contents`): người vào ô, danh sách đánh số hiện dần, mục đang nói sáng, mục cũ mờ | "trong video này", nhắc lại các ý đã qua | cả hai | có |
| **Thanh tiến trình ý** (`layout` · `progress`): đường nối nút 1…n, chạy tới ý hiện tại, tên ý dưới nút | video theo danh sách (ý 1, 2, 3…), thay màn chương | cả hai | có |
| **Mạch hình cạnh người** (`layout` · `beside-person`): người giữ khung, hình vẽ thẳng vào khoảng trống sát người, không thẻ nền (như bảng phấn) | giải thích dài mà vẫn muốn thấy người; nhiều cảnh vẽ tiếp một mạch; **khoảng trống cạnh người vốn đã tối** (nét phấn trắng của mẫu Ali chỉ đọc được trên nền tối; không thêm mảng tối giả, David 28/11/2026) | ngang (cần khoảng trống ít nhất 26 % bề ngang); thiếu chỗ hoặc nền sáng thì dùng `person-box` | có |
| **Nền người mờ** (`backgroundStyle: 'blurred-person'` ở cảnh toàn màn hình): nền = chính video người nói làm mờ + tối | cảnh toàn màn hình mà không muốn mất liên kết với người nói (giữa câu chuyện) | cả hai | có (FullShell, Illustration, Diagram, Layout) |
| **Nền hạt** (`backgroundStyle: 'grain'`): nền giấy sáng có hạt của Sang Huỳnh (biến thể `sang-huynh-light`) | cảnh trích câu, lắng | cả hai | có |
| **Một từ nhấn kiểu khác** (`*từ*` trong chữ): chữ `HEAD` đậm 800, màu nhấn, gạch chân màu nhấn | một từ mang nghĩa chính trong cụm; tối đa một chỗ mỗi cụm | cả hai | có (mọi chữ đi qua `WordReveal`) |
| Hàng nhãn viên thuốc có biểu tượng (Linux · Cameras · Security) bật quanh người | kể tên nhiều thứ ngắn, công cụ, kỹ năng | cả hai | chưa (gần `emphasis` icon) |
| Cảnh đời thường toàn khung + người nói ở ô nhỏ góc, chữ trích dưới trái | có cảnh quay thêm minh hoạ lời kể | ngang | chưa (cần cảnh quay thêm; hợp vlog) |
| Một đường kẻ nối xuyên nhiều cảnh (đường chạy từ cảnh này sang cảnh sau) | mạch ý dài, "nét riêng" của một video | cả hai | chưa (làm bằng cảnh tự vẽ `drawing` + `visual-thread.js`) |
| Ảnh tài liệu / bài báo, tô màu dòng đang nói | minh chứng, trích nghiên cứu | ngang | chưa (gần `card` ảnh) |
| Trước / sau hai khung cạnh nhau — `drawing` · `TwoCards` (hai thẻ trắng lần lượt tiết lộ) | so sánh kết quả, hai cách / hai thời kỳ | ngang | có (27/11/2026) |
| Người làm mờ phía sau, chữ / vật nổi giữa khung (không cắt sang nền tối) | câu chốt giữa đoạn nói | cả hai | = `backgroundStyle: 'blurred-person'` cho cảnh toàn màn hình |

## Hình dễ hiểu, tinh gọn (học theo Cường Mê AI, 20/11/2026 — `reference-sources/cuong-me-ai-2026-11-20.md`; khi nào dùng: `selection-guide.md` bước 4a)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Chuỗi bước** (`diagram` · `chain`): bước hiện đúng lúc nói, dây chạy từ bước trước tới (chấm sáng chỉ hướng), bước đang nói viền màu nhấn, bước cũ mờ | quy trình 3–6 bước kể liền một mạch | cả hai (dọc: cột · ngang: hàng · lồng trong bố cục: cột) | có |
| **Một chỗ sáng** (`singlePoint: true` cho `layers`, `columns`): chỉ mục đang nói sáng màu nhấn | các mục được nói lần lượt | cả hai | có |
| **Người nửa dưới, hình nửa trên** (`person-box` · `personAtBottom: true`) | khung dọc, giải thích dài vẫn cần thấy người | dọc | có |

## Đối chiếu, mốc, minh chứng (học theo kênh MagentX — `reference-sources/magentx-2026-11-20.md`; dùng tự do ở mọi video, `shared-rules.md` mục 0 "Kim chỉ nam")

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Cặp đừng / hãy lặp mẫu** (`layout` · `right-or-wrong`, MagentX 174 nghìn lượt): nhãn mục trắng, ĐỪNG đỏ #C81032 / HÃY xanh ngọc #00C890, ảnh bo góc nhỏ có dấu ✗ / ✓, cả cụm trên đầu người | lời có ít nhất 2 cặp "đừng… hãy…" nối nhau **và có ảnh cho từng vế** · với David: hiếm, chưa có đoạn nào đúng dạng | dọc: trên đầu người · ngang: cạnh người | đã đo, **mã chưa viết lại theo mẫu** (chặn) |
| **Trên / dưới đối chiếu** (`layout` · `top-bottom`, MagentX 272 nghìn lượt): hai khung tràn ngang góc vuông, dải đen giữa, nhãn viên thuốc nghiêng (kết quả xanh ngọc, gốc trắng) | có hai nguồn hình cùng lúc (gốc / kết quả). **Với David: chỉ video hướng giải pháp công nghệ có hình kết quả giải pháp làm ra.** Không dùng cho video trainer phát triển bản thân (không có hai nguồn hình, thẩm mỹ quảng cáo lệch giọng) | dọc: trên/dưới (mẫu) · ngang: trái/phải | có |
| **Hình toàn khung + người ô tròn** (`layout` · `circle-box`, MagentX 964 nghìn lượt): hình tràn khung, ô tròn không viền ở giữa ngang y 0,72 | lời tả chi tiết một thứ cần nhìn kỹ **và có cảnh quay chính thứ đó** (màn hình, sản phẩm, nơi chốn). **Với David: thỉnh thoảng**; không có cảnh quay vật thì không dùng | dọc: giữa, y 0,72 (mẫu) · ngang: góc dưới phải | có |
| ~~Thẻ câu hỏi~~ (`layout` · `question`): **lưu trữ** — học từ reel lời chứng không thuộc nhóm thành công (28/11/2026) | — | — | lưu trữ |
| **Số thứ tự to** (`side-card` · `number: 1`): số màu nhấn to đứng trước thẻ làm mốc danh sách | lời đếm ít nhất 3 mục, mỗi mục nói ít nhất khoảng 5 s | cả hai | có |
| **Từ khoá to trong phụ đề** (`highlights: ['^5 lần']`): một chữ quyết định nghĩa to khoảng 1,6 lần, màu nhấn; ghép được `^+` / `^-` | cụm có con số hoặc chữ đổi nghĩa; tối đa một chỗ mỗi dòng | chỉ phụ đề dọc ngắn | có |
| **Kết quả trước, cách làm sau**: mở bằng thành quả, rồi mới cho xem bản gốc / quá trình | video trình bày một thành quả có bản gốc đi kèm | cả hai | không cần code (thứ tự cảnh) |

## Mẫu Sang Huỳnh và kho aislop (27/11/2026 — `reference-sources/sang-huynh-claude-graphics-2026-11-07.md` mục "Đo để dựng"; mã `custom/sang-huynh-sample.jsx`)

| Kiểu (`drawing`) | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Toả nhánh** `BranchOut`: điểm sáng, nhiều đường mảnh toả ra, nét đậm cho đường được chọn, đường đúng / sai | một điểm xuất phát nhiều lựa chọn, "ngó bên này bên kia" rồi chọn một | ngang | có |
| **Hội tụ** `GatherIn`: hai đầu vào hội tụ vào công cụ rồi đi xuống đầu ra | hai đầu vào cùng tạo một kết quả | ngang | có |
| **Số vang** `BigNumber`: số lớn có lớp chữ viền vang ra, người nói nửa phải, có thể kèm thanh | một con số quyết định nghĩa, có người nói | ngang | có |
| **Soi sáng** `Spotlight`: màn hình làm tối, viền vàng vẽ quanh vùng, phóng vùng, nhãn + đường chỉ | quay màn hình, chỉ đúng nút / đường dẫn đang nói | ngang | có |
| **Gõ lệnh** `TypedPrompt`: thẻ câu lệnh gõ từng chữ trên màn hình làm tối | người nói đọc câu lệnh gửi AI | ngang | có |
| **Thẻ chào** `GreetingCard`: hai thẻ kem cạnh người, chữ đậm hai tầng | câu chào, câu hẹn cuối video | ngang | có |
| **Thẻ dọc tối** `DarkColumn`: thẻ dọc cạnh người, hình thu nhỏ và nhãn tăng dần | giới thiệu các ví dụ có hình | ngang | có |

## Nền và lớp thông tin (11/11/2026 — chọn theo `selection-guide.md`)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Khung chủ thể** (`subject-frame.py`): chủ thể tách thành khung bo góc trên nền kênh | quay màn hình điện thoại / laptop, vật, người nhỏ giữa nhiều chi tiết thừa | ngang (dọc: chưa thử) | có |
| **Bảng ghi chú chạy** (`NOTES` trong scenes.js): tên phần + ý chính viết gọn, đúng lời, cộng dồn, luôn hiện ở phần khung trống, khi cảnh hiện thì bảng nhường chỗ | video nhiều thông tin, cuộc gọi, bài giảng, người nói không nhìn camera | ngang (dọc: chưa thử) | có |

## Cách nối giữa bố cục

| Cách | Hợp khi | Code |
|---|---|---|
| Người co vào ô rồi nở lại (liền một hình, không cắt) | vào và ra `person-box` | có |
| Thẻ trượt vào từ phía trống | vào `side-card` | có |
| Video thu nhỏ bay vào thẻ / thẻ phóng ra thành toàn khung | từ màn chương sang người, từ tổng quan sang chi tiết | chưa |

## Ảnh mẫu từng kiểu (`sample-images/`)

Ảnh được chụp trên mẫu thử với người giả (không mặt thật), cả khung dọc lẫn ngang, để người dựng (AI hay người) xem trước khi chọn. Cột "Nguyên lý" là nguyên lý chính mà kiểu đó giải quyết (`viewer-needs.md`). Khi kiểu mới đã có code, người làm thêm một dòng ở `sample-images/tools/sample-scenes.mjs`, chạy `zsh sample-images/tools/capture-sample-images.sh <id>` (cần node, ffmpeg, Pillow), rồi thêm một dòng vào bảng.

| Kiểu | Nguyên lý | Dọc | Ngang |
|---|---|---|---|
| `layout · beside-person` | Lời kèm hình | [dọc](sample-images/layout-beside-person-vertical.jpg) | [ngang](sample-images/layout-beside-person-horizontal.jpg) |
| `layout · chapter` | Chia đoạn | [dọc](sample-images/layout-chapter-vertical.jpg) | [ngang](sample-images/layout-chapter-horizontal.jpg) |
| `layout · right-or-wrong` | Chia đoạn | [dọc](sample-images/layout-right-or-wrong-vertical.jpg) | [ngang](sample-images/layout-right-or-wrong-horizontal.jpg) |
| `layout · contents` | Biết trước · Chia đoạn | [dọc](sample-images/layout-contents-vertical.jpg) | [ngang](sample-images/layout-contents-horizontal.jpg) |
| `layout · person-box` | Mặt người nói | [dọc](sample-images/layout-person-box-vertical.jpg) | [ngang](sample-images/layout-person-box-horizontal.jpg) |
| `layout · person-box-bottom` | Mặt người nói | [dọc](sample-images/layout-person-box-bottom-vertical.jpg) | [ngang](sample-images/layout-person-box-bottom-horizontal.jpg) |
| `layout · circle-box` | Mặt người nói · Lời kèm hình | [dọc](sample-images/layout-circle-box-vertical.jpg) | [ngang](sample-images/layout-circle-box-horizontal.jpg) |
| `layout · side-card` | Báo hiệu | [dọc](sample-images/layout-side-card-vertical.jpg) | [ngang](sample-images/layout-side-card-horizontal.jpg) |
| `layout · side-card-number` | Báo hiệu | [dọc](sample-images/layout-side-card-number-vertical.jpg) | [ngang](sample-images/layout-side-card-number-horizontal.jpg) |
| `layout · progress` | Chia đoạn · Báo hiệu | [dọc](sample-images/layout-progress-vertical.jpg) | [ngang](sample-images/layout-progress-horizontal.jpg) |
| `layout · top-bottom` | Gần chỗ | [dọc](sample-images/layout-top-bottom-vertical.jpg) | [ngang](sample-images/layout-top-bottom-horizontal.jpg) |
| `diagram · chain` | Chia đoạn | [dọc](sample-images/diagram-chain-vertical.jpg) | [ngang](sample-images/diagram-chain-horizontal.jpg) |
| `diagram · handoff` | Lời kèm hình | [dọc](sample-images/diagram-handoff-vertical.jpg) | [ngang](sample-images/diagram-handoff-horizontal.jpg) |
| `diagram · columns` | Lời kèm hình | [dọc](sample-images/diagram-columns-vertical.jpg) | [ngang](sample-images/diagram-columns-horizontal.jpg) |
| `diagram · state-change` | Lời kèm hình | [dọc](sample-images/diagram-state-change-vertical.jpg) | [ngang](sample-images/diagram-state-change-horizontal.jpg) |
| `diagram · grid` | Lời kèm hình | [dọc](sample-images/diagram-grid-vertical.jpg) | [ngang](sample-images/diagram-grid-horizontal.jpg) |
| `diagram · timeline` | Lời kèm hình | [dọc](sample-images/diagram-milestones-vertical.jpg) | [ngang](sample-images/diagram-milestones-horizontal.jpg) |
| `diagram · layers` | Lời kèm hình | [dọc](sample-images/diagram-layers-vertical.jpg) | [ngang](sample-images/diagram-layers-horizontal.jpg) |
| `diagram · from-to` | Lời kèm hình | [dọc](sample-images/diagram-from-to-vertical.jpg) | [ngang](sample-images/diagram-from-to-horizontal.jpg) |
| `diagram · rings` | Lời kèm hình | [dọc](sample-images/diagram-cycle-vertical.jpg) | [ngang](sample-images/diagram-cycle-horizontal.jpg) |
| `diagram · build-layers` | Lời kèm hình | [dọc](sample-images/diagram-build-layers-vertical.jpg) | [ngang](sample-images/diagram-build-layers-horizontal.jpg) |
| `illustration · count` | Lời kèm hình | [dọc](sample-images/illustration-count-vertical.jpg) | [ngang](sample-images/illustration-count-horizontal.jpg) |
| `illustration · flow` | Lời kèm hình | [dọc](sample-images/illustration-flow-vertical.jpg) | [ngang](sample-images/illustration-flow-horizontal.jpg) |
| `illustration · list` | Chia đoạn | [dọc](sample-images/illustration-list-vertical.jpg) | [ngang](sample-images/illustration-list-horizontal.jpg) |
| `illustration · single` | Lời kèm hình | [dọc](sample-images/illustration-single-vertical.jpg) | [ngang](sample-images/illustration-single-horizontal.jpg) |
| `illustration · versus` | Gần chỗ | [dọc](sample-images/illustration-versus-vertical.jpg) | [ngang](sample-images/illustration-versus-horizontal.jpg) |
| `drawing · BranchOut` (toả nhánh) | Lời kèm hình | [dọc](sample-images/draw-branch-vertical.jpg) — chỉ khung ngang, bị chặn ở video dọc | [ngang](sample-images/draw-branch-horizontal.jpg) |
| `drawing · GatherIn` (hội tụ) | Lời kèm hình | [dọc](sample-images/draw-converge-vertical.jpg) — chỉ khung ngang, bị chặn ở video dọc | [ngang](sample-images/draw-converge-horizontal.jpg) |
| `drawing · BigNumber` (số vang) | Báo hiệu | [dọc](sample-images/draw-big-number-vertical.jpg) — chỉ khung ngang, bị chặn ở video dọc | [ngang](sample-images/draw-big-number-horizontal.jpg) |
| `drawing · Spotlight` (soi sáng) | Gần chỗ | [dọc](sample-images/draw-spotlight-vertical.jpg) | [ngang](sample-images/draw-spotlight-horizontal.jpg) |
| `drawing · TypedPrompt` (gõ lệnh) | Lời kèm hình | [dọc](sample-images/draw-prompt-vertical.jpg) | [ngang](sample-images/draw-prompt-horizontal.jpg) |
| `drawing · CardRow` (hàng thẻ) | Lời kèm hình | [dọc](sample-images/draw-card-row-vertical.jpg) | [ngang](sample-images/draw-card-row-horizontal.jpg) |
| `drawing · TwoCards` (hai thẻ) | Lời kèm hình | [dọc](sample-images/draw-two-cards-vertical.jpg) — chỉ khung ngang, bị chặn ở video dọc | [ngang](sample-images/draw-two-cards-horizontal.jpg) |
| `drawing · GreetingCard` (thẻ chào) | Mặt người nói | [dọc](sample-images/draw-greeting-card-vertical.jpg) — chỉ khung ngang, bị chặn ở video dọc | [ngang](sample-images/draw-greeting-card-horizontal.jpg) |
| `drawing · PersonCards` (người trong thẻ) | Chia đoạn | [dọc](sample-images/draw-person-cards-vertical.jpg) | [ngang](sample-images/draw-person-cards-horizontal.jpg) |
| `drawing · DarkColumn` (thẻ dọc tối) | Chia đoạn | [dọc](sample-images/draw-dark-column-vertical.jpg) — chỉ khung ngang, bị chặn ở video dọc | [ngang](sample-images/draw-dark-column-horizontal.jpg) |
| `drawing · StitchLine · nameTag` (thẻ tên) | Mặt người nói | [dọc](sample-images/draw-name-card-vertical.jpg) | [ngang](sample-images/draw-name-card-horizontal.jpg) |
| `drawing · StitchLine · quote` (câu then chốt) | Báo hiệu | [dọc](sample-images/draw-quote-vertical.jpg) | [ngang](sample-images/draw-quote-horizontal.jpg) |
| `captions-large-keyword` | Báo hiệu | [dọc](sample-images/captions-large-keyword-vertical.jpg) | — |

## Viết trong `scenes.js` (video 1 người)

```js
// cặp đừng / hãy (≥ 2 cặp) — ô: {photo} · {video: 'original', from} · {text}
{id: 'b2', type: 'layout', start: 30, end: 42, props: {variant: 'right-or-wrong', pairs: [
  {label: 'Character', at: 30.2, rightAt: 32, wrong: {photo: 'selfie.jpg'}, right: {photo: 'character-sheet.jpg'}},
  {label: 'Prompt', at: 36, rightAt: 38.5, wrong: {text: 'dán prompt trên mạng'}, right: {text: 'nói chuyện với AI'}}]}},
// trên / dưới đối chiếu · hình toàn khung + người ô tròn · số thứ tự to
{id: 'b3', type: 'layout', start: 50, end: 56, props: {variant: 'top-bottom', keepCaptions: true, top: {photo: 'results.jpg', label: 'AI video'}, bottom: {video: 'original', from: 50, label: 'Gốc'}}},
{id: 'b4', type: 'layout', start: 60, end: 66, props: {variant: 'circle-box', image: {photo: 'doi-mat.jpg'}}},
{id: 'b6', type: 'layout', start: 80, end: 86, props: {variant: 'side-card', number: 1, title: 'yếu tố', lines: [{text: 'khuôn mặt', at: 80.5, large: true}]}},
// phụ đề dọc ngắn (captions.js): {start, end, text, highlights: ['^5 lần']}
// thẻ cạnh mặt
{id: 'b1', type: 'layout', start: 89.3, end: 101.0, props: {variant: 'side-card', title: 'Đi cùng những ai',
  lines: [{text: 'sức khỏe đang bị nền tảng kém', at: 94.2}, {text: 'MÌNH XUẤT HIỆN', at: 100.2, large: true}]}},
// người vào ô + minh hoạ
{id: 'b2', type: 'layout', start: 127.6, end: 138.6, props: {variant: 'person-box', content: {type: 'illus', props: {mode: 'flow', items: [...]}}}},
// người vào ô + thẻ chữ (strikeAt = giây bắt đầu gạch)
{id: 'b4', type: 'layout', start: 154.1, end: 206.3, props: {variant: 'person-box', content: {type: 'card', props: {title: 'Chọn giờ nắng',
  lines: [{text: '10 GIỜ SÁNG', at: 161.6, large: true, strikeAt: 165.4}, {text: '7 GIỜ ĐẾN 9 GIỜ SÁNG', at: 198.2, large: true}]}}}},
// màn chương
{id: 'c2', type: 'layout', start: 143.8, end: 147.5, props: {variant: 'chapter', number: 2, label: 'hằng ngày', name: 'ĐI BỘ\nNGOÀI NẮNG'}},
```

- **Không có gì cố định (David chốt 08/11/2026):** vị trí, cỡ, tỉ lệ ô, phía đặt thẻ đều tự tính theo người trong khung và nội dung.
  `person-box`: tỉ lệ ô tự do theo khung cắt quanh người đang nói, ô nằm đúng phía người đó ngồi, không cắt ngang mặt ai (`frame: 'both'` khi muốn ô chứa mọi người). `side-card`: thẻ vào khoảng trống sát người đang nói, co theo khoảng trống, hết chỗ thì tự chuyển thành `person-box`.
  `anchor: 'left'|'right'` khi graphic nói về một người cụ thể (thẻ tên khách). `override: {x, y, width, height}` chỉ khi thật cần chỉ định thủ công.
- Vị trí người lấy từ `faces.js`, do `face-position.sh` rồi `emphasis-position.py` tự ghi cho mọi cảnh `emphasis` và `layout`: **mọi người** trong khung (kể cả người quay nghiêng mà máy không thấy rõ mặt) + **người đang nói** (pyannote + cử động miệng). Graphic đặt qua `src/library/person-space.js`:
  không đè, không làm mờ bất kỳ ai.
- Ô người dùng video gốc (`public/source.mp4`, render-layers.mjs tự nối), nên cảnh `person-box` / `chapter` là lớp phủ kín, ghép đè được như cảnh toàn màn hình.
- Các bố cục này chưa làm cho podcast (không có mặt). Vlog ghép dùng chung khuôn này nên có sẵn mọi bố cục.

```js
// mục lục tích luỹ · thanh tiến trình ý · mạch hình cạnh người
{id: 'l1', type: 'layout', start: 56, end: 70, props: {variant: 'contents', title: '5 nguyên tắc', items: [{text: 'Tiền phải tiết kiệm', at: 57}, …]}},
{id: 't2', type: 'layout', start: 250.9, end: 254.5, props: {variant: 'progress', number: 2, total: 5, label: 'Nguyên tắc 2', name: 'Đầu tư vào *bản thân*'}},
{id: 'k1', type: 'layout', start: 338.9, end: 353.1, props: {variant: 'beside-person', content: {type: 'illus', props: {mode: 'flow', items: [...]}}}},
// cảnh toàn màn hình trên nền người mờ
{id: 'm1', type: 'illus', start: 132.6, end: 137.7, props: {mode: 'count', …, backgroundStyle: 'blurred-person'}},
```


## Clip sự kiện không lời (chờ David duyệt)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Khuôn clip sự kiện** (`event-highlight-template`): cụm ảnh mở đầu → tiêu đề lớn → cảnh trong thẻ khung trên nền mờ, nhãn nơi chốn → chớp sáng → chia ba khung → tiêu đề lặp lại ở màn kết; màu vàng kim `event-gold`; cắt theo phách nhạc | ghép nhiều cảnh quay điện thoại của một chuyến thăm, buổi gặp, sự kiện không có lời nói | ngang (dọc chưa thử) | có, chờ duyệt (phiếu `reference-sources/veltrix-event-highlight-2026-12-02.md`) |

## Sơ đồ, thẻ đo và con dấu học từ "Mỗi ngày một AI" (David duyệt 05/12/2026)

| Kiểu | Hợp khi | Ngang / dọc | Code |
|---|---|---|---|
| **Sơ đồ toả nút** (`HubNodes`): ô tâm màu nhấn, nút toả theo đường cong, mỗi nút hiện từ nhoè sang rõ đúng lúc được nhắc | một ý gốc có 2–6 trường hợp, nguồn hay lựa chọn | cả hai (khung ngang dùng nút to hơn, bán kính nhỏ hơn để nút trên không sát mép và nút dưới chừa chỗ phụ đề) | có, đã duyệt (phiếu `reference-sources/daily-ai-facebook-2026-12-05.md`) |
| **Thẻ đo tiến độ** (`MeterCard`): thẻ trắng, số đếm lên, thanh đo chạy theo số, chip cảnh báo, con dấu góc | thời lượng, tiến độ, tỉ lệ, mức đầy | cả hai | có, đã duyệt |
| **Số lớn kèm con dấu** (`StampNumber`): số đếm nhanh có nhoè, vòng loang, nhãn, con dấu nghiêng đập xuống cạnh số | một con số then chốt và một cụm chốt ngắn | cả hai (khung ngang dùng số và con dấu to hơn để đọc được chữ trong dấu) | có, đã duyệt |

