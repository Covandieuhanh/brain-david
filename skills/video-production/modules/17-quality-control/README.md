---
description: "Khối 17 dựng và kiểm tra chất lượng: chụp thử từng cảnh, render, rà soát lỗi."
---

# Khối 17-quality-control: Dựng và kiểm tra: chụp thử từng cảnh, render, ghép bản cuối, rà soát khung / âm lượng / tiếng rè

**Dùng trong:** cả 4
**Đầu vào:** dự án đã có kịch bản
**Đầu ra:** final-video.mp4 + checks/{stills,sheet}.jpg
**Tham số hồ sơ:** —
**Sửa khối này thì chạy lại:** —

**File thật (code, một bản duy nhất):**
- `edit-video-by-style/scripts/{safe-zone.py,combine-stills.sh,check-frames.sh,export-final.py,clean-episode.py,save-to-drive.sh}`
- `…/remotion-template/{preview-stills.mjs,render-layers.mjs}`
- `edit-video-by-style/references/common-errors.md`

## Cách làm

### Chụp thử từng cảnh (trước khi render thật)

```bash
cd "$P/motion" && node preview-stills.mjs <id>@<giây> captions@<giây> <id>@<giây> captions@<giây> ...
``` (khi người dựng chụp `captions` cùng mốc với mỗi cảnh, combine-stills.sh ghép phụ đề lên cảnh đó để thấy chồng lấn, nếu có)
Chụp mỗi cảnh ở khoảnh khắc "đầy nhất" (cuối cảnh, khi mọi phần tử đã hiện). Ghép lên khung video gốc và khung an toàn bằng `python3 $SKILL/scripts/safe-zone.py "$P"` (một lần) và `zsh $SKILL/scripts/combine-stills.sh "$P"` rồi xem `checks/stills.jpg`: chữ có tràn hoặc xuống dòng sai chỗ, dấu tiếng Việt có bị cắt, **hai dòng chữ có chồng nhau / chữ có chạm khung ảnh không** (kiểm chữ có Ố Ễ Ỗ), **ô hiệu ứng có bị cắt ở đáy hoặc chạm phụ đề không** (lớp phủ bị chặn bắt buộc ở đỉnh dải phụ đề; nếu thấy bị cắt thì rút gọn nội dung), có gì tràn vùng đỏ, **lớp phủ có đè lên mặt/đầu người nói không** (script dò mặt theo khung 0,5 s — cử động nhanh vẫn có thể bị bỏ sót; nếu thấy đè thì chỉ định thủ công `place`), chữ có đọc được trên nền, cảnh có khớp lời nói không. Người dựng sửa rồi chụp lại tới khi không còn lỗi.
Chụp đúng mốc dễ lỗi (`shared-rules.md` mục 8 "Quy trình chung"), không chụp thừa. Đây là bước tiết kiệm chi phí nhất: sửa ở đây tốn ít hơn nhiều so với sửa sau khi render.
Khung ngang từ gốc dọc: trước khi chụp, dựng nền ngang một lần (lệnh `export-final.py` cũng tự dựng lại nền khi lớp hai bên mới hơn) — `node render-layers.mjs two-sides` (khoảng 1 phút / phút video) rồi `python3 -I $SKILL/scripts/column-background.py "$P"` để tạo `background-horizontal.mp4`;
combine-stills.sh tự dùng nền này. Chụp thêm `two-sides@<giây>` ở vài mốc để kiểm chữ hai bên (tràn, xuống dòng sai chỗ).
Khi đổi `SIDES` hoặc mốc cảnh, người dựng render lại `two-sides` và chạy lại `column-background.py`.

### Render, đóng gói, xuất bản cuối

```bash
cd "$P/motion" && node render-layers.mjs                                  # chạy nền; ~10–40 s mỗi cảnh
python3 -I $SKILL/scripts/column-background.py "$P"                      # chỉ khi xuất ngang từ gốc dọc (sau khi render two-sides)
python3 -I $SKILL/scripts/credits-card.py "$P"                     # chỉ khi có dùng ảnh → image-credits.txt (dán vào mô tả)
python3 -I $SKILL/scripts/export-final.py "$P"                   # chạy nền → final-video.mp4
```

