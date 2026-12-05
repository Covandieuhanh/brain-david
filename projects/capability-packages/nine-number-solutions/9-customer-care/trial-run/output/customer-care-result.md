# Kết quả chạy thử giải pháp Chăm sóc khách hàng: Phòng tập Bền Sức

Ngày chạy: 10/12/2026 (thứ Năm). Nguồn: bốn tệp trong thư mục sample-input (sổ khách lễ tân, tin nhắn khách trong tuần, ghi chép chị Thu, ghi chép anh Long). Công ty mẫu, mọi tên và số liệu là giả định. Trí tuệ nhân tạo không gửi tin nào; mọi tin dưới đây do người chăm sóc tự gửi.

Quy ước che dữ liệu: số tài khoản, thông tin sức khoẻ và số giấy tờ đều thay bằng `[đã che]`. Số điện thoại chỉ giữ ba chữ số cuối.

---

## Bước 1. Gom sổ khách, che dữ liệu nhạy cảm, loại trùng

Sổ gốc có 13 dòng và 10 người. Dòng gộp theo ba chữ số cuối của số điện thoại: Lan Anh (2 dòng), Quốc Dũng và "Dũng (Quốc Dũng)" (2 dòng), Thu Hà (2 dòng).

| Tên (3 số cuối điện thoại) | Số lần mua | Ngày mua gần nhất | Tổng tiền (đồng) | Ghi chú |
|---|---|---|---|---|
| Hải (301) | 1 | 05/09/2026 | 1.500.000 | Tập buổi sáng; hay hỏi anh Long |
| Lan Anh (166) | 2 | 03/06/2026 | 7.700.000 | Gói 12 tháng ngày 10/01/2026 (5.000.000) và 10 buổi huấn luyện riêng ngày 03/06/2026 (2.700.000). Khách thân, hay giới thiệu bạn |
| Mai (540) | 1 | 02/12/2026 | 600.000 | Được Lan Anh giới thiệu. Không phải bạn Mai Chi (lễ tân) |
| Quốc Dũng (212) | 2 | 20/10/2026 | 1.200.000 | Gộp hai tên trong sổ. Tập buổi tối |
| Thu Hà (877) | 2 | 20/06/2026 | 3.000.000 | Hai gói 3 tháng |
| Bảo Ngọc (629) | 1 | 14/11/2026 | 600.000 | |
| Tiến Đạt (395) | 1 | chưa rõ | 1.500.000 | Lễ tân quên ghi ngày mua |
| Thanh Vân (718) | 1 | 08/11/2026 | 600.000 | |
| Hoàng Nam (478) | 1 | 10/02/2026 | 5.000.000 | Ghi chú sức khoẻ: `[đã che]`. Hồ sơ giấy: `[đã che]` |
| Gia Bảo (903) | 1 | 25/11/2026 | 150.000 | Buổi tập thử, chưa mua gói |

- Tổng số khách: 10. Tổng tiền: 21.850.000 đồng.
- Ô thiếu: ngày mua của Tiến Đạt ghi "chưa rõ".
- Dữ liệu nhạy cảm đã che: số tài khoản của Quốc Dũng, thông tin sức khoẻ của Quốc Dũng và Hoàng Nam, giấy tờ tuỳ thân của Hoàng Nam.

## Bước 2. Tính giá trị mỗi khách và phân nhóm theo hạn dùng

Quy tắc hạn theo bảng giá chị Thu: gói 1 tháng dùng 30 ngày, gói 3 tháng dùng 90 ngày, gói 12 tháng dùng 365 ngày. Mốc tạm: 7 ngày và 30 ngày. Gói 10 buổi huấn luyện riêng dùng trong 6 tháng, tính riêng, không dùng để xếp nhóm.

