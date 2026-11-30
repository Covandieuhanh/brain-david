// ĐIỂM NHẤN TRÊN NGƯỜI (type 'emphasis' — David chốt 2026-11-07): làm nổi người đang nói ở câu đắt, KHÔNG che mặt.
// props: text ('CHỮ NHẤN', '\n' xuống dòng, ≤ 4 chữ, trích lời) · icon (tên trong lib/Icons) · at (giây tuyệt đối lúc bật)
//        zoom: BỎ (13/11/2026 — David: "bỏ hiệu ứng zoom ra zoom vào, không thẩm mỹ") — có trong scenes cũ cũng không zoom · toi (true = làm tối viền quanh người)
// anchor ('left' | 'right' | số thứ tự — graphic nói về một người cụ thể, ví dụ thẻ tên khách; mặc định người đang nói)
// Vị trí: faces.js (scripts/emphasis-position.py — mọi người trong khung + người đang nói). Chữ / biểu tượng vào
// khoảng trống sát người đó (lib/person-space.js), co cỡ theo khoảng trống, KHÔNG đè ai; khung dọc hẹp → dưới cằm. Không con số vị trí cố định.
import React from 'react';
import {AbsoluteFill, Easing, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, SAFE, BRAND_BOT, ease, popSpring, relativeFrame} from '../theme';
import {Icon} from '../library/icons';
import project from '../projects.js';
import FACES from '../faces.js';
import {people, choosePlace, anchoredPerson} from '../library/person-space';
import {WordReveal} from '../library/word-reveal';
import {pickWordStyle, toFrames} from '../library/motion';

const WIDTH = project.width, HEIGHT = project.height;
// Vị trí mặt SAU zoom (cùng công thức với export-final.py: khung zoom canh giữa mặt, kẹp trong khung hình)
export const zoomed = (face, zoom) => {
  const cropLeft = Math.max(0, Math.min(1 - 1 / zoom, face.centerX - 0.5 / zoom)), cropTop = Math.max(0, Math.min(1 - 1 / zoom, face.centerY - 0.5 / zoom));
  return {centerX: (face.centerX - cropLeft) * zoom, centerY: (face.centerY - cropTop) * zoom, width: face.width * zoom, height: face.height * zoom,
    left: ((face.left ?? face.centerX - face.width / 2) - cropLeft) * zoom, right: ((face.right ?? face.centerX + face.width / 2) - cropLeft) * zoom};
};

