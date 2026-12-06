// MẪU SANG HUỲNH + KHO HIỆU ỨNG AISLOP (27/11/2026) — 10 cách đã học trong `layout-design/reference-sources/sang-huynh-claude-graphics-2026-11-07.md`
// mà trước đây "chưa có code". Dùng khi tái dựng theo đúng mẫu (layout-design/README.md mục 4a) hoặc khi lời có đúng dấu hiệu ở bảng 4c.
// Màu, nhịp đo từ video mẫu (bảng khung 0,67 giây) và từ mã gốc của tác giả (aislop.vn/effect-set/<tên>/template.txt, GSAP).
// Màu, font, nét theo bộ nhận diện chung (design-tokens.js); từ mẫu chỉ lấy bố cục, thứ tự hiện, chuyển động, nhịp.
// Mọi mốc `at` là GIÂY TUYỆT ĐỐI trong video gốc của dự án (như các cảnh khác); chữ gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó.
//   BranchOut    điểm sáng, nhiều đường toả ra, nét đậm cho đường được chọn (mẫu 05:00)
//   GatherIn       hai đầu vào hội tụ vào công cụ rồi đi xuống đầu ra (mẫu 01:36, flowchart-highlight)
//   BigNumber      số lớn có lớp chữ viền lặp + thanh (echo-number; mẫu 00:59)
//   Spotlight     làm tối màn hình, viền sáng vẽ quanh vùng, nhãn + đường chỉ (spotlight-magnifier)
//   TypedPrompt      thẻ câu lệnh gõ từng chữ trên màn hình làm tối (mẫu 02:45)
//   CardRow     hàng thẻ trên nền tối, thẻ đang nói viền cam, nhãn "làm từ" dưới thẻ (mẫu 00:10); thẻ không có ảnh thì vẽ biểu tượng (icon) hoặc chữ căn giữa ô
//   TwoCards      hai thẻ trắng cạnh nhau trên nền kem, lần lượt tiết lộ (mẫu 15:50)
//   GreetingCard     thẻ chào chữ đậm hai tầng cạnh người (mẫu 18:49)
//   PersonCards chuỗi bước, một thẻ chứa chính video người nói (mẫu bố cục 3)
//   DarkColumn   thẻ dọc tối cạnh người, hình thu nhỏ và nhãn tăng dần (mẫu 00:28)
import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, BRAND_BOT, COLORS, HEAD, relativeFrame} from '../theme';
import {THEMES} from '../library/design-tokens';
import {secondsToFrames} from '../scenes';
import {cardShadow, reveal, solid} from '../library/motion';
import {Pictogram} from '../library/icons';

// Màu đọc từ bộ nhận diện chung (design-tokens.js): COLORS là biến thể tối đang vẽ, LIGHT là biến thể giấy sáng.
const LIGHT = THEMES['sang-huynh-light'];
export const PALETTE = {
  get dark() { return COLORS.background; }, get darkSurface() { return COLORS.surface; }, get card() { return COLORS.card; }, get border() { return COLORS.line; },
  get cream() { return LIGHT.background; }, get creamSurface() { return LIGHT.surface; }, get white() { return LIGHT.card; }, get accent() { return COLORS.accent; },
  get accentLight() { return LIGHT.accent; }, get green() { return COLORS.good; }, get light() { return COLORS.text; }, get text() { return LIGHT.text; },
  get muted() { return COLORS.muted; }, get mutedLight() { return LIGHT.muted; }, get lineLight() { return LIGHT.line; },
};
const MONO = 'JetBrains Mono, Menlo, monospace';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const easeRange = (frame, start, end, easing = Easing.out(Easing.cubic), from = 0, to = 1) => interpolate(frame, [start, end], [from, to], {...clamp, easing});
const EASE_EXPO = Easing.out(Easing.exp), EASE_BACK = Easing.out(Easing.back(1.6)), EASE_IN_OUT = Easing.inOut(Easing.quad), EASE_POLY3 = Easing.out(Easing.poly(3));
const topOffset = (frameHeight) => Math.max(0.07 * frameHeight, BRAND_BOT + 0.02 * frameHeight);   // dòng chữ trên cùng nằm dưới dấu góc ● DAVID
const framesSince = (frame, at, start) => frame - relativeFrame(at ?? start, start);   // số khung đã qua kể từ mốc
// nền cảnh toàn màn hình là màu đặc (motion.js luật 10); là hàm để đọc màu của biến thể đang vẽ ở từng khung, không cố định lúc nạp tệp
const darkBackground = () => ({background: PALETTE.dark});
const creamBackground = () => ({background: PALETTE.cream});
// `*từ*` thành chữ màu nhấn (mẫu dùng cùng font, chỉ đổi màu)
const TwoTone = ({text = '', color = PALETTE.accent}) => <>{String(text).split(/(\*[^*]+\*)/).map((part, i) =>
  part.startsWith('*') ? <span key={i} style={{color}}>{part.slice(1, -1)}</span> : <span key={i}>{part}</span>)}</>;
// chữ hiện theo từng từ: rõ hẳn trong 2 khung rồi trượt lên ngắn, không mờ dần (motion.js luật 1 và 6), mốc riêng
const WordByWord = ({text, startFrame, stepFrames = 3}) => { let insideAccent = false; return <>{String(text).split(/(\s+)/).map((word, i) => {
  if (/^\s+$/.test(word)) return word;
  const progress = easeRange(startFrame - i * stepFrames / 2, 0, 8, EASE_EXPO);
  if (word.startsWith('*')) insideAccent = true;   // cụm *nhiều từ* tô màu nhấn từ đầu đến cuối cụm
  const isAccent = insideAccent;
  if (word.replace(/[.,!?;:…]+$/, '').endsWith('*')) insideAccent = false;
  return <span key={i} style={{display: 'inline-block', opacity: solid(startFrame - i * stepFrames / 2, 0), transform: `translateY(${(1 - progress) * 10}px)`, color: isAccent ? PALETTE.accent : undefined}}>{word.replace(/\*/g, '')}</span>;
})}</>; };
const sceneExit = (frame, duration) => easeRange(frame, duration - 5, duration, Easing.in(Easing.cubic), 1, 0);   // ra trong 5 khung (motion.js luật 7)
const OriginalVideo = ({start, from, style}) => <OffthreadVideo src={staticFile('source.mp4')} trimBefore={secondsToFrames(from ?? start)} muted
  style={{width: '100%', height: '100%', objectFit: 'cover', ...style}} />;
const Media = ({source, start}) => {
  if (!source) return null;
  if (source.photo) return <Img src={staticFile(`images/${source.photo}`)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: source.position || '50% 50%'}} />;
  if (source.video) return <OriginalVideo start={start} from={source.from} style={{objectPosition: source.position || '50% 50%'}} />;
  return null;
};

