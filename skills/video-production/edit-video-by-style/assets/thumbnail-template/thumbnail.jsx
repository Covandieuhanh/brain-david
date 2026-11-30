// ẢNH THUMBNAIL YOUTUBE 1280×720 — BẢN DỰNG BẰNG MÃ, DỰ PHÒNG khi ChatGPT lỗi hoặc vẽ mặt khác đi (khối 14).
// Kiểu ảnh bìa video ngắn Sang Huỳnh: hình thật sạch, một hộp tối bo góc gồm dòng dẫn nhỏ chữ thường (l1) và dòng chính chữ hẹp đậm
// in hoa màu nhấn (l2, tối đa năm chữ, phần đóng gói chỉ nói điều có trong video); không viền chữ đen dày, không dấu DAVID, không logo.
// props: {bg, pos: object-position (gốc phóng), zoom: 1.0–1.4, side: 'left'|'right' (phía đặt hộp, mặt ở phía còn lại),
//         top: px từ mép trên tới hộp (trong một phần ba phía trên, không đè mặt), l1, l2, size: cỡ dòng chính (0 = tự tính), panel: nguồn quay dọc}
// Ảnh bìa podcast không mặt (hinh, tag) giữ mẫu riêng: PodcastThumb bên dưới.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import '@fontsource/barlow-condensed/vietnamese-800.css';
import '@fontsource/barlow-condensed/800.css';
import '@fontsource/be-vietnam-pro/vietnamese-600.css';
import '@fontsource/be-vietnam-pro/600.css';
import {HinhPodcast} from './podcast-visuals';
import BRAND from './brand.json';
import {C} from './design-tokens';

const HEAD = '"Barlow Condensed", sans-serif';
const BODY = '"Be Vietnam Pro", sans-serif';

const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([document.fonts.load(`800 100px ${HEAD}`, 'ĐẾN ĐÂU Ầ Ễ'), document.fonts.load(`600 30px ${BODY}`, 'đến đâu ầ ễ')])
      .then(() => continueRender(h));
  }, [h]);
};

const PodcastThumb = ({hinh, l1, l2, tag}) => {
  const line = (t, color) => t && (
    <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: Math.min(190, Math.round(720 / Math.max(t.length, 1) * 1.9)), lineHeight: 1.02,
      color, textTransform: 'uppercase', WebkitTextStroke: '14px #000', paintOrder: 'stroke fill', whiteSpace: 'nowrap'}}>{t}</div>);
  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
      <HinhPodcast hinh={hinh} />
      <AbsoluteFill style={{background: `linear-gradient(90deg, rgba(17,17,17,0.92) 0%, rgba(17,17,17,0.55) 38%, transparent 62%)`}} />
      <div style={{position: 'absolute', top: 0, bottom: 0, left: 64, display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
        <div style={{width: 120, height: 12, borderRadius: 6, background: C.accent, marginBottom: 22}} />
        {line(l1, C.text)}{line(l2, C.accent)}
      </div>
      <div style={{position: 'absolute', top: 36, left: 64, display: 'flex', alignItems: 'center', gap: 12}}>
        <div style={{width: 14, height: 14, borderRadius: 7, background: C.accent}} />
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 40, letterSpacing: 3, color: C.text}}>{tag ? `${BRAND.name} · ${tag}` : BRAND.name}</div>
      </div>
    </AbsoluteFill>
  );
};

export const Thumb = ({bg, pos = '0% 30%', zoom = 1.2, side = 'left', top = 90, l1 = '', l2 = '', size = 0, panel = false, hinh = '', tag = ''}) => {
  useFonts();
  if (hinh) return <PodcastThumb hinh={hinh} l1={l1} l2={l2} tag={tag} />;
  const L = side === 'left';
  const fs = size || Math.min(130, Math.round(600 / Math.max(l2.length, 1) * 1.9));
  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
      {/* panel (nguồn quay dọc): ảnh chiếm 60% phía đối diện hộp, mép mờ dần */}
      <div style={{position: 'absolute', top: 0, bottom: 0, width: panel ? '60%' : '100%', [L ? 'right' : 'left']: 0, overflow: 'hidden',
        ...(panel ? {WebkitMaskImage: `linear-gradient(${L ? 90 : 270}deg, transparent 0%, #000 22%)`} : {})}}>
        <Img src={staticFile(bg)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos,
          transform: `scale(${zoom})`, transformOrigin: pos, filter: 'contrast(1.06) saturate(1.08)'}} />
      </div>
      <AbsoluteFill style={{background: `linear-gradient(${L ? 90 : 270}deg, rgba(17,17,17,0.55) 0%, rgba(17,17,17,0.18) 42%, transparent 60%)`}} />
      <div style={{position: 'absolute', top, [L ? 'left' : 'right']: 40, background: 'rgba(17,17,17,0.86)', border: `2px solid ${C.line}`,
        borderRadius: 22, padding: '20px 34px 18px', boxShadow: '0 18px 50px rgba(0,0,0,0.45)',
        display: 'flex', flexDirection: 'column', alignItems: 'center', textAlign: 'center'}}>
        {l1 && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 38, color: C.text, lineHeight: 1.2, marginBottom: 2}}>{l1}</div>}
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: fs, lineHeight: 1.0, color: C.accent, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>{l2}</div>
      </div>
    </AbsoluteFill>
  );
};
