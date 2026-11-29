import { createRequire } from 'module';
import { execSync } from 'child_process';
// playwright-core: cài cạnh thư mục đang chạy, hoặc trong @playwright/cli cài toàn máy (npm install -g @playwright/cli); không ghi cứng thư mục của một máy
const GOC_NPM = execSync('npm root -g').toString().trim();
const require = [process.cwd() + '/', GOC_NPM + '/@playwright/cli/', GOC_NPM + '/'].map(d => createRequire(d))
  .find(r => { try { r.resolve('playwright-core'); return true; } catch { return false; } });
if (!require) { console.error('⛔ chưa có playwright-core: chạy npm install -g @playwright/cli'); process.exit(1); }
const { chromium } = require('playwright-core');
const [html, out] = process.argv.slice(2);
const b = await chromium.launch({ channel: 'chrome' });
const p = await b.newPage({ viewport: { width: 1400, height: 900 } });
await p.goto('file://' + html); await p.waitForTimeout(1500);
const els = await p.$$('.slide');
for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `${out}-${String(i + 1).padStart(2, '0')}.png` });
console.log('presentation-pages', els.length);
await b.close();
