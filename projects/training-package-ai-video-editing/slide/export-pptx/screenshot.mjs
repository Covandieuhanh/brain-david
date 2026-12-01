// screenshot.mjs <thư mục slide-preview> <thư mục ảnh ra>: chụp từng slide của lesson-1…8.html thành lesson-N-NN.png và ghi metadata.json (tiêu đề, chữ, ghi chú trainer của từng slide).
import { createRequire } from 'module';
import { execSync } from 'child_process';
// playwright-core được cài cạnh thư mục đang chạy, hoặc nằm trong @playwright/cli cài toàn máy (npm install -g @playwright/cli); script không ghi cứng thư mục của một máy.
const NPM_GLOBAL_ROOT = execSync('npm root -g').toString().trim();
const require = [process.cwd() + '/', NPM_GLOBAL_ROOT + '/@playwright/cli/', NPM_GLOBAL_ROOT + '/'].map(directory => createRequire(directory))
  .find(resolver => { try { resolver.resolve('playwright-core'); return true; } catch { return false; } });
if (!require) { console.error('⛔ chưa có playwright-core: chạy npm install -g @playwright/cli'); process.exit(1); }
const { chromium } = require('playwright-core');
import fileSystem from 'fs';
const SOURCE_DIRECTORY = process.argv[2], OUTPUT_DIRECTORY = process.argv[3];
fileSystem.mkdirSync(OUTPUT_DIRECTORY, { recursive: true });
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
const metadata = {};
for (let lessonNumber = 1; lessonNumber <= 8; lessonNumber++) {
  await page.goto('file://' + SOURCE_DIRECTORY + `/lesson-${lessonNumber}.html`, { waitUntil: 'networkidle' });
  await page.addStyleTag({ content: `.wrap{zoom:1!important;margin:0!important} *{animation:none!important;transition:none!important} x-icon{background:none!important;opacity:1!important} x-icon svg{width:100%;height:100%}` });
  await page.addScriptTag({ url: 'https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js' }).catch(() => {});
  const missingIcons = await page.evaluate(() => {
    const missing = [];
    for (const element of document.querySelectorAll('x-icon')) {
      const name = element.getAttribute('name');
      const alias = { Chat: 'MessageCircle', Warning: 'TriangleAlert' }; const iconNode = window.lucide && window.lucide.icons[alias[name] || name];
      if (iconNode) { const svg = window.lucide.createElement(iconNode); element.innerHTML = ''; element.appendChild(svg); }
      else { missing.push(name); element.style.setProperty('background', 'currentColor', 'important'); element.style.borderRadius = '8px'; }
    }
    return missing;
  });
  await page.evaluate(() => document.fonts.ready);
  const slideInformation = await page.evaluate(() => [...document.querySelectorAll('section')].map(section => {
    const trainerNote = section.parentElement.querySelector('.trainer-note');
    return { id: section.id, text: section.innerText.trim(), note: trainerNote ? trainerNote.innerText.trim() : '' };
  }));
  const title = await page.title();
  const sections = await page.$$('section');
  for (let index = 0; index < sections.length; index++) {
    await sections[index].screenshot({ path: `${OUTPUT_DIRECTORY}/lesson-${lessonNumber}-${String(index + 1).padStart(2, '0')}.png` });
  }
  metadata[lessonNumber] = { title, slides: slideInformation };
  console.log(lessonNumber, title, sections.length, 'missing icons:', [...new Set(missingIcons)].join(','));
}
fileSystem.writeFileSync(`${OUTPUT_DIRECTORY}/metadata.json`, JSON.stringify(metadata, null, 1));
await browser.close();
