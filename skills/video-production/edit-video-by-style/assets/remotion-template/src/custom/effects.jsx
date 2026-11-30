// HIỆU ỨNG VÀO / RA + QUÉT SÁNG dùng chung cho cảnh tự vẽ (22/11/2026 — David: "những hiệu ứng hay là 3D để chuyển cảnh … từ những cái
// mà bạn học được ấy, thì nó có thể linh động và áp dụng bất kỳ cái nào … đa dạng những cái thẩm mỹ để gây ấn tượng … gọn gàng thôi").
// Đổi kiểu qua các cảnh để video không lặp một hiệu ứng; mỗi cảnh chỉ một kiểu vào + một kiểu ra.
//   enter / exit: 'slide' (trượt từ trên) · 'flip-3d' (lật xuống quanh mép trên) · 'rotate-3d' (xoay vào quanh mép trái) · 'curtain' (mở màn
//             trái → phải) · 'zoom' (phóng nhẹ từ nhỏ) · 'blur' (mờ nhoè → nét)
//   const motionStyle = enterExitStyle(frame, duration, {enter: 'flip-3d', exit: 'blur'})  →  <div style={{...motionStyle.wrapper}}><div style={{...motionStyle.block}}>…</div></div>
//   <LightSweep start={khung bắt đầu} width height radius />  → vệt sáng chéo quét qua một lần (nhấn câu đắt / lúc tấm vừa vào)
import React from 'react';
import {Easing, interpolate, useCurrentFrame} from 'remotion';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const progressBetween = (frame, start, end, easing = Easing.out(Easing.cubic)) => interpolate(frame, [start, end], [0, 1], {...clamp, easing});

const styleFor = (variant, progress) => {          // progress = 0 (chưa vào / đã ra) → 1 (đứng yên)
  const remaining = 1 - progress;
  switch (variant) {
    case 'flip-3d': return {transform: `rotateX(${-82 * remaining}deg)`, transformOrigin: '50% 0%', opacity: Math.min(1, progress * 1.6)};
    case 'rotate-3d': return {transform: `rotateY(${70 * remaining}deg) translateX(${-30 * remaining}px)`, transformOrigin: '0% 50%', opacity: Math.min(1, progress * 1.6)};
    case 'curtain': return {clipPath: `inset(0 ${100 * remaining}% 0 0 round 22px)`, opacity: 1};
    case 'zoom': return {transform: `scale(${0.82 + 0.18 * progress})`, transformOrigin: '50% 40%', opacity: progress};
    case 'blur': return {filter: remaining > 0.01 ? `blur(${(12 * remaining).toFixed(2)}px)` : undefined, opacity: progress};
    case 'slide': default: return {transform: `translateY(${-16 * remaining}px)`, opacity: progress};
  }
};

export const enterExitStyle = (frame, duration, {enter = 'slide', exit = 'blur', enterFrames = 14, exitFrames = 9} = {}) => {
  const enterProgress = progressBetween(frame, 0, enterFrames, enter === 'zoom' ? Easing.out(Easing.back(1.6)) : Easing.out(Easing.exp));
  const exitProgress = 1 - progressBetween(frame, duration - exitFrames, duration, Easing.in(Easing.cubic));
  const style = frame < duration - exitFrames ? styleFor(enter, enterProgress) : styleFor(exit, exitProgress);
  return {wrapper: {perspective: 1100, position: 'absolute', inset: 0}, block: {position: 'absolute', inset: 0, ...style}};
};

export const LightSweep = ({start = 0, duration = 22, width, height, radius = 0}) => {
  const frame = useCurrentFrame();
  const progress = progressBetween(frame, start, start + duration, Easing.inOut(Easing.cubic));
  if (progress <= 0 || progress >= 1) return null;
  const x = -0.4 * width + progress * 1.8 * width;
  return (
    <div style={{position: 'absolute', inset: 0, borderRadius: radius, overflow: 'hidden', pointerEvents: 'none'}}>
      <div style={{position: 'absolute', top: -height, left: x, width: width * 0.22, height: height * 3, transform: 'rotate(18deg)',
        background: 'linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,0.22), rgba(255,255,255,0))', mixBlendMode: 'screen'}} />
    </div>
  );
};
