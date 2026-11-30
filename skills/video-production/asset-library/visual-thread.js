// MẠCH HÌNH (khối 07 · David chốt 09/11/2026): một hình kể chuyện sống qua nhiều cảnh. Khi người nói quay lại ý cũ, cảnh sau
// VẼ TIẾP lên hình đã có (thêm nét, đổi trạng thái), không vẽ hình mới rời rạc.
// Cách dùng trong một cảnh tự vẽ (type 'drawing', motion/src/custom/): props.step = số bước của mạch mà cảnh này vẽ tới, props.stepMarks =
// [giây tuyệt đối lúc mỗi bước MỚI của cảnh này bắt đầu]. Bước < bước đầu của cảnh = đã vẽ ở cảnh trước → hiện ngay trạng thái
// xong (chỉ hiện lại nhẹ trong ~0,3 s); bước mới → vẽ dần theo mốc lời.
//   const thread = visualThread(frame, fps, start, props)   →   thread.progress(i) = tiến độ 0..1 của bước i · thread.isNew(i) = bước i là bước mới của cảnh này
import {interpolate, Easing} from 'remotion';

export const visualThread = (frame, fps, start, {step = 1, fromStep = 0, stepMarks = [], duration = 0.9} = {}) => {
  const fadeIn = interpolate(frame, [0, Math.round(0.3 * fps)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
    easing: Easing.out(Easing.exp)});
  const progress = (i) => {
    if (i >= step) return 0;                       // chưa tới
    if (i < fromStep) return fadeIn;               // đã vẽ ở cảnh trước: hiện lại trạng thái xong
    const markSeconds = stepMarks[i - fromStep];
    if (markSeconds == null) return fadeIn;
    const startFrame = Math.round((markSeconds - start) * fps);
    return interpolate(frame, [startFrame, startFrame + Math.round(duration * fps)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
      easing: Easing.out(Easing.exp)});
  };
  return {progress, isNew: (i) => i >= fromStep && i < step};
};

// Nét vẽ dần cho đường SVG có độ dài length: style={strokeReveal(progress, length)}
export const strokeReveal = (progress, length) => ({strokeDasharray: length, strokeDashoffset: length * (1 - progress)});
