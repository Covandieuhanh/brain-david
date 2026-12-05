// Phụ đề đầy đủ lời nói, chạy suốt video (nền trong suốt), nằm TRÊN mọi lớp khác.
// Vị trí: luôn ở ĐÁY vùng an toàn (dải CAPTION_HEIGHT = 140 px). Lớp phủ được thu nhỏ và đặt ngay trên dải này (layout.js);
// cảnh toàn màn hình phải chừa trống ~140 px cuối vùng an toàn khi có phụ đề.
// Dữ liệu: captions.js — [{start, end, text}]
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import CAPTIONS from '../captions.js';
import {BODY, COLORS, HEAD, SAFE, SAFE_WIDTH, BRAND_TOP, ease} from '../theme';
import {SCENES, secondsToFrames} from '../scenes';
import project from '../projects.js';
import {IS_PODCAST, PODCAST_FRAME, IS_LANDSCAPE} from '../podcast-frame';
import {Timeline} from './timeline';
import {Rewind} from './transition';
import HIGHLIGHTS from '../highlights.js';
import {CornerMark} from '../library/corner-mark';   // dấu góc chung (asset-library)
import {CAPTION_STYLE, ShortLine, highlight} from '../library/caption-styles';
import PROFILE from '../profile.json';   // hồ sơ tham số (chép lúc tạo dự án — modules/brand_profile.py)
const captionProfile = PROFILE.captions || {};
import {holdEnds} from '../library/hold-scene';
import * as sceneData from '../scenes';
import FRAME from '../frames.js';   // khung chủ thể (subject-frame.py) → phụ đề + bảng ghi chú ở phần khung còn lại
import {NotesPanel, notesPanelBox} from './notes-panel';
// MỖI LÚC MỘT CHỖ CHỮ (David chốt 2026-11-08, thay luật 02/11 chỉ ẩn khi thẻ có quote): cảnh motion graphic nào đang hiện (chữ to,
// thẻ, nhãn, sơ đồ, màn hành động…) thì phụ đề nhường — chữ trên hình nói đúng lời của đúng lúc đó. Phần còn lại của dòng hiện
// tiếp đúng cụm đang nói. Cảnh không có chữ: props.keepCaptions = true để giữ phụ đề; cảnh wideClip (hình ngang phủ kín) và sideClip (thẻ hình bên phải) không có chữ nên luôn giữ phụ đề. Áp cho mọi khung (dọc, ngang, podcast).
const firstCallToAction = SCENES.find((scene) => scene.type === 'callToAction');
const HELD_SCENES = holdEnds(SCENES, firstCallToAction ? firstCallToAction.start : project.duration, PROFILE).filter((scene) => !scene.props?.keepCaptions && scene.type !== 'endCard' && scene.type !== 'cover' && scene.type !== 'wideClip' && scene.type !== 'sideClip');

// Video ngắn (David chốt 2026-11-08, thay 1–3 chữ ngày 04/11): phụ đề cụm 5–8 chữ, cỡ bằng chữ thẻ (caption-styles.js ShortLine). Tự bật: highlight, podcast dọc (mọi độ dài, 08/11), hoặc video dọc ≤ 90 s
// (video ngang / video dọc dài không phải podcast giữ hộp tối). Ép tay: project.short = true | false.
import {SHORT, TIMELINE_BAR_ON} from '../progress-bar';

// CHỮ CHÍNH (David chốt 2026-11-06, podcast đồ hoạ dọc trích ngắn): cả câu đang nói hiện to giữa khung, thay dải phụ đề và dòng chủ đề —
// mỗi lúc chỉ một lớp chữ. Ẩn khi thẻ tít mở đầu / màn chốt đang hiện (hai màn đó là chữ của đoạn ấy).
const HAS_MAIN_TEXT = !!(HIGHLIGHTS && HIGHLIGHTS.speechAsGraphic);
const MainText = ({caption, frame}) => {
  if (!caption || SCENES.some((scene) => (scene.type === 'hook' || scene.type === 'callToAction') && frame >= secondsToFrames(scene.start) && frame < secondsToFrames(scene.end))) return null;
  const appear = ease(frame, secondsToFrames(caption.start), secondsToFrames(caption.start) + 4);
  return (
    <div style={{position: 'absolute', left: PODCAST_FRAME.left + 24, width: PODCAST_FRAME.right - PODCAST_FRAME.left - 48, top: 660, height: 330, display: 'flex', alignItems: 'center', justifyContent: 'center',
      opacity: appear, transform: `translateY(${(1 - appear) * 14}px)`}}>
      <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: caption.text.length > 42 ? 84 : 96, lineHeight: 1.18, paddingTop: '0.1em', color: COLORS.text, textTransform: 'uppercase', textAlign: 'center', textWrap: 'balance'}}>
        {highlight(caption.text, caption.highlights, COLORS.accent)}</div>
    </div>
  );
};