// ───────────────── 1. Toả nhánh (mẫu 05:00–05:10) ─────────────────
// {eyebrow, title, titleAt, root, branches:[{text, at}], chosen:{text, at}, verdict:{text, at}, difference:{text, at}}
export const BranchOut = ({start, eyebrow, title, titleAt, root, branches = [], chosen, verdict, difference}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const rootX = 0.17 * frameWidth, rootY = 0.56 * frameHeight, branchX = 0.62 * frameWidth;
  const count = branches.length;
  const branchY = (i) => frameHeight * (0.27 + (0.55 * i) / Math.max(1, count - 1));
  const curvePath = (startX, startY, endX, endY) => `M${startX},${startY} C${startX + 0.22 * frameWidth},${startY} ${endX - 0.22 * frameWidth},${endY} ${endX},${endY}`;
  const drawProgress = (at, duration = 20) => easeRange(framesSince(frame, at, start), 0, duration, EASE_IN_OUT);
  const dimProgress = chosen ? easeRange(framesSince(frame, chosen.at, start), 0, 10) : 0;
  const unit = frameHeight * 0.026;
  const markerX = 0.7 * frameWidth, chosenY = 0.88 * frameHeight, verdictY = 0.17 * frameHeight;
  return (
    <AbsoluteFill style={{...darkBackground(), opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      {eyebrow && <div style={{position: 'absolute', left: 0.05 * frameWidth, top: topOffset(frameHeight), fontFamily: BODY, fontWeight: 800, fontSize: frameHeight * 0.022,
        letterSpacing: 2, color: PALETTE.accent, textTransform: 'uppercase'}}><WordByWord text={eyebrow} startFrame={frame} /></div>}
      {title && <div style={{position: 'absolute', left: 0.05 * frameWidth, top: topOffset(frameHeight) + 0.035 * frameHeight, fontFamily: HEAD, fontWeight: 800, fontSize: frameHeight * 0.07,
        color: PALETTE.light, textTransform: 'uppercase', lineHeight: 1}}><WordByWord text={title} startFrame={framesSince(frame, titleAt, start)} stepFrames={5} /></div>}
      <svg width={frameWidth} height={frameHeight} style={{position: 'absolute', inset: 0}}>
        {branches.map((branch, i) => <path key={i} d={curvePath(rootX, rootY, branchX, branchY(i))} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - drawProgress(branch.at)}
          fill="none" stroke="rgba(255,255,255,0.32)" strokeWidth={2} opacity={1 - 0.7 * dimProgress} />)}
        {chosen && <path d={curvePath(rootX, rootY, markerX, chosenY)} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - drawProgress(chosen.at, 32)} fill="none" stroke={PALETTE.accent} strokeWidth={4} />}
        {verdict && <path d={curvePath(rootX, rootY, markerX, verdictY)} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - drawProgress(verdict.at, 32)} fill="none" stroke={PALETTE.light} strokeWidth={4} />}
        {difference && <line x1={markerX} y1={verdictY + 0.04 * frameHeight} x2={markerX} y2={chosenY - 0.04 * frameHeight} stroke={PALETTE.accent} strokeWidth={2} strokeDasharray="8 8"
          opacity={drawProgress(difference.at, 14)} />}
      </svg>
      <div style={{position: 'absolute', left: rootX - unit * 0.9, top: rootY - unit * 0.9, width: unit * 1.8, height: unit * 1.8, borderRadius: '50%',
        background: PALETTE.accent, transform: `scale(${easeRange(frame, 2, 14, EASE_BACK)})`}} />
      {root && <div style={{position: 'absolute', left: rootX - 0.1 * frameWidth, width: 0.2 * frameWidth, top: rootY + unit * 1.4, textAlign: 'center', fontFamily: BODY,
        fontWeight: 700, fontSize: unit * 1.1, color: PALETTE.accent, opacity: easeRange(frame, 6, 16)}}>{root}</div>}
      {branches.map((branch, i) => <div key={i} style={{position: 'absolute', left: branchX + unit, top: branchY(i) - unit * 0.8, fontFamily: MONO, fontSize: unit * 1.05,
        color: PALETTE.muted, opacity: easeRange(framesSince(frame, branch.at, start), 14, 22) * (1 - 0.7 * dimProgress), whiteSpace: 'nowrap'}}>{branch.text}</div>)}
      {[[chosen, chosenY, PALETTE.accent, '✕'], [verdict, verdictY, PALETTE.green, '✓']].map(([option, y, color, symbol], i) => option && (
        <div key={i} style={{position: 'absolute', left: markerX - unit * 0.9, top: y - unit * 0.9, display: 'flex', alignItems: 'center', gap: unit * 0.6,
          opacity: easeRange(framesSince(frame, option.at, start), 26, 34), transform: `scale(${easeRange(framesSince(frame, option.at, start), 26, 38, EASE_BACK, 0.6, 1)})`, transformOrigin: 'left center'}}>
          <div style={{width: unit * 1.8, height: unit * 1.8, borderRadius: '50%', background: color, color: '#fff', display: 'flex', alignItems: 'center',
            justifyContent: 'center', fontSize: unit * 1.1, fontWeight: 800}}>{symbol}</div>
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: unit * 1.25, color: PALETTE.light, whiteSpace: 'nowrap'}}>{option.text}</div></div>))}
      {difference && <div style={{position: 'absolute', left: markerX + unit * 1.4, top: (verdictY + chosenY) / 2 - frameHeight * 0.035, fontFamily: HEAD, fontWeight: 800,
        fontSize: frameHeight * 0.06, color: PALETTE.accent, textTransform: 'uppercase', opacity: easeRange(framesSince(frame, difference.at, start), 8, 16), whiteSpace: 'nowrap'}}>{difference.text}</div>}
    </AbsoluteFill>
  );
};

