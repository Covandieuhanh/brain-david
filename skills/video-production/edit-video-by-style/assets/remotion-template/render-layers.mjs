// Render cảnh thành ProRes 4444 có kênh alpha (export-final.py ghép lên video gốc): node render-layers.mjs [id ...]  (id 'two-sides' = hai bên khung ngang, 'captions' = phụ đề)
import fs from 'node:fs';
import {spawnSync} from 'node:child_process';
import path from 'node:path';
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import {SCENES} from './src/scenes.js';
import output from './src/output.js';

const outputDirectory = path.resolve('../media');
fs.mkdirSync(outputDirectory, {recursive: true});
const only = new Set(process.argv.slice(2));
const FULL_RENDER = only.size === 0;
// CỔNG TỰ CHỌN (19/11/2026, David: "mọi lựa chọn đều phải được tự động setup phù hợp với nội dung của tài nguyên nguồn"):
// Render đầy đủ chạy sau khi bộ soát không còn lỗi P0.
// SKIP_SCENE_REVIEW=1 chỉ khi David cho phép.
{
  // tìm ở mọi nơi cài skill (Claude, Codex, repo bộ não), không ghi cố định một AI
  const REVIEW_SCRIPT = process.env.SCENE_REVIEW_SCRIPT || [process.env.VIDEO_SKILL_DIRECTORY,
    ...['.claude/skills', '.codex/skills', '.agents/skills'].map((directory) => path.join(process.env.HOME || '', directory, 'edit-video-by-style')),
    path.join(process.env.HOME || '', 'Documents/brain-david/skills/video-production/edit-video-by-style')]
    .filter(Boolean).map((directory) => path.join(directory, 'scripts/review-scenes.mjs')).find((candidatePath) => fs.existsSync(candidatePath));
  if (FULL_RENDER && !process.env.SKIP_SCENE_REVIEW) {
    if (!REVIEW_SCRIPT || !fs.existsSync(REVIEW_SCRIPT)) {
      console.error('DỪNG: thiếu review-scenes.mjs. Cài skill hoặc đặt SCENE_REVIEW_SCRIPT tới script của repo.');
      process.exit(1);
    }
    const result = spawnSync(process.execPath, [REVIEW_SCRIPT, path.resolve('..')], {stdio: 'inherit'});
    if (result.status !== 0) { console.error('DỪNG: bước soát cảnh chưa đạt hoặc chưa chạy được. Xem ../checks/scene-review.md và thông báo ở trên.'); process.exit(1); }
  }
}
// KHOÁ RENDER (11/11/2026: ghép bản cuối lúc thẻ cuối còn đang render → video mất màn kết 20 s): export-final.py thấy khoá thì dừng
const LOCK_FILE = path.join(outputDirectory, '.rendering'); fs.writeFileSync(LOCK_FILE, String(process.pid));
process.on('exit', () => fs.rmSync(LOCK_FILE, {force: true}));
// Video gốc cho cảnh cần chiếu lại hình (màn chốt `callToAction`): public/source.mp4 → media/<source>
import project from './src/projects.js';
{ const sourceLink = path.resolve('public/source.mp4'); fs.rmSync(sourceLink, {force: true});
  const src = path.resolve('../media', project.source || 'source-video.mp4');   // liên kết cứng (bundler không chép symlink)
  if (!project.podcast && fs.existsSync(src)) { try { fs.linkSync(fs.realpathSync(src), sourceLink); } catch { fs.copyFileSync(src, sourceLink); } } }
