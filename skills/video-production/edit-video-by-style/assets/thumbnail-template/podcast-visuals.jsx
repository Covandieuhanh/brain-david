// NỀN + HÌNH ẢNH BÌA PODCAST KHÔNG MẶT (khối 14, David duyệt 2026-11-06, mẫu: standard-samples/thumbnail-podcast/standard.jpg).
// Nền hoạ tiết: lưới chấm mờ + quầng cam + sóng âm mờ ở đáy. Một hình đại diện cho ý của tập, KHÔNG chữ, không lộ các bước giải pháp.
// image: 'list' (hình riêng) hoặc tên bất kỳ trong ICONS của thư viện hình (puzzle, target, people, tree, mountain, ...).
// vertical: true thì vẽ trên khung dọc 1080×1920, hình đặt giữa vùng an toàn (dưới hộp chữ, trên khoảng 25 phần trăm phía dưới).
import React from 'react';
import {Icon} from './icons';
import {COLORS} from './design-tokens';   // màu nhấn lấy từ bộ nhận diện chung

const ACCENT = COLORS.accent;
const HORIZONTAL_LAYOUT = {width: 1280, height: 720, centerX: 945, centerY: 372, barsY: 640, scale: 1};
const VERTICAL_LAYOUT = {width: 1080, height: 1920, centerX: 540, centerY: 1060, barsY: 1700, scale: 1.25};

const Bars = ({width, barsY}) => Array.from({length: Math.floor((width - 20) / 20)}, (_, index) => {
  const height = 14 + 70 * Math.abs(Math.sin(index * 0.55) * Math.cos(index * 0.17));
  return <rect key={index} x={20 + index * 20} y={barsY - height / 2} width={9} height={height} rx={4.5} fill={ACCENT} opacity={0.13} />;
});

const Line = ({centerX, y, width, checked}) => (
  <g>
    <circle cx={centerX - 95} cy={y} r={24} fill={checked ? ACCENT : 'none'} stroke={ACCENT} strokeWidth={7} />
    {checked && <path d={`M${centerX - 107} ${y} l9 10 l17 -21`} fill="none" stroke="#0D0D10" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />}
    <rect x={centerX - 52} y={y - 7} width={width} height={14} rx={7} fill={ACCENT} />
  </g>
);

// Hai dòng đã tích, một dòng còn trống: gợi "vẫn còn điều chưa tìm ra", không lộ nội dung danh sách.
const Checklist = ({centerX, centerY, scale}) => (
  <g transform={`translate(${centerX} ${centerY}) scale(${scale}) translate(${-centerX} ${-centerY})`}>
    <g filter="url(#glow)">
      <rect x={centerX - 140} y={centerY - 165} width={280} height={340} rx={30} fill="#17120F" stroke={ACCENT} strokeWidth={10} />
      <rect x={centerX - 60} y={centerY - 192} width={120} height={54} rx={16} fill="#17120F" stroke={ACCENT} strokeWidth={10} />
    </g>
    <Line centerX={centerX} y={centerY - 70} width={160} checked />
    <Line centerX={centerX} y={centerY + 15} width={125} checked />
    <Line centerX={centerX} y={centerY + 100} width={145} />
  </g>
);

export const PodcastVisual = ({image, vertical = false}) => {
  const {width, height, centerX, centerY, barsY, scale} = vertical ? VERTICAL_LAYOUT : HORIZONTAL_LAYOUT;
  const iconSize = Math.round(400 * scale);
  return (
  <div style={{position: 'absolute', inset: 0, filter: 'saturate(1.25) contrast(1.12) brightness(1.04)'}}>
    <svg width={width} height={height} viewBox={`0 0 ${width} ${height}`} style={{position: 'absolute', inset: 0}}>
      <defs>
        <radialGradient id="halo" cx={centerX / width} cy={centerY / height} r={vertical ? 0.4 : 0.55}>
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
      <rect width={width} height={height} fill="#0D0D10" />
      <rect width={width} height={height} fill="url(#dots)" />
      <rect width={width} height={height} fill="url(#halo)" />
      <Bars width={width} barsY={barsY} />
      <circle cx={centerX} cy={centerY} r={Math.round(262 * scale)} fill="none" stroke={ACCENT} strokeOpacity={0.35} strokeWidth={3} strokeDasharray="20 16" />
      {image === 'list' && <Checklist centerX={centerX} centerY={centerY} scale={scale} />}
    </svg>
    {image !== 'list' && (
      <div style={{position: 'absolute', left: centerX - iconSize / 2, top: centerY - iconSize / 2, filter: `drop-shadow(0 0 14px rgba(${COLORS.accentRgb},0.75))`}}>
        <Icon name={image} size={iconSize} at={-1000} stroke={3.4} />
      </div>
    )}
  </div>
  );
};
