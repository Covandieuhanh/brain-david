// BỐ CỤC (type 'layout' — lớp trình bày, David chốt 2026-11-07; xem ../../../../layout-design/README.md)
// Chỉ lo SẮP XẾP: người ở đâu, nội dung ở đâu, hiện theo thứ tự nào. Màu, chữ, nét, chuyển động lấy từ thư viện hình (lib/tokens,
// Illus, Diagram, Icons) — học bố cục mới thì thêm `variant` ở đây, giữ chữ ký nhận diện (lib/shared-identity.md mục 0); ngoài đó tự do.
// Không có con số bắt buộc: vị trí, cỡ ô, độ dài cảnh do Claude tự cân theo nội dung (props ghi đè mặc định).
//
// variant:
//  'person-box'  người thu vào một ô bo góc, phần còn lại của khung là nội dung. Ô co từ toàn khung vào chỗ, hết cảnh nở lại.
//             Tỉ lệ ô TỰ DO = tỉ lệ khung cắt quanh người đang nói (không cố định 16:9 hay dọc); không bao giờ cắt ngang
//             một gương mặt — người bên cạnh hoặc vào trọn, hoặc ra hẳn; ô nằm đúng phía người đó ngồi, nội dung phía còn lại.
//             props: content: {type: 'illustration'|'diagram'|'card', props} · frame? 'both' (ô chứa mọi người) · anchor? 'left'|'right'
//             · override? {x, y, width, height} (0–1, chỉ khi thật cần ép tay)
//             · personAtBottom? true (chỉ khung dọc; học Cường Mê AI 20/11/2026): người xuống nửa dưới sát dải phụ đề, hình/thẻ ở nửa trên —
//               giải thích dài vẫn thấy người, mắt đọc hình trước rồi xuống người. Mặc định tắt (ô trên, nội dung dưới như cũ).
//  'side-card' người giữ nguyên khung, thẻ vào khoảng trống sát người đang nói (lib/person-space.js), co theo khoảng trống, không đè ai;
//             không khoảng nào đủ rộng → tự chuyển sang 'person-box'. props: anchor? · title? · lines: [{text, at, large?: true, strikeAt?: <giây>}]
//  'chapter'   màn chương toàn khung: số mờ to + nhãn nhỏ + tên phần (dòng cuối màu nhấn). props: number?, label?, name
//  — thêm 10/11/2026 (học Ali Abdaal, Joseph Video Editing) —
//  'contents'  MỤC LỤC TÍCH LUỸ: người vào ô, danh sách đánh số hiện dần theo lời; mục đang nói sáng, mục cũ mờ lại.
//             props: title? · items: [{text, at}] · (mọi props của 'person-box': anchor, frame…) · surface? (xem FullShell)
//             Dùng cho "trong video này có 3 điều", nhắc lại các ý đã qua. Cũng đặt được làm content {type: 'contents'} của 'person-box'.
//  'progress' THANH TIẾN TRÌNH Ý: một đường nối các nút 1…n, nút đang tới sáng lên, thẻ tên ý hiện dưới nút.
//             props: number (ý thứ mấy) · total · label? ('Ý' / 'Bước'…, đúng lời) · name (tên ý, gọn, trọn ý, đúng lời). Thay màn chương khi
//             video đi theo danh sách (mẹo 1, 2, 3); người xem thấy mình đang ở đâu.
//  'beside-person' MẠCH HÌNH CẠNH NGƯỜI (kiểu bảng phấn của Ali): người giữ nguyên khung, hình (illus / diagram / cảnh tự vẽ 'drawing')
//             vẽ thẳng vào khoảng trống sát người, KHÔNG thẻ nền — như vẽ lên tường phía sau. Hợp khung ngang, đoạn giải thích dài
//             mà vẫn muốn thấy người; nhiều cảnh nối nhau vẽ tiếp một mạch (`step`, `fromStep` của lib/visual-thread.js).
//             props: content: {type: 'illustration'|'diagram'|'drawing', props} · anchor? — chỉ dùng khi khoảng trống cạnh người VỐN ĐÃ TỐI (tường tối, bóng); nền sáng thì dùng person-box
//             Không khoảng nào đủ rộng → tự chuyển 'person-box'.
//  — thêm 20/11/2026 (học kênh MagentX; chỉ chọn khi có dấu hiệu ở layout-design/selection-guide.md) —
//  'right-or-wrong' CẶP ĐỪNG / HÃY LẶP KHUÔN: nhãn mục + hai ô ✗ (sai) / ✓ (đúng), cùng một chỗ cho mọi cặp — người xem học khuôn một
//             lần, sau chỉ nhìn chỗ đổi. Dọc: ô trên đầu người nếu mặt đủ thấp, không thì người xuống nửa dưới (person-box personAtBottom).
//             Ngang: vào khoảng trống cạnh người, chật thì person-box. props: pairs: [{label?, at, wrong: SOURCE, right: SOURCE, rightAt?}]
//             · wrongText? ('ĐỪNG') · rightText? ('HÃY') — chữ đúng lời người nói ("SAI"/"ĐÚNG", "THAY VÌ"/"HÃY"…)
//  'top-bottom' ĐỐI CHIẾU SONG SONG: hai hình cùng chạy — dọc xếp trên/dưới, ngang trái/phải; nhãn nhỏ ở góc mỗi hình.
//             props: top: SOURCE & {label?} · bottom: SOURCE & {label?}. Không có chữ lớn → nên để keepCaptions: true.
//  'circle-box'   HÌNH TOÀN KHUNG + NGƯỜI NÓI Ô TRÒN: lời đang tả chi tiết một thứ cần nhìn kỹ; người thu vào ô tròn (dọc: giữa, trên
//             dải phụ đề; ngang: góc dưới phải) để mạch lời không đứt. props: image: SOURCE  hoặc  content: {type: 'illustration'|'diagram', props}
//  'question'  THẺ CÂU HỎI (phỏng vấn, lời chứng): câu người hỏi hiện thành thẻ có vạch màu nhấn dưới mặt người; câu trả lời sau
//             đó người xem biết trả lời cho câu gì. Tên + vai trò người trả lời: dùng cảnh 'lower' có sẵn. props: quote, at?, label?
//  'side-card' thêm props number? — số thứ tự to làm mốc cạnh thẻ ("1 khuôn mặt", "4 đôi mắt"), khi lời đếm ≥ 3 mục.
//  SOURCE = {photo: 'ten.jpg'} (public/images) · {video: 'original', from?: giây} (video gốc) · {video: 'ten.mp4', from?} (public) · {text: '…'}
// Chữ trong thẻ / chương được viết gọn nhưng trọn ý, chỉ nói điều người nói đã nói ở đúng đoạn đó; chữ viết gọn khai câu nguyên văn ở sourceSpeech (luật video đúng lời David).
import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, SAFE, BRAND_BOT, ease, popSpring, relativeFrame} from '../theme';
import {FullShell} from './full-screen';
import {Illustration} from '../library/illustration';
import {Diagram} from '../library/diagram';
import project from '../projects.js';
import {secondsToFrames} from '../scenes';
import FACES from '../faces.js';
import {people, choosePlace, anchoredPerson} from '../library/person-space';
import {WordReveal} from '../library/word-reveal';
import {pickWordStyle} from '../library/motion';
import {DRAWINGS} from '../custom/entry';

