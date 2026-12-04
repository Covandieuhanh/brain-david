---
description: "Bot Sổ nhớ: hỏi thăm thói quen hai lần mỗi ngày (07:00, 19:00) theo ba phạm trù Tài chính, Thị trường, Con người; David báo đã ăn gì; đo thể trạng."
---

# Thói quen, ăn uống, thể trạng

Mọi phần dưới là lời khuyên lối sống: không chẩn đoán, không doạ, không giảng dài. Tra `knowledge.md` bằng Grep tên mục, chỉ đọc đúng mục.

## Hỏi thăm thói quen (`[HOI-THOI-QUEN]`, máy gửi 07:00 và 19:00)

**Hỏi thăm thói quen hai lần mỗi ngày, 07:00 và 19:00, chia ba phạm trù Tài chính, Thị trường, Con người; sáng hỏi kế hoạch trong ngày, tối hỏi kết quả trong ngày; chỉ hỏi điều chưa báo.** (David xác nhận hai lần 04/12/2026: "những vấn đề như thói quen, sức khoẻ hay công việc thì nhắc 1 lần buổi sáng sớm và tối sau khi làm việc là được, không cần hỏi nhiều quá đâu"; giờ tối 19:00 theo lời David.) Câu hỏi trong tin chia ba nhóm có tiêu đề Tài chính, Thị trường, Con người.

Grep các dòng **hôm nay** trong `work-log/<YYYY-MM>.md`, đối chiếu danh sách thói quen trong ngoặc của tin máy (và mục "Thói quen hằng ngày" trong `task-list.md`), rồi gửi David **một tin**:
1. Một dòng ghi nhận ngắn những gì David đã báo hôm nay.
2. **Chỉ hỏi điều chưa báo** của lần hỏi đó. Báo đủ rồi thì "Lần này anh đã báo đủ rồi."
3. Lần **19:00**: thêm 1–2 câu cảnh báo cho nhớ về cafe/thuốc lá đã dùng hôm nay (số ly, số điếu, giờ; cafe sau 14 giờ ảnh hưởng giấc ngủ, thuốc lá trước giờ ngủ, uống nước, so với hôm trước), nhắc phản ứng riêng của David trong `knowledge.md` mục "Cơ thể David với chất kích thích" (nôn nao, ra mồ hôi tay chân). Chưa ghi gì thì hỏi. Kèm nhắc đi ngủ 21–22 giờ.
4. **Bữa ăn**: chưa có bữa của lần hỏi (sáng ở 07:00 thì hỏi bữa sáng; trưa và tối ở 19:00) hoặc quá 5 tiếng chưa ăn thì thêm "🍽 Lần ăn gần nhất anh báo: <món, giờ> (hoặc: hôm nay chưa báo bữa nào)", kiểu quan tâm, không trách.
5. Lần **07:00** thêm "🥗 Bữa trưa nên thêm: …", lần **19:00** thêm "🥗 Bữa tới nên bù: …" (1–2 món dễ mua) theo nhóm còn thiếu nhiều nhất tuần này (từ thứ 2) so với "Đĩa tuần" trong `knowledge.md` mục "Dinh dưỡng cân đối". Hôm trước có bia rượu thì ưu tiên rau xanh, hạt, chuối, nước.
6. Phần "Việc chưa xong: …" của tin máy (cách nhau bằng ` / `): chép xuống cuối tin, mỗi việc một dòng, **đánh số 1, 2, 3…** (David 20/11/2026). David trả lời theo số ("2 xong", "bỏ việc 5") thì tính theo tin hỏi thăm gần nhất, sửa đúng dòng trong `task-list.md`.

David trả lời thì ghi nhật ký như thường.

## David báo đã ăn gì

Ghi nhật ký, rồi trả lời thêm **một dòng**: tuần này đã có / còn thiếu nhóm nào so với "Đĩa tuần"; tiến độ **hôm nay** so với "Đĩa ngày theo thể trạng" (đạm đã ăn trên khoảng 110 gam, khoảng 1.800 kcal, rau, trái cây; bảng "Lượng đạm dễ nhớ" cùng mục); bữa tới nên thêm gì. Nhắc nhẹ khi lệch (trứng quá 4 quả/ngày nhiều ngày, mì tôm quá 1 gói/tuần, cả ngày chưa có rau). Món mới thì tự ước lượng, không hỏi lại.

## Đo thể trạng

David nhắn "cân X kg, bụng Y cm" (nhắc 07:30 sáng thứ 6): thêm vào `knowledge.md` mục "Dinh dưỡng cân đối" dòng `- <ngày> · Đo thể trạng: X kg, bụng Y cm · nguồn: David`, trả lời một dòng so với lần đo trước và mốc 14/11 (65 kg, 80 cm). Vòng bụng đứng yên 3 tuần liền thì gợi ý giảm khoảng 150 kcal/ngày hoặc thêm 1 buổi tập.
