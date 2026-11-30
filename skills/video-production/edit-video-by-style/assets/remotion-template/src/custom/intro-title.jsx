// INTRO RIÊNG CỦA VIDEO (khối 06, khung ba đoạn, David xác nhận hai lần 30/11/2026): mọi video từ 1 phút có intro 3–6 giây phủ trên ba đến năm cảnh câm đẹp nhất.
// Chữ chỉ có tên "TRAINER DAVID CƯỜNG" (David xác nhận hai lần 01/12/2026), không thêm câu nào khác: title = "TRAINER", big = "DAVID CƯỜNG", eyebrow bỏ trống. Mẫu gốc: việc #39 (22/11).
// Nhịp: chớp sáng → dòng nhỏ → từng chữ của title rơi vào → chữ big đập to, quét sáng → nhoè ra nhường nội dung chính.
// Khung ngang: căn giữa; khung dọc: cỡ chữ tự co theo bề rộng.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {COLORS, HEAD, BODY} from '../library/design-tokens';
import {EASE, toFrames, progress} from '../library/motion';
import {VIETNAMESE_LINE_METRICS} from '../podcast-frame';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};

export const IntroTitle = ({eyebrow = '', eyebrowAt = 0.15, title = 'TRAINER', titleAt = 0.45, big = 'DAVID CƯỜNG', bigAt = 1.25}) => {
  const frame = useCurrentFrame(); const {fps, width: frameWidth, height: frameHeight, durationInFrames: duration} = useVideoConfig();
  const frameAt = (seconds) => toFrames(seconds, fps);
  const safeWidth = frameWidth * 0.86;
  const titleSize = Math.min(124, Math.floor(safeWidth / (Math.max(title.length, 1) * 0.5)));
  const bigSize = Math.min(250, Math.floor(safeWidth / (big.length * 0.52)));
  const exitProgress = interpolate(frame, [duration - 10, duration], [0, 1], {...clamp, easing: EASE.exit});
  const flash = interpolate(frame, [0, 6], [0.5, 0], clamp) + interpolate(frame, [frameAt(bigAt), frameAt(bigAt) + 3, frameAt(bigAt) + 12], [0, 0.45, 0], clamp);
  const backgroundProgress = progress(frame, 0, 10);
  // chữ to: đập từ 1,7 xuống 1, rung nhẹ khi chạm
  const bigProgress = progress(frame, frameAt(bigAt), 9, EASE.enter);
  const shake = frame >= frameAt(bigAt) + 9 ? Math.sin((frame - frameAt(bigAt) - 9) * 1.9) * 6 * Math.max(0, 1 - (frame - frameAt(bigAt) - 9) / 14) : 0;
  const sweep = interpolate(frame, [frameAt(bigAt) + 8, frameAt(bigAt) + 26], [-0.3, 1.3], clamp);
  const ruleLine = progress(frame, frameAt(eyebrowAt), 16);
  const words = title.split(' ');
  const bigTextStyle = {fontFamily: HEAD, fontWeight: 800, fontSize: bigSize, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, whiteSpace: 'nowrap', letterSpacing: 2,
    padding: `${bigSize * VIETNAMESE_LINE_METRICS.top * 0.5}px 0.1em ${bigSize * VIETNAMESE_LINE_METRICS.bottom}px`};
  return (
    <AbsoluteFill style={{opacity: 1 - exitProgress, filter: exitProgress ? `blur(${exitProgress * 10}px)` : undefined, transform: `scale(${1 + exitProgress * 0.08})`}}>
      <AbsoluteFill style={{opacity: backgroundProgress, background:
        'radial-gradient(ellipse 70% 62% at 50% 52%, rgba(13,13,16,0.52) 0%, rgba(13,13,16,0.72) 60%, rgba(13,13,16,0.9) 100%)'}} />
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
        {/* dòng nhỏ + hai vạch cam chạy ra hai bên */}
        <div style={{display: 'flex', alignItems: 'center', gap: eyebrow ? 26 : 0, opacity: progress(frame, frameAt(eyebrowAt), 8)}}>
          <div style={{width: 160 * ruleLine, height: 5, borderRadius: 3, background: COLORS.accent}} />
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 36, color: COLORS.accent, textShadow: '0 4px 20px rgba(0,0,0,0.6)',
            letterSpacing: 4 + 10 * (1 - ruleLine)}}>{eyebrow || null}</div>
          <div style={{width: 160 * ruleLine, height: 5, borderRadius: 3, background: COLORS.accent}} />
        </div>
        {/* tên chương trình: từng chữ rơi vào */}
        <div style={{display: 'flex', gap: titleSize * 0.26, marginTop: titleSize * 0.25}}>
          {words.map((word, i) => {
            const startFrame = frameAt(titleAt) + i * 3; const wordProgress = progress(frame, startFrame, 10, EASE.enter);
            return <div key={i} style={{fontFamily: HEAD, fontWeight: 800, fontSize: titleSize, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: COLORS.text, whiteSpace: 'nowrap',
              padding: `${titleSize * VIETNAMESE_LINE_METRICS.top * 0.5}px 0 ${titleSize * VIETNAMESE_LINE_METRICS.bottom}px`, textShadow: '0 8px 36px rgba(0,0,0,0.7)', opacity: wordProgress,
              transform: `translateY(${(1 - wordProgress) * -titleSize * 0.6}px)`, filter: wordProgress < 1 ? `blur(${(1 - wordProgress) * 8}px)` : undefined}}>{word}</div>;
          })}
        </div>
        {/* SỐ ĐẦU TIÊN: đập to + quét sáng */}
        {/* luôn giữ chỗ để khối chữ không nhảy khi chữ to vào */}
        {(
          <div style={{position: 'relative', marginTop: -bigSize * 0.12, opacity: frame >= frameAt(bigAt) ? Math.min(1, bigProgress * 1.6) : 0,
            transform: `scale(${1.7 - 0.7 * bigProgress}) translateX(${shake}px)`}}>
            <div style={{...bigTextStyle, color: COLORS.accent, textShadow: `0 10px 50px rgba(0,0,0,0.6), 0 0 60px rgba(${COLORS.accentRgb},0.35)`}}>{big}</div>
            <div style={{...bigTextStyle, position: 'absolute', inset: 0, color: 'transparent',
              backgroundImage: `linear-gradient(105deg, transparent ${sweep * 100 - 12}%, rgba(255,255,255,0.95) ${sweep * 100}%, transparent ${sweep * 100 + 12}%)`,
              WebkitBackgroundClip: 'text', backgroundClip: 'text'}}>{big}</div>
          </div>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
