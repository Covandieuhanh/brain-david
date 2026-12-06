---
description: "Quy trình đặt tên và đổi tên (mã A11): hai lớp ngôn ngữ của bộ não (tên máy đọc tiếng Anh đủ chữ theo từ vựng, văn bản người đọc tiếng Việt có dấu), cách đặt tên mới, quy trình đổi tên an toàn bằng rename.py, chuyển máy cũ, bài học đợt đổi tên 29/11/2026."
---

# Hai lớp ngôn ngữ, đặt tên và đổi tên (quy trình đặt tên và đổi tên, mã A11)

David duyệt ngày 29/11/2026: "đổi luôn, đã chuẩn là chuẩn giống nhau hết từ máy đến drive để đồng bộ cách làm", và yêu cầu "chuẩn hoá và xoá hết các phần thừa, ghi lại các quy ước và luật … để sau này khi mở rộng thêm bất kì điều gì thì không bị sai".

## 1. Hai lớp

| Lớp | Gồm | Ngôn ngữ |
|---|---|---|
| Máy đọc | mọi tên nằm trên đĩa hoặc máy gọi tới: file, thư mục, script, tệp trạng thái và tệp do script tạo ra, tên trên Drive, tên skill, mã quy trình, mã bước, lệnh và cờ dòng lệnh, tên phiên `screen`, nhãn lịch `com.david.*` | tiếng Anh chuẩn, viết đủ chữ, chữ thường, gạch nối |
| Người đọc | luật, skill, hồ sơ, báo cáo, chú thích trong mã, lệnh David gõ cho bot Telegram (`/viec`, `/vang`) | tiếng Việt có dấu, đủ chữ, không viết tắt (AGENTS.md, luật ngôn ngữ chuẩn) |
| Nội dung | lời video, phụ đề, bài đăng, chữ bên trong tài liệu | tiếng Việt, giữ nguyên |

Lý do: mọi AI (Claude, Codex, Gemini, Antigravity…) đọc tên tiếng Anh đủ chữ đúng nghĩa ngay; tên tiếng Việt không dấu bị đọc sai và bị viết tắt thêm.

Lớp máy đọc áp dụng **mọi nơi làm việc** (David 29/11/2026: "phần nào có thể sẽ tương tác với máy đều là tiếng anh đầy đủ … Tôi muốn mọi nơi làm việc đều phải chuẩn như vậy"): repo, `~/Documents` (`1-career`, `2-personal`, sổ nhớ `notebook-bot`, Obsidian, tệp lẻ), `~/Movies` (cả tên tập sau `episode-`), Drive (cả tên tài liệu Google), bộ não Veltrix `~/Documents/brain-veltrix`.

**Tên trong mã:** Mọi tên trong mã, cũ hay mới (tên biến, tên hàm, tên khoá, tên thuộc tính, mã cảnh, tên thành phần giao diện, tên tệp do mã sinh ra), đều viết tiếng Anh chuẩn, đủ chữ, không viết tắt, không tự chế từ; chỉ được giữ tên quốc tế thông dụng như toạ độ x, y và tên do thư viện ngoài quy định. Mã cũ còn tên tiếng Việt hoặc tên viết tắt thì đổi hết trong một lượt, không giữ tên cũ vì dữ liệu hay dự án cũ. Chú thích, mô tả và thông báo trong mã viết tiếng Việt có dấu, đủ từ, mỗi câu tự đủ nghĩa (David xác nhận hai lần 01/12/2026: "đổi hết toàn bộ, không quan tâm bất kì dữ liệu cũ nào, đã yêu cầu chuẩn là phải chuẩn").

**Giữ nguyên, không đổi** (ngoại lệ có chủ đích, bộ kiểm không chặn):
- Tên riêng (người, địa danh, kênh, sản phẩm như `van-phong-shop`, bài hát, kinh), mã băm, tên tệp của máy quay (`DJI_0031`).
- Thư mục của ứng dụng ngoài (`~/Documents/ChatGPT`, `Codex`, `Zoom`) và dữ liệu Làng Taiga trên Drive (khoảng 138 nghìn mục của đơn vị khác).
- Thư mục chứa khoá bot (`~/.claude/channels/so-tay`, `~/.claude/channels/dieu-hanh`; công cụ tự giữ), hồ sơ trình duyệt có đăng nhập (`~/.cache/david-mxh-chrome`), thư mục riêng của Claude và Codex (`~/.claude/projects/…`).
- Tên repo trên GitHub (`brain-david`, `veltrix`).
- Bộ nhớ đệm của thư viện ngoài trong dự án (`node_modules`, `.remotion`, `.cache`): tên do thư viện đặt, đổi sẽ hỏng; `rename.py` và `find-old-names.py` không đi vào.
- Dòng có chữ `keep-old-name`: cố ý nói tới tên cũ (ví dụ thư mục của David); công cụ đổi tên và bộ kiểm bỏ qua dòng đó.