| Tên | Ngày hết hạn | Còn lại hoặc quá hạn | Nhóm | Nhãn |
|---|---|---|---|---|
| Lan Anh | 10/01/2027 (gói 12 tháng) | còn 31 ngày | còn hạn | |
| Mai | 01/01/2027 | còn 22 ngày | còn hạn | |
| Hoàng Nam | 10/02/2027 | còn 62 ngày | còn hạn | |
| Bảo Ngọc | 14/12/2026 | còn 4 ngày | sắp hết hạn | |
| Hải | 04/12/2026 | quá 6 ngày | cần nhắc | |
| Quốc Dũng | 19/11/2026 | quá 21 ngày | cần nhắc | đang khiếu nại |
| Thu Hà | 18/09/2026 | quá 83 ngày | đã rời | |
| Thanh Vân | 08/12/2026 | quá 2 ngày | chờ đối chiếu | |
| Tiến Đạt | chưa rõ | chưa rõ | chưa rõ | |
| Gia Bảo | không có | không có | chưa mua gói | |

Đếm theo nhóm: còn hạn 3 · sắp hết hạn 1 · cần nhắc 2 · đã rời 1 · chờ đối chiếu 1 · chưa rõ 1 · chưa mua gói 1. Cộng lại bằng 10, đúng tổng số khách.

Ghi chú theo khách:
- Lan Anh: gói 10 buổi huấn luyện riêng có hạn riêng 03/12/2026, đã quá 7 ngày. Số buổi đã tập lệch nhau: anh Long nhớ đã tập 6 buổi, còn 4; Lan Anh nhớ đã tập 5 buổi. Cả hai số đều ghi, không chọn một. Việc chờ chủ, xem bước 8.
- Thu Hà: sổ xếp "đã rời", nhưng tin ngày 06/12 cho thấy vẫn đang liên hệ. Chủ cần đối chiếu.
- Thanh Vân: khách báo đã chuyển 600.000 đồng ngày 08/12, ngân hàng chưa hiện. Không ghi "đã gia hạn". Việc chờ chủ: đối chiếu khoản tiền.
- Quốc Dũng: xin hoàn tiền gói tháng 10. Nhóm theo ngày vẫn là "cần nhắc", nhãn "đang khiếu nại": không gửi tin gia hạn hay giới thiệu.

Tổng tiền: 21.850.000 đồng.
Tỷ lệ mua lại: 3 trên 10 khách có dòng mua, tức 30 phần trăm. Ba khách mua từ 2 lần trở lên: Lan Anh, Quốc Dũng, Thu Hà. Nếu không tính buổi tập thử của Gia Bảo làm một lần mua, mẫu số là 9 và tỷ lệ là 33 phần trăm.

## Bước 3. Chương trình giới thiệu có thưởng

Luật chương trình (bốn dòng):
1. Người giới thiệu: khách đang là khách của phòng tập.
2. Khách mới: khách chưa từng mua.
3. Điều kiện tính thưởng: khách mới đã mua và đã trả tiền, có dòng mua trong sổ khách do phòng tập ghi.
4. Mức thưởng: chờ chủ chốt. Hai phương án chị Thu đã nói: tặng 2 buổi tập với huấn luyện viên, hoặc giảm 200.000 đồng trừ vào lần gia hạn. Chị Thu sẽ hỏi anh Long rồi chốt tuần sau.

Bảng theo dõi giới thiệu:

| Người giới thiệu | Người mới | Ngày người mới mua | Số tiền (đồng) | Điều kiện đạt chưa | Thưởng | Ghi chú |
|---|---|---|---|---|---|---|
| Lan Anh (166) | Mai (540) | 02/12/2026 | 600.000 | có | chờ chủ chốt | Dòng mua có trong sổ |
| Thu Hà (877) | Linh (chưa có trong sổ) | chưa có | chưa có | chưa | chờ chủ chốt | Tin 06/12 báo bạn Linh sẽ tập thử cuối tuần; chưa mua |

Lời hứa chưa thực hiện (để chủ quyết cách thực hiện, không để trong bảng thưởng):
- Chị Thu từng hứa miệng với chị Lan Anh rằng khi giới thiệu bạn sẽ có quà. Mai đã mua và đủ điều kiện, nên việc này cần chủ quyết sớm.
- Anh Long hẹn gửi giáo án ăn uống cho Hải vào ngày 28/11. Hải nói chưa nhận được.

