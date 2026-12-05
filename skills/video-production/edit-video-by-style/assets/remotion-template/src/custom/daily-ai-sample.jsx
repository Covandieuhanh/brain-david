// MẪU TRANG FACEBOOK "MỖI NGÀY MỘT AI" (học 05/12/2026) — ba cách trình bày đo từ ba video nhiều lượt xem nhất của trang
// (465 nghìn, 203 nghìn, 51 nghìn lượt), phiếu học ở `layout-design/reference-sources/daily-ai-facebook-2026-12-05.md`.
// Từ mẫu chỉ lấy bố cục, thứ tự hiện, chuyển động và nhịp; màu, chữ, bo góc, viền, bóng lấy từ bộ nhận diện chung
// (library/design-tokens.js, biến thể giấy sáng `sang-huynh-light`, màu nhấn cam #D97757). Không gõ mã màu riêng.
// Mọi mốc `at` là GIÂY TUYỆT ĐỐI trong video gốc của dự án; chữ gọn, trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó.
// Trạng thái: đã duyệt, chọn được khi dựng video thật — David duyệt 05/12/2026 ("khá đẹp đấy", "học nhiều thì cần áp dụng được").
//   HubNodes     ô trung tâm, từng đường cong mọc ra rồi nút mới hiện ở đầu đường (từ mờ nhoè sang rõ) đúng lúc lời gọi tên (mẫu 203 nghìn lượt, giây 30–40)
//   MeterCard    thẻ giao diện có thanh đo chạy tới mức phần trăm, chip cảnh báo trượt ra, con dấu đóng (mẫu 465 nghìn lượt, giây 2–4 và 22–26)
//   StampNumber  số lớn đếm nhanh có nhoè chuyển động, vòng sóng loang ra, con dấu nghiêng đóng cạnh số (mẫu 465 nghìn lượt, giây 31–33; mẫu 203 nghìn lượt, giây 6–8)
import React from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, HEAD, relativeFrame} from '../theme';
import {THEMES} from '../library/design-tokens';
import {Icon} from '../library/icons';

// đọc token lúc vẽ (không đọc lúc nạp mô-đun) để tránh vòng nạp theme → custom → design-tokens
const PAPER = new Proxy({}, {get: (target, key) => THEMES['sang-huynh-light'][key]});
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const easeRange = (frame, start, end, easing = Easing.out(Easing.cubic), from = 0, to = 1) => interpolate(frame, [start, end], [from, to], {...clamp, easing});
const EASE_EXPO = Easing.out(Easing.exp), EASE_BACK = Easing.out(Easing.back(1.7)), EASE_IN_OUT = Easing.inOut(Easing.quad);
const framesSince = (frame, at, start) => frame - relativeFrame(at ?? start, start);
const sceneExit = (frame, duration) => easeRange(frame, duration - 9, duration, Easing.in(Easing.cubic), 1, 0);
const paperBackground = () => ({background: `radial-gradient(ellipse 80% 70% at 50% 34%, ${PAPER.card}, ${PAPER.background})`});
const cardShadow = (unit) => `0 ${unit * 0.5}px ${unit * 1.6}px rgba(${PAPER.shadowRgb},${PAPER.shadowOpacity ?? 0.16})`;

// Con dấu nghiêng: phóng to rồi đập xuống trong khoảng 6 khung, hai vòng viền màu nhấn (mẫu "Miễn phí", "1 lần duy nhất")
const Stamp = ({text, progress, size, style}) => (
  <div style={{position: 'absolute', width: size, height: size, borderRadius: '50%', border: `${size * 0.035}px solid ${PAPER.accent}`,
    boxShadow: `inset 0 0 0 ${size * 0.05}px ${PAPER.card}, inset 0 0 0 ${size * 0.075}px ${PAPER.accent}`, background: `rgba(${PAPER.accentRgb},0.08)`,
    display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: HEAD, fontWeight: 800, fontSize: size * 0.2, lineHeight: 0.95,
    color: PAPER.accent, textTransform: 'uppercase', padding: size * 0.14, boxSizing: 'border-box',
    opacity: Math.min(1, progress * 3), transform: `rotate(-14deg) scale(${interpolate(progress, [0, 1], [1.7, 1])})`, ...style}}>{text}</div>);
