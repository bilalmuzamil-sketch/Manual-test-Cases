// 10 Dec 2026 — sv12289, fresh sign-in taken AFTER the QA lead logged out and back in (Dipesh: the onboarding then appears).
// Opens AccountingHub through the "ShopHub" switch (walked, never a typed address) and records each screen it shows.
// STEP env: 'look' = read only; 'onboard' = also press the onboarding's forward buttons and "Go Live" (QA lead: YES, 10 Dec).
import { start, A } from './lib.mjs'; import fs from 'fs';
const STEP = process.env.STEP || 'look'; const K = await start('q40', '/dashboard'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
const shot = async n => { fs.writeFileSync(`q40/${n}.txt`, page.url().replace(A, '') + '\n' + T(await page.locator('body').innerText())); await page.screenshot({ path: `/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/q40-${n}.png`, fullPage: true }); };
const sw = page.locator('header *:visible').filter({ hasText: /^\s*ShopHub\s*expand_more\s*$/ }).last(); const bb = await sw.boundingBox(); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.waitForTimeout(2500);
const mm = page.locator('.module-selector-menu'); console.log('MODULE MENU', T(await mm.innerText().catch(() => '')).slice(0, 300));
const it = mm.getByText('AccountingHub', { exact: true }).first(); const b2 = await it.boundingBox(); await page.mouse.click(b2.x + b2.width / 2, b2.y + b2.height / 2); await page.waitForTimeout(8000);
for (let i = 1; i <= 12; i++) { const body = T(await page.locator('main').innerText().catch(() => '')) || T(await page.locator('body').innerText());
  const bt = (await page.locator('button:visible').allInnerTexts()).map(T).filter(Boolean); await shot(String(i).padStart(2, '0') + '-screen');
  console.log(`SCREEN ${i}`, page.url().replace(A, ''), '|', body.slice(0, 500), '| BUTTONS', JSON.stringify(bt.slice(0, 20)));
  if (STEP !== 'onboard') break;
  const fwd = page.locator('button:visible').filter({ hasText: /^\s*(Go Live|Continue|Next|Get started|Start|Finish|Confirm|Skip for now|Skip)\s*$/i });
  const labels = (await fwd.allInnerTexts()).map(T); if (!labels.length) { console.log('NO FORWARD BUTTON — stop'); break; }
  const pick = ['Go Live', 'Get started', 'Start', 'Continue', 'Next', 'Finish', 'Confirm', 'Skip for now', 'Skip'].find(l => labels.some(x => x.toLowerCase() === l.toLowerCase()));
  console.log('PRESS', pick); await fwd.filter({ hasText: new RegExp('^\\s*' + pick + '\\s*$', 'i') }).first().click(); await page.waitForTimeout(6000);
  if (/go live/i.test(pick)) { await page.waitForTimeout(6000); await shot('99-after-go-live'); console.log('AFTER GO LIVE', page.url().replace(A, ''), T(await page.locator('main').innerText().catch(() => '')).slice(0, 500)); break; } }
await K.r.browser.close(); process.exit(0);