## 2. Đặt một tên mới (việc hằng ngày)

1. Chọn từ tiếng Anh chuẩn, viết đủ chữ, đúng nghĩa (tra [hệ thuật ngữ](../../knowledge-base/glossary.md)); không viết tắt (`highlight`, không `hl`; `duration`, không `dur`).
2. Mỗi từ phải có trong [từ vựng tên máy đọc](../../knowledge-base/machine-vocabulary.md). Từ mới thì thêm vào khối từ vựng trong cùng lần đổi; không bao giờ thêm từ tiếng Việt không dấu.
3. Cờ dòng lệnh mới theo cùng luật (`--dry-run`, `--video-only`). Dòng gọi công cụ bên ngoài có cờ không đổi được (LibreOffice `--outdir`) thì thêm chú thích `external-tool` cuối dòng để bộ kiểm bỏ qua. Mô-đun Python được import dùng gạch dưới (`stale_hooks.py`).
4. `automation/check-two-layer-language.py` chạy khi đẩy GitHub và chặn tên máy đọc hoặc cờ dòng lệnh có từ chưa có trong từ vựng tên máy đọc, chặn câu tiếng Việt không dấu và chữ viết tắt.

## 3. Đổi tên hàng loạt (khi có tên cũ cần chuẩn hoá)

1. Thêm dòng vào [bảng đổi tên](../../knowledge-base/rename-table.md): tên cũ, tên mới, nghĩa tiếng Việt. Tên có gạch nối thay ở mọi chỗ; tên một từ chỉ thay trong đường dẫn; tên tệp có hậu tố số (`anh-bia-228.jpg`) đổi phần trước hậu tố; trong nội dung chỉ đổi khi hậu tố là ngày đủ.
2. Xem trước: `python3 -I automation/rename/rename.py knowledge-base/rename-table.md <thư mục>`; sửa bảng tới khi `trùng tên: 0` và mẫu đúng nghĩa.
   Tên do người đặt (thư mục riêng, Drive, Obsidian, bộ não Veltrix: có dấu cách, dấu, chữ hoa) dùng `automation/rename/rename-by-map.py <bảng.json> <thư mục> --content [--skip <tên>]`: bảng tên đầy đủ để ngoài repo vì có tên người (`~/.local/share/rename-personal/map.json`, bảng cho `~/Movies`: `movies-map.json`). Thử trên bản sao trước (`cp -R` vào thư mục tạm, `git init`, chạy `--apply`, xem `git diff`).
   Tìm tên còn sót mà bảng chưa có: `python3 -I automation/rename/find-old-names.py <thư mục> [--skip <tên>]`; đặt tên tiếng Anh cho từng tên rồi chạy lại tới khi chỉ còn ngoại lệ.
3. **Dừng bot và lịch** dùng tệp sắp đổi (`launchctl bootout gui/$(id -u)/com.david.<tên>`), vì script đang chạy sẽ ghi lại tên cũ.
4. `--apply` trên repo, rồi đổi dữ liệu ngoài repo cho khớp: `~/Movies` (tên và nội dung), Drive `videos` (gom theo video gốc), `mac-backup` và tệp trạng thái của bot (chỉ tên: `--names-only`), kho phiếu `~/.local/share/work-ticket`, tín hiệu `~/.claude/continuous-learning`, bộ nhớ đệm `~/.cache/edit-video-by-style`.
   Đổi tên khoá trong mã (tên khoá JSON, giá trị trạng thái) thì chuyển dữ liệu ngoài repo bằng tập lệnh chuyển dữ liệu, mỗi tập lệnh có `--dry-run` để xem trước: `automation/notebook-bot/migrate-state.py` (tệp trạng thái bot Sổ nhớ), `automation/rename/migrate-signals.py` (sổ tín hiệu tự học), `automation/rename/migrate-collection-milestone.py` (tệp mốc của máy gom), `automation/rename/migrate-tickets.py` (phiếu việc, `ticket-passed.json`, sổ phiếu mở, sổ phiếu đạt). Tệp bằng chứng trong dự án bị đổi khoá thì chạy `migrate-tickets.py --refresh-evidence <đường dẫn tương đối của tệp>` để tính lại vân tay, không thì bước đã đạt bị coi là hết hạn.
