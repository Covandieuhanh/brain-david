// Sân khấu nền cho video PODCAST (không có hình gốc) — chạy suốt video, nền đặc, render một lần thành source-video.mp4.
// Dọc 1080×1920 hoặc NGANG 1920×1080 thiết kế toàn khung (podcast-frame.js). Thanh thời gian + phụ đề ở lớp captions (trên cùng).
// Trên: tên chương trình (nếu người dùng đưa) + tên tập (trích lời). Giữa: ý đang bàn (TOPICS, trích lời) — tự ẩn khi có lớp phủ.
// Dưới: sóng âm theo giọng thật (audio-envelope.js), màu theo người đang nói; tên người nói CHỈ hiện khi biết tên (lời nói/người dùng
// đưa) — không tự đặt nhãn kiểu "Người dẫn". Ngang: thêm vòng sóng phát theo giọng ở bên phải.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, ease, popSpring} from '../theme';
import {SCENES, STAGE, TOPICS, secondsToFrames} from '../scenes';
import {FULL} from '../layout';
import {IS_LANDSCAPE, PODCAST_FRAME, PODCAST_FRAME_WIDTH, VIETNAMESE_LINE_METRICS} from '../podcast-frame';
import SPEAKERS from '../speakers.js';
import HIGHLIGHTS from '../highlights.js';
import ENVELOPE from '../audio-envelope.js';
import {BrandMark} from './overlay';

const SPEAKER_COLORS = [COLORS.accent, COLORS.good];   // màu người 0, người 1
const STAGE_LAYOUT = IS_LANDSCAPE ? {
  headTop: 70, titleSize: 38, titleWidth: 1240,
  topic: {top: 290, width: 1080, max: 118}, wave: {top: 690, height: 105, count: 96}, ring: {x: 1560, y: 400, radius: 120}, map: {top: 598, size: 22, maxTopic: 92},
} : {
  headTop: 226, titleSize: 36, titleWidth: PODCAST_FRAME_WIDTH,
  topic: {top: 560, width: PODCAST_FRAME_WIDTH, max: 104}, chips: {top: 1030}, wave: {top: 1145, height: 100, count: 44}, map: {top: 900, size: 24, maxTopic: 92},
};

const last = (list, frame, key = 'at') => {
  let i = -1;
  list.forEach((x, index) => { if (frame >= secondsToFrames(x[key])) i = index; });
  return i;
};

const useLevel = (frame) => {
  const {fps} = useVideoConfig();
  const levels = ENVELOPE.values || [];
  const index = Math.round(frame * (ENVELOPE.fps || 30) / fps);
  return (offset = 0) => levels[Math.min(levels.length - 1, Math.max(0, index + offset))] || 0;
};

const Bars = ({frame, color, isActive}) => {
  const level = useLevel(frame);
  const {count, top, height} = STAGE_LAYOUT.wave;
  const gap = IS_LANDSCAPE ? 8 : 6, barWidth = (PODCAST_FRAME_WIDTH - gap * (count - 1)) / count;
  return (
    <div style={{position: 'absolute', left: PODCAST_FRAME.left, top, width: PODCAST_FRAME_WIDTH, height, display: 'flex', alignItems: 'center', gap}}>
      {Array.from({length: count}).map((_, i) => {
        // mỗi cột lấy độ lớn tiếng lệch vài khung + hình chuông ở giữa → sóng "chạy" theo giọng, không giật
        const bell = 0.35 + 0.65 * Math.sin(Math.PI * (i + 0.5) / count);
        const jitter = 0.6 + 0.4 * Math.abs(Math.sin(i * 12.9898 + frame * 0.21));
        const loudness = Math.min(1, level(-Math.abs(i - count / 2) % 6) * bell * jitter * 0.95);
        return <div key={i} style={{width: barWidth, height: Math.max(6, loudness * height), borderRadius: barWidth / 2,
          background: isActive ? color : COLORS.dim, opacity: isActive ? 0.55 + 0.45 * loudness : 0.5}} />;
      })}
    </div>
  );
};

