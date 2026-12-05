// MÀN HÀNH ĐỘNG + MÀN CHỐT (người dùng chốt 2026-11-02): mục tiêu video = người xem HIỂU ý chính rồi LÀM theo.
//
// action — người nói nêu một việc người xem có thể làm ("ra tắm nắng một tí", "tìm hiểu thêm về Haruku và áp dụng") →
//   màn toàn cảnh: biểu tượng của việc đó vẽ dần trong vòng tròn, ô tick bật lên lúc `doneAt` (= "làm được"), bên dưới NGUYÊN VĂN
//   câu nói (`quote`, `**từ**` tô nhấn). Phụ đề tạm ẩn (câu to = phụ đề). props: {icon, quote, quoteAt?, doneAt?, eyebrow?}
//   eyebrow chỉ khi trích được từ lời (vd. 'MỖI NGÀY'); không có thì bỏ.
// callToAction — MÀN CHỐT ở ~4 s cuối mọi video: câu chốt Claude TỰ SÁNG TẠO theo nội dung từng video (props {text, kind}; kind chọn
//   biểu tượng: comment | save | follow | share — call-to-action.js). Thiếu props → câu dự phòng trong call-to-action.js. Màn toàn cảnh: video gốc vẫn chạy trong khung bo góc
//   phía trên (vẫn thấy vẫy tay/like chào — public/source.mp4, render-layers.mjs tự nối), câu chốt to bên dưới, phụ đề vẫn chạy ở đáy.
//   Podcast (không có hình): chỉ ô câu chốt, Place đặt giữa sân khấu. props: {text?} ghi đè câu mặc định cho riêng video đó.
import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, SAFE, SAFE_WIDTH, ease, inOut, popSpring, relativeFrame} from '../theme';
import {Eyebrow} from './overlay';
import {FullShell} from './full-screen';
import {Icon} from '../library/icons';
import {Quote} from './full-screen-card';
import CALL_TO_ACTION, {CALL_TO_ACTION_ICONS, CALL_TO_ACTION_TICK} from '../library/call-to-action.js';
import project from '../projects.js';
import FRAME from '../frames.js';
import {secondsToFrames} from '../scenes';

const Tick = ({progress, size}) => (
  <div style={{position: 'absolute', right: -size * 0.02, bottom: -size * 0.02, width: size * 0.34, height: size * 0.34, borderRadius: '50%',
    background: COLORS.good, boxShadow: `0 8px 30px rgba(${COLORS.shadowRgb},0.45)`, display: 'flex', alignItems: 'center', justifyContent: 'center',
    transform: `scale(${progress})`}}>
    <svg width={size * 0.2} height={size * 0.2} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="3.6" strokeLinecap="round" strokeLinejoin="round">
      <path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.min(1, progress)} />
    </svg>
  </div>
);

import PROFILE from '../profile.json';
import {SHORT_VERTICAL} from '../progress-bar.js';
import {PILLAR} from '../layout.js';   // khung ngang từ gốc dọc: cột không có thanh nút của nền tảng, thẻ chốt hạ sát đáy để không đè mặt (05/12/2026)   // video dọc ngắn → màn chốt trên hình (10/11/2026)
// 2 trạng thái: không câu trích dài — chỉ biểu tượng + tick + nhãn ngắn `label` (≤ 4 chữ, cụm việc gọn, trọn ý, đúng lời); phụ đề vẫn chạy
export const Action = ({start, icon = 'checks', quote: quoteText, quoteAt, doneAt, eyebrow, label}) => {
  // 2 trạng thái: nhãn = `label`, không có thì lấy cụm **nhấn** trong câu (cụm việc đúng lời), tối đa 5 chữ
  const emphasisPhrase = quoteText && (quoteText.match(/\*\*([^*]+)\*\*/) || [])[1];
  const quote = PROFILE.two_states ? (label || (emphasisPhrase ? `**${emphasisPhrase.split(/\s+/).slice(0, 5).join(' ')}**` : null)) : quoteText;
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const size = 300;
  const done = popSpring(frame, doneAt != null ? relativeFrame(doneAt, start) : Math.round(duration * 0.55));
  return (
    <FullShell>
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 250, height: 1000, display: 'flex', flexDirection: 'column',
        justifyContent: 'center', alignItems: 'flex-start', gap: 56}}>
        <div style={{position: 'relative', width: size, height: size, borderRadius: '50%', border: `3px solid ${COLORS.accent}`,
          background: COLORS.accentSoft, display: 'flex', alignItems: 'center', justifyContent: 'center',
          transform: `scale(${0.85 + 0.15 * popSpring(frame, 2)})`, boxShadow: `0 0 50px rgba(${COLORS.accentRgb},0.25)`}}>
          <Icon name={icon} size={size * 0.62} at={4} stroke={2.8} />
          <Tick progress={done} size={size} />
        </div>
        {eyebrow && <Eyebrow style={{marginBottom: -30}}>{eyebrow}</Eyebrow>}
        {quote && <Quote text={quote} start={start} at={quoteAt} />}
      </div>
    </FullShell>
  );
};

