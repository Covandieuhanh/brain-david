---
description: "Tự chọn cách trình bày: đi từ yêu cầu người dùng, số đo, loại nội dung tới bố cục nền, thẩm mỹ, lớp thông tin, rồi từng đoạn đi từ cái khó tới nguyên lý rồi cách thể hiện trong kho."
---

# Tự chọn cách trình bày — lập luận từ nội dung rồi chọn trong kho

**Đọc trước:** [viewer-needs.md](viewer-needs.md) (cách nghĩ: từ loại nội dung tới cái khó rồi tới nguyên lý). File này là các bước làm và **kho cách thể hiện** xếp theo nguyên lý. Kho (`layout.md`, khối cảnh minh hoạ (khối 07), `asset-library/`) là danh mục lựa chọn; người dựng (AI nào cũng được) tự chọn, không hỏi, ghi lý do vào `scene-plan.md` (mục **Chẩn đoán**) để David sửa ở bản cuối.

Hướng dẫn này áp dụng cho mọi skill dựng (`edit-video-by-style`, `edit-podcast`, `cut-highlights`) và **mọi mẫu** (1 video, ghép, podcast). Bước này chạy
**ngay sau chép lời và làm sạch, trước kế hoạch cảnh**.

## Bước 0 — Nguyên tắc: mọi lựa chọn tự thiết lập theo nội dung nguồn

