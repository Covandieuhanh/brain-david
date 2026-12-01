---
description: "Kho Google Drive: bộ não, thư mục videos/ gom theo video gốc (video gốc, dự án, thành phẩm); Mac chỉ lưu dữ liệu của việc đang làm."
---

# Kho Drive: bộ não, video gốc, thành phẩm video

Drive `covandieuhanh@gmail.com` › `Drive của tôi`. Mac chỉ lưu dữ liệu của việc **đang làm**; khi xong việc thì Claude tải dữ liệu lên Drive rồi xoá trên Mac
(luật: ghi nhớ [video-transfer-via-drive](../knowledge-base/memory/video-transfer-via-drive.md)). Khi cần làm lại thì Claude tải từ Drive về `~/Movies/<tập>`.

## Bố cục trên Drive

| Thư mục | Chứa |
|---|---|
| `videos/<mã video gốc>/source/` | Video, ghi âm gốc. Gom theo video gốc (David xác nhận hai lần ngày 29/11/2026): mọi kết quả từ cùng một video gốc nằm chung `videos/<mã video gốc>/`, cùng đường dẫn với `~/Movies/videos/` trên máy. Luật: `skills/video-production/shared-rules.md` mục 8 "Quy trình chung" |
| `videos/<mã video gốc>/<ngày>-<tên>/` | Một lần dựng (tập): dự án dựng (`2-full-version/`, `3-highlights/`, kịch bản, phụ đề, kế hoạch cắt, `publishing/`; file tạm đã bỏ, dựng lại được từ video gốc + kịch bản) |
| `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/` | Thành phẩm để David tải về điện thoại và đăng: `long-version/`, `highlight/`, bản xem dung lượng nhỏ, ảnh thu nhỏ, bài đăng, chương, số liệu — mọi sản phẩm làm ra đều được tải lên đầy đủ (25/11/2026). Tập phân hướng của một buổi (`<ngày>-session`) giữ kết quả chung: `read-first.md`, phân hướng, bản chép lời cả buổi, nhật ký ba hướng — nội bộ, không đăng |
| `videos/<tên sản phẩm>/` | Video ghép từ nhiều video gốc (ví dụ `effect-library/`, `vlog/`), danh sách video gốc ở `sources.md` |
| `videos/_tests-and-samples/` | Bản thử, mẫu skill, bộ thử thiết bị (`machine-test-set/`) |
| `mac-backup/downloads/` | File tải về chưa thuộc tập nào |
| `mac-backup/documents/` | `1-career`, `2-personal`, `9-archive` (gồm sổ sắp xếp file 07/11), `Obsidian` |
| `mac-backup/brain/` | `brain-david` (repo bộ não, cả `.git`) + `bo-nho-claude-tam/` (ghi nhớ Claude theo từng thư mục dự án). Bản gốc bộ não vẫn là GitHub |

Từ 11/11 chỉ đồng bộ bộ não, video gốc, thành phẩm video. `mac-backup/downloads` và `Documents` là đợt chuyển một lần ngày 11/11, không cập nhật tiếp. Không tải lên: mật khẩu, lịch sử chat chưa xử lý, bộ nhớ đệm, dữ liệu app, dữ liệu cá nhân.

## Khi nào xoá video gốc (lời David 25/11/2026)
"Các video nguồn mà đã có đủ các bản video kết quả theo các hướng rồi thì hoàn toàn có thể xóa các file gốc đi vì không dùng tới nữa;
file gốc chủ yếu để ghi lại toàn bộ nội dung và ý tưởng, còn khi đăng thì chỉ cần các bản đã phù hợp với từng hướng."
- Claude được xoá tệp gốc khi đủ cả ba điều kiện: `direction-split.md` của tập đã phân đủ 3 hướng · nhật ký nội dung có mục ở từng hướng có ý · **mọi bản theo hướng
  ghi trong `direction-split.md` đã có trong Drive `videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/`** (hướng "không ra bản" thì không cần).
- Nếu thiếu một bản theo hướng (còn "chờ dựng", chưa lên `ready-to-post/` trên Drive) thì Claude giữ tệp gốc.
- **Chủ động xoá** (lời David 25/11/2026: "chủ động xóa file gốc video đi nếu đã render ra đủ các video cho các hướng rồi" — nói về
  file gốc **trên Drive**): khi đủ điều kiện thì Claude tự xoá tệp gốc trong Drive `videos/<mã video gốc>/source/`, không chờ nhắc; báo cáo đã xoá những gì. **Không áp dụng cho file
  trên máy** (ổ D, WSL): xoá file trên máy vẫn phải hỏi David trước (25/11 đã xoá nhầm tệp gốc buổi 22–23/11 trên máy vì hiểu luật này quá rộng).
- Tệp gốc chưa lên Drive mà đã đủ ba điều kiện trên thì không tải lên nữa. Xoá qua ổ Drive trên máy thì file vào thùng rác Drive (vẫn chiếm dung lượng 30 ngày);
  dọn thùng rác là xoá vĩnh viễn — David tự làm.

