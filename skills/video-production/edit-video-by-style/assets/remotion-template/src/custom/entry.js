// CẢNH TỰ VẼ (type 've' · khối 07). Mỗi component ở đây là một hiệu ứng trong kho đã duyệt: bố cục và chuyển động học từ hình mẫu,
// thẩm mỹ theo bộ nhận diện chung. Cảnh mới chỉ thêm qua quy trình học hình mẫu và David duyệt ảnh thử. Cảnh trong scenes.js:
//   {id, type: 've', start, end, props: {ve: 'TenComponent', ...dữ liệu, chữ trên màn hình đặt ở khoá text/label/lines/quote/title}}
// Thẩm mỹ cố định cho mọi cảnh: bộ nhận diện Sang Huỳnh ở library/design-tokens.js (màu C, chữ HEAD/BODY, từ nhấn nhanStyle);
// không gõ mã màu riêng. Chỉ chọn cảnh trong kho đã duyệt (library/shared-identity.md mục 0).
// Thư mục này là DỮ LIỆU RIÊNG của video: cập nhật khung dựng không ghi đè.
// Thẻ tên và câu đắt trong chỗ trống thật, không che ai
import {DuongMay} from './stitch-line';
// Intro tiêu đề trên cảnh không lời (việc #39, 22/11): dòng nhỏ + tên rơi từng chữ + chữ to đập, quét sáng — chỉ khi David yêu cầu intro
import {IntroTieuDe} from './intro-title';
// 10 cách học từ Sang Huỳnh + kho aislop (27/11/2026, layout-design/README.md mục 4a): toả nhánh, hội tụ, số vang, soi sáng, gõ lệnh,
// hàng thẻ, hai thẻ, thẻ chào, người trong thẻ, thẻ dọc tối
import {ToaNhanh, HoiTu, SoVang, SoiSang, GoLenh, HangThe, HaiThe, TheChao, NguoiTrongThe, TheDocToi} from './sang-huynh-sample';
export const VE = {DuongMay, IntroTieuDe,
  ToaNhanh, HoiTu, SoVang, SoiSang, GoLenh, HangThe, HaiThe, TheChao, NguoiTrongThe, TheDocToi};