- **Không chép kịch bản, kiểu trình bày của tập trước** làm điểm xuất phát. Mỗi tài nguyên được làm lại từ đầu. Người dựng chép được phần kỹ thuật (mẫu, hàm, chữ ký nhận diện), không chép lựa chọn (kiểu cảnh, nền, nhịp, nhạc).
- **Chỉ chọn trong kho đã duyệt, không đổi thẩm mỹ từng cảnh** (luật bộ nhận diện chung ở `../asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"):
  mọi hiệu ứng trong kho có bố cục và chuyển động học từ hình mẫu, vẽ theo bộ nhận diện chung David đã duyệt (màu, font, nét, bo góc, bóng, nền; nguồn gốc từ kênh Sang Huỳnh). Trạng thái căn cứ của từng nguồn ghi ở mục "Học thêm thì thêm ở đây". Hiệu ứng tự chế nằm ở `archived-effects.json`, không chọn.
  Giá trị của người dựng là phân tích nội dung rồi chọn hiệu ứng hợp nhất trong kho (lập luận ở `viewer-needs.md`, ghi lý do); nội dung không có hiệu ứng mẫu hợp thì giữ người và phụ đề. Bảng chọn nhanh theo dạng nội dung:
  danh sách ý → thẻ cạnh mặt hiện từng dòng (đoạn dài: người vào ô + thẻ chữ) · ý cũ đổi thành ý mới → thẻ cạnh mặt gạch chữ · một con số → số vang · hai vế đối chiếu có hình → hai thẻ lần lượt tiết lộ · liệt kê có đánh số hoặc "trong video này" → mục lục tích luỹ · các ý theo thứ tự → thanh tiến trình · câu trích đắt → câu then chốt hộp trắng · tự giới thiệu tên → thẻ tên · lời chào cuối → thẻ chào · một gốc với nhiều trường hợp ("khi buồn… khi vui… khi không làm gì") → sơ đồ trục và nút (`HubNodes`) · một điểm xuất phát rồi chọn một hướng → toả nhánh (`BranchOut`) · con số có đơn vị hoặc mức đo ("4 phút mỗi ngày") → thẻ đo (`MeterCard`) · một điều nhỏ hoặc một con số nhỏ cần nhớ ("một hành vi nhỏ") → con dấu số (`StampNumber`) · hai thời kỳ hoặc ví von hai vế ("bộ não giống cơ bắp") → hai thẻ (`TwoCards`) hoặc trên dưới (`top-bottom`) · hai đầu vào thành một kết quả → hội tụ (`GatherIn`) · ba mục cùng cấp có hình → hàng thẻ (`CardRow`) · các bước nối nhau → chuỗi (`diagram chain`). Bảng 4c là bảng đầy đủ.
- **Đa dạng theo nội dung, không theo chỉ tiêu** (David 05/12/2026: "học nhiều thì cần áp dụng được cho các nội dung … hiệu ứng và motion cần đa dạng"): mỗi ý đi qua bảng 4c để tìm kiểu khớp dạng câu nhất. Kiểu đã duyệt có tín hiệu trong lời mà không dùng thì phải ghi lý do; không thêm cảnh chỉ để đủ số kiểu. Video cũng là mẫu để David bán giải pháp dựng video, nên kho đã học phải được dùng ở mọi ý hợp.
- **Tránh người chỉ áp dụng cho hình hiện cùng người:** thẻ, nhãn, sơ đồ đặt cạnh người phải tránh mặt và thân. Cảnh toàn màn hình thay hẳn hình người trong vài giây nên không vướng luật tránh người; chọn toàn màn hình khi ý cần nhìn rõ (sơ đồ nhiều nút, hai vế đối chiếu, mức đo). Không lấy "giữ mặt" làm lý do bỏ một kiểu khớp nội dung; chỉ cần người xuất hiện xen giữa các cảnh toàn màn hình, vì đây là kênh giọng thật của David.
- **Công cụ chặn trước render** (`review-scenes.mjs`, chạy tự động trong `render-layers.mjs`), chi tiết ở bước 5.
- **Một khuôn dựng duy nhất** (`remotion-template`, `shared-rules.md` mục 8 "Quy trình chung"): mọi video (bản dài, clip nổi bật, vlog ghép, podcast) dùng chung một quy trình dựng và đủ kho hiệu ứng; chỉ khác tham số:

| Tham số | Đặt ở đâu |
|---|---|
| khung dọc hay ngang | theo nguồn; đổi khung bằng bước đổi khung (`analyze-reframe.sh`, `reframe-plan.py`) |
| thời lượng dài hay ngắn | hồ sơ tham số tự đọc từ thời lượng |
| số đoạn ghép nhiều hay ít | `create-video.sh <tên ngắn> <danh sách đoạn .tsv>` nối các đoạn thành một nguồn |
| nguồn có hình người nói hay chỉ có tiếng | nguồn chỉ có tiếng thì `create-video.sh` mở sân khấu podcast |

Kho đã duyệt (chọn được cho video mới): `layout` (side-card, beside-person, person-box, chapter, contents, progress, top-bottom, circle-box, right-or-wrong), `diagram`, `illustration`, `card`, `NOTES`, `CHAPTERS`, cảnh tự vẽ `drawing` (`StitchLine` chỉ còn thẻ tên `nameTag` và câu then chốt `quote`; `BranchOut`, `GatherIn`, `BigNumber`, `Spotlight`, `TypedPrompt`, `CardRow`, `TwoCards`, `GreetingCard`, `PersonCards`, `DarkColumn`, `HubNodes`, `MeterCard`, `StampNumber`). Kiểu tự chế chưa có mẫu nằm ở `archived-effects.json`, `check-effects-have-models.py` chặn.

## Bước 0b — Yêu cầu của người dùng (`request.md`, `added-images/`)

Thư mục dự án có sẵn (tạo bởi `create-video.sh`):
- **`request.md`** — người dùng viết hoặc dán lời nói tự do: muốn hiệu ứng gì, đoạn nào, giống video nào, bỏ gì.
- **`added-images/`** — ảnh người dùng đặt vào: tên bắt đầu `mau-` là **ảnh mẫu** (kiểu muốn học theo); còn lại là **ảnh chèn** vào video.

Cách làm:
1. **Thứ tự ưu tiên:** luật bắt buộc (`viewer-needs.md` mục 0 "Thứ tự suy nghĩ") > yêu cầu người dùng > tự chọn. Yêu cầu trái luật bắt buộc thì người dựng không làm và ghi lý do.
2. **Ảnh mẫu:** người dựng xem ảnh, gọi tên cái khó mà ảnh đó giải (nguyên lý), rồi chọn cách thể hiện gần nhất trong kho; kho không có thì tự vẽ (`drawing`)
   và ghi `can-code.md`. Từ ảnh mẫu chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp; màu, font, nét, bo góc, bóng, nền theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho"). Hiệu ứng mới phải viết lại một lần trong kho, chụp ảnh thử khung dọc và ngang, David duyệt rồi mới dùng.
   Góp ý của David về bố cục, chuyển động, nhịp của phần đã học từ hình mẫu là bản cải tiến và được ưu tiên hơn hình mẫu (`skills/working-standards.md` mục 0 "Khi hai điều ngược nhau", ý 7). Góp ý đang áp dụng: hình ảnh và đoạn video chèn lên video gốc luôn nằm trong khung bo tròn bốn góc, cách mép khung hình một khoảng nhỏ (`layout.md`, mục "Khung bo tròn cho hình chèn").
3. **Ảnh chèn:** người dựng chép vào `motion/public/images/`, dùng qua `photo: '<tên>'` (`diagram photo`, `right-or-wrong`, `top-bottom`, `circle-box`…) đúng lúc lời nói nhắc tới.
4. Người dựng ghi vào Chẩn đoán: `Yêu cầu: <tóm tắt> → làm ở <cảnh> · bỏ <…> vì <…>` (yêu cầu trống thì `Yêu cầu: không`).

## Bước 1 — Đo (bằng công cụ) và nhìn

```bash
python3 -I $SKILL/scripts/diagnosis.py "$P"    # → checks/diagnosis.md (số đo + gợi ý) + checks/diagnosis.jpg (6 khung gốc)
```
Script đo: khung, độ dài, **mật độ lời** (chữ/phút), **số chỗ liệt kê / bước / con số**, số câu hỏi, tỉ lệ lặng. Người dựng **xem `diagnosis.jpg`** và trả lời 4 câu: (1) có thấy rõ mặt người nói không, mặt chiếm bao nhiêu khung; (2) chủ thể cần xem là gì (người, màn hình điện thoại / laptop, bảng, sản phẩm, cảnh); (3) quanh chủ thể có **chi tiết thừa** không (bàn, tường, đồ vật, mép khung lộn xộn);
(4) máy quay đứng yên hay di chuyển.

## Bước 1b — Loại nội dung cả video

Người dựng đọc bản chép lời và số đo rồi chọn loại ở `viewer-needs.md` mục 1 (có thể kết hợp hai loại). Loại quyết định người xem cần gì là chính, mức dày hình, nhịp, nhạc cho bước 2b–4. Người dựng ghi `Loại: <tên> vì <dấu hiệu> · cần chính: <…>`.

## Bước 2 — Chọn bố cục nền (hình gốc quyết định nền)

| Dấu hiệu hình gốc | Bố cục nền | Cách làm |
|---|---|---|
| Người nói trước camera, người **chiếm phần lớn khung** (selfie dọc, cận mặt), hoặc kể chuyện / cảm xúc | **giữ khung gốc** | — |
| **Video chia sẻ kiến thức, thông tin** (lời có lý do, liệt kê, khái niệm) mà người **chiếm < khoảng 50 % khung (ngưỡng riêng cho người)** (ngồi xa máy quay, hai bên là tường / phòng trống) | **khung chủ thể quanh người** và phần còn lại cho **bảng thông tin** (`NOTES`) và cảnh, ảnh cạnh người | `subject-frame.py` (vùng là người, gồm cả tay khi người nói cử động tay) |
| Chủ thể là **màn hình** (điện thoại, laptop, máy tính bảng), **vật**, **bảng** — chiếm < khoảng 60 % khung (ngưỡng riêng cho màn hình, vật, bảng; khác ngưỡng của người ở hàng trên), hoặc quanh có chi tiết thừa | **khung chủ thể**: tách chủ thể thành khung bo góc trên nền kênh; phần còn lại cho bảng ghi chú, phụ đề, cảnh | `subject-frame.py grid` → đọc toạ độ → `checks/frames.json` → `apply` (khối 04) |
| Người nhỏ trong khung rộng, nền có chi tiết thừa, nhưng cần thấy người | khung chủ thể quanh người (ô dọc hoặc ngang) | như trên, vùng là người |
| Gốc dọc, xuất ngang | Claude tự phối theo nội dung (`set-output.py pillar` + `SIDES` kiểu nền mờ hoặc nền kênh, `sideClip`, `wideClip`); hình ghép chồng đặt trong khung bo tròn góc | khối khung hình (khối 04) |
| Gốc ngang, xuất dọc (chỉ khi David nói rõ) | reframe bám người nói | khối khung hình (khối 04) |
| Chỉ có tiếng | sân khấu podcast | `edit-podcast` |

**Không dùng "cắt khung 16:9 rồi phóng" để bỏ chi tiết thừa**: chi tiết thừa vẫn còn quanh chủ thể (khối 04). Cắt rồi phóng chỉ để chỉnh mép khung.

## Bước 2b — Biến thể của bộ nhận diện

Màu, font, nét, bo góc, bóng, nền của mọi cảnh theo bộ nhận diện chung lấy từ hình mẫu Sang Huỳnh (`../asset-library/shared-identity.md` mục 0 "Một bộ nhận diện cho cả kho").
Biến thể sáng hay tối do bảng `THEME_OF` trong `asset-library/design-tokens.js` cố định theo loại cảnh; loại không có trong bảng dùng bộ tối `channel`.
AI không đổi biến thể, không đặt `theme` riêng cho từng cảnh. `backgroundStyle: 'grain'` là nền giấy sáng có hạt của Sang Huỳnh (biến thể `sang-huynh-light`).

Phần AI chọn theo nội dung ở bước này chỉ là chuyển cảnh và nhạc (tham khảo loại nội dung ở bước 1b và `diagnosis.md` mục "Tín hiệu thẩm mỹ"):
- Kiến thức, giải thích, công nghệ, quy trình: đổi trên cùng nền, vật lớn dần thành cảnh sau; nhạc `knowledge`.
- Kể chuyện đời, cảm xúc, tâm sự: tối dần, không chớp trắng (`TONE 'calm'`); nhạc `heartfelt` hoặc `meaningful`.
- Trò chuyện 1:1, hội thoại: cắt cứng giấu điểm nối; nhạc theo cảm xúc chủ đạo.
- Vui, năng lượng, mẹo nhanh: chớp, đẩy nhanh (`TONE 'lively'`); nhạc `joyful`.

Ghi vào mục Chẩn đoán (công cụ kiểm tìm nhãn "Thẩm mỹ:"): `Thẩm mỹ: biến thể theo THEME_OF · chuyển cảnh … · nhạc … vì …`.

Mỗi cảnh nội dung đã chọn cần một dòng trong mục Chẩn đoán:

```text
- quy-trinh-ba-buoc · Lựa chọn: diagram:chain · Ứng viên khác: layout:progress · Vì sao chọn: ba bước nối nhau, mỗi bước hiện đúng khi được nhắc
```

`Lựa chọn` là mã thực tế trong phần **Cách thể hiện trong mã** của `checks/scene-review.md` (ví dụ `StitchLine:nameTag`, `layout:side-card`, `diagram:chain`). Khi đổi cảnh phải cập nhật lý do và nguồn. Bộ soát đối chiếu mã khi kế hoạch đã ghi lựa chọn cụ thể. Xem bản thử ở tỷ lệ phát hành để xác nhận các lựa chọn có thật trên hình, đúng lời, có một điểm nhìn và không che chủ thể. Bộ soát tự so kiểu cảnh với ba tập gần nhất (bước 5); người dựng không mở tập cũ làm điểm xuất phát.

Tiếng nhẹ (`props.soundEffects`: `ting` lúc thẻ / chữ lớn hiện, `rewind` lúc nối cảnh) chỉ ở chỗ hình thật sự đổi. Người dựng ghi ở Chẩn đoán dòng `Nguồn kho: <cảnh> ← <nguồn, mã ca>; …` và thêm nguồn vào chú thích từng cảnh trong `scenes.js`.
Trước khi xuất, xem liên tiếp các đoạn nhấn ở kích thước phát hành. Nhãn chữ, nhãn biểu tượng và thẻ cạnh người có cùng bố cục phải được xem như cùng một nhóm. Nếu một nhóm chiếm phần lớn cảnh nhấn, tìm một ý có thể kể bằng cách khác trong kho và thử trên đúng khung gốc. Không đổi cảnh chỉ để đủ số. Cách đã học mà kho chưa có code thì người dựng viết thêm vào `custom/` (mẫu dùng lại), không thay bằng kiểu quen thuộc.

| Nguyên lý | Câu nói / hình có dạng | Cách thể hiện có sẵn | Nơi (khi có khung chủ thể / bảng) |
|---|---|---|---|
| Lời kèm hình | một vật / việc / khái niệm | `illustration single` · chữ nhấn `emphasis` | cạnh chủ thể (`beside-person`) |
| Lời kèm hình | nhân quả, các bước 2–3 | `illustration flow` | cạnh chủ thể (`beside-person`) |
| Lời kèm hình | một con số người nói | `illustration count` | thẻ số cạnh người hoặc vật |
| Lời kèm hình | tầng bậc / cấp | `diagram layers` · `build-layers` (tầng sau cần tầng trước) | cạnh hình gốc hoặc chia khung |
| Lời kèm hình | trong → ngoài | `diagram rings` | cạnh hình gốc hoặc chia khung |
| Lời kèm hình | mốc thời gian | `diagram timeline` | cạnh hình gốc hoặc chia khung |
| Lời kèm hình | so độ lớn nhiều con số | `diagram columns` | cạnh hình gốc hoặc chia khung |
| Lời kèm hình | phần trên tổng, khi người xem cần thấy tỉ lệ (chỉ cần nhớ con số thì thẻ chữ, nguyên lý Báo hiệu, trường hợp 9 của `solved-cases.md`) | `diagram grid` | cạnh hình gốc hoặc chia khung |
| Lời kèm hình | từ … thành … | `diagram from-to` · `state-change` | cạnh hình gốc hoặc chia khung |
| Lời kèm hình | việc đi từ người này sang người kia | `diagram handoff` | cạnh hình gốc hoặc chia khung |
| Chia đoạn | quy trình 3–6 bước kể liền một mạch ("đầu tiên… rồi… cuối cùng") | `diagram chain` (bước hiện theo lời, dây có chấm chạy, bước đang nói sáng) | cạnh hình gốc; dọc giải thích dài → `person-box` `personAtBottom` + `chain` |
| Chia đoạn | quy trình nhiều bước, vẽ tiếp qua nhiều cảnh | `beside-person` + `fromStep` / `visual-thread.js` | cạnh chủ thể |
| Chia đoạn | liệt kê 3–5 thứ | `illustration list` · `side-card` (giữ người) · thêm vào bảng ghi chú | cạnh chủ thể |
| Chia đoạn | ít nhất 2 cặp "đừng… hãy…" / "sai… đúng…" / "thay vì… thì…" nối nhau | `layout right-or-wrong` (một cặp lẻ → `illustration versus`) | dọc: khung trên, người dưới · ngang: cạnh người |
| Báo hiệu | lời đếm "thứ nhất / yếu tố 1…" ít nhất 3 mục, mỗi mục ít nhất khoảng 5 s | `side-card` + `number` (hoặc `progress`) | cạnh người |
| Báo hiệu | cụm phụ đề có con số / một chữ quyết định nghĩa (video dọc ngắn) | `highlights: ['^từ']` — tối đa một chỗ mỗi dòng | phụ đề |
| Báo hiệu | đổi ý ("không phải A, mà là B") | `side-card` có gạch chữ | cạnh chủ thể |
| Báo hiệu | phỏng vấn / lời chứng, có người hỏi | `StitchLine` `nameTag` (thẻ tên · vai trò) | dưới mặt |
| Báo hiệu · Cảm xúc | câu then chốt, điểm chốt cảm xúc, đỉnh cảm xúc | `StitchLine` `quote` (câu then chốt) · `side-card` chữ to | trên người / cạnh |
| Gần chỗ | so sánh nên / không nên, trước / sau | `illustration versus` · trước/sau | cạnh hình gốc hoặc chia khung |
| Gần chỗ | có hai nguồn hình cùng lúc (ảnh trước và video sau, bản gốc và kết quả) | `layout top-bottom` (`keepCaptions: true`) | toàn màn hình |
| Mặt người nói | giải thích dài vẫn cần thấy người | `person-box` (người vào ô); khung dọc: `personAtBottom: true` (hình nửa trên, người nửa dưới) | — |
| Mặt người nói · Lời kèm hình | lời tả chi tiết một thứ cần nhìn kỹ (một bộ phận, sản phẩm, màn hình) ít nhất khoảng 4 s, có ảnh / hình vẽ đúng thứ đó | `layout circle-box` | toàn màn hình, người ô tròn |
| Tin | người / nơi / tổ chức có thật | `diagram photo` | cạnh hoặc toàn |
| Giữ chú ý | video giới thiệu một thành quả có bản gốc / quá trình | **kết quả trước, cách làm sau**: cảnh thành quả lên đầu, hiện bản gốc sau | thứ tự cảnh |
| Lời kèm hình | một điểm xuất phát, nhiều hướng, rồi chọn một ("ngó bên này, bên kia… người chọn lúc đầu") | `drawing` `BranchOut` | toàn màn hình |
| Lời kèm hình | hai đầu vào cùng tạo một kết quả | `drawing` `GatherIn` · `drawing` `PersonCards` (khi một bước là chính hình người nói) | toàn màn hình |
| Báo hiệu | một con số quyết định nghĩa, có người nói ("thiếu mất 0,4 điểm") | `drawing` `BigNumber` | thẻ trái, người nửa phải |
| Báo hiệu · Đúng lúc | quay màn hình, nói đúng nút / đường dẫn đang hiện; đọc câu lệnh gửi AI | `drawing` `Spotlight` · `drawing` `TypedPrompt` | trên hình màn hình |
| Chia đoạn | 3 mục cùng cấp, mỗi mục có hình thật | `drawing` `CardRow` (toàn màn hình) · `drawing` `DarkColumn` (giữ người) | toàn màn hình / cạnh người |
| Gần chỗ | hai cách / hai thời kỳ cùng một việc ("ngày trước… ngày hôm nay…") | `drawing` `TwoCards` | toàn màn hình |
| Giọng trò chuyện | câu chào, câu hẹn gặp lại cuối video | `drawing` `GreetingCard` | cạnh người |
| Lời kèm hình · Chia đoạn | một gốc với 3–6 trường hợp hoặc thành phần nói liền nhau ("khi gặp vấn đề… khi buồn… khi vui… khi không làm gì") | `drawing` `HubNodes` (trục giữa, nút hiện theo lời, mẫu "Mỗi ngày một AI") | toàn màn hình |
| Báo hiệu | con số có đơn vị, mức đo, thời lượng ("4 phút mỗi ngày", "tăng 30 %") | `drawing` `MeterCard` (thẻ đo có thanh chạy, chip cảnh báo tuỳ chọn, mẫu "Mỗi ngày một AI") | toàn màn hình hoặc cạnh người |
| Báo hiệu | một điều nhỏ hoặc một con số nhỏ cần nhớ ("một hành vi nhỏ", "chỉ một bước") | `drawing` `StampNumber` (con số đóng dấu kèm nhãn, mẫu "Mỗi ngày một AI") | toàn màn hình hoặc cạnh người |
| Chia đoạn | ít nhất 3 mục cùng loại được xếp nhóm hoặc chấm điểm ("cuốn này bỏ qua, cuốn này nên đọc") | bảng cộng dồn: `NOTES` hoặc `layout progress` (mẫu Mrwhosetheboss) | dọc: bảng ở phần trên, người dưới |
| Báo hiệu | tên riêng hoặc con số người xem cần nhớ, người nói vẫn trên hình | `side-card` chữ ngắn, thẻ sau chồng thẻ trước (mẫu Humphrey Yang) | cạnh đầu, trên phụ đề |
| Tin | dẫn lời một người hoặc tổ chức có thật | `drawing` `StitchLine` câu then chốt (mẫu The Diary Of A CEO) | giữa khung |
| Tin · Đúng lúc | quay màn hình qua nhiều bước, nói đúng chữ đang hiện | `drawing` `Spotlight` khung đúng chỗ + nhãn bước ở trên (mẫu Duy Thẩm) | trên hình màn hình |
| Lời kèm hình | ít nhất 2 con số nối bằng phép tính · so đếm được (12/12) · 2–4 số cùng đơn vị · gom ba thành một · hai chặng · số đổi theo thời gian | đã có mẫu (Humphrey Yang, Jeff Su, Mark Tilbury) nhưng `card`, `diagram` chưa viết lại theo số đo: công cụ kiểm tra chặn; video này dùng `drawing BigNumber` cho một con số, `drawing GatherIn` cho hai đầu vào, hoặc người và phụ đề | — |
| bất kỳ | ý riêng không kiểu nào khớp | cảnh tự vẽ `drawing` theo đúng nguyên lý (khối 07 mục 1) | tuỳ |

**Có khung chủ thể và bảng ghi chú:** cảnh **cạnh chủ thể** (thay chỗ bảng trong vài giây) hợp ý ngắn nói kèm người; cảnh toàn màn hình hợp ý cần nhìn rõ (sơ đồ nhiều nút, đối chiếu, mức đo). Chọn theo dạng ý, không theo việc giữ mặt. **Lời có dạng rõ mà không kiểu nào khớp** thì xem `layout.md` cột "chưa code"; hợp thì ghi vào `can-code.md` (hàng đợi làm code), video này dùng `drawing` hoặc kiểu gần nhất. Ảnh từng kiểu: `layout.md` mục "Ảnh mẫu".

### Gắn chuyển động với lời và hình

**Nhịp xuất hiện mặc định:** theo bộ luật chuyển động ở đầu `asset-library/motion.js` (số đo bảy hình mẫu: `reference-sources/motion-measurements-2026-12-06.md`). Hình hiện đặc trong 2 khung rồi trượt ngắn, bật nhỏ hoặc vẽ nét; không hiện mờ dần, không nhoè. Hình vào trước từ khoá 2 khung, danh sách so le 4 khung, ra nhanh hơn vào. Các lớp bắt đầu ở mốc riêng. Kiểm bản thử để chắc rằng lớp cũ đứng ổn định, phần mới đọc được đúng lúc và chuyển động không làm nhòe hình quay.

Khi chọn kiểu trong kho, đọc hàng cấu tạo của phiếu học và thiết lập từng chi tiết phù hợp với cảnh. Gắn mỗi thay đổi có ý nghĩa với một cụm lời, một động tác hoặc một điểm cắt. Hiệu ứng có nhiều nhịp, như thu hình rồi hiện hai con số, dùng mốc riêng cho từng nhịp.

Với nhịp theo lời, dùng bản SRT từng từ thuộc chính video đã làm sạch. Khi nguồn hình và bản chép lời có thể thuộc hai bản cắt khác nhau, trích tiếng từ chính tệp sẽ ghép, cùng điểm vào và điểm ra, rồi chép lại đoạn đó. So các cụm đầu, giữa và cuối với tiếng sẽ xuất trước khi dùng SRT cũ. Giữ hình gốc toàn khung ở câu giới thiệu toàn cảnh. Khi lời chuyển sang chi tiết mới khoanh hoặc phóng chi tiết. Giữ sơ đồ ở góc nhìn rộng khi cần theo dõi nhiều nhánh cùng lúc. Nghe đối chiếu cụm quan trọng với tiếng gốc. Chạy `node timestamps-from-speech.mjs word-timestamps.srt timestamp-request.json` từ thư mục script. JSON có `fps` và mảng `timestamps`, mỗi mục ghi `phrase`, `fromSeconds`, `toSeconds`, tùy chọn `edge` là `start` hoặc `end`, và `offset` nếu dựng trích đoạn. Dùng `at` từ kết quả trong mã hiệu ứng. Cụm trùng hoặc không thấy phải được phân giải bằng đoạn hẹp hơn hoặc kiểm lại lời.

Dự án không có bản làm sạch (giữ trọn video, có mở đầu đại diện hoặc intro chèn trước nội dung chính) thì tạo bản mốc chữ theo trục bản cuối từ phụ đề đã khớp tiếng bằng `python3 -I scripts/captions-to-word-timestamps.py <thư mục dự án>`; không dùng mốc chữ của bản chép lời gốc vì bản đó có thể lệch vài giây so với tiếng. Trước khi xuất, chạy `python3 -I scripts/match-text-to-speech.py motion/src/scenes.js checks/cleanup/word-timestamps.srt` (thêm `--fix` để dời mốc về trước lời 0,4 giây): công cụ dò mọi chữ trên hình có `at`, báo chữ hiện sớm hơn lời quá 1 giây hoặc trễ hơn lời quá 0,2 giây (luật nhịp hiện: chữ và hình hiện ngay khi bắt đầu câu, được sớm tới 1 giây; `--fix` dời về trước lời 0,4 giây), và chặn chữ ghép từ các chữ rời rạc trong lời (cụm chữ phải liền mạch trong lời nói). Theo luật video đúng lời David, chữ đồ hoạ được viết gọn khi cần: mục đó khai `"sourceSpeech": "<câu nguyên văn David nói ở đoạn đó>"`, công cụ lấy mốc theo câu nguồn và in cặp "chữ viết gọn ↔ câu nguồn" để người dựng soát chữ trọn ý, đọc riêng vẫn hiểu, không thêm ý. Mốc chữ đặt theo đầu câu chứa ý, nên `sourceSpeech` là cả câu tính từ chữ đầu câu, không chỉ cụm có từ khoá. Chữ phụ có mốc riêng (`subtext` với `subtextAt`) khai câu nguồn riêng bằng `subtextSourceSpeech`. Mốc theo cử chỉ hay hình, hoặc mục nhắc lại phần đã nói trước đó làm bối cảnh, thì khai `"matchesSpeech": false` ở mục đó. Cảnh có thể khai báo thêm `speechMarks` ở cấp cảnh với cùng dữ liệu và trường `field` trỏ tới mốc dùng thật, ví dụ `props.items.0.at`. Bộ soát đối chiếu với `checks/cleanup/word-timestamps.srt` và chặn nếu lệch khung. Nhịp theo cử chỉ hoặc hình dùng mốc khung từ video. Sau khi ghép, xem điểm kích hoạt và nghe lại ở tốc độ thường. Độ khớp với tiếng phụ thuộc vào độ đúng của bản mốc từ, nên kiểm cụm quan trọng bằng tai.

## Bước 5 — Công cụ kiểm chặn trước render (`review-scenes.mjs`)

- **Hiệu ứng có mẫu:** `python3 -I scripts/check-effects-have-models.py <scenes.js>` phải báo 0 hiệu ứng tự chế không có mẫu và 0 `theme` ngoài ba biến thể `channel`, `sang-huynh-light`, `sang-huynh-card`.

- **P0:** lỗi triển khai như phần tử nằm ngoài cảnh, ảnh được gọi bị thiếu, kiểu đã biết lỗi ở khung đang xuất, hoặc mã cảnh lệch lựa chọn đã ghi.
- **Đa dạng theo nội dung:** bộ soát so kiểu cảnh với ba tập gần nhất trong `~/Movies/videos` (đổi nơi bằng biến `SCENE_COMPARISON_DIRECTORY`). Khi ít nhất 70 % kiểu trùng một tập cũ mà lời còn khớp tín hiệu của kiểu đã duyệt chưa dùng, lệnh xuất chính thức bị chặn (P0). Nội dung thật sự cần đúng cách cũ thì ghi dòng `Lặp có chủ đích: <vì sao>` trong `scene-plan.md`. Một kiểu chiếm hơn một phần ba cảnh nội dung (từ 6 cảnh trở lên) thì nhắc P1.
- **P1/P2:** gợi ý rà soát bản thử, gồm khả năng đọc và cảnh tác động lên hình gốc. Mật độ hiệu ứng và số phương án thẩm mỹ do người dựng quyết định theo nội dung.

Gặp P0 thì người dựng sửa kế hoạch hoặc đổi kiểu theo bước 4, không thử render.

## Ghi vào scene-plan.md (thư mục dự án, cạnh `motion/`)

```
## Chẩn đoán (layout-design/selection-guide.md)
Yêu cầu: <tóm tắt request.md + added-images/ → làm ở đâu · bỏ gì vì sao> | không
Khuôn: <1 video / ghép / podcast> vì <Y>
Loại: <tên> vì <dấu hiệu> · cần chính: <hiểu / nhớ / tin / cảm>
Hình: <4 câu trả lời> → bố cục nền: <X> vì <Y>
Nội dung: <số đo> → lớp thông tin: <X> vì <Y>
Thẩm mỹ: biến thể theo THEME_OF · chuyển cảnh … · nhạc … vì …
Tiết chế: <số> ý cần hình / <tổng ý> · bỏ hình ở … vì dễ hiểu khi nghe
<kiểu học mới>: <dấu hiệu>      (right-or-wrong / top-bottom / circle-box / number — khi dùng)

- <id cảnh> · Cần: <nguyên lý> · Vì: <cái khó của người xem> · Làm: <cách thể hiện>
```
Bảng ý và cảnh tương ứng (mốc · câu nguyên văn · dạng câu · cảnh) đặt ngay dưới, là nguồn để viết `scenes.js` / `cut-list.js`.

## Học thêm thì thêm ở đây

Việc học thêm làm theo `README.md` mục 4: mỗi cách mới thêm một dòng vào bảng 4c dưới đúng nguyên lý. Cách không có dòng ở bảng 4c thì không bao giờ được chọn.

Chấm lại hình mẫu ngày 06/12/2026 theo kết quả của chính sản phẩm (`knowledge-base/role-models/README.md` điểm 8): video ngắn của Ali Abdaal, Alex Hormozi, Matt Wolfe, Cường Mê AI có lượt xem thấp hơn một nửa trung vị nhóm, và các video của kênh Sang Huỳnh có kết quả thấp (video ngắn trung vị khoảng 390 lượt), nên không còn là căn cứ. Các kiểu trong kho học từ các kênh đó vẫn giữ vì David đã duyệt; mỗi kiểu chỉ được ghi là có căn cứ khi tìm thấy một video có kết quả cao dùng kiểu đó (danh sách giữ lại ở `knowledge-base/role-models/2-video-content.md`, mục minh hoạ video dọc).