## Phân loại từng tập (trước ngày 29/11/2026 nằm ở `mac-backup/video/`, nay ở `videos/<mã video gốc>/`)

Trạng thái chi tiết, lịch đăng: sổ [content-catalog.md](content-catalog.md).

| Loại | Tập |
|---|---|
| ✅ **Đạt, David đã duyệt** | `episode-becoming-a-trainer` (bản dài + 3 clip) · `episode-goals-and-mission` (bản dài + clip) · `episode-daily-walking` (bản 4) · `vlog/the-view-vung-tau` (bản 2) · `episode-img-2888` · `episode-su-tap-trung-video-ngan-da-khien-chung-t` (highlight) · `self-filmed-video/img3196`, `img3199` · `vlog/nhan-xe-vf3`, `vlog/mieu ba cam` (Facebook cá nhân) |
| ⏳ **Dựng xong, chờ David xem/duyệt** | `episode-tailored-ai-solution` (bản dài H3 + 4 clip; **mất tệp gốc DJI_0030** khi dọn Mac 20/11, xem phía dưới) · `episode-commodity-trading` (bản dài + clip A; tệp gốc chưa có trên Drive, đang ở Thùng rác Mac) · `episode-marketing-pain-points-and-needs` (highlight ngang + dọc, bản hướng 3, 3 clip dọc) · `episode-busy-all-day` · `episode-partnership-call` (dừng 11/11, tệp gốc ở `source-footage/`) · `episode-small-habits` (cổng 2) · `episode-retaking-university-exam` · `episode-wealthy-life` · `episode-dung-mua-nhung-thu-ma-ban-thich` (3 video cũ làm lại + clip) · `episode-coin-cycle` (bản riêng) |
| ⛔ **Không đạt / không đăng, giữ làm tư liệu** | `episode-five-money-principles` (bản thử phỏng vấn, 2/10, lằn ranh tiền bạc) · `episode-zoom-trainer` (họp riêng, chỉ giữ biên bản + tiếng gốc) · `episode-spa-thuy-moc-huong` (lằn ranh) · `edit-cong-viec-dien-thoai-chuan-skill` (bản Codex 10/11 của cuộc gọi hợp tác, chưa qua lọc) |
| 🧪 **Bản thử skill** | `episode-thu-hl-moi` · `episode-thu-hl-nguon` · `episode-thu-pod-moi` · `episode-thu-skill` · `episode-thu-tai-ban-video-1` · `vlog/thu-vlog-moi` · `_thu-nguon` · `episode-samples-1` · `episode-goi-video-2026-11-10` · `mau-skill-video-2026-11-04` (ảnh mẫu chuẩn) |
| 🎞 **Tư liệu gốc chưa dựng** | `vlog/_cho-xac-nhan` · `vlog/Vlog Nui ong Ket` · `vlog/Vlog phuc long Biên hoà` · `vlog/vlog tham quan singapore` · `vlog/Photos-1-001*` · `vlog/vlog sinh nhat Hue.zip` · `episode-nang-luc` (ghi âm "Phương pháp tìm năng lực" + thumbnail) · Downloads: `Photos-1-001`, `Vlog tham quan ba den tay ninh`, video kênh cũ "Sự tập trung", "Đừng mua những thứ mà bạn thích" |
| 📚 **Kho tài liệu** | `_luu-tu-repo` (kho 100 video PDF, tài liệu claude.ai cũ) |

## Video đang làm (còn trên Mac)

| Tập | Tệp gốc trên Drive | Trên Mac |
|---|---|---|
| Cuộc gọi hợp tác (dji_mimo_20261110, 12:46) | `source-footage/episode-partnership-call/` | `~/Downloads/dji_mimo_20261110_…MP4`, chờ David chốt phiếu lọc |

## Máy Windows (từ 25/11/2026)

