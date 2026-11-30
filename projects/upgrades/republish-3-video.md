---
description: "Tái bản 3 (14/11), phiên con bộ video: bảng luật hiện hành, chéo bộ, hỏi David."
---

# Tái bản 3 — bộ video

Phiên điều phối: [republish-3.md](republish-3.md). Thư mục: `skills/video-production/` (50 file bản luật). Đường dẫn trong bảng tính từ thư mục đó.
Trạng thái: **sống** nghĩa là giữ, đã có nguồn duy nhất · **trùng** nghĩa là đã gộp về một nguồn duy nhất, nơi khác trỏ về · **ngược** nghĩa là hai câu mâu thuẫn nhau, đã viết lại theo ngày chốt mới hơn
(`working-standards.md` mục 0) · **cũ** nghĩa là lịch sử / dấu ngày, đã chuyển về sổ.

## Bảng luật hiện hành

### Luật chung (nguồn duy nhất: `shared-rules.md`)
| Luật | Nguồn nên ở | Nguồn hiện tại | Ngày chốt gần nhất | Trạng thái |
|---|---|---|---|---|
| Người xem là trung tâm: ở lại → hiểu → làm theo; đo bằng số thật | shared-rules 0 | shared-rules:12; ghi nhớ rule-davids-content | 05/11 | sống |
| Thẩm mỹ chỉ giữ chữ ký nhận diện; ngoài đó sáng tạo tự do | shared-rules 0 → shared-identity 0 | shared-rules:14; shared-identity:11; layout-design/README:14; ghi nhớ video-aesthetics-keep-identity-only | 10/11 | sống |
| Hiểu hơn cầu kì: mỗi video vài kiểu hợp nhất, rối thì bớt | shared-rules 0 | shared-rules:17; ghi nhớ video-clarity-over-fancy | 10/11 | sống |
| Không bịa đặt; chữ trên video là nguyên văn lời David; không số chạy David không nói | shared-rules 1 | shared-rules:21-24; khối 06, 08; cut-segment luật 3; ghi nhớ video-verbatim-text | 07/11 | sống |
| Câu Claude tự viết chỉ ở bài đăng | shared-rules 1 | shared-rules:25 | 08/11 | sống |
| Nhãn cố định của khung, lịch phát do David đưa | shared-rules 1 | shared-rules:27; khối 08 | 08/11 | sống |
| Lằn ranh kênh trainer; video dài cảnh báo, mặc định giữ lời | shared-rules 1 → khối 00 mục 3 | shared-rules:30; khối 00:71 | 13/11 | sống |
| Mở đầu 0–3 s nói ngay đặt cược gì | shared-rules 2 → khối 06 | shared-rules:36; guidelines 1; khối 06 | 08/11 | sống |
| Video dài > 3 phút không cắt gì; làm lại video cũ chỉ cắt lời chào/kênh cũ | shared-rules 2 | shared-rules:37-41; khối 02; ghi nhớ video-long-no-cut, video-redo-old-videos | 08/11 | sống |
| Cắt chỉ cho tối đa 3 phút và highlight; cắt cứng | shared-rules 2 | shared-rules:42; khối 02:49; cut-segment luật 8; hồ sơ highlights `phong_xen_ke` | 10/11 | sống |
| Không zoom vào / ra ở mọi video | shared-rules 2 | shared-rules:42; khối 07:81; cut-segment:112; edit-video luật 3; code `show.jsx`, `highlight-cut-list.py` | 13/11 | trùng (khối 07, cut-segment trỏ về) |
| ↳ "phóng" trong nhịp video ngắn; "zoom" bám người nói | shared-rules 2, 4 | shared-rules:45, :72 | 08/11 | ngược → viết lại (13/11 thắng) |
| ↳ `nhan` zoom ở bảng kiểu cảnh | selection-guide bước 4 | selection-guide:71 | 11/11 | ngược → bỏ "zoom" |
| ↳ `zoom: true` dồn 1,0→1,12× (highlight) | khối 13 | khối 13:94, :132 | 08/11 | ngược → viết lại đúng code: `zoom: true` = giữ nguyên câu, không dồn khung |
| ↳ `zoom` dồn ở vlog (fx, hộp đồ nghề) | multi-segment-video 2d, 4 | multi-segment-video:163, :194, :201 | 04/11 | ngược → bỏ zoom, giữ `pow` |
| Video ngắn đổi gì đó mỗi 1–3 s; dài thưa | shared-rules 2 | shared-rules:45; guidelines 7 | 04/11 | sống |
| Một màn một ý; không chồng 2 lớp phủ | shared-rules 2 | shared-rules:47 | 04/11 | sống |
| Đường cảm xúc + một đỉnh | shared-rules 2 → khối 07 mục 2 | shared-rules:48; khối 07:38 | 09/11 | sống |
| Phụ đề: ngắn cụm 5–8 chữ cỡ 58; dài hộp tối; podcast dọc trích ngắn `chu_chinh` | shared-rules 3 → khối 03 | shared-rules:53-58; khối 03; ghi nhớ video-captions-one-text-spot, video-vertical-main-text-sample | 10/11 | sống |
| Mỗi lúc một chỗ chữ: lớp chữ hiện thì phụ đề nhường | shared-rules 3 | shared-rules:59 | 08/11 | sống |
| Màu theo nghĩa `+`/`-`; không đốt phụ đề bằng ffmpeg | shared-rules 3 | shared-rules:62-63; cut-segment "Điều không làm" | 08/11 | sống |
| Mọi video có điểm nhấn, vài kiểu | shared-rules 4 → khối 07 | shared-rules:66; edit-video luật 3; ghi nhớ video-storytelling-graphics | 09/11 | sống |
| Bố cục tự cân, không con số bắt buộc | shared-rules 4 → layout-design/README 2 | shared-rules:69; ghi nhớ video-self-balancing-layout | 08/11 | sống |
| Tự chọn trước kế hoạch cảnh theo selection-guide.md (3 skill dựng) | shared-rules 4 (luật) · selection-guide.md (cách làm) | cut-segment:21 + edit-podcast:22 (câu trùng); edit-video bước 6b; layout-design/README 5; ghi nhớ video-self-select-by-content | 11/11 | trùng → một nguồn duy nhất, skill trỏ ở bảng công thức |
| Không che người nói, không đè phụ đề; nhiều người thì bám người đang nói | shared-rules 4 → khối 05 | shared-rules:71; khối 05; guidelines | 08/11 | sống |
| Chữ tiếng Việt đủ dấu, không chồng dòng (`VN`) | shared-rules 4 | shared-rules:74; common-errors "Chữ tiếng Việt" | 06/11 | sống |
| Nhiều ảnh thật minh hoạ, chỉ ảnh Việt Nam; trừu tượng → biểu tượng vẽ | shared-rules 4 | shared-rules:75; ghi nhớ video-vietnam-images | 13/11 | sống |
| ↳ "mặc định biểu tượng vẽ, ảnh chỉ khi hình vẽ không thay được" | shared-rules 4 | edit-podcast:94; scene-design:98-106; modules/README:18 | 06/11 | ngược → viết lại (13/11 thắng) |
| ↳ ví dụ ảnh "Singapore", khối 07 thiếu luật chỉ Việt Nam | khối 07 mục 6 | khối 07:116-117 | 07/11 | ngược → đổi ví dụ, trỏ shared-rules 4 |
| Số liệu bằng hiệu ứng đúng con số; ưu tiên bằng chứng thật | shared-rules 4 | shared-rules:78; multi-segment-video 4 | 06/11 | sống |
| Không ghi chú kỹ thuật trên video; không màn nguồn ảnh cuối | shared-rules 4 | shared-rules:79; multi-segment-video 3; ghi nhớ video-no-technical-labels | 07/11 | sống |
| Khung xuất giống khung gốc trừ khi David nói rõ; highlight luôn dọc | shared-rules 4 | shared-rules:80; edit-video "Đầu vào"; selection-guide bước 2 | 11/11 | sống |
| Bộ nhận diện một nguồn | shared-rules 5 → shared-identity | shared-rules:83; ghi nhớ video-shared-identity | 10/11 | sống |
| Lời kêu gọi: câu mệnh lệnh có sẵn; màn hành động 1–2 lần; màn chốt nguyên văn | shared-rules 6 → khối 08 | shared-rules:88-91; khối 08; edit-video luật 4 | 08/11 | sống |
| Phát hành: 3 tiêu đề, thumbnail chỉ ngang + YouTube, mốc khung bìa dọc, màn kết/chương/teaser | shared-rules 7 → khối 15, 14 | shared-rules:93-106 | 08/11 | sống |
| "Có đăng YouTube không?" hỏi lúc đầu | shared-rules 7 (điểm chốt trong 4 phần) | shared-rules:98; brand-identity:18; khối 14:18,21; multi-segment-video:274 | 14/11 | ngược nhẹ → viết lại thành điểm cần chốt trong 4 phần |
| Duyệt 4 phần đầu việc, sau đó không điểm dừng (kể cả kế hoạch ghép) | shared-rules 8 (riêng video) · standards mục 2 (chung) | shared-rules:109; edit-video:16; distribution bước 0; ghi nhớ rule-four-part-plan-approval | 14/11 | sống |
| ↳ "duyệt kế hoạch trước khi render" (ghép) | overview | overview:14 | 04/11 | ngược → "tự soát kế hoạch rồi render" |
| ↳ "ghi trong kế hoạch để David chọn", "hỏi David trong kế hoạch ghép" | multi-segment-video | multi-segment-video:67, :273 | 06/11 | ngược → tự chọn ghi "đã chọn X vì Y"; tách P1/P2 nêu trong 4 phần |
| ↳ podcast "hỏi một lần", "chụp thử gửi David chốt", "chữ đã chốt ở lần hỏi đầu" | edit-podcast | edit-podcast:63, :68, :98, :105, :123 | 08/11 | ngược → Claude tự soát rồi render (11/11, 13/11 thắng; ghi nhớ video-podcast-visual-coverage-30) |
| ↳ "chụp vài khung cho David xem trước khi render" (bố cục mới) | layout-design/README 3 | layout-design/README:37 | 08/11 | ngược → chụp đủ lớp cho Claude tự soát |
| ↳ phiếu lọc "David duyệt" / "không chờ duyệt" | khối 00 · distribution bước 0 | brand-identity:8; khối 00:9, :15; distribution:19, :25 | 14/11 | ngược → phiếu lọc là nguồn của 4 phần; không cổng riêng; lọc trước rồi trình 4 phần |
| ↳ highlight "không có tên tập gốc → hỏi David" | cut-segment luật 11 | cut-segment:64 | 08/11 | ngược → hỏi trong 4 phần lúc đầu |
| Chụp thử có giới hạn, Claude tự soát | shared-rules 8 → khối 17 | shared-rules:112 | 11/11 | sống |
| Có góp ý thì render lại toàn bộ ngay; render nối tiếp; chỉ đăng khi David nói "đăng" | shared-rules 8 · distribution | shared-rules:114; distribution:16; ghi nhớ video-khong-tu-xuat | 13/11 | trùng (distribution bỏ lời kể, giữ câu ngắn) |
| Phần cố định không hỏi, không đổi | shared-rules 8 | shared-rules:116 | 11/11 | sống |
| Thử skill bằng đoạn ngắn trọn một ý | shared-rules 8 | shared-rules:118; ghi nhớ rule-test-with-short-segment | 09/11 | sống |
| Dựng trong phiên Claude, không đề xuất app | shared-rules 8 | shared-rules:120; ghi nhớ video-app-kit | 10/11 | sống |
| Xong/đăng thì dọn file tạm, đưa lên Drive, xoá trên Mac | shared-rules 8 → khối 17 | shared-rules:122; khối 17:78; edit-video bước 12; ghi nhớ video-transfer-via-drive | 11/11 | sống |
| Không tải video YouTube/TikTok để dựng; tải 720p chỉ để học | shared-rules 8 → layout-design/README 4 | shared-rules:111; edit-video "Đầu vào"; cut-segment "Đầu vào" | 08/11 | sống |