5. Người đổi tên tự tìm những chỗ công cụ đổi tên hàng loạt không tự đổi được (các ví dụ sau là tên cũ viết tắt hoặc tiếng Việt không dấu): tên một từ ghép bằng mã (`os.path.join(TT, "duyet")`, `Path(...) / 'la'`), tên ghép với biến (`"khung-0$i.jpg"`, `f"mau-{ten}"`), cờ argparse (giữ thuộc tính cũ bằng `dest=`), chuỗi so khớp (`startswith('het')`), mã bước và mã quy trình một từ, nhãn `com.david.*`, tên phiên `screen`.
6. Cài lại: `install-brain.sh` (hook, lối tắt skill, bộ nhớ), `codex/install-codex.py`, bot (`notebook-bot/install.sh`, `install-viewer-page.sh`, plist bot Điều hành). Bộ cài bộ não (`install-brain.sh`) tự bỏ hook trỏ vào tệp không còn trong repo (`automation/stale_hooks.py`) và gộp lệnh trùng.
7. Không để lại lối tắt, bí danh lệnh cũ hay bản sao: dữ liệu cũ thì chuyển hẳn sang tên mới; tệp thừa chuyển vào Thùng rác (bước này là phần của quy trình dọn, không cần hỏi lại David; David chốt 06/12/2026).
8. Kiểm theo mục "Tiêu chí nghiệm thu", rồi `bash automation/sync.sh --push`. Máy khác chạy một lần `bash automation/rename/migrate-device.sh` (xem [setup-guide.md](../../setup-guide.md)).

## 4. Giữ chuẩn tự động mỗi ngày

Lịch `daily-standards-check` (07:20, `automation/schedule/run-schedule-table.md`) chạy `zsh automation/standards-check.sh`: quét tên tiếng Việt còn sót ở repo, `~/Movies`, `~/Documents`, Drive đang dùng, cùng mọi bộ kiểm của bộ não. Đạt thì im lặng; lệch thì phiên lịch tự sửa theo quy trình này (bảng riêng, sửa script từ gốc, tên riêng vào `~/.local/share/rename-personal/allowed-names.txt`) rồi báo David một tin. Giao lên Drive cũng tự chặn tên tiếng Việt (`ready-to-post.sh send`).

Bộ kiểm tên trong mã `automation/wording/check-code-names.py` tách mỗi tên trong mã (tên biến, tên hàm, tên khoá, tên lớp giao diện, biến giao diện) thành từng từ rồi tra từ điển tiếng Anh của hệ điều hành, từ vựng tên máy đọc và danh sách tên ngoài được giữ `automation/wording/code-name-allowlist.txt` (từ khoá ngôn ngữ, tên thư viện, cờ lệnh hệ thống). Bộ kiểm bỏ qua chuỗi văn bản, chú thích, thân heredoc và skill trang cuộn của tác giả ngoài. `sync.sh` chặn đẩy GitHub khi tệp mã đã đổi còn tên chưa đạt; `post-task-review.sh` kiểm tệp đã đổi; `standards-check.sh` kiểm mọi tệp mã mỗi sáng. Tên do thư viện hoặc lệnh ngoài quy định thì thêm vào danh sách tên ngoài được giữ, kèm một dòng chú thích nguồn; tên do bộ não tự đặt thì đổi sang từ tiếng Anh đủ chữ.

## Điểm duyệt

Đổi tên hàng loạt có điểm duyệt kế hoạch bốn phần: AI trình danh sách đổi và phạm vi máy và Drive, chờ David "duyệt" rồi mới chạy thật. Đặt một tên mới theo từ vựng thì không có điểm duyệt.

## 5. Tiêu chí nghiệm thu

- `rename.py` chạy lại trên repo và `~/Movies` báo 0 tệp đổi tên, 0 tệp đổi nội dung.
- `check-two-layer-language.py --all`, kiểm liên kết (0 gãy, cả sổ nhớ), độc lập AI, bài kiểm phiếu việc đều đạt; cú pháp mọi script đạt.
- Tạo được dự án video mới và chụp được khung; bot chạy lại (`launchctl list | grep com.david`), không có lỗi mới trong nhật ký bot.
- Không còn hook, lịch, bot, bộ nhớ đệm nào trỏ vào tên cũ trên máy này.

## 6. Bài học đợt đổi tên 29/11/2026

