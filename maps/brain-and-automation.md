---
description: Bản đồ bộ não và tự động hoá — luật, thói quen làm việc, quy ước liên kết và đặt tên, ghi nhớ quy tắc, cài đặt và đồng bộ GitHub, bot Sổ nhớ, lịch tự chạy, skill công cụ (hỏi, tự học, tái bản, tin nhắn, trình duyệt, trang cuộn), lưu trữ.
---

# Bộ não và tự động hoá

Gốc: [bản đồ bộ não](README.md).

## Danh mục tầng gốc

Danh mục tám tệp lấy theo [bảng phân tầng](../knowledge-base/layers.json). Tài liệu chỉ đường và tài liệu nội dung đều có thể nằm ở tầng này.

| Phần | Nội dung | Nguồn |
|---|---|---|
| Mục tiêu | Điều David muốn đạt và mục tiêu sử dụng bộ não | [Mục tiêu](../knowledge-base/goals.md) |
| Hồ sơ và lằn ranh | Bối cảnh về David để hiểu và thực hiện mục tiêu | [Hồ sơ David](../knowledge-base/david.md) |
| Tư duy | Bóc tách, Hành động, Học và thay đổi, R&D (Nghiên cứu và phát triển). Khối Hành động dùng Mục tiêu → Kế hoạch → Quy trình → Thực thi, rồi xét Kết quả hoặc Vấn đề | [Tư duy gốc](../knowledge-base/root-thinking.md) |
| Kinh doanh | Tài chính, Thị trường, Con người, ba phần doanh nghiệp, chín kỹ năng và ba bước Đào tạo → Áp dụng → Thay đổi | [Mô hình kinh doanh](../knowledge-base/business-model.md) |
| Học và cập nhật | Bốn tầng, tiếp nhận thông tin, thăng cấp, vòng học, đánh giá và điều kiện đổi gốc | [Trục tri thức](../knowledge-base/knowledge-axis.md) |
| Luật vận hành | Ngôn ngữ, khung bốn bước và điểm duyệt, chữ video đúng lời David, quyền riêng tư, ưu tiên lời mới nhất và đồng bộ | [AGENTS](../AGENTS.md) |
| Nạp chỉ dẫn | Điểm vào trong repo và chỉ dẫn toàn cục cho các phiên Claude | [CLAUDE](../CLAUDE.md) · [Chỉ dẫn toàn cục](../knowledge-base/global-instructions.md) |

