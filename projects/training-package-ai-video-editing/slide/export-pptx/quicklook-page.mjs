// quicklook-page.mjs <tệp Preview.html của Quick Look> <tiền tố tệp ra>: chụp từng trang .slide thành <tiền tố>-01.png, <tiền tố>-02.png…
import { createRequire } from 'module';
import { execSync } from 'child_process';
// playwright-core được cài cạnh thư mục đang chạy, hoặc nằm trong @playwright/cli cài toàn máy (npm install -g @playwright/cli); script không ghi cứng thư mục của một máy.
const NPM_GLOBAL_ROOT = execSync('npm root -g').toString().trim();
const require = [process.cwd() + '/', NPM_GLOBAL_ROOT + '/@playwright/cli/', NPM_GLOBAL_ROOT + '/'].map(directory => createRequire(directory))
  .find(resolver => { try { resolver.resolve('playwright-core'); return true; } catch { return false; } });
if (!require) { console.error('⛔ chưa có playwright-core: chạy npm install -g @playwright/cli'); process.exit(1); }
const { chromium } = require('playwright-core');
const [htmlPath, outputPrefix] = process.argv.slice(2);
const browser = await chromium.launch({ channel: 'chrome' });
const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
await page.goto('file://' + htmlPath); await page.waitForTimeout(1500);
const slideElements = await page.$$('.slide');
for (let index = 0; index < slideElements.length; index++) await slideElements[index].screenshot({ path: `${outputPrefix}-${String(index + 1).padStart(2, '0')}.png` });
console.log('pages', slideElements.length);
await browser.close();