### Định tuyến, kiến trúc, hồ sơ
| Luật | Nguồn nên ở | Nguồn hiện tại | Ngày chốt gần nhất | Trạng thái |
|---|---|---|---|---|
| Bộ lọc trước; ⛔/👤/🗂 không dựng; bảng loại → skill → hồ sơ | brand-identity | brand-identity:7-20 | 10/11 | sống |
| Hồ sơ highlight tên `highlights` | brand-identity · cut-segment | brand-identity:16; cut-segment:86, :165 (ghi `highlight`) | 14/11 (code `TEN_CU`) | cũ → sửa đường trỏ |
| 7 nguyên tắc chung 80 video | guidelines | guidelines:11-22 | 04/11 | sống |
| Sửa đúng một chỗ: hồ sơ / khối / shared-rules; chạy check-sample sau mỗi sửa | overview | overview:26-53; ghi nhớ video-skill-architecture | 04/11 | sống |
| Một tập chung `~/Movies/episode-<tên>/` | overview | overview:20; ghi nhớ video-folders-by-episode | 07/11 | sống |
| Con số lấy ở hồ sơ; đổi số chỉ sửa hồ sơ và 1 dòng sổ | brand-profiles/README | README:7-10; overview:47 | 04/11 | sống |
| Nhật ký đổi giá trị nằm cuối mỗi `<loai>.md` | brand-profiles/changelog.md (sổ mới) | shared.md, talking-video.md, vlog-montage.md, podcast.md, highlights.md (11 dấu ngày) | 06/11 | cũ → chuyển về sổ |
| Khoá từng hồ sơ (`phu_de.*`, `nhac.*`, `cat_lang.*`, `tit_ghim`, `phu_hinh_muc_tieu`…) | `<loai>.md` | các file hồ sơ | 06/11 | sống |