const WIDTH = project.width, HEIGHT = project.height, IS_LANDSCAPE = WIDTH > HEIGHT;
const CONTENT_COMPONENTS = {illustration: Illustration, diagram: Diagram, drawing: ({drawing, ...drawingProps}) => { const DrawingComponent = DRAWINGS[drawing]; if (!DrawingComponent) throw new Error(`cảnh tự vẽ '${drawing}' chưa đăng ký`); return <DrawingComponent {...drawingProps} />; }};

// Vùng vẽ thật của nội dung lồng (tỉ lệ khung). Sơ đồ và minh hoạ khung ngang trải 86–88% bề ngang (diagram.jsx, illustration.jsx):
// co và canh giữa theo đúng vùng đó, không thì tràn mép phải khi đặt cạnh người. Cảnh tự vẽ và khung dọc giữ vùng giữa 60%.
const CONTENT_AREAS = IS_LANDSCAPE ? {diagram: {x: 0.07, width: 0.86, y: 0.12, height: 0.68}, illustration: {x: 0.06, width: 0.88, y: 0.12, height: 0.68}} : {};
// Bề ngang thật của từng kiểu (phần khung có hình, đo từ ảnh chụp 28/11/2026): kiểu hẹp mà co theo 86% thì nhỏ một nửa, chữ khó đọc.
const VARIANT_WIDTH = {chain: 0.42, rings: 0.4, list: 0.46, versus: 0.44, single: 0.42, count: 0.42, columns: 0.62, 'state-change': 0.64, flow: 0.72};
const contentArea = (content) => {
  const area = content && CONTENT_AREAS[content.type];
  if (!area) return IS_LANDSCAPE ? {x: 0.2, width: 0.6, y: 0.07, height: 0.64} : {x: 0.2, width: 0.6, y: 0.1, height: 0.46};
  const mode = content.props?.mode, itemCount = (content.props?.items || []).length;
  const widthRatio = mode === 'flow' && itemCount ? Math.min(VARIANT_WIDTH.flow, 0.11 * itemCount + 0.1) : VARIANT_WIDTH[mode];   // chuỗi ngắn (2–3 nút) không bị thu nhỏ như chuỗi dài
  return widthRatio ? {...area, x: 0.5 - widthRatio / 2, width: widthRatio} : area;
};

// Thẻ chữ hiện dần (dùng cho 'side-card' và nội dung 'card' trong 'person-box')
// Xuống dòng cân (textWrap balance): dòng đều nhau, không để một chữ đứng lẻ ("LUYỆN TẬP LẠI THÓI / QUEN" — lỗi 09/11/2026);
// '\n' trong chữ = chỗ xuống dòng theo cụm nghĩa do kịch bản đặt.
// so (20/11/2026): số thứ tự to đứng trước thẻ làm mốc danh sách; không có so → thẻ y như cũ
const ContentCard = ({number, ...cardProps}) => number == null ? <PlainCard {...cardProps} /> : (
  <div style={{display: 'flex', alignItems: 'center', gap: cardProps.fontSize * 0.4, width: cardProps.width}}>
    <div style={{flex: 'none', fontFamily: HEAD, fontWeight: 800, fontSize: cardProps.fontSize * 2.6, lineHeight: 0.9, color: COLORS.accent,
      opacity: Math.min(1, popSpring(cardProps.frame, 0) * 1.3), transform: `translateY(${(1 - popSpring(cardProps.frame, 0)) * 30}px)`, textShadow: `0 8px 30px rgba(${COLORS.shadowRgb},0.6)`}}>{number}</div>
    <PlainCard {...cardProps} width={cardProps.width - cardProps.fontSize * 2.2} />
  </div>
);
const PlainCard = ({start, title, lines = [], width, frame, fontSize, wordStyleVariant = 'blur'}) => (
  <div style={{width, padding: fontSize * 0.9, borderRadius: fontSize * 0.7, background: COLORS.card, border: `2px solid ${COLORS.line}`,
    boxShadow: `0 30px 90px rgba(${COLORS.shadowRgb},0.5)`, display: 'flex', flexDirection: 'column', gap: fontSize * 0.6}}>
    {title && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: fontSize * 0.42, letterSpacing: 3, color: COLORS.accent, textTransform: 'uppercase',
      opacity: ease(frame, 2, 10), textWrap: 'balance'}}>{title}</div>}
    {lines.map((line, i) => {
      const appearFrame = relativeFrame(line.at ?? start, start), popProgress = popSpring(frame, appearFrame);
      const strike = line.strikeAt != null ? ease(frame, relativeFrame(line.strikeAt, start), relativeFrame(line.strikeAt, start) + 8) : 0;
      // trình bày ý (David góp ý 26/11/2026): gạch đầu dòng, viết hoa chữ đầu, các ý cách nhau rõ
      const itemSize = line.large ? Math.max(fontSize * 0.8, Math.min(fontSize * 1.35, (width - fontSize * 2.6) / (0.46 * Math.max(4, line.text.length)))) : fontSize * 0.7;   // chữ to: co cho vừa một dòng, không nhỏ hơn 0,8 — dài quá thì xuống dòng; dòng thường 0,7 đậm 700 cho rõ (David góp ý 01/12/2026)
      const lineHeight = 1.18, bulletThickness = Math.max(4, fontSize * 0.08);
      return (
        // dòng chưa tới lượt nói thì chưa chiếm chỗ: khung lớn dần theo từng dòng, không hiện khung trống trước nội dung (David góp ý 01/12/2026)
        frame < appearFrame ? null :
        <div key={i} style={{alignSelf: 'flex-start', display: 'flex', alignItems: 'flex-start', gap: fontSize * 0.28,
          opacity: 1 - 0.45 * strike, overflow: frame < appearFrame + 8 ? 'hidden' : undefined,
          maxHeight: frame < appearFrame + 8 ? ease(frame, appearFrame, appearFrame + 8) * itemSize * lineHeight * 4 : undefined}}>
          {lines.length > 1 && <div style={{flex: 'none', width: fontSize * 0.3, height: bulletThickness, borderRadius: 4, background: COLORS.accent, marginTop: itemSize * lineHeight / 2 - bulletThickness / 2,
            opacity: Math.min(1, popProgress * 1.4)}} />}
          <div style={{position: 'relative', minWidth: 0}}>
            <div style={{fontFamily: line.large ? HEAD : BODY, fontWeight: line.large ? 800 : 700, lineHeight, fontSize: itemSize,
              color: COLORS.text, textTransform: line.large ? 'uppercase' : 'none',
              textWrap: 'pretty', whiteSpace: 'pre-line', hyphens: 'none'}}>
              <WordReveal text={line.text.replace(/^([^\p{L}\p{N}]*)(\p{L})/u, (_, prefix, firstLetter) => prefix + firstLetter.toLocaleUpperCase('vi'))} startFrame={appearFrame} variant={wordStyleVariant} /></div>
            {line.large && <div style={{height: Math.max(4, itemSize * 0.07), marginTop: itemSize * 0.02, borderRadius: 2, background: COLORS.accent,   // từ khoá chính: chữ đen, vạch chân màu nhấn (mẫu Sang Huỳnh 0:21–0:30 "chỉ cần PROMPT")
              width: `${100 * ease(frame, appearFrame + 4, appearFrame + 16)}%`}} />}
            {strike > 0 && <div style={{position: 'absolute', left: 0, top: '52%', height: Math.max(3, fontSize * 0.08), width: `${strike * 100}%`, background: COLORS.accent}} />}
          </div>
        </div>
      );
    })}
  </div>
);

