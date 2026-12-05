// Nền khung ngang kiểu phông mờ (SIDES.style = 'backdrop'): chính video dọc phóng kín khung, làm mờ và tối làm phông sống;
// cột giữa bo góc để trống cho column-background.py ghép video sắc nét vào. Hai bên luôn có hiệu ứng chạy theo lời (David 05/12/2026:
// video dọc vào khung bo tròn góc, chỗ còn không gian thì kết hợp trình bày hiệu ứng với chuyển động cho thẩm mỹ):
// - trái: chủ đề nhỏ; thẻ "Đang nói về" luôn hiện, đổi từ khoá bằng chuyển động trượt; dưới là dòng tiến trình các ý, ý đang nói sáng và có vạch chạy;
// - phải: danh sách ý tích dần theo lời, ý mới bật vào, ý cũ mờ dần (giữ tối đa POINT_LIMIT ý); cảnh sideClip đang chạy thì danh sách nhường chỗ;
// - nền: quầng màu nhấn trôi chậm để khung không đứng yên.
// Cột nằm một bên (khoá column trong output.js): thẻ từ khoá to chạy hết vùng liền AREA, dưới chia hai cột: tiến trình các ý và danh sách ý;
// cảnh sideClip chiếm vùng liền thì cả thẻ và hai danh sách nhường chỗ.
// Dữ liệu: SIDES trong scenes.js — {style: 'backdrop', eyebrow, title, keywords: [{at, text}], points: [{at, label}]}
import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, ease, popSpring} from '../theme';
import {SCENES, SIDES, secondsToFrames} from '../scenes';
import {AREA, CENTER, LEFT, RIGHT, TOP} from '../layout';
import {Eyebrow} from './overlay';

const FADE = 10, POINT_LIMIT = 5, SWITCH = 12;
// ô chữ của thẻ từ khoá cao vừa một dòng khi mọi từ khoá ngắn, hai dòng khi có từ khoá dài, để thẻ không thừa khoảng trống

