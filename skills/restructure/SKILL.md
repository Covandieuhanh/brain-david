---
name: restructure
description: Dọn luật là bước 4 của vòng NÂNG CẤP bộ não (continuous-learning Việc 4 (nâng cấp bộ não)). Skill gom luật hiện hành của cả bộ não (mọi bộ skill và ghi nhớ, trong một đợt) rồi viết lại bản sạch: mỗi luật một nguồn duy nhất, không ngày, không "thay luật cũ", không câu trùng hay tự mâu thuẫn; lịch sử chuyển về sổ quyết định. Skill có công cụ đo chồng chéo (measure-overlap.py): công cụ chỉ cảnh báo vì trùng hoặc rối, không vì bộ não dài ra. Dùng khi đang ở bước Dọn của một đợt nâng cấp, khi David nói "gom luật", "luật bị chồng chéo", "viết lại toàn bộ luật", "/restructure"; David nói "nâng cấp" hay "tái bản" thì bắt đầu từ continuous-learning Việc 4 (nâng cấp bộ não).
---

# Dọn luật (bước 4 của Nâng cấp)

**Đọc trước:** `../../knowledge-base/knowledge-axis.md` (mục 2: mỗi ý một nguồn duy nhất ở tầng 1 đến tầng 2 (nguyên lý, quy trình)) · `../working-standards.md` (mục 4 "sửa thẳng, không chồng câu" — dọn là bước định kỳ của luật đó) · vòng nâng cấp:
`../continuous-learning/SKILL.md` Việc 4 (mốc, thước đo trước / sau, chưng cất, cắt giảm, ra bản nằm ở đó).

**Mục tiêu:** gom các bản trùng và các ý trùng viết theo nhiều cách về một nguồn duy nhất, gỡ chỗ rối; mục tiêu không phải làm bộ não ngắn đi. Dù đã học, sửa
bao nhiêu lớp, lúc làm việc AI chỉ đọc **một bản luật hiện hành**, đọc một lần là làm đúng, không phải tự đoán câu nào còn hiệu lực.

## Ba loại file (định nghĩa từng bộ ở `rule-sets.json`)
| Loại | Chứa | Lúc làm việc |
|---|---|---|
| **Bản luật** | chỉ luật đang dùng, viết như mới: không ngày, không "thay luật cũ / bổ sung 09/11", không lời kể lịch sử | đọc |
| **Sổ quyết định** | ngày · lời David nguyên văn · lý do · luật nào bị thay | không đọc (chỉ khi cân nhắc đổi luật, gỡ lỗi) |
| **Kho** | danh mục lựa chọn (bố cục, nguồn học, hình mẫu); không phải luật | chỉ khi cần chọn |

Bộ: `video` (skills/video-production) · `requirements-gathering` (requirements-gathering) · `brain` (knowledge-axis, AGENTS, CLAUDE, global-instructions, david.md, working-standards). Ghi nhớ `knowledge-base/memory/`
là sổ, không đo ở đây, nhưng **dọn cùng đợt** bằng skill `consolidate-memory`. Dọn luôn là **cả bộ não một đợt**: học tài nguyên mới thường
kéo theo đổi luật ở nhiều bộ cùng lúc, dọn lẻ một bộ thì bộ khác vẫn giữ lớp cũ.

## Công cụ đo chồng chéo
```bash
python3 -I skills/restructure/measure-overlap.py [--details]
```
- Công cụ chỉ cảnh báo vì **trùng hoặc rối**: dấu ngày trong luật (`date_stamps`), câu ghi đè (`overrides`), câu giống hệt ở hai file (`duplicates`), dòng gần
  trùng ở hai file, tức cùng ý viết lại theo cách khác (`near_duplicates`), chữ viết tắt (`abbreviations`), mũi tên trong câu văn (`arrows`). Số dòng (`lines`) chỉ in ra để biết độ lớn; số lần sửa (`edits`) chỉ nhắc nhẹ.