// ───────────────── 2. Hội tụ (mẫu 01:36–01:41 · flowchart-highlight) ─────────────────
// {eyebrow, inputs:[{text, at}], middle:{text, at}, label:{text, at}, output:{text, at, checkAt}, sideNote:{text, subtext, at}}
export const GatherIn = ({start, eyebrow, inputs = [], middle, label, output, sideNote}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const unit = frameHeight * 0.034, centerX = 0.5 * frameWidth, inputY = 0.22 * frameHeight, middleY = 0.47 * frameHeight, outputY = 0.76 * frameHeight;
  const inputX = (i) => centerX + (i - (inputs.length - 1) / 2) * (inputs.length > 2 ? 0.26 : 0.36) * frameWidth;
  const chip = (text, x, y, progress, extra = {}) => (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) translateY(${(1 - progress) * 14}px) scale(${0.94 + 0.06 * progress})`, opacity: progress,
      background: PALETTE.card, border: `1.5px solid ${PALETTE.border}`, borderRadius: unit * 0.5, padding: `${unit * 0.55}px ${unit * 0.9}px`, fontFamily: BODY,
      fontWeight: 700, fontSize: unit * 1.15, color: PALETTE.light, whiteSpace: 'nowrap', boxShadow: '0 12px 30px rgba(0,0,0,0.45)', ...extra}}>{text}</div>);
  const middleProgress = middle ? easeRange(framesSince(frame, middle.at, start), 0, 16, EASE_EXPO) : 0;
  const labelProgress = label ? easeRange(framesSince(frame, label.at, start), 0, 14, EASE_IN_OUT) : 0;
  const outputProgress = output ? easeRange(framesSince(frame, output.at, start), 0, 14, EASE_BACK) : 0;
  const checkProgress = output?.checkAt != null ? easeRange(framesSince(frame, output.checkAt, start), 0, 10, EASE_BACK) : 0;
  return (
    <AbsoluteFill style={{...darkBackground(), opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      {eyebrow && <div style={{position: 'absolute', left: 0.05 * frameWidth, top: topOffset(frameHeight), fontFamily: BODY, fontWeight: 800, fontSize: frameHeight * 0.022,
        letterSpacing: 2, color: PALETTE.accent, textTransform: 'uppercase'}}>{eyebrow}</div>}
      <svg width={frameWidth} height={frameHeight} style={{position: 'absolute', inset: 0}}>
        {middle && inputs.map((input, i) => <path key={i} d={`M${inputX(i)},${inputY + unit} C${inputX(i)},${(inputY + middleY) / 2} ${centerX},${(inputY + middleY) / 2 - 10} ${centerX},${middleY - unit}`}
          pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - easeRange(framesSince(frame, middle.at, start), -10 + i * 2, 8 + i * 2, EASE_IN_OUT)}
          fill="none" stroke="rgba(255,255,255,0.35)" strokeWidth={2} />)}
        {label && <line x1={centerX} y1={middleY + unit * 1.2} x2={centerX} y2={middleY + unit * 1.2 + (outputY - middleY - unit * 2.6) * labelProgress} stroke={PALETTE.accent} strokeWidth={3} />}
      </svg>
      {inputs.map((input, i) => chip(input.text, inputX(i), inputY, easeRange(framesSince(frame, input.at, start), 0, 14, EASE_EXPO)))}
      {middle && chip(middle.text, centerX, middleY, middleProgress)}
      {label && <div style={{position: 'absolute', left: centerX + unit * 0.8, top: (middleY + outputY) / 2 - unit * 0.7, fontFamily: BODY, fontWeight: 700,
        fontSize: unit * 1.05, color: PALETTE.accent, opacity: easeRange(framesSince(frame, label.at, start), 8, 16)}}>{label.text}</div>}
      {output && <div style={{position: 'absolute', left: centerX, top: outputY, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * outputProgress})`, opacity: Math.min(1, outputProgress * 1.4),
        background: PALETTE.white, borderRadius: unit * 0.5, padding: `${unit * 0.7}px ${unit * 1.3}px`, display: 'flex', alignItems: 'center', gap: unit * 0.6,
        fontFamily: HEAD, fontWeight: 800, fontSize: unit * 1.9, color: PALETTE.text, boxShadow: '0 16px 40px rgba(0,0,0,0.5)', whiteSpace: 'nowrap'}}>
        {output.text}{output.checkAt != null && <span style={{display: 'inline-flex', width: unit * 1.5, height: unit * 1.5, borderRadius: '50%', background: PALETTE.green,
          color: '#fff', fontSize: unit, alignItems: 'center', justifyContent: 'center', transform: `scale(${checkProgress})`}}>✓</span>}</div>}
      {sideNote && (() => { const progress = easeRange(framesSince(frame, sideNote.at, start), 0, 12); return (
        <div style={{position: 'absolute', left: 0.73 * frameWidth, top: outputY, transform: 'translateY(-50%)', opacity: 0.55 * progress, background: PALETTE.card,
          border: `1.5px solid ${PALETTE.border}`, borderRadius: unit * 0.5, padding: `${unit * 0.45}px ${unit * 0.8}px`, fontFamily: BODY}}>
          <div style={{fontWeight: 700, fontSize: unit, color: PALETTE.light, textDecoration: 'line-through'}}>{sideNote.text}</div>
          {sideNote.subtext && <div style={{fontSize: unit * 0.75, color: PALETTE.muted}}>{sideNote.subtext}</div>}</div>); })()}
    </AbsoluteFill>
  );
};