const Check = ({size = 40, done = true}) => (
  <div style={{width: size, height: size, borderRadius: size / 2, flexShrink: 0, background: done ? COLORS.accent : 'transparent',
    border: done ? 'none' : `2px solid ${COLORS.line}`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
    <svg width={size * 0.55} height={size * 0.55} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>
  </div>
);

export const BackdropSides = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const {eyebrow = '', title = '', keywords = [], points = []} = SIDES || {};
  const sideClip = SCENES.find((scene) => scene.type === 'sideClip' && frame >= secondsToFrames(scene.start) - FADE && frame < secondsToFrames(scene.end) + FADE);
  const listOpacity = sideClip ? 1 - Math.min(ease(frame, secondsToFrames(sideClip.start) - FADE, secondsToFrames(sideClip.start)),
    1 - ease(frame, secondsToFrames(sideClip.end), secondsToFrames(sideClip.end) + FADE)) : 1;
  const keywordIndex = keywords.findLastIndex((keyword) => frame >= secondsToFrames(keyword.at));
  const shownPoints = points.map((point, index) => ({...point, index})).filter((point) => frame >= secondsToFrames(point.at)).slice(-POINT_LIMIT);
  const drift = frame / 30;
  const glowX = 18 + Math.sin(drift / 6) * 6, glowY = 24 + Math.cos(drift / 7) * 8;
  const glow2X = 84 + Math.cos(drift / 8) * 5, glow2Y = 76 + Math.sin(drift / 5) * 7;

  // thẻ từ khoá: từ khoá cũ trượt lên mờ đi, từ khoá mới trượt lên từ dưới
  const keywordAt = keywordIndex >= 0 ? secondsToFrames(keywords[keywordIndex].at) : 0;
  const switchProgress = keywordIndex >= 0 ? ease(frame, keywordAt, keywordAt + SWITCH) : 0;
  const cardEnter = keywords.length ? popSpring(frame, secondsToFrames(keywords[0].at)) : 0;
  const keywordBox = (text, offset, opacity) => (
    <div style={{position: 'absolute', left: 0, right: 0, top: 0, transform: `translateY(${offset}px)`, opacity,
      fontFamily: HEAD, fontWeight: 800, fontSize: AREA ? (text.length > 16 ? 76 : 96) : (text.length > 16 ? 54 : 66), lineHeight: 1.02, color: COLORS.accent, textTransform: 'uppercase', paddingBottom: 4}}>{text}</div>
  );
  // vạch tiến trình trong ý đang nói: chạy từ mốc ý này tới mốc ý kế tiếp
  const nextAt = keywordIndex + 1 < keywords.length ? secondsToFrames(keywords[keywordIndex + 1].at) : durationInFrames;
  const sectionProgress = keywordIndex >= 0 ? Math.min(1, Math.max(0, (frame - keywordAt) / Math.max(1, nextAt - keywordAt))) : 0;

  // chưa tới từ khoá đầu tiên thì chưa có thẻ (tránh đọc từ khoá không tồn tại)
  const keywordCard = keywordIndex >= 0 && (
          <div style={{padding: '26px 30px 28px', borderRadius: 28, background: COLORS.card, border: `2px solid ${COLORS.line}`, boxShadow: '0 18px 50px rgba(0,0,0,0.45)'}}>
            <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 20, letterSpacing: 4, color: COLORS.muted}}>{'ĐANG NÓI VỀ'}</div>
            <div style={{position: 'relative', height: keywords.every((keyword) => keyword.text.length <= 22) ? (AREA ? 104 : 76) : (AREA ? 200 : 140), marginTop: 10, overflow: 'hidden'}}>
              {keywordIndex > 0 && switchProgress < 1 && keywordBox(keywords[keywordIndex - 1].text, -60 * switchProgress, 1 - switchProgress)}
              {keywordBox(keywords[keywordIndex].text, keywordIndex > 0 ? 60 * (1 - switchProgress) : 0, keywordIndex > 0 ? switchProgress : 1)}
            </div>
            <div style={{height: 6, marginTop: 14, borderRadius: 3, background: COLORS.line, overflow: 'hidden'}}>
              <div style={{width: `${sectionProgress * 100}%`, height: '100%', borderRadius: 3, background: COLORS.accent}} />
            </div>
          </div>
  );
  const keywordList = (
          <div style={{display: 'flex', flexDirection: 'column', gap: 14}}>
            {keywords.map((keyword, index) => {
              const passed = index < keywordIndex, current = index === keywordIndex;
              const lit = current ? ease(frame, keywordAt, keywordAt + SWITCH) : 0;
              return (
                <div key={index} style={{display: 'flex', alignItems: 'center', gap: 16, opacity: current ? 0.55 + 0.45 * lit : passed ? 0.55 : 0.28}}>
                  <div style={{width: current ? 30 : 14, height: 14, borderRadius: 7, background: current || passed ? COLORS.accent : COLORS.line}} />
                  <div style={{fontFamily: BODY, fontWeight: current ? 800 : 600, fontSize: current ? 26 : 22, color: COLORS.text, paddingBottom: 2}}>{keyword.text.toLowerCase()}</div>
                </div>
              );
            })}
          </div>
  );
  const pointList = (
          <>
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 20, letterSpacing: 4, color: COLORS.muted, marginBottom: 22}}>{'Ý CHÍNH'}</div>
          <div style={{display: 'flex', flexDirection: 'column', gap: 18}}>
            {shownPoints.map((point, position) => {
              const enter = popSpring(frame, secondsToFrames(point.at));
              const newest = position === shownPoints.length - 1;
              return (
                <div key={point.index} style={{display: 'flex', alignItems: 'center', gap: 18, padding: newest ? '18px 26px' : '12px 22px', borderRadius: 999,
                  background: newest ? COLORS.card : 'rgba(0,0,0,0.25)', border: `2px solid ${newest ? COLORS.line : 'transparent'}`,
                  boxShadow: newest ? '0 18px 50px rgba(0,0,0,0.45)' : 'none', opacity: enter * (newest ? 1 : 0.6),
                  transform: `translateX(${(1 - enter) * 50}px) scale(${0.9 + 0.1 * enter})`, transformOrigin: 'left center', alignSelf: 'flex-start'}}>
                  <Check size={newest ? 40 : 30} />
                  <div style={{fontFamily: BODY, fontWeight: 700, fontSize: newest ? 32 : 25, lineHeight: 1.2, color: COLORS.text, paddingBottom: 3}}>{point.label}</div>
                </div>
              );
            })}
          </div>
          </>
  );

  return (
    <AbsoluteFill style={{background: COLORS.background, overflow: 'hidden'}}>
      <OffthreadVideo src={staticFile('source.mp4')} muted
        style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(42px) brightness(0.4) saturate(1.1)', transform: 'scale(1.15)'}} />
      <AbsoluteFill style={{background: `linear-gradient(90deg, rgba(0,0,0,0.6), rgba(0,0,0,0.12) 34%, rgba(0,0,0,0.12) 66%, rgba(0,0,0,0.6))`}} />
      <AbsoluteFill style={{background: `radial-gradient(circle at ${glowX}% ${glowY}%, rgba(${COLORS.accentRgb},0.24), transparent 38%)`}} />
      <AbsoluteFill style={{background: `radial-gradient(circle at ${glow2X}% ${glow2Y}%, rgba(${COLORS.accentRgb},0.14), transparent 34%)`}} />
      <div style={{position: 'absolute', left: CENTER.x, width: CENTER.width, top: CENTER.y, height: CENTER.height, borderRadius: CENTER.radius,
        background: '#000', boxShadow: '0 24px 70px rgba(0,0,0,0.6)'}} />

      {/* bên trái: chủ đề, thẻ đang nói về, dòng tiến trình các ý */}
      <div style={{position: 'absolute', left: LEFT.x, width: LEFT.width, top: TOP}}>
        <Eyebrow style={{fontSize: 22}}>{eyebrow}</Eyebrow>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 40, lineHeight: 1.05, color: COLORS.text, textTransform: 'uppercase', marginTop: 8}}>{title}</div>
      </div>

      {keywordIndex >= 0 && !AREA && (
        <div style={{position: 'absolute', left: LEFT.x, width: LEFT.width, top: '30%', opacity: cardEnter, transform: `translateX(${(1 - cardEnter) * -40}px)`}}>
          {keywordCard}
          <div style={{marginTop: 34}}>{keywordList}</div>
        </div>
      )}
      {keywordIndex >= 0 && AREA && listOpacity > 0 && (
        <div style={{position: 'absolute', left: AREA.x, width: AREA.width, top: '24%', opacity: cardEnter * listOpacity, transform: `translateY(${(1 - cardEnter) * 40}px)`}}>
          {keywordCard}
          <div style={{display: 'flex', gap: RIGHT.x - LEFT.x - LEFT.width, marginTop: 44}}>
            <div style={{width: LEFT.width}}>{keywordList}</div>
            <div style={{width: RIGHT.width}}>{shownPoints.length > 0 && pointList}</div>
          </div>
        </div>
      )}

      {/* cột ở giữa: bên phải là danh sách ý tích dần theo lời */}
      {!AREA && shownPoints.length > 0 && listOpacity > 0 && (
        <div style={{position: 'absolute', left: RIGHT.x, width: RIGHT.width, top: '26%', opacity: listOpacity}}>{pointList}</div>
      )}
    </AbsoluteFill>
  );
};
