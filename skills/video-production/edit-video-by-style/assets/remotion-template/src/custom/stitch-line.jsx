// ĐƯỜNG MAY — tấm trong chỗ trống thật của khung, không che người nói. Hai kiểu còn dùng (hình mẫu The Diary Of A CEO),
// vẽ theo bộ nhận diện chung (asset-library/design-tokens.js):
//   thẻ tên  : {nameTag: {label?, name: {text, at}, role?: {text, at}}} → tên to + vai trò, lúc người nói tự giới thiệu
//   câu đắt  : {quote: {text, at}}                                 → một câu chữ to theo lời, một từ `*nhấn*`
// Các kiểu tự chế khác (dải chương, nút khâu, bộ vét, thẻ lật, gạch thay, số mốc, mảnh ghép, lời nhắc, khuôn áo) đã xoá; video cũ dựng lại từ lịch sử git.
// Hiệu ứng vào / ra (custom/effects.jsx): slide · flip-3d · rotate-3d · curtain · zoom · blur; sweep = giây vệt sáng quét qua tấm.
// override = {x, y, width, height} phần khung 0–1, neo góc trên trái. scenes.js: {type: 'drawing', props: {drawing: 'StitchLine', override, keepCaptions: true, …}}
import React from 'react';
import {AbsoluteFill, Easing, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, ease, relativeFrame} from '../theme';
import {WordReveal} from '../library/word-reveal';
import {pickWordStyle} from '../library/motion';
import {enterExitStyle, LightSweep} from './effects';
import FACES from '../faces.js';
import {people, choosePlace} from '../library/person-space';
import {SAFE, BRAND_BOT} from '../theme';

const DEFAULT_BOX = {x: 0.305, y: 0.075, width: 0.41, height: 0.18};
// Né cả ĐẦU người, không chỉ mặt (lỗi bản Ngày 1 kênh 4 phút, 04/12/2026: tấm đặt cứng giữa phía trên khung đè lên tóc và trán người quay cận cảnh).
// Vùng đầu = khung mặt dò được, kéo lên thêm HEAD_RATIO × chiều cao mặt (tóc, trán) và ra hai bên theo đệm của person-space.
// Tấm đặt cứng mà chạm vùng đầu thì chuyển sang khoảng trống bên cạnh người (choosePlace), cao hơn để chữ xuống tối đa ba dòng.
const HEAD_RATIO = 0.6;
const placeAwayFromHead = (sceneId, wanted, frameWidth, frameHeight) => {
  const face = FACES[sceneId];
  if (!face) return wanted;
  const personList = people(face);
  const headTop = (person) => (person.top ?? person.centerY - person.height / 2) - person.height * HEAD_RATIO;
  const touchesHead = personList.some((person) => wanted.x * frameWidth < person.rightEdge && (wanted.x + wanted.width) * frameWidth > person.leftEdge
    && wanted.y < (person.bottom ?? person.centerY + person.height / 2) && wanted.y + wanted.height > headTop(person) - 0.03);
  if (!touchesHead) return wanted;
  const place = choosePlace(personList, frameWidth * 0.3, null, frameWidth * 0.17);
  const margin = frameWidth * 0.015;
  const top = Math.max(SAFE.top, BRAND_BOT + frameHeight * 0.03) / frameHeight;
  return {x: (place.x0 + margin) / frameWidth, y: top, width: Math.min(frameWidth * 0.4, place.width - margin * 2) / frameWidth, height: 0.3};
};
const longestWordLength = (text) => Math.max(1, ...String(text ?? '').replace(/\*/g, '').split('\n').map((line) => line.length));
// Cỡ chữ lớn nhất để chữ vừa ô rộng `boxWidth` cao `boxHeight`, được xuống tối đa `maxLines` dòng (ngắt ở dấu cách). Tính một dòng thì ô hẹp ở khung ngang
// cho chữ quá nhỏ (lỗi bản xem 27/11/2026: chữ 14–24 px). characterWidth = bề ngang một ký tự theo em, paddingEm = khoảng đệm theo em, lineHeight = chiều cao dòng.
const fitFontSize = (text, boxWidth, boxHeight, {maxLines = 2, characterWidth = 0.52, paddingEm = 0.6, lineHeight = 1.12} = {}) => {
  const words = String(text ?? '').replace(/\*/g, '').split(/\s+/).filter(Boolean);
  let bestSize = 0;
  for (let lineCount = 1; lineCount <= Math.min(maxLines, Math.max(1, words.length)); lineCount++) {
    const lineCharacters = lineCount === 1 ? longestWordLength(text) : Math.ceil(longestWordLength(text) / lineCount) + Math.max(...words.map((x) => x.length)) * 0.5;   // ngắt ở từ nên dòng dài hơn chia đều
    bestSize = Math.max(bestSize, Math.min(boxHeight / (lineCount * lineHeight), boxWidth / (lineCharacters * characterWidth + paddingEm)));
  }
  return bestSize;
};
const progress = (frame, startFrame, durationFrames = 22) => ease(frame, startFrame, startFrame + durationFrames, 0, 1, Easing.out(Easing.exp));   // tiến độ vẽ 0..1

// Nền tấm: tối, có hạt (nền hạt — kiểu "giấy ảnh"), không làm mờ hình phía sau. motionStyle = enterExitStyle (hiệu ứng vào / ra của cảnh)
const Panel = ({width, height, radius, children, motionStyle, sweep}) => (
  <div style={motionStyle.wrapper}><div style={motionStyle.block}>
    <div style={{position: 'absolute', inset: 0, borderRadius: radius, overflow: 'hidden',
      background: `linear-gradient(180deg, rgba(${COLORS.cardRgb},0.93), rgba(${COLORS.cardRgb},0.88))`, border: `1.5px solid rgba(${COLORS.lightRgb},0.09)`,
      boxShadow: `0 18px 50px rgba(${COLORS.shadowRgb},0.45)`}}>
      <svg width={width} height={height} style={{position: 'absolute', inset: 0, opacity: 0.09, mixBlendMode: 'screen'}}>
        <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" /></filter>
        <rect width={width} height={height} filter="url(#grain)" />
      </svg>
    </div>
    {children}
    {sweep != null && <LightSweep start={sweep} width={width} height={height} radius={radius} />}
  </div></div>
);

