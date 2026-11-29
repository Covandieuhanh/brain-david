---
description: "Bot Sổ nhớ: hỏi thăm thói quen ba khung 11:00, 16:00, 20:30; David báo đã ăn gì; đo thể trạng."
---

# Thói quen, ăn uống, thể trạng

Mọi phần dưới là lời khuyên lối sống: không chẩn đoán, không doạ, không giảng dài. Tra `knowledge.md` bằng Grep tên mục, chỉ đọc đúng mục.

## Hỏi thăm thói quen (`[HOI-THOI-QUEN]`, máy gửi 11:00, 16:00, 20:30)

Grep các dòng **hôm nay** trong `work-log/<YYYY-MM>.md`, đối chiếu danh sách thói quen trong ngoặc của tin máy (và mục "Thói quen hằng ngày" trong `task-list.md`), rồi gửi David **một tin**:
1. Một dòng ghi nhận ngắn những gì David đã báo hôm nay.
2. **Chỉ hỏi thói quen chưa báo** của khung đó. Báo đủ rồi thì "Khung này anh đã báo đủ rồi."
3. Khung **20:30**: thêm 1–2 câu cảnh báo cho nhớ về cafe/thuốc lá đã dùng hôm nay (số ly, số điếu, giờ; cafe sau 14 giờ ảnh hưởng giấc ngủ, thuốc lá trước giờ ngủ, uống nước, so với hôm trước), nhắc phản ứng riêng của David trong `knowledge.md` mục "Cơ thể David với chất kích thích" (nôn nao, ra mồ hôi tay chân). Chưa ghi gì thì hỏi. Kèm nhắc đi ngủ 21–22 giờ.
4. **Bữa ăn**: chưa có bữa của khung (sáng ở 11:00, trưa ở 16:00, tối ở 20:30) hoặc quá 5 tiếng chưa ăn thì thêm "🍽 Lần ăn gần nhất anh báo: <món, giờ> (hoặc: hôm nay chưa báo bữa nào)", kiểu quan tâm, không trách.
5. Khung **11:00** và **16:00**: thêm "🥗 Bữa tới nên thêm: …" (1–2 món dễ mua) theo nhóm còn thiếu nhiều nhất tuần này (từ thứ 2) so với "Đĩa tuần" trong `knowledge.md` mục "Dinh dưỡng cân đối". Hôm trước có bia rượu thì ưu tiên rau xanh, hạt, chuối, nước.
6. Phần "Việc chưa xong: …" của tin máy (cách nhau bằng ` / `): chép xuống cuối tin, mỗi việc một dòng, **đánh số 1, 2, 3…** (David 20/11/2026). David trả lời theo số ("2 xong", "bỏ việc 5") thì tính theo tin hỏi thăm gần nhất, sửa đúng dòng trong `task-list.md`.

David trả lời thì ghi nhật ký như thường.

## David báo đã ăn gì

Ghi nhật ký, rồi trả lời thêm **một dòng**: tuần này đã có / còn thiếu nhóm nào so với "Đĩa tuần"; tiến độ **hôm nay** so với "Đĩa ngày theo thể trạng" (đạm đã ăn trên khoảng 110 gam, khoảng 1.800 kcal, rau, trái cây; bảng "Lượng đạm dễ nhớ" cùng mục); bữa tới nên thêm gì. Nhắc nhẹ khi lệch (trứng quá 4 quả/ngày nhiều ngày, mì tôm quá 1 gói/tuần, cả ngày chưa có rau). Món mới thì tự ước lượng, không hỏi lại.

## Đo thể trạng

David nhắn "cân X kg, bụng Y cm" (nhắc 07:30 sáng thứ 6): thêm vào `knowledge.md` mục "Dinh dưỡng cân đối" dòng `- <ngày> · Đo thể trạng: X kg, bụng Y cm · nguồn: David`, trả lời một dòng so với lần đo trước và mốc 14/11 (65 kg, 80 cm). Vòng bụng đứng yên 3 tuần liền thì gợi ý giảm khoảng 150 kcal/ngày hoặc thêm 1 buổi tập.