// Mục lục tích luỹ: hàng số + chữ, mục mới nhất sáng, mục cũ mờ 45 %
const Contents = ({start, frame, width, fontSize, title, items = []}) => {
  const reveal = items.filter((item) => relativeFrame(item.at ?? start, start) <= frame);
  return (
    <div style={{width, display: 'flex', flexDirection: 'column', gap: fontSize * 0.45}}>
      {title && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: fontSize * 0.55, letterSpacing: 3, color: COLORS.muted, textTransform: 'uppercase',
        opacity: ease(frame, 2, 10)}}><WordReveal text={title} startFrame={2} /></div>}
      {items.map((item, i) => {
        const appearFrame = relativeFrame(item.at ?? start, start), popProgress = popSpring(frame, appearFrame);
        const isOld = reveal.length && reveal[reveal.length - 1] !== item && frame >= appearFrame ? 1 : 0;
        return (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: fontSize * 0.55, padding: `${fontSize * 0.42}px ${fontSize * 0.6}px`, borderRadius: fontSize * 0.5,
            background: COLORS.card, border: `2px solid ${isOld ? COLORS.line : `rgba(${COLORS.accentRgb},0.45)`}`, boxShadow: `0 20px 60px rgba(${COLORS.shadowRgb},${COLORS.shadowOpacity})`,
            opacity: Math.min(1, popProgress * 1.4) * (1 - 0.55 * isOld), transform: `translateY(${(1 - popProgress) * 24}px) scale(${0.95 + 0.05 * popProgress})`}}>
            <div style={{flex: 'none', width: fontSize * 1.25, height: fontSize * 1.25, borderRadius: '50%', background: isOld ? COLORS.dim : COLORS.accent, color: COLORS.onAccent,
              display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontWeight: 800, fontSize: fontSize * 0.8}}>{i + 1}</div>
            <div style={{fontFamily: BODY, fontWeight: 600, fontSize: fontSize * 0.82, lineHeight: 1.25, color: COLORS.text, textWrap: 'balance'}}>
              <WordReveal text={item.text} startFrame={appearFrame + 3} variant="ink" /></div>
          </div>
        );
      })}
    </div>
  );
};

// Ô NGƯỜI tỉ lệ tự do (David chốt 08/11): khung cắt bám NGƯỜI ĐANG NÓI (hoặc props.frame = 'both' / props.anchor), không bao giờ cắt
// ngang một gương mặt — người bên cạnh hoặc vào trọn, hoặc ra hẳn. Tỉ lệ ô = tỉ lệ khung cắt. Ô nằm đúng phía người đó đang ngồi,
// nội dung ở phía còn lại.
const cropFrame = (faceData, frame, anchor) => {
  const personList = (faceData.people && faceData.people.length ? faceData.people : [{...faceData, top: faceData.centerY - faceData.height / 2, bottom: faceData.centerY + faceData.height / 2, left: faceData.left ?? faceData.centerX - faceData.width / 2, right: faceData.right ?? faceData.centerX + faceData.width / 2, speaking: true}])
    .slice().sort((first, second) => first.centerX - second.centerX);
  const target = anchor === 'left' ? personList[0] : anchor === 'right' ? personList[personList.length - 1] : (personList.find((person) => person.speaking) || personList[0]);
  let chosen = frame === 'both' ? personList : [target];
  for (let attempt = 0; attempt < 3; attempt++) {
    const faceWidth = Math.max(...chosen.map((person) => person.width));
    const left = Math.min(...chosen.map((person) => person.left)) - faceWidth * 1.1, right = Math.max(...chosen.map((person) => person.right)) + faceWidth * 1.1;
    // người khác mà mặt (kèm đệm tai tóc) bị khung cắt ngang → cho vào trọn
    const cutPeople = personList.filter((person) => !chosen.includes(person) && person.right + person.width * 0.3 > left && person.left - person.width * 0.3 < right);
    if (!cutPeople.length) break;
    chosen = [...chosen, ...cutPeople];
  }
  const faceWidth = Math.max(...chosen.map((person) => person.width)), faceHeight = Math.max(...chosen.map((person) => person.height));
  let left = Math.min(...chosen.map((person) => person.left)) - faceWidth * 1.1, right = Math.max(...chosen.map((person) => person.right)) + faceWidth * 1.1;
  // người ngoài khung: kéo mép khung lùi lại cho khỏi chạm mặt họ
  for (const person of personList) if (!chosen.includes(person)) { if (person.centerX < target.centerX) left = Math.max(left, person.right + person.width * 0.4); else right = Math.min(right, person.left - person.width * 0.4); }
  const top = Math.min(...chosen.map((person) => person.top)) - faceHeight * 0.9, bottom = Math.max(...chosen.map((person) => person.bottom)) + faceHeight * 2.2;   // đầu + vai + tay
  const crop = {left: Math.max(0, left), right: Math.min(1, right), top: Math.max(0, top), bottom: Math.min(1, bottom)};
  return {...crop, side: target.centerX < 0.5 ? 'left' : 'right'};
};