## Luật và cách làm việc
- [AGENTS](../AGENTS.md) — Cửa vào cho mọi AI: thứ tự đọc, sáu luật, trỏ tới cây quy trình.
- [work-ticket](../automation/work-ticket/README.md) — **Phiếu việc (quy trình phiếu việc, mã A10)**: buộc mọi AI (Claude, Codex) đi đủ từng bước của quy trình theo thứ tự, có bằng chứng; cổng giao chặn video chưa qua phiếu; bảng xếp mọi quy trình vào hai không gian làm việc (quy trình nào có danh sách bước riêng, quy trình nào đi qua phiếu quy trình gốc); cài cho Codex bằng `install-brain.sh --codex`.
- [process-tree](../process-tree.md) — **Cây quy trình**: quy trình gốc 7 bước cho mọi việc, rồi nhánh, rồi quy trình cụ thể (câu David hay nói, file quy trình, tiêu chí nghiệm thu); công cụ kiểm tra `automation/check-process-tree.py`.
- [CLAUDE](../CLAUDE.md) — Cấu hình Claude Code của repo, nạp AGENTS.md.
- [global-instructions](../knowledge-base/global-instructions.md) — Luật chung mọi phiên (bản gốc ~/.claude/CLAUDE.md).
- [root-thinking](../knowledge-base/root-thinking.md) — **Tư duy gốc (tầng 0 (trục))**: cách nghĩ khi làm mọi việc, bốn khối Bóc tách · Hành động (vòng kết quả hoặc vấn đề) · Học và thay đổi · R&D (Nghiên cứu và phát triển); nguồn: [17 phiếu học](../references/root-thinking/README.md).
- [knowledge-axis](../knowledge-base/knowledge-axis.md) — **Trục tri thức (tầng 0 (trục))**: cách bộ não tiếp nhận, xử lý, học, nâng cấp mọi thông tin, dựng theo cách mô hình AI được làm ra (dữ liệu → chưng cất → phản hồi → đánh giá → ra bản).
- [quiz toàn bộ não](../knowledge-base/quiz/README.md) — Bộ đánh giá của trục: tình huống từ phản hồi của David và các trường hợp thực hành dành cho phiên mới.
- [working-standards](../skills/working-standards.md) — Nguyên lý làm việc chung mọi skill đọc trước (tầng 1 (nguyên lý)): khi hai điều ngược nhau, đầu việc, có quy trình thì tự động hoàn toàn (chưa có thì duyệt bốn phần), trong lúc làm, cuối việc, giữ phiên gọn, tài liệu và nguồn.
- [shared-operating-procedure](../skills/shared-operating-procedure.md) — Cách làm từng bước của chuẩn mực (tầng 2 (quy trình), cùng số mục): lệnh, mẫu bốn phần, câu báo, soát sau việc, ghi sổ, dọn dẹp thiết bị, push lên GitHub.
- [link-conventions](../knowledge-base/link-conventions.md) — Bộ quy tắc liên kết của bộ não — mô tả đầu file, đường nối, bản đồ nội dung, chỉ mục tự sinh, ghi chú kiến thức, công cụ kiểm tra; để Claude tra nhanh, ít token, không sót.
- [glossary](../knowledge-base/glossary.md) — Hệ thuật ngữ, định nghĩa, phạm vi sử dụng và quy ước đặt tên.
- [index-catalog](../knowledge-base/index-catalog.md) — Chỉ mục tự sinh của bộ não — mỗi file .md một dòng (đường dẫn, mô tả, số file nối tới); Claude grep file này trước khi tìm toàn repo.
- [customer-pain-research](../automation/customer-pain-research/README.md) — Quy trình tổng hợp nỗi đau khách hàng từ nhiều nguồn và nhiều AI (mã A17), vì mọi tài liệu bán phải bắt đầu từ nỗi đau thật của khách.
- [sales-package](../automation/sales-package/README.md) — Quy trình đóng một cách làm việc đang vận hành thành sản phẩm bán (mã A18): kiểm thị trường trước, quy tắc đo viết từ đầu.
- [channel-setup](../automation/channel-setup/README.md) — Quy trình thiết lập bộ nhận diện một kênh YouTube mới (mã B18): đo khán giả hình mẫu trước khi thiết kế ảnh và mô tả.
- [work-app-data](../automation/work-app-data/README.md) — Quy trình tạo lại dự án và công việc trên ứng dụng giao việc bằng tài khoản David (mã C7), có bảng bản mới cho David duyệt trước.

- [Nhật ký công việc](../automation/work-log/README.md) — ghi lịch sử gốc theo phiên và thiết bị, nhập bản xuất và chuyển kho.

