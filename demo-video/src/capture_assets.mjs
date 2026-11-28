import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';

const OUT = path.resolve('demo-video/assets/captures');
fs.mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch({ args: ['--no-sandbox', '--force-color-profile=srgb'] });
const page = await browser.newPage({ viewport: { width: 600, height: 320 }, deviceScaleFactor: 2 });
await page.goto('http://127.0.0.1:5173/');
await page.waitForTimeout(1800);

const card = {
  id: 'demo-video-danger',
  plainLine: 'Let 0x1f4b…c2e8 move any amount of your USDT',
  source: 'evm', network: 'sepolia',
  risk: { level: 'danger', flags: [{ level: 'danger', fact: 'unlimited allowance' }] },
  facts: [
    { label: 'VALUE', value: 'any USDT', flagged: true },
    { label: 'TO', value: '0x1f4b1234567890abcdef1234567890abcdefc2e8' },
    { label: 'NETWORK', value: 'sepolia' },
  ],
  autoDenyAt: Date.now() + 600000,
  status: 'pending',
};

const shot = async (name) => {
  await page.screenshot({ path: path.join(OUT, `g2-${name}.png`) });
  console.log('captured', name);
};

await shot('idle');
await page.evaluate((c) => window.sigil.start(c), card);
await shot('decoding');
await page.getByText(card.plainLine).waitFor({ timeout: 5000 });
await shot('verdict');
await page.evaluate(() => window.sigil.dispatch({ type: 'VOICE_START' }));
await page.getByText('LISTENING').waitFor();
await shot('voice');
await page.evaluate(() => window.sigil.dispatch({ type: 'VOICE', text: 'details' }));
await page.getByText('SIMULATION').waitFor();
await shot('detail');
for (let i = 0; i < 4; i++) await page.evaluate(() => window.sigil.dispatch({ type: 'RING_TAP' }));
await page.evaluate(() => window.sigil.dispatch({ type: 'RING_HOLD' }));
await page.getByText('✕ DENIED').waitFor();
await page.waitForTimeout(120);
await shot('denied');
await page.evaluate(() => window.sigil.dispatch({ type: 'SUMMARY' }));
await page.getByText('SESSION CLEAR').waitFor();
await shot('summary');
await page.evaluate(() => window.sigil.dispatch({ type: 'DECODE_FAILED', stage: 'DECODE FAILED' }));
await page.getByText('COULD NOT READ THIS REQUEST').waitFor();
await shot('error');
await page.evaluate(() => window.sigil.dispatch({ type: 'OFFLINE' }));
await page.getByText('WAITING FOR LINK').waitFor();
await shot('offline');
await page.close();

const web = await browser.newPage({ viewport: { width: 1440, height: 960 }, deviceScaleFactor: 1.5 });
await web.goto('http://127.0.0.1:3100/', { waitUntil: 'networkidle' });
await web.locator('[data-ledger-row="0"]').waitFor({ timeout: 20000 });
await web.waitForTimeout(1200);
await web.screenshot({ path: path.join(OUT, 'companion-ledger.png'), fullPage: true });
await web.locator('[data-ledger-row="0"]').click();
await web.waitForTimeout(400);
await web.screenshot({ path: path.join(OUT, 'companion-ledger-expanded.png'), fullPage: true });
await web.goto('http://127.0.0.1:3100/settings', { waitUntil: 'networkidle' });
await web.getByText('INTEGRATIONS').waitFor({ timeout: 20000 });
await web.waitForTimeout(1000);
await web.screenshot({ path: path.join(OUT, 'companion-settings.png'), fullPage: true });

await browser.close();
console.log('capture complete');
