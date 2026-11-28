import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';

const FPS = 30;
const TOTAL = 105.068;
const PREVIEW = process.argv.includes('--preview');
const ROOT = path.resolve(import.meta.dirname, '..');
const OUT = path.resolve(ROOT, PREVIEW ? 'out/preview' : 'frames');
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch({ args: ['--no-sandbox', '--force-color-profile=srgb'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
await page.goto('file://' + path.join(ROOT, 'src/film.html'));
await page.waitForTimeout(500);

if (PREVIEW) {
  const times = [1, 4, 7, 12, 17, 24, 28, 30, 33, 36, 39, 43, 48, 55, 60, 66, 72, 76, 82, 86, 90, 95, 99, 103];
  for (const t of times) {
    await page.evaluate((x) => window.render(x), t);
    await page.screenshot({ path: path.join(OUT, `${String(t).padStart(3, '0')}.png`) });
    console.log('preview', t);
  }
} else {
  const frames = Math.ceil(TOTAL * FPS);
  for (let i = 0; i < frames; i++) {
    const t = i / FPS;
    await page.evaluate((x) => window.render(x), t);
    await page.screenshot({ path: path.join(OUT, `${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 95 });
    if (i % 300 === 0) console.log(`${i}/${frames} t=${t.toFixed(2)}s`);
  }
  console.log('frames complete', frames);
}
await browser.close();
