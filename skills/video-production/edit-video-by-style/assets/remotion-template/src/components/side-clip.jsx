// Thẻ hình bên phải cột giữa (khung ngang): video hoặc ảnh minh hoạ trong khung bo tròn góc, nền trong suốt nên người ở cột giữa
// vẫn thấy; phụ đề giữ nguyên. Dùng khi trình diễn màn hình, bản đồ, sản phẩm cần to hơn ô trên dưới trong cột.
// scenes.js: {type: 'sideClip', props: {video: 'ten.mp4', from?: giây, label?: 'NHÃN NGẮN THEO LỜI'}}
import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, ease, popSpring} from '../theme';
import {secondsToFrames} from '../scenes';
import {AREA, CENTER, OUT} from '../layout';

export const SideClip = ({video, from = 0, label}) => {
  const frame = useCurrentFrame(), {durationInFrames} = useVideoConfig();
  const enter = popSpring(frame, 0), exit = ease(frame, durationInFrames - 8, durationInFrames);
  // cột nằm một bên thì thẻ chiếm cả vùng liền; cột ở giữa thì thẻ nằm bên phải cột
  const left = AREA ? AREA.x : CENTER.x + CENTER.width + 40, width = AREA ? AREA.width : OUT.width - left - 56;
  const height = Math.min(OUT.height - 2 * CENTER.y - 120, width * 0.95);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left, top: (OUT.height - height) / 2, width, height, borderRadius: 32, overflow: 'hidden',
        boxShadow: '0 24px 70px rgba(0,0,0,0.6)', border: `2px solid ${COLORS.line}`, opacity: Math.min(1, enter) * (1 - exit),
        transform: `translateX(${(1 - enter) * 60}px) scale(${0.96 + 0.04 * enter})`, transformOrigin: 'left center'}}>
        <OffthreadVideo src={staticFile(video)} trimBefore={secondsToFrames(from)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
        {label && <div style={{position: 'absolute', left: 20, top: 20, padding: '8px 18px', borderRadius: 999, background: COLORS.accent,
          fontFamily: BODY, fontWeight: 800, fontSize: 22, letterSpacing: 2, color: COLORS.onAccent}}>{label}</div>}
      </div>
    </AbsoluteFill>
  );
};