### Skill dựng (công thức riêng)
| Luật | Nguồn nên ở | Nguồn hiện tại | Ngày chốt gần nhất | Trạng thái |
|---|---|---|---|---|
| edit-video: 8 luật riêng (motion graphic kể chuyện, hook không mặc định, bố cục, màn hành động/chốt, làm sạch, không che mặt, không bản app, học 20 video) | edit-video SKILL | SKILL:35-55 | 11/11 | sống |
| edit-video: nhịp làm khoảng 1 giờ/video, lỗi skill ghi `skill-errors.md` | edit-video SKILL | SKILL:21-28 | 11/11 | sống |
| edit-video: khung xuất, khung chủ thể thay cắt-phóng | edit-video "Đầu vào" → khối 04 | SKILL:73; khối 04:56-67; selection-guide:36 | 11/11 | sống (bỏ dấu ngày khối 04, selection-guide) |
| edit-podcast: chỉ nội dung gốc, không cắt, cỡ vừa, không tít/số tập, thanh thời gian, màn chốt, phủ hình khoảng 30 % | edit-podcast SKILL | SKILL:28-57 | 11/11 | sống |
| cut-segment: bốn câu chọn ý, không số cố định | cut-segment SKILL → khối 13 | SKILL:23-32; khối 13:56; ghi nhớ video-short-clip-standalone | 07/11 | sống |
| cut-segment: 13 luật riêng (cùng loại gốc, nguyên văn, màn chốt một luật, tít là cụm then chốt, hai tông, không thẻ cuối/thanh…) | cut-segment SKILL | SKILL:36-74 | 10/11 | sống |
| cut-segment: kịch bản 7B mẫu "Đi trainer" | cut-segment SKILL | SKILL:141-157; ghi nhớ video-ban-chuan, video-vertical-main-text-sample | 10/11 | sống |
| Nhật ký cuối SKILL.md (edit-video, edit-podcast, cut-segment, distribution, analysis) | `<skill>/references/changelog.md` | 5 SKILL.md | 13/11 | cũ → chuyển về sổ (distribution, analysis có sổ mới) |
| distribution: một mạch tới trang xem kết quả; sổ danh mục một nơi; đăng chỉ khi "đăng" | distribution SKILL | SKILL:13-48 | 13/11 | sống |
| analysis: cửa vào, học là bổ sung, phiếu học là cổng hỏi (sửa skill → 4 phần) | analysis SKILL → layout-design/README 4 | SKILL:11-16; ghi nhớ rule-learning-is-additive | 08/11 | sống |
| Không cài HyperFrames, chỉ học ý | layout-design/README 4.10 | README:69; ghi nhớ video-no-hyperframes | 06/11 | sống |

