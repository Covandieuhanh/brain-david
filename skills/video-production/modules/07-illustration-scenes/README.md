---
description: "Khối 07 cảnh minh hoạ: bố cục tự cân, motion graphics kể chuyện, ảnh thật Việt Nam."
---

# Khối 07-illustration-scenes: Bố cục tự cân + motion graphic kể chuyện + điểm nhấn trên người + minh hoạ, sơ đồ, chuyển động

**Dùng trong:** cả 4
**Đầu vào:** lời (mốc từ word-timestamps.srt)
**Đầu ra:** cảnh `emphasis` / `layout` / `illustration` / `diagram` / `drawing` / card… trong scenes.js · `illustration` trong OVERLAYS · `scene-plan.md`
**Tham số hồ sơ:** chung: `illustration_scene.*`, `two_states`
**Sửa khối này thì chạy lại:** 05, 17

**File thật (mã nguồn, một bản duy nhất):**
- `asset-library/{motion.js,word-reveal.jsx,visual-thread.js,illustration.jsx,diagram.jsx,icons.jsx,hold-scene.js}` · cảnh tự vẽ đã duyệt: `remotion-template/src/custom/` (đăng ký ở `entry.js`)
- `edit-video-by-style/assets/remotion-template/src/components/{CardFull,FullScreen,Action,Layout,Emphasis}.jsx`
- `edit-video-by-style/scripts/openverse-image-library.py`
- `edit-video-by-style/references/scene-design.md` (bảng loại cảnh + props)

