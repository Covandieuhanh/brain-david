import React, {useEffect, useState} from 'react';
import {Composition, continueRender, delayRender} from 'remotion';
import {FONT_CHECKS} from './fonts';
import project from './projects.js';
import {COVER, FPS, SCENES, SIDES, secondsToFrames} from './scenes';
import {applyTheme, themeFor} from './theme';
import {FULL, OUT, PILLAR, Place} from './layout';
import {Card, Hook, Kinetic, ListItem, LowerThird} from './components/overlay';
import {CardFull} from './components/full-screen-card';
import {Action, CallToAction} from './components/action';
import {Build, Converge, Generations, Master, Montage, Recap} from './components/full-screen';
import {Sides as ColumnSides} from './components/two-sides';
import {BackdropSides} from './components/backdrop-sides';
import {SideClip} from './components/side-clip';
import {Stage} from './components/stage';
import {Cover} from './components/cover-image';
import {EndCard} from './components/end-screen';
import HIGHLIGHTS from './highlights.js';
import {BuildHorizontal, GenerationsHorizontal, MontageHorizontal} from './components/full-screen-horizontal';
import {IS_LANDSCAPE, IS_PODCAST} from './podcast-frame';
import {Captions} from './components/captions';
import {WideClip} from './components/wide-clip';   // hình ngang phủ kín khung xuất (đoạn quay màn hình minh hoạ)
import {Emphasis} from './components/emphasis';
import {Layout} from './components/layout';   // lớp trình bày: người vào ô / thẻ cạnh mặt / màn chương (2026-11-07)   // điểm nhấn trên người (2026-11-07)
import CAPTIONS from './captions.js';
import PLACEMENT from './position.js';
import {END_CARD_ON} from './end-screen.js';
import BRAND from './library/brand.json';
import {Illustration} from './library/illustration';
import {DRAWINGS} from './custom/entry';
import {BackgroundContext} from './library/scene-background';   // cảnh tự vẽ riêng của video (type 'drawing', khối 07 — 2026-11-09)
import {Diagram} from './library/diagram';   // sơ đồ nói thay lời + ảnh khung bo góc (khối 07, 2026-11-05)   // cảnh minh hoạ toàn màn hình — 2 trạng thái (khối 07)
import PROFILE from './profile.json';
import {holdEnds} from './library/hold-scene';   // giữ cảnh ít nhất 1,5 s sau chữ cuối (khối 07)
const callToActionScene = SCENES.find((scene) => scene.type === 'callToAction');
const HELD = Object.fromEntries(holdEnds(SCENES, callToActionScene ? callToActionScene.start : project.duration, PROFILE).map((scene) => [scene.id, scene]));
import {TWO, TWO_KEEP} from './layout';

// Thêm loại cảnh mới: viết component rồi đăng ký ở đây (loại toàn màn hình: thêm cả vào FULL trong layout.js)
const TYPES = {illustration: Illustration, diagram: Diagram, hook: Hook, lower: LowerThird, kinetic: Kinetic, listItem: ListItem, card: project.podcast ? Card : CardFull,   // thẻ = toàn cảnh (trừ podcast)
  montage: Montage, recap: Recap, converge: Converge, master: Master, generations: Generations, build: Build,
  ...(IS_PODCAST && IS_LANDSCAPE ? {montage: MontageHorizontal, generations: GenerationsHorizontal, build: BuildHorizontal} : {}),   // podcast ngang: bản thiết kế toàn khung 16:9
  drawing: ({drawing, ...drawingProps}) => { const DrawingComponent = DRAWINGS[drawing]; if (!DrawingComponent) throw new Error(`cảnh tự vẽ '${drawing}' chưa đăng ký trong custom/entry.js`); return <DrawingComponent {...drawingProps} />; },
  action: Action, callToAction: CallToAction, emphasis: Emphasis, layout: Layout,   // màn hành động (toàn cảnh) · màn chốt bình luận cuối video
  sides: SIDES?.style === 'backdrop' ? BackdropSides : ColumnSides,   // khung ngang: phông mờ (backdrop) hoặc cột chữ hai bên
  sideClip: SideClip, captions: Captions, stage: Stage, cover: Cover, endCard: EndCard, wideClip: WideClip};

// Chờ font tải xong rồi mới chụp khung, tránh chữ bị font dự phòng. Props phải là dữ liệu thuần (không truyền hàm/component).
const WithFonts = ({type, id, place, ...props}) => {
  const Component = TYPES[type];
  applyTheme(themeFor(type, props));   // giao diện theo mẫu của cảnh này, trước khi thành phần con đọc COLORS
  const [handle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FONT_CHECKS.map((fontCheck) => document.fonts.load(fontCheck, 'Tiếng Việt ĐẾN ĐÂU'))).then(() => continueRender(handle));
  }, [handle]);
  return <BackgroundContext.Provider value={{backgroundStyle: props.backgroundStyle || null, firstFrame: secondsToFrames(props.start || 0)}}>
    <Place type={type} id={id} place={place}><Component sceneId={id} {...props} /></Place></BackgroundContext.Provider>;
};

export const Root = () => (
  <>
    {SCENES.map((scene) => (
      <Composition key={scene.id} id={scene.id} component={WithFonts} fps={FPS} width={OUT.width} height={OUT.height}
        durationInFrames={secondsToFrames(PLACEMENT[scene.id]?.full && !scene.place ? Math.max(PLACEMENT[scene.id].end, HELD[scene.id].held ? HELD[scene.id].end : 0)
          : TWO && !FULL.has(scene.type) && !TWO_KEEP.has(scene.type) && !scene.place && !HELD[scene.id].held ? Math.min(scene.end, scene.start + (PROFILE.full_screen_max_seconds ?? Infinity)) : HELD[scene.id].end) - secondsToFrames(scene.start)}   // toàn màn hình (tự chuyển / 2 trạng thái): tối đa 4 s
        defaultProps={{type: scene.type, start: scene.start, id: scene.id, place: scene.place ?? null, ...scene.props}} />
    ))}
    {CAPTIONS.length > 0 && (
      <Composition id="captions" component={WithFonts} fps={FPS} width={OUT.width} height={OUT.height}
        durationInFrames={secondsToFrames(project.duration)} defaultProps={{type: 'captions', start: 0}} />
    )}
    {COVER && (   // màn hình bìa 1 s (ghép trước video bởi export-final.py)
      <Composition id="cover" component={WithFonts} fps={FPS} width={project.width} height={project.height}
        durationInFrames={secondsToFrames(1.0)} defaultProps={{type: 'cover', start: 0}} />
    )}
    {END_CARD_ON && (   // màn kết YouTube (ghép SAU video bởi export-final.py); không còn thẻ cuối (David xác nhận hai lần 01/12/2026)
      <Composition id="end-card" component={WithFonts} fps={FPS} width={project.width} height={project.height}
        durationInFrames={secondsToFrames(project.youtubeEndSeconds)} defaultProps={{type: 'endCard', start: 0}} />
    )}
    {project.podcast && (   // podcast: sân khấu nền luôn vẽ theo khung dọc thiết kế (khung ngang thì ghép kiểu pillar như video dọc)
      <Composition id="background" component={WithFonts} fps={FPS} width={project.width} height={project.height}
        durationInFrames={secondsToFrames(project.duration)} defaultProps={{type: 'stage', start: 0}} />
    )}
    {PILLAR && (
      <Composition id="two-sides" component={WithFonts} fps={FPS} width={OUT.width} height={OUT.height}
        durationInFrames={secondsToFrames(project.duration)} defaultProps={{type: 'sides', start: 0}} />
    )}
  </>
);