**Giữ đăng nhập Google Drive, không đồng bộ về máy** (David 26/11/2026; lời nói sau cùng: "cứ để đăng nhập drive nhưng không đồng bộ về máy này là được, đơn giản nhất"; trước đó: "drive chỉ đóng vai trò là chủ động tải về video gốc hoặc tải lên thôi"). Mục này là nguồn duy nhất của luật cho máy này.
- Google Drive cho máy tính chạy ở chế độ để tệp trên mây, tự mở khi đăng nhập Windows. Ổ Drive hiện trong Windows chỉ là cửa vào kho trên mây (David đã đồng ý). **Không** bật đồng bộ hai chiều, không thêm thư mục nào của máy vào đồng bộ, không đánh dấu dùng ngoại tuyến, không tải cả thư mục Drive về, không gắn ổ đó vào Ubuntu.
- **Tải về:** video gốc bằng link David gửi (`gdown`, quy trình `skills/video-production/multichannel-distribution/references/receive-resources.md`); chỉ lấy từ ổ Drive đúng tệp đang cần.
- **Tải lên:** `ready-to-post.sh send|buoi|lay|xong` và `save-to-drive.sh` tự chép bằng robocopy từ phía Windows vào `videos/<mã video gốc>/<ngày>-<tên>/` (gom theo video gốc, cùng đường dẫn với máy), rồi so lại. Ổ Drive chưa hiện thì mở ứng dụng; vẫn chưa được thì giữ ở thư mục tập trên máy (`~/Movies/videos/<mã video gốc>/<ngày>-<tên>/ready-to-post/` trong WSL) và báo rõ "chưa lên Drive".
- **Chỉ báo "đã lên mây" khi công cụ xác nhận:** sau khi chép, `drive-upload.py` đợi và kiểm từng tệp (mã thật trên mây, dung lượng, mã MD5; đo 26/11/2026 với tệp 150 MB). Công cụ đọc cơ sở dữ liệu nội bộ của ứng dụng Drive (Google không công bố): trả lỗi "không kiểm được" thì báo đúng như vậy, tệp quan trọng thì David mở trên điện thoại.
- Máy này không tự xoá bản gốc hay thành phẩm trên máy.
- **Làm việc từ xa** (kiểm 26/11/2026): máy cắm điện không tự ngủ; **không** tự đăng nhập Windows sau khi khởi động lại và ứng dụng Claude **không** nằm trong mục tự mở (đang tắt) → máy khởi động lại (mất điện, Windows Update ngoài giờ hoạt động 6–23 giờ) thì phải có người đăng nhập, mở Claude. Google Drive tự mở sau khi đăng nhập. Quyền trên Drive đã thử thật: tạo, ghi, thay tệp, đổi tên, lấy về trong `deliverables/`, `source-footage/`, `mac-backup/video/`; **quyền xoá chưa thử** trong lần kiểm này.
- Đã cân nhắc và bỏ (26/11/2026): tải lên bằng `rclone` không cần ứng dụng; David thấy cài đặt phức tạp.

Dự án dựng video nằm ở ổ D: `D:\video-david\wsl-tap\<tập>` (trong WSL là `/mnt/d/video-david/wsl-tap/<tập>`); `~/Movies/<tập>` trong WSL
chỉ là đường dẫn tắt tới đó, nên lệnh cũ vẫn chạy. Lý do: đĩa ảo WSL nằm trên ổ C và làm đầy ổ C. Tập mới cũng được tạo ở ổ D rồi tạo đường dẫn tắt.
Khi chép file dung lượng lớn từ WSL sang `/mnt/d` thường bị báo thiếu bộ nhớ: Claude chép bằng robocopy hoặc Copy-Item phía Windows qua `\\wsl.localhost\...`.

## Sổ dọn Mac

**Mac chỉ lưu bản cuối chưa đăng** ở `<tập>/ready-to-post/` (giống hệt Drive cùng đường dẫn, script `ready-to-post.sh get|send|done`); khi đăng xong thì `posted.txt` trong `ready-to-post/` trên Drive ghi ngày.
Kiểm trước khi dọn: `localhost:8765/mac` hoặc `python3 automation/check-mac-videos.py` (tập nào ✅ an toàn, thiếu file nào, xoá được bao nhiêu dung lượng).

- **20/11/2026:** đưa 5 tập (may đo giải pháp AI, giao dịch hàng hoá, bận cả ngày, cuộc gọi hợp tác, marketing) lên `mac-backup/video/` bằng `save-to-drive.sh`, xoá ba thư mục thử (`episode-thu-tai-ban-3`, `thu-doi-goc`, `thu-tu-chon`). Dung lượng trống của Mac tăng từ 2 GB lên 52 GB.
  Sự cố: lệnh `find … -delete` (chạy trước `save-to-drive.sh`) xoá luôn `1-source/` của hai tập nên **mất tệp gốc DJI_0030** (tập may đo giải pháp AI, không còn bản nào trên Mac, có thể còn trên máy quay / app DJI Mimo); tệp gốc giao dịch hàng hoá (`dji_mimo_20261111_204848…`) còn trong Thùng rác. Luật mới ở `skills/working-standards.md` mục 4.
- **25/11/2026 (máy Windows):** chuyển các dự án trong `~/Movies` sang `D:\video-david\wsl-tap`, so khớp từng file rồi mới tạo đường dẫn tắt.
  Đưa lên `deliverables/` ba bản của buổi 21/11 (`episode-tailored-solution` hướng 3, `episode-connecting-business-owners` hướng 2, `episode-david-journey` nhân hiệu),
  rồi xoá tệp gốc DJI_0022 trong `source-footage/` (vào thùng rác Drive). Phần dung lượng nhỏ của `episode-dji0022-2111`, `episode-technology-team-visit`,
  `episode-tailored-solution`, `episode-connecting-business-owners`, `episode-david-journey`, `episode-thu-tham-my`, `ready-to-post` được đưa lên `mac-backup/video/`
  (file dưới 50 MB; Drive còn ít dung lượng nên bản video trung gian dung lượng lớn chỉ lưu ở ổ D).
  Sự cố: cùng ngày Claude xoá nhầm vĩnh viễn tệp gốc buổi 22–23/11 trên máy (DJI_0025, 0026, 0028, 0029 và bản làm sạch), xem mục "Khi nào xoá video gốc".