- Hook trỏ vào tệp đã đổi tên chặn mọi công cụ của AI; từ nay bộ cài tự bỏ hook gãy, và việc đổi tên cài lại hook ngay sau `--apply`.
- Công cụ đổi tên đã sửa cả chính bảng và mã của nó: hai tệp này cùng từ vựng luôn được bỏ qua khi sửa nội dung.
- Mã đổi tên nhưng dữ liệu trên máy không đổi theo (bộ nhớ đệm dò mặt, kho nhật ký, tệp trạng thái bot, tệp có hậu tố ngày) làm hỏng ngầm: hai bước của mục 3 "Đổi tên hàng loạt" là đổi dữ liệu ngoài repo cho khớp và tìm phần công cụ không tự đổi phải làm đủ, rồi kiểm bằng cách chạy thật.
- Tên ghép với biến (`khung-0$i.jpg`) lọt qua công cụ và sinh lại tên cũ ở dự án mới: sau khi đổi, tạo thử một dự án rồi chạy `rename.py` trên `~/Movies` phải ra 0.  <!-- keep-old-name -->
- Đổi tên thư mục repo (`bo-nao-david` thành `brain-david`): hook, plist bot, lối tắt skill của Codex, liên kết bộ nhớ, chợ plugin trong `~/.claude/settings.json` đều ghi đường dẫn tuyệt đối; `migrate-device.sh` chuyển thư mục rồi cài lại, và chỉ đổi địa chỉ GitHub khi địa chỉ mới trả lời.  <!-- keep-old-name -->
- Tên tiếng Việt do script tự tạo ngoài repo (tệp nhật ký `keo-chua-duoc.txt`, đuôi hàng chờ `.so-nho.txt`, giá trị trong tệp trạng thái) không có trong bảng đổi tên nên lọt: quét mọi chuỗi có gạch nối trong mã (bước 5), không chỉ tên tệp.  <!-- keep-old-name -->
- Tên một từ cạnh dấu `/` có thể là câu văn ("đọc/ghi"): cụm có chữ có dấu thì không thay.
- Hook đồng bộ cuối phiên tự đẩy bản giữa chừng khi phiên dừng: không hỏng, nhưng phải làm tiếp tới khi nhất quán rồi đẩy lại.
- Đợt đổi tên đầu làm hỏng ngầm ba chỗ, chỉ lộ khi chạy thật: địa chỉ ngoài (lệnh cài Homebrew `.../install.sh` bị dịch thành tên khác), khoá dữ liệu nối hai script (`slides` đổi ở mã Python nhưng không đổi ở mã Node), tên trang trong danh sách thứ tự (`slide-deck.json`) không đổi theo tên tệp. Từ nay công cụ giữ nguyên địa chỉ ngoài, và sau mỗi đợt đổi tên phải chạy thật mọi quy trình bị chạm (dựng bộ trang, tạo dự án video, chụp khung), không chỉ chạy bộ kiểm.
- Đợt đổi tên trong mã 01/12/2026 lộ nhiều chỗ nối giữa Python và JavaScript đã lệch từ trước (Python ghi khoá mà JavaScript không đọc, thư mục ghi một tên mà nơi đọc dùng tên khác, đạo cụ ảnh bìa truyền sai tên): đổi khoá dữ liệu thì đổi cả phía ghi lẫn phía đọc trong cùng một lượt, rồi chuyển dữ liệu ngoài repo (dấu xuất, phiếu việc, trạng thái bot) bằng `migrate-device.sh` và dựng thử một cảnh mẫu.

## 7. Chuyển một dự án video dựng trước đợt đổi tên sang tên mới của mẫu dựng

Viết ngày 06/12/2026 từ lần làm có phiếu chấm đạt ngày 01/12/2026 (dự án `hdbank-global-capital-summit-2026/2026-11-30-big-groups-ai/2-full-version` trong `~/Movies/videos`). Dùng khi một dự án video tạo trước đợt đổi tên trong mã cần dựng tiếp hay giao lại, mà cổng giao `ready-to-post.sh` và phiếu việc báo lỗi vì tệp còn tên khoá cũ.

1. Sao lưu tệp kế hoạch, tệp mặt người và ảnh thử cũ vào `checks/` của dự án trước khi đổi.
2. Dò tên cũ sang tên mới bằng một worktree của phiên bản bộ não trước đợt đổi tên (`git worktree add <thư mục tạm> <mã commit trước đợt đổi tên>`), đối chiếu với [bảng đổi tên](../../knowledge-base/rename-table.md).
3. Lấy `scenes.js` của mẫu dựng hiện hành rồi chỉ thay khối cảnh của dự án vào; không sửa tay tệp cũ cho khớp mẫu mới.
4. Đổi khoá trong khối cảnh theo bảng đổi tên (ví dụ lần mẫu: `layout`, `drawing`, `variant`, `lines`, `nameTag`, `quote`, `highlights`, `route`, loại màn chốt `callToAction`).
5. Sinh lại tệp mặt người bằng `face-position.sh` thay cho đổi tay từng khoá.
6. Màn chốt là cảnh cố định của mẫu, nên không ghi trong bản đồ ý `motion-plan.json`.
7. Chép lại ảnh so sánh phương án vào `checks/motion/alternatives`, rồi đánh dấu lại phiếu việc của dự án từ bước kế hoạch cảnh trở đi.

Tiêu chí nghiệm thu: `work-ticket.py check <thư mục dự án>` đạt, `ready-to-post.sh send` nhận dự án, chụp khung thử không lỗi, và `rename.py` chạy trên thư mục dự án báo 0 thay đổi. Xong thì gỡ worktree tạm bằng `git worktree remove <thư mục tạm>`.
