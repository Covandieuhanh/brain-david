import {Easing, interpolate, spring} from 'remotion';
import project from './projects.js';
import {FPS, secondsToFrames} from './scenes';

// ===== Bộ nhận diện chung (asset-library/design-tokens.js); không đổi theo video mẫu =====
import {COLORS, THEMES, THEME_OF, setFonts} from './library/design-tokens';   // màu/font: MỘT NGUỒN thư viện hình (khối 10)
export {COLORS};   // CÙNG một đối tượng với library/design-tokens.js (diagram, illustration đọc từ đó) để applyTheme đổi được mọi thành phần
// Biến thể sáng hay tối của bộ nhận diện theo loại cảnh (shared-identity.md mục 0). `props.theme` ghi đè; không có thì tra THEME_OF theo loại cảnh.
// source.jsx gọi applyTheme trước khi vẽ mỗi khung, nên mọi thành phần đọc COLORS đều theo đúng giao diện của cảnh đang vẽ (phụ đề, dấu góc: channel).
export const themeFor = (type, props = {}) => {
  if (props.theme) return props.theme;
  const variant = type === 'layout' ? (props.variant || 'person-box') : type === 'drawing' && props.drawing === 'StitchLine'
    ? (props.nameTag ? 'name' : props.quote ? 'quote' : '') : '';
  const name = type === 'drawing' ? props.drawing : type;
  return THEME_OF[`${name}:${variant}`] || (props.backgroundStyle && THEME_OF[`backgroundStyle:${props.backgroundStyle}`]) || 'channel';   // biến thể sáng hay tối của cùng bộ nhận diện
};
export const applyTheme = (name) => setFonts(Object.assign(COLORS, THEMES.channel, THEMES[name] || {}));
export {HEAD, BODY} from './library/design-tokens';   // chữ to, tiêu đề · chữ thường trong thẻ (liên kết sống, đổi theo giao diện)

// ===== Vùng an toàn =====
// Dọc (Reels/TikTok/Shorts): tránh thanh trên, cột nút bên phải, tiêu đề/mô tả phía dưới.
// Ngang (YouTube): lề 5% mọi phía (title safe SMPTE 90%); thanh thời gian + phụ đề nằm sát đáy, nội dung dùng tới ~82%.
// overlayTop: nơi bắt đầu dải lớp phủ, ngay dưới mặt người nói — chỉnh theo khung hình video gốc.
const IS_VERTICAL_OVERLAY = project.height > project.width || !!project.podcast;   // podcast ngang: lớp phủ vẫn vẽ trên dải dọc, Place phóng ra giữa khung
import {frame} from './library/brand-identity';
export const SAFE = IS_VERTICAL_OVERLAY
  ? {left: 70, right: 180, top: 210, bottom: 1420, overlayTop: 985}         // khung dọc 1080×1920 (= khung thiết kế)
  : {left: Math.round(project.width * 0.05), right: Math.round(project.width * 0.05),
    top: Math.round(project.height * 0.05), bottom: Math.round(project.height * 0.95), overlayTop: Math.round(project.height * 0.55)};
// DẤU GÓC KÊNH ● DAVID │ chủ đề (captions.jsx): khung dọc 228 px (dưới thanh trạng thái Reels/TikTok); khung NGANG sát mép trên vùng an toàn
// (lỗi 08/11/2026: dùng số 228 của khung dọc cho khung ngang → dấu góc thấp, đè thẻ). Mọi lớp phủ góc trên trái phải nằm dưới BRAND_BOT.
export const BRAND_TOP = frame(project.width, project.height).brand.top;   // một nguồn: asset-library/brand-identity.js
export const BRAND_BOT = BRAND_TOP + 64;   // ô nền sẫm: chữ 38 px + đệm
export const SAFE_WIDTH = (IS_VERTICAL_OVERLAY ? 1080 : project.width) - SAFE.left - SAFE.right;

// Đổi mốc thời gian tuyệt đối (giây trong video gốc) sang khung tính từ đầu cảnh
export const relativeFrame = (absoluteSeconds, sceneStart) => secondsToFrames(absoluteSeconds) - secondsToFrames(sceneStart);

export const popSpring = (frame, at = 0, config = {damping: 16, stiffness: 140, mass: 0.7}) =>
  spring({frame: frame - at, fps: FPS, config});

export const ease = (frame, from, to, outFrom = 0, outTo = 1, easing = Easing.out(Easing.cubic)) =>
  interpolate(frame, [from, to], [outFrom, outTo], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing});

// Vào/ra chung cho mọi clip: mờ + trượt nhẹ
export const inOut = (frame, total, enterLength = 10, exitLength = 8) => {
  const enter = ease(frame, 0, enterLength);
  const exit = ease(frame, total - exitLength, total, 1, 0, Easing.in(Easing.cubic));
  return Math.min(enter, exit);
};
