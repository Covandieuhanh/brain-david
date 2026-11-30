// icons.mjs <thư mục ra> <Tên:màu> …  → <thư mục ra>/<Tên>-<màu>.png (256px, nền trong suốt, nét Lucide)
import { createRequire } from 'module';
import { execSync } from 'child_process';
// playwright-core được cài cạnh thư mục đang chạy, hoặc nằm trong @playwright/cli cài toàn máy (npm install -g @playwright/cli); script không ghi cứng thư mục của một máy.
const NPM_GLOBAL_ROOT = execSync('npm root -g').toString().trim();
const require = [process.cwd() + '/', NPM_GLOBAL_ROOT + '/@playwright/cli/', NPM_GLOBAL_ROOT + '/'].map(directory => createRequire(directory))
  .find(resolver => { try { resolver.resolve('playwright-core'); return true; } catch { return false; } });
if (!require) { console.error('⛔ chưa có playwright-core: chạy npm install -g @playwright/cli'); process.exit(1); }
const { chromium } = require('playwright-core');
const [outputDirectory, ...items] = process.argv.slice(2);
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 256, height: 256 } });
await page.setContent('<html><body style="margin:0;background:transparent"><div id="icon" style="width:256px;height:256px"></div></body></html>');
await page.addScriptTag({ url: 'https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js' });
for (const item of items) {
  const [iconName, color] = item.split(':');
  const found = await page.evaluate(([name, strokeColor]) => {
    const iconNode = window.lucide.icons[name]; if (!iconNode) return false;
    const svg = window.lucide.createElement(iconNode);
    svg.setAttribute('width', '256'); svg.setAttribute('height', '256'); svg.setAttribute('stroke', '#' + strokeColor); svg.setAttribute('stroke-width', '1.75');
    const container = document.getElementById('icon'); container.innerHTML = ''; container.appendChild(svg); return true;
  }, [iconName, color]);
  if (!found) { console.log('missing', iconName); continue; }
  await page.locator('#icon').screenshot({ path: `${outputDirectory}/${iconName}-${color}.png`, omitBackground: true });
}
await browser.close();