export const Captions = () => {
  const frame = useCurrentFrame();
  // Thẻ toàn cảnh đang hiện NGUYÊN VĂN câu nói (quote) → ẩn phụ đề: câu to giữa màn chính là phụ đề đoạn đó, không đọc 2 lần
  const quoted = !HAS_MAIN_TEXT && HELD_SCENES.some((scene) => frame >= secondsToFrames(scene.start) && frame < secondsToFrames(scene.end));   // tên cũ giữ lại: có lớp chữ đang hiện → ẩn phụ đề
  const jumping = HIGHLIGHTS && HIGHLIGHTS.jumps.some((jump) => frame >= secondsToFrames(jump.at) && frame < secondsToFrames(jump.at + jump.duration));   // highlight: đang tua → không phụ đề
  const caption = quoted || jumping ? null : CAPTIONS.find((entry) => frame >= secondsToFrames(entry.start) && frame < secondsToFrames(entry.end));
  // Podcast: phụ đề ngay trên thanh thời gian (đáy vùng an toàn), khung dọc hoặc ngang toàn khung
  // Highlight (highlights.js) ở video người nói: thanh tập gốc chiếm đáy vùng an toàn → phụ đề lên ngay trên nó như podcast
  // podcast dọc: canh theo vùng an toàn (lề phải chừa cột nút nền tảng) — canh giữa khung 1080 làm phụ đề lấn vùng đỏ bên phải
  // (AI bắt ở chụp thử podcast 10/11/2026). Ngang giữ canh giữa.
  let box = IS_PODCAST ? {left: IS_LANDSCAPE ? (PODCAST_FRAME.width - PODCAST_FRAME.captionWidth) / 2 : PODCAST_FRAME.left, width: PODCAST_FRAME.captionWidth, bottom: PODCAST_FRAME.captionBottom, size: PODCAST_FRAME.captionSize}
    : {left: SAFE.left, width: SAFE_WIDTH, bottom: TIMELINE_BAR_ON ? PODCAST_FRAME.captionBottom : SAFE.bottom - CAPTION_STYLE.bottomGap, size: CAPTION_STYLE.size};   // luôn ở đáy vùng an toàn (người dùng chốt)
  // Bảng ghi chú chạy + khung chủ thể (11/11/2026): phụ đề vào cột cạnh khung, bảng ngay trên phụ đề; cảnh đang hiện → bảng nhường
  const notes = !IS_PODCAST && sceneData.NOTES && sceneData.NOTES.length ? sceneData.NOTES : null;
  const captionTop = box.bottom - box.size * 3.4;
  const notesBox = (notes || FRAME) && !IS_PODCAST ? notesPanelBox(FRAME, sceneData.NOTES_BOX, captionTop) : null;
  if (notesBox && FRAME && !IS_PODCAST) { box.left = notesBox.x; box.width = notesBox.width; }
  const nearest = HELD_SCENES.reduce((closest, scene) => Math.min(closest, frame < secondsToFrames(scene.start) ? secondsToFrames(scene.start) - frame : frame >= secondsToFrames(scene.end) ? frame - secondsToFrames(scene.end) + 1 : 0), Infinity);
  const visibility = Math.max(0, Math.min(1, nearest / 8));
  const appear = caption ? ease(frame, secondsToFrames(caption.start), secondsToFrames(caption.start) + 3) : 0;
  // màn chốt khung ngang: ô video to chiếm nửa trên → ẩn dấu góc (lỗi 08/11/2026: dấu góc đè lên ô video)
  const horizontalCallToAction = project.width > project.height && SCENES.some((scene) => scene.type === 'callToAction' && frame >= secondsToFrames(scene.start) && frame < secondsToFrames(scene.end));
  return (
    <AbsoluteFill>
      {HAS_MAIN_TEXT && <MainText caption={caption} frame={frame} />}
      {notes && notesBox && <NotesPanel data={notes} box={notesBox} visibility={visibility} />}
      {caption && !HAS_MAIN_TEXT && <div style={{position: 'absolute', left: box.left, width: box.width, top: box.bottom, transform: 'translateY(-100%)',
        display: 'flex', justifyContent: 'center', opacity: appear}}>
        {SHORT
          ? <ShortLine text={caption.text} highlights={caption.highlights} frame={frame - secondsToFrames(caption.start)} lengthInFrames={secondsToFrames(caption.end) - secondsToFrames(caption.start)} font={BODY}
              color={COLORS.text} accent={COLORS.accent} width={box.width} size={captionProfile.short_font_size} maxWords={captionProfile.short_max_words} maxCharacters={captionProfile.short_max_characters} />
          : <div style={{maxWidth: box.width, ...CAPTION_STYLE.box, ...CAPTION_STYLE.text, fontFamily: BODY, fontSize: box.size, color: COLORS.text}}>
              {highlight(caption.text, caption.highlights, COLORS.accent)}</div>}
      </div>}
      {/* dấu kênh ● DAVID │ chủ đề (project.topic) — podcast đã có ở đầu sân khấu (stage.jsx) */}
      {!IS_PODCAST && !horizontalCallToAction && <CornerMark topic={project.topic || ''} style={{position: 'absolute', left: SAFE.left, top: BRAND_TOP}} />}
      {TIMELINE_BAR_ON && <Timeline />}
      {HIGHLIGHTS && <Rewind />}
    </AbsoluteFill>
  );
};