- **Một bộ bất kỳ vượt ngưỡng** thì công cụ in "NÊN NÂNG CẤP" một dòng, Claude nhắc David **một dòng**, David quyết (continuous-learning Việc 4 (nâng cấp bộ não)).
- Claude chạy công cụ này cuối mỗi việc có sửa bản luật (`working-standards.md` mục 4).

## Quy trình dọn (trong một đợt nâng cấp `upgrades-<n>`)
1. **Chia phiên** (khi việc lớn): một phiên con cho mỗi bộ (video · requirements-gathering · brain) và một phiên dọn ghi nhớ, chạy cùng lúc; mỗi phiên ghi
   `projects/upgrades-<n>-<bộ>.md`, chỉ sửa file của bộ mình, không commit, không chạy `sync.sh` — phiên điều phối đẩy một lần.
   Bộ vừa sạch (công cụ đo gần 0) vẫn làm bước 2 để tìm luật lệch với bộ khác. Việc nhỏ (vài cặp trùng) thì làm trong một phiên.
2. **Bảng luật hiện hành** (file của bộ): phiên đọc bản luật, sổ quyết định và ghi nhớ liên quan, rồi ghi mỗi luật một dòng:
   `luật · nguồn nên ở · nguồn hiện tại (file:dòng, có thể nhiều) · ngày chốt gần nhất · trạng thái (sống / trùng / ngược / cũ)`.
   Phiên bắt đầu từ các cặp `near_duplicates` của công cụ đo (`--details`). Luật ngược nhau thì xử lý theo `working-standards.md` mục 0 (lời David vừa nói >
   ngày chốt gần nhất > cũ); chỗ vẫn không rõ thì gom lại **hỏi David một lần** (requirements-gathering), kèm đề xuất. Phiên không tự bỏ luật nào
   David đã chốt mà không có luật mới hơn thay. Luật liên quan tới bộ khác thì ghi mục "Chéo bộ"; phiên điều phối chốt nguồn duy nhất.
3. **Viết lại trọn từ bảng, không sửa lẻ từng chỗ:**
   - Mỗi luật **một nguồn duy nhất**; nơi khác một dòng trỏ. Luật dùng chung nhiều skill thì đặt ở `working-standards.md` / `shared-rules.md`, không chép.
   - Không ngày, không "(David chốt …)", không "thay luật cũ", không "chuyển nguyên văn từ SKILL.md cũ". Lý do một luật tồn tại
     viết ngắn **trong luật** nếu giúp AI làm đúng ("vì người xem không đọc hai chỗ cùng lúc"); lịch sử thì chuyển vào sổ.
   - Giữ đúng nghĩa từng luật trong bảng; viết gọn hơn, không thêm luật mới. Nguồn duy nhất mới thiếu chi tiết mà nơi cũ có thì chuyển chi tiết đó
     vào nguồn duy nhất mới. Code đi kèm (tên khoá, lệnh) giữ khớp. Bảng "Tiêu chí nghiệm thu" của mỗi skill giữ nguyên ý.
   - Ghi nhớ: gộp bản trùng, bỏ ghi nhớ đã lỗi thời, cập nhật `MEMORY.md`; ghi nhớ không chứa luật mà bản luật không có.
4. **Đóng sổ:** mỗi sổ quyết định có sửa trong đợt thêm một mục đầu `## Nâng cấp <n> — <ngày>: …` (ngày và lời David vừa gỡ khỏi bản luật).
   Sổ quá dài (> 400 dòng) thì chuyển phần cũ vào `archive/` cạnh sổ.
