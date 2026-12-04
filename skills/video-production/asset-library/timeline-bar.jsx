// THANH THỜI GIAN ở đáy — một bản cho mọi khung dựng (vị trí: brand-identity.js → tl). Hiện "đã chạy · thanh · còn m:ss".
// surface: true → dải tối mờ phía sau (video có người nói, nền sáng); podcast nền tối thì false.
import React from 'react';
import {BODY, COLORS} from './design-tokens';
import {minutesSeconds} from './brand-identity';
export const TimelineBar = ({elapsed, total, frameLayout, surface = true, prefix = null, opacity = 1}) => {
  const progress = Math.min(1, Math.max(0, elapsed / Math.max(0.001, total)));
  const label = {fontFamily: BODY, fontWeight: 600, fontSize: 24, color: surface ? COLORS.text : COLORS.muted, fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap'};
  return (
    <div style={{position: 'absolute', left: frameLayout.timeline.left, width: frameLayout.timeline.right - frameLayout.timeline.left, top: frameLayout.timeline.y, height: frameLayout.timeline.height, display: 'flex', alignItems: 'center',
      gap: 18, opacity, ...(surface ? {background: COLORS.surface, borderRadius: frameLayout.timeline.height, padding: '0 16px', boxSizing: 'border-box'} : {})}}>
      {prefix}
      <div style={label}>{minutesSeconds(elapsed)}</div>
      <div style={{position: 'relative', flex: 1, height: 8, borderRadius: 4, background: 'rgba(255,255,255,0.18)'}}>
        <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: `${progress * 100}%`, borderRadius: 4, background: COLORS.accent}} />
        <div style={{position: 'absolute', left: `${progress * 100}%`, top: 4, width: 18, height: 18, borderRadius: 9, background: COLORS.text,
          transform: 'translate(-50%, -50%)', boxShadow: `0 0 12px rgba(${COLORS.accentRgb},0.7)`}} />
      </div>
      <div style={label}>còn {minutesSeconds(Math.max(0, total - elapsed))}</div>
    </div>
  );
};