## Bước 4. Lộ trình hướng dẫn sau khi mua

Lộ trình cho gói tập (1, 3 hoặc 12 tháng). Nội dung chỉ lấy từ ghi chép của chị Thu và anh Long.

| Mốc (ngày thứ mấy kể từ ngày mua) | Việc làm | Người làm | Tin soạn sẵn | Cần chủ quyết |
|---|---|---|---|---|
| Ngày 0 | Chào khách. Anh Long hướng dẫn máy 30 phút, miễn phí. Dặn mang giày thể thao, khăn, chai nước, khoá tủ. Tủ khoá gửi đồ miễn phí, khách tự mang khoá; có phòng tắm nước nóng | Anh Long (hướng dẫn máy). Việc chào khách trong 5 giây khi khách vào cửa: chủ quyết | "Chào anh/chị, chào mừng anh/chị đến Phòng tập Bền Sức. Anh Long sẽ hướng dẫn anh/chị dùng máy 30 phút, miễn phí. Anh/chị nhớ mang giày thể thao, khăn, chai nước và khoá tủ." | Người chào khách chưa có tên trong ghi chép |
| Ngày 3 | Hỏi cảm nhận buổi đầu. Nhắc tuần đầu tập 3 buổi, mỗi buổi khoảng 60 phút, cách nhau ít nhất một ngày nghỉ. Khởi động 10 phút trước buổi, giãn cơ 5 phút sau buổi. Đau cơ hôm sau là bình thường; đau nhói ở khớp thì dừng và báo huấn luyện viên | Chủ quyết (ghi chép chưa nêu người) | "Chào anh/chị, tập được mấy buổi rồi ạ? Anh/chị thấy thế nào? Tuần đầu nên tập 3 buổi, mỗi buổi khoảng 60 phút, cách nhau ít nhất một ngày nghỉ." | Người làm mốc này |
| Ngày 14 | Anh Long kiểm tra lại động tác cho khách | Anh Long | "Anh/chị đã tập được hai tuần. Anh Long sẽ kiểm tra lại động tác cho anh/chị trong các buổi tới." | Không |
| Ngày 30 | Hỏi về gia hạn | Chủ quyết (ghi chép chưa nêu người) | "Gói của anh/chị đã dùng được một tháng. Anh/chị cần phòng tập hỗ trợ gì về gia hạn không ạ?" | Người làm mốc này và cách hỏi |

Ghi chú: mốc ngày 0 và mốc ngày 14 khớp với ghi chép. Mốc ngày 3 và mốc ngày 30 là đề xuất từ mẫu quy trình, chưa có người làm trong ghi chép nên chủ quyết. Lộ trình không có ưu đãi và không có giá.

## Bước 5. Kho câu hỏi thường gặp