const PersonFrame = ({sceneId, start, override, content, frame, anchor, personAtBottom = false}) => {
  const currentFrame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const faceData = FACES[sceneId] || {centerX: 0.5, centerY: 0.42, width: 0.18, height: 0.3};
  const crop = frame === 'full-view'
    ? {left: 0, right: 1, top: 0, bottom: 1, side: anchor === 'right' ? 'right' : 'left'}
    : cropFrame(faceData, frame, anchor);
  const cropWidth = (crop.right - crop.left) * WIDTH, cropHeight = (crop.bottom - crop.top) * HEIGHT, aspectRatio = cropWidth / cropHeight;
  // cỡ ô: theo tỉ lệ khung cắt, vừa trong tối đa 46% bề ngang × 72% bề cao (ngang) — dọc: rộng hết, cao tối đa 40%
  const placeAtBottom = !IS_LANDSCAPE && personAtBottom && !override;
  const maxWidth = IS_LANDSCAPE ? WIDTH * 0.46 : WIDTH * 0.88, maxHeight = IS_LANDSCAPE ? HEIGHT * 0.72 : placeAtBottom ? HEIGHT * 0.3 : HEIGHT * 0.4;
  const boxWidth = Math.min(maxWidth, maxHeight * aspectRatio), boxHeight = boxWidth / aspectRatio;
  const areaTop = Math.max(SAFE.top, BRAND_BOT + 40);   // dưới dấu góc kênh (theme.js)
  const box = override ? {x: override.x * WIDTH, y: override.y * HEIGHT, width: override.width * WIDTH, height: override.height * HEIGHT}
    : IS_LANDSCAPE ? {x: crop.side === 'left' ? SAFE.left : WIDTH - SAFE.right - boxWidth, y: Math.min(Math.max((HEIGHT - boxHeight) / 2, areaTop), SAFE.bottom - boxHeight), width: boxWidth, height: boxHeight}   // căn giữa khung theo chiều dọc, kẹp trong vùng an toàn (David góp ý 01/12/2026: thu nhỏ thì cân giữa màn hình)
      : {x: (WIDTH - boxWidth) / 2, y: placeAtBottom ? SAFE.bottom - boxHeight : HEIGHT * 0.07, width: boxWidth, height: boxHeight};
  // co vào (14 khung) · nở lại toàn khung ở cuối (10 khung)
  const shrink = Math.min(ease(currentFrame, 0, 14), ease(currentFrame, duration - 10, duration, 1, 0, Easing.inOut(Easing.cubic)));
  const x = box.x * shrink, y = box.y * shrink, width = WIDTH + (box.width - WIDTH) * shrink, height = HEIGHT + (box.height - HEIGHT) * shrink;
  const cropLeft = crop.left * shrink, cropTop = crop.top * shrink, cropRight = 1 + (crop.right - 1) * shrink, cropBottom = 1 + (crop.bottom - 1) * shrink;   // khung cắt từ toàn khung → khung người
  const scale = Math.max(width / ((cropRight - cropLeft) * WIDTH), height / ((cropBottom - cropTop) * HEIGHT));
  // vùng nội dung = phía còn lại, chừa dải phụ đề
  // khung ngang: vùng nội dung cùng tâm dọc với ô người, để thẻ và ô người thẳng hàng (David góp ý 01/12/2026: căn giữa thì căn giữa hết)
  const cardVerticalCenter = box.y + box.height / 2, cardHalfHeight = Math.min(cardVerticalCenter - areaTop, SAFE.bottom - cardVerticalCenter);
  const area = IS_LANDSCAPE
    ? (crop.side === 'left' && !override ? {x: box.x + box.width + SAFE.left * 0.8, y: cardVerticalCenter - cardHalfHeight, width: WIDTH - SAFE.right - (box.x + box.width + SAFE.left * 0.8), height: cardHalfHeight * 2}
      : {x: SAFE.left, y: cardVerticalCenter - cardHalfHeight, width: box.x - SAFE.left * 1.8, height: cardHalfHeight * 2})
    : placeAtBottom ? {x: SAFE.left, y: areaTop, width: WIDTH - SAFE.left - SAFE.right * 0.4, height: box.y - areaTop - 40}
      : {x: SAFE.left, y: box.y + box.height + 30, width: WIDTH - SAFE.left - SAFE.right * 0.4, height: SAFE.bottom - (box.y + box.height) - 60};
  const keepVideoClear = frame === 'full-view';
  const show = keepVideoClear
    ? ease(currentFrame, 14, 19) * ease(currentFrame, duration - 16, duration - 10, 1, 0)
    : ease(currentFrame, 8, 18) * ease(currentFrame, duration - 12, duration - 4, 1, 0);
  const ContentComponent = content && CONTENT_COMPONENTS[content.type];
  const contentRegion = contentArea(content);
  const contentScale = Math.min(1, area.width / (WIDTH * contentRegion.width), area.height / (HEIGHT * contentRegion.height));
  const centerX = area.x + area.width / 2, centerY = area.y + area.height / 2;
  return (
    <FullShell hold keepVideoClear={keepVideoClear}>
      <div style={{position: 'absolute', left: x, top: y, width, height, borderRadius: 36 * shrink, overflow: 'hidden',
        border: shrink > 0.5 ? `${COLORS.paper ? 5 : 3}px solid ${COLORS.personFrame}` : 'none',
        boxShadow: `0 30px 90px rgba(${COLORS.shadowRgb},${Math.min(0.6, COLORS.shadowOpacity * 1.5)})`}}>
        <OffthreadVideo src={staticFile('source.mp4')} trimBefore={secondsToFrames(start)} muted
          style={{position: 'absolute', left: -cropLeft * WIDTH * scale + (width - (cropRight - cropLeft) * WIDTH * scale) / 2, top: -cropTop * HEIGHT * scale + (height - (cropBottom - cropTop) * HEIGHT * scale) / 2,
            width: WIDTH * scale, height: HEIGHT * scale, maxWidth: 'none'}} />
      </div>
      {content && (
        ContentComponent ? <div style={{position: 'absolute', left: centerX - WIDTH * (contentRegion.x + contentRegion.width / 2) * contentScale, top: centerY - HEIGHT * (contentRegion.y + contentRegion.height / 2) * contentScale, width: WIDTH, height: HEIGHT, opacity: show,
            transform: `scale(${contentScale})`, transformOrigin: '0 0'}}><ContentComponent start={start} sceneId={sceneId} surface={false} {...content.props} /></div>
          : <div style={{position: 'absolute', left: area.x, top: area.y, width: area.width, height: area.height, opacity: show,
            display: 'flex', alignItems: IS_LANDSCAPE ? 'center' : 'flex-start', justifyContent: 'center'}}>
            {content.type === 'right-or-wrong'
              ? <RightOrWrongPanel start={start} frame={currentFrame} width={area.width * 0.96} height={area.height} {...content.props} />
              : content.type === 'contents'
              ? <Contents start={start} frame={currentFrame} width={area.width * 0.94} fontSize={Math.min(IS_LANDSCAPE ? HEIGHT * 0.05 : WIDTH * 0.062,   // co cho đủ mọi mục trong vùng nội dung
                  area.height / ((content.props.items || []).length * 2.15 + (content.props.title ? 1.4 : 0) + 0.6))} {...content.props} />
              : <ContentCard start={start} frame={currentFrame} width={area.width * 0.92} fontSize={IS_LANDSCAPE ? HEIGHT * 0.06 : WIDTH * 0.075} {...content.props} />}</div>
      )}
    </FullShell>
  );
};