// Ngang: vòng tròn đồng tâm phát theo giọng (lấp khoảng phải, khung không bao giờ đứng yên)
const Ring = ({frame, color, isActive}) => {
  const level = useLevel(frame);
  const {x, y, radius} = STAGE_LAYOUT.ring;
  const loudness = level();
  return (
    <>
      {[0, 1, 2].map((i) => {
        const phase = ((frame / 45 + i / 3) % 1);
        return <div key={i} style={{position: 'absolute', left: x, top: y, width: radius * 2, height: radius * 2, borderRadius: radius,
          border: `3px solid ${isActive ? color : COLORS.dim}`, opacity: (1 - phase) * (isActive ? 0.5 : 0.2),
          transform: `translate(-50%, -50%) scale(${0.7 + phase * 0.9})`}} />;
      })}
      <div style={{position: 'absolute', left: x, top: y, width: radius * 1.1, height: radius * 1.1, borderRadius: radius,
        background: isActive ? color : COLORS.dim, opacity: 0.9, transform: `translate(-50%, -50%) scale(${0.85 + 0.25 * loudness})`,
        boxShadow: isActive ? `0 0 ${60 + 60 * loudness}px ${color}88` : 'none', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <svg width={radius * 0.55} height={radius * 0.55} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
          <rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" />
        </svg>
      </div>
    </>
  );
};

export const Stage = () => {
  const frame = useCurrentFrame();
  const {show = '', title = '', speakers = []} = STAGE || {};
  const turns = SPEAKERS.turns || [];
  const turnIndex = last(turns, frame, 'start');
  const now = turnIndex >= 0 && frame < secondsToFrames(turns[turnIndex].end) + 6 ? turns[turnIndex].speaker : -1;   // ai đang nói (−1: lặng)
  const color = SPEAKER_COLORS[Math.max(0, now) % SPEAKER_COLORS.length];
  const named = speakers.filter((speaker) => speaker && speaker.name);
  // Ý đang bàn: ẩn khi lớp phủ (thẻ, chữ to, hook) chiếm vùng giữa
  const busy = SCENES.some((scene) => !FULL.has(scene.type) && frame >= secondsToFrames(scene.start) - 6 && frame < secondsToFrames(scene.end) + 6);
  const topicIndex = last(TOPICS || [], frame);
  const currentTopic = topicIndex >= 0 ? TOPICS[topicIndex] : null;
  const topicEnter = currentTopic ? popSpring(frame, secondsToFrames(currentTopic.at)) : 0;
  // BẢN ĐỒ CHƯƠNG TÍCH LUỸ (David duyệt 2026-11-05, học Hieu Nguyen: người xem luôn biết mình đang ở đâu): ≥ 3 TOPICS → mỗi phần thêm
  // một thẻ số + tên phần dưới ý đang bàn; 5,5 s trước màn chốt hiện cả bản đồ làm TÓM TẮT (thay ý đang bàn). STAGE.map = false để tắt.
  const {durationInFrames: totalFrames, fps} = useVideoConfig();
  const showChapterMap = (TOPICS || []).length >= 3 && totalFrames / fps > 300 && !(STAGE && STAGE.map === false);   // chỉ tập dài > 5 phút (ít mà sâu)
  const callToActionStart = (SCENES.find((scene) => scene.type === 'callToAction') || {}).start;
  const recap = showChapterMap && callToActionStart != null && frame >= secondsToFrames(callToActionStart - 5.5) && frame < secondsToFrames(callToActionStart) ? ease(frame, secondsToFrames(callToActionStart - 5.5), secondsToFrames(callToActionStart - 5.5) + 10) : 0;
  const topicSize = currentTopic ? Math.min(showChapterMap ? STAGE_LAYOUT.map.maxTopic : STAGE_LAYOUT.topic.max, Math.floor(STAGE_LAYOUT.topic.width / (Math.max(...currentTopic.text.split('\n').map((line) => line.length)) * 0.46))) : 0;
  const drift = Math.sin(frame / 240) * 8;
  const backgrounds = Array.isArray(STAGE && STAGE.background) ? STAGE.background : [];
  const currentBackground = backgrounds.filter((background) => frame >= secondsToFrames(background.at || 0)).pop() || null;
  // THẺ CHƯƠNG (PO-1): 3 s đầu mỗi ý lớn hiện "PHẦN n" trên ý đang bàn (đánh số theo TOPICS)
  const chapterLabelOpacity = currentTopic ? ease(frame, secondsToFrames(currentTopic.at), secondsToFrames(currentTopic.at) + 8) * (1 - ease(frame, secondsToFrames(currentTopic.at) + secondsToFrames(3), secondsToFrames(currentTopic.at) + secondsToFrames(3.6))) : 0;
  return (
    <AbsoluteFill style={{background: COLORS.background}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at ${(IS_LANDSCAPE ? 35 : 45) + drift}% ${(IS_LANDSCAPE ? 40 : 36) - drift / 2}%, rgba(${COLORS.accentRgb},0.16), transparent 58%)`}} />
      {/* NỀN "LẮNG" (David duyệt 2026-11-04, học VOV / Tu Thân / Minh Niệm radio): STAGE.background = [{at, src}] ảnh/tranh trong public/
          (chỉ tranh/ảnh có giấy phép hoặc David đưa) — chuyển động rất chậm (Ken Burns), phủ tối để chữ đọc rõ; không có thì lưới tối như cũ */}
      {currentBackground ? <AbsoluteFill>
        <Img src={staticFile(currentBackground.src)} style={{width: '100%', height: '100%', objectFit: 'cover',
          transform: `scale(${1.04 + Math.min(0.1, ((frame - secondsToFrames(currentBackground.at || 0)) / fps) * 0.0016)})`, transformOrigin: '50% 40%'}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(13,13,16,0.55), rgba(13,13,16,0.78))'}} />
      </AbsoluteFill>
      : <AbsoluteFill style={{backgroundImage: `linear-gradient(${COLORS.line} 2px, transparent 2px), linear-gradient(90deg, ${COLORS.line} 2px, transparent 2px)`,
        backgroundSize: '120px 120px', backgroundPosition: `0 ${(frame * 0.3) % 120}px`, opacity: 0.3,
        maskImage: 'radial-gradient(circle at 50% 42%, black, transparent 75%)'}} />}
      {/* Tên chương trình (nếu có) + tên tập */}
      <div style={{position: 'absolute', left: PODCAST_FRAME.left, top: STAGE_LAYOUT.headTop, width: STAGE_LAYOUT.titleWidth}}>
        {/* dấu kênh chung ● DAVID │ tên chương trình (thay ô tên chương trình cũ — nhận diện 4 loại video, 2026-11-04) */}
        <BrandMark topic={show} style={{marginBottom: 16}} />
        {title && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: STAGE_LAYOUT.titleSize, lineHeight: 1.25, color: COLORS.text,
          textWrap: 'balance'}}>{title}</div>}
      </div>
      {/* Ý đang bàn */}
      {currentTopic && (
        <div style={{position: 'absolute', left: PODCAST_FRAME.left, width: STAGE_LAYOUT.topic.width, top: STAGE_LAYOUT.topic.top, opacity: busy || recap || (HIGHLIGHTS && HIGHLIGHTS.speechAsGraphic) ? 0 : 1}}>
          {(TOPICS || []).length > 1 && <div style={{position: 'absolute', top: -topicSize * 0.75, fontFamily: HEAD, fontWeight: 800,
            fontSize: Math.round(topicSize * 0.42), letterSpacing: 4, color: COLORS.accent, opacity: chapterLabelOpacity}}>PHẦN {topicIndex + 1}</div>}
          <div style={{overflow: 'hidden', paddingTop: topicSize * VIETNAMESE_LINE_METRICS.top, marginTop: -topicSize * VIETNAMESE_LINE_METRICS.top, paddingBottom: topicSize * VIETNAMESE_LINE_METRICS.bottom, marginBottom: -topicSize * VIETNAMESE_LINE_METRICS.bottom}}>
            {currentTopic.text.split('\n').map((line, i) => (
              <div key={`${topicIndex}-${i}`} style={{fontFamily: HEAD, fontWeight: 800, fontSize: topicSize, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: i ? COLORS.accent : COLORS.text,
                marginTop: i ? topicSize * VIETNAMESE_LINE_METRICS.gap : 0,   // chừa chỗ dấu nặng dòng trên + dấu chồng dòng dưới
                textTransform: 'uppercase', transform: `translateY(${(1 - topicEnter) * 110}%)`}}>{line}</div>
            ))}
          </div>
          <div style={{height: 9, marginTop: 26, borderRadius: 5, background: COLORS.accent, width: `${ease(frame, secondsToFrames(currentTopic.at) + 6, secondsToFrames(currentTopic.at) + 20) * 40}%`}} />
        </div>
      )}
      {/* bản đồ chương: các phần đã qua (mờ, có số) + phần đang nói (cam) */}
      {showChapterMap && topicIndex >= 0 && !recap && (
        <div style={{position: 'absolute', left: PODCAST_FRAME.left, width: STAGE_LAYOUT.topic.width, top: STAGE_LAYOUT.map.top, display: 'flex', alignItems: 'center', gap: 10, opacity: busy ? 0 : 1}}>
          {TOPICS.slice(0, topicIndex + 1).map((topic, i) => {
            const isActive = i === topicIndex, appear = ease(frame, secondsToFrames(topic.at), secondsToFrames(topic.at) + 10);
            if (!isActive) return (   // phần đã qua: chỉ chấm số (luôn gọn một dòng — tên đầy đủ có ở tóm tắt cuối)
              <div key={i} style={{width: STAGE_LAYOUT.map.size * 1.7, height: STAGE_LAYOUT.map.size * 1.7, borderRadius: STAGE_LAYOUT.map.size, border: `2px solid ${COLORS.dim}`, opacity: appear * 0.7,
                background: 'rgba(255,255,255,0.06)', color: COLORS.text, fontFamily: HEAD, fontWeight: 800, fontSize: STAGE_LAYOUT.map.size * 0.85,
                display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>);
            return (
              <div key={i} style={{display: 'flex', alignItems: 'center', gap: 8, padding: '5px 14px 5px 6px', borderRadius: 30, opacity: appear * (isActive ? 1 : 0.62),
                background: isActive ? COLORS.accent : 'rgba(255,255,255,0.06)', border: `2px solid ${isActive ? COLORS.accent : COLORS.dim}`}}>
                <div style={{width: STAGE_LAYOUT.map.size * 1.35, height: STAGE_LAYOUT.map.size * 1.35, borderRadius: STAGE_LAYOUT.map.size, background: isActive ? COLORS.background : COLORS.dim, color: isActive ? COLORS.accent : COLORS.text,
                  fontFamily: HEAD, fontWeight: 800, fontSize: STAGE_LAYOUT.map.size * 0.85, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
                <div style={{fontFamily: BODY, fontWeight: 700, fontSize: STAGE_LAYOUT.map.size, color: isActive ? COLORS.background : COLORS.text, whiteSpace: 'nowrap'}}>{topic.text.replace(/\n/g, ' ')}</div>
              </div>
            );
          })}
        </div>
      )}
      {/* tóm tắt cả bài (5,5 s trước màn chốt) */}
      {recap > 0 && (
        <div style={{position: 'absolute', left: PODCAST_FRAME.left, width: STAGE_LAYOUT.topic.width, top: IS_LANDSCAPE ? 230 : 520, opacity: recap,
          display: 'grid', gridTemplateColumns: IS_LANDSCAPE && TOPICS.length > 5 ? '1fr 1fr' : '1fr', columnGap: 40, rowGap: IS_LANDSCAPE ? 16 : 18}}>
          {TOPICS.map((topic, i) => (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 16, opacity: ease(frame, secondsToFrames(callToActionStart - 5.5) + i * 3, secondsToFrames(callToActionStart - 5.5) + i * 3 + 8)}}>
              <div style={{minWidth: 52, height: 52, borderRadius: 26, background: COLORS.accent, color: COLORS.background, fontFamily: HEAD, fontWeight: 800, fontSize: 30,
                display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
              <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: IS_LANDSCAPE ? 38 : 40, lineHeight: 1.2, paddingTop: '0.1em', color: COLORS.text, textTransform: 'uppercase'}}>{topic.text.replace(/\n/g, ' ')}</div>
            </div>
          ))}
        </div>
      )}
      {IS_LANDSCAPE && <Ring frame={frame} color={color} isActive={now >= 0} />}
      {/* Tên người nói — chỉ khi biết tên */}
      {named.length > 0 && (
        <div style={IS_LANDSCAPE   // ngang: dưới vòng micro (lớp phủ canh trái không chạm tới); dọc: hàng trên sóng âm
          ? {position: 'absolute', left: STAGE_LAYOUT.ring.x - 260, width: 520, top: STAGE_LAYOUT.ring.y + STAGE_LAYOUT.ring.radius + 30, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}
          : {position: 'absolute', left: PODCAST_FRAME.left, width: PODCAST_FRAME_WIDTH, top: STAGE_LAYOUT.chips.top, display: 'flex', gap: 40}}>
          {speakers.map((speaker, i) => speaker && speaker.name && (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 14, opacity: now === i ? 1 : 0.45}}>
              <div style={{width: 18, height: 18, borderRadius: 9, background: SPEAKER_COLORS[i % SPEAKER_COLORS.length],
                boxShadow: now === i ? `0 0 ${16 + 8 * Math.sin(frame / 6)}px ${SPEAKER_COLORS[i % SPEAKER_COLORS.length]}` : 'none'}} />
              <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 34, color: COLORS.text, whiteSpace: 'nowrap'}}>{speaker.name}</div>
              {speaker.role && <div style={{fontFamily: BODY, fontWeight: 500, fontSize: 26, color: COLORS.muted, whiteSpace: 'nowrap'}}>{speaker.role}</div>}
            </div>
          ))}
        </div>
      )}
      <Bars frame={frame} color={color} isActive={now >= 0} />
    </AbsoluteFill>
  );
};
