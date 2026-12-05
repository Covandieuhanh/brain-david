#!/usr/bin/env node
// SOÁT CẢNH TRƯỚC KHI RENDER (khối 17, 2026-11-06): đọc kịch bản, báo lỗi đo được — không sửa gì, không render.
//   node review-scenes.mjs <dự án>     → in ra + ghi checks/scene-review.md · mã thoát 1 nếu có P0
// Mỗi lỗi một dòng: t=… · cảnh · vấn đề → cách sửa.
//   P0 hỏng hình / sai nội dung — phải sửa · P1 làm yếu video — nên sửa · P2 tinh chỉnh, giữ có chủ đích được
// Không thay việc xem bằng mắt (checks/stills.jpg, checks/contact-sheet.jpg): chỉ bắt trước những lỗi đo được.
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {readWordTimestamps, alignTimestamp} from './timestamps-from-speech.mjs';

const projectDirectory = path.resolve((process.argv[2] || '').replace(/^~/, process.env.HOME));
const sourceDirectory = path.join(projectDirectory, 'motion/src');
if (!process.argv[2] || !fs.existsSync(sourceDirectory)) { console.error('cách dùng: review-scenes.mjs <dự án>'); process.exit(2); }
const importSource = (file) => import(pathToFileURL(path.join(sourceDirectory, file)).href);
const read = (file) => { try { return fs.readFileSync(path.join(sourceDirectory, file), 'utf8'); } catch { return ''; } };

let list = [], duration = 0, HORIZONTAL = false, HAS_PERSON = false, KEEP_ORIGINAL_FRAME = false, FACES = {}, fps = 0, sampleFrame;
if (fs.existsSync(path.join(sourceDirectory, 'scenes.js'))) {
  list = (await importSource('scenes.js')).SCENES || [];
  const project = (await importSource('projects.js')).default; duration = project.duration || 0; HORIZONTAL = project.width > project.height && !project.podcast;
  fps = project.fpsNumerator / (project.fpsDenominator || 1);
  let pillar = false;
  if (fs.existsSync(path.join(sourceDirectory, 'output.js'))) pillar = (await importSource('output.js')).default?.layout === 'pillar';
  sampleFrame = pillar || project.width > project.height ? 'horizontal' : project.width < project.height ? 'vertical' : 'square';
  HAS_PERSON = !project.podcast;   // khuôn 1 video: người nói trên hình (podcast chỉ tiếng thì không)
  KEEP_ORIGINAL_FRAME = HAS_PERSON && project.keepOriginalFrame === true;
  try { FACES = (await importSource('faces.js')).default || {}; } catch {}
} else if (fs.existsSync(path.join(sourceDirectory, 'cut-list.js'))) {   // ghép vlog, highlight người nói: lớp phủ phẳng, không có props
  const cutList = await importSource('cut-list.js');
  list = (cutList.OVERLAYS || []).map((overlay, index) => ({id: overlay.id || `${overlay.type}-${index + 1}`, ...overlay}));
  fps = cutList.FPS;
  duration = cutList.TOTAL || 0;   // TOTAL của khuôn ghép đã là giây (19/11/2026: chia FPS lần nữa → độ dài sai, giữ cảnh tính sai)
}
let PROFILE = {};
try { PROFILE = JSON.parse(read('profile.json')); } catch {}
const {holdEnds} = await importSource('library/hold-scene.js');
const illustrationSettings = PROFILE.illustration_scene || {}, EXIT_SECONDS = illustrationSettings.exit_seconds ?? 0.3, LABEL_MAX_WORDS = illustrationSettings.label_max_words ?? Infinity;   // không trần cứng (2026-11-07)