// ───────────────── 3. Số vang (echo-number, mã tác giả 3,8 giây) + thanh (mẫu 00:59) ─────────────────
// {label, number, at, subtext, bar: {fromValue: 0–1, toValue: 0–1, at, duration giây}, person: {position}} — nửa phải là chính video người nói
export const BigNumber = ({start, label, number, at, subtext, bar, person = {}}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight, fps} = useVideoConfig();
  const scale = frameWidth / 1920, secondsToFrame = (x) => secondsToFrames(x);   // mốc tác giả tính bằng giây
  const localFrame = framesSince(frame, at, start);
  const cardBox = {x: 75 * scale, y: 243 * scale * (frameHeight / frameWidth) / (1080 / 1920), width: 1062 * scale, height: 592 * scale};
  const cardProgress = easeRange(localFrame, secondsToFrame(0.05), secondsToFrame(0.85), EASE_EXPO), mainProgress = easeRange(localFrame, secondsToFrame(0.3), secondsToFrame(0.9), EASE_BACK), labelProgress = easeRange(localFrame, secondsToFrame(0.6), secondsToFrame(1.1), EASE_EXPO);
  const echoes = [[0.69, -336, 0.13], [0.57, -224, 0.2], [0.45, -112, 0.27], [0.45, 112, 0.27], [0.57, 224, 0.2], [0.69, 336, 0.13]];
  const drift = interpolate(frame, [0, duration], [0, -46 * scale], clamp);
  const barProgress = bar ? easeRange(framesSince(frame, bar.at, start), 0, (bar.duration ?? 1.2) * fps, EASE_IN_OUT) : 0;
  const barFill = bar ? (bar.fromValue ?? 0) + ((bar.toValue ?? 1) - (bar.fromValue ?? 0)) * barProgress : 0;
  const echoLineStyle = {position: 'absolute', left: 0, right: 0, top: '50%', marginTop: -58 * scale, height: 130 * scale, lineHeight: `${130 * scale}px`,
    textAlign: 'center', fontFamily: HEAD, fontWeight: 900, fontSize: 112 * scale, letterSpacing: '-0.02em', whiteSpace: 'nowrap'};
  return (
    <AbsoluteFill style={{background: PALETTE.cream, opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      <div style={{position: 'absolute', left: 1220 * scale, top: 0, right: 0, bottom: 0, overflow: 'hidden', background: PALETTE.dark}}>
        <OriginalVideo start={start} style={{objectPosition: person.position || '50% 50%'}} /></div>
      <div style={{position: 'absolute', left: cardBox.x, top: (frameHeight - cardBox.height) / 2, width: cardBox.width, height: cardBox.height, borderRadius: 22 * scale, overflow: 'hidden',
        background: PALETTE.white,
        boxShadow: '0 18px 44px rgba(20,30,60,.18)',
        transform: `translateY(${(1 - cardProgress) * 40 * scale}px) scale(${0.96 + 0.04 * cardProgress})`, opacity: Math.min(1, cardProgress * 2)}}>
        {label && <div style={{position: 'absolute', left: 40 * scale, top: 34 * scale, zIndex: 2, fontFamily: BODY, fontSize: 28 * scale, fontWeight: 800, color: PALETTE.mutedLight,
          padding: `${8 * scale}px ${20 * scale}px`, borderRadius: 999, background: 'rgba(255,255,255,.92)', boxShadow: '0 6px 18px rgba(30,40,80,.12)',
          opacity: labelProgress, transform: `translateX(${(1 - labelProgress) * -16 * scale}px)`}}>{label}</div>}
        <div style={{position: 'absolute', inset: 0, transform: `translateY(${drift}px)`,
          WebkitMaskImage: 'linear-gradient(transparent 0%, #000 22%, #000 78%, transparent 100%)'}}>
          {echoes.map(([delay, offsetY, alpha], i) => { const progress = easeRange(localFrame, secondsToFrame(delay), secondsToFrame(delay + 0.9), EASE_EXPO); return (
            <div key={i} style={{...echoLineStyle, color: 'transparent', WebkitTextStroke: `2px rgba(61,107,255,${alpha})`, opacity: progress,
              transform: `translateY(${offsetY * scale * progress}px)`}}>{number}</div>); })}
          <div style={{...echoLineStyle, background: `linear-gradient(${PALETTE.accentLight}, ${PALETTE.accentLight})`, WebkitBackgroundClip: 'text', color: 'transparent',
            opacity: mainProgress, transform: `scale(${0.8 + 0.2 * mainProgress})`}}>{number}</div>
        </div>
        {subtext && <div style={{position: 'absolute', left: 0, right: 0, bottom: bar ? 96 * scale : 48 * scale, textAlign: 'center', fontFamily: BODY, fontWeight: 700,
          fontSize: 30 * scale, color: PALETTE.mutedLight, opacity: easeRange(localFrame, secondsToFrame(0.9), secondsToFrame(1.4))}}>{subtext}</div>}
        {bar && <div style={{position: 'absolute', left: 60 * scale, right: 60 * scale, bottom: 52 * scale, height: 14 * scale, borderRadius: 99, background: PALETTE.lineLight}}>
          <div style={{width: `${barFill * 100}%`, height: '100%', borderRadius: 99, background: PALETTE.accentLight}} /></div>}
      </div>
    </AbsoluteFill>
  );
};

// ───────────────── 4. Soi sáng (spotlight-magnifier, mã tác giả 10 giây) ─────────────────
// {regions:[{x, y, w, h (phần trăm của khung chụp), at, label, labelX, labelY (vị trí nhãn, phần trăm)}], zoom: 1.3}
export const Spotlight = ({start, regions = [], zoom = 1.3}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const scale = frameWidth / 1920, secondsToFrame = (x) => secondsToFrames(x);
  const shot = {x: 100 * scale, y: 110 * scale * (frameHeight / frameWidth) / (1080 / 1920), width: 1720 * scale, height: 860 * scale};
  const shotProgress = easeRange(frame, secondsToFrame(0.1), secondsToFrame(1.0), EASE_EXPO);
  // vùng đang bật: theo mốc tác giả (bật tại mốc, đóng sau mốc 3,75 giây)
  const regionFrames = regions.map((region) => framesSince(frame, region.at, start));
  const activeIndex = regionFrames.findIndex((x) => x >= 0 && x < secondsToFrame(3.9));
  const region = regions[activeIndex], regionFrame = activeIndex >= 0 ? regionFrames[activeIndex] : -1;
  const dimProgress = region ? Math.min(easeRange(regionFrame, 0, secondsToFrame(0.6), EASE_IN_OUT), easeRange(regionFrame, secondsToFrame(3.4), secondsToFrame(4.0), EASE_IN_OUT, 1, 0)) : 0;
  const ringProgress = region ? Math.min(easeRange(regionFrame, secondsToFrame(0.05), secondsToFrame(0.5), EASE_IN_OUT), easeRange(regionFrame, secondsToFrame(3.35), secondsToFrame(3.75), EASE_IN_OUT, 1, 0)) : 0;
  const zoomProgress = region ? Math.min(easeRange(regionFrame, secondsToFrame(0.3), secondsToFrame(0.8), EASE_POLY3), easeRange(regionFrame, secondsToFrame(3.3), secondsToFrame(3.75), EASE_IN_OUT, 1, 0)) : 0;
  const labelRevealProgress = region ? Math.min(easeRange(regionFrame, secondsToFrame(0.05), secondsToFrame(0.35), EASE_POLY3), easeRange(regionFrame, secondsToFrame(3.5), secondsToFrame(3.75), Easing.in(Easing.quad), 1, 0)) : 0;
  const pointerProgress = region ? Math.min(easeRange(regionFrame, secondsToFrame(0.55), secondsToFrame(1.05)), easeRange(regionFrame, secondsToFrame(2.95), secondsToFrame(3.25), EASE_IN_OUT, 1, 0)) : 0;
  const dotProgress = region ? Math.min(easeRange(regionFrame, secondsToFrame(1.0), secondsToFrame(1.3), Easing.out(Easing.back(2.4))), easeRange(regionFrame, secondsToFrame(2.9), secondsToFrame(3.1), Easing.in(Easing.quad), 1, 0)) : 0;
  const regionBox = region && {x: region.x / 100 * shot.width, y: region.y / 100 * shot.height, width: region.width / 100 * shot.width, height: region.height / 100 * shot.height};
  const zoomScale = 1 + (zoom - 1) * zoomProgress;
  const zoomTransform = regionBox ? `translate(${regionBox.x + regionBox.width / 2}px,${regionBox.y + regionBox.height / 2}px) scale(${zoomScale}) translate(${-(regionBox.x + regionBox.width / 2)}px,${-(regionBox.y + regionBox.height / 2)}px)` : undefined;
  const labelPosition = region && {x: (region.labelX ?? 7) / 100 * shot.width, y: (region.labelY ?? 30) / 100 * shot.height};
  const labelCharacters = region ? [...String(region.label || '')] : [];
  return (
    <AbsoluteFill style={{background: PALETTE.dark, opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      <div style={{position: 'absolute', left: shot.x, top: (frameHeight - shot.height) / 2, width: shot.width, height: shot.height,
        transform: `translateY(${(1 - shotProgress) * 26 * scale}px) scale(${0.965 + 0.035 * shotProgress})`, opacity: 0.6 + 0.4 * shotProgress}}>
        <div style={{position: 'absolute', inset: 0, borderRadius: 16 * scale, overflow: 'hidden', background: PALETTE.white, boxShadow: '0 30px 80px rgba(0,0,0,.55)'}}>
          <div style={{position: 'absolute', inset: 0, filter: dimProgress > 0 ? `saturate(${1 - 0.85 * dimProgress}) brightness(${1 - 0.5 * dimProgress})` : undefined}}>
            <OriginalVideo start={start} /></div>
        </div>
        {regionBox && <div style={{position: 'absolute', inset: 0, transform: zoomTransform, opacity: ringProgress > 0 ? 1 : 0,
          clipPath: `inset(${regionBox.y}px ${shot.width - regionBox.x - regionBox.width}px ${shot.height - regionBox.y - regionBox.height}px ${regionBox.x}px round ${10 * scale}px)`}}>
          <div style={{position: 'absolute', inset: 0, borderRadius: 16 * scale, overflow: 'hidden'}}><OriginalVideo start={start} /></div></div>}
        {regionBox && <svg width={shot.width} height={shot.height} style={{position: 'absolute', inset: 0, overflow: 'visible', transform: zoomTransform}}>
          <rect x={regionBox.x} y={regionBox.y} width={regionBox.width} height={regionBox.height} rx={12 * scale} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - ringProgress}
            fill="none" stroke={PALETTE.accent} strokeWidth={5 / zoomScale} strokeLinecap="round" /></svg>}
        {regionBox && <svg width={shot.width} height={shot.height} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
          <path d={`M${labelPosition.x + 40 * scale},${labelPosition.y + 110 * scale} L${regionBox.x + regionBox.width / 2 - regionBox.width / 2 * zoomScale},${regionBox.y + regionBox.height / 2}`} pathLength={1} strokeDasharray="1 1"
            strokeDashoffset={1 - pointerProgress} stroke={PALETTE.text} strokeWidth={3} strokeLinecap="round" fill="none" />
          <circle cx={regionBox.x + regionBox.width / 2 - regionBox.width / 2 * zoomScale} cy={regionBox.y + regionBox.height / 2} r={15 * scale * dotProgress} fill={PALETTE.text} stroke="#fff" strokeWidth={3} opacity={dotProgress} /></svg>}
        {region && <div style={{position: 'absolute', left: labelPosition.x, top: labelPosition.y, background: PALETTE.white, color: PALETTE.text, fontFamily: BODY, fontWeight: 600, fontSize: 42 * scale,
          letterSpacing: '-.005em', lineHeight: 1, padding: `${34 * scale}px ${40 * scale}px`, borderRadius: 16 * scale, boxShadow: '0 14px 40px rgba(0,0,0,.35)',
          transform: `scaleY(${0.05 + 0.95 * labelRevealProgress})`, transformOrigin: 'left top', opacity: labelRevealProgress, maxWidth: shot.width * 0.5}}>
          {labelCharacters.map((character, i) => { const progress = easeRange(regionFrame - secondsToFrame(0.3) - (i * secondsToFrame(0.55)) / labelCharacters.length, 0, secondsToFrame(0.25)); return (
            <span key={i} style={{opacity: progress > 0 ? 1 : 0, display: 'inline-block', whiteSpace: 'pre',
              transform: `translateX(${(1 - progress) * -6}px)`}}>{character}</span>); })}</div>}
      </div>
    </AbsoluteFill>
  );
};

// ───────────────── 5. Gõ lệnh (mẫu 02:45–02:54) ─────────────────
// {label: 'Prompt', text, at, typingSpeed (chữ mỗi giây), annotation: {text, subtext}, topRight}
export const TypedPrompt = ({start, label = 'PROMPT', text = '', at, typingSpeed = 14, annotation, topRight}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight, fps} = useVideoConfig();
  const unit = frameHeight * 0.022, localFrame = framesSince(frame, at, start), cardProgress = easeRange(localFrame, -6, 8, EASE_EXPO);
  const typedCount = Math.max(0, Math.floor((localFrame / fps) * typingSpeed)), reveal = [...text].slice(0, typedCount).join('');
  return (
    <AbsoluteFill style={{background: PALETTE.dark, opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      <div style={{position: 'absolute', left: 0.03 * frameWidth, top: 0.025 * frameHeight, width: 0.94 * frameWidth, height: 0.86 * frameHeight, borderRadius: unit * 0.6, overflow: 'hidden'}}>
        <div style={{position: 'absolute', inset: 0, filter: `brightness(${1 - 0.6 * cardProgress})`}}><OriginalVideo start={start} /></div>
        <div style={{position: 'absolute', left: '12%', right: '12%', top: '22%', minHeight: '26%', background: PALETTE.card, borderRadius: unit * 0.8,
          border: `1.5px solid ${PALETTE.border}`, padding: unit * 1.6, boxSizing: 'border-box', boxShadow: '0 24px 70px rgba(0,0,0,.6)', opacity: cardProgress,
          transform: `translateY(${(1 - cardProgress) * 20}px) scale(${0.97 + 0.03 * cardProgress})`}}>
          <div style={{display: 'flex', alignItems: 'center', gap: unit * 0.5, fontFamily: MONO, fontSize: unit * 0.8, color: PALETTE.muted, letterSpacing: 2}}>
            <span style={{width: unit * 0.8, height: unit * 0.8, borderRadius: 4, background: PALETTE.accent}} />{label.toUpperCase()}</div>
          <div style={{marginTop: unit * 1.1, fontFamily: BODY, fontWeight: 700, fontSize: unit * 1.7, color: PALETTE.light, lineHeight: 1.35}}>
            {reveal}<span style={{opacity: typedCount < text.length && Math.floor(frame / 8) % 2 === 0 ? 1 : 0, color: PALETTE.accent}}>▍</span></div>
        </div>
        {topRight && <div style={{position: 'absolute', right: unit, top: unit, background: PALETTE.darkSurface, color: PALETTE.light, fontFamily: BODY, fontWeight: 600,
          fontSize: unit * 0.8, padding: `${unit * 0.35}px ${unit * 0.7}px`, borderRadius: 99, opacity: easeRange(localFrame, 20, 30)}}>{topRight}</div>}
      </div>
      {annotation && <div style={{position: 'absolute', left: 0.03 * frameWidth, top: 0.905 * frameHeight, display: 'flex', alignItems: 'center', gap: unit * 0.6,
        fontFamily: BODY, fontSize: unit, opacity: easeRange(frame, 4, 14)}}>
        <span style={{width: unit * 1.1, height: unit * 1.1, borderRadius: '50%', background: PALETTE.accent}} />
        <b style={{color: PALETTE.light}}>{annotation.text}</b><span style={{color: PALETTE.muted}}>{annotation.subtext}</span></div>}
    </AbsoluteFill>
  );
};

// ───────────────── 6. Hàng thẻ (mẫu 00:10–00:18) ─────────────────
// {eyebrow, eyebrowAt, cards:[{image: {photo}|{video, from}|null, icon (tên trong library/icons.jsx, vẽ khi thẻ không có ảnh), text, at, litFrom, label, labelPrefix ('làm từ' như mẫu, chỉ khi lời có), labelAt}], headline: {text, at}}
// Chuyển động theo motion.js: thẻ giữ sẵn chỗ, hiện đặc trước từ khoá 2 khung rồi trượt lên ngắn; biểu tượng vẽ nét ngay sau; thẻ đang nói có viền cam và số thứ tự,
// thẻ đã nói lùi xuống độ đậm 50 % trong 4 khung; nền thẻ đặc, bo góc 3 % cạnh ngắn, bóng mềm lệch xuống, không phát sáng.
export const CardRow = ({start, eyebrow, eyebrowAt, cards = [], headline}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const shortSide = Math.min(frameWidth, frameHeight), radius = shortSide * 0.03;
  const hasIcons = cards.some((card) => !card.image && card.icon);
  const count = cards.length, gap = 0.02 * frameWidth, boxWidth = Math.min(0.26 * frameWidth, (0.9 * frameWidth - gap * (count - 1)) / count), boxHeight = boxWidth * (hasIcons ? 0.92 : 0.56);
  const rowLeft = (frameWidth - (count * boxWidth + (count - 1) * gap)) / 2, unit = frameHeight * 0.03;
  const y = headline ? Math.max(0.36 * frameHeight, (frameHeight - boxHeight) / 2 + 0.06 * frameHeight) : (frameHeight - boxHeight) / 2;
  const litIndex = cards.reduce((found, card, i) => (card.litFrom != null && framesSince(frame, card.litFrom, start) >= 0 ? i : found), -1);
  return (
    <AbsoluteFill style={{...darkBackground(), opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      {eyebrow && <div style={{position: 'absolute', left: 0, right: 0, top: y - (headline ? 0.21 : 0.12) * frameHeight, textAlign: 'center', fontFamily: BODY, fontWeight: 600,
        fontSize: unit * 1.05, color: PALETTE.muted}}><WordByWord text={eyebrow} startFrame={framesSince(frame, eyebrowAt, start)} /></div>}
      {cards.map((card, i) => {
        const startFrame = framesSince(frame, card.at, start) + 2;   // vào trước từ khoá 2 khung
        const isLit = litIndex < 0 || litIndex === i, wasLit = litIndex > i;
        const dim = wasLit ? 1 - 0.5 * easeRange(framesSince(frame, cards[litIndex].litFrom, start), 0, 4) : 1;
        const labelProgress = card.label ? easeRange(framesSince(frame, card.labelAt ?? card.at, start), 0, 8, EASE_EXPO) : 0;
        const showIcon = !card.image && card.icon, iconSide = boxWidth * 0.62;
        return (
          <React.Fragment key={i}>
            <div style={{position: 'absolute', left: rowLeft + i * (boxWidth + gap), top: y, width: boxWidth, height: boxHeight, borderRadius: radius, overflow: 'hidden',
              background: PALETTE.card, border: `3px solid ${isLit && litIndex >= 0 ? PALETTE.accent : 'transparent'}`, boxSizing: 'border-box', boxShadow: cardShadow(shortSide),
              ...reveal(startFrame, 0, {distance: shortSide * 0.03, direction: 'up'}), opacity: solid(startFrame, 0) * dim}}>
              <Media source={card.image} start={start} />
              {showIcon && <div style={{position: 'absolute', left: (boxWidth - iconSide) / 2 - 3, top: boxHeight * 0.08}}>
                <Pictogram name={card.icon} width={iconSide} height={iconSide} at={relativeFrame(card.at, start)} /></div>}
              <div style={{position: 'absolute', left: unit * 0.7, top: unit * 0.6, width: unit * 1.5, height: unit * 1.5, borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center',
                background: isLit && litIndex >= 0 ? PALETTE.accent : PALETTE.border, color: isLit && litIndex >= 0 ? PALETTE.dark : PALETTE.light, fontFamily: HEAD, fontWeight: 800, fontSize: unit * 0.9,
                ...reveal(startFrame, 2, {kind: 'pop'})}}>{i + 1}</div>
              {card.text && <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, top: showIcon ? boxHeight * 0.72 : 0, display: 'flex', alignItems: showIcon ? 'flex-start' : card.image ? 'flex-end' : 'center',
                justifyContent: 'center', padding: `0 ${unit}px ${card.image ? unit : 0}px`, background: card.image ? 'rgba(0,0,0,.62)' : undefined, ...(card.image ? {top: 'auto', paddingTop: unit * 0.6} : {}),
                textAlign: 'center', fontFamily: HEAD, fontWeight: 800, fontSize: unit * 1.6, color: PALETTE.light, textTransform: 'uppercase', lineHeight: 1.05}}>{card.text}</div>}
            </div>
            {card.label && <div style={{position: 'absolute', left: rowLeft + i * (boxWidth + gap) + boxWidth / 2, top: y + boxHeight + unit * 1.1, transform: `translateX(-50%) translateY(${(1 - labelProgress) * 10}px)`,
              opacity: solid(framesSince(frame, card.labelAt ?? card.at, start), 0) * dim, background: PALETTE.darkSurface, border: `1.5px solid ${PALETTE.border}`, borderRadius: 99, padding: `${unit * 0.35}px ${unit * 0.9}px`,
              whiteSpace: 'nowrap', fontFamily: BODY}}>
              {card.labelPrefix && <span style={{fontSize: unit * 0.62, color: PALETTE.accent, fontWeight: 800, letterSpacing: 1.5, marginRight: unit * 0.5, textTransform: 'uppercase'}}>{card.labelPrefix}</span>}
              <span style={{fontSize: unit * 0.95, color: PALETTE.light, fontWeight: 700}}>{card.label}</span></div>}
          </React.Fragment>);
      })}
      {headline && <div style={{position: 'absolute', left: 0, right: 0, top: y - 0.15 * frameHeight, textAlign: 'center', fontFamily: HEAD, fontWeight: 800,
        fontSize: frameHeight * 0.075, color: PALETTE.light, textTransform: 'uppercase'}}><WordByWord text={headline.text} startFrame={framesSince(frame, headline.at, start)} stepFrames={5} /></div>}
    </AbsoluteFill>
  );
};

// ───────────────── 7. Hai thẻ (mẫu 15:50–15:56) ─────────────────
// {heading: {text, at}, cards:[{image, tag, headline, number, numberSuffix, subtext, at}]}
export const TwoCards = ({start, heading, cards = []}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const unit = frameHeight * 0.03, boxWidth = 0.4 * frameWidth, boxHeight = 0.34 * frameHeight, gap = 0.03 * frameWidth, rowLeft = (frameWidth - (cards.length * boxWidth + (cards.length - 1) * gap)) / 2;
  const headingProgress = heading ? easeRange(framesSince(frame, cards[0]?.at, start), -4, 14, EASE_IN_OUT) : 1;   // tiêu đề từ giữa khung đi lên khi thẻ đầu vào
  return (
    <AbsoluteFill style={{...creamBackground(), opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      {heading && <div style={{position: 'absolute', left: 0, right: 0, top: interpolate(headingProgress, [0, 1], [0.44 * frameHeight, 0.2 * frameHeight]), textAlign: 'center',
        fontFamily: BODY, fontWeight: 800, fontSize: interpolate(headingProgress, [0, 1], [unit * 2, unit * 1.35]), color: PALETTE.text}}>
        <span style={{display: 'inline-block', width: '0.8em', height: '0.8em', border: `0.09em solid ${PALETTE.text}`, borderRadius: '50%', marginRight: '0.4em',
          verticalAlign: '-0.08em'}} /><WordByWord text={heading.text} startFrame={framesSince(frame, heading.at, start)} stepFrames={6} /></div>}
      {cards.map((card, i) => { const progress = easeRange(framesSince(frame, card.at, start), 0, 16, EASE_EXPO); return (
        <div key={i} style={{position: 'absolute', left: rowLeft + i * (boxWidth + gap), top: 0.36 * frameHeight, width: boxWidth, height: boxHeight, background: PALETTE.white, borderRadius: unit * 0.5,
          boxShadow: '0 18px 44px rgba(30,30,40,.16)', display: 'flex', gap: unit, padding: unit, boxSizing: 'border-box', opacity: progress,
          transform: `translateY(${(1 - progress) * 30}px)`}}>
          {card.image && <div style={{flex: 'none', width: boxHeight * 0.62, height: '100%', borderRadius: unit * 0.4, overflow: 'hidden'}}><Media source={card.image} start={start} /></div>}
          <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', minWidth: 0}}>
            {card.tag && <div style={{fontFamily: BODY, fontWeight: 800, fontSize: unit * 0.62, color: PALETTE.accent, letterSpacing: 1.5, textTransform: 'uppercase'}}>{card.tag}</div>}
            <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 2.1, color: PALETTE.text, textTransform: 'uppercase', lineHeight: 1.05, marginTop: unit * 0.3}}>
              <TwoTone text={card.headline} /></div>
            {card.number && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 1.3, color: PALETTE.text, marginTop: unit * 0.2}}>
              <span style={{color: PALETTE.accent}}>{card.number}</span> {card.numberSuffix}</div>}
            {card.subtext && <div style={{fontFamily: BODY, fontSize: unit * 0.75, color: PALETTE.muted, marginTop: unit * 0.3}}>{card.subtext}</div>}
          </div></div>); })}
    </AbsoluteFill>
  );
};

// ───────────────── 8. Thẻ chào hai tầng (mẫu 18:49–18:55) — lớp phủ, người vẫn chạy ─────────────────
// {eyebrow, chips:[{text, at}], top:{text, at}, middle:{text, at}, bottom:{text, at}, onRight}
export const GreetingCard = ({start, eyebrow, chips = [], top, middle, bottom, onRight = true}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const unit = frameHeight * 0.022, x = onRight ? 0.66 * frameWidth : 0.04 * frameWidth, boxWidth = 0.3 * frameWidth;
  // thẻ nào cũng vào cùng nội dung đầu tiên của nó, phần chưa nói chưa chiếm chỗ (David góp ý 01/12/2026: "nếu chưa cần đến thì đừng hiển thị trước")
  const firstChipFrame = chips.length ? framesSince(frame, chips[0].at, start) : -1;
  const eyebrowProgress = eyebrow ? easeRange(frame, 0, 12, EASE_EXPO) : easeRange(firstChipFrame, 0, 12, EASE_EXPO), chipRowProgress = chips.length ? easeRange(firstChipFrame, 0, 10, EASE_EXPO) : 0, topProgress = top ? easeRange(framesSince(frame, top.at, start), -4, 10, EASE_EXPO) : 0, exit = sceneExit(frame, duration);
  const cardBox = {position: 'absolute', left: x, width: boxWidth, background: PALETTE.creamSurface, borderRadius: unit * 0.6, boxShadow: '0 18px 50px rgba(0,0,0,.35)',
    padding: unit * 0.9, boxSizing: 'border-box'};
  return (
    <AbsoluteFill style={{opacity: exit}}>
      {(eyebrow || chips.length > 0) && <div style={{...cardBox, top: topOffset(frameHeight), opacity: eyebrowProgress, transform: `translateY(${(1 - eyebrowProgress) * 16}px)`}}>
        {eyebrow && <div style={{fontFamily: BODY, fontWeight: 800, fontSize: unit * 0.7, color: PALETTE.accent, letterSpacing: 1.5, textTransform: 'uppercase'}}>{eyebrow}</div>}
        {chipRowProgress > 0 && <div style={{display: 'flex', gap: unit * 0.5, marginTop: unit * 0.6 * chipRowProgress, maxHeight: chipRowProgress * unit * 2.2, overflow: chipRowProgress < 1 ? 'hidden' : undefined}}>{chips.map((chip, i) => { const progress = easeRange(framesSince(frame, chip.at, start), 0, 10, EASE_BACK); return (
          <div key={i} style={{background: PALETTE.accent, color: PALETTE.white, fontFamily: BODY, fontWeight: 700, fontSize: unit * 0.85, borderRadius: 99,
            padding: `${unit * 0.3}px ${unit * 0.8}px`, opacity: progress, transform: `scale(${0.7 + 0.3 * progress})`}}>{chip.text}</div>); })}</div>}</div>}
      {top && <div style={{...cardBox, top: 0.27 * frameHeight, opacity: topProgress, transform: `translateY(${(1 - topProgress) * 18}px)`}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 2.4, color: PALETTE.text, textTransform: 'uppercase', lineHeight: 1}}>{top.text}</div>
        {middle && framesSince(frame, middle.at, start) >= 0 && <div style={{fontFamily: BODY, fontSize: unit * 0.85, color: PALETTE.mutedLight, marginTop: unit * 0.3, opacity: easeRange(framesSince(frame, middle.at, start), 0, 10)}}>{middle.text}</div>}
        {bottom && framesSince(frame, bottom.at, start) >= 0 && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 2.4, color: PALETTE.text, textTransform: 'uppercase', lineHeight: 1, marginTop: unit * 0.7}}>
          <WordByWord text={bottom.text} startFrame={framesSince(frame, bottom.at, start)} stepFrames={8} /></div>}
      </div>}
    </AbsoluteFill>
  );
};