## Trạng thái và dự án của bộ não
- [status-report](../status-report.md) — Báo cáo trạng thái: việc đang làm chưa xong, việc chờ David quyết, câu hỏi còn mở, cảnh báo, việc phải nhớ.
- [projects](../projects/README.md) — Thư mục dự án: chỉ giữ file theo dõi việc làm chưa xong; dự án video và thành phẩm nằm ở thiết bị và Drive.
- [knowledge-links](../projects/knowledge-links.md) — Dự án liên kết tri thức (14/11): biến bộ não thành mạng lưới file nối nhau để Claude tra nhanh, ít token; kế hoạch bốn phần và số đo trước / sau.
- [standardize-names](../projects/standardize-names.md) — Bản đồ chuẩn hoá tên toàn bộ (14/11, đã xong): tên cũ đổi sang tên mới theo thuật ngữ kinh doanh tiếng Anh dịch sang tiếng Việt.
- [standardize-skills](../projects/standardize-skills.md) — Dự án chuẩn hoá bộ skill theo thói quen làm việc chung (08/11): các bước, mốc commit, việc còn lại.
- [rule-review](../projects/rule-review.md) — Rà soát luật bộ skill video (08/11), bước 1 của chuẩn hoá skill: luật trùng, lệch, cần gộp.
- [upgrade-4](../projects/upgrades/upgrade-4.md) — Nâng cấp 4 (20/11): công cụ đo đổi sang đo trùng / rối, video gần trùng 49 xuống 16.
- [upgrade-5](../projects/upgrades/upgrade-5.md) — Nâng cấp 5 (20/11): trục tri thức, gắn tầng, bộ kiểm toàn não, luật viết đủ từ.
- [republish-3](../projects/upgrades/republish-3.md) — Tái bản 3 toàn bộ bộ não (mở 14/11): theo dõi chung, file từng phiên con.
- [restructure-2](../projects/upgrades/restructure-2.md) — Tái bản lần 2 toàn bộ bộ não (10/11): điều phối các phiên con, mốc, kết quả.
- [restructure-2-brain](../projects/upgrades/restructure-2-brain.md) — Tái bản 2 (10/11), phần bộ não: AGENTS.md, CLAUDE.md, david.md, working-standards.
- [restructure-2-questions](../projects/upgrades/restructure-2-questions.md) — Tái bản 2 (10/11), phần bộ hỏi skill requirements-gathering.
- [restructure-2-memory](../projects/upgrades/restructure-2-memory.md) — Tái bản 2 (10/11), phần dọn ghi nhớ memory: gộp, bỏ, chuyển lưu trữ.