export const Emphasis = ({sceneId, start, text, icon, at, zoom = 1, darken = false, anchor}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, fps} = useVideoConfig();
  const appearFrame = at != null ? relativeFrame(at, start) : 6;
  const out = ease(frame, duration - 6, duration, 1, 0, Easing.in(Easing.cubic));   // ra gọn hơn vào (motion.js luật 2)
  const wordStyleVariant = pickWordStyle(sceneId);
  const popProgress = popSpring(frame, appearFrame);
  const isVertical = HEIGHT > WIDTH;
  // Mọi người trong khung (sau zoom) — chữ đặt vào khoảng trống sát NGƯỜI ĐANG NÓI (hoặc người được bám), không đè ai
  const personList = people(FACES[sceneId] || {centerX: 0.5, centerY: 0.42, width: 0.18, height: 0.3}, 1);   // không zoom (13/11/2026)
  const targetPerson = anchoredPerson(personList, anchor);
  const faceY = targetPerson.centerY * HEIGHT;
  const lines = (text || '').split('\n');
  const base = (isVertical ? 0.05 : 0.075) * HEIGHT, minimumSize = (isVertical ? 0.038 : 0.042) * HEIGHT;
  const chars = Math.max(1, ...lines.map((line) => line.length), icon && !text ? 4 : 1);
  const need = (candidateSize) => candidateSize * (0.52 * chars + 0.8) + 0.9 * base;          // bề rộng ô chữ ở cỡ s
  const space = choosePlace(personList, need(base * 0.8), targetPerson, need(minimumSize * 0.8));
  const fit = (space.width - 0.9 * base) / (0.52 * chars + 0.8);
  const under = isVertical && fit < minimumSize;
  const size = Math.round(under ? base : Math.max(minimumSize * 0.8, Math.min(base, fit)));
  const side = space.oppositeSide === 'right' ? 'right' : 'left';
  const top = Math.max(BRAND_BOT + 24, faceY - size * lines.length * 0.6);
  // Dưới cằm; mặt nằm thấp tới mức ô chữ bị kẹp lên đè miệng/cằm → đưa lên trên đầu (10/11/2026: chữ đè miệng ở video vòng đồng xu)
  const boxHeight = size * (1.12 * lines.length + 0.8) + (icon ? size * 2.3 : 0);
  const belowChin = faceY + targetPerson.height * 0.75 * HEIGHT, bottomLimit = SAFE.bottom - 140 - size * lines.length * 1.2 - 40;
  const aboveHead = Math.max(BRAND_BOT + 24, faceY - targetPerson.height * 0.95 * HEIGHT - boxHeight);
  const yUnder = belowChin <= bottomLimit || aboveHead + boxHeight > faceY - targetPerson.height * 0.6 * HEIGHT ? Math.min(belowChin, bottomLimit) : aboveHead;
  const box = under
    ? {left: WIDTH / 2, maxWidth: WIDTH - SAFE.left - SAFE.right, top: yUnder, textAlign: 'center', alignItems: 'center'}
    : side === 'right'
      ? {left: space.x0, maxWidth: space.width, top, alignItems: 'flex-start', textAlign: 'left'}
      : {right: WIDTH - space.x1, maxWidth: space.width, top, alignItems: 'flex-end', textAlign: 'right'};
  const darkenTarget = targetPerson;
  const offsetX = under ? 0 : (side === 'right' ? -1 : 1) * (1 - popProgress) * 60;
  const centerTransform = under ? 'translateX(-50%) ' : '';
  return (
    <AbsoluteFill style={{opacity: out, filter: out < 1 ? `blur(${(8 * (1 - out)).toFixed(2)}px)` : undefined}}>
      {darken && <AbsoluteFill style={{opacity: ease(frame, 0, 8) * 0.9,
        background: `radial-gradient(ellipse ${darkenTarget.width * 190}% ${darkenTarget.height * 160}% at ${darkenTarget.centerX * 100}% ${darkenTarget.centerY * 100}%, transparent 30%, rgba(0,0,0,0.8) 100%)`}} />}
      {(text || icon) && (
        <div style={{position: 'absolute', display: 'flex', flexDirection: 'column', gap: size * 0.18, ...box,
          padding: `${size * 0.28}px ${size * 0.4}px`, borderRadius: size * 0.22,
          background: COLORS.surface,
          opacity: Math.min(1, popProgress * 1.4), transform: `${centerTransform}translateX(${offsetX}px) scale(${0.85 + 0.15 * popProgress})`,
          transformOrigin: side === 'right' ? 'left center' : under ? 'center top' : 'right center'}}>
          {icon && <div style={{filter: `drop-shadow(0 0 18px rgba(${COLORS.accentRgb},0.55)) drop-shadow(0 4px 14px rgba(0,0,0,0.6))`}}>
            <Icon name={icon} size={size * 2.1} at={appearFrame} stroke={3} /></div>}
          {text && lines.map((line, i) => (
            <div key={i} style={{fontFamily: HEAD, fontWeight: 800, fontSize: size, lineHeight: 1.12, letterSpacing: 2,
              color: lines.length > 1 && i === lines.length - 1 ? COLORS.accent : COLORS.text, whiteSpace: 'nowrap',
              textShadow: '0 4px 24px rgba(0,0,0,0.75), 0 0 2px rgba(0,0,0,0.9)'}}><WordReveal text={line} startFrame={appearFrame + 3 + i * toFrames(0.15, fps)} variant={wordStyleVariant} /></div>
          ))}
          {text && <div style={{height: Math.max(4, size * 0.07), borderRadius: 4, background: COLORS.accent,
            width: ease(frame, appearFrame + 6, appearFrame + 18) * size * 0.5 * Math.max(...lines.map((line) => line.length)),
            boxShadow: `0 0 14px rgba(${COLORS.accentRgb},0.7)`, alignSelf: box.alignItems}} />}
        </div>
      )}
    </AbsoluteFill>
  );
};