// ───────────────── 9. Người trong thẻ (mẫu bố cục 3: thẻ "Bước 2 · Quay" chứa video quay mặt) ─────────────────
// {eyebrow, stepLabel ('BƯỚC' mặc định, 'PHẦN' khi các thẻ là phần của một khung), steps:[{number, name, subtext, at, video: true | image}]}
export const PersonCards = ({start, eyebrow, steps = [], stepLabel = 'BƯỚC'}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const count = steps.length, unit = frameHeight * 0.03, gap = 0.035 * frameWidth, boxWidth = Math.min(0.27 * frameWidth, (0.9 * frameWidth - gap * (count - 1)) / count), boxHeight = steps.some((step) => step.video || step.image) ? boxWidth * 1.1 : boxWidth * 0.5;
  const rowLeft = (frameWidth - (count * boxWidth + (count - 1) * gap)) / 2, y = (frameHeight - boxHeight) / 2 + 0.03 * frameHeight;
  const cardHeight = (step) => (step.video || step.image ? boxHeight : boxWidth * 0.5), cardTop = (step) => y + (boxHeight - cardHeight(step)) / 2;
  return (
    <AbsoluteFill style={{...creamBackground(), opacity: Math.min(solid(frame, 0), sceneExit(frame, duration))}}>
      {eyebrow && <div style={{position: 'absolute', left: 0.05 * frameWidth, top: topOffset(frameHeight), fontFamily: BODY, fontWeight: 800, fontSize: unit * 1.1, color: PALETTE.accent,
        letterSpacing: 2, textTransform: 'uppercase'}}>{eyebrow}</div>}
      <svg width={frameWidth} height={frameHeight} style={{position: 'absolute', inset: 0}}>
        {steps.slice(1).map((step, i) => { const startX = rowLeft + (i + 1) * boxWidth + i * gap + 8, endX = startX + gap - 16, lineY = y + boxHeight / 2; return (
          <line key={i} x1={startX} y1={lineY} x2={startX + (endX - startX) * easeRange(framesSince(frame, step.at, start), -8, 4, EASE_IN_OUT)} y2={lineY} stroke={PALETTE.accent} strokeWidth={3} strokeDasharray="10 9" />); })}
      </svg>
      {steps.map((step, i) => { const progress = easeRange(framesSince(frame, step.at, start), 0, 16, EASE_EXPO), hasMedia = !!(step.video || step.image); return (
        <div key={i} style={{position: 'absolute', left: rowLeft + i * (boxWidth + gap), top: cardTop(step), width: boxWidth, height: cardHeight(step), background: PALETTE.white, borderRadius: unit * 0.7,
          overflow: 'hidden', boxShadow: '0 20px 50px rgba(30,30,40,.18)', justifyContent: hasMedia ? 'flex-start' : 'center', opacity: progress, transform: `translateY(${(1 - progress) * 28}px) scale(${0.95 + 0.05 * progress})`,
          display: 'flex', flexDirection: 'column'}}>
          <div style={{padding: `${unit * 0.9}px ${unit}px ${unit * 0.5}px`}}>
            <div style={{fontFamily: BODY, fontWeight: 800, fontSize: unit * 0.75, color: PALETTE.accent, letterSpacing: 1.5}}>{stepLabel} {step.number ?? i + 1}</div>
            <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 1.9, color: PALETTE.text, textTransform: 'uppercase', lineHeight: 1.05}}>{step.name}</div>
            {/* dòng phụ có mốc riêng subtextAt: hiện đúng lúc người nói tới ý đó, không hiện sớm cùng tên thẻ */}
            {step.subtext && <div style={{fontFamily: BODY, fontSize: unit * 0.8, color: PALETTE.muted, marginTop: unit * 0.2, opacity: step.subtextAt == null ? 1 : easeRange(framesSince(frame, step.subtextAt, start), 0, 12)}}>{step.subtext}</div>}</div>
          {hasMedia && <div style={{flex: 1, margin: unit * 0.6, marginTop: 0, borderRadius: unit * 0.45, overflow: 'hidden', background: PALETTE.lineLight}}>
            {step.video ? <OriginalVideo start={start} style={{objectPosition: step.position || '50% 50%'}} /> : <Media source={step.image} start={start} />}</div>}
        </div>); })}
    </AbsoluteFill>
  );
};