## Ghi nhớ quy tắc và bộ não (sổ quyết định)
- [MEMORY](../knowledge-base/memory/MEMORY.md) — Mục lục bộ nhớ: mỗi ghi nhớ một dòng.
- [rule-installed-tools-into-skills](../knowledge-base/memory/rule-installed-tools-into-skills.md) — Công cụ David đã tải/cài (ví dụ: pyannote) là để nâng skill — công cụ giúp việc tốt hơn thì Claude đưa thẳng vào skill dựng video, không để công cụ không được dùng (2026-11-07)
- [rule-david-md-fixed-facts-only](../knowledge-base/memory/rule-david-md-fixed-facts-only.md) — knowledge-base/david.md chỉ ghi điều cố định đã chốt; ý tưởng, góp ý đang cân nhắc ghi ở projects/idea-list.md
- [rule-four-part-plan-approval](../knowledge-base/memory/rule-four-part-plan-approval.md) — Có quy trình thì tự động hoàn toàn, cần đổi thì sửa quy trình; chưa có quy trình thì trình bốn phần, David duyệt rồi mới làm; việc tự chạy hiện thành phiên trong app.
- [rule-double-confirm-process-change](../knowledge-base/memory/rule-double-confirm-process-change.md) — Yêu cầu khác quy trình thì hỏi xác nhận hai lần rồi mới sửa quy trình
- [rule-standalone-wording](../knowledge-base/memory/rule-standalone-wording.md) — Lời văn tự đủ nghĩa: gọi đủ tên thay cho mã, số luật, số tầng
- [rule-shared-trainer-package](../knowledge-base/memory/rule-shared-trainer-package.md) — Gói trainer công nghệ chỉ dạy một kỹ năng thuần, cách làm chung bằng AI và máy của học viên; không tư duy, không chi tiết riêng của David
- [rule-suggestions-for-david-to-choose](../knowledge-base/memory/rule-suggestions-for-david-to-choose.md) — Tài nguyên vào, kết quả ra: đã có quy trình nên Claude tự làm một mạch theo mặc định skill, ghi "đã chọn X vì Y", không hỏi.
- [rule-learning-is-additive](../knowledge-base/memory/rule-learning-is-additive.md) — Học video mẫu mới là BỔ SUNG vào skill, không thay thế những gì David đã sửa; lỗi cũ đã sửa không được quay lại; số của khung dọc không dùng cho khung ngang (2026-11-08)
- [rule-results-over-speed](../knowledge-base/memory/rule-results-over-speed.md) — David ưu tiên làm đúng quy trình và có kết quả hơn làm nhanh; bước nào cần kết quả render thì chờ, chỗ chưa rõ thì trao đổi (2026-11-05)
- [rule-do-not-run-davids-tasks](../knowledge-base/memory/rule-do-not-run-davids-tasks.md) — Không tự chạy, chạy tiếp, dừng hay làm lại việc David tạo (render, việc dựng…) khi David chưa ra lệnh — kể cả khi chính Claude đã ngắt việc đó
- [rule-skills-self-improve](../knowledge-base/memory/rule-skills-self-improve.md) — Sáu luật AGENTS 12/11/2026: skill, giọng văn, luật kênh tự học theo hình mẫu có số liệu, phần sửa tự chạy theo quy trình, báo sau; bỏ luật 'con người làm trung t…
- [rule-no-interface-mods](../knowledge-base/memory/rule-no-interface-mods.md) — Không dùng mod giao diện: David gỡ hết savvy-progress, collision-guard, goal-meter, Sổ việc (13/11/2026)
- [rule-davids-content](../knowledge-base/memory/rule-davids-content.md) — Vai trò chia rõ — David tự xây nội dung, nói tự do có cảm xúc; skill lo hình. Người xem làm trung tâm; học kênh lớn ở nhịp và cách trình bày (2026-11-05, gộp 10/11)
- [rule-telegram-autorun-sessions](../knowledge-base/memory/rule-telegram-autorun-sessions.md) — Phiên việc giao qua Telegram: có quy trình thì tự làm tới kết quả (chưa có thì trình bốn phần), ghi sổ; chỉ hỏi khi đăng/gửi, tốn tiền, đẩy đè GitHub, xoá ổ đĩa; mọi phiên…
- [rule-root-thinking](../knowledge-base/memory/rule-root-thinking.md) — Lời David đặt bộ tư duy gốc, khung cố vấn làm nền tảng, học từ những chuyên gia hàng đầu thế giới (23/11).
- [rule-knowledge-axis](../knowledge-base/memory/rule-knowledge-axis.md) — Lời David chốt trục tri thức cố định cho việc kaizen bộ não (20/11).
- [rule-edit-in-place-republish](../knowledge-base/memory/rule-edit-in-place-republish.md) — Đổi luật thì sửa thẳng câu cũ (không chồng câu "bổ sung/thay luật", không ngày trong bản luật); định kỳ tái bản TOÀN BỘ bộ não một đợt khi công cụ đo chồng chéo báo…
- [rule-test-with-short-segment](../knowledge-base/memory/rule-test-with-short-segment.md) — Thử skill dựng video thì chỉ dùng một đoạn ngắn TRỌN VẸN MỘT Ý (không cố định số giây), không chạy cả video dài
- [rule-ask-yourself-when-unclear](../knowledge-base/memory/rule-ask-yourself-when-unclear.md) — Tự nhận diện lúc cần hỏi David (câu mơ hồ / đọc chính tả lệch, mâu thuẫn luật, việc tốn kém khó đảo ngược…) — không tự đoán rồi làm
- [knowledge-base-github-source-of-truth](../knowledge-base/memory/knowledge-base-github-source-of-truth.md) — GitHub brain-david là bản gốc của bộ não — có gì mới cho skill/não thì ĐẨY NGAY (bắt buộc); chỉ giữ mẫu, form, luật, hồ sơ; sản phẩm ở lại máy/tài khoản làm ra nó
- [knowledge-base-profile-and-filter](../knowledge-base/memory/knowledge-base-profile-and-filter.md) — Hồ sơ David ở ~/.claude/david.md (ba hướng nghề, mô hình kinh doanh); mọi tài nguyên phải qua bộ lọc khối lọc nội dung (khối 00) trước khi dựng; luật kênh ở brand-profiles/channel.json
- [knowledge-base-naming-convention](../knowledge-base/memory/knowledge-base-naming-convention.md) — Hai lớp ngôn ngữ ở mọi nơi làm việc: tên máy đọc tiếng Anh đủ chữ, chữ bên trong tiếng Việt có dấu
- [device-folder-layout](../knowledge-base/memory/device-folder-layout.md) — Bố cục thư mục trên MacBook của David (dọn 07/11 và 11/11/2026, đổi tên 14/11) — Mac chỉ giữ việc đang làm, còn lại ở Drive; App notion đã bỏ (chỉ máy này, khôn…
- [knowledge-base-company-brain](../knowledge-base/memory/knowledge-base-company-brain.md) — việc công ty Veltrix làm ở bộ não riêng ~/Documents/brain-veltrix (kho private veltrix), Văn Phòng Shop đã chuyển vào

## Cài đặt, đồng bộ, GitHub
- [](../README.md) — Trang đầu repo trên GitHub.
- [setup-guide](../setup-guide.md) — Hướng dẫn cài đặt bộ não lên máy mới / nơi khác từ GitHub: lệnh cài, lối tắt, bot, lịch, cái gì không lên GitHub.

## Bot, lịch, công cụ trên máy
- [research](../agents/research.md) — Đọc tài liệu dài, tìm thông tin trong file hay trên web, tóm tắt ngắn gọn bằng tiếng Việt. Dùng cho việc cần đọc hoặc tìm nhiều mà không cần ra quyết định; trả kết…

## Skill công cụ
- [requirements-gathering](../skills/requirements-gathering/SKILL.md) — Cách hỏi khi trình bốn phần (Mục tiêu · Kế hoạch · Quy trình · Thực thi) trước việc chưa có quy trình — hỏi theo vòng từ góc nhìn chuyên gia thực chiến, mỗi điểm cần chốt…
- [continuous-learning](../skills/continuous-learning/SKILL.md) — Tự học, cải tiến liên tục: nhìn lại tuần, học hình mẫu có số liệu, học thành skill, và Việc 4 (nâng cấp bộ não) **Nâng cấp** định kỳ cả bộ não (đo trước / sau, chưng cất, cắt giảm, tái cấu trúc).
- [changelog continuous-learning](../skills/continuous-learning/references/changelog.md) — Nhật ký thay đổi skill continuous-learning và máy đếm / ghi tín hiệu.
- [continuous-learning 2026-11-15](../projects/continuous-learning/2026-11-15.md) — Phiếu tự học tuần 15/11: điều lặp, đã sửa, gộp ghi nhớ 47 thành 40, việc tuần sau.
- [Trường hợp lập bảng giao việc hội thảo](../projects/continuous-learning/2026-11-26.md#trường-hợp-lập-bảng-giao-việc-hội-thảo) — Phản hồi thực tế về việc đọc nguồn, phân ban và chia từng việc để giao.
- [continuous-learning 2026-11-26](../projects/continuous-learning/2026-11-26.md) — Phiếu tự học tuần 26/11: ba điều lặp, lỗi mã hoá trên Windows, đề xuất thăng cấp, các chỗ đã sửa.
- [restructure](../skills/restructure/SKILL.md) — Dọn luật — bước 4 của Nâng cấp: mỗi luật một nguồn duy nhất, không ngày, không câu trùng; công cụ đo chồng chéo chỉ cảnh báo khi có trùng lặp / rối.
- [browser-control](../skills/browser-control/SKILL.md) — Automate browser interactions, test web pages and work with Playwright tests.
- [scroll-page-design](../skills/scroll-page-design/SKILL.md) — >
- [history](../skills/restructure/history.md) — Lịch sử nâng cấp (trước 20/11 gọi là tái bản): mỗi đợt một dòng, mốc cho công cụ đo chồng chéo.

**Tài liệu browser-control**
- [run-code](../skills/browser-control/references/run-code.md) — Điều khiển trình duyệt: chạy mã Playwright tuỳ ý (run-code).
- [attach-to-pull-request](../skills/browser-control/references/attach-to-pull-request.md) — Điều khiển trình duyệt: đính kèm ảnh chụp, video vào pull request bằng gh.
- [simulate-request](../skills/browser-control/references/simulate-request.md) — Điều khiển trình duyệt: chặn, giả lập, sửa yêu cầu mạng (request mocking).
- [playwright-test](../skills/browser-control/references/playwright-test.md) — Điều khiển trình duyệt: chạy bộ kiểm thử Playwright.
- [session-management](../skills/browser-control/references/session-management.md) — Điều khiển trình duyệt: nhiều phiên trình duyệt tách biệt, giữ trạng thái.
- [record-video](../skills/browser-control/references/record-video.md) — Điều khiển trình duyệt: quay video phiên tự động (WebM).
- [create-test](../skills/browser-control/references/create-test.md) — Điều khiển trình duyệt: viết và sửa kiểm thử Playwright (plan → generate → heal).
- [tracing](../skills/browser-control/references/tracing.md) — Điều khiển trình duyệt: ghi vết (trace) để gỡ lỗi.
- [element-attributes](../skills/browser-control/references/element-attributes.md) — Điều khiển trình duyệt: xem thuộc tính phần tử DOM (id, class, data-*).
- [archive-status](../skills/browser-control/references/archive-status.md) — Điều khiển trình duyệt: quản lý cookie, localStorage, trạng thái lưu trữ.

**Tài liệu scroll-page-design**
- [changelog](../skills/scroll-page-design/changelog.md) — Sổ thay đổi skill thiết kế trang cuộn.
- [recognition-signs](../skills/scroll-page-design/samples/recognition-signs.md) — Thiết kế trang cuộn: sổ dấu hiệu nhận dạng mỗi trang đã làm để không lặp.
- [fly-through-world](../skills/scroll-page-design/references/fly-through-world.md) — Thiết kế trang cuộn: chế độ bay xuyên một thế giới liên tục (worldflight).
- [approved-collection](../skills/scroll-page-design/references/approved-collection.md) — Thiết kế trang cuộn: chuẩn 10 trang đã duyệt.
- [feeling](../skills/scroll-page-design/references/feeling.md) — Thiết kế trang cuộn: trục cảm xúc người xem đi qua trang.
- [striving-depth](../skills/scroll-page-design/references/striving-depth.md) — Thiết kế trang cuộn: chiều sâu nhiều lớp cho phần đầu trang (hero).
- [design-taste](../skills/scroll-page-design/references/design-taste.md) — Thiết kế trang cuộn: chuẩn tối thiểu về gu thẩm mỹ, người làm đọc trước khi viết mã.
- [verification](../skills/scroll-page-design/references/verification.md) — Thiết kế trang cuộn: kiểm chứng desktop, điện thoại, giảm chuyển động.
- [resources](../skills/scroll-page-design/references/resources.md) — Thiết kế trang cuộn: tạo ảnh, video bằng kie.ai và mã hoá để cuộn.
- [world](../skills/scroll-page-design/references/world.md) — Thiết kế trang cuộn: chọn thế giới (định hướng nghệ thuật) của trang.
- [device](../skills/scroll-page-design/references/device.md) — Thiết kế trang cuộn: 9 cách cuộn làm đổi trang (bộ thiết bị).
- [uniqueness](../skills/scroll-page-design/references/uniqueness.md) — Thiết kế trang cuộn: trục cấu trúc, bài học từ 4 trang đã làm.

## Nghiên cứu về cách dùng AI
- [research](../research/README.md) — Thư mục nghiên cứu: tài liệu đã tra cứu để ra quyết định hoặc nâng cấp skill, số liệu nhanh lỗi thời.
- [learn-from-16-lessons-1000-hours-claude-2026-11-14](../research/learn-from-16-lessons-1000-hours-claude-2026-11-14.md) — Nghiên cứu bài 16 bài học sau 1000 giờ dùng Claude (Nhật Anh AI, 14/11): ý áp dụng cho bộ não.

## Lưu trữ (không làm theo)
- [knowledge-base-brain-repository](../knowledge-base/memory/archive/knowledge-base-brain-repository.md) — Repo riêng tư Covandieuhanh/brain-david là bộ não dùng chung cho mọi AI; bản trên máy ở ~/Documents/brain-david; "cập nhật não" nghĩa là chạy automation/sync.sh --push
- [video-loudness-standard](../knowledge-base/memory/archive/video-loudness-standard.md) — Chuẩn âm lượng chung David chốt cho mọi video: nhạc thấp hơn giọng khoảng 23 dB lúc nói, cả bài -14 LUFS; giọng nhỏ kéo lên, nhạc to hạ xuống (2026-11-06)
- [video-vertical-short-no-bar](../knowledge-base/memory/archive/video-vertical-short-no-bar.md) — Video dọc ngắn (Reels/TikTok/Shorts) bỏ thanh thời gian và thẻ cuối; màn chốt hiện chữ trên khung hình, kết ở chữ cuối để tự lặp (2026-11-10)
- [video-always-motion-graphics](../knowledge-base/memory/archive/video-always-motion-graphics.md) — Mọi video phải có motion graphics, tức là điểm nhấn kéo mắt người xem, NHIỀU LOẠI (không chỉ cảnh toàn màn hình): hình vẽ, chữ giải thích, biểu tượng, làm nổi người đang…
- [video-viewer-centered](../knowledge-base/memory/archive/video-viewer-centered.md) — Nguyên tắc định hướng của bộ skill video — người xem làm trung tâm; học kênh lớn ở nhịp và cách trình bày, giữ thẩm mỹ của David (04/11, sửa 08/11)
- [video-edit-by-style-process](../knowledge-base/memory/archive/video-edit-by-style-process.md) — Người dùng dựng video talking-head dọc theo phong cách mẫu bằng skill ~/.claude/skills/edit-video-by-style; người dùng chỉ muốn đưa 2 video rồi nhận MP4 đăng ngay
- [device-documents-cleanup-2026-11-07](../knowledge-base/memory/archive/device-documents-cleanup-2026-11-07.md) — Ngày 07/11/2026 dọn ~/Documents, chỉ còn David.Claude + Obsidian + mk.csv; App notion đã bỏ, mở phiên ở ~/Documents/David.Claude
- [video-podcast-cover-no-face](../knowledge-base/memory/archive/video-podcast-cover-no-face.md) — Lưu trữ: đã gộp vào video-only-own-footage.
- [video-no-technical-labels](../knowledge-base/memory/archive/video-no-technical-labels.md) — Lưu trữ: đã gộp vào video-verbatim-text.
- [video-clarity-over-fancy](../knowledge-base/memory/archive/video-clarity-over-fancy.md) — Lưu trữ: đã gộp vào video-aesthetics-keep-identity-only.
- [video-no-hyperframes](../knowledge-base/memory/archive/video-no-hyperframes.md) — Lưu trữ: đã gộp vào video-app-kit.
- [video-standard-version-2026-11-06](../knowledge-base/memory/archive/video-standard-version-2026-11-06.md) — Lưu trữ: đã gộp vào video-skill-architecture.
- [video-folders-by-episode](../knowledge-base/memory/archive/video-folders-by-episode.md) — Lưu trữ: đã gộp vào video-transfer-via-drive.
- [video-emphasis-label-text](../knowledge-base/memory/archive/video-emphasis-label-text.md) — Lưu trữ: đã gộp vào video-shared-identity.

## Phần riêng Mac chính
- Bot Telegram, lịch tự chạy, trang xem kết quả, công cụ chỉ chạy trên Mac: [bản đồ Mac chính](main-mac.md).
