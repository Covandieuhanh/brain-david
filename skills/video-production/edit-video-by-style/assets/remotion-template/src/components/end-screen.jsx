// THẺ CUỐI (highlight podcast — skill cut-highlights, người dùng chốt 2026-11-03): ~1,8 s ghép SAU video (export-final.py),
// dẫn về bản đầy đủ kiểu thẻ cuối Have A Sip. "Bản đầy đủ trên kênh …" + tên tập gốc + tên người nói — không nút phát, không câu tự viết (08/11).
// Dữ liệu: highlights.js → endcard {title?, speaker?}; thiếu thì lấy STAGE.title / STAGE.speakers (tên tập, người nói của bản gốc).
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {BODY, COLORS, HEAD, ease, popSpring} from '../theme';
import {STAGE} from '../scenes';
import HIGHLIGHTS from '../highlights.js';
import project from '../projects.js';
import BRAND from '../library/brand.json';
import {IS_LANDSCAPE, PODCAST_FRAME, PODCAST_FRAME_WIDTH} from '../podcast-frame';
import {YoutubeEndScreen} from '../library/youtube-end-screen';
import {EndCardBody} from '../library/end-screen-body';   // ruột thẻ cuối dùng chung (khối 08)
import {secondsToFrames} from '../scenes';

export const EndCard = () => {
  const frame = useCurrentFrame();
  // thẻ cuối NHẬN DIỆN (không phải highlight): chủ đề + tên kênh, không nút phát (người dùng chốt 2026-11-04)
  const brandOnly = !(HIGHLIGHTS && HIGHLIGHTS.endCard);
  const endCardData = (HIGHLIGHTS && HIGHLIGHTS.endCard) || {};
  const title = endCardData.title || project.topic || (STAGE && STAGE.title) || '';
  const speaker = brandOnly ? BRAND.name : endCardData.speaker || ((STAGE && STAGE.speakers) || []).filter((speakerEntry) => speakerEntry && speakerEntry.name).map((speakerEntry) => speakerEntry.name).join(' · ');
  const cardSpring = popSpring(frame, 0, {damping: 15, stiffness: 160, mass: 0.7});
  const barSpring = popSpring(frame, 6, {damping: 10, stiffness: 220, mass: 0.6});
  const barCount = IS_LANDSCAPE ? 56 : 32, gap = 10, barWidth = (PODCAST_FRAME_WIDTH - gap * (barCount - 1)) / barCount;
  const size = ((titleLength) => titleLength <= 24 ? (IS_LANDSCAPE ? 150 : 120) : titleLength <= 44 ? (IS_LANDSCAPE ? 120 : 96) : (IS_LANDSCAPE ? 96 : 78))(title.length);
  // Màn kết YouTube (project.youtubeEndSeconds = 15–20 s, chỉ video đăng YouTube > 3 phút): thẻ nhận diện như cũ rồi chuyển sang khung chừa chỗ
  // 2 video + nút đăng ký (youtube-end-screen.jsx). Highlight / video ngắn không dùng.
  const showYoutubeEndScreen = brandOnly && project.youtubeEndSeconds > 5;
  // PO-6: lịch phát David đưa (project.schedule hoặc STAGE.schedule, vd 'Tập mới mỗi thứ 6') — không tự đặt
  const schedule = (!brandOnly && endCardData.schedule) || project.schedule || (STAGE && STAGE.schedule) || '';
  if (showYoutubeEndScreen && frame >= secondsToFrames(BRAND.endCardDuration)) return <YoutubeEndScreen name={BRAND.name} topic={title} schedule={schedule} start={secondsToFrames(BRAND.endCardDuration)} />;
  return (
    <AbsoluteFill style={{background: COLORS.background}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% ${IS_LANDSCAPE ? '42%' : '40%'}, rgba(255,122,69,0.28), transparent 58%)`}} />
      <div style={{position: 'absolute', left: PODCAST_FRAME.left, width: PODCAST_FRAME_WIDTH, top: IS_LANDSCAPE ? 180 : 560, display: 'flex', flexDirection: 'column',
        alignItems: 'center', gap: IS_LANDSCAPE ? 36 : 44, transform: `translateY(${(1 - cardSpring) * 60}px)`, opacity: ease(frame, 0, 6)}}>
        <EndCardBody channel={endCardData.channel || ''} title={title} speaker={speaker} play={!brandOnly} schedule={schedule} big={IS_LANDSCAPE ? 150 : 120} gap={IS_LANDSCAPE ? 36 : 44} />
      </div>
      {/* sóng âm lặng dần — nối mạch với sân khấu podcast (chỉ podcast) */}
      {project.podcast && <div style={{position: 'absolute', left: PODCAST_FRAME.left, width: PODCAST_FRAME_WIDTH, top: IS_LANDSCAPE ? 900 : 1380, height: 90, display: 'flex', alignItems: 'center', gap}}>
        {Array.from({length: barCount}, (_, i) => {
          const barHeight = 10 + 70 * Math.abs(Math.sin(i * 0.7 + frame / 5)) * Math.max(0.08, 1 - frame / 50);
          return <div key={i} style={{width: barWidth, height: barHeight, borderRadius: barWidth, background: COLORS.accent, opacity: 0.55}} />;
        })}
      </div>}
    </AbsoluteFill>
  );
};