## 1. Motion graphic kể chuyện — chọn trong kho đã duyệt (mục này có hiệu lực cao hơn mọi mục bên dưới)
Motion graphic dùng để **diễn tả lại câu chuyện**, không phải để đưa hình vào cho có. AI phân tích nội dung từng video rồi chọn cảnh hợp nhất.
- **Thẩm mỹ cố định theo một bộ nhận diện chung** lấy từ hình mẫu Sang Huỳnh: màu, font, nét, bo góc, bóng, nền (`asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"). AI không đổi thẩm mỹ từng cảnh; phần được chọn theo nội dung là loại cảnh, bố cục, lúc hiện, độ dài, số cảnh.
- **Mọi video đều có điểm nhấn, nhưng chỉ dùng vài kiểu hợp nội dung nhất** (shared-rules mục 0 "Kim chỉ nam", 4) — video "dựng nhẹ" vẫn có điểm nhấn. Kiểu mạnh nhất dành cho câu then chốt. Danh mục kiểu cảnh dưới đây (`emphasis`, `layout`, `illustration`, `diagram`, `card`…) chỉ là công cụ có sẵn; dùng khi hợp nội dung, không bắt buộc.
- **Cảnh tự vẽ** (`type: 'drawing'`) chỉ chọn trong kho đã duyệt (`motion/src/custom/`, đăng ký ở `custom/entry.js`). Cần cảnh mới thì viết lại một lần trong kho từ bố cục và chuyển động của một hình mẫu, theo bộ nhận diện chung, dùng `library/motion.js`, `library/word-reveal.jsx`, `library/person-space.js` (để tránh che người); chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng.
- **Một hình diễn tả 1–2 ý, hoặc cả video:** không phải mỗi câu một hình. Trước khi viết cảnh, AI đọc toàn bộ lời và vẽ **mạch hình** — hình chính của câu chuyện lớn dần theo video.
- **Ý quay lại thì vẽ tiếp:** người nói nhắc lại hay đi tiếp ý trước thì cảnh sau **vẽ tiếp lên hình đã có** (thêm nét, đổi trạng thái, đi tiếp con đường), không vẽ hình mới rời rạc. Dùng `library/visual-thread.js`: cùng component, `step` tăng dần, `fromStep` là bước đã vẽ ở cảnh trước.
- **Vẫn giữ:** chữ trên màn hình đúng lời người nói (viết gọn, trọn ý, chỉ nói điều đã nói ở đúng đoạn đó, đặt ở khoá `text`/`label`/`lines`/`quote`/`title` để công cụ kiểm); không che mặt khi vẽ cạnh người; câu cảm xúc, chuyện riêng thì để thấy mặt; luật chuyển động (mục 8 "Luật chuyển động"). Đoạn chạm lằn ranh không làm đồ hoạ.
- **Mặt người và hình chiếm bao nhiêu:** AI tự cân theo câu chuyện, không có con số cố định.
- Ghi trong `scene-plan.md`: mạch hình của video (một đoạn văn), mỗi cảnh vẽ bước nào của mạch và vì sao.

## 2. Đường cảm xúc + một đỉnh (luật ở `shared-rules.md` mục 2 "Nhịp")
AI viết đường cảm xúc **trước** bảng cảnh, vì cảm xúc quyết định kiểu cảnh chứ không phải ngược lại. Ghi vào `scene-plan.md` ngay dưới mạch hình:
```
## Đường cảm xúc
0:00–0:40  tò mò     → câu hỏi David đặt ra, mặt cận, chưa có hình
0:40–2:10  day dứt   → chuyện thật, để thấy mặt, ít hình
2:10–2:30  lặng      → (trước đỉnh) chỉ phụ đề
2:30–3:00  vỡ ra     → ĐỈNH: cảnh vẽ lớn nhất của mạch hình
...
Đỉnh: 2:30 — "<câu người xem sẽ kể lại với bạn>"
```
- Gợi ý cảm xúc (danh sách mở): tò mò, nhận ra mình, day dứt, nghi ngờ, căng, vỡ ra, nhẹ nhõm, gần gũi, tin, quyết, bình yên.
- Cảm xúc được định nghĩa bởi cảm xúc đứng trước nó: nhẹ nhõm cần căng ở phía trước, vỡ ra cần lặng ở phía trước.
- **Một đỉnh**, thường là câu then chốt của David. Đỉnh nhận cảnh lớn nhất (thường là bước lớn nhất của mạch hình); không có ba đỉnh tranh nhau.
- Mỗi cảnh trong bảng cảnh ghi thêm cột "cảm xúc", lấy từ đường này.

## 3. Bố cục tự cân
**Trước hết AI tự chọn theo `../../layout-design/selection-guide.md`** (chẩn đoán rồi chọn bố cục nền, lớp thông tin như bảng ghi chú chạy `NOTES`, kiểu cảnh theo dạng câu nói — xem hết kho, không dừng ở vài kiểu quen). Không có con số bắt buộc. Mỗi đoạn chọn bố cục từ **`../../layout-design/layout.md`** theo 4 câu hỏi ở `../../layout-design/README.md` mục 2 (cần thấy người hay thấy ý · ý dài hay ngắn · khung còn chỗ không · trước và sau là gì). Khung ngang bố trí tự do; khung dọc mỗi lúc chỉ hiện ít thứ. Ghi lý do một dòng mỗi cảnh vào `scene-plan.md`. Bố cục mới học được thì thêm vào `layout-design/` + `layout.jsx`, giữ chữ ký nhận diện.
Bố cục đã có mã nguồn: người + phụ đề · `emphasis` (mục 4) · **`layout`** (`side-card` thẻ cạnh mặt · `person-box` người vào ô bo góc + `illustration` / `diagram` / thẻ chữ · `chapter` màn chương · `contents` mục lục tích luỹ · `progress` thanh tiến trình ý · `beside-person` mạch hình vẽ cạnh người, không thẻ — `components/layout.jsx`) · `illustration` / `diagram` toàn màn hình. Chữ trong thẻ viết gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó.
Cách viết và thời điểm dùng từng kiểu: xem `layout.md`.
- **`backgroundStyle: 'blurred-person' | 'grain'`** ở cảnh toàn màn hình — chỉ dùng khi đoạn đó không có người nói trên hình (`shared-rules.md` mục 4 "Hình"): nền là hình làm mờ hoặc nền hạt, thay cho nền tối mặc định. Người còn trên hình thì vẽ vào khoảng trống thật (`drawing`, mẫu `custom/stitch-line.jsx`).
- **`*từ*`** trong mọi chữ: một từ được nhấn bằng chữ `HEAD` đậm màu nhấn, gạch chân màu nhấn; tối đa một chỗ mỗi cụm.
- Mỗi khung **một tiêu điểm**; màu nhấn chỉ chiếm khoảng 10 % khung — kiểm ở khối dựng và kiểm tra (khối 17).
- **Không đặt hai cảnh cùng kiểu liền nhau** (`type` + `mode` / `variant`, ví dụ hai `layout` `side-card`): xen kiểu khác vào giữa. Việc đổi kiểu là để tránh đơn điệu, không phải để thêm kiểu mới; cả video vẫn chỉ xoay quanh vài kiểu hợp nội dung. Hai ý cùng loại liền nhau mà giữ cùng kiểu giúp người xem dễ theo dõi hơn thì giữ, ghi lý do một dòng ở `scene-plan.md`. Cảnh "vẽ tiếp" cùng mạch hình (`fromStep`) được nối liền nhau. `review-scenes.mjs` (khối 17) tự nhắc ở mức P2.

## 4. Điểm nhấn trên người — `emphasis`
Điểm nhấn kéo mắt người xem vào người đang nói, đè lên người nhưng không che mặt.
| Kiểu | props | Khi |
|---|---|---|
| Làm tối viền | `darken: true` | câu tâm tình / câu muốn người xem lặng lại nghe |
| Chữ nhấn cạnh mặt | `text: 'DÒNG 1\nDÒNG 2'` tối đa 4 chữ, trích lời, dòng cuối màu nhấn; `at` = giây bật | cụm then chốt người nói vừa thốt ra |
| Biểu tượng nhỏ cạnh mặt | `icon: '<tên>'`, `at` | vật / việc cụ thể, không cần cả màn minh hoạ |
Ví dụ: `{id: 'n1', type: 'emphasis', start: 37.4, end: 42.1, props: {text: 'NHẤC CHÂN LÊN', at: 39.9}}` — dài 2–5 s, không chồng lên cảnh khác.
Không che ai: `emphasis-position.py` (trong face-position.sh) ghi mọi người + người đang nói vào `faces.js`; emphasis.jsx đặt chữ hoặc biểu tượng vào khoảng trống sát người đang nói (`anchor` để bám theo người khác, ví dụ thẻ tên khách), co cỡ theo chỗ trống, khung dọc hẹp thì đặt dưới cằm.
**Không zoom vào hay zoom ra trên hình quay** (`shared-rules.md` mục 2 "Nhịp"; `zoom` trong scenes cũ bị bỏ qua). Đoạn chạm lằn ranh: không dùng điểm nhấn.

## 5. Cảnh minh hoạ `illustration` (`asset-library/illustration.jsx`, một bản cho mọi khung dựng)
Hình động minh hoạ ĐÚNG Ý đang nói + **nhãn ngắn** (tên riêng, con số hoặc cụm then chốt — trích lời), độ dài và mật độ theo nội dung. Phụ đề vẫn chạy.
| mode | Dùng khi người nói… | items |
|---|---|---|
| `single` | nêu một vật / việc / khái niệm | 1 biểu tượng |
| `flow` | nói nhân quả / các bước ("đi bộ → khoẻ → sống thọ") | 2–3, mũi tên nối, mỗi cái hiện đúng lúc nhắc |
| `versus` | so sánh nên / không nên, trước / sau | 2, `good: true/false` (tick xanh / dấu x đỏ) |
| `count` | nêu con số ("15 phút", "3 năm") | 1 biểu tượng + `counter: {to, at, unit}` — ĐÚNG con số người nói |
| `list` | liệt kê 3–5 thứ | 3–5 biểu tượng hiện dần (+ nhãn từng cái); 4–5 hình ở khung dọc tự xếp lưới 2 cột |

Viết ở đâu:
- 1 video / podcast (scenes.js): `{id: 'm1', type: 'illustration', start: 33.1, end: 37.0, props: {mode: 'count', items: [{icon: 'clock', at: 33.4}], counter: {to: 15, at: 33.6, unit: 'PHÚT'}, label: 'MỖI NGÀY'}}`
- Vlog (plan.json effects): `{"type": "illustration", "clip": "c3", "at": 82.0, "duration": 4, "mode": "flow", "items": [["footsteps", 82.5, "ĐI BỘ"], ["heart", 84.0, "SỐNG THỌ"]]}`
- Highlight / cut-list.js (OVERLAYS, giây timeline): `{type: 'illustration', start: sourceToTimeline(140.2), end: sourceToTimeline(144), mode: 'single', items: [{icon: 'brain', at: sourceToTimeline(140.5)}], label: 'BỘ NÃO'}`
Biểu tượng: `asset-library/icons.jsx` (thiếu thì vẽ thêm trên lưới 64×64 cùng kiểu nét; thêm ở thư viện thì cả 4 loại video đều có).

Tự động (lưới an toàn): lớp chữ kiểu cũ (kinetic, lower, listItem, pow, chips, location, nameCard…) nếu vẫn được viết thì khung dựng tự vẽ toàn màn hình khi lớp đó che người (độ dài theo nội dung); thẻ `card` / `action` bỏ câu trích dài (chỉ còn hình + nhãn `label`); tiêu đề ghim bị tắt. Muốn giữ lớp phủ ở một cảnh: chỉ định thủ công `place` (1 video) hoặc `keep: true` (ghép). Ưu tiên viết `illustration` / `emphasis` / `layout` hơn lớp chữ kiểu cũ.

## 6. Sơ đồ nói thay lời + ảnh khung bo góc (`diagram`, `asset-library/diagram.jsx`)
Khi câu nói có CẤU TRÚC, AI vẽ chính cấu trúc đó (mọi chữ trích từ lời):
| Câu nói có dạng | mode | Ví dụ |
|---|---|---|
| tầng bậc, số lượng giảm dần / tăng dần theo cấp | `layers` | "10.800 thành viên … 108 lãnh đạo … trưởng làng" |
| trong → ngoài, cá nhân → cộng đồng | `rings` | "nhìn vào bên trong … bên ngoài … sứ mệnh" |
| mốc thời gian, chặng đường | `timeline` | "năm 2016 hướng dẫn … gần đây gọi tên trainer … CCL Việt Nam" |
| so sánh độ lớn nhiều con số | `columns` | "thu nhập gấp 10 lần" |
| đếm phần trên tổng (đời người, tuần, ngày) | `grid` (`total`, `fillTo`) | "80 năm cuộc đời … 30 năm đi làm" |
| trước → sau, từ … thành … | `from-to` | "cộng đồng → nâng cấp thành làng" |
| xây dần từ gốc, tầng sau cần tầng trước ("bản thân → công việc → mối quan hệ") | `build-layers` (items từ DƯỚI lên) | "muốn lên tầng sau phải qua tầng trước" |
| một thứ giữ nguyên nhưng đổi trạng thái (nhấn vào sự đổi, không so sánh hai bên) | `state-change` (2 items; bỏ `icon` ở item sau = giữ hình) | "từ làm thay … thành dẫn đội" |
| quy trình 3–6 bước kể liền một mạch ("đầu tiên… rồi… cuối cùng") | `chain` (items `{at, label 1–3 chữ, icon?}`; bước đang nói sáng, bước cũ mờ) | "câu lệnh … viết code … chụp khung … ghép video" |
| việc đi từ người này sang người kia | `handoff` (items[0] bên giao, giữa = các việc `{icon, label, at}`, cuối = bên nhận) | "báo cáo tuần … xếp lịch … giao lại cho đội" |
| người / nơi / tổ chức có thật | `photo` (ảnh giấy phép mở hoặc ảnh David gửi, khung bo góc + nhãn + nguồn) | "CCL", "Hưng Yên", "Bác Hồ" |
`layers`, `columns` thêm `singlePoint: true` khi các mục được nói lần lượt: chỉ mục đang nói được sáng (nguyên lý Báo hiệu, `layout-design/selection-guide.md` bước 4b).
Ảnh (chỉ ảnh Việt Nam, `shared-rules.md` mục 4 "Hình"): tìm và tải bằng `openverse-image-library.py search/fetch` (giấy phép CC0 / PD / CC BY / CC BY-SA, được dùng thương mại) rồi chép vào `motion/public/images/`, ghi `credit` trên ảnh + `image-credits.txt` cho phần mô tả. Không có ảnh đúng (ảnh mơ hồ, sai nghĩa) thì dùng sơ đồ, không cố dùng ảnh; người nói nhắc đúng tên một tổ chức hay công cụ thì dùng logo theo luật logo khi nhắc tên (`shared-rules.md` mục 4 "Hình"). Podcast dài: ưu tiên `diagram` hơn `illustration`. Vlog (`plan.json` effects): `{"type": "diagram", "clip", "at", "duration", "mode", "label", "items": [{"at": giây clip, …}]}`.

## 7. Lên kịch bản cảnh (scenes.js)
1. Viết mạch hình + đường cảm xúc (mục 1–2), rồi viết `motion/src/scenes.js` từ transcript theo `../../edit-video-by-style/references/scene-design.md` (loại cảnh cho từng loại câu nói, props). `references/scene-example.js` là một kịch bản thật đã duyệt; đọc để nắm nhịp và cách gắn mốc. Ghi `$P/scene-plan.md`: bảng cảnh (thời gian, loại, nội dung, minh hoạ, cảm xúc, lý do bố cục).
2. Thẻ tiêu đề `hook` mở đầu: theo khối mở đầu (khối 06).
3. **Quét transcript tìm câu hành động** rồi đặt cảnh `action` `{icon, quote, quoteAt, doneAt}` ngay lúc nói (doneAt là lúc nói xong cụm việc). Câu hành động rơi vào 4 s cuối thì đặt màn hành động ngay trước màn chốt.
4. **Cảnh cuối luôn là màn chốt** (khối 08): `{id: 'closing', type: 'callToAction', start: <thời lượng − 4>, end: <thời lượng>, props: {text, kind}}`
   — `text` là nguyên văn câu David nói cuối video (thời lượng là `duration` trong projects.js; cảnh trước đó phải kết thúc trước mốc này).
5. Sau khi viết (và mỗi lần sửa mốc) scenes.js, chạy `zsh $SKILL/scripts/face-position.sh "$P"` (khối 05; lần đầu nhận diện khuôn mặt mất khoảng 1 phút cho mỗi 5 phút video). Đọc `checks/faces/placement.md`: cảnh không có chỗ tránh được **mặt + đầu + vai + ngực** thì script tự chuyển sang toàn màn hình.
   Muốn giữ lớp phủ: `place: {top: <px>, scale: 0.6}` hoặc `place: {full: false}` trong cảnh (thứ tự khoá: `id, type, start, end, place, props`). Cảnh toàn màn hình (`FULL`, gồm cả thẻ toàn cảnh) che hết hình nên không cần tránh. Khung ngang từ gốc dọc: lớp phủ nằm trong cột giữa bo góc; tư liệu ngang hoặc vuông dùng `sideClip` hoặc `wideClip`.
6. *Khung ngang từ gốc dọc* — viết thêm `SIDES` (mẫu trong scenes.js): `title` là chủ đề video ngắn gọn, `speaker`, `keywords` là từ khoá của ý đang nói (đổi theo từng đoạn khoảng 15–40 s, tối đa 3 từ, mốc là lúc bắt đầu ý), `points` là 5–9 ý chính theo thứ tự nói (tối đa 4 từ mỗi ý, mốc là lúc bắt đầu nói ý đó). Chữ lấy từ lời nói. Ô từ khoá tự ẩn khi thẻ hoặc chữ to chiếm ô; không chồng hai lớp phủ.

**Minh hoạ: biểu tượng vẽ (mặc định) hoặc ảnh** (luật ở `../../shared-rules.md` mục 4 "Hình"). Biểu tượng: `icon: '<tên>'` thay `photo` trong `montage` và `card job`. Không dùng ảnh kho vì hay lệch ngữ cảnh, lạc tông với nền, phải ghi nguồn và có thể lộ mặt người lạ. Không có ảnh tốt thì dùng biểu tượng + tên gọi đúng, không dùng ảnh tạm. David nói "không dùng ảnh" thì không dùng ảnh nào; David nói "thêm ảnh" thì tìm ảnh cho mọi thứ cụ thể.
Khi cần ảnh: viết `$P/images/search-keywords.json` (từ khoá tiếng Anh) rồi chạy:
```bash
python3 -I $SKILL/scripts/openverse-image-library.py search "$P" "$P/images/search-keywords.json"     # chạy nền, ~20 s/từ khoá
```
Xem từng `images/contact-sheet/<key>.jpg` (8 ảnh, đánh số 0–7 từ trái) và chọn. Loại bỏ: người nổi tiếng hoặc người dễ nhận ra ở bối cảnh nhạy cảm, logo thương hiệu nổi bật, hình vẽ clip-art lạc tông với ảnh chụp, ảnh mờ hoặc có chữ đè, ảnh không khớp nghĩa. Không có ảnh đạt thì thêm từ khoá khác vào search-keywords.json và chạy search lại (chỉ cho các key đó). Rồi chạy:
```bash
python3 -I $SKILL/scripts/openverse-image-library.py fetch "$P" "$P/images/chosen-images.json"
``` Ảnh được chép vào `motion/public/images/<key>.jpg`; dùng trong scenes.js qua `photo: '<key>.jpg'`.

**Giữ cảnh sau chữ cuối:** nói xong, chữ và hình ở lại thêm 1–2 giây (mặc định 1,5 giây) nếu không đè lên nội dung khác hoặc cảnh kế tiếp, không ẩn ngay (David xác nhận hai lần 01/12/2026). Hình hoặc chữ chạy theo lời không tắt ngay khi chữ cuối vừa hiện: cảnh kết thúc sớm nhất tại mốc phần tử cuối + 0,5 s hiện vào + `hold_after_seconds` (hồ sơ chung) + 0,3 s mờ ra (+`hold_per_word_seconds` cho mỗi chữ nhãn vượt quá 3), tối đa 6 s tính từ đầu cảnh, không lấn sang lớp kế tiếp hay màn chốt. Khung dựng TỰ kéo dài khi render (`asset-library/hold-scene.js`, dùng ở montage `show.jsx` + remotion `source.jsx`); người viết ghi `end` như thường, không tính thủ công. `keepEnd: true` tắt luật này cho lớp đó. Áp cho: illustration · diagram · action (tính từ `doneAt`) · chips · pow · listItem · kinetic · scene. Bị chặn bởi mức trần 6 s (phần tử cuối hiện sau giây thứ khoảng 4 của cảnh) thì dời `start`/`at` của cảnh muộn hơn để phần tử đầu hiện sát lúc nói.

## 8. Luật chuyển động (mã nguồn: `asset-library/motion.js` + `word-reveal.jsx`)
Chuyển động phải dẫn mắt tới ý đang nói, không để trang trí. Thành phần mới dùng hàm ở `motion.js`, không tự đặt easing riêng.
- **Đã vào là đứng yên:** không lơ lửng, không xoay vòng, không quầng sáng nhấp nháy lặp lại — đó là dấu hiệu "máy làm". Chuyển động liên tục chỉ giữ khi có nghĩa: sóng âm theo giọng, thanh thời gian, nút mời bấm ở màn kết. Tiêu đề hiện xong thì đứng yên tới lúc rời đi.
- **Easing theo vai trò:** vào là đuôi dài (`EASE.enter` exp-out) · zoom hoặc đẩy khung, đổi nền là `EASE.camera` (inOut) · ra là `EASE.exit` (tăng tốc). Ra ngắn hơn vào 40–50 % (vào 8 khung, ra 5 khung). Một kiểu cho mọi thứ là dấu hiệu "máy làm".
- **Kiểu vào theo ý của câu**, không để mọi cảnh cùng trồi lên: 1 hình thì phóng tại chỗ · nhân quả thì đi theo hướng đọc · so sánh thì hai phía tiến vào · danh sách thì trồi lên lần lượt.
- **Nối gối, so le:** phần sau bắt đầu khi phần trước xong 30–50 %; các từ cách nhau 60–120 ms, các mục danh sách cách nhau 40–80 ms.
- **Chữ hiện từng từ, không dịch chỗ** (`WordReveal`): `blur` (mờ 6 px sang nét, 0,13 s, cách khoảng 0,067 s) · `ink` (xám nhạt sang màu chữ) · `line` (cả dòng từ mờ sang nét). Kiểu đổi theo cảnh (`pickWordStyle(id)`), không để mọi cảnh đều mờ + trượt lên.
- **Chỉ vị trí và cỡ được nảy nhẹ** — lò xo theo ζ (`springConfig(zeta)`): 0,7–0,85 cho tông sang trọng, 0,4–0,6 cho tông vui. Độ mờ và màu không nảy. Phản hồi một lần thì được (bên nhận đón việc), lặp lại thì không.
- **Thoát:** mờ nhoè + tan 0,13–0,25 s, ngắn hơn lúc vào; khung toàn màn hình vào bằng mờ nhoè sang nét (`enterExit`).
- **Giữ đủ đọc:** 0,5 s + 0,3 s mỗi từ (`readingTime`); câu cuối video ít nhất 2 s.
- **Vào cảnh qua một vật trên màn hình khi có thể** (việc bay sang bên nhận, màu tràn từ vật ra), không mờ chồng cả khung.
- **Chuyển cảnh có nguyên do, 3–5 kiểu một video:** tối nhẹ khoảng 40 % trong 3 khung trước cắt cứng · đổi trên cùng nền (mờ ra 8 px rồi mờ vào) · màu tràn nền · vật trên màn hình lớn dần thành cảnh sau. Tối đa một phần ba số điểm nối là cắt cứng.
- Không cắt theo nhịp nhạc (video của David đi theo lời).
- **Kiểm dấu hiệu "máy làm" khi xem ảnh chụp thử:** che chữ đi, hình còn kể được ý không; mọi cảnh có kiểu vào giống nhau không; có gì còn trôi hoặc phóng sau khi đã vào không.
