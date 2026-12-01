// Chụp khung kiểm tra (PNG trong suốt): node preview-stills.mjs <id>@<giây tuyệt đối trong video gốc> ...
import fs from 'node:fs';
import path from 'node:path';
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import project from './src/projects.js';

const FPS = project.fpsNumerator / project.fpsDenominator;
const secondsToFrames = (seconds) => Math.round(seconds * FPS);
const outputDirectory = path.resolve('../checks/motion');
fs.mkdirSync(outputDirectory, {recursive: true});
// Video gốc cho cảnh cần chiếu lại hình (màn chốt `callToAction`): public/source.mp4 → media/<source>
{ const sourceLink = path.resolve('public/source.mp4'); fs.rmSync(sourceLink, {force: true});
  const src = path.resolve('../media', project.source || 'source-video.mp4');   // liên kết cứng (bundler không chép symlink)
  if (!project.podcast && fs.existsSync(src)) { try { fs.linkSync(fs.realpathSync(src), sourceLink); } catch { fs.copyFileSync(src, sourceLink); } } }
const serveUrl = await bundle({entryPoint: path.resolve('src/entry.jsx')});
for (const argument of process.argv.slice(2)) {
  const [id, secondsText] = argument.split('@');
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id});
  const frame = Math.min(composition.durationInFrames - 1, Math.max(0, secondsToFrames(Number(secondsText)) - secondsToFrames(composition.defaultProps.start)));
  await renderStill({serveUrl, composition, frame, output: path.join(outputDirectory, `${id}@${secondsText}.png`), imageFormat: 'png', timeoutInMilliseconds: 240000});   // màn chốt đọc khung từ video gốc lớn → mặc định 28 s quá hạn (11/11/2026)
  console.log('Đã chụp ảnh thử cảnh', id, 'tại giây', secondsText, 'khung hình', frame);
}

// Dọn bản bundle tạm (chép cả public/ — không dọn thì đầy ổ, 2026-11-04)
fs.rmSync(serveUrl, {recursive: true, force: true});