### Khối, thư viện, tham khảo
| Luật | Nguồn nên ở | Nguồn hiện tại | Ngày chốt gần nhất | Trạng thái |
|---|---|---|---|---|
| Khối 00: phân hướng, câu hỏi gốc, kho 100 video, 5 tiêu chí, lằn ranh, 7 kết luận, kênh, sổ danh mục | khối 00 | khối 00:13-113; ghi nhớ knowledge-base-profile-and-filter | 13/11 | sống |
| Khối 01–03, 05, 09–12, 15–20: cách làm, lệnh, ngưỡng kỹ thuật | từng khối | README từng khối | tối đa 13/11 | sống (không đổi) |
| Khối 08: màn chốt, dọc ngắn, dẫn dắt 4·4·2, thẻ cuối, màn kết YouTube | khối 08 | khối 08:20-38 | 10/11 | sống |
| Khối 09: chuẩn âm −14 LUFS, nhạc khoảng 23 dB dưới giọng, nhạc theo tuyến | khối 09 | khối 09; ghi nhớ video-music-by-track | 08/11 | sống |
| Khối 14: thumbnail chỉ hình của chính video; bìa podcast không mặt | khối 14 | khối 14; ghi nhớ video-only-own-footage, video-podcast-cover-no-face | 06/11 | sống |
| Chữ nhấn kiểu nhãn dán, không chạm mặt, không nền tối mờ | shared-identity 2 | shared-identity:57; ghi nhớ video-emphasis-label-text | 13/11 | sống (bỏ dấu ngày, giữ lý do) |
| Thành phần cố định + video dọc ngắn không thanh/không thẻ cuối | shared-identity 1 | shared-identity:25-50 | 10/11 | sống |
| selection-guide: chẩn đoán, bố cục nền, lớp thông tin, kiểu cảnh, soát P0; học mới phải thêm dòng dấu hiệu | selection-guide.md | selection-guide:14-96 | 11/11 | sống (bỏ dấu ngày) |
| Ghép vlog: phân loại clip, bản đồ, giữ/bỏ, khung vlog, chương trình, hộp đồ nghề | multi-segment-video | multi-segment-video | 06/11 | sống |
| Thẻ đè lên người tính là toàn cảnh, vùng an toàn, loại cảnh có sẵn | scene-design | scene-design | 08/11 | sống |
| Lỗi đã gặp và chỗ chặn | common-errors (2 file) | common-errors | 11/11 | sống (bỏ ngày ở tiêu đề mục) |
| Giọng văn David | david-brand-voice | david-brand-voice | 13/11 | sống (kho chung với bộ khác) |