// THẺ CẠNH NGƯỜI (David chốt 08/11): thẻ vào khoảng trống sát người đang nói (hoặc props.anchor), co theo khoảng trống, không đè ai.
// Không khoảng nào đủ rộng → chuyển sang ô người (người thu vào ô, thẻ ở phía còn lại).
const SideCard = ({sceneId, start, side, anchor, title, lines, number}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const faceData = FACES[sceneId] || {centerX: 0.5, centerY: 0.42, width: 0.18};
  // thẻ vào cùng nội dung đầu tiên (tiêu đề, hoặc dòng đầu khi không có tiêu đề), không hiện khung trống trước (David góp ý 01/12/2026)
  const firstFrame = title ? 0 : Math.max(0, relativeFrame(lines?.[0]?.at ?? start, start) - 4);
  const opacity = Math.min(ease(frame, firstFrame, firstFrame + 10), ease(frame, duration - 6, duration, 1, 0, Easing.in(Easing.cubic)));
  const blurFilter = opacity < 1 && frame > duration / 2 ? `blur(${(8 * (1 - opacity)).toFixed(2)}px)` : undefined;   // ra: mờ nhoè + tan (motion.js luật 5)
  if (!IS_LANDSCAPE) {   // dọc: một thẻ hẹp phía dưới mặt, trên dải phụ đề — ít chữ cùng lúc
    const slide = (1 - ease(frame, firstFrame, firstFrame + 14)) * 60;
    // thẻ ở chỗ trống cạnh mặt (mẫu Sang Huỳnh): mặc định dưới mặt; mặt thấp tới dải thẻ thì đặt ở khoảng trống giữa dấu góc và đỉnh đầu,
    // chữ thu theo khoảng trống đó (bản xem 28/11/2026: thẻ che cằm)
    const faceHeight = faceData.height || faceData.width * 0.6, placeAbove = (faceData.centerY + faceHeight / 2) * HEIGHT + HEIGHT * 0.03 > SAFE.overlayTop;
    const verticalFontSize = placeAbove ? Math.min(WIDTH * 0.07, ((faceData.centerY - faceHeight / 2) * HEIGHT - HEIGHT * 0.03 - BRAND_BOT - 24) / 7.5) : WIDTH * 0.07;
    return (
      <AbsoluteFill style={{opacity, filter: blurFilter}}>
        <div style={{position: 'absolute', left: SAFE.left, top: placeAbove ? BRAND_BOT + 24 : SAFE.overlayTop, transform: `translateY(${-slide}px)`}}>
          <ContentCard start={start} frame={frame} width={WIDTH - SAFE.left - SAFE.right} fontSize={verticalFontSize} title={title} lines={lines} number={number} wordStyleVariant={pickWordStyle(sceneId)} />
        </div>
      </AbsoluteFill>
    );
  }
  const personList = people(faceData);
  const target = anchoredPerson(personList, anchor || side);
  const minimumWidth = WIDTH * 0.2;
  const space = choosePlace(personList, minimumWidth, target);
  if (space.width < minimumWidth) return <PersonFrame sceneId={sceneId} start={start} anchor={anchor || side} content={{type: 'card', props: {title, lines, number}}} />;
  const cardWidth = Math.min(WIDTH * 0.34, space.width);
  const left = space.oppositeSide === 'left' ? space.x1 - cardWidth : space.x0;     // sát người được bám
  const slide = (1 - ease(frame, firstFrame, firstFrame + 14)) * 60 * (space.oppositeSide === 'right' ? 1 : -1);
  const fontSize = Math.min(HEIGHT * 0.055, cardWidth / 9);
  return (
    <AbsoluteFill style={{opacity, filter: blurFilter}}>
      <div style={{position: 'absolute', left, top: Math.max(HEIGHT * 0.17, BRAND_BOT + 40), transform: `translateX(${slide}px)`}}>
        <ContentCard start={start} frame={frame} width={cardWidth} fontSize={fontSize} title={title} lines={lines} number={number} wordStyleVariant={pickWordStyle(sceneId)} />
      </div>
    </AbsoluteFill>
  );
};

// Thanh tiến trình ý: nút 1…tong trên một đường, đường chạy tới nút `so`, thẻ tên ý dưới nút đó
const Progress = ({sceneId, start, number = 1, total = 3, label, name = ''}) => {
  const frame = useCurrentFrame();
  const lineLeft = SAFE.left * (IS_LANDSCAPE ? 2.2 : 1.3), lineRight = WIDTH - lineLeft, y = IS_LANDSCAPE ? HEIGHT * 0.4 : HEIGHT * 0.36;
  const nodePositions = Array.from({length: total}, (_, i) => lineLeft + (lineRight - lineLeft) * (total === 1 ? 0.5 : i / (total - 1)));
  const pathPosition = ease(frame, 4, 22, number - 1.6, number - 1, Easing.inOut(Easing.cubic));   // đường chạy từ ý trước tới ý này
  const xRun = lineLeft + (lineRight - lineLeft) * Math.max(0, pathPosition) / Math.max(1, total - 1);
  const nodeRadius = IS_LANDSCAPE ? HEIGHT * 0.034 : WIDTH * 0.04, fontSize = IS_LANDSCAPE ? HEIGHT * 0.075 : WIDTH * 0.085;
  const x = nodePositions[number - 1], popProgress = popSpring(frame, 18);
  return (
    <FullShell>
      <div style={{position: 'absolute', left: lineLeft, top: y - 3, width: lineRight - lineLeft, height: 6, borderRadius: 3, background: COLORS.line}} />
      <div style={{position: 'absolute', left: lineLeft, top: y - 3, width: xRun - lineLeft, height: 6, borderRadius: 3, background: COLORS.accent}} />
      {nodePositions.map((nodeX, i) => {
        const isLit = i < number - 1 || (i === number - 1 && frame >= 18);
        return <div key={i} style={{position: 'absolute', left: nodeX - nodeRadius, top: y - nodeRadius, width: nodeRadius * 2, height: nodeRadius * 2, borderRadius: '50%',
          background: isLit ? COLORS.accent : COLORS.background, border: `4px solid ${isLit ? COLORS.accent : COLORS.dim}`, display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: HEAD, fontWeight: 800, fontSize: nodeRadius * 1.05, color: isLit ? COLORS.onAccent : COLORS.dim,
          transform: i === number - 1 ? `scale(${1 + 0.18 * popProgress - 0.18 * ease(frame, 26, 36)})` : undefined}}>{i + 1}</div>;
      })}
      <div style={{position: 'absolute', top: y + nodeRadius * 2.1, left: Math.min(Math.max(SAFE.left, x - WIDTH * 0.3), WIDTH - SAFE.right - WIDTH * 0.6), width: WIDTH * 0.6,
        display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: Math.min(1, popProgress * 1.3), transform: `translateY(${(1 - popProgress) * 30}px)`}}>
        <>{label && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: fontSize * 0.32, letterSpacing: 4, color: COLORS.accent, textTransform: 'uppercase',
          marginBottom: fontSize * 0.12}}>{label}</div>}
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize, lineHeight: 1.04, textTransform: 'uppercase', color: COLORS.text,
          textAlign: 'center', textWrap: 'balance', whiteSpace: 'pre-line'}}><WordReveal text={name} startFrame={22} variant={pickWordStyle(sceneId)} /></div></>
      </div>
    </FullShell>
  );
};

