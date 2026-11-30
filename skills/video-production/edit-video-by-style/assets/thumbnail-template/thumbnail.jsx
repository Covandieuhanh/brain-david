// ẢNH THUMBNAIL YOUTUBE 1280×720 — BẢN DỰNG BẰNG MÃ, DỰ PHÒNG khi ChatGPT lỗi hoặc vẽ mặt khác đi (khối 14).
// Kiểu ảnh bìa video ngắn Sang Huỳnh: hình thật sạch, một hộp tối bo góc gồm dòng dẫn nhỏ chữ thường (leadLine) và dòng chính chữ hẹp đậm
// in hoa màu nhấn (mainLine, tối đa năm chữ, phần đóng gói chỉ nói điều có trong video); không viền chữ đen dày, không dấu DAVID, không logo.
// props: {background: ảnh nền, position: object-position (gốc phóng), zoom: 1.0–1.4, side: 'left'|'right' (phía đặt hộp, mặt ở phía còn lại),
//         top: px từ mép trên tới hộp (trong một phần ba phía trên, không đè mặt), leadLine, mainLine, size: cỡ dòng chính (0 = tự tính), panel: nguồn quay dọc}
// Ảnh bìa podcast không mặt (image, tag) giữ mẫu riêng: PodcastThumbnail bên dưới.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import '@fontsource/barlow-condensed/vietnamese-800.css';
import '@fontsource/barlow-condensed/800.css';
import '@fontsource/be-vietnam-pro/vietnamese-600.css';
import '@fontsource/be-vietnam-pro/600.css';
import {PodcastVisual} from './podcast-visuals';
import BRAND from './brand.json';
import {COLORS} from './design-tokens';

const HEAD = '"Barlow Condensed", sans-serif';
const BODY = '"Be Vietnam Pro", sans-serif';

const useFonts = () => {
  const [renderHandle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([document.fonts.load(`800 100px ${HEAD}`, 'ĐẾN ĐÂU Ầ Ễ'), document.fonts.load(`600 30px ${BODY}`, 'đến đâu ầ ễ')])
      .then(() => continueRender(renderHandle));
  }, [renderHandle]);
};

const PodcastThumbnail = ({image, leadLine, mainLine, tag}) => {
  const line = (text, color) => text && (
    <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: Math.min(190, Math.round(720 / Math.max(text.length, 1) * 1.9)), lineHeight: 1.02,
      color, textTransform: 'uppercase', WebkitTextStroke: '14px #000', paintOrder: 'stroke fill', whiteSpace: 'nowrap'}}>{text}</div>);
  return (
    <AbsoluteFill style={{background: COLORS.background, overflow: 'hidden'}}>
      <PodcastVisual image={image} />
      <AbsoluteFill style={{background: `linear-gradient(90deg, rgba(17,17,17,0.92) 0%, rgba(17,17,17,0.55) 38%, transparent 62%)`}} />
      <div style={{position: 'absolute', top: 0, bottom: 0, left: 64, display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
        <div style={{width: 120, height: 12, borderRadius: 6, background: COLORS.accent, marginBottom: 22}} />
        {line(leadLine, COLORS.text)}{line(mainLine, COLORS.accent)}
      </div>
      <div style={{position: 'absolute', top: 36, left: 64, display: 'flex', alignItems: 'center', gap: 12}}>
        <div style={{width: 14, height: 14, borderRadius: 7, background: COLORS.accent}} />
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 40, letterSpacing: 3, color: COLORS.text}}>{tag ? `${BRAND.name} · ${tag}` : BRAND.name}</div>
      </div>
    </AbsoluteFill>
  );
};

export const Thumbnail = ({background, position = '0% 30%', zoom = 1.2, side = 'left', top = 90, leadLine = '', mainLine = '', size = 0, panel = false, image = '', tag = ''}) => {
  useFonts();
  if (image) return <PodcastThumbnail image={image} leadLine={leadLine} mainLine={mainLine} tag={tag} />;
  const onLeft = side === 'left';
  const headlineSize = size || Math.min(130, Math.round(600 / Math.max(mainLine.length, 1) * 1.9));
  return (
    <AbsoluteFill style={{background: COLORS.background, overflow: 'hidden'}}>
      {/* panel (nguồn quay dọc): ảnh chiếm 60% phía đối diện hộp, mép mờ dần */}
      <div style={{position: 'absolute', top: 0, bottom: 0, width: panel ? '60%' : '100%', [onLeft ? 'right' : 'left']: 0, overflow: 'hidden',
        ...(panel ? {WebkitMaskImage: `linear-gradient(${onLeft ? 90 : 270}deg, transparent 0%, #000 22%)`} : {})}}>
        <Img src={staticFile(background)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: position,
          transform: `scale(${zoom})`, transformOrigin: position, filter: 'contrast(1.06) saturate(1.08)'}} />
      </div>
      <AbsoluteFill style={{background: `linear-gradient(${onLeft ? 90 : 270}deg, rgba(17,17,17,0.55) 0%, rgba(17,17,17,0.18) 42%, transparent 60%)`}} />
      <div style={{position: 'absolute', top, [onLeft ? 'left' : 'right']: 40, background: 'rgba(17,17,17,0.86)', border: `2px solid ${COLORS.line}`,
        borderRadius: 22, padding: '20px 34px 18px', boxShadow: '0 18px 50px rgba(0,0,0,0.45)',
        display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center'}}>
        {leadLine && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 38, color: COLORS.text, lineHeight: 1.2, marginBottom: 2}}>{leadLine}</div>}
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: headlineSize, lineHeight: 1.0, color: COLORS.accent, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>{mainLine}</div>
      </div>
    </AbsoluteFill>
  );
};