// ───────────────── 10. Thẻ dọc tối cạnh người (mẫu 00:28–00:40) — lớp phủ ─────────────────
// {eyebrow, headline:{text, at}, items:[{number, text, at, image}], footer:{text, at}, onRight}
export const DarkColumn = ({start, eyebrow, headline, items = [], footer, onRight = true}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const unit = frameHeight * 0.02, x = onRight ? 0.655 * frameWidth : 0.035 * frameWidth, boxWidth = 0.31 * frameWidth, y = (footer ? 0.05 : 0.17) * frameHeight, boxHeight = 0.9 * frameHeight;
  const firstAt = headline?.at ?? items[0]?.at ?? start;   // thẻ mở cùng nội dung đầu tiên, không mở khung trống trước (David góp ý 01/12/2026)
  const openProgress = easeRange(framesSince(frame, firstAt, start), -12, 0, EASE_IN_OUT);
  const thumbnailWidth = boxWidth * 0.36, thumbnailHeight = thumbnailWidth * 0.58;
  return (
    <AbsoluteFill style={{opacity: sceneExit(frame, duration)}}>
      {/* thẻ cao vừa nội dung, không để khoảng tối trống (David góp ý 01/12/2026); có dòng chân thì giữ chiều cao cố định để dòng chân nằm đáy */}
      <div style={{position: 'absolute', left: x, top: y, width: boxWidth, height: footer ? boxHeight : undefined, paddingBottom: footer ? undefined : unit * 1.4, background: PALETTE.darkSurface, borderRadius: unit * 0.9, boxShadow: '0 24px 60px rgba(0,0,0,.5)',
        clipPath: `inset(0 0 ${(1 - openProgress) * 100}% 0 round ${unit * 0.9}px)`, padding: unit * 1.1, boxSizing: 'border-box'}}>
        {eyebrow && <div style={{fontFamily: BODY, fontSize: unit * 0.8, color: PALETTE.muted, opacity: openProgress}}>{eyebrow}</div>}
        {headline && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 2.6, color: PALETTE.light, textTransform: 'uppercase', lineHeight: 1, marginTop: unit * 0.4}}>
          <WordByWord text={headline.text} startFrame={framesSince(frame, headline.at, start)} stepFrames={6} /></div>}
        <div style={{display: 'flex', flexDirection: 'column', gap: unit * 0.9, marginTop: unit * 1.2}}>
          {items.map((item, i) => { const progress = easeRange(framesSince(frame, item.at, start), 0, 14, EASE_EXPO), started = framesSince(frame, item.at, start) >= 0; if (!started) return null; return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: unit * 0.8, opacity: progress, transform: `translateY(${(1 - progress) * 14}px)`}}>
              {item.image && <div style={{flex: 'none', width: thumbnailWidth, height: thumbnailHeight, borderRadius: unit * 0.4, overflow: 'hidden', background: PALETTE.card,
                border: `1.5px solid ${PALETTE.accent}`}}><Media source={item.image} start={start} /></div>}
              <div><div style={{fontFamily: BODY, fontWeight: 800, fontSize: unit * 0.75, color: PALETTE.accent}}>{String(item.number ?? i + 1).padStart(2, '0')}</div>
                <div style={{fontFamily: BODY, fontWeight: 700, fontSize: unit * (item.image ? 1.05 : 1.45), color: PALETTE.light, lineHeight: 1.2}}>{item.text}</div></div></div>); })}
        </div>
        {footer && <div style={{position: 'absolute', left: unit * 1.1, bottom: unit * 1.1, background: PALETTE.card, color: PALETTE.light, fontFamily: BODY, fontWeight: 600,
          fontSize: unit * 0.85, padding: `${unit * 0.35}px ${unit * 0.8}px`, borderRadius: 99, opacity: easeRange(framesSince(frame, footer.at, start), 0, 10)}}>{footer.text}</div>}
      </div>
    </AbsoluteFill>
  );
};
