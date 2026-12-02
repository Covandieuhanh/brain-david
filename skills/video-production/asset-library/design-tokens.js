// TOKEN NHẬN DIỆN DAVID — một nguồn cho mọi khung dựng (1 video, podcast, ghép, highlight). theme.js (remotion) và brand.js (ghép)
// đọc lại từ đây. Đổi màu/font của kênh → sửa ở đây (khối 10).
import {Easing, interpolate} from 'remotion';
// MỘT BỘ NHẬN DIỆN CHO CẢ KHO: mọi hiệu ứng, cảnh vẽ và thành phần cố định vẽ theo bộ nhận diện lấy từ hình mẫu Sang Huỳnh
// (shared-identity.md mục 0; số đo ở layout-design/reference-sources/sang-huynh-claude-graphics-2026-11-07.md mục "Giao diện đo").
// Học từ hình mẫu khác chỉ lấy bố cục, thứ tự hiện, chuyển động, nhịp; màu, font, nét, bo góc, bóng, nền luôn lấy ở đây.
// Ba biến thể của cùng một bộ (Sang Huỳnh dùng cả ba): `channel` tối (thẻ đè lên video, màn chương, cảnh toàn màn hình tối) ·
// `sang-huynh-light` giấy sáng (màn đồ hoạ toàn màn hình) · `sang-huynh-card` thẻ trắng đè lên video.
// *Rgb: bộ ba số để ghép độ trong `rgba(${C.xRgb}, a)` — accentRgb màu nhấn · lightRgb mặt / viền mờ (trắng trên nền tối, nâu đen trên nền sáng)
// · shadowRgb bóng đổ · cardRgb nền thẻ đặt đè lên video. tot / bad: màu nghĩa "nên" / "tránh" (dấu tích, dấu gạch, phụ đề + / -).
export const COLORS = {
  background: '#111111', card: '#30302D', surface: '#1A1A18', line: 'rgba(255,255,255,0.08)', text: '#F4F2EE', muted: '#B0B0AB', dim: '#55534F',
  accent: '#E79377', accentSoft: 'rgba(231,147,119,0.16)', accentRgb: '231,147,119', accentDeep: '#B5604A', lightRgb: '255,255,255', shadowRgb: '0,0,0',
  cardRgb: '46,46,43', onAccent: '#120C09', personFrame: '#F4F2EE', good: '#6FBF8E', bad: '#E5675A', chip: '#201D1A', paper: false, shadowOpacity: 0.45,
  head: '"Barlow Condensed", sans-serif', body: '"Be Vietnam Pro", sans-serif', headingCase: 'uppercase',
};
// head / body / headingCase: font chữ to (cô đặc đậm), font chữ thường, kiểu chữ hoa. shadowOpacity: độ đậm bóng thẻ.
// paper: true = nền giấy Sang Huỳnh (sáng giữa, tối dần ra mép, lưới chấm rất mờ). accentDeep: màu nhấn đậm cho dải chuyển màu.
export const THEMES = {
  channel: {...COLORS},
  'sang-huynh-light': {   // màn đồ hoạ: nền giấy #EEEBE8 → #E5E1DB, thẻ trắng bóng mềm, chữ đen than, chip đen, dấu tích xanh
    background: '#ECE9E5', card: '#FFFFFF', surface: '#E5E1DB', line: 'rgba(30,24,20,0.10)', text: '#1C1B1A', muted: '#6E6A66', dim: '#BDB7B0',
    accent: '#B5604A', accentSoft: 'rgba(181,96,74,0.13)', accentRgb: '181,96,74', accentDeep: '#8E4634', lightRgb: '30,24,20', shadowRgb: '70,50,35',
    cardRgb: '255,255,255', onAccent: '#FFFFFF', personFrame: '#FFFFFF', good: '#49725D', bad: '#B5483A', paper: true, shadowOpacity: 0.16},
  'sang-huynh-card': {   // thẻ trắng đè lên video: thẻ #FFFFFF bóng mềm, chữ đen than, nhãn nhỏ in hoa màu nhấn, viên thuốc trắng chấm nhấn
    background: '#ECE9E5', card: '#FFFFFF', surface: '#F3F1EE', line: 'rgba(30,24,20,0.10)', text: '#1C1B1A', muted: '#6E6A66', dim: '#BDB7B0',
    accent: '#B5604A', accentSoft: 'rgba(181,96,74,0.12)', accentRgb: '181,96,74', accentDeep: '#8E4634', lightRgb: '30,24,20', shadowRgb: '40,28,18',
    cardRgb: '255,255,255', onAccent: '#FFFFFF', personFrame: '#FFFFFF', good: '#49725D', bad: '#B5483A', shadowOpacity: 0.22},
  'event-gold': {   // NGOẠI LỆ DUY NHẤT (shared-identity.md mục 0, David xác nhận hai lần 02/12/2026): chỉ khuôn clip sự kiện không lời
    // (event-highlight-template). Nền tối, tiêu đề chuyển màu vàng kim (goldTop → goldMiddle → goldDeep), vạch và chấm nhãn vàng kim; font giữ nguyên.
    accent: '#E6C46E', accentSoft: 'rgba(230,196,110,0.16)', accentRgb: '230,196,110', accentDeep: '#B98A2E', onAccent: '#1A1408',
    goldTop: '#FFF3C8', goldMiddle: '#F2CF7A', goldDeep: '#C9963A'},
  'event-gold': {   // NGOẠI LỆ DUY NHẤT (shared-identity.md mục 0, David xác nhận hai lần 02/12/2026): chỉ khuôn clip sự kiện không lời
    // (event-highlight-template). Nền tối, tiêu đề chuyển màu vàng kim (goldTop → goldMiddle → goldDeep), vạch và chấm nhãn vàng kim; font giữ nguyên.
    accent: '#E6C46E', accentSoft: 'rgba(230,196,110,0.16)', accentRgb: '230,196,110', accentDeep: '#B98A2E', onAccent: '#1A1408',
    goldTop: '#FFF3C8', goldMiddle: '#F2CF7A', goldDeep: '#C9963A'},
};
// Biến thể của từng loại cảnh (loại · kiểu → biến thể). Loại không có trong bảng dùng `channel`. `props.theme` chỉ nhận ba tên ở trên.
export const THEME_OF = {'layout:person-box': 'sang-huynh-light', 'layout:side-card': 'sang-huynh-card', 'layout:contents': 'sang-huynh-light',
  'layout:progress': 'sang-huynh-light', 'backgroundStyle:grain': 'sang-huynh-light'};
// HEAD / BODY là liên kết sống: applyTheme (theme.js) gọi setFonts khi đổi giao diện, mọi thành phần import HEAD đọc đúng font của cảnh.
export let HEAD = COLORS.head;
export let BODY = COLORS.body;
export const setFonts = (theme) => { HEAD = theme.head; BODY = theme.body; };
export const ease = (frame, start, end, from = 0, to = 1, easing = Easing.out(Easing.cubic)) =>
  interpolate(frame, [start, end], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing});
