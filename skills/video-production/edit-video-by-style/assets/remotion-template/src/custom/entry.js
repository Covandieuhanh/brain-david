// CẢNH TỰ VẼ (type 'drawing' · khối 07). Mỗi component ở đây là một hiệu ứng trong kho đã duyệt: bố cục và chuyển động học từ hình mẫu,
// thẩm mỹ theo bộ nhận diện chung. Cảnh mới chỉ thêm qua quy trình học hình mẫu và David duyệt ảnh thử. Cảnh trong scenes.js:
//   {id, type: 'drawing', start, end, props: {drawing: 'ComponentName', ...dữ liệu, chữ trên màn hình đặt ở khoá text/label/lines/quote/title}}
// Thẩm mỹ cố định cho mọi cảnh: bộ nhận diện Sang Huỳnh ở library/design-tokens.js (màu COLORS, chữ HEAD/BODY, từ nhấn emphasisStyle);
// không gõ mã màu riêng. Chỉ chọn cảnh trong kho đã duyệt (library/shared-identity.md mục 0).
// Thư mục này là DỮ LIỆU RIÊNG của video: cập nhật khung dựng không ghi đè.
// Thẻ tên và câu then chốt trong chỗ trống thật, không che ai
import {StitchLine} from './stitch-line';
// Intro tiêu đề trên cảnh không lời (việc #39, 22/11): dòng nhỏ + tên rơi từng chữ + chữ to đập, quét sáng — chỉ khi David yêu cầu intro
import {IntroTitle} from './intro-title';
// 10 cách học từ Sang Huỳnh + kho aislop (27/11/2026, layout-design/README.md mục 4a): toả nhánh, hội tụ, số vang, soi sáng, gõ lệnh,
// hàng thẻ, hai thẻ, thẻ chào, người trong thẻ, thẻ dọc tối
import {BranchOut, GatherIn, BigNumber, Spotlight, TypedPrompt, CardRow, TwoCards, GreetingCard, PersonCards, DarkColumn} from './sang-huynh-sample';
// 3 cách học từ trang Facebook "Mỗi ngày một AI" (05/12/2026), CHỜ DAVID DUYỆT ảnh thử: sơ đồ trung tâm mọc nhánh, thẻ thanh đo, số lớn có con dấu
import {HubNodes, MeterCard, StampNumber} from './daily-ai-sample';
export const DRAWINGS = {StitchLine, IntroTitle, HubNodes, MeterCard, StampNumber,
  BranchOut, GatherIn, BigNumber, Spotlight, TypedPrompt, CardRow, TwoCards, GreetingCard, PersonCards, DarkColumn};
