// SƠ ĐỒ NÓI THAY LỜI (David chốt 2026-11-05, khối 07): khác `Illustration` (biểu tượng + nhãn), mỗi cảnh là MỘT hình diễn tả TRỌN một câu
// nói — cấu trúc của câu (tầng bậc, trong→ngoài, trước→sau, tăng dần, từ→thành) hiện thành hình. Học cách TRÌNH BÀY đơn giản của
// Hieu Nguyen (một ý / màn, xây dần theo lời), giữ thẩm mỹ của bộ nhận diện. Toàn màn hình, phụ đề vẫn chạy. Mọi chữ TRÍCH lời.
// props chung: mode, label (tiêu đề ≤ 4 chữ, hiện trên cùng, tuỳ chọn), items[{at, value?, label, subtext?}], start, lengthInFrames
//   'layers'    tầng / kim tự tháp — items từ TRÊN xuống (ít → nhiều): {value: '108', label: 'LÃNH ĐẠO'}
//   'rings'    vòng đồng tâm — items từ TRONG ra NGOÀI: {label: 'BÊN TRONG'} … ngoài cùng = lớn nhất
//   'timeline'     mốc thời gian trái → phải: {value: '2016', label: 'HƯỚNG DẪN'}
//   'columns'     biểu đồ cột tăng dần: {value: 10800, label: 'THÀNH VIÊN', show?: '10.800'} (chiều cao theo căn bậc của value)
//   'grid'    lưới đếm: {total: 80, items: [{at, fillTo: 30, label: '30 NĂM'}]} — ô tô dần tới fillTo (ví dụ 80 năm cuộc đời)
//   'from-to' từ → thành: items[0] = trước (mờ), items[1] = sau (cam); {label, subtext?, icon?}
//   'build-layers' xây từ GỐC lên (khối 07, 2026-11-06) — items từ DƯỚI lên: {label, subtext?}; ô trống hiện sẵn, mỗi tầng chỉ sáng đúng lúc nhắc (tầng sau xây trên tầng trước)
//   'state-change' MỘT vật giữ nguyên, trạng thái đổi: items[0] = trước (xám), items[1] = sau (cam); {label, subtext?, icon?} — bỏ icon ở items[1] = giữ hình cũ
//   'handoff' việc đi từ bên này sang bên kia: items[0] = bên giao, items[cuối] = bên nhận {label, icon}; giữa = các việc được chuyển {icon, label, at}
//   'chain'   CHUỖI BƯỚC (học Cường Mê AI, 20/11/2026): quy trình 3–6 bước kể liền một mạch. Bước hiện đúng lúc nói, dây nối từ bước
//             trước chạy tới (chấm sáng ở đầu dây chỉ hướng), bước đang nói viền cam, bước đã qua mờ. Dọc: cột trên → dưới · ngang: hàng
//             trái → phải (lồng trong bố cục thì luôn cột dọc). items: [{at, label (1–3 chữ, gọn, trọn ý, đúng lời), icon?}]
// singlePoint: true ('layers', 'columns') — chỉ mục đang nói sáng cam, mục khác nhạt (nguyên lý "một chỗ sáng", selection-guide.md bước 4a). Mặc định tắt.
//   'photo'     ảnh thật trong khung bo góc: {photo: 'x.jpg' (motion/public/images/), label, subtext?, credit: 'Tác giả · CC BY-SA', ratio?: 3/4, position?: '50% 30%'}
//             — chỉ ảnh giấy phép mở dùng thương mại (Wikimedia/Openverse) hoặc ảnh David gửi; ghi nguồn vào mô tả (image-credits.txt)
// Vùng vẽ như Illustration: dọc 10–56% chiều cao · ngang 12–80% (chừa phụ đề + thanh thời gian).
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, interpolateColors, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, ease} from './design-tokens';
import {Icon} from './icons';
import {SceneBackground, useBackground} from './scene-background';

const clampOptions = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const HEADING_TEXT = {textTransform: 'uppercase', fontFamily: HEAD, fontWeight: 800, lineHeight: 1.15, paddingTop: '0.12em'};
const fit = (text, width, max) => Math.min(max, width / (Math.max(4, (text || '').length) * 0.46));   // Barlow Condensed in hoa có dấu ≈ 0,46 em/ký tự