const serveUrl = await bundle({entryPoint: path.resolve('src/entry.jsx')});
for (const scene of SCENES) {
  if (only.size && !only.has(scene.id)) continue;
  // CONTINUE_RENDER=1 node render-layers.mjs: bỏ qua cảnh đã có .mov (chạy tiếp sau khi một cảnh lỗi) — 2026-11-08
  if (process.env.CONTINUE_RENDER && fs.existsSync(path.join(outputDirectory, `${scene.id}.mov`))) continue;
  // cảnh chiếu lại video gốc (ô người, màn chốt): đọc khung từ file gốc lớn → ít luồng hơn để không quá hạn chờ
  const readsSourceVideo = scene.type === 'callToAction' || (scene.type === 'layout' && (scene.props?.variant ?? 'person-box') === 'person-box')
    || (scene.type === 'drawing' && ['BigNumber', 'Spotlight', 'TypedPrompt', 'PersonCards', 'CardRow', 'TwoCards', 'DarkColumn'].includes(scene.props?.drawing));   // cảnh mẫu Sang Huỳnh có chiếu video gốc
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: scene.id});
  const startTime = Date.now();
  await renderMedia({serveUrl, composition, codec: 'prores', proResProfile: '4444', pixelFormat: 'yuva444p10le',
    imageFormat: 'png', concurrency: readsSourceVideo ? 2 : 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: path.join(outputDirectory, `${scene.id}.mov`)});
  console.log(`${scene.id} ${composition.durationInFrames} khung ${((Date.now() - startTime) / 1000).toFixed(0)}s`);
}
// Phụ đề chạy suốt video, nền trong suốt → captions.mov (export-final.py đè lên trên cùng)
const captions = (await import('./src/captions.js')).default;
if (captions.length && (!only.size || only.has('captions'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'captions'});
  const startTime = Date.now();
  await renderMedia({serveUrl, composition, codec: 'prores', proResProfile: '4444', pixelFormat: 'yuva444p10le',
    imageFormat: 'png', concurrency: 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: path.join(outputDirectory, 'captions.mov')});
  console.log(`captions ${composition.durationInFrames} khung ${((Date.now() - startTime) / 1000).toFixed(0)}s`);
}
// Màn hình bìa (COVER) 1 s, nền đặc → cover.mp4; export-final.py ghép trước video
const {COVER} = await import('./src/scenes.js');
if (COVER && (!only.size || only.has('cover'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'cover'});
  await renderMedia({serveUrl, composition, codec: 'h264', crf: 14, concurrency: 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: path.join(outputDirectory, 'cover.mp4')});
  console.log(`bia ${composition.durationInFrames} khung`);
}
// Màn kết YouTube (project.youtubeEndSeconds) → end-card.mp4; export-final.py ghép SAU video. Không còn thẻ cuối (David xác nhận hai lần 01/12/2026)
const highlights = (await import('./src/highlights.js')).default;
const {END_CARD_ON} = await import('./src/end-screen.js');   // chỉ bật khi video dài có màn kết YouTube
{ const endCardPath = path.join(outputDirectory, 'end-card.mp4'); if (!END_CARD_ON) fs.rmSync(endCardPath, {force: true});
  else if (!only.size || only.has('end-card')) {
    const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'end-card'});
    await renderMedia({serveUrl, composition, codec: 'h264', crf: 14, concurrency: 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: endCardPath});
    console.log(`end-card ${composition.durationInFrames} khung`);
  } }
// Podcast: sân khấu nền chạy suốt video, nền đặc → H.264 (podcast-background.py ghép tiếng → source-video.mp4)
// (project đã import ở đầu file)
if (project.podcast && (!only.size || only.has('background'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'background'});
  const startTime = Date.now();
  await renderMedia({serveUrl, composition, codec: 'h264', crf: 18, concurrency: 4, timeoutInMilliseconds: 240000, muted: true,
    outputLocation: path.join(outputDirectory, 'background.mp4')});
  console.log(`nen ${composition.durationInFrames} khung ${((Date.now() - startTime) / 1000).toFixed(0)}s`);
}
// Chế độ pillar: hai bên khung chạy suốt video, nền đặc → H.264 (nhẹ, không cần alpha); column-background.py ghép video vào giữa
if (output?.layout === 'pillar' && (!only.size || only.has('two-sides'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'two-sides'});
  const startTime = Date.now();
  await renderMedia({serveUrl, composition, codec: 'h264', crf: 16, concurrency: 4, timeoutInMilliseconds: 240000, muted: true,
    outputLocation: path.join(outputDirectory, 'two-sides.mp4')});
  console.log(`two-sides ${composition.durationInFrames} khung ${((Date.now() - startTime) / 1000).toFixed(0)}s`);
}

// Dọn bản bundle tạm (chép cả public/ — không dọn thì đầy ổ, 2026-11-04)
fs.rmSync(serveUrl, {recursive: true, force: true});