**Thời gian render thật** (đo 18–19/11/2026, Mac này, 1080p, `concurrency: 3`; báo David theo bảng này, không đoán):
| Mẫu / khung | Tốc độ | Ví dụ |
|---|---|---|
| ghép ngang 1920×1080 | khoảng 4–5,7 × độ dài | 11:45 → 44–60 phút (chạy cùng render khác: 60) · 54:30 → 5,2 giờ |
| ghép dọc 1080×1920 clip ngắn | khoảng 6–7 × độ dài | 1:19 → khoảng 8 phút |
Ổ đĩa cần còn trống ít nhất 2 × dung lượng file xuất ra cộng 5 GB (thư mục tạm `remotion-*` của Remotion); người dựng chỉ render bản dài sau khi đã rà soát khớp tiếng (khối 03) và chụp thử đủ lớp, để không phải render lại.

### Kiểm tra bản cuối

```bash
zsh $SKILL/scripts/check-frames.sh "$P" "$P/final-video.mp4" <các mốc giây: giữa & cuối mỗi cảnh, vài chỗ không có cảnh, màn hình nguồn>
```
Xem `checks/contact-sheet.jpg`: cảnh đúng chỗ, không gì tràn vùng an toàn, không lớp phủ nào che mặt, không nhấp nháy hoặc màn hình đen. Âm thanh (cả bài −14 LUFS, đỉnh tối đa −1,5 dB — `ebur128=peak=true`; không so dB thô với nguồn vì giọng nhỏ đã được tăng âm lượng — khối 09) và tiếng rè so với giọng (`-af highpass=f=12000,astats` — mức RMS bản cuối chênh bản gốc tối đa 1 dB; nếu cao hơn hẳn thì âm thanh đã bị hạ bit ở một khâu nào đó, xem gotchas) và thời lượng (bằng bản sạch; video không có màn hình nguồn ảnh ở cuối).
Khi có lỗi, người dựng sửa cảnh đó, chạy `node render-layers.mjs <id>` rồi chạy lại export-final.py.

## Rà soát cảnh tự động
Chạy **trước bước chụp thử** và sau mỗi lần sửa mốc / chữ:
```bash
node $SKILL/scripts/review-scenes.mjs "$P"     # in ra + ghi checks/scene-review.md; có P0 thì mã thoát 1. Không sửa gì, không render
```
Công cụ đọc từ `scenes.js` và báo mỗi lỗi một dòng `t=… · cảnh · vấn đề → cách sửa`:
- **P0 (phải sửa):** kiểu cảnh hoặc biểu tượng không tồn tại, phần tử hiện ngoài cảnh, mốc sai hoặc tài nguyên thiếu. Render đầy đủ tự chạy bước soát và dừng khi còn P0.
- Chẩn đoán là tài liệu để so lựa chọn với bản thử. Xem đủ chuyển động ở kích thước phát hành để đánh giá mặt người nói, điểm nhìn, nhịp và khả năng đọc.
- **P1 (nên sửa):** nhãn không đủ đọc (0,5 s + 0,3 s mỗi từ), nhãn `illustration` quá số chữ hồ sơ, hai cảnh toàn màn hình chồng nhau.
- **P2 (tinh chỉnh, giữ có chủ đích được):** hình đứng yên quá 3 s sau khi đọc xong, thẻ tiêu đề / màn chốt thiếu hẳn thời gian đọc, hai cảnh cùng kiểu liền nhau (trừ cảnh vẽ tiếp `fromStep`, khối 07).
Giới hạn: công cụ chỉ bắt lỗi đo được. Lỗi chữ tràn, che mặt, thẩm mỹ kém vẫn được xét bằng `checks/stills.jpg`. **Xem tờ ảnh ở đúng cỡ (mỗi khung 240–270 px, nhỏ hơn màn điện thoại): chữ cần đọc mà không đọc được thì tính là P0.**
Khi xem bản thử, kiểm xem chuyển động có hướng mắt tới đúng ý, chữ có đọc được và mặt người nói có rõ ở cả điểm chuyển cảnh hay không.

## Kiểm cảm nhận
Claude tự làm, hai lần: sau bước chụp thử và sau bản cuối. Không gửi David chấm.
1. **Xem như người xem mới trước:** xem tờ ảnh theo thứ tự thời gian (bản cuối: thêm vài đoạn video quanh đỉnh), chưa mở `scene-plan.md`. Ghi một từ cho cảm xúc mỗi đoạn vào `checks/impression-check.md`.
2. **Rồi mới so** với "Đường cảm xúc" trong `scene-plan.md` (khối 07): bảng ba cột `đoạn · dự định · cảm thấy`.
3. **Khi lệch thì video sai, không phải đường cảm xúc sai:** Claude sửa cảnh (đổi kiểu, bỏ bớt hình, phóng lớn hình ở đỉnh) rồi chụp lại. Đồng thời rà soát:
   đỉnh có phải chỗ đổi hình lớn nhất không · đoạn trước đỉnh có lặng hơn không · màn cuối có khép lại (không tắt dần) không.
