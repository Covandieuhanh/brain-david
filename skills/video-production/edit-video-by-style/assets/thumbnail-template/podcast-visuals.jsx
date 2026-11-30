// NỀN + HÌNH ẢNH BÌA PODCAST KHÔNG MẶT (khối 14, David duyệt 2026-11-06, mẫu: standard-samples/thumbnail-podcast/standard.jpg).
// Nền hoạ tiết: lưới chấm mờ + quầng cam + sóng âm mờ ở đáy. Một hình đại diện cho ý của tập, KHÔNG chữ, không lộ các bước giải pháp.
// image: 'list' (hình riêng) hoặc tên bất kỳ trong ICONS của thư viện hình (puzzle, target, people, tree, mountain, ...).
import React from 'react';
import {Icon} from './icons';

const ACCENT = '#FF7A45';
const CENTER_X = 945, CENTER_Y = 372;

const Bars = () => Array.from({length: 64}, (_, i) => {
  const height = 14 + 70 * Math.abs(Math.sin(i * 0.55) * Math.cos(i * 0.17));
  return <rect key={i} x={20 + i * 20} y={640 - height / 2} width={9} height={height} rx={4.5} fill={ACCENT} opacity={0.13} />;
});

const Line = ({y, width, checked}) => (
  <g>
    <circle cx={CENTER_X - 95} cy={y} r={24} fill={checked ? ACCENT : 'none'} stroke={ACCENT} strokeWidth={7} />
    {checked && <path d={`M${CENTER_X - 107} ${y} l9 10 l17 -21`} fill="none" stroke="#0D0D10" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />}
    <rect x={CENTER_X - 52} y={y - 7} width={width} height={14} rx={7} fill={ACCENT} />
  </g>
);

// Hai dòng đã tích, một dòng còn trống: gợi "vẫn còn điều chưa tìm ra", không lộ nội dung danh sách.
const Checklist = () => (
  <g>
    <g filter="url(#glow)">
      <rect x={CENTER_X - 140} y={CENTER_Y - 165} width={280} height={340} rx={30} fill="#17120F" stroke={ACCENT} strokeWidth={10} />
      <rect x={CENTER_X - 60} y={CENTER_Y - 192} width={120} height={54} rx={16} fill="#17120F" stroke={ACCENT} strokeWidth={10} />
    </g>
    <Line y={CENTER_Y - 70} width={160} checked />
    <Line y={CENTER_Y + 15} width={125} checked />
    <Line y={CENTER_Y + 100} width={145} />
  </g>
);

export const PodcastVisual = ({image}) => (
  <div style={{position: 'absolute', inset: 0, filter: 'saturate(1.25) contrast(1.12) brightness(1.04)'}}>
    <svg width={1280} height={720} viewBox="0 0 1280 720" style={{position: 'absolute', inset: 0}}>
      <defs>
        <radialGradient id="halo" cx={CENTER_X / 1280} cy={CENTER_Y / 720} r={0.55}>
          <stop offset={0} stopColor={ACCENT} stopOpacity={0.34} />
          <stop offset={0.6} stopColor={ACCENT} stopOpacity={0.07} />
          <stop offset={1} stopColor={ACCENT} stopOpacity={0} />
        </radialGradient>
        <pattern id="dots" width={32} height={32} patternUnits="userSpaceOnUse">
          <circle cx={4} cy={4} r={2.2} fill="#fff" opacity={0.09} />
        </pattern>
        <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
          <feGaussianBlur stdDeviation={9} result="blurred" />
          <feMerge><feMergeNode in="blurred" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
      </defs>
      <rect width={1280} height={720} fill="#0D0D10" />
      <rect width={1280} height={720} fill="url(#dots)" />
      <rect width={1280} height={720} fill="url(#halo)" />
      <Bars />
      <circle cx={CENTER_X} cy={CENTER_Y} r={262} fill="none" stroke={ACCENT} strokeOpacity={0.35} strokeWidth={3} strokeDasharray="20 16" />
      {image === 'list' && <Checklist />}
    </svg>
    {image !== 'list' && (
      <div style={{position: 'absolute', left: CENTER_X - 200, top: CENTER_Y - 200, filter: 'drop-shadow(0 0 14px rgba(255,122,69,0.75))'}}>
        <Icon name={image} size={400} at={-1000} stroke={3.4} />
      </div>
    )}
  </div>
);