export const Diagram = ({mode = 'layers', items = [], label = '', total = 0, start = 0, lengthInFrames, surface = true, singlePoint = false}) => {   // surface=false: không vẽ nền (lồng trong bố cục Layout)
  const frame = useCurrentFrame();
  const {fps, width: videoWidth, height: videoHeight, durationInFrames} = useVideoConfig();
  const lengthFrames = lengthInFrames || durationInFrames;
  const isLandscape = videoWidth > videoHeight, shortSide = Math.min(videoWidth, videoHeight);
  const relativeFrame = (seconds) => Math.round(((seconds ?? start) - start) * fps);
  const springIn = (startFrame) => spring({frame: frame - startFrame, fps, config: {damping: 15, stiffness: 140, mass: 0.7}});
  const fadeOut = interpolate(frame, [lengthFrames - 5, lengthFrames], [1, 0], clampOptions);   // ra ngắn hơn vào ~40%
  const area = {left: videoWidth * 0.07, width: videoWidth * 0.86, top: videoHeight * (isLandscape ? 0.12 : 0.1), height: videoHeight * (isLandscape ? 0.68 : 0.46)};
  const areaWidth = area.width, areaHeight = area.height;
  const headingSize = label ? shortSide * (isLandscape ? 0.06 : 0.07) : 0;
  const bodyHeight = areaHeight - (label ? headingSize * 1.9 : 0);
  let body = null;
  const currentIndex = items.filter((item) => frame >= relativeFrame(item.at)).length - 1;   // mục đang nói (singlePoint, sequence)

  if (mode === 'layers') {   // kim tự tháp ngược: dòng trên hẹp (ít), dòng dưới rộng (nhiều)
    const count = Math.max(1, items.length), gap = bodyHeight * 0.05, rowHeight = (bodyHeight - gap * (count - 1)) / count;
    body = items.map((item, i) => {
      const progress = springIn(relativeFrame(item.at)), rowWidth = areaWidth * (0.58 + 0.42 * (count === 1 ? 1 : i / (count - 1))), highlighted = singlePoint ? i === currentIndex : i === 0;
      return (
        <div key={i} style={{position: 'absolute', left: (areaWidth - rowWidth) / 2, top: i * (rowHeight + gap), width: rowWidth, height: rowHeight, borderRadius: rowHeight * 0.22,
          background: highlighted ? COLORS.accent : `rgba(${COLORS.accentRgb},${0.1 + 0.1 * (count - 1 - i) / Math.max(1, count - 1)})`, border: `2px solid ${singlePoint && !highlighted ? `rgba(${COLORS.accentRgb},0.4)` : COLORS.accent}`,
          display: 'flex', alignItems: 'center', justifyContent: 'center', gap: rowHeight * 0.35, opacity: Math.min(1, progress * 1.4),
          transform: `scaleX(${0.6 + 0.4 * progress})`}}>
          {item.value && <div style={{...HEADING_TEXT, fontSize: rowHeight * 0.56, color: highlighted ? COLORS.background : COLORS.accent, fontVariantNumeric: 'tabular-nums'}}>{item.value}</div>}
          <div style={{...HEADING_TEXT, fontSize: Math.min(rowHeight * 0.34, rowWidth * 0.6 / Math.max(4, (item.label || '').length * 0.5)), color: highlighted ? COLORS.background : singlePoint ? COLORS.muted : COLORS.text, whiteSpace: 'nowrap'}}>{item.label}</div>
        </div>
      );
    });
  } else if (mode === 'rings') {   // vòng đồng tâm: trong → ngoài, nhãn đặt ở đỉnh mỗi vòng
    const count = Math.max(1, items.length), outerRadius = Math.min(areaWidth, bodyHeight) / 2, centerX = areaWidth / 2, centerY = bodyHeight / 2;
    body = items.map((item, i) => {
      const radius = outerRadius * (0.36 + 0.64 * (count === 1 ? 1 : i / (count - 1))), progress = springIn(relativeFrame(item.at));
      return (
        <React.Fragment key={i}>
          <div style={{position: 'absolute', left: centerX - radius, top: centerY - radius, width: radius * 2, height: radius * 2, borderRadius: radius,
            border: `${i === 0 ? 0 : 3}px solid ${COLORS.accent}`, background: i === 0 ? COLORS.accent : 'transparent',
            opacity: Math.min(1, progress * 1.3) * (i === 0 ? 1 : 0.35 + 0.65 * (1 - i / count)), transform: `scale(${0.7 + 0.3 * progress})`}} />
          <div style={{position: 'absolute', left: centerX - radius, width: radius * 2, top: i === 0 ? centerY - outerRadius * 0.08 : centerY - radius + outerRadius * 0.06, textAlign: 'center',
            ...HEADING_TEXT, fontSize: outerRadius * (i === 0 ? 0.13 : 0.1), color: i === 0 ? COLORS.background : COLORS.text, opacity: ease(frame, relativeFrame(item.at) + 6, relativeFrame(item.at) + 14)}}>{item.label}</div>
        </React.Fragment>
      );
    }).reverse();   // vẽ vòng ngoài trước để vòng trong nằm trên
  } else if (mode === 'timeline') {   // mốc thời gian: đường kẻ chạy theo lời, mỗi mốc một chấm + giá trị + nhãn
    const count = Math.max(1, items.length), y = bodyHeight * 0.45, padding = areaWidth * 0.06, step = (areaWidth - padding * 2) / Math.max(1, count - 1);
    const lastStart = relativeFrame(items[count - 1]?.at), firstStart = relativeFrame(items[0]?.at);
    const lineProgress = interpolate(frame, [firstStart, Math.max(firstStart + 1, lastStart)], [0, 1], clampOptions);
    body = (
      <>
        <div style={{position: 'absolute', left: padding, top: y - 3, width: (areaWidth - padding * 2) * (count === 1 ? 1 : lineProgress), height: 6, borderRadius: 3, background: COLORS.accent}} />
        {items.map((item, i) => {
          const x = count === 1 ? areaWidth / 2 : padding + i * step, progress = springIn(relativeFrame(item.at)), isCurrent = i === items.filter((other) => frame >= relativeFrame(other.at)).length - 1;
          const dotSize = shortSide * (isLandscape ? 0.045 : 0.05);
          return (
            <div key={i} style={{position: 'absolute', left: x - areaWidth * 0.12, width: areaWidth * 0.24, top: 0, height: bodyHeight, opacity: Math.min(1, progress * 1.4)}}>
              {item.value && <div style={{position: 'absolute', bottom: bodyHeight - y + dotSize, width: '100%', textAlign: 'center', ...HEADING_TEXT,
                fontSize: shortSide * (isLandscape ? 0.075 : 0.085), color: isCurrent ? COLORS.accent : COLORS.text}}>{item.value}</div>}
              <div style={{position: 'absolute', left: areaWidth * 0.12 - dotSize / 2, top: y - dotSize / 2, width: dotSize, height: dotSize, borderRadius: dotSize,
                background: isCurrent ? COLORS.accent : COLORS.background, border: `4px solid ${COLORS.accent}`, transform: `scale(${progress})`,
                boxShadow: isCurrent ? `0 0 30px ${COLORS.accent}` : 'none'}} />
              <div style={{position: 'absolute', top: y + dotSize, width: '100%', textAlign: 'center', ...HEADING_TEXT, fontSize: shortSide * (isLandscape ? 0.036 : 0.04),
                color: COLORS.text}}>{item.label}{item.subtext && <div style={{fontFamily: BODY, fontWeight: 500, textTransform: 'none', fontSize: '0.7em',
                  color: COLORS.muted, marginTop: 6}}>{item.subtext}</div>}</div>
            </div>
          );
        })}
      </>
    );
  } else if (mode === 'columns') {   // cột tăng dần — chiều cao theo căn bậc (số chênh hàng trăm lần vẫn nhìn được)
    const count = Math.max(1, items.length), maxRoot = Math.max(...items.map((item) => Math.sqrt(Math.max(0, item.value || 0))), 1);
    const gap = areaWidth * 0.04, columnWidth = Math.min(areaWidth * 0.22, (areaWidth - gap * (count - 1)) / count), x0 = (areaWidth - (columnWidth * count + gap * (count - 1))) / 2;
    const base = bodyHeight * 0.8, maxHeight = bodyHeight * 0.58;
    body = items.map((item, i) => {
      const startFrame = relativeFrame(item.at), progress = interpolate(frame, [startFrame, startFrame + 18], [0, 1], {...clampOptions, easing: (x) => 1 - Math.pow(1 - x, 3)});
      const columnHeight = Math.max(10, maxHeight * Math.sqrt(Math.max(0, item.value || 0)) / maxRoot) * progress, highlighted = singlePoint ? i === currentIndex : i === count - 1;
      return (
        <React.Fragment key={i}>
          <div style={{position: 'absolute', left: x0 + i * (columnWidth + gap), top: base - columnHeight, width: columnWidth, height: columnHeight, borderRadius: `${columnWidth * 0.12}px ${columnWidth * 0.12}px 0 0`,
            background: highlighted ? COLORS.accent : `rgba(${COLORS.accentRgb},0.35)`}} />
          <div style={{position: 'absolute', left: x0 + i * (columnWidth + gap) - gap / 2, width: columnWidth + gap, top: base - columnHeight - shortSide * 0.075, textAlign: 'center', ...HEADING_TEXT,
            fontSize: shortSide * (isLandscape ? 0.055 : 0.06), color: highlighted ? COLORS.accent : singlePoint ? COLORS.muted : COLORS.text, opacity: ease(frame, startFrame + 10, startFrame + 18)}}>{item.show ?? item.value}</div>
          <div style={{position: 'absolute', left: x0 + i * (columnWidth + gap) - gap / 2, width: columnWidth + gap, top: base + shortSide * 0.015, textAlign: 'center', ...HEADING_TEXT,
            fontSize: shortSide * (isLandscape ? 0.032 : 0.036), color: COLORS.muted, opacity: ease(frame, startFrame, startFrame + 8)}}>{item.label}</div>
        </React.Fragment>
      );
    });
  } else if (mode === 'grid') {   // lưới đếm: total ô, tô dần tới `fillTo` của từng mốc
    const cellCount = Math.max(1, total), cols = Math.ceil(Math.sqrt(cellCount * (areaWidth / bodyHeight) * (isLandscape ? 1 : 0.9))), rows = Math.ceil(cellCount / cols);
    const cell = Math.min(areaWidth / cols, bodyHeight * 0.78 / rows), cellGap = cell * 0.18, x0 = (areaWidth - cell * cols) / 2;
    const marks = items.map((item) => ({startFrame: relativeFrame(item.at), fillTo: item.fillTo || 0}));
    const filled = (cellIndex) => { let filledUpTo = -1; for (const mark of marks) if (frame >= mark.startFrame) filledUpTo = Math.max(filledUpTo, Math.min(mark.fillTo, Math.floor((frame - mark.startFrame) / 1.2))); return cellIndex < filledUpTo; };
    const currentItem = items.filter((item) => frame >= relativeFrame(item.at)).pop();
    body = (
      <>
        {Array.from({length: cellCount}).map((_, cellIndex) => (
          <div key={cellIndex} style={{position: 'absolute', left: x0 + (cellIndex % cols) * cell + cellGap / 2, top: Math.floor(cellIndex / cols) * cell + cellGap / 2, width: cell - cellGap,
            height: cell - cellGap, borderRadius: (cell - cellGap) * 0.25, background: filled(cellIndex) ? COLORS.accent : `rgba(${COLORS.lightRgb},0.08)`}} />
        ))}
        {currentItem && <div style={{position: 'absolute', left: 0, width: areaWidth, top: rows * cell + bodyHeight * 0.04, textAlign: 'center', ...HEADING_TEXT,
          fontSize: shortSide * (isLandscape ? 0.05 : 0.055), color: COLORS.text}}>{currentItem.label}</div>}
      </>
    );
  } else if (mode === 'from-to') {   // từ → thành
    const [beforeItem, afterItem] = items, panelWidth = areaWidth * 0.38, panelHeight = bodyHeight * 0.78, y = (bodyHeight - panelHeight) / 2;
    const panel = (item, x, after) => {
      if (!item) return null;
      const progress = springIn(relativeFrame(item.at));
      return (
        <div style={{position: 'absolute', left: x, top: y, width: panelWidth, height: panelHeight, borderRadius: shortSide * 0.03, opacity: Math.min(1, progress * 1.3) * (after ? 1 : 0.6),
          background: after ? `rgba(${COLORS.accentRgb},0.14)` : `rgba(${COLORS.lightRgb},0.05)`, border: `3px solid ${after ? COLORS.accent : COLORS.dim}`,
          display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: panelHeight * 0.06, transform: `translateY(${(1 - progress) * 40}px)`}}>
          {item.icon && <Icon name={item.icon} size={panelHeight * 0.32} at={relativeFrame(item.at)} stroke={3} />}
          <div style={{...HEADING_TEXT, fontSize: panelHeight * 0.13, color: after ? COLORS.accent : COLORS.text, textAlign: 'center', padding: '0 4%'}}>{item.label}</div>
          {item.subtext && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: panelHeight * 0.065, color: COLORS.muted, textAlign: 'center', padding: '0 6%'}}>{item.subtext}</div>}
        </div>
      );
    };
    const arrowProgress = afterItem ? ease(frame, relativeFrame(afterItem.at) - 8, relativeFrame(afterItem.at)) : 0;
    body = (
      <>
        {panel(beforeItem, 0, false)}
        <svg width={areaWidth * 0.16} height={panelHeight * 0.3} viewBox="0 0 100 40" style={{position: 'absolute', left: panelWidth + areaWidth * 0.04, top: y + panelHeight * 0.35, opacity: arrowProgress}}>
          <path d="M5 20 H85 M68 6 L88 20 L68 34" fill="none" stroke={COLORS.accent} strokeWidth="6" strokeLinecap="round" strokeLinejoin="round"
            strokeDasharray="140" strokeDashoffset={140 * (1 - arrowProgress)} />
        </svg>
        {panel(afterItem, areaWidth - panelWidth, true)}
      </>
    );
  } else if (mode === 'build-layers') {   // xây từ gốc lên: ô trống hiện sẵn, tầng sáng đúng lúc nhắc; tầng đang nói = cam đặc
    const count = Math.max(1, items.length), gap = bodyHeight * 0.04, rowHeight = (bodyHeight - gap * (count - 1)) / count;
    const lit = items.filter((item) => frame >= relativeFrame(item.at)).length;
    body = items.map((item, i) => {
      const startFrame = relativeFrame(item.at), progress = springIn(startFrame), isCurrent = i === lit - 1;
      const rowWidth = areaWidth * (1 - 0.3 * (count === 1 ? 0 : i / (count - 1))), x = (areaWidth - rowWidth) / 2, y = (count - 1 - i) * (rowHeight + gap);
      return (
        <React.Fragment key={i}>
          <div style={{position: 'absolute', left: x, top: y, width: rowWidth, height: rowHeight, borderRadius: rowHeight * 0.16, border: `3px dashed ${COLORS.dim}`, boxSizing: 'border-box'}} />
          <div style={{position: 'absolute', left: x, top: y, width: rowWidth, height: rowHeight, borderRadius: rowHeight * 0.16, boxSizing: 'border-box',
            background: isCurrent ? COLORS.accent : `rgba(${COLORS.accentRgb},0.16)`, border: `2px solid ${COLORS.accent}`, opacity: Math.min(1, progress * 1.4),
            transform: `translateY(${(1 - progress) * rowHeight * 0.45}px)`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
            <div style={{...HEADING_TEXT, fontSize: fit(item.label, rowWidth * 0.88, rowHeight * 0.42), color: isCurrent ? COLORS.background : COLORS.text, whiteSpace: 'nowrap'}}>{item.label}</div>
            {item.subtext && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: rowHeight * 0.15, color: isCurrent ? COLORS.background : COLORS.muted}}>{item.subtext}</div>}
          </div>
        </React.Fragment>
      );
    });
  } else if (mode === 'state-change') {   // một vật đứng yên, màu tràn từ giữa ra + nhãn đổi: trước (xám) → sau (cam)
    const [beforeItem, afterItem] = items, beforeStart = relativeFrame(beforeItem?.at), afterStart = afterItem ? relativeFrame(afterItem.at) : 1e9, enterProgress = springIn(beforeStart);
    const flip = interpolate(frame, [afterStart, afterStart + 12], [0, 1], {...clampOptions, easing: Easing.inOut(Easing.quad)}), swapProgress = ease(frame, afterStart, afterStart + 5);
    const circleSize = Math.min(areaWidth, bodyHeight) * 0.62, centerX = areaWidth / 2, centerY = circleSize / 2 + bodyHeight * 0.02, ringColor = interpolateColors(flip, [0, 1], [COLORS.dim, COLORS.accent]);
    const nameLabel = (item, shown, blur) => item && (
      <div style={{position: 'absolute', left: 0, width: areaWidth, top: circleSize + bodyHeight * 0.07, textAlign: 'center', opacity: shown, filter: `blur(${blur}px)`}}>
        <div style={{...HEADING_TEXT, fontSize: fit(item.label, areaWidth * 0.94, shortSide * (isLandscape ? 0.075 : 0.095)), color: item === afterItem ? COLORS.accent : COLORS.text}}>{item.label}</div>
        {item.subtext && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: shortSide * 0.032, color: COLORS.muted, marginTop: shortSide * 0.008}}>{item.subtext}</div>}
      </div>
    );
    body = (
      <>
        <div style={{position: 'absolute', left: centerX - circleSize * 1.5, top: centerY - circleSize * 1.5, width: circleSize * 3, height: circleSize * 3, borderRadius: circleSize * 1.5,
          background: `radial-gradient(circle, rgba(${COLORS.accentRgb},0.3), transparent 68%)`, opacity: flip, transform: `scale(${0.25 + 0.75 * flip})`}} />
        <div style={{position: 'absolute', left: centerX - circleSize / 2, top: centerY - circleSize / 2, width: circleSize, height: circleSize, borderRadius: circleSize, boxSizing: 'border-box', border: `4px solid ${ringColor}`,
          background: flip > 0 ? `rgba(${COLORS.accentRgb},${0.12 * flip})` : `rgba(${COLORS.lightRgb},0.04)`, opacity: Math.min(1, enterProgress * 1.4), transform: `scale(${0.85 + 0.15 * enterProgress})`}}>
          {beforeItem?.icon && <div style={{position: 'absolute', left: circleSize * 0.18, top: circleSize * 0.18, opacity: afterItem?.icon ? 1 - swapProgress : 1, filter: `grayscale(${1 - flip}) brightness(${0.75 + 0.25 * flip})`}}>
            <Icon name={beforeItem.icon} size={circleSize * 0.64} at={beforeStart} stroke={2.8} /></div>}
          {afterItem?.icon && frame >= afterStart && <div style={{position: 'absolute', left: circleSize * 0.18, top: circleSize * 0.18, opacity: swapProgress}}>
            <Icon name={afterItem.icon} size={circleSize * 0.64} at={afterStart} stroke={2.8} /></div>}
        </div>
        {nameLabel(beforeItem, Math.min(1, enterProgress * 1.4) * (1 - swapProgress), 8 * swapProgress)}
        {nameLabel(afterItem, swapProgress, 8 * (1 - swapProgress))}
      </>
    );
  } else if (mode === 'handoff') {   // việc rời bên giao, đi theo đường cong (đường cam chạy theo), lọt vào bên nhận rồi nằm lại; bên giao nhẹ dần
    const count = items.length, giverItem = items[0] || {}, receiverItem = count > 1 ? items[count - 1] : {}, movedItems = items.slice(1, -1);
    const nodeSize = Math.min(areaWidth * 0.34, bodyHeight * 0.42), nodeTop = Math.max(0, (bodyHeight - nodeSize * 2.05) / 2), receiverX = areaWidth - nodeSize, nodeCenterY = nodeTop + nodeSize / 2;
    const TRAVEL_FRAMES = 24, fromX = nodeSize / 2, toX = receiverX + nodeSize / 2, arc = nodeSize * 0.3;   // 0,8 s, đủ để mắt theo kịp
    const landingFrame = (item) => relativeFrame(item.at) + TRAVEL_FRAMES, landedItems = movedItems.filter((item) => frame >= landingFrame(item));
    const currentItem = movedItems.filter((item) => frame >= relativeFrame(item.at) - 6).pop();
    const lastLanding = landedItems.length ? landingFrame(landedItems[landedItems.length - 1]) : -99;
    const bump = landedItems.length ? 1 + 0.06 * (1 - ease(frame, lastLanding, lastLanding + 12)) : 1;   // bên nhận đón việc một lần rồi đứng yên
    const ripple = landedItems.length ? ease(frame, lastLanding, lastLanding + 16) : 1;
    const lighten = movedItems.length ? landedItems.length / movedItems.length : 0;
    const node = (item, x, after, nodeScale = 1, nodeOpacity = 1) => (
      <div style={{position: 'absolute', left: x, top: nodeTop, width: nodeSize, opacity: nodeOpacity * Math.min(1, springIn(relativeFrame(item.at)) * 1.4)}}>
        <div style={{position: 'relative', width: nodeSize, height: nodeSize, borderRadius: nodeSize, boxSizing: 'border-box', border: `4px solid ${after ? COLORS.accent : COLORS.dim}`,
          background: after ? `rgba(${COLORS.accentRgb},0.14)` : `rgba(${COLORS.lightRgb},0.05)`, transform: `scale(${nodeScale})`}}>
          {item.icon && <div style={{position: 'absolute', left: nodeSize * 0.2, top: nodeSize * 0.2}}><Icon name={item.icon} size={nodeSize * 0.6} at={relativeFrame(item.at)} stroke={3} /></div>}
        </div>
        <div style={{...HEADING_TEXT, textAlign: 'center', fontSize: fit(item.label, nodeSize * 1.1, shortSide * (isLandscape ? 0.05 : 0.06)), color: after ? COLORS.accent : COLORS.text, marginTop: nodeSize * 0.05}}>{item.label}</div>
      </div>
    );
    const PATH_START = 0.14, PATH_END = 0.86;   // đi từ mép bên giao tới mép bên nhận, không che biểu tượng ở hai đầu
    const pathPosition = (fraction) => PATH_START + (PATH_END - PATH_START) * fraction;
    const pointAt = (fraction) => { const position = pathPosition(fraction); return [fromX + (toX - fromX) * position, nodeCenterY - 4 * arc * position * (1 - position)]; };   // đúng theo đường cong bên dưới
    const curve = `M${fromX} ${nodeCenterY} Q${(fromX + toX) / 2} ${nodeCenterY - arc * 2} ${toX} ${nodeCenterY}`;
    const inFlight = movedItems.filter((item) => frame >= relativeFrame(item.at) - 6 && frame < landingFrame(item) + 8).pop();
    const flightProgress = inFlight ? interpolate(frame, [relativeFrame(inFlight.at), landingFrame(inFlight)], [0, 1], {...clampOptions, easing: Easing.inOut(Easing.cubic)}) : 0;
    const lineOpacity = inFlight ? ease(frame, relativeFrame(inFlight.at) - 6, relativeFrame(inFlight.at)) * (1 - ease(frame, landingFrame(inFlight), landingFrame(inFlight) + 8)) : 0;
    body = (
      <>
        <svg width={areaWidth} height={bodyHeight} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
          <mask id="delivery-path" maskUnits="userSpaceOnUse" x={-areaWidth} y={-bodyHeight} width={areaWidth * 3} height={bodyHeight * 3}>   {/* đường dừng ở mép hai vòng tròn */}
            <rect x={-areaWidth} y={-bodyHeight} width={areaWidth * 3} height={bodyHeight * 3} fill="white" />
            <circle cx={fromX} cy={nodeCenterY} r={nodeSize / 2 + 8} fill="black" /><circle cx={toX} cy={nodeCenterY} r={nodeSize / 2 + 8} fill="black" />
          </mask>
          <g mask="url(#delivery-path)">
          <path d={curve} fill="none" stroke={COLORS.dim} strokeWidth={3} strokeDasharray="4 14" strokeLinecap="round" opacity={0.8} />
          <path d={curve} pathLength={1} fill="none" stroke={COLORS.accent} strokeWidth={5} strokeLinecap="round" strokeDasharray="1 1" strokeDashoffset={1 - pathPosition(flightProgress)} opacity={lineOpacity} />
          </g>
        </svg>
        {node(giverItem, 0, false, 1, 1 - 0.45 * lighten)}
        {node(receiverItem, receiverX, true, bump)}
        {landedItems.length > 0 && ripple < 1 && <div style={{position: 'absolute', left: receiverX + nodeSize / 2 - nodeSize / 2, top: nodeTop, width: nodeSize, height: nodeSize, borderRadius: nodeSize, boxSizing: 'border-box',
          border: `4px solid ${COLORS.accent}`, opacity: 0.7 * (1 - ripple), transform: `scale(${1 + 0.35 * ripple})`}} />}
        {movedItems.map((item, i) => {
          const startFrame = relativeFrame(item.at);
          if (frame < startFrame - 6 || frame >= startFrame + TRAVEL_FRAMES) return null;
          const fraction = interpolate(frame, [startFrame, startFrame + TRAVEL_FRAMES], [0, 1], {...clampOptions, easing: Easing.inOut(Easing.cubic)}), [x, y] = pointAt(fraction), circleSize = nodeSize * 0.46;
          const scale = ease(frame, startFrame - 6, startFrame, 0.55, 1) * interpolate(fraction, [0.72, 1], [1, 0.5], clampOptions);   // nhô ra khỏi bên giao · thu nhỏ khi lọt vào bên nhận
          return (
            <div key={i} style={{position: 'absolute', left: x - circleSize / 2, top: y - circleSize / 2, width: circleSize, height: circleSize, borderRadius: circleSize, boxSizing: 'border-box', background: COLORS.accent,
              boxShadow: `0 14px 40px rgba(${COLORS.shadowRgb},0.5)`, opacity: ease(frame, startFrame - 6, startFrame - 2) * (1 - ease(frame, startFrame + TRAVEL_FRAMES - 3, startFrame + TRAVEL_FRAMES)), transform: `scale(${scale})`,
              display: 'flex', alignItems: 'center', justifyContent: 'center', color: COLORS.background}}>
              <div style={{filter: 'brightness(0)'}}><Icon name={item.icon} size={circleSize * 0.62} at={-99} stroke={3.6} /></div>
            </div>
          );
        })}
        <div style={{position: 'absolute', left: receiverX - nodeSize * 0.1, width: nodeSize * 1.2, top: nodeTop + nodeSize * 1.38, display: 'flex', justifyContent: 'center', gap: nodeSize * 0.05}}>
          {landedItems.map((item, i) => { const progress = springIn(landingFrame(item)); return <div key={i} style={{opacity: Math.min(1, progress * 1.4), transform: `scale(${0.6 + 0.4 * progress})`}}><Icon name={item.icon} size={nodeSize * 0.24} at={-99} stroke={4} /></div>; })}
        </div>
        {movedItems.map((item, i) => {   // tên việc: đổi bằng mờ nhoè ngắn, không đè lên nhau
          const next = movedItems[i + 1], opacity = ease(frame, relativeFrame(item.at) - 6, relativeFrame(item.at) + 2) * (next ? 1 - ease(frame, relativeFrame(next.at) - 8, relativeFrame(next.at) - 4) : 1);
          return opacity > 0 && <div key={i} style={{position: 'absolute', left: 0, width: areaWidth, top: nodeTop + nodeSize * 1.74, textAlign: 'center', ...HEADING_TEXT,
            fontSize: fit(item.label, areaWidth * 0.92, shortSide * (isLandscape ? 0.07 : 0.085)), color: COLORS.text, opacity, filter: `blur(${(1 - opacity) * 8}px)`}}>{item.label}</div>;
        })}
      </>
    );
  } else if (mode === 'chain') {   // chuỗi bước: hiện theo lời, dây chạy từ bước trước tới, một chỗ sáng
    const count = Math.max(1, items.length), vertical = !isLandscape || !surface;   // lồng trong bố cục (cạnh người / ô người) → xếp dọc cho vừa cột
    const gap = vertical ? bodyHeight * 0.07 : areaWidth * 0.05;
    const boxWidth = vertical ? Math.min(areaWidth * 0.78, bodyHeight * (isLandscape ? 0.9 : 2)) : (areaWidth - gap * (count - 1)) / count, boxHeight = vertical ? Math.min((bodyHeight - gap * (count - 1)) / count, bodyHeight * 0.2) : Math.min(bodyHeight * 0.5, boxWidth * 0.62);
    const x0 = vertical ? (areaWidth - boxWidth) / 2 : 0, y0 = vertical ? (bodyHeight - (boxHeight * count + gap * (count - 1))) / 2 : (bodyHeight - boxHeight) / 2;
    const at = (i) => vertical ? [x0, y0 + i * (boxHeight + gap)] : [x0 + i * (boxWidth + gap), y0];
    const RUN_FRAMES = 9;   // dây chạy ~0,3 s trước khi bước mới hiện
    const lines = items.slice(1).map((item, j) => {
      const i = j + 1, startFrame = relativeFrame(item.at), fraction = interpolate(frame, [startFrame - RUN_FRAMES, startFrame], [0, 1], {...clampOptions, easing: Easing.inOut(Easing.cubic)});
      const [previousX, previousY] = at(i - 1), [nextX, nextY] = at(i);
      const startPoint = vertical ? [previousX + boxWidth / 2, previousY + boxHeight] : [previousX + boxWidth, previousY + boxHeight / 2], endPoint = vertical ? [nextX + boxWidth / 2, nextY] : [nextX, nextY + boxHeight / 2];
      const headX = startPoint[0] + (endPoint[0] - startPoint[0]) * fraction, headY = startPoint[1] + (endPoint[1] - startPoint[1]) * fraction, dotRadius = shortSide * 0.012, shown = frame >= startFrame - RUN_FRAMES;
      return (
        <React.Fragment key={'l' + i}>
          <div style={{position: 'absolute', left: Math.min(startPoint[0], endPoint[0]) - (vertical ? 2 : 0), top: Math.min(startPoint[1], endPoint[1]) - (vertical ? 0 : 2),
            width: vertical ? 4 : Math.abs(endPoint[0] - startPoint[0]), height: vertical ? Math.abs(endPoint[1] - startPoint[1]) : 4, borderRadius: 2, background: COLORS.line, opacity: frame >= relativeFrame(items[i - 1].at) ? 1 : 0}} />
          <div style={{position: 'absolute', left: startPoint[0] - (vertical ? 2 : 0), top: startPoint[1] - (vertical ? 0 : 2), width: vertical ? 4 : headX - startPoint[0], height: vertical ? headY - startPoint[1] : 4,
            borderRadius: 2, background: COLORS.accent, opacity: shown ? 1 : 0}} />
          {shown && fraction < 1 && <div style={{position: 'absolute', left: headX - dotRadius, top: headY - dotRadius, width: dotRadius * 2, height: dotRadius * 2, borderRadius: dotRadius,
            background: COLORS.accent, boxShadow: `0 0 ${dotRadius * 3}px ${COLORS.accent}`}} />}
        </React.Fragment>
      );
    });
    const boxes = items.map((item, i) => {
      const startFrame = relativeFrame(item.at), progress = springIn(startFrame), isCurrent = i === currentIndex, isPast = i < currentIndex, [x, y] = at(i);
      const fontSize = fit(item.label, boxWidth * (item.icon ? 0.62 : 0.86), Math.min(boxHeight * 0.36, shortSide * (isLandscape ? 0.05 : 0.065)));
      return (
        <div key={i} style={{position: 'absolute', left: x, top: y, width: boxWidth, height: boxHeight, borderRadius: Math.min(boxHeight, boxWidth) * 0.18, boxSizing: 'border-box',
          background: isCurrent ? COLORS.accentSoft : COLORS.card, border: `${isCurrent ? 3 : 2}px solid ${isCurrent ? COLORS.accent : COLORS.line}`,
          boxShadow: isCurrent ? `0 0 ${shortSide * 0.05}px rgba(${COLORS.accentRgb},0.28)` : `0 20px 60px rgba(${COLORS.shadowRgb},0.45)`,
          display: 'flex', alignItems: 'center', justifyContent: 'center', gap: boxHeight * 0.18, padding: `0 ${boxHeight * 0.2}px`,
          opacity: Math.min(1, progress * 1.4) * (isPast ? 0.5 : 1), transform: `translateY(${(1 - progress) * boxHeight * 0.25}px) scale(${0.94 + 0.06 * progress})`}}>
          {item.icon && <div style={{flex: 'none'}}><Icon name={item.icon} size={boxHeight * 0.48} at={startFrame} stroke={3} /></div>}
          <div style={{...HEADING_TEXT, fontSize, color: isCurrent ? COLORS.text : isPast ? COLORS.muted : COLORS.text, whiteSpace: 'nowrap'}}>{item.label}</div>
        </div>
      );
    });
    body = <>{lines}{boxes}</>;
  } else if (mode === 'photo') {   // ẢNH THẬT trong khung bo góc + nhãn + nguồn
    const item = items[0] || {}, progress = springIn(relativeFrame(item.at));
    const panelHeight = bodyHeight * (item.label ? 0.8 : 0.95), panelWidth = Math.min(areaWidth * 0.9, panelHeight * (item.ratio || (isLandscape ? 16 / 9 : 4 / 3))), x = (areaWidth - panelWidth) / 2;   // it.ratio: 3/4 cho chân dung
    const photoScale = 1;   // không zoom ảnh (13/11/2026 — David: bỏ zoom vào / ra)
    body = (
      <>
        <div style={{position: 'absolute', left: x, top: 0, width: panelWidth, height: panelHeight, borderRadius: shortSide * 0.035, overflow: 'hidden',
          boxShadow: `0 30px 80px rgba(${COLORS.shadowRgb},0.55), 0 0 0 3px ${COLORS.accent}55`, opacity: Math.min(1, progress * 1.3), transform: `scale(${0.92 + 0.08 * progress})`}}>
          {item.photo && <Img src={staticFile(`images/${item.photo}`)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: item.position || '50% 35%', transform: `scale(${photoScale})`}} />}
          {item.credit && <div style={{position: 'absolute', right: 12, bottom: 10, fontFamily: BODY, fontSize: shortSide * 0.016, color: 'rgba(255,255,255,0.75)',
            textShadow: `0 1px 4px rgba(${COLORS.shadowRgb},0.8)`}}>{item.credit}</div>}
        </div>
        {item.label && <div style={{position: 'absolute', left: 0, width: areaWidth, top: panelHeight + bodyHeight * 0.05, textAlign: 'center', ...HEADING_TEXT,
          fontSize: shortSide * (isLandscape ? 0.05 : 0.055), color: COLORS.text, opacity: ease(frame, relativeFrame(item.at) + 8, relativeFrame(item.at) + 16)}}>{item.label}
          {item.subtext && <span style={{color: COLORS.accent}}> · {item.subtext}</span>}</div>}
      </>
    );
  }

  const first = items.length ? relativeFrame(items[0].at) : 0;
  return (
    <AbsoluteFill style={{opacity: Math.min(ease(frame, 0, 8), fadeOut)}}>
      {surface && (useBackground().backgroundStyle ? <SceneBackground glow={false} /> : <AbsoluteFill style={{background: COLORS.background}} />)}
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% ${isLandscape ? 40 : 36}%, rgba(${COLORS.accentRgb},0.17), transparent 62%)`}} />
      <div style={{position: 'absolute', ...area}}>
        {label && <div style={{position: 'absolute', left: 0, width: areaWidth, top: 0, textAlign: 'center', ...HEADING_TEXT, fontSize: headingSize, color: COLORS.text,
          opacity: ease(frame, Math.min(first, 4), Math.min(first, 4) + 10)}}>{label}
          <div style={{width: shortSide * 0.1, height: 6, borderRadius: 3, background: COLORS.accent, margin: `${headingSize * 0.25}px auto 0`}} /></div>}
        <div style={{position: 'absolute', left: 0, top: label ? headingSize * 1.9 : 0, width: areaWidth, height: bodyHeight}}>{body}</div>
      </div>
    </AbsoluteFill>
  );
};
