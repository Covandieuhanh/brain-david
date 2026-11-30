// Chụp khung kiểm tra: node stills.mjs <giây> ... → ../checks/stills/<giây>.jpg + sheet
import fs from 'node:fs';
import path from 'node:path';
import {bundleLight} from './bundle-light.mjs';
import {renderStill, selectComposition} from '@remotion/renderer';
const outputDirectory = path.resolve('../checks/stills'); fs.mkdirSync(outputDirectory, {recursive: true});
const serveUrl = await bundleLight('src/entry.jsx');   // không chép video vào thư mục tạm (bundle-light.mjs)
// Dọn bản bundle cả khi lỗi (19/11/2026: chụp mốc quá độ dài → ném lỗi, thư mục tạm ở lại). Mốc quá độ dài bị bỏ qua, có báo.
try {
  const composition = await selectComposition({serveUrl, id: 'show'});
  const maximumSeconds = (composition.durationInFrames - 1) / composition.fps;
  for (const seconds of process.argv.slice(2)) {
    if (Number(seconds) > maximumSeconds) { console.warn(`bỏ mốc ${seconds} s: video dài ${maximumSeconds.toFixed(2)} s`); continue; }
    await renderStill({serveUrl, composition, frame: Math.round(Number(seconds) * composition.fps), output: path.join(outputDirectory, `${seconds}.jpg`), imageFormat: 'jpeg', jpegQuality: 80, timeoutInMilliseconds: 120000});
  }
  console.log('frames', composition.durationInFrames);
} finally {
  fs.rmSync(serveUrl, {recursive: true, force: true});
}
