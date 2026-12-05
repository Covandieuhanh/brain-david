// Hai bên khung ngang (chế độ pillar), chạy suốt video, nền đặc — cột giữa để trống cho video dọc.
// Trái: chủ đề + người nói, rồi từ khoá của ý đang nói (ẩn khi có thẻ/chữ to chiếm ô SLOT).
// Phải: danh sách ý — chưa tới thì mờ, đang nói thì nhấn màu, nói xong thì tích.
// Dữ liệu: SIDES trong scenes.js — {eyebrow, title, speaker, keywords: [{at, text}], points: [{at, label}]}
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {BODY, COLORS, HEAD, ease, popSpring} from '../theme';
import {FPS, SCENES, SIDES, secondsToFrames} from '../scenes';
import {CENTER, FULL, LEFT, RIGHT, SLOT, SLOT_HEIGHT, TOP} from '../layout';
import {Eyebrow} from './overlay';

const Tick = ({checked, active}) => (
  <div style={{width: 40, height: 40, borderRadius: 20, flexShrink: 0, display: 'flex', alignItems: 'center',
    justifyContent: 'center', background: checked ? COLORS.accent : 'transparent', border: `3px solid ${checked || active ? COLORS.accent : COLORS.dim}`}}>
    {checked && <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="3.4"
      strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>}
  </div>
);

// Mục cuối cùng đã tới mốc
const current = (list, frame) => {
  let i = -1;
  list.forEach((x, index) => { if (frame >= secondsToFrames(x.at)) i = index; });
  return i;
};

export const Sides = () => {
  const frame = useCurrentFrame();
  const {eyebrow = 'CHỦ ĐỀ', title = '', speaker = '', keywords = [], points = []} = SIDES || {};
  // Ô SLOT đang có lớp phủ → ẩn từ khoá (mờ ra/vào 6 khung)
  const busy = SCENES.some((scene) => !FULL.has(scene.type) && frame >= secondsToFrames(scene.start) - 6 && frame < secondsToFrames(scene.end) + 6);
  const keywordOpacity = busy ? 0 : 1;
  const keywordIndex = current(keywords, frame);
  const currentKeyword = keywordIndex >= 0 ? keywords[keywordIndex] : null;
  const keywordEnter = currentKeyword ? popSpring(frame, secondsToFrames(currentKeyword.at)) : 0;
  const pointIndex = current(points, frame);
  const size = points.length <= 6 ? 34 : points.length <= 9 ? 28 : 23;
  return (
    <AbsoluteFill style={{background: COLORS.background}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 18% 30%, ${COLORS.accentSoft}, transparent 45%)`}} />
      <div style={{position: 'absolute', left: CENTER.x, width: CENTER.width, top: CENTER.y, height: CENTER.height, borderRadius: CENTER.radius, background: '#000', boxShadow: '0 18px 50px rgba(0,0,0,0.45)'}} />
      <div style={{position: 'absolute', left: CENTER.x - 14, width: 6, top: CENTER.y + CENTER.radius, height: CENTER.height - 2 * CENTER.radius, borderRadius: 3, background: COLORS.accent}} />

      <div style={{position: 'absolute', left: LEFT.x, width: LEFT.width, top: TOP}}>
        <Eyebrow>{eyebrow}</Eyebrow>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: title.length > 40 ? 54 : 66, lineHeight: 1.02,
          color: COLORS.text, textTransform: 'uppercase', marginTop: 10, paddingBottom: 6}}>{title}</div>
        {speaker && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 26, color: COLORS.muted, marginTop: 14}}>{speaker}</div>}
      </div>
      {currentKeyword && (
        <div style={{position: 'absolute', left: SLOT.x, width: SLOT.width, top: SLOT.y, height: SLOT_HEIGHT,
          opacity: keywordOpacity * ease(frame, secondsToFrames(currentKeyword.at), secondsToFrames(currentKeyword.at) + 8), transform: `translateY(${(1 - keywordEnter) * 24}px)`}}>
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 22, letterSpacing: 4, color: COLORS.muted}}>{'ĐANG NÓI VỀ'}</div>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: currentKeyword.text.length > 18 ? 58 : 76, lineHeight: 1.02,
            color: COLORS.accent, textTransform: 'uppercase', marginTop: 8, paddingBottom: 8}}>{currentKeyword.text}</div>
        </div>
      )}

      {points.length > 0 && (
        <div style={{position: 'absolute', left: RIGHT.x, width: RIGHT.width, top: TOP}}>
          <Eyebrow>NỘI DUNG</Eyebrow>
          <div style={{display: 'flex', flexDirection: 'column', gap: size * 0.75, marginTop: 26}}>
            {points.map((point, index) => {
              const done = index < pointIndex, active = index === pointIndex;
              return (
                <div key={index} style={{display: 'flex', alignItems: 'center', gap: 18,
                  opacity: done ? 0.72 : active ? 1 : 0.38}}>
                  <Tick checked={done} active={active} />
                  <div style={{fontFamily: BODY, fontWeight: active ? 700 : 600, fontSize: size, lineHeight: 1.2,
                    color: active ? COLORS.text : COLORS.muted, paddingBottom: 4}}>{point.label}</div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};