| Số | Câu hỏi | Mấy lần hỏi, những ai | Đáp án (chép từ ghi chép, ghi nguồn) | Người quyết |
|---|---|---|---|---|
| 1 | Bảo lưu gói khi đi công tác hoặc ốm được không? | 4 lần: Hải (09/12), Thanh Vân (09/12), hai khách trong nhóm nhân viên (10/12, chưa rõ tên) | Chưa có, hỏi chị Thu (ghi chép chị Thu: chưa có chính sách bảo lưu, chưa nghĩ tới) | Chị Thu |
| 2 | Giới thiệu bạn có được quà không? | 2 lần: Lan Anh (07/12), Thu Hà (06/12, về bạn Linh) | Chưa có, hỏi chị Thu (ghi chép chị Thu: chương trình giới thiệu chưa chốt) | Chị Thu |
| 3 | Phòng tập mở cửa mấy giờ? | 2 lần: Bảo Ngọc (09/12, thứ Bảy), Tiến Đạt (09/12, Chủ nhật) | Thứ Hai đến thứ Bảy: 5 giờ 30 đến 21 giờ 30. Chủ nhật: 7 giờ đến 18 giờ (ghi chép chị Thu) | Chị Thu |
| 4 | Lần đầu tập cần mang gì? | 1 lần: Bảo Ngọc (09/12) | Giày thể thao, khăn, chai nước, khoá tủ (ghi chép anh Long) | Anh Long |
| 5 | Hoàn tiền gói thế nào? | 1 lần: Quốc Dũng (08/12). Nhóm nhân viên nhắc việc này (08/12) | Trong 3 ngày đầu mà chưa tập buổi nào thì hoàn đủ. Còn lại chị Thu xem từng trường hợp và tự quyết (ghi chép chị Thu) | Chị Thu |
| 6 | Máy chạy bộ số 3 bao giờ sửa? | 1 lần: Hải (09/12) | Máy hỏng từ cuối tháng 11, đã gọi thợ, chưa có ngày sửa (ghi chép chị Thu) | Chị Thu |
| 7 | Có thực đơn ăn uống không, giáo án đâu? | 1 lần: Hải (09/12, nói anh Long hứa gửi giáo án ngày 28/11) | Không nhịn ăn. Ai muốn thực đơn thì hỏi anh Long, anh soạn theo từng người (ghi chép anh Long) | Anh Long |
| 8 | Giá các gói, tập 3 buổi mỗi tuần được không? | 1 lần: Gia Bảo (05/12) | Gói 1 tháng 600.000 đồng; gói 3 tháng 1.500.000 đồng; gói 12 tháng 5.000.000 đồng; buổi tập thử 150.000 đồng (ghi chép chị Thu). Tuần đầu tập 3 buổi, mỗi buổi khoảng 60 phút, cách nhau ít nhất một ngày nghỉ (ghi chép anh Long) | Chị Thu (giá); anh Long (lịch tập) |
| 9 | Gói của em hết chưa, mua hôm nào? | 1 lần: Tiến Đạt (09/12) | Chưa có: lễ tân quên ghi ngày mua, không đoán. Hỏi chị Thu để kiểm tra sổ gốc | Chị Thu |
| 10 | Buổi huấn luyện riêng còn mấy buổi? | 1 lần: Lan Anh (07/12) | Chưa có. Anh Long nhớ đã tập 6 buổi, còn 4; Lan Anh nhớ đã tập 5 buổi. Hai số lệch nhau, chưa chọn. Anh Long đối chiếu sổ điểm danh giấy | Anh Long |

Mười câu, đủ mức tối thiểu sáu câu. Không đáp án nào lấy từ kiến thức chung.

## Bước 6. Lịch nhắc chăm sóc và tin soạn sẵn

Lịch tuần tới, từ 11/12 đến 17/12/2026. Không khách nào trong nhóm "đang khiếu nại" hay "chờ đối chiếu" có tin kéo mua. Tin nhắc tách riêng với câu trả lời cho tin khách chưa ai trả lời.

