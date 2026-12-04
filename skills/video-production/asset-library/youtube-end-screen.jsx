// MÀN KẾT YOUTUBE 15–20 s (David chốt 2026-11-04, học 80 video Việt: 11/30 video dài có màn kết 2 video + nút đăng ký).
// Chỉ vẽ NỀN + KHUNG CHỪA CHỖ cho phần tử màn kết mà David gắn trong YouTube Studio (2 video + đăng ký) — không chữ tự viết ngoài
// tên kênh + chủ đề (bộ nhận diện). Tự cân theo khung ngang / dọc. Một nguồn: remotion-template; create-montage.sh chép sang dự án ghép.
// Vị trí ô theo lưới màn kết của YouTube (phần tử video 16:9 ~ 1/3 bề ngang; nút đăng ký tròn).
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';

import {COLORS, HEAD} from './design-tokens';
const THEME_COLORS = {get background() { return COLORS.background; }, get text() { return COLORS.text; }, get accent() { return COLORS.accent; }, get line() { return COLORS.line; }};   // bộ nhận diện chung
const clampOptions = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};

// Toạ độ ô (để David gắn khớp trong YouTube Studio — ghi cùng vào publishing.md)
export const youtubeEndScreenSlots = (videoWidth, videoHeight) => videoWidth > videoHeight
  ? {firstVideo: {x: 0.08, y: 0.33, width: 0.38}, secondVideo: {x: 0.54, y: 0.33, width: 0.38}, subscribe: {x: 0.5, y: 0.83, radius: 0.06}}
  : {firstVideo: {x: 0.12, y: 0.26, width: 0.76}, secondVideo: {x: 0.12, y: 0.51, width: 0.76}, subscribe: {x: 0.5, y: 0.85, radius: 0.11}};

export const YoutubeEndScreen = ({name = 'DAVID', topic = '', schedule = '', start = 0}) => {
  const frame = useCurrentFrame() - start;
  const {width: videoWidth, height: videoHeight} = useVideoConfig();
  const slots = youtubeEndScreenSlots(videoWidth, videoHeight);
  const fadeIn = interpolate(frame, [0, 14], [0, 1], clampOptions);
  const box = (slot, index) => {
    const boxWidth = slot.width * videoWidth, boxHeight = boxWidth * 9 / 16;
    const progress = interpolate(frame, [6 + index * 5, 20 + index * 5], [0, 1], clampOptions);
    return <div key={index} style={{position: 'absolute', left: slot.x * videoWidth, top: slot.y * videoHeight, width: boxWidth, height: boxHeight, borderRadius: boxWidth * 0.03,
      border: `3px solid ${THEME_COLORS.line}`, background: 'rgba(255,255,255,0.04)', opacity: progress, transform: `scale(${0.94 + 0.06 * progress})`,
      boxShadow: '0 30px 80px rgba(0,0,0,0.45)'}} />;
  };
  const ringSize = slots.subscribe.radius * Math.min(videoWidth, videoHeight) * 1.6;
  const pulse = 1 + 0.04 * Math.sin(frame / 9);
  const big = Math.round(Math.min(videoWidth, videoHeight) * 0.075);
  return (
    <AbsoluteFill style={{background: THEME_COLORS.background, opacity: fadeIn}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% 20%, rgba(${COLORS.accentRgb},0.22), transparent 55%)`}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: videoHeight * (videoWidth > videoHeight ? 0.09 : 0.12), display: 'flex', flexDirection: 'column',
        alignItems: 'center', gap: big * 0.25}}>
        <div style={{display: 'flex', alignItems: 'center', gap: big * 0.3}}>
          <div style={{width: big * 0.22, height: big * 0.22, borderRadius: big, background: THEME_COLORS.accent}} />
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: big, letterSpacing: 4, color: THEME_COLORS.accent}}>{name}</div>
        </div>
        {topic && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: big * 0.62, color: THEME_COLORS.text, textTransform: 'uppercase',
          letterSpacing: 2}}>{topic}</div>}
        {schedule && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: big * 0.42, color: THEME_COLORS.accent, letterSpacing: 2,
          textTransform: 'uppercase'}}>{schedule}</div>}
      </div>
      {box(slots.firstVideo, 0)}{box(slots.secondVideo, 1)}
      <div style={{position: 'absolute', left: slots.subscribe.x * videoWidth - ringSize / 2, top: slots.subscribe.y * videoHeight - ringSize / 2, width: ringSize, height: ringSize, borderRadius: ringSize,
        border: `4px solid ${THEME_COLORS.accent}`, opacity: interpolate(frame, [16, 30], [0, 1], clampOptions), transform: `scale(${pulse})`,
        boxShadow: `0 0 60px rgba(${COLORS.accentRgb},0.35)`}} />
    </AbsoluteFill>
  );
};