**Tổng:** 78 dòng — 59 sống, 3 trùng (gộp về một nguồn duy nhất), 13 ngược (đã viết lại theo ngày chốt mới hơn), 3 cũ (chuyển về sổ / sửa đường trỏ).
Không bỏ luật nào David đã chốt; không thêm luật mới.

## Chéo bộ
1. **Bộ não — `working-standards.md` mục 2 (4 phần):** bộ video nay coi mọi "câu hỏi lúc đầu" (đăng YouTube, tên chương trình, tên tập gốc,
   tách P1/P2) là **điểm cần chốt trong 4 phần**, và phiếu lọc là nguồn của 4 phần (không có cổng riêng). Đề nghị phiên não xác nhận standards
   không còn câu "hỏi một lần ở đầu" riêng cho video.
2. **Ghi nhớ:** `video-khong-tu-xuat` ("Thay ngày 13/11"), `video-podcast-visual-coverage-30` ("Thay luật…"), `rule-suggestions-for-david-to-choose` (đoạn 14/11 nối thêm)
   còn câu chồng lớp; `video-self-balancing-layout` mục 4 còn chữ "zoom… bám đúng người đang nói", trong khi bản luật đã đổi thành "khung cắt". Nguồn luật của
   ghi nhớ `video-khong-tu-xuat` vẫn đúng (`multichannel-distribution/SKILL.md`, `shared-rules.md` mục 8).