// Mạch hình cạnh người: người giữ nguyên, hình vẽ thẳng vào khoảng trống sát người (không thẻ nền)
const BesidePerson = ({sceneId, start, content, anchor}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const faceData = FACES[sceneId] || {centerX: 0.5, centerY: 0.42, width: 0.18};
  const personList = people(faceData);
  const target = anchoredPerson(personList, anchor);
  const minimumWidth = WIDTH * (IS_LANDSCAPE ? 0.26 : 0.6);
  const space = choosePlace(personList, minimumWidth, target);
  if (space.width < minimumWidth || !content) return <PersonFrame sceneId={sceneId} start={start} anchor={anchor} content={content} />;
  const ContentComponent = CONTENT_COMPONENTS[content.type];
  const opacity = Math.min(ease(frame, 0, 10), ease(frame, duration - 6, duration, 1, 0, Easing.in(Easing.cubic)));
  const top = Math.max(BRAND_BOT + 30, SAFE.top), bottom = SAFE.bottom - 40;
  const contentRegion = contentArea(content);
  const contentScale = Math.min(1.3, space.width / (WIDTH * contentRegion.width), (bottom - top) / (HEIGHT * contentRegion.height));   // hình phấn của Ali lấp kín mảng trống cạnh người: được phóng tới 1,3 lần
  const centerX = (space.x0 + space.x1) / 2, centerY = (top + bottom) / 2;
  return (
    <AbsoluteFill style={{opacity, filter: opacity < 1 && frame > duration / 2 ? `blur(${(8 * (1 - opacity)).toFixed(2)}px)` : undefined}}>
      {/* không thêm mảng tối dưới hình (David 28/11/2026: "motion màu xanh … hiển thị trên vết loang màu đen khá xấu"): mẫu Ali chỉ vẽ phấn lên mảng vốn đã tối */}
      <div style={{position: 'absolute', left: centerX - WIDTH * (contentRegion.x + contentRegion.width / 2) * contentScale, top: centerY - HEIGHT * (contentRegion.y + contentRegion.height / 2) * contentScale, width: WIDTH, height: HEIGHT,
        transform: `scale(${contentScale})`, transformOrigin: '0 0'}}>
        {ContentComponent && <ContentComponent start={start} sceneId={sceneId} surface={false} {...content.props} />}
      </div>
    </AbsoluteFill>
  );
};

const Chapter = ({sceneId, start, number, label, name = ''}) => {
  const frame = useCurrentFrame();
  const lines = name.split('\n');
  const fontSize = IS_LANDSCAPE ? HEIGHT * 0.12 : WIDTH * 0.13;
  return (
    <FullShell>
      <div style={{position: 'absolute', left: SAFE.left * 1.4, top: Math.max(IS_LANDSCAPE ? HEIGHT * 0.22 : HEIGHT * 0.28, BRAND_BOT + 60)}}>
        {number != null && <div style={{position: 'absolute', left: -fontSize * 0.1, top: -fontSize * 1.1, fontFamily: HEAD, fontWeight: 800, fontSize: fontSize * 2.4,
          color: COLORS.text, opacity: 0.06 * ease(frame, 0, 12), lineHeight: 1}}>{String(number).padStart(2, '0')}</div>}
        {label && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: fontSize * 0.22, letterSpacing: 4, color: COLORS.accent, textTransform: 'uppercase',
          opacity: ease(frame, 4, 12), marginBottom: fontSize * 0.15}}>{label}</div>}
        {lines.map((line, i) => {
          return <div key={i} style={{fontFamily: HEAD, fontWeight: 800, fontSize, lineHeight: 1.02, textTransform: 'uppercase',
            color: i === lines.length - 1 && lines.length > 1 ? COLORS.accent : COLORS.text}}><WordReveal text={line} startFrame={8 + i * 5} variant={pickWordStyle(sceneId)} /></div>;
        })}
      </div>
    </FullShell>
  );
};