const icons = new Set([...read('library/icons.jsx').matchAll(/^\s*'?([a-zA-Z-]+)'?:\s*[\[(<'`]/gm)].map((match) => match[1]));
const modes = (file) => new Set([...read(file).matchAll(/mode === '([a-z-]+)'/g)].map((match) => match[1]));
const MODES = {illustration: new Set(['single', 'flow', 'versus', 'count', 'list']), diagram: modes('library/diagram.jsx')};
const FULL = new Set(['illustration', 'diagram', 'action', 'callToAction', 'card', 'montage', 'recap', 'converge', 'master', 'generations', 'build']);

const FULL_FRAME_GRAPHIC_TYPES = new Set(['illustration', 'diagram', 'card', 'converge', 'master', 'generations', 'build']);

const words = (text) => String(text ?? '').replace(/\*/g, '').trim().split(/\s+/).filter(Boolean).length;
const need = (text) => 0.5 + 0.3 * words(text);          // đủ đọc: 0,5 s + 0,3 s mỗi từ
const formatSeconds = (seconds) => (Math.round(seconds * 10) / 10).toFixed(1).replace('.', ',');
const lines = {P0: [], P1: [], P2: []};
// --official (lệnh xuất chính thức, phiếu việc quy trình phiếu việc (mã A10)): thiếu lập luận bắt buộc của kế hoạch cảnh (chẩn đoán, Thẩm mỹ, Loại,
// Cần · Vì · Làm, Nguồn kho, Yêu cầu) là lỗi chặn P0, không còn là nhắc P1. Xem thử sớm (không cờ) vẫn chỉ nhắc.
const OFFICIAL = process.argv.includes('--official');
const REQUIRED_PLAN = /chưa chẩn đoán|Thẩm mỹ:|"Loại:"|principles\.json|"Cần:|Cần: · Vì: · Làm:|không phải tên nguyên lý|chưa chỉ rõ mẫu|"Yêu cầu:"/;
const addFinding = (level, time, id, message, fix) => {
  if (OFFICIAL && level === 'P1' && REQUIRED_PLAN.test(message)) level = 'P0';
  lines[level].push(`t=${formatSeconds(time)} · ${id} · ${message} → ${fix}`);
};

const flat = (scene) => ({...scene, ...(scene.props || {})});
const held = Object.fromEntries(holdEnds(list, duration || Infinity, PROFILE).map((scene) => [scene.id, scene]));

let speechWords;
for (const raw of list) {
  for (const timestampRequest of raw.speechMarks || []) {
    try {
      if (typeof timestampRequest.field !== 'string' || !timestampRequest.field) throw new Error('Thiếu trường mốc trong mã cảnh');
      const subtitlePath = path.join(projectDirectory, 'checks/cleanup/word-timestamps.srt');
      speechWords ??= readWordTimestamps(fs.readFileSync(subtitlePath, 'utf8'));
      const {frame, at} = alignTimestamp(speechWords, timestampRequest, fps);
      const actualValue = timestampRequest.field.split('.').reduce((value, key) => value?.[key], raw);
      // chữ hiện từ 1 giây trước lời tới chậm nhất 0,2 giây sau lời (David xác nhận hai lần 01/12/2026: người xem dễ hiểu là mục tiêu cao nhất)
      if (!Number.isFinite(actualValue) || actualValue < at - 1.0 - 0.5 / fps || actualValue > at + 0.2 + 0.5 / fps)
        throw new Error(`${timestampRequest.field} phải trong khoảng ${(at - 1).toFixed(2)}–${(at + 0.2).toFixed(2)} s (1 giây trước tới 0,2 giây sau lời “${timestampRequest.phrase}”, lời ở khung ${frame})`);
      if (at < raw.start || at >= raw.end) throw new Error('Mốc lời nằm ngoài cảnh');
    } catch (error) {
      addFinding('P0', raw.start, raw.id, error.message, 'đối chiếu tiếng của video đã làm sạch và chạy timestamps-from-speech.mjs');
    }
  }
  const scene = flat(raw), end = held[scene.id]?.end ?? scene.end, last = end - EXIT_SECONDS;
  if (!(scene.end > scene.start)) { addFinding('P0', scene.start, scene.id, `hết (${scene.end}) không sau đầu (${scene.start})`, 'sửa mốc cảnh'); continue; }
  if (scene.type in MODES && MODES[scene.type].size && !MODES[scene.type].has(scene.mode || (scene.type === 'illustration' ? 'single' : 'layers')))
    addFinding('P0', scene.start, scene.id, `không có kiểu "${scene.mode}"`, 'dùng kiểu trong khối cảnh minh hoạ (khối 07)');
  const items = Array.isArray(scene.items) ? scene.items.filter((item) => item && typeof item === 'object' && !Array.isArray(item)) : [];
  for (const item of items) {
    if (item.icon && icons.size && !icons.has(item.icon)) addFinding('P0', item.at ?? scene.start, scene.id, `không có biểu tượng "${item.icon}"`, 'đổi tên hoặc vẽ thêm ở icons.jsx');
    if (item.at != null && (item.at < scene.start - 0.01 || item.at >= last)) addFinding('P0', item.at, scene.id, `"${item.label || item.icon || 'phần tử'}" hiện ngoài cảnh (${formatSeconds(scene.start)}–${formatSeconds(last)})`, 'dời mốc at hoặc kéo dài cảnh');
  }
  // màn trống đầu cảnh (11/11/2026: illus flow 63,4 s mà phần tử đầu 67,6 s → 4 s nền tối che người, không chữ)
  const firstAt = Math.min(...items.map((item) => item.at ?? scene.start), scene.counter ? scene.counter.at ?? scene.start : Infinity);
  if ((scene.type === 'illustration' || scene.type === 'diagram') && items.length && firstAt - scene.start > 1.2)
    addFinding('P0', scene.start, scene.id, `màn trống ${formatSeconds(firstAt - scene.start)} s đầu cảnh (phần tử đầu hiện lúc ${formatSeconds(firstAt)})`, `dời start về ~${formatSeconds(firstAt - 0.5)}`);
  // kiểu chưa chạy đúng ở khung ngang (11/11/2026, video cuộc gọi): kinetic không hiện, action đẩy câu trích xuống đáy
  // lower (22/11/2026, episode-dji0022-2111): ở khung ngang không hiện gì mà phụ đề vẫn nhường → trống chữ
  if (HORIZONTAL && (scene.type === 'kinetic' || scene.type === 'action' || scene.type === 'lower'))
    addFinding('P0', scene.start, scene.id, `kiểu "${scene.type}" lỗi ở khung ngang`, 'dùng cảnh tự vẽ ở chỗ trống (drawing) hoặc layout side-card');
  const isFullFrameGraphic = FULL_FRAME_GRAPHIC_TYPES.has(scene.type)
      || (scene.type === 'layout' && ['chapter', 'progress'].includes(scene.variant))
      || (scene.type === 'drawing' && scene.originalFrame === false);
  if (KEEP_ORIGINAL_FRAME && isFullFrameGraphic && !String(scene.fullFrameData || '').trim())
    // Cảnh toàn khung thay hẳn hình người nên không vướng luật tránh người (David 05/12/2026); chỉ cần ghi vì sao ý cần toàn khung.
    addFinding('P0', scene.start, scene.id, 'đồ họa che hết hình gốc mà chưa ghi lý do', 'ghi ở props.fullFrameData vì sao ý cần nhìn toàn khung (sơ đồ, đối chiếu, mức đo, chuyển phần); ý ngắn nói kèm người thì dùng layout beside-person hoặc person-box');
  // Các kiểu có thể thay đổi hình gốc cần xem thử, vì tên kiểu không chứng minh mặt bị che.
  if (HAS_PERSON && !scene.noPerson && (FULL.has(scene.type) || scene.backgroundStyle === 'blurred-person' ||
      (scene.type === 'layout' && ['person-box', 'chapter', 'contents', 'top-bottom', 'circle-box'].includes(scene.variant))))
    addFinding('P1', scene.start, scene.id, 'bố cục tác động đến hình gốc', 'xem đầu, giữa, cuối và điểm chuyển cảnh; giữ rõ mặt người đang nói');
  if (HORIZONTAL && scene.type === 'card' && (scene.steps || scene.items || []).length > 4)
    addFinding('P1', scene.start, scene.id, `thẻ ${(scene.steps || scene.items).length} dòng tràn ở khung ngang`, 'dùng layout side-card / contents');
  if (scene.counter && typeof scene.counter.to !== 'number') addFinding('P0', scene.start, scene.id, 'con số không phải dạng số', 'ghi num.to là số');

  // đủ thời gian đọc: mỗi chữ tính từ lúc hiện tới lúc bị thay / cảnh mờ
  const middleItems = scene.mode === 'handoff' ? items.slice(1, -1) : scene.mode === 'state-change' ? items : [];
  const checkReading = (text, shownAt, hiddenAt) => { if (words(text) && shownAt < hiddenAt && hiddenAt - shownAt + 0.01 < need(text)) addFinding('P1', shownAt, scene.id, `"${text}" chỉ hiện ${formatSeconds(hiddenAt - shownAt)} s, cần ${formatSeconds(need(text))} s`, 'dời lúc hiện sớm hơn, kéo dài cảnh hoặc rút chữ'); };
  if (middleItems.length) {
    const sorted = [...middleItems].sort((first, second) => (first.at ?? scene.start) - (second.at ?? scene.start));
    sorted.forEach((item, index) => checkReading(item.label, item.at ?? scene.start, index < sorted.length - 1 ? sorted[index + 1].at : last));
  } else for (const item of items) checkReading(item.label, item.at ?? scene.start, last);
  // nhãn tóm tắt: phải kịp đọc (P1). Câu trích chạy theo lời (quote) không tính: người xem đang nghe đúng câu đó.
  // Thẻ tít / màn chốt có độ dài theo hồ sơ riêng (khối 06, 08) → chỉ nhắc P2 khi thiếu hẳn hơn 1 s.
  if (scene.label) checkReading(scene.label, scene.start, last);
  const mainText = scene.text || (Array.isArray(scene.lines) ? scene.lines.join(' ') : '');
  if (mainText && last - scene.start + 1 < need(mainText)) addFinding('P2', scene.start, scene.id, `"${mainText}" chỉ hiện ${formatSeconds(last - scene.start)} s, cần ${formatSeconds(need(mainText))} s`, 'cân nhắc rút chữ');

  if (scene.type === 'drawing' && !scene.drawing) addFinding('P0', scene.start, scene.id, 'cảnh tự vẽ thiếu props.drawing (tên component trong custom/entry.js)', 'đặt drawing: \'ComponentName\'');
  if (scene.type === 'emphasis' && !(scene.text || scene.icon || scene.zoom > 1 || scene.darken)) addFinding('P0', scene.start, scene.id, 'điểm nhấn trống (không chữ, biểu tượng, zoom hay làm tối)', 'thêm ít nhất một kiểu');
  // bố cục (layout.jsx): chữ trong thẻ phải hiện trong cảnh; không giới hạn số dòng — tự cân theo khung (dọc: ít thứ cùng lúc)
  if (scene.type === 'layout') for (const line of [...(scene.lines || []), ...((scene.content && scene.content.props && scene.content.props.lines) || [])])
    if (line.at != null && (line.at < scene.start - 0.01 || line.at >= scene.end)) addFinding('P0', line.at, scene.id, `dòng "${line.text}" hiện ngoài cảnh`, 'dời mốc at hoặc kéo dài cảnh');
  // ít chữ (selection-guide.md bước 4a, 20/11/2026): nhãn mỗi nút sơ đồ / minh hoạ 1–3 chữ nguyên văn
  if (scene.type === 'illustration' || scene.type === 'diagram') for (const item of items)
    if (item.label && words(item.label) > 4) addFinding('P1', item.at ?? scene.start, scene.id, `nhãn "${item.label}" ${words(item.label)} chữ — hình nói thay lời thì ít chữ`, 'rút còn 1–3 chữ đắt nhất (nguyên văn)');
  // một chỗ sáng: tầng / cột ≥ 3 mục mà không bật singlePoint → mục sáng cố định, không theo lời
  if (scene.type === 'diagram' && (scene.mode === 'layers' || scene.mode === 'columns') && items.length >= 3 && !scene.singlePoint)
    addFinding('P2', scene.start, scene.id, `"${scene.mode}" ${items.length} mục, chỗ sáng không theo lời`, 'thêm singlePoint: true nếu các mục được nói lần lượt');
  if (scene.type === 'illustration' && scene.label && words(scene.label) > LABEL_MAX_WORDS) addFinding('P1', scene.start, scene.id, `nhãn "${scene.label}" ${words(scene.label)} chữ (tối đa ${LABEL_MAX_WORDS})`, 'rút còn cụm đắt nhất');

  // đứng yên quá lâu: phần tử cuối đã hiện + đã đủ đọc mà cảnh còn hơn 3 s
  if ((scene.type === 'illustration' || scene.type === 'diagram') && !scene.compact) {   // compact: khuôn dọc có chữ chính chạy theo lời, không đứng yên
    const lastAt = Math.max(scene.start, ...items.map((item) => item.at ?? scene.start), scene.counter ? scene.counter.at + (scene.counter.duration || 1.2) : 0);
    const texts = [scene.label, ...items.map((item) => item.label)].filter(Boolean);
    const rest = last - lastAt - Math.max(0, ...texts.map(need));
    if (rest > 3) addFinding('P2', lastAt, scene.id, `hình đứng yên ${formatSeconds(rest)} s sau khi đọc xong`, 'rút cảnh hoặc thêm phần tử theo lời');
  }
}

// chồng cảnh toàn màn hình
const fullScreenScenes = list.map(flat).filter((scene) => FULL.has(scene.type)).sort((first, second) => first.start - second.start);
for (let index = 1; index < fullScreenScenes.length; index++) if (fullScreenScenes[index].start < fullScreenScenes[index - 1].end - 0.01)
  addFinding('P1', fullScreenScenes[index].start, fullScreenScenes[index].id, `chồng lên "${fullScreenScenes[index - 1].id}" (hết ${formatSeconds(fullScreenScenes[index - 1].end)})`, 'dời mốc, mỗi lúc một điểm nhìn');
// không hai cảnh cùng kiểu liền nhau (khối 07, 2026-11-10); cảnh vẽ tiếp cùng mạch (fromStep) được nối
const visualKind = (scene) => scene.type === 'emphasis' ? `emphasis:${scene.icon ? 'icon' : scene.text ? 'text' : scene.zoom > 1 ? 'zoom' : 'darken'}`
  : [scene.type, scene.type === 'drawing' ? scene.drawing : null, scene.mode || scene.variant].filter(Boolean).join(':');   // cảnh tự vẽ: tên component + props.variant (dạng hình)
// Nhóm theo hình người xem thấy. Đổi nội dung trong cùng ô nhãn không tạo ra cách kể khác.
const visualGroupOf = (scene) => {
  if (scene.type === 'emphasis' || scene.type === 'pow') return 'emphasis-beside-person';
  if (scene.type === 'layout' && scene.variant === 'side-card' && (scene.lines || []).length <= 1) return 'emphasis-beside-person';
  if (scene.type === 'drawing' && scene.drawing === 'StitchLine') {
    const kind = ['quote', 'nameTag'].find((key) => scene[key]);
    return `StitchLine:${kind || 'other'}`;
  }
  return visualKind(scene);
};
const usageOf = (scene) => scene.type === 'drawing' && scene.drawing === 'StitchLine' ? visualGroupOf(scene) : visualKind(scene);
const FIXED_TYPES = new Set(['headsUpDisplay', 'title', 'pinTitle', 'teaserTag', 'callToAction', 'hook', 'round', 'outro', 'location', 'action']);
const visualContentScenes = list.map(flat).filter((scene) => !FIXED_TYPES.has(scene.type));
// Kiểm lựa chọn theo từng ý bằng mã cảnh và mốc kích hoạt thực tế.
if (process.argv.includes('--motion-plan') || process.argv.includes('--motion-preview')) {
  const preview = process.argv.includes('--motion-preview');
  const errors = OFFICIAL || preview ? 'P0' : 'P1';
  const report = (time, id, message, fix) => addFinding(errors, time, id, message, fix);
  const sceneById = new Map(visualContentScenes.map((scene) => [scene.id, scene]));
  const bindings = new Map();
  let plan;
  try { plan = JSON.parse(fs.readFileSync(path.join(projectDirectory, 'checks/motion-plan.json'), 'utf8')); } catch {}
  if (!Array.isArray(plan) || !plan.length) {
    report(0, 'motion-plan.json', 'thiếu bản đồ đoạn ý', 'lập bản đồ ý trước khi duyệt cảnh');
  } else {
    for (const segment of plan) {
      if (!Array.isArray(segment.scenes)) {
        report(segment.start, segment.id, 'thiếu danh sách cảnh của ý', 'ghi scenes hoặc dùng [] và giải thích cách giữ hình nền');
        continue;
      }
      for (const binding of segment.scenes) {
        const {id, cue, effect, trigger = 'start'} = binding;
        const scene = sceneById.get(id);
        if (!scene || effect !== usageOf(scene)) {
          report(segment.start, id, 'mã cảnh hoặc hiệu ứng lệch bản dựng', 'đối chiếu mục Cách thể hiện trong mã');
          continue;
        }
        if (!sampleFrame || binding.sourceFrame !== sampleFrame ||
            typeof binding.sourceReference !== 'string' || !binding.sourceReference.trim()) {
          report(segment.start, id, 'thiếu bằng chứng mẫu cùng khung', 'ghi sourceFrame và phiếu học kèm mốc của mẫu đã đo');
        }
        const renderedCue = typeof trigger === 'string'
          ? trigger.split('.').reduce((value, key) => value?.[key], scene) : undefined;
        if (!Number.isFinite(cue) || cue < Math.max(segment.start, scene.start) ||
            cue >= Math.min(segment.end, held[id]?.end ?? scene.end) ||
            !Number.isFinite(renderedCue) || Math.abs(cue - renderedCue) > 0.001) {
          report(segment.start, id, 'mốc kích hoạt lệch mã hoặc nằm ngoài đoạn ý hay cảnh', 'nghe lại cụm lời và đặt đúng mốc');
        }
        if (bindings.has(id)) {
          report(segment.start, id, 'một cảnh được gắn nhiều lần', 'gắn cảnh với ý kích hoạt nó');
        }
        bindings.set(id, segment);
      }
    }
    for (const scene of visualContentScenes) {
      if (!bindings.has(scene.id)) report(scene.start, scene.id, 'cảnh chưa gắn với đoạn ý', 'ghi mã cảnh, hiệu ứng và mốc trong bản đồ ý');
    }
  }

  const comparisonGroup = (scene) => scene.type === 'layout' && scene.variant === 'side-card'
    ? 'layout:side-card' : visualGroupOf(scene);
  const ordered = [...visualContentScenes].sort((first, second) => first.start - second.start);
  const groups = new Map();
  for (const scene of ordered) {
    const group = comparisonGroup(scene);
    if (!groups.has(group)) groups.set(group, []);
    groups.get(group).push(scene);
  }
  for (const [group, scenes] of groups) {
    const ideas = new Set(scenes.map((scene) => bindings.get(scene.id)?.id).filter(Boolean));
    const adjacent = ordered.some((scene, index) => {
      const next = ordered[index + 1];
      return next && comparisonGroup(scene) === group && comparisonGroup(next) === group &&
        (!bindings.has(scene.id) || bindings.get(scene.id) !== bindings.get(next.id));
    });
    const dominant = ordered.length >= 3 && scenes.length * 2 > ordered.length;
    if (ideas.size === 1 && scenes.every((scene) => bindings.has(scene.id))) continue;
    if (!(adjacent || dominant)) continue;

    const comparison = scenes.find((scene) => {
      const entry = bindings.get(scene.id)?.comparison;
      return entry?.scene === scene.id && typeof entry.alternative === 'string' &&
        entry.alternative.trim() && entry.alternative.trim() !== usageOf(scene) &&
        typeof entry.observation === 'string' && entry.observation.trim();
    });
    if (!comparison) {
      report(scenes[0].start, group, `bố cục lặp ở ${scenes.map((scene) => scene.id).join(', ')}`,
        'thử cách thể hiện khác trên một cảnh đại diện và ghi kết luận so sánh trong đoạn ý');
      continue;
    }
    if (preview) {
      const id = comparison.id;
      const evidence = path.join(projectDirectory, 'checks/motion/alternatives');
      let selected, alternative;
      if (/^[a-zA-Z0-9_-]+$/.test(id)) {
        try {
          selected = fs.readFileSync(path.join(evidence, `${id}-selected.jpg`));
          alternative = fs.readFileSync(path.join(evidence, `${id}-alternative.jpg`));
        } catch {}
      }
      if (!selected?.length || !alternative?.length || selected.equals(alternative)) {
        report(comparison.start, id, 'thiếu hai khung thử khác nhau', 'lưu ảnh cách chọn và cách thay thế ở cùng mốc');
      }
    }
  }
}
const SKIPPED_TYPES = new Set(['hook', 'callToAction', 'action']);   // mở đầu, màn hành động, màn chốt có chỗ cố định
const sequence = list.map(flat).filter((scene) => !SKIPPED_TYPES.has(scene.type)).sort((first, second) => first.start - second.start);
for (let index = 1; index < sequence.length; index++) {
  const previous = sequence[index - 1], current = sequence[index];
  if (visualKind(previous) === visualKind(current) && current.fromStep == null)
    addFinding('P2', current.start, current.id, `cùng kiểu "${visualKind(current)}" với cảnh liền trước "${previous.id}"`, 'đổi kiểu một cảnh, hoặc vẽ tiếp mạch (fromStep)');
}
// So kế hoạch và mã cảnh. Thẩm mỹ được quyết định khi xem thử.
{
  let scenePlan = ''; try { scenePlan = fs.readFileSync(path.join(projectDirectory, 'scene-plan.md'), 'utf8'); } catch {}
  const diagnosis = (scenePlan.split(/^##[ \t]+Chẩn đoán[^\n]*\n/m)[1] || '').split(/^##[ \t]+/m)[0];
  if (!/^##\s*Chẩn đoán/m.test(scenePlan))
    addFinding('P1', 0, 'scene-plan.md', 'chưa chẩn đoán, chưa tự chọn theo nội dung', 'chạy diagnosis.py rồi ghi mục "## Chẩn đoán" theo layout-design/selection-guide.md');
  else if (!/Thẩm mỹ:/.test(scenePlan))
    addFinding('P1', 0, 'scene-plan.md', 'chẩn đoán chưa có dòng "Thẩm mỹ:" (biến thể theo THEME_OF, chuyển cảnh, nhạc)', 'selection-guide.md bước 2b');
  // Mục nguồn phải chỉ đúng cảnh, kể cả cảnh chỉ dùng chữ hoặc biểu tượng.
  if (/^##\s*Chẩn đoán/m.test(scenePlan)) {
    const sourceLine = (scenePlan.match(/^\s*Nguồn kho:[ \t]*([^\n]*)/m) || [])[1] || '';
    const sources = new Map(sourceLine.split(';').flatMap((entry) => {
      const [id, model] = entry.split('←').map((text) => text.trim());
      return id && model ? [[id, model]] : [];
    }));
    for (const scene of visualContentScenes)
      if (!sources.has(scene.id))
        addFinding('P1', scene.start, scene.id, 'chưa chỉ rõ mẫu áp dụng cho cảnh', 'ghi <id> ← <nguồn, mã ca hoặc tên cách đã học> trong dòng Nguồn kho');
  }
  // KHO DÙNG TỰ DO (David 22/11/2026: "không nhất thiết là phải có một cái luật gì đấy gọi là cố định … tận dụng tối đa các cái bộ tài
  // nguyên đã học"): không còn cổng "chỉ dùng khi có dấu hiệu". Chỉ giữ lỗi kỹ thuật của mẫu.
  {
    for (const scene of list.map(flat).filter((scene) => scene.type === 'layout' && scene.variant === 'right-or-wrong'))
      if ((scene.pairs || []).length < 2) addFinding('P2', scene.start, scene.id, `"right-or-wrong" chỉ ${(scene.pairs || []).length} cặp — khuôn lặp đẹp nhất từ 2 cặp`, 'một cặp thì illus vs cũng được');
    let captionList = []; try { captionList = (await importSource('captions.js')).default || []; } catch {}
    for (const caption of captionList) if ((caption.highlights || []).filter((mark) => mark.startsWith('^')).length > 1)
      addFinding('P1', caption.start, 'captions', `dòng "${caption.text.slice(0, 40)}…" có ${(caption.highlights || []).filter((mark) => mark.startsWith('^')).length} từ khoá to`, 'mỗi dòng tối đa một mục "^"');
  }
  // Cụm nhấn cam của quy trình dựng video tự quay (mã B6) là đầu vào thiết kế cảnh. Một cụm lặp lại cần khớp cả mốc lời.
  if (HAS_PERSON && fs.existsSync(path.join(projectDirectory, 'checks/motion-plan.json'))) {
    const captionList = (await importSource('captions.js')).default || [];
    const normalize = (value) => value.normalize('NFC').toLocaleLowerCase('vi').trim().replace(/\s+/g, ' ');
    // Bắt buộc chọn cụm nhấn (David duyệt 30/11/2026): video người nói không có cụm nhấn cam nào thì người xem không thấy điểm cần
    // chú ý; tối thiểu khoảng 2 cụm mỗi phút lời (03-captions/README.md mục "Chọn cụm nhấn là bước bắt buộc").
    const phraseCount = captionList.reduce((count, caption) => count + (caption.highlights || []).filter((mark) => !/^[+-]/.test(mark)).length, 0);
    const requiredMinimum = Math.max(1, Math.floor((duration || 0) / 60 * 2));
    if (captionList.length && phraseCount < requiredMinimum)   // vlog câm không có dòng phụ đề nào thì không có cụm để nhấn
      addFinding(OFFICIAL ? 'P0' : 'P1', 0, 'captions',
        `phụ đề mới có ${phraseCount} cụm nhấn cam, cần ít nhất ${requiredMinimum} (khoảng 2 cụm mỗi phút lời)`,
        'đọc lại cả lời, chọn cụm then chốt (con số, so sánh, kết quả, câu chốt ý) ghi vào highlights của dòng phụ đề, rồi gắn hiệu ứng qua props.captionFocus');
    for (const caption of captionList) {
      for (const mark of caption.highlights || []) {
        if (/^[+-]/.test(mark)) continue;
        const phrase = normalize(mark.replace(/^\^/, ''));
        if (!phrase || !normalize(caption.text).includes(phrase)) continue;
        const scene = list.find(({start, end, props}) =>
          start < caption.end && end > caption.start &&
          Array.isArray(props?.captionFocus) &&
          props.captionFocus.some((focus) => normalize(focus) === phrase));
        if (!scene)
          addFinding(OFFICIAL ? 'P0' : 'P1', caption.start, 'captions',
            `cụm nhấn cam “${phrase}” chưa có cảnh chuyển động cùng mốc`,
            'chọn chuyển động hợp ý và ghi cụm nguyên văn vào props.captionFocus của cảnh');
      }
    }
  }
  // LẬP LUẬN THEO NGƯỜI XEM (layout-design/viewer-needs.md): "Loại:" cho cả video + mỗi cảnh nội dung một dòng
  // "- <id> · Cần: <nguyên lý> · Vì: … · Làm: …". Tên hợp lệ đọc từ layout-design/principles.json (một nguồn cho người và máy).
  {
    let principleData = {types: {}, principles: {}};
    try { principleData = JSON.parse(fs.readFileSync(new URL('../../layout-design/principles.json', import.meta.url), 'utf8')); } catch {}
    const decisions = new Map([...diagnosis.matchAll(/^[-*]?[ \t]*([^\s·]+)[ \t]*·[ \t]*Lựa chọn:[ \t]*(.+?)[ \t]*·[ \t]*Ứng viên khác:[ \t]*(.+?)[ \t]*·[ \t]*Vì sao chọn:[ \t]*(.+)$/gm)]
      .map((match) => [match[1], match.slice(2)]));
    for (const scene of visualContentScenes) {
      const actualUsage = usageOf(scene);
      const decision = decisions.get(scene.id);
      if (decision && decision[0].trim() !== actualUsage)
        addFinding('P0', scene.start, scene.id, `kế hoạch chọn "${decision[0]}" nhưng mã cảnh đang dùng "${actualUsage}"`, 'đồng bộ kế hoạch và mã cảnh');
    }
    const norm = (text) => text.normalize('NFC').toLowerCase().trim();
    const typeLine = diagnosis.match(/^\s*Loại:\s*(.+)$/m);
    if (/^##\s*Chẩn đoán/m.test(scenePlan)) {
      if (!typeLine) addFinding('P1', 0, 'scene-plan.md', `chẩn đoán chưa có dòng "Loại:" (loại nội dung cả video)`, 'layout-design/viewer-needs.md mục 1');
      else if (!Object.keys(principleData.types).some((typeName) => typeLine[1].includes(typeName))) addFinding('P1', 0, 'scene-plan.md', `"Loại: ${typeLine[1].slice(0, 40)}" không có trong principles.json`, `dùng một trong: ${Object.keys(principleData.types).join(', ')}`);
    }
    const NON_CONTENT_TYPES = new Set(['headsUpDisplay', 'title', 'pinTitle', 'teaserTag', 'callToAction', 'hook', 'round', 'outro', 'location', 'lower', 'endCard', 'cover', 'captions', 'sides', 'stage']);
    const contentScenes = list.map(flat).filter((scene) => !NON_CONTENT_TYPES.has(scene.type));
    const requiredLines = [...diagnosis.matchAll(/^\s*[-*]?\s*([^\s·]+)\s*·\s*Cần:\s*([^·\n]+)/gm)].map((match) => ({id: match[1], principle: match[2]}));
    const principleNames = Object.keys(principleData.principles).map(norm);
    if (contentScenes.length && !requiredLines.length) addFinding('P1', 0, 'scene-plan.md', `${contentScenes.length} cảnh nội dung mà không dòng "Cần:" nào — chưa lập luận người xem cần gì`, 'mỗi cảnh: "- <id> · Cần: <nguyên lý> · Vì: … · Làm: …" (viewer-needs.md mục 4)');
    else for (const scene of contentScenes) {
      const requirement = requiredLines.find((line) => line.id === scene.id);
      if (!requirement) { addFinding('P1', scene.start, scene.id, 'cảnh chưa có dòng "Cần: · Vì: · Làm:"', 'ghi cái khó của người xem và nguyên lý giải nó'); continue; }
      if (!requirement.principle.split(/[+,/]/).map(norm).some((name) => principleNames.includes(name))) addFinding('P1', scene.start, scene.id, `"Cần: ${requirement.principle.trim()}" không phải tên nguyên lý`, 'dùng đúng tên ở viewer-needs.md mục 2–3');
    }
    // yêu cầu người dùng (selection-guide.md bước 0b)
    let request = ''; try { request = fs.readFileSync(path.join(projectDirectory, 'request.md'), 'utf8'); } catch {}
    const requestLineCount = request.replace(/<!--[\s\S]*?-->/g, '').split('\n').filter((line) => line.trim() && !/^\s*[#>]/.test(line)).length;
    if (requestLineCount && !/^\s*Yêu cầu:/m.test(diagnosis)) addFinding('P1', 0, 'scene-plan.md', 'request.md có yêu cầu mà Chẩn đoán chưa có dòng "Yêu cầu:"', 'selection-guide.md bước 0b');
    // ảnh được gọi phải có trong public/images (thiếu là hỏng hình)
    const photos = new Set(); const collect = (value) => { if (value && typeof value === 'object') for (const [key, entry] of Object.entries(value)) { if (key === 'photo' && typeof entry === 'string') photos.add(entry); else collect(entry); } };
    collect(list);
    for (const photo of photos) if (!fs.existsSync(path.join(projectDirectory, 'motion/public/images', photo))) addFinding('P0', 0, 'ảnh', `"${photo}" không có trong motion/public/images`, 'chép ảnh (added-images/) vào public/images hoặc sửa tên');
  }
  // ĐỘ ĐA DẠNG THEO NỘI DUNG (David 05/12/2026: "học nhiều thì cần áp dụng được cho các nội dung … hiệu ứng và motion cần đa dạng"):
  // mỗi lần soát đều so với tập gần nhất trong ~/Movies/videos (hoặc SCENE_COMPARISON_DIRECTORY). Đa dạng đến từ nội dung, không từ chỉ tiêu:
  // lặp tập trước chỉ bị chặn khi lời có tín hiệu của kiểu đã duyệt mà kịch bản bỏ qua (khối tín hiệu bên dưới ghi vào UNUSED_SIGNALS).
  globalThis.VARIETY_REPEAT = null;
  {
    const rootDirectory = process.env.SCENE_COMPARISON_DIRECTORY || path.join(process.env.HOME || '', 'Movies/videos'), recentScenes = [];
    const scan = (directory, depth) => { if (depth > 3) return; let names = []; try { names = fs.readdirSync(directory); } catch { return; }
      for (const name of names) { if (name.startsWith('.') || /^episode-thu-|node_modules|^source$|^media$|^3-highlights$/.test(name)) continue;
        const candidate = path.join(directory, name); const scenesPath = path.join(candidate, 'motion/src/scenes.js');
        if (fs.existsSync(scenesPath)) { if (path.resolve(candidate) !== projectDirectory) recentScenes.push([fs.statSync(scenesPath).mtimeMs, scenesPath, candidate]); }
        else { try { if (fs.statSync(candidate).isDirectory()) scan(candidate, depth + 1); } catch {} } } };
    scan(rootDirectory, 0);
    const recentThree = recentScenes.sort((first, second) => second[0] - first[0]).slice(0, 3);
    const kindOf = (scene) => scene.type === 'layout' && scene.variant === 'side-card' ? 'layout:side-card' : usageOf(scene);
    const NOT_COUNTED = new Set([...FIXED_TYPES, 'captions', 'lower', 'endCard', 'cover', 'stage', 'sides', 'emphasis', 'pow']);
    const current = new Set(visualContentScenes.filter((scene) => !NOT_COUNTED.has(scene.type)).map(kindOf));
    // so với từng tập trong ba tập gần nhất, lấy tập trùng nhiều nhất
    if (current.size >= 3) for (const previous of recentThree) {
      let previousKinds = new Set();
      try { previousKinds = new Set(((await import(pathToFileURL(previous[1]).href)).SCENES || []).map(flat).filter((scene) => !NOT_COUNTED.has(scene.type)).map(kindOf)); } catch {}
      const shared = [...current].filter((kind) => previousKinds.has(kind)), fresh = [...current].filter((kind) => !previousKinds.has(kind));
      const ratio = shared.length / current.size;
      if (previousKinds.size && ratio >= 0.7 && ratio > (globalThis.VARIETY_REPEAT?.ratio ?? 0))
        globalThis.VARIETY_REPEAT = {previous: path.relative(rootDirectory, previous[2]), shared, fresh, ratio};
    }
    // một nhóm hình chiếm quá nhiều cảnh nội dung
    const counted = visualContentScenes.filter((scene) => !NOT_COUNTED.has(scene.type)), byKind = new Map();
    for (const scene of counted) byKind.set(kindOf(scene), [...(byKind.get(kindOf(scene)) || []), scene]);
    for (const [kind, scenes] of byKind) if (counted.length >= 6 && scenes.length / counted.length > 0.34)
      addFinding('P1', scenes[0].start, 'cả video', `${kind} chiếm ${scenes.length}/${counted.length} cảnh nội dung`, 'xem lại từng ý theo bảng 4c của selection-guide.md: ý nào có dạng khớp kiểu khác trong kho thì kể bằng kiểu đó');
  }
}
// KHO ĐÃ HỌC CÓ TÍN HIỆU MÀ KHÔNG DÙNG (khuôn dựng duy nhất, David duyệt 30/11/2026): lời có dạng khớp một kiểu đã học mà kịch bản
// không dùng kiểu đó → nhắc P1 (khi --official là P0 nếu cả video chỉ dùng chữ nhấn kiểu sticker). Chữ sticker chiếm quá nửa cảnh nội dung → P1.
{
  let captions = [];
  try { captions = ((await importSource('captions.js')).default || []).map((caption) => ({at: caption.start, text: String(caption.text || '')})); } catch {}
  if (!captions.length) try { captions = ((await importSource('cut-list.js')).SUBTITLES || []).map((caption) => ({at: caption.start, text: String(caption.text || '')})); } catch {}
  const flatScenes = list.map(flat), anyScene = (predicate) => flatScenes.some(predicate);
  // ranh giới chữ theo Unicode: \b của JavaScript chỉ hiểu chữ không dấu, nên bỏ sót chữ như "nhỏ"
  const word = (source) => new RegExp(`(?<!\\p{L})(?:${source})(?!\\p{L})`, 'iu');
  const hasDrawing = (...names) => anyScene((scene) => scene.type === 'drawing' && names.includes(scene.drawing));
  const hasVariant = (variant) => anyScene((scene) => scene.type === 'layout' && (scene.variant || 'person-box') === variant);
  const count = (pattern) => captions.filter((caption) => pattern.test(caption.text));
  const SIGNALS = [
    [count(/\?/), 3, hasVariant('question') || anyScene((scene) => scene.type === 'callout'), 'layout question (câu hỏi then chốt / người hỏi)'],
    [count(/\b(đừng|thay vì|sai|không nên)\b/i), 2, hasVariant('right-or-wrong') || anyScene((scene) => scene.type === 'illustration' && scene.mode === 'versus'), 'layout right-or-wrong · illus vs'],
    [count(/\b(đầu tiên|tiếp theo|sau đó|cuối cùng|thứ nhất|thứ hai|bước)\b/i), 3, anyScene((scene) => (scene.type === 'diagram' && scene.mode === 'chain') || ['side-card', 'progress', 'contents'].includes(scene.variant) || (scene.type === 'illustration' && ['list', 'flow'].includes(scene.mode))), 'diagram chain · layout side-card / progress'],
    [count(/\b(không phải|mà là|trước đây|bây giờ|thành)\b/i), 3, anyScene((scene) => (scene.type === 'diagram' && scene.mode === 'from-to') || (scene.type === 'illustration' && scene.mode === 'versus') || scene.variant === 'side-card'), 'diagram from-to · side-card gạch chữ'],
    // các cảnh vẽ đã duyệt (selection-guide.md bảng 4c): một tín hiệu đủ nhắc, vì mỗi kiểu chỉ cần một ý khớp
    ...[[count(word('khi|lúc|có khi')), 4, hasDrawing('HubNodes', 'BranchOut'), 'drawing HubNodes · BranchOut (một gốc, nhiều trường hợp hoặc nhiều hướng)'],
      [count(word('\\d+\\s*(?:phút|giờ|tiếng|ngày|tuần|tháng|năm|phần trăm)|\\d+\\s*%|mỗi ngày|hằng ngày|mỗi tuần')), 1, hasDrawing('MeterCard', 'BigNumber'), 'drawing MeterCard · BigNumber (con số có đơn vị, mức đo)'],
      [count(word('(?:hành vi|thói quen|việc|bước|thay đổi)\\s+nhỏ(?:\\s+nhất)?')), 1, hasDrawing('StampNumber', 'BigNumber'), 'drawing StampNumber (một con số hoặc một điều nhỏ được đóng dấu)'],
      [count(word('ngày trước|ngày xưa|trước kia|ngày hôm nay|bây giờ|hiện tại')), 2, hasDrawing('TwoCards') || hasVariant('top-bottom'), 'drawing TwoCards · layout top-bottom (hai thời kỳ, hai cách)'],
      [count(word('giống như|giống|ví như')), 2, hasDrawing('TwoCards') || anyScene((scene) => scene.type === 'diagram' && scene.mode === 'from-to') || anyScene((scene) => scene.type === 'illustration'), 'drawing TwoCards · diagram from-to · illustration (so sánh ví von)']],
  ];
  const UNUSED_SIGNALS = [];
  for (const [matches, minimum, used, hint] of SIGNALS) if (matches.length >= minimum && !used) {
    UNUSED_SIGNALS.push(hint);
    addFinding('P1', matches[0].at, 'kho đã học', `lời có ${matches.length} câu khớp tín hiệu mà kịch bản không dùng ${hint}`, 'xem selection-guide.md bảng 4c; không chọn thì ghi "Ứng viên khác" và lý do trong scene-plan.md');
  }
  // lặp tập trước + bỏ qua kiểu khớp nội dung → chặn khi xuất chính thức; lặp có chủ đích thì ghi dòng "Lặp có chủ đích:" trong scene-plan.md
  const repeat = globalThis.VARIETY_REPEAT;
  if (repeat) {
    let plan = ''; try { plan = fs.readFileSync(path.join(projectDirectory, 'scene-plan.md'), 'utf8'); } catch {}
    const intended = /^\s*Lặp có chủ đích:\s*\S/m.test(plan);
    const level = OFFICIAL && UNUSED_SIGNALS.length && !intended ? 'P0' : 'P1';
    addFinding(level, 0, 'cả video', `${Math.round(repeat.ratio * 100)}% kiểu cảnh trùng tập "${repeat.previous}" (mới: ${repeat.fresh.join(', ') || 'không có'})${UNUSED_SIGNALS.length ? `; lời còn khớp ${UNUSED_SIGNALS.length} kiểu chưa dùng` : ''}`,
      'chọn lại theo bảng 4c cho các ý có tín hiệu; nếu nội dung thật sự cần đúng cách cũ thì ghi "Lặp có chủ đích: <vì sao>" trong scene-plan.md');
  }
  const contentScenes = flatScenes.filter((scene) => !['captions', 'callToAction', 'endCard', 'cover', 'stage', 'lower', 'hook', 'title'].includes(scene.type));
  const stickerScenes = contentScenes.filter((scene) => scene.type === 'pow');
  if (contentScenes.length >= 3 && stickerScenes.length * 2 > contentScenes.length)
    addFinding('P1', stickerScenes[0].start ?? 0, 'cả video', `chữ sticker (pow) chiếm ${stickerScenes.length}/${contentScenes.length} cảnh nội dung`, 'dùng kiểu theo dạng lời: emphasis, side-card, question, chain, right-or-wrong…');
}
// mở đầu 3 giây
if (false && list.length && !list.map(flat).some((scene) => scene.start <= 0.5 && ['hook', 'chips', 'pow', 'kinetic'].includes(scene.type)))
  addFinding('P2', 0, 'mở đầu', 'không có thẻ tít trong 0,5 s đầu', 'kiểm tra khối 06 (đoạn ghép mở vlog / teaser podcast thì bỏ qua)');

const total = lines.P0.length + lines.P1.length + lines.P2.length;
const reportLines = [`# Soát cảnh — ${list.length} cảnh · P0 ${lines.P0.length} · P1 ${lines.P1.length} · P2 ${lines.P2.length}`];
for (const level of ['P0', 'P1', 'P2']) if (lines[level].length) reportLines.push(`\n## ${level}`, ...lines[level].map((finding) => `- ${finding}`));
if (visualContentScenes.length) reportLines.push('\n## Cách thể hiện trong mã', ...visualContentScenes.map((scene) =>
  `- ${scene.id} · ${usageOf(scene)} · nhóm hình: ${visualGroupOf(scene)}`));
if (!total) reportLines.push('Không thấy lỗi đo được. Vẫn cần xem checks/stills.jpg bằng mắt.');
fs.mkdirSync(path.join(projectDirectory, 'checks'), {recursive: true});
fs.writeFileSync(path.join(projectDirectory, 'checks/scene-review.md'), reportLines.join('\n') + '\n');
console.log(reportLines.join('\n'));
process.exitCode = lines.P0.length ? 1 : 0;