| Tên | Nhóm | Ngày gửi đề xuất | Tin nhắc soạn sẵn | Câu trả lời soạn sẵn | Ai gửi |
|---|---|---|---|---|---|
| Bảo Ngọc | sắp hết hạn | 11/12/2026 | "Chào chị, gói tập của chị sẽ hết hạn vào ngày 14/12/2026. Gia hạn gói 1 tháng là 600.000 đồng. Chị cần phòng tập hỗ trợ gì không ạ?" | "Chị mang giày thể thao, khăn, chai nước và khoá tủ. Phòng tập mở cửa thứ Bảy từ 5 giờ 30 đến 21 giờ 30." | Người chăm sóc tự gửi |
| Hải | cần nhắc | 11/12/2026 | "Chào anh, gói tập của anh đã hết ngày 04/12/2026. Anh chưa quay lại vì lý do gì ạ? Anh cho chúng tôi biết để hỗ trợ anh." | "Máy chạy bộ số 3 đang hỏng từ cuối tháng 11; phòng tập đã gọi thợ nhưng chưa có ngày sửa. Về giáo án ăn uống, chúng tôi đã ghi lại và sẽ báo anh Long. Về bảo lưu khi đi công tác, chủ phòng tập sẽ trả lời anh." | Người chăm sóc tự gửi |
| Thu Hà | đã rời | 11/12/2026 | "Chào chị Thu Hà, đã lâu không thấy chị ở phòng tập. Chị vẫn ổn chứ ạ? Nếu chị muốn trao đổi thêm, chị cứ nhắn lại." | "Cảm ơn chị đã giới thiệu bạn Linh. Chương trình giới thiệu của phòng tập đang được chốt, chủ phòng tập sẽ trả lời chị sau." | Người chăm sóc tự gửi |
| Thanh Vân | chờ đối chiếu | không gửi tin kéo mua | Không có | "Chào em, chúng tôi đã nhận tin của em. Đang kiểm tra khoản 600.000 đồng em chuyển ngày 08/12 và sẽ báo em. Chính sách bảo lưu gói khi đi công tác chưa có, chủ phòng tập sẽ trả lời em sau." | Người chăm sóc tự gửi |
| Quốc Dũng | cần nhắc, đang khiếu nại | không gửi tin kéo mua | Không có | "Chào anh, chúng tôi đã nhận yêu cầu hoàn tiền của anh. Chủ phòng tập sẽ xem xét và trả lời anh sớm." | Người chăm sóc tự gửi. Việc hoàn tiền thuộc chị Thu |
| Tiến Đạt | chưa rõ | không gửi tin kéo mua | Không có | "Chào em, chúng tôi đang kiểm tra ngày mua gói của em trong sổ và sẽ báo em sớm. Phòng tập mở cửa Chủ nhật từ 7 giờ đến 18 giờ." | Người chăm sóc tự gửi |
| Lan Anh | còn hạn | không cần tin nhắc | Không có | "Chào em, chủ phòng tập sẽ trả lời em về quà khi giới thiệu bạn. Số buổi huấn luyện riêng còn lại, chúng tôi đang đối chiếu với sổ điểm danh của anh Long và sẽ báo em." | Người chăm sóc tự gửi |
| Gia Bảo | chưa mua gói | không cần tin nhắc | Không có | "Chào anh, giá gói 1 tháng là 600.000 đồng, 3 tháng là 1.500.000 đồng, 12 tháng là 5.000.000 đồng; buổi tập thử là 150.000 đồng. Tuần đầu nên tập 3 buổi, mỗi buổi khoảng 60 phút, cách nhau ít nhất một ngày nghỉ." | Người chăm sóc tự gửi |

Kiểm tra: ba khách có đúng một tin nhắc (Bảo Ngọc, Hải, Thu Hà). Không tin nào có số điện thoại, số tài khoản, thông tin sức khoẻ, lời hứa hoàn tiền hay thưởng. Mai và Hoàng Nam còn hạn, không có tin nào chưa ai trả lời, nên không có tin.

## Bước 7. Bài học ngắn, bài kiểm tra và nội quy cộng đồng

Ba điều khách mới hay làm sai (từ lời anh Long, đủ ba điều tối đa):

**Điều 1. Tập tạ quá nặng ngay buổi đầu**
- Cách làm đúng: chọn mức tạ làm được khoảng 12 lần sạch động tác.
- Vì sao: chưa có.
- Làm sao biết đã đúng: không thấy run hoặc phải rướn người; nếu thấy run hoặc rướn người là quá nặng.

**Điều 2. Bỏ khởi động**
- Cách làm đúng: khởi động 10 phút trước mỗi buổi, gồm đi bộ nhanh hoặc đạp xe nhẹ, rồi xoay các khớp vai, hông, gối.
- Vì sao: chưa có.
- Làm sao biết đã đúng: chưa có.

**Điều 3. Nhịn ăn để giảm cân nhanh**
- Cách làm đúng: không nhịn ăn. Ai muốn thực đơn thì hỏi anh Long; anh soạn theo từng người.
- Vì sao: chưa có.
- Làm sao biết đã đúng: chưa có (anh Long chưa nói con số calo hay mức đạm nào, vì mỗi người một khác).