export const StitchLine = ({sceneId, start, override = DEFAULT_BOX, quote, nameTag, enter = 'slide', exit = 'blur', sweep}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const revealVariant = pickWordStyle(sceneId);
  const motionStyle = enterExitStyle(frame, duration, {enter, exit});
  const sweepStart = sweep != null ? relativeFrame(sweep, start) : null;          // khung bắt đầu vệt sáng quét qua tấm
  const placed = placeAwayFromHead(sceneId, override, frameWidth, frameHeight);
  const x = placed.x * frameWidth, y = placed.y * frameHeight, width = placed.width * frameWidth, height = placed.height * frameHeight;
  const box = {position: 'absolute', left: x, top: y, width, height};

  const padding = height * 0.16, radius = height * 0.14;

  // ── thẻ tên + vai trò (tên + vai trò ngay lần đầu người nói tự giới thiệu, ngắn, một lần):
  //    {nameTag: {label?, name: {text, at}, role: {text, at}}} — chữ đúng lời lúc người nói tự nói tên / việc đang làm
  if (nameTag) {
    const nameAt = relativeFrame(nameTag.name.at, start), roleAt = nameTag.role ? relativeFrame(nameTag.role.at, start) : Infinity;
    const narrow = width < height * 3.2;                                    // ô hẹp (khung dọc): vai trò xuống dưới tên, không đặt bên phải
    const nameSize = Math.min(height * (narrow ? 0.26 : 0.36), (width * (narrow ? 0.8 : 0.5)) / (longestWordLength(nameTag.name.text) * 0.56 + 0.4));
    const roleProgress = frame >= roleAt ? progress(frame, roleAt, 16) : 0;
    return (
      <AbsoluteFill>
        <div style={box}>
          <Panel width={width} height={height} radius={radius} motionStyle={motionStyle} sweep={sweepStart}>
            <div style={{position: 'absolute', left: padding * 1.3, top: 0, bottom: 0, display: 'flex', alignItems: 'center', gap: padding * 0.9}}>
              <div style={{width: 5, height: height * 0.56, borderRadius: 3, background: COLORS.accent, transform: `scaleY(${progress(frame, nameAt - 6, 14)})`}} />
              <div>
                {nameTag.label && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: height * 0.095, letterSpacing: 3, color: COLORS.accent, textTransform: 'uppercase'}}>
                  <WordReveal text={nameTag.label} startFrame={2} variant={revealVariant} /></div>}
                {frame >= nameAt - 1 && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: nameSize, lineHeight: 1.05, color: COLORS.text, textTransform: 'uppercase', letterSpacing: 2}}>
                  <WordReveal text={nameTag.name.text} startFrame={nameAt} variant={revealVariant} /></div>}
                {narrow && nameTag.role && frame >= roleAt - 1 && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: Math.min(height * 0.11, nameSize * 0.5), lineHeight: 1.2,
                  color: COLORS.muted, marginTop: height * 0.03, opacity: roleProgress, transform: `translateY(${(1 - roleProgress) * 10}px)`}}>
                  <WordReveal text={nameTag.role.text} startFrame={roleAt} variant={revealVariant} /></div>}
              </div>
            </div>
            {!narrow && nameTag.role && frame >= roleAt - 1 && <div style={{position: 'absolute', right: padding * 1.3, top: 0, bottom: 0, display: 'flex', alignItems: 'center',
              opacity: roleProgress, transform: `translateX(${(1 - roleProgress) * 20}px)`}}>
              <div style={{fontFamily: BODY, fontWeight: 700, fontSize: height * 0.13, lineHeight: 1.2, color: COLORS.muted, textAlign: 'right', whiteSpace: 'pre-line'}}>
                <WordReveal text={nameTag.role.text} startFrame={roleAt} variant={revealVariant} /></div></div>}
          </Panel>
        </div>
      </AbsoluteFill>
    );
  }


  // ── câu đắt (một câu đắt chữ to theo lời, một từ nhấn đổi màu): chữ to giữa tấm
  if (quote) {
    const quoteSize = Math.min(height * 0.3, fitFontSize(quote.text, width - padding * 2.4, height - padding * 2, {maxLines: width < height * 1.6 ? 4 : 3, characterWidth: 0.5, paddingEm: 0.4}));   // tấm hẹp bên cạnh người: cho bốn dòng để chữ đủ to
    return (
      <AbsoluteFill>
        <div style={box}>
          <Panel width={width} height={height} radius={radius} motionStyle={motionStyle} sweep={sweepStart}>
            <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: `0 ${padding * 1.2}px`,
              fontFamily: HEAD, fontWeight: 800, fontSize: quoteSize, lineHeight: 1.1, color: COLORS.text, textTransform: 'uppercase', textAlign: 'center', whiteSpace: 'pre-line', textWrap: 'balance'}}>   {/* cân dòng: không để một chữ lẻ rớt xuống dòng riêng (lỗi bản 01/12/2026: "TÔI" đứng một mình) */}
              <WordReveal text={quote.text} startFrame={relativeFrame(quote.at, start)} variant={revealVariant} /></div>
          </Panel>
        </div>
      </AbsoluteFill>
    );
  }

  return null;
};