3. **Ghi nhớ `video-skill-architecture` / `rule-edit-in-place-republish`:** hồ sơ tham số nay ghi lịch sử ở `brand-profiles/changelog.md`
   (không còn "nhật ký trong `.md`"); nếu ghi nhớ ghi khác thì cần sửa theo.
4. **Bộ não — `knowledge-base/index-catalog.md`:** có 3 sổ mới (`brand-profiles/changelog.md`, `multichannel-distribution/references/changelog.md`,
   `analyze-reference-video/references/changelog.md`); chỉ mục tự sinh sẽ cập nhật khi chạy lại.

## Hỏi David
David đã trả lời (14/11, qua phiên điều phối): luật không zoom **chỉ cấm hình quay**; Ken Burns trên ảnh và đẩy khung trong motion graphic vẫn được dùng. Luật đã được viết ở shared-rules mục 2 (nguồn), khối 07 mục 4 và scene-design trỏ về đó, lời David được ghi vào sổ edit-video; dòng cũ trong common-errors đã được xoá.

## Đã viết lại
- Đã sửa 29 file bộ video và tạo 3 sổ mới; không đổi code, tên khoá, lệnh; "Tiêu chí nghiệm thu" giữ nguyên ý (chỉ sửa khi câu trong đó mâu thuẫn với luật mới: không có trường hợp nào).
- Đã bỏ 11 dấu ngày và lời kể "(David 13/11/2026 …)", gộp 2 câu trùng (tự chọn theo selection-guide.md) về `shared-rules.md` mục 4.
- Đã viết lại 13 nhóm mâu thuẫn: zoom (4), ảnh thật so với biểu tượng (2), cổng hỏi / chờ David còn sót lại (7).
- Mục "Nhật ký" ở cuối 5 SKILL.md và 5 hồ sơ `.md` đã chuyển về sổ; sổ mới có khối `description:` và được link từ SKILL.md / README.
- Mỗi sổ quyết định của bộ có dòng đầu `## Tái bản 3 — 14/11/2026: …` (cut-segment, edit-podcast, edit-video, distribution, analysis, profile). Không sổ nào vượt quá 400 dòng.

Công cụ đo sau khi viết lại (`python3 -I skills/restructure/measure-overlap.py`):
```
## Bộ video — 50 file bản luật · mốc tái bản gần nhất: tai-ban-video-1
  dau_ngay 0/30 · ghi_de 0/15 · trung 0/8 · sua 7/40 · dong 3443/4000
  ⇒ bộ video dưới ngưỡng.
```
Công cụ kiểm tra liên kết (`python3 -I automation/links/check-links.py`): `248 file · link gãy 0 · mồ côi 0 · thiếu mô tả 0`.
Chưa chạy: `standard-samples/check-sample.py` (tái bản không đổi code; phiên điều phối sẽ chạy ở bước kiểm chung).