const stampProgress = (frame, at, start) => easeRange(framesSince(frame, at, start), 0, 6, Easing.in(Easing.quad));

// ───────────────── 1. Sơ đồ trung tâm mọc nhánh ─────────────────
// {hub: {text, icon, at}, nodes: [{text, icon, at}]} — 2 tới 6 nút; mỗi nút neo vào đúng cụm lời gọi tên nút đó
const NODE_ANGLES = {1: [-90], 2: [-150, -30], 3: [-150, -30, 90], 4: [-145, -35, 145, 35], 5: [-150, -90, -30, 145, 35], 6: [-150, -90, -30, 150, 90, 30]};
export const HubNodes = ({start, hub = {}, nodes: allNodes = []}) => {
  const nodes = allNodes.slice(0, 6);   // bảng góc có tối đa 6 vị trí; nút thứ bảy trở đi bị bỏ để không mất hình
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const isVertical = frameHeight > frameWidth;
  // khung ngang: nút và chữ to hơn, bán kính nhỏ hơn để nút trên cùng không sát mép và nút dưới chừa chỗ phụ đề (ảnh thử 05/12/2026)
  const unit = Math.min(frameWidth, frameHeight) * (isVertical ? 0.045 : 0.056);
  const centerX = frameWidth / 2, centerY = frameHeight * (isVertical ? 0.4 : 0.48);
  const radius = Math.min(frameWidth, frameHeight) * (isVertical ? 0.34 : 0.28);
  const angles = NODE_ANGLES[Math.min(6, Math.max(1, nodes.length))];
  const nodePosition = (i) => { const angle = (angles[i] * Math.PI) / 180; return [centerX + Math.cos(angle) * radius * (isVertical ? 1 : 1.35), centerY + Math.sin(angle) * radius]; };
  const hubProgress = easeRange(framesSince(frame, hub.at, start), 0, 14, EASE_BACK);
  const hubSize = unit * 3.4, nodeSize = unit * 2.5;
  return (
    <AbsoluteFill style={{...paperBackground(), opacity: Math.min(easeRange(frame, 0, 8), sceneExit(frame, duration))}}>
      <svg width={frameWidth} height={frameHeight} style={{position: 'absolute', inset: 0}}>
        {nodes.map((node, i) => { const [x, y] = nodePosition(i); const controlX = (centerX + x) / 2 + (y - centerY) * 0.35, controlY = (centerY + y) / 2 - (x - centerX) * 0.12;
          return <path key={i} d={`M${centerX},${centerY} Q${controlX},${controlY} ${x},${y}`} pathLength={1} strokeDasharray="1 1"
            strokeDashoffset={1 - easeRange(framesSince(frame, node.at, start), 0, 12, EASE_IN_OUT)} fill="none" stroke={PAPER.accent} strokeWidth={unit * 0.09} strokeLinecap="round" />; })}
      </svg>
      {nodes.map((node, i) => { const [x, y] = nodePosition(i); const progress = easeRange(framesSince(frame, node.at, start), 8, 18, EASE_EXPO); return (
        <div key={i} style={{position: 'absolute', left: x, top: y, width: nodeSize, height: nodeSize, transform: `translate(-50%,-50%) scale(${0.7 + 0.3 * progress})`, opacity: progress,
          filter: `blur(${(1 - progress) * unit * 0.45}px)`}}>
          <div style={{width: nodeSize, height: nodeSize, borderRadius: unit * 0.55, background: PAPER.card, border: `1.5px solid ${PAPER.line}`, boxShadow: cardShadow(unit),
            display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{node.icon && <Icon name={node.icon} size={nodeSize * 0.62} color={PAPER.accent} at={relativeFrame(node.at ?? start, start) + 8} />}</div>
          {/* nhãn đặt phía ngoài, xa tâm, để đường nối từ tâm không cắt qua chữ */}
          <div style={{position: 'absolute', left: '50%', transform: 'translateX(-50%)', ...(y < centerY ? {bottom: nodeSize + unit * 0.3} : {top: nodeSize + unit * 0.3}),
            fontFamily: BODY, fontWeight: 700, fontSize: unit * 0.62, color: PAPER.text, whiteSpace: 'nowrap'}}>{node.text}</div></div>); })}
      <div style={{position: 'absolute', left: centerX, top: centerY, transform: `translate(-50%,-50%) scale(${hubProgress})`, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div style={{width: hubSize, height: hubSize, borderRadius: unit * 0.75, background: PAPER.accent, boxShadow: `0 ${unit * 0.4}px ${unit * 1.4}px rgba(${PAPER.accentRgb},0.35)`,
          display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{hub.icon && <Icon name={hub.icon} size={hubSize * 0.6} color={PAPER.card} at={relativeFrame(hub.at ?? start, start)} />}</div>
        {hub.text && <div style={{marginTop: -unit * 0.35, background: PAPER.text, color: PAPER.card, fontFamily: BODY, fontWeight: 700, fontSize: unit * 0.62,
          padding: `${unit * 0.18}px ${unit * 0.5}px`, borderRadius: unit, whiteSpace: 'nowrap'}}>{hub.text}</div>}
      </div>
    </AbsoluteFill>
  );
};

// ───────────────── 2. Thẻ giao diện có thanh đo ─────────────────
// {title, subtitle, label, from, to, max, unit, at, duration, warning: {text, at}, stamp: {text, at}} — thanh đầy khi giá trị bằng max (mặc định 100)
export const MeterCard = ({start, title, subtitle, label, from = 0, to = 100, max = 100, unit: valueUnit = '%', at, duration: fillSeconds = 1, warning, stamp}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight, fps} = useVideoConfig();
  const isVertical = frameHeight > frameWidth;
  const unit = Math.min(frameWidth, frameHeight) * 0.04;
  const cardWidth = frameWidth * (isVertical ? 0.8 : 0.46), cardTop = frameHeight * (isVertical ? 0.3 : 0.28);
  const enter = easeRange(frame, 0, 14, EASE_EXPO);
  const fill = easeRange(framesSince(frame, at, start), 0, Math.max(6, fillSeconds * fps), EASE_IN_OUT);
  const value = Math.round(from + (to - from) * fill);
  const warningProgress = warning ? easeRange(framesSince(frame, warning.at, start), 0, 10, EASE_BACK) : 0;
  return (
    <AbsoluteFill style={{...paperBackground(), opacity: Math.min(easeRange(frame, 0, 8), sceneExit(frame, duration))}}>
      <div style={{position: 'absolute', left: (frameWidth - cardWidth) / 2, top: cardTop, width: cardWidth, background: PAPER.card, borderRadius: unit * 0.6,
        border: `1.5px solid ${PAPER.line}`, boxShadow: cardShadow(unit), padding: unit * 0.9, boxSizing: 'border-box',
        opacity: enter, transform: `translateY(${(1 - enter) * unit}px) scale(${0.96 + 0.04 * enter})`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: unit * 0.4, marginBottom: unit * 0.8}}>
          <div style={{width: unit * 0.7, height: unit * 0.7, borderRadius: unit * 0.18, background: PAPER.accent}} />
          <div style={{fontFamily: BODY, fontWeight: 800, fontSize: unit * 0.72, color: PAPER.text}}>{title}</div>
          {subtitle && <div style={{marginLeft: 'auto', fontFamily: BODY, fontWeight: 600, fontSize: unit * 0.55, color: PAPER.muted}}>{subtitle}</div>}
        </div>
        <div style={{display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', marginBottom: unit * 0.35}}>
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: unit * 0.62, color: PAPER.text}}>{label}</div>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: unit * 1.6, lineHeight: 0.9, color: PAPER.accent, fontVariantNumeric: 'tabular-nums'}}>{value}{valueUnit}</div>
        </div>
        <div style={{height: unit * 0.38, borderRadius: unit, background: `rgba(${PAPER.lightRgb},0.1)`, overflow: 'hidden'}}>
          <div style={{height: '100%', width: `${Math.min(100, ((from + (to - from) * fill) / Math.max(max, 1e-6)) * 100)}%`, borderRadius: unit, background: `linear-gradient(90deg, ${PAPER.accentDeep}, ${PAPER.accent})`}} />
        </div>
        {warning && <div style={{marginTop: unit * 0.7, overflow: 'hidden', maxHeight: unit * 2 * warningProgress}}>
          <div style={{display: 'flex', alignItems: 'center', gap: unit * 0.35, background: `rgba(${PAPER.accentRgb},0.1)`, border: `1.5px solid rgba(${PAPER.accentRgb},0.55)`,
            borderRadius: unit * 0.35, padding: `${unit * 0.3}px ${unit * 0.5}px`, fontFamily: BODY, fontWeight: 700, fontSize: unit * 0.58, color: PAPER.accentDeep,
            transform: `translateY(${(1 - warningProgress) * -unit}px)`}}><Icon name="warning" size={unit * 0.7} color={PAPER.accentDeep} /> {warning.text}</div></div>}
        {stamp && <Stamp text={stamp.text} progress={stampProgress(frame, stamp.at, start)} size={unit * 3.4} style={{right: -unit * 1.6, top: -unit * 2.7}} />}
      </div>
    </AbsoluteFill>
  );
};

// ───────────────── 3. Số lớn có con dấu ─────────────────
// {prefix, number, suffix, at, label, stamp: {text, at}} — number là số nguyên đếm lên từ 0
export const StampNumber = ({start, prefix = '', number = 0, suffix = '', at, label, stamp}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration, width: frameWidth, height: frameHeight} = useVideoConfig();
  const isVertical = frameHeight > frameWidth;
  const unit = Math.min(frameWidth, frameHeight) * (isVertical ? 0.04 : 0.055);   // khung ngang: số và con dấu đủ to để đọc chữ trong dấu (ảnh thử 05/12/2026)
  const centerY = frameHeight * (isVertical ? 0.38 : 0.42);
  const count = easeRange(framesSince(frame, at, start), 0, 18, Easing.out(Easing.quad));
  const speed = 1 - easeRange(framesSince(frame, at, start), 6, 18);   // nhoè chuyển động giảm dần khi số chậm lại
  const ring = easeRange(framesSince(frame, at, start), 4, 26, Easing.out(Easing.quad));
  const labelProgress = easeRange(framesSince(frame, at, start), 14, 24, EASE_EXPO);
  return (
    <AbsoluteFill style={{...paperBackground(), opacity: Math.min(easeRange(frame, 0, 8), sceneExit(frame, duration))}}>
      <div style={{position: 'absolute', left: frameWidth / 2, top: centerY, width: unit * 9, height: unit * 9, borderRadius: '50%', border: `2px solid ${PAPER.accent}`,
        transform: `translate(-50%,-50%) scale(${0.6 + 0.6 * ring})`, opacity: (1 - ring) * 0.6}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: centerY, transform: 'translateY(-50%)', textAlign: 'center', fontFamily: HEAD, fontWeight: 800,
        fontSize: unit * 4.6, lineHeight: 1, color: PAPER.accent, fontVariantNumeric: 'tabular-nums', opacity: Math.min(1, count * 4),
        filter: `blur(${speed * unit * 0.12}px)`, transform: `translateY(-50%) skewX(${-speed * 8}deg)`}}>
        {prefix}{Math.round(number * count)}{suffix}
        {stamp && <span style={{position: 'relative', display: 'inline-block', width: 0}}>
          <Stamp text={stamp.text} progress={stampProgress(frame, stamp.at, start)} size={unit * (isVertical ? 3 : 3.6)} style={{left: unit * 0.3, top: -unit * (isVertical ? 3.9 : 4.2)}} /></span>}
      </div>
      {label && <div style={{position: 'absolute', left: 0, right: 0, top: centerY + unit * 3.1, textAlign: 'center', fontFamily: BODY, fontWeight: 700, fontSize: unit * 0.9,
        color: PAPER.text, opacity: labelProgress, transform: `translateY(${(1 - labelProgress) * unit * 0.5}px)`}}>{label}</div>}
    </AbsoluteFill>
  );
};