// Dấu tick nhỏ ở góc biểu tượng (bật nảy đúng lúc tiếng "ting")
const MiniTick = ({progress}) => (
  <div style={{position: 'absolute', right: -6, top: -6, width: 54, height: 54, borderRadius: '50%', background: COLORS.good,
    border: `4px solid ${COLORS.background}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${progress})`,
    boxShadow: `0 0 ${24 * Math.min(1, progress)}px rgba(48,164,108,0.8)`}}>
    <svg width={28} height={28} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="3.8" strokeLinecap="round" strokeLinejoin="round">
      <path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.min(1, progress)} />
    </svg>
  </div>
);

// Ô câu chốt: bong bóng bình luận + ba chấm "đang gõ" → câu hiện từng từ (`**…**` tô nhấn)
const CallToActionBox = ({text, kind, top, frame, tickFrame, left = SAFE.left, width = SAFE_WIDTH}) => {
  const message = text || CALL_TO_ACTION.text;
  const iconKind = kind || (text ? 'comment' : CALL_TO_ACTION.kind);
  const parts = message.split(/(\*\*[^*]+\*\*)/).filter(Boolean);
  const characterCount = message.replace(/\*\*/g, '').length, size = characterCount <= 45 ? 50 : characterCount <= 60 ? 46 : 42;   // ≤ 3 dòng, đáy ô trên dải phụ đề
  let wordIndex = 0;
  return (
    <div style={{position: 'absolute', left, top, width, padding: '30px 34px', boxSizing: 'border-box',
      borderRadius: 36, background: COLORS.card, border: `2px solid ${COLORS.line}`, boxShadow: '0 30px 80px rgba(0,0,0,0.45)',
      display: 'flex', alignItems: 'center', gap: 30, transform: `translateY(${(1 - popSpring(frame, 4)) * 40}px)`, opacity: ease(frame, 2, 10)}}>
      <div style={{position: 'relative', flexShrink: 0, width: 140, height: 140, borderRadius: '50%', background: COLORS.accent,
        display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 + 0.04 * Math.sin(frame / 6)})`,
        boxShadow: `0 0 60px rgba(${COLORS.accentRgb},0.45)`}}>
        <svg width={82} height={82} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
          {(CALL_TO_ACTION_ICONS[iconKind] || CALL_TO_ACTION_ICONS.comment).map((pathData, i) => <path key={i} d={pathData} />)}
        </svg>
        {iconKind === 'comment' && <div style={{position: 'absolute', top: 55, display: 'flex', gap: 9}}>
          {[0, 1, 2].map((i) => (
            <div key={i} style={{width: 10, height: 10, borderRadius: '50%', background: COLORS.background,
              opacity: 0.35 + 0.65 * Math.max(0, Math.sin((frame - i * 5) / 5))}} />
          ))}
        </div>}
        <MiniTick progress={popSpring(frame, tickFrame, {damping: 9, stiffness: 220, mass: 0.6})} />
      </div>
      <div style={{fontFamily: BODY, fontWeight: 700, fontSize: size, lineHeight: 1.3, color: COLORS.text, textWrap: 'balance'}}>
        {parts.map((part, i) => {
          const isEmphasis = part.startsWith('**');
          const words = part.replace(/\*\*/g, '').split(/(\s+)/).map((word, j) => {
            if (/^\s+$/.test(word)) return word;
            const appearFrame = 10 + (wordIndex++) * 2;
            return <span key={`${i}-${j}`} style={{opacity: 0.12 + 0.88 * ease(frame, appearFrame, appearFrame + 6), color: isEmphasis ? COLORS.accent : COLORS.text}}>{word}</span>;
          });
          return isEmphasis && part.length <= 30 ? <span key={i} style={{whiteSpace: 'nowrap'}}>{words}</span> : words;
        })}
      </div>
    </div>
  );
};

export const CallToAction = ({start, text, kind}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  // VIDEO DỌC NGẮN (David chốt 10/11/2026): không thu nhỏ video — câu chốt hiện ngay trên khung hình, đáy vùng an toàn, video kết ở chữ cuối
  if (SHORT_VERTICAL && !project.podcast) {
    return <AbsoluteFill style={{opacity: ease(frame, 0, 8)}}>
      <AbsoluteFill style={{background: 'linear-gradient(to top, rgba(0,0,0,0.55), rgba(0,0,0,0) 45%)'}} />
      <CallToActionBox text={text} kind={kind} top={PILLAR ? project.height - 380 : SAFE.bottom - 330} frame={frame} tickFrame={secondsToFrames(start + CALL_TO_ACTION_TICK) - secondsToFrames(start)} />
    </AbsoluteFill>;
  }
  if (project.podcast) {
    return <AbsoluteFill style={{opacity: inOut(frame, duration, 10, 10)}}><CallToActionBox text={text} kind={kind} top={SAFE.overlayTop + 10} frame={frame} tickFrame={secondsToFrames(start + CALL_TO_ACTION_TICK) - secondsToFrames(start)} /></AbsoluteFill>;
  }
  // khung video: 9:16 thu nhỏ, co dần từ toàn khung vào chỗ (người xem thấy "video lùi lại nhường chỗ cho lời chốt")
  const shrinkProgress = ease(frame, 0, 14);
  // khung ngang (07/11/2026 — bản dọc làm video co thành ô dọc lệch trái, câu chốt rơi khỏi khung): ô 16:9 rộng 56% giữa trên, câu chốt bên dưới
  const isLandscape = project.width > project.height, frameWidth = project.width, frameHeight = project.height;
  // Có khung chủ thể (frames.js — người đã nằm trong ô riêng trên source.mp4): ô màn chốt chỉ cắt đúng ô người, cùng tỉ lệ ô người,
  // không chiếu cả khung hình (13/11/2026 — David: "ảnh vuông mà khung lại chữ nhật bị thừa ra ngoài").
  const inset = 0.006, targetCrop = FRAME ? {x: FRAME.x + inset, y: FRAME.y + inset * frameWidth / frameHeight, width: FRAME.width - 2 * inset, height: FRAME.height - 2 * inset * frameWidth / frameHeight} : {x: 0, y: 0, width: 1, height: 1};
  // có khung chủ thể: ô người trượt nguyên tỉ lệ từ chỗ cũ vào giữa (không lộ nền tối quanh ô khi đang co)
  const visibleCrop = FRAME ? targetCrop : {x: 0, y: 0, width: 1, height: 1};   // phần source.mp4 đang thấy
  const targetAspect = targetCrop.width * frameWidth / (targetCrop.height * frameHeight);                                                        // tỉ lệ ô cuối = tỉ lệ phần cắt
  const boxHeight = isLandscape ? Math.round(frameWidth * 0.5 * 9 / 16) : Math.round(400 * 16 / 9), boxWidth = Math.round(FRAME ? boxHeight * targetAspect : isLandscape ? frameWidth * 0.5 : 400),
    boxX = (frameWidth - boxWidth) / 2, boxY = isLandscape ? Math.round(frameHeight * 0.07) : 240;   // ngang: ô cao 28% bề ngang để thẻ kết thúc trên thanh thời gian (08/11/2026)
  const finalScale = boxHeight / (targetCrop.height * frameHeight), scale = 1 + (finalScale - 1) * shrinkProgress;                                          // co đều, không méo hình khi đang co
  const width = visibleCrop.width * frameWidth * scale, height = visibleCrop.height * frameHeight * scale, x = visibleCrop.x * frameWidth + (boxX - visibleCrop.x * frameWidth) * shrinkProgress, y = visibleCrop.y * frameHeight + (boxY - visibleCrop.y * frameHeight) * shrinkProgress;
  const videoWidth = width / visibleCrop.width, videoHeight = height / visibleCrop.height;
  return (
    <FullShell hold>
      <div style={{position: 'absolute', left: x, top: y, width, height, borderRadius: 36 * shrinkProgress, overflow: 'hidden',
        border: shrinkProgress > 0.5 ? `3px solid ${COLORS.accent}` : 'none', boxShadow: '0 30px 90px rgba(0,0,0,0.6)'}}>
        <OffthreadVideo src={staticFile('source.mp4')} trimBefore={secondsToFrames(start)} muted
          style={{position: 'absolute', left: -visibleCrop.x * videoWidth, top: -visibleCrop.y * videoHeight, width: videoWidth, height: videoHeight, objectFit: 'fill'}} />
      </div>
      <CallToActionBox text={text} kind={kind} top={boxY + boxHeight + (isLandscape ? 24 : 30)} frame={frame - 8} tickFrame={secondsToFrames(start + CALL_TO_ACTION_TICK) - secondsToFrames(start) - 8}
        {...(isLandscape ? {left: Math.round(frameWidth * 0.16), width: Math.round(frameWidth * 0.68)} : {})} />
    </FullShell>
  );
};
