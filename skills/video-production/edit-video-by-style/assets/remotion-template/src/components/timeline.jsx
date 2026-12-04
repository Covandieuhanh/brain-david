// Thanh thời gian (podcast): đáy vùng an toàn, cho người xem biết video còn bao lâu. Vẽ cùng lớp phụ đề (trên cùng).
// HIGHLIGHT (highlights.js có dữ liệu — skill cut-highlights): thanh của CẢ tập gốc — các đoạn được trích tô cam mờ, phần
// đã phát cam đậm, chấm ở vị trí đang phát trong tập gốc (lướt nhanh qua khoảng tua), mốc "3:45 · 7:32".
import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import HIGHLIGHTS from '../highlights.js';
import {BODY, COLORS} from '../theme';
import {IS_PODCAST, PODCAST_FRAME, PODCAST_FRAME_WIDTH} from '../podcast-frame';
import {STAGE} from '../scenes';
import {TimelineBar} from '../library/timeline-bar';

const minutesSeconds = (totalSeconds) => `${Math.floor(totalSeconds / 60)}:${String(Math.floor(totalSeconds % 60)).padStart(2, '0')}`;

// mốc trong tập gốc tại giây t của dự án này
const sourceTimeAt = (seconds) => {
  const jump = HIGHLIGHTS.jumps.find((x) => seconds >= x.at && seconds < x.at + x.duration);
  if (jump) { const progress = (seconds - jump.at) / jump.duration; const eased = progress * progress * (3 - 2 * progress); return jump.sourceFrom + (jump.sourceTo - jump.sourceFrom) * eased; }
  let segment = HIGHLIGHTS.segments[0];
  for (const x of HIGHLIGHTS.segments) if (seconds >= x.clipStart) segment = x;
  return Math.min(segment.sourceEnd, segment.sourceStart + Math.max(0, seconds - segment.clipStart));
};

export const Timeline = () => {
  const frame = useCurrentFrame();
  const {durationInFrames: totalFrames, fps} = useVideoConfig();
  const label = {fontFamily: BODY, fontWeight: 600, fontSize: 24, color: COLORS.muted, fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap'};
  const box = {position: 'absolute', left: PODCAST_FRAME.left, width: PODCAST_FRAME_WIDTH, top: PODCAST_FRAME.timeline.y, height: PODCAST_FRAME.timeline.height, display: 'flex', alignItems: 'center', gap: 18};
  const track = {position: 'relative', flex: 1, height: 8, borderRadius: 4, background: 'rgba(255,255,255,0.18)'};
  const dot = (progress) => <div style={{position: 'absolute', left: `${progress * 100}%`, top: 4, width: 18, height: 18, borderRadius: 9, background: COLORS.text,
    transform: 'translate(-50%, -50%)', boxShadow: `0 0 12px rgba(${COLORS.accentRgb},0.7)`}} />;
  if (HIGHLIGHTS && HIGHLIGHTS.bar !== false) {   // bar: false (mặc định từ 2026-11-04) → thanh thường của clip
    const seconds = frame / fps, sourceDuration = HIGHLIGHTS.sourceDuration, now = sourceTimeAt(seconds);
    const bar = (start, width, opacity) => <div style={{position: 'absolute', left: `${start / sourceDuration * 100}%`, width: `${width / sourceDuration * 100}%`, top: 0, bottom: 0,
      borderRadius: 4, background: COLORS.accent, opacity}} />;
    // video người nói: nền hình sáng (trời, tường) làm thanh + mốc khó đọc → dải nền tối mờ phía sau
    const plate = IS_PODCAST ? {} : {background: COLORS.surface, borderRadius: PODCAST_FRAME.timeline.height, padding: '0 16px', boxSizing: 'border-box'};
    return (
      <div style={{...box, ...plate}}>
        <div style={{...label, color: COLORS.text}}>{minutesSeconds(now)}</div>
        <div style={track}>
          {HIGHLIGHTS.segments.map((segment, i) => (
            <React.Fragment key={i}>
              {bar(segment.sourceStart, segment.sourceEnd - segment.sourceStart, 0.35)}
              {seconds >= segment.clipStart && bar(segment.sourceStart, Math.max(0, Math.min(segment.sourceEnd, now) - segment.sourceStart), 1)}
            </React.Fragment>
          ))}
          {dot(now / sourceDuration)}
        </div>
        <div style={{...label, color: IS_PODCAST ? COLORS.muted : COLORS.text}}>{minutesSeconds(sourceDuration)}</div>
      </div>
    );
  }
  const episode = STAGE && STAGE.episode;   // số tập + ngày (2026-11-05, kiểu "đài phát thanh" Hieu Nguyen): {number, date}
  const prefix = episode && (episode.number != null || episode.date) ? <div style={{...label, color: COLORS.accent, fontWeight: 800}}>{episode.number != null ? `TẬP ${episode.number}` : ''}{episode.date ? <span style={{color: COLORS.muted, fontWeight: 600}}>{episode.number != null ? ' · ' : ''}{episode.date}</span> : null}</div> : null;
  // thanh thường = thành phần chung của mọi khung dựng (asset-library/timeline-bar.jsx); vị trí theo PF (= brand-identity.js)
  return <TimelineBar elapsed={frame / fps} total={(totalFrames - 1) / fps} frameLayout={{timeline: {left: PODCAST_FRAME.left, right: PODCAST_FRAME.right, y: PODCAST_FRAME.timeline.y, height: PODCAST_FRAME.timeline.height}}} surface={!IS_PODCAST} prefix={prefix} />;
};
