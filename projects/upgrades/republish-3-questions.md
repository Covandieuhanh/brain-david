---
description: "Tái bản 3 (14/11), phiên con bộ hoi: bảng luật hiện hành, chéo bộ, hỏi David."
---

# Tái bản 3 — bộ hoi

Phiên điều phối: [republish-3.md](republish-3.md). Bản luật: [skills/requirements-gathering/SKILL.md](../../skills/requirements-gathering/SKILL.md). Đợt trước: [restructure-2-questions.md](restructure-2-questions.md).

Công cụ đo lúc mở: dấu ngày 0 · ghi đè 0 · trùng 0 · sửa 4 · 88 dòng, nghĩa là bộ hoi không có chồng chéo. Bảng được lập để tìm chỗ **lệch với bộ khác**.
Ký hiệu nguồn: `hoi` là requirements-gathering/SKILL.md (bản trước tái bản) · `cm` là working-standards.md · `A` là AGENTS.md · `dv` là knowledge-base/david.md · `cd` là knowledge-base/global-instructions.md · `gn:` là ghi nhớ.

## Bảng luật hiện hành
| # | Luật | Nguồn nên ở | Nguồn hiện tại | Ngày chốt gần nhất | Trạng thái |
|---|---|---|---|---|---|
| 1 | **Mọi việc trình đủ 4 phần** (Mục tiêu · Kế hoạch · Quy trình · Thực thi) kèm điểm cần chốt, chờ "duyệt" rồi mới tạo/sửa file; duyệt rồi thì làm trọn liên tục, tự thử tới khi chắc chắn dùng được | **cm mục 2** (luật dùng chung cho mọi skill) | cm:29–33 · hoi:14 · A:24 (luật 2) · dv mục 3.1 · cd:4 · gn:rule-four-part-plan-approval | 14/11 (việc #22) | **trùng** → cm giữ; hoi giữ một dòng trỏ; A luật 2, dv, cd là bản tóm tắt sáu luật / file nạp mỗi phiên, giữ một câu và trỏ về cm (chéo bộ) |
| 2 | Miễn 4 phần: câu hỏi nhanh, tra cứu, giải thích · bot ghi sổ · lịch tự chạy đã duyệt (làm theo lời giao, ghi giả định ở đầu báo cáo) | cm mục 2 | cm:34–35 · hoi:17 · A:24 · dv mục 3.1 · cd:4 | 14/11 | trùng → hoi trỏ; **lệch nhẹ**: cd không có "bot ghi sổ" (chéo bộ) |
| 3 | Cách chọn từng điểm trong 4 phần: skill đã định thì làm đúng, không đề xuất trái mặc định; chưa định thì ghi "chọn X vì Y"; yêu cầu làm được trong mặc định thì giữ mặc định | cm mục 2 | cm:37–41 · hoi:15 · gn:rule-suggestions-for-david-to-choose | 11/11, 14/11 | trùng → hoi trỏ |
| 4 | "Làm đi", "theo skill", "duyệt", hoặc câu không được trả lời thì làm theo đề xuất đứng đầu (mặc định của skill) | cm mục 2 | cm:42 · hoi:18 · gn:rule-suggestions-for-david-to-choose | 11/11 | trùng → hoi trỏ |
| 5 | Skill, giọng văn, luật kênh: `continuous-learning` gom phần sửa vào 4 phần của buổi nhìn lại tuần | A luật 2 / cm mục 2 | hoi:16 · cm:45 · A:24 | 14/11 | trùng → hoi bỏ (đã có ở A, cm) |
| 6 | Sau khi duyệt chỉ dừng lại hỏi khi: đăng/gửi/xoá trên mạng xã hội, mật khẩu · tín hiệu nặng · sửa thông tin trực tiếp về David | cm mục 2 (danh sách) · hoi (định nghĩa tín hiệu nặng) | cm:43–45 · hoi:22 | 14/11 | sống, khớp (cm liệt kê đúng tín hiệu 1, 2, 3, 5) |
| 7 | Sáu tín hiệu buộc Claude tự dừng lại hỏi, cả ở đầu việc lẫn giữa chừng | hoi | hoi:20–28 · gn:rule-ask-yourself-when-unclear | 05/11 | sống |
| 8 | Lúc trình 4 phần: mọi tín hiệu gom vào điểm cần chốt; sau khi duyệt chỉ tín hiệu nặng (1 làm đổi hẳn kết quả, 2, 3 khi đăng/xoá/khó đảo ngược, 5) mới dừng; 4 và 6 thì tự chọn và ghi vào báo cáo | hoi | hoi:22 | 11/11, 14/11 | sống |
| 9 | Giữa chừng: dừng đúng bước bị ảnh hưởng, hỏi một vòng ngắn, phần khác làm tiếp | hoi | hoi:30 | 05/11 | sống |
| 10 | Không hỏi thừa: có mặc định rõ / sửa được ở bản cuối thì tự làm, ghi "đã chọn X vì Y" | hoi | hoi:31 · cm:39 | 11/11 | sống (cm nói cách chọn, hoi nói khi nào không hỏi; không trùng câu) |
| 11 | Claude tự xếp độ sâu theo loại việc (sản phẩm từ tài nguyên: 4 phần gọn · sửa file: một vòng gộp · thiết kế lớn: nhiều vòng · "grill me": nhiều vòng) | hoi | hoi:33–42 · hoi:15 (trùng hàng 1 của bảng) | 14/11 | **trùng trong file** (hoi:15 ↔ bảng) → giữ bảng |
| 12 | Mỗi vòng tối đa 5 câu; cây quyết định: chỉ hỏi câu đã đủ điều kiện | hoi | hoi:44 | 05/11 | sống |
| 13 | Sự thật thì Claude tự tra (song song), quyết định thì hỏi David; không hỏi điều đã có / tra được | hoi | hoi:46 · A:3 ("không hỏi lại điều đã có") | 05/11 | sống |
| 14 | Vòng 1 mở bằng một dòng tên chuyên gia có thật (tối đa 10), không bịa đặt, vòng sau không lặp | hoi | hoi:51 | 05/11 | sống |
| 15 | Mỗi câu: đánh số, tiêu đề, một ý, 2–3 gợi ý với đề xuất đứng đầu, "đồng ý" nghĩa là nhận đề xuất; được dùng AskUserQuestion | hoi | hoi:52 | 08/11 | sống |
| 16 | Hiểu câu trả lời (bằng giọng nói) theo ý, chấp nhận chữ lệch; chỉ hỏi lại khi có thể hiểu theo nhiều cách | hoi | hoi:53 | 05/11 | sống |
| 17 | Thiết kế lớn: ghi ngay từng câu đã chốt vào `projects/interviews/<ngày>-<chủ-đề>.md`, cuối buổi tóm tắt | hoi | hoi:54–55 | 14/11 | sống |
| 18 | Diễn giải 3–6 dòng (làm gì, cho ai, ra gì, ở đâu, luật nào, cái gì không làm) kèm Mục tiêu và 2–4 dòng Tiêu chí nghiệm thu | hoi (Mục tiêu / Tiêu chí nghiệm thu: cm mục 5) | hoi:56 · cm mục 5 | 08/11 | **lệch**: hoi trình "diễn giải" như một bước riêng sau vòng hỏi, chưa ghép vào 4 phần → viết lại: diễn giải nằm trong 4 phần |
| 19 | Chờ duyệt rồi mới tạo/sửa file; David sửa phần nào thì trình lại phần đó | cm mục 2 (luật) · hoi (lời được tính là duyệt) | hoi:57 ("chờ ok") · cm:31–32 ("duyệt") | 14/11 | **lệch chữ**: hoi còn "chờ ok", cm/A dùng "duyệt" → viết lại thống nhất "duyệt" ("ok", "đồng ý", "đúng", "làm đi" tính là duyệt) |
| 20 | Làm xong thì báo cáo theo cm mục 4 | cm mục 4 | hoi:58 | 08/11 | sống, trỏ |
| 21 | Nội dung là của David: không đề xuất mẫu lời cho David nói | nao (chưa có nguồn trong bản luật) · gn:rule-davids-content | hoi:60 ("AGENTS luật 4") · cm mục 0 ("luật nội dung … không phải khuôn") · gn:rule-davids-content | 05/11 | **đường trỏ sai nghĩa**: AGENTS luật 4 nay là mạng xã hội / quyền riêng tư; luật 3 chỉ nói về video → hoi tạm trỏ về cm mục 0 và ghi nhớ; chéo bộ |
| 22 | Tên file thói quen: "thoi-quen mục 2" | — | hoi:8 | — | **cũ**: tên đã đổi thành `working-standards.md` → sửa |
| 23 | Mục tiêu skill: hỏi đúng câu để ra đúng ý ngay lần đầu, cho khách hàng và người xem của cả ba hướng nghề | hoi | hoi:10 | 13/11 | sống |
| 24 | Phiên được giao qua Telegram gửi 4 phần bằng `report.sh "#N ❓ Chờ anh duyệt 4 phần: …"` | cm mục 2 | cm:33 · gn:rule-four-part-plan-approval · gn:rule-telegram-autorun-sessions | 14/11 | sống, không nằm ở hoi (đúng) |

**Nguồn duy nhất của luật "trình 4 phần trước mọi việc, chờ duyệt" (#1, #2):** `skills/working-standards.md` mục 2, vì đây là luật dùng chung cho mọi skill và skill `restructure` bước 4 đặt luật dùng chung ở đó. Skill `requirements-gathering` chỉ là nguồn của **cách hỏi** trong 4 phần (một dòng trỏ). `AGENTS.md` luật 2, `david.md` mục 3.1, `global-instructions.md` là bản tóm tắt / file nạp mỗi phiên: giữ một câu và trỏ về `working-standards.md` mục 2.

## Chéo bộ
- **nao — luật 4 phần (#1, #2):** `AGENTS.md` luật 2 đang sao chép gần đủ luật (miễn, thông tin về David, continuous-learning); `global-instructions.md` và `david.md` mục 3.1 cũng sao chép. Đề xuất: giữ một câu tóm tắt ở mỗi nơi (vì được nạp mỗi phiên) và trỏ về `working-standards.md` mục 2; phần miễn chỉ ở cm. Lệch nhỏ: `global-instructions.md` thiếu "bot ghi sổ" trong phần miễn. Đợt này không được sửa `david.md` nên ghi lại để David quyết định sau.
- **nao — "nội dung là của David, không khuôn lời" (#21):** sau khi đổi sáu luật, luật này không còn nguồn duy nhất trong bản luật (AGENTS luật 3 chỉ nói về video; luật 4 nay là mạng xã hội). Hiện chỉ còn ghi nhớ `rule-davids-content`, câu chung ở cm mục 0, và `hermes/handover-to-hermes.md` luật 4. Đề xuất bộ nao chốt nguồn (cm mục 0 là phù hợp nhất), rồi hoi trỏ về đó. Hoi tạm trỏ về cm mục 0 và ghi nhớ.
- **nao — cm mục 2 "diễn giải + chờ ok"** khi sửa thông tin trực tiếp về David: nay đã là 4 phần và "duyệt" (A luật 2). Đề xuất bộ nao đổi chữ "chờ ok" thành "duyệt" cho thống nhất.
- **memory-note:** `rule-suggestions-for-david-to-choose` còn mô tả có ngày, "thay luật 06/11" và đoạn nối thêm "14/11/2026 (việc #22)" ở cuối; `rule-telegram-autorun-sessions` có hai đoạn nối "14/11/2026 (việc #…)", nên gộp vào phần thân cho gọn. `rule-ask-yourself-when-unclear` trỏ đúng `requirements-gathering` mục "Sáu tín hiệu" (tên mục giữ nguyên).

## Hỏi David
1. **Skill cũ `ask-experts` vẫn được đồng bộ từ claude.ai** (`~/.claude/skills/synced/…/ask-experts/SKILL.md`, hiện trong danh sách skill là `anthropic-skills:ask-experts`): đây là bản cũ trước `requirements-gathering`, với "khoảng 10 chuyên gia", "chờ ok mới tạo file", "không dùng cho việc 1–2 bước", nên lệch với luật 4 phần cho mọi việc, và AI có thể gọi nhầm. ➡️ Đề xuất: David gỡ skill này khỏi claude.ai (Settings → Skills), vì skill nằm ngoài repo, AI không tự gỡ được · hoặc giữ nhưng sửa mô tả để trỏ sang `requirements-gathering`.

## Đã viết lại
- `skills/requirements-gathering/SKILL.md`: mục "Khi nào áp dụng" thu gọn về một dòng trỏ cm mục 2 và phần riêng của skill (#1–#5); bỏ hàng trùng "sản phẩm từ tài nguyên" (#11); ghép diễn giải vào 4 phần, đổi "chờ ok" thành "chờ duyệt" (#18, #19); sửa "thoi-quen" (#22); trỏ "nội dung của David" sang cm mục 0 và ghi nhớ (#21). Không bỏ luật nào, không thêm luật. "Tiêu chí nghiệm thu" giữ 8 dòng, chỉnh chữ dòng 4–5 cho khớp 4 phần.
- Nhật ký: dòng đầu là `## Tái bản 3 — 14/11/2026`.