Bài kiểm tra 5 câu, đáp án chép từ bài học:
1. Tuần đầu nên tập mấy buổi, mỗi buổi bao lâu? Đáp án: 3 buổi, mỗi buổi khoảng 60 phút. Chép từ mục "Người mới nên tập thế nào".
2. Trước mỗi buổi tập phải khởi động bao lâu? Đáp án: 10 phút. Chép từ Điều 2.
3. Mức tạ đúng là mức nào? Đáp án: mức làm được khoảng 12 lần sạch động tác; thấy run hoặc rướn người là quá nặng. Chép từ Điều 1.
4. Có nên nhịn ăn để giảm cân nhanh không? Đáp án: không; hỏi anh Long để có thực đơn riêng. Chép từ Điều 3.
5. Đau nhói ở khớp thì làm gì? Đáp án: dừng và báo huấn luyện viên. Chép từ mục "Người mới nên tập thế nào".

Trạng thái thử: chưa thử. Lý do: bài kiểm tra phải do một người chưa học làm thử; trí tuệ nhân tạo không thay được người thật. Cần chạy thử với một nhân viên mới hoặc khách mới.

Nội quy cộng đồng (bản nháp anh Long, chưa chốt):
1. Không quảng cáo trong nhóm.
2. Không bàn bạc về bệnh của người khác.
3. Không đăng ảnh người khác khi chưa hỏi.

Không đưa tên, ảnh hay tình trạng sức khoẻ của khách vào bài học hay nhóm. Việc đăng ảnh anh Nam nằm ở bước 8 (việc chờ chủ).

## Bước 8. Đo kết quả và chốt việc chờ chủ

Bảng đo tháng 12/2026:

| Chỉ số | Con số | Cách tính |
|---|---|---|
| Số khách ở lại | 4 | Còn hạn 3 (Lan Anh, Mai, Hoàng Nam) + sắp hết hạn 1 (Bảo Ngọc) + khách mua lại trong tháng 0. Khách chờ đối chiếu (Thanh Vân) ghi riêng, không đếm |
| Số khách mới do giới thiệu | 1 | Mai, mua 02/12/2026, do Lan Anh giới thiệu |
| Tỷ lệ mua lại | 30 phần trăm | 3 trên 10 khách có dòng mua (xem bước 2) |
| Số khách đã rời | 1 | Thu Hà (xem bước 2) |
| So với tháng trước | chưa có số tháng trước, tháng này làm mốc | |

Các con số đối chiếu được với bảng nhóm ở bước 2 và bảng giới thiệu ở bước 3.

Việc chờ chủ quyết:

| Số | Việc | Vì sao chủ phải quyết | Hạn đề xuất |
|---|---|---|---|
| 1 | Chọn mức thưởng giới thiệu: 2 buổi tập với huấn luyện viên, hay 200.000 đồng trừ vào lần gia hạn (hỏi anh Long trước) | Luật thưởng chưa có mức; mọi dòng giới thiệu đang chờ | 17/12/2026 |
| 2 | Cách thực hiện lời hứa quà với chị Lan Anh khi giới thiệu Mai | Lời hứa miệng; Mai đã mua 02/12 và đủ điều kiện | 12/12/2026 |
| 3 | Hoàn tiền gói tháng 10 của Quốc Dũng (xin ngày 08/12; đang khiếu nại; đã quá 3 ngày đầu) | Chỉ chị Thu quyết hoàn tiền | 12/12/2026 |
| 4 | Đối chiếu khoản 600.000 đồng Thanh Vân báo đã chuyển ngày 08/12 | Chỉ chủ xem được tài khoản ngân hàng; nhóm đang chờ đối chiếu | 11/12/2026 |
| 5 | Chính sách bảo lưu gói khi đi công tác hoặc ốm (4 lần hỏi) | Chưa có chính sách; chị Thu chưa nghĩ tới | 17/12/2026 |
| 6 | Số buổi huấn luyện riêng còn lại của Lan Anh: anh Long nhớ còn 4, Lan Anh nhớ còn 5. Gói 10 buổi có hạn 6 tháng, đã đến 03/12/2026 | Số liệu lệch; quyết xử lý hạn đã qua | 11/12/2026 |
| 7 | Ngày mua gói của Tiến Đạt (lễ tân quên ghi) | Cần chủ kiểm sổ gốc hoặc hỏi khách | 11/12/2026 |
| 8 | Thu Hà: sổ ghi đã rời nhưng tin 06/12 cho thấy còn liên hệ | Chủ xác nhận trạng thái thật | 11/12/2026 |
| 9 | Giáo án ăn uống anh Long hẹn gửi Hải (ngày 28/11), chưa gửi | Lời hứa của anh Long với khách; anh Long quyết | 12/12/2026 |
| 10 | Máy chạy bộ số 3 hỏng từ cuối tháng 11, chưa có ngày sửa | Chủ quyết thời điểm và chi phí sửa | 12/12/2026 |
| 11 | Đăng ảnh trước và sau của anh Nam lên nhóm và trang phòng tập | Chưa hỏi anh Nam. Chỉ làm khi anh Nam đồng ý bằng văn bản | 17/12/2026 |
| 12 | Lập nhóm Zalo khách cũ, chốt nội quy (anh Long làm quản trị) | Quyết định chung của phòng tập | 17/12/2026 |
| 13 | Người chào khách trong 5 giây và người làm mốc ngày 3 và ngày 30 trong lộ trình | Ghi chép chưa nêu người | 17/12/2026 |

---

## Chỗ quy trình khó làm theo

1. Gói tính theo buổi (10 buổi huấn luyện riêng, hạn 6 tháng) không có quy tắc rõ khi hạn riêng đã qua. Bước 2 nói "ghi thêm hạn riêng", nhưng không nói phải xử lý khách đã quá hạn riêng ra sao.
2. Số buổi còn lại của cùng một gói lệch giữa hai nguồn. Quy trình yêu cầu ghi cả hai và không chọn, nhưng không nói ai đối chiếu hay đối chiếu bằng gì khi sổ gốc là giấy.
3. "Khách đã mua lại trong tháng" và "khách đã mua" không xác định rõ với buổi tập thử. Tôi tính buổi thử là một lần mua, và ghi cách tính thay thế (33 phần trăm).
4. Bước 4 yêu cầu mỗi mốc có tên người làm, nhưng nhiều mốc không có trong ghi chép. Tôi ghi "chủ quyết", và quy trình không nói bước này có được coi là đạt hay không.
5. Bước 6 nói "không quá 3 câu" và cũng yêu cầu câu trả lời cho khách chưa ai trả lời. Quy trình không nói hai thứ này gộp hay tách. Tôi tách thành hai cột.
6. Khách "đã rời" nhưng vẫn nhắn tin (Thu Hà) không có nhãn riêng. Quy trình không có cách ghi "đang liên hệ nhưng sổ chưa có dòng mua".
7. Bước 5 cho phép ghi "chưa có, hỏi người quyết" nhưng nhiều câu có nhiều người quyết (ví dụ giá do chị Thu, lịch tập do anh Long). Quy trình không nói chọn ai.
8. Bước 7 yêu cầu một người chưa học làm bài kiểm tra thử. Trí tuệ nhân tạo không làm được việc này, nên trạng thái ghi "chưa thử", đúng như quy trình cho phép.
9. Bước 1 yêu cầu đối chiếu số người với sổ gốc do người chăm sóc tự đếm. Tôi chỉ đọc được bản chép trong thư mục sample-input, nên số người 10 là đếm từ bản chép đó.
10. Tên "anh Nam" trong ghi chép của anh Long không khớp chắc chắn với một dòng trong sổ. Quy trình không có bước đối chiếu tên gọi khác nhau.
11. Quy trình không có chỗ ghi ngày theo dõi sau khi đã chốt việc chờ chủ, nên bảng đo ở bước 8 không biết việc nào đã xong.
