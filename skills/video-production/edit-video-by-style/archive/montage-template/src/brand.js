// Màu nhận diện của chế độ ghép — show.jsx và icons.jsx (chép từ remotion-template lúc tạo dự án) cùng đọc ở đây.
// Giữ TRÙNG với remotion-template/src/theme.js (COLORS) — cùng một bộ nhận diện cho mọi loại video.
import {Easing, interpolate} from 'remotion';

export {COLORS} from './library/design-tokens';   // MỘT NGUỒN thư viện hình (khối 10)
export const ease = (frame, startFrame, endFrame, fromValue = 0, toValue = 1, easing = Easing.out(Easing.cubic)) =>
  interpolate(frame, [startFrame, endFrame], [fromValue, toValue], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing});