5. **Kiểm dọn:** đủ luật (đi từng dòng bảng, luật "sống" nào cũng có nguồn duy nhất); công cụ đo mọi bộ báo "Chưa cần", dấu ngày và câu ghi đè gần 0,
   câu trùng 0, dòng gần trùng còn lại chỉ là loại đúng thiết kế (dòng trỏ, "Tiêu chí nghiệm thu" từng skill, bảng công thức, giải thích tham số
   hồ sơ); `check-links.py` báo không có liên kết gãy. Dọn chỉ viết lại chữ, không đổi code dựng: hình khác ở `check-sample.py` nghĩa là có chỗ sai.
   Thước đo trước / sau còn lại và ra bản: continuous-learning Việc 4 (nâng cấp bộ não) bước 5.

## Không làm
- Không đổi luật, không thêm luật mới trong lúc dọn; chỉ viết lại. Claude thấy luật nên đổi thì ghi vào file theo dõi (bước Chưng cất / Cắt giảm xử lý).
- Không sửa kho (bố cục, nguồn học) ngoài việc sửa đường trỏ.
- Không dọn lẻ một bộ.

## Tiêu chí nghiệm thu
1. Bảng luật hiện hành của mọi bộ có đủ, mỗi dòng có nguồn trong bản mới; ghi nhớ đã dọn.
2. Công cụ đo mọi bộ: "Chưa cần"; dấu ngày, câu ghi đè gần 0; câu trùng 0; dòng gần trùng chỉ còn loại đúng thiết kế.
3. Không có liên kết gãy; code dựng không đổi.

## Nhật ký
- 10/11/2026 · tạo skill. David: "mỗi lần học hay bổ sung hay sửa thì không bị chồng chéo… cứ một thời gian… viết lại toàn bộ… học được lớp 1, lớp 2, lớp 3 thì lại phải tổng kết lại toàn bộ để viết lại thành một skill hoàn chỉnh bao gồm cả 3 lớp". Chốt 5 điểm: sửa thẳng mỗi lần và ghi lý do vào sổ · công cụ đo nhắc, David quyết · từng bộ một · kiểm mẫu chuẩn và việc thật · skill riêng.
- 10/11/2026 · đổi sang tái bản toàn bộ. David: "khi tái bản thì cứ tái bản hết toàn bộ mọi thứ để tối ưu nhất". Chốt: cả ba bộ và dọn ghi nhớ · một bộ vượt ngưỡng là tái bản cả đợt · một mốc chung `republish-<n>`, mỗi bộ một phiên con chạy cùng lúc · đợt 2 chạy ngay. Thay luật "từng bộ một".
- 20/11/2026 · công cụ đo chỉ đo trùng hoặc rối, không đo độ lớn. Công cụ báo vượt ngưỡng số dòng (4005 > 4000) sau khi thêm tầng tư duy dựng video. David: "bộ não và các phần cần học chắc chắn sẽ ngày càng tăng lên, tái bản chỉ là gom các bản trùng hay ý trùng theo nhiều cách khác nhau về một hoặc là gỡ rối, chứ yêu cầu phải 4000 dòng thì tôi thấy sẽ bị hạn chế". Chốt: bỏ `dong` khỏi điều kiện cảnh báo · thêm `gan_trung` (cặp dòng ở hai file chung > 50 % số chữ, bỏ mô tả đầu file, khối lệnh, phần `code`) · `sua` chỉ nhắc nhẹ. Đo lần đầu: video 49 cặp gần trùng.
- 20/11/2026 · đổi "tái bản" thành bước Dọn của vòng **Nâng cấp** (continuous-learning Việc 4 (nâng cấp bộ não)). David: "tôi thấy nên sử dụng từ cải tiến hoặc nâng cấp thì đúng hơn. giống kiểu r&d trong kinh doanh" … "theo đề xuất triển khai luôn đi, vì quá trình học liên tục sẽ rất nhiều". Chốt theo đề xuất: tên "Nâng cấp" · gộp làm một chu trình trong continuous-learning (skill này còn lại phần dọn và công cụ đo) · thước đo chính là bài kiểm và số liệu người xem. Mốc mới `upgrades-<n>`; mốc đóng, đo trước / sau, việc thật chuyển sang Việc 4 (nâng cấp bộ não).