4. Báo cáo David chỉ thêm một dòng: "Cảm nhận: khớp N/M đoạn; đã sửa <đoạn>".

### Đối chiếu giao diện mẫu trước khi duyệt cảnh

Với mỗi cảnh học mẫu, mở hình mẫu hoặc phiếu đo đúng ca cạnh ảnh cảnh xuất. So vị trí so với mặt, tỷ lệ hộp và chữ, xuống dòng, màu và nhịp vào/ra. Ghi sai lệch cụ thể và sửa trước khi duyệt. Khác khung thì chỉ chuyển thể nếu giữ được tác dụng và cấu tạo đã đo. Nếu không, chọn mẫu phù hợp câu nói hoặc để người nói cùng phụ đề.

Với câu then chốt kiểu The Diary Of A CEO, kiểm riêng hộp ôm sát chữ, chữ đậm bản rộng và vị trí dưới mặt. Cụm chữ phải tự mang ý đáng nhấn. Công cụ chặn xuống dòng thủ công và đổi giao diện; vị trí và tính đáng nhấn phải được xác nhận trên hình xuất.

### Bằng chứng duyệt chuyển động theo từng ý

- Trước khi xuất, ghi `checks/motion-plan.json` là mảng các đoạn ý phủ từ giây 0 đến hết phần nội dung. Mỗi đoạn có `id`, `start`, `end` (giây), `idea` (ý đang truyền), `viewer_need`, `treatment` và `reason`. Nếu giữ hình người nói và phụ đề, ghi lý do cụ thể. Với cảnh có chuyển động, ghi mốc kích hoạt và tác dụng lên ý đang nói trong cách thể hiện hoặc trong kế hoạch cảnh. So lại các khoảng giữa cảnh, nhất là khi lời đổi chủ đề.
- Áp dụng cho video tự quay, podcast và clip nổi bật qua phiếu dựng của nguồn. Chia theo ý trọn vẹn trước khi chọn hình. Đọc kho theo [hướng dẫn chọn cách trình bày](../../layout-design/selection-guide.md), tìm xem người xem cần nhìn quan hệ, trình tự, vật thật hay chỉ cần tập trung vào lời. Ghi cụm lời nguyên văn và tác dụng của mẫu trong `treatment` hoặc `reason`. Dành thời gian giữ hình nền và lời khi hình động không bổ sung thông tin.
- Mỗi đoạn có `scenes`. Mỗi mục ghi `id` đúng mã cảnh, `effect` đúng mục **Cách thể hiện trong mã**, `cue` là giây kích hoạt và `trigger` là đường dẫn tới mốc trong cảnh, ví dụ `lines.0.at` cho dòng đầu của thẻ cạnh người. Bỏ `trigger` nếu mốc là `start`. Đoạn giữ hình nền dùng `scenes: []` và giải thích. Mỗi mục cần `sourceFrame` (`horizontal`, `vertical` hoặc `square`) của video mẫu đã học và `sourceReference` (phiếu học kèm mốc hoặc tên ca). Khung mẫu phải trùng khung xuất. Một hiệu ứng có mã chạy ở hai khung chỉ được dùng ở cả hai khi có chứng cứ học riêng cho từng khung. Nếu kho chưa có mẫu đúng khung, chọn mẫu khác hoặc giữ hình gốc và phụ đề. Cảnh kéo qua nhiều ý được gắn một lần với ý kích hoạt nó. Phần sau ghi rõ cách hình đang tiếp tục phục vụ lời.
- Nếu một bố cục chiếm quá nửa số cảnh nội dung (từ ba cảnh trở lên), hoặc hai cảnh liền nhau dùng cùng bố cục cho hai ý khác nhau, thử một cách tổ chức hình khác trong kho trên cảnh đại diện. Bản đồ ý ghi `comparison` gồm `scene` (mã cảnh đại diện), `alternative` (cách khác đã thử), `observation` (điểm nhìn, ý hiểu thêm và lý do chọn). Dùng lệnh chụp thử của khuôn trên chính đoạn, tại cùng mốc và khung phát hành. Lưu hai ảnh `checks/motion/alternatives/<id>-selected.jpg` và `checks/motion/alternatives/<id>-alternative.jpg`. Đổi chữ, biểu tượng hoặc số dòng trên cùng thẻ vẫn được tính là cùng bố cục. Nếu cùng một bố cục thực sự giúp nối các phần của một ý, giữ và ghi rõ mạch trong kế hoạch. Độ rõ của ý quyết định phương án cuối.
- Với video tự quay, khi duyệt đối chiếu các cụm màu nhấn đã nối với cảnh theo [khối phụ đề (khối 03)](../03-captions/README.md#từ-cụm-màu-nhấn-đến-chuyển-động-b6). Kiểm chuyển động xuất hiện đúng nhịp lời và chỉ có một điểm đọc.
- Phát chính MP4 cuối liền mạch với tiếng. Kiểm điểm vào, diễn biến, điểm ra và phần nối giữa các cảnh. Chuyển động phải đúng nhịp lời, giữ rõ thông tin cần nhìn và giúp người xem hiểu, nhớ hoặc kiểm chứng ý. Nếu mục nào chưa đạt, sửa và xem lại bản xuất mới.
- Ghi `checks/final/motion-review.json` với `playback: "continuous"`, `sha256` lấy từ `checks/final/final.json` và `segments` là đối tượng có khóa trùng từng mã trong bản đồ ý. Mỗi mục có `status: "pass"` và `observation` nêu mốc, điều đã thấy và tác dụng. Chỉ ghi đạt sau khi thực tế phát và soát. Ảnh tĩnh phục vụ kiểm bố cục, vùng an toàn và khả năng đọc. Biên bản có thêm `model_checks`, khóa khớp từng mã cảnh ghi trong dòng `Nguồn kho:`. Mỗi cảnh ghi `status: "pass"` và `observation` nêu hình mẫu, chi tiết đã so và cách xử lý khác biệt. Công cụ kiểm cấu trúc và vân tay tệp. Người duyệt chịu trách nhiệm về đánh giá hình ảnh.

## Dọn file tạm và đưa tập lên Drive khi David chốt bản cuối

Claude không dọn ngay lúc render xong, mà dọn khi David nói "chốt" hoặc khi video đã đăng, không hỏi lại David. Nếu tập còn cắt highlight thì dọn sau khi đã có clip, vì dọn xong thì không còn `media/source-video.mp4` để cắt.
```bash
python3 -I $SKILL/scripts/clean-episode.py --delete <dự án>    # David chốt → chạy thẳng, KHÔNG gửi danh sách hỏi lại
python3 -I $SKILL/scripts/clean-episode.py <dự án>          # chỉ liệt kê, khi cần xem trước
zsh $SKILL/scripts/save-to-drive.sh <dự án>               # chạy nền: lên Drive videos/<mã video gốc>/<ngày>-<tên>, kiểm khớp, xoá trên Mac
``` `<dự án>` = `~/Movies/videos/<mã video gốc>/<ngày>-<tên>` hoặc `~/Movies/videos/vlog/<tên>`. Chỉ hỏi David khi script báo **⏸** — việc làm chưa xong: tiến trình đang chạy trong dự án (thường là phiên khác), file kịch bản sửa sau bản cuối mà chưa render lại, hoặc chưa có `final-video.mp4`. Phần ⏸ để nguyên, phần còn lại vẫn dọn; tập có ⏸ chưa đưa lên Drive. Claude báo David một dòng: đã giải phóng bao nhiêu dung lượng, đã lên Drive chưa, phần nào bỏ qua và vì sao.
- **Giữ (và đưa lên Drive):** video gốc ở `<mã video gốc>/source/` · `ready-to-post/` · `final-video*.mp4` ở gốc mỗi dự án · `publishing/` · mọi file chữ.
- **Xoá hẳn:** `node_modules` · `.remotion` · `.cache` · mọi file hình, tiếng, video tạm còn lại (dựng lại được từ gốc + kịch bản).
- `save-to-drive.sh` chỉ xoá tập trên Mac khi mọi file đã lên Drive và khớp; khi có lỗi thì giữ bản trên Mac. Khi xong, Claude ghi loại tập (đạt · chờ duyệt · không đạt · thử) vào `projects/drive-storage.md`.
- Dự án chưa có bản cuối thì script tự bỏ qua. Không có bản cho app chỉnh sửa (CapCut/DaVinci).