// ===== Thêm 20/11/2026 (học kênh MagentX) =====
// Một nguồn hình: ảnh (public/images), video gốc từ giây `tu`, video khác trong public, hoặc ô chữ
const Media = ({source = {}, start, fit = 'cover', fontSize = 40}) => {
  if (source.photo) return <Img src={staticFile(`images/${source.photo}`)} style={{width: '100%', height: '100%', objectFit: fit, objectPosition: source.position || '50% 50%'}} />;
  if (source.video) return <OffthreadVideo src={staticFile(source.video === 'original' ? 'source.mp4' : source.video)} trimBefore={secondsToFrames(source.from ?? start)} muted
    style={{width: '100%', height: '100%', objectFit: fit, objectPosition: source.position || '50% 50%'}} />;
  return <div style={{width: '100%', height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center', padding: fontSize * 0.5, boxSizing: 'border-box',
    background: COLORS.card, fontFamily: BODY, fontWeight: 700, fontSize, lineHeight: 1.2, color: COLORS.text, textAlign: 'center', textWrap: 'balance'}}>{source.text || ''}</div>;
};
const Mark = ({isRight, radius}) => (
  <div style={{position: 'absolute', left: -radius * 0.35, bottom: -radius * 0.35, width: radius * 2, height: radius * 2, borderRadius: '50%', background: isRight ? COLORS.good : COLORS.bad,
    display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 6px 20px rgba(${COLORS.shadowRgb},0.5)`}}>
    <svg width={radius * 1.1} height={radius * 1.1} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round">
      {isRight ? <path d="M5 12.5l4.5 4.5L19 7.5" /> : <path d="M6 6l12 12M18 6L6 18" />}</svg>
  </div>
);
// Khung đừng/hãy: cặp đang nói = cặp cuối đã tới; mỗi cặp mới vào lại cùng chỗ (khuôn lặp)
const RightOrWrongPanel = ({start, frame, width, height = Infinity, pairs = [], wrongText = 'ĐỪNG', rightText = 'HÃY'}) => {
  const reached = pairs.filter((pair) => relativeFrame(pair.at ?? start, start) <= frame);
  const current = reached[reached.length - 1] || pairs[0];
  if (!current) return null;
  const wrongFrame = relativeFrame(current.at ?? start, start), rightFrame = relativeFrame(current.rightAt ?? current.at ?? start, start);
  const columnWidth = (width - width * 0.06) / 2, tileHeight = Math.min(columnWidth * 0.75, (height - columnWidth * 0.42) * 0.8), fontSize = Math.min(columnWidth * 0.2, tileHeight * 0.3);
  const opacityAt = (atFrame) => Math.min(1, popSpring(frame, atFrame) * 1.3), offsetAt = (atFrame) => (1 - popSpring(frame, atFrame)) * 26;
  const Column = ({isRight, appearFrame, source}) => (
    <div style={{width: columnWidth, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: fontSize * 0.3, opacity: opacityAt(appearFrame), transform: `translateY(${offsetAt(appearFrame)}px)`}}>
      <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: fontSize * 1.25, lineHeight: 1, color: isRight ? COLORS.good : COLORS.bad, textTransform: 'uppercase',
        textShadow: `0 4px 16px rgba(${COLORS.shadowRgb},0.6)`}}>{isRight ? rightText : wrongText}</div>
      <div style={{position: 'relative', width: columnWidth * 0.86, height: tileHeight}}>
        <div style={{width: '100%', height: '100%', borderRadius: fontSize * 0.5, overflow: 'hidden', border: `3px solid ${isRight ? COLORS.good : COLORS.bad}`,
          boxShadow: `0 20px 60px rgba(${COLORS.shadowRgb},0.5)`, filter: isRight ? undefined : 'saturate(0.7)'}}><Media source={source} start={start} fontSize={fontSize * 0.62} /></div>
        <Mark isRight={isRight} radius={fontSize * 0.62} />
      </div>
    </div>
  );
  return (
    <div key={pairs.indexOf(current)} style={{width, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: fontSize * 0.45}}>
      {current.label && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: fontSize * 0.62, letterSpacing: 3, color: COLORS.text, textTransform: 'uppercase',
        opacity: opacityAt(wrongFrame), textShadow: `0 3px 12px rgba(${COLORS.shadowRgb},0.7)`}}>{current.label}</div>}
      <div style={{display: 'flex', justifyContent: 'space-between', width: '100%'}}>
        <Column isRight={false} appearFrame={wrongFrame} source={current.wrong} />
        {frame >= rightFrame ? <Column isRight appearFrame={rightFrame} source={current.right} /> : <div style={{width: columnWidth}} />}
      </div>
    </div>
  );
};
const RightOrWrong = ({sceneId, start, ...sceneProps}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const faceData = FACES[sceneId] || {centerX: 0.5, centerY: 0.42, width: 0.18, height: 0.3};
  const opacity = Math.min(ease(frame, 0, 10), ease(frame, duration - 6, duration, 1, 0, Easing.in(Easing.cubic)));
  const areaTop = Math.max(SAFE.top, BRAND_BOT + 40);
  if (!IS_LANDSCAPE) {
    const panelWidth = WIDTH - SAFE.left - SAFE.right, neededHeight = panelWidth * 0.36 + panelWidth * 0.2;   // nhãn + chữ đừng/hãy + ô
    const faceTop = (faceData.centerY - (faceData.height || 0.3) / 2) * HEIGHT;
    if (areaTop + neededHeight + 30 > faceTop) return <PersonFrame sceneId={sceneId} start={start} personAtBottom content={{type: 'right-or-wrong', props: sceneProps}} />;   // không che mặt
    return <AbsoluteFill style={{opacity}}><div style={{position: 'absolute', left: SAFE.left, top: areaTop}}>
      <RightOrWrongPanel start={start} frame={frame} width={panelWidth} height={faceTop - areaTop - 30} {...sceneProps} /></div></AbsoluteFill>;
  }
  const personList = people(faceData), space = choosePlace(personList, WIDTH * 0.3, anchoredPerson(personList));
  if (space.width < WIDTH * 0.3) return <PersonFrame sceneId={sceneId} start={start} content={{type: 'right-or-wrong', props: sceneProps}} />;
  const panelWidth = Math.min(WIDTH * 0.4, space.width);
  return <AbsoluteFill style={{opacity}}><div style={{position: 'absolute', left: space.oppositeSide === 'left' ? space.x1 - panelWidth : space.x0, top: areaTop + HEIGHT * 0.04}}>
    <RightOrWrongPanel start={start} frame={frame} width={panelWidth} height={SAFE.bottom - areaTop - HEIGHT * 0.2} {...sceneProps} /></div></AbsoluteFill>;
};

// Đối chiếu song song (MagentX reel 272 nghìn lượt, đo 28/11/2026 — layout-design/reference-sources/magentx-2026-11-20.md "Giao diện đo"):
// dọc: khung trên y 0,226–0,542 và khung dưới y 0,587–0,905, mẫu tràn ngang, góc vuông, không viền, không bóng, (khuôn này đổi sang khung bo tròn theo góp ý của David);
// nền ngoài là chính video làm mờ tối. Nhãn viên thuốc góc trên trái mỗi khung. Hai khung có ngay từ đầu cảnh (mẫu cắt thẳng, không trượt).
// Màu, font, nét theo bộ nhận diện chung (design-tokens.js); chỉ bố cục, thứ tự hiện, nhịp lấy từ mẫu.
// Ngang: mẫu không có — đặt trái / phải cùng kiểu.
// Góp ý của David (xác nhận hai lần 30/11/2026, layout.md mục "Khung bo tròn cho hình chèn"): hình chèn nằm trong khung bo tròn bốn góc,
// cách mép khung hình một khoảng nhỏ; góp ý này đứng trên giao diện góc vuông của mẫu.
const EDGE_MARGIN = Math.min(WIDTH, HEIGHT) * 0.04, CORNER_RADIUS = Math.min(WIDTH, HEIGHT) * 0.045;   // khoảng cách tới mép, bán kính bo góc
const TopBottom = ({start, top = {}, bottom = {}}) => {
  const firstBox = IS_LANDSCAPE ? {x: EDGE_MARGIN, y: HEIGHT * 0.16, width: WIDTH * 0.495 - EDGE_MARGIN * 1.5, height: HEIGHT * 0.62} : {x: EDGE_MARGIN, y: HEIGHT * 0.226, width: WIDTH - EDGE_MARGIN * 2, height: HEIGHT * 0.316};
  const secondBox = IS_LANDSCAPE ? {...firstBox, x: WIDTH * 0.505 + EDGE_MARGIN * 0.5} : {x: EDGE_MARGIN, y: HEIGHT * 0.587, width: WIDTH - EDGE_MARGIN * 2, height: HEIGHT * 0.318};
  const pillHeight = IS_LANDSCAPE ? HEIGHT * 0.045 : HEIGHT * 0.027;   // cao viên thuốc
  const PILLS = [{surface: COLORS.accent, text: COLORS.onAccent}, {surface: COLORS.card, text: COLORS.text}];   // nhãn viên thuốc theo bộ nhận diện chung
  const MediaBox = ({box, source, pillIndex}) => (
    <div style={{position: 'absolute', left: box.x, top: box.y, width: box.width, height: box.height, overflow: 'hidden', borderRadius: CORNER_RADIUS, boxShadow: '0 18px 50px rgba(0,0,0,0.45)'}}>
      <Media source={source} start={start} fontSize={pillHeight * 0.9} />
      {source.label && <div style={{position: 'absolute', left: WIDTH * (IS_LANDSCAPE ? 0.015 : 0.028), top: HEIGHT * (IS_LANDSCAPE ? 0.025 : 0.014), height: pillHeight, padding: `0 ${pillHeight * 0.55}px`,
        borderRadius: pillHeight, background: PILLS[pillIndex].surface, display: 'flex', alignItems: 'center', fontFamily: BODY, fontWeight: 700,
        fontSize: pillHeight * 0.6, color: PILLS[pillIndex].text, textTransform: 'uppercase'}}>{source.label}</div>}
    </div>
  );
  return (
    <AbsoluteFill style={{background: COLORS.background}}>
      <AbsoluteFill style={{overflow: 'hidden'}}><OffthreadVideo src={staticFile('source.mp4')} trimBefore={secondsToFrames(start)} muted
        style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(30px) brightness(0.3)', transform: 'scale(1.1)'}} /></AbsoluteFill>
      <MediaBox box={firstBox} source={top} pillIndex={0} /><MediaBox box={secondBox} source={bottom} pillIndex={1} />
    </AbsoluteFill>
  );
};

// Hình toàn khung + người nói trong ô tròn (MagentX reel 964 nghìn lượt, đo 28/11/2026): hình tràn khung, không lớp tối; ô tròn không viền,
// không bóng, đường kính 0,352 bề ngang, tâm giữa ngang ở y 0,72 (dọc); phụ đề nằm trên ô. Ngang: mẫu không có — góc dưới phải cùng kiểu.
const CircleBox = ({sceneId, start, image, content, keepCaptions}) => {
  const faceData = FACES[sceneId] || {centerX: 0.5, centerY: 0.42, width: 0.18, height: 0.3};
  const diameter = IS_LANDSCAPE ? HEIGHT * 0.34 : WIDTH * 0.352;
  // Cảnh giữ phụ đề (keepCaptions) ở khung dọc: ô tròn dời lên trên vùng phụ đề, lệch trái, để phụ đề không đè mặt trong ô.
  const centerX = IS_LANDSCAPE ? WIDTH - SAFE.right - diameter / 2 : keepCaptions ? EDGE_MARGIN * 2 + diameter / 2 : WIDTH / 2;
  const centerY = IS_LANDSCAPE ? HEIGHT - SAFE.left - diameter / 2 - HEIGHT * 0.08 : keepCaptions ? HEIGHT * 0.66 - diameter / 2 - HEIGHT * 0.04 : HEIGHT * 0.72;
  const headSize = Math.max(faceData.height * HEIGHT, faceData.width * WIDTH) * 2.3, scale = diameter / headSize;   // ô = mặt + tóc + vai
  const ContentComponent = content && CONTENT_COMPONENTS[content.type];
  return (
    <AbsoluteFill style={{background: COLORS.background}}>
      {image && <AbsoluteFill style={{overflow: 'hidden'}}><OffthreadVideo src={staticFile('source.mp4')} trimBefore={secondsToFrames(start)} muted
        style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(30px) brightness(0.3)', transform: 'scale(1.1)'}} /></AbsoluteFill>}
      {image ? <div style={{position: 'absolute', left: EDGE_MARGIN, top: EDGE_MARGIN, right: EDGE_MARGIN, bottom: EDGE_MARGIN, borderRadius: CORNER_RADIUS, overflow: 'hidden', boxShadow: '0 18px 50px rgba(0,0,0,0.45)'}}>
        <Media source={image} start={start} /></div> : ContentComponent ? <ContentComponent start={start} sceneId={sceneId} surface={false} {...content.props} /> : null}
      <div style={{position: 'absolute', left: centerX - diameter / 2, top: centerY - diameter / 2, width: diameter, height: diameter, borderRadius: '50%', overflow: 'hidden'}}>
        <OffthreadVideo src={staticFile('source.mp4')} trimBefore={secondsToFrames(start)} muted
          style={{position: 'absolute', left: diameter / 2 - faceData.centerX * WIDTH * scale, top: diameter / 2 - faceData.centerY * HEIGHT * scale, width: WIDTH * scale, height: HEIGHT * scale, maxWidth: 'none'}} />
      </div>
    </AbsoluteFill>
  );
};

// Thẻ câu hỏi (phỏng vấn): dưới mặt người, vạch màu nhấn bên trái
const Question = ({start, quote = '', at, label}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const appearFrame = relativeFrame(at ?? start, start), popProgress = popSpring(frame, appearFrame), opacity = Math.min(Math.min(1, popProgress * 1.3), ease(frame, duration - 6, duration, 1, 0));
  const cardWidth = IS_LANDSCAPE ? WIDTH * 0.42 : WIDTH - SAFE.left - SAFE.right, fontSize = IS_LANDSCAPE ? HEIGHT * 0.04 : WIDTH * 0.052;
  return (
    <AbsoluteFill style={{opacity}}>
      <div style={{position: 'absolute', left: SAFE.left, top: SAFE.overlayTop, width: cardWidth, display: 'flex', gap: fontSize * 0.45,
        transform: `translateX(${(1 - popProgress) * -40}px)`}}>
        <div style={{flex: 'none', width: Math.max(6, fontSize * 0.16), borderRadius: 4, background: COLORS.accent}} />
        <div style={{padding: `${fontSize * 0.4}px ${fontSize * 0.6}px`, borderRadius: fontSize * 0.4, background: `rgba(${COLORS.cardRgb},0.94)`,
          boxShadow: `0 14px 40px rgba(${COLORS.shadowRgb},${COLORS.shadowOpacity})`}}>
          {label && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: fontSize * 0.5, letterSpacing: 3, color: COLORS.accent, textTransform: 'uppercase', marginBottom: fontSize * 0.2}}>{label}</div>}
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize, lineHeight: 1.25, color: COLORS.text, textWrap: 'balance'}}>
            <WordReveal text={quote} startFrame={appearFrame + 2} variant="ink" /></div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const Layout = ({variant = 'person-box', ...sceneProps}) =>
  variant === 'side-card' ? <SideCard {...sceneProps} /> : variant === 'chapter' ? <Chapter {...sceneProps} /> : variant === 'progress' ? <Progress {...sceneProps} />
    : variant === 'right-or-wrong' ? <RightOrWrong {...sceneProps} /> : variant === 'top-bottom' ? <TopBottom {...sceneProps} /> : variant === 'circle-box' ? <CircleBox {...sceneProps} />
    : variant === 'question' ? <Question {...sceneProps} />
    : variant === 'beside-person' ? <BesidePerson {...sceneProps} />
      : variant === 'contents' ? <PersonFrame {...sceneProps} content={{type: 'contents', props: {title: sceneProps.title, items: sceneProps.items}}} /> : <PersonFrame {...sceneProps} />;
