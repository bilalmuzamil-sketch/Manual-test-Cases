// Probe helpers for Bill To build verification on QA site qb1 (build v26.48.3-eb29626).
import { boot } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
export const BR = process.env.BR || 'qb1'; // 10 Dec 2026: BR=sv12289 for the customer portal (same backend and database as qb1)
export const A = `https://${BR}.qa.shopview.com`;
export async function start(OUT, route = '/customers', key = 'admin') {
  fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync('logs', { recursive: true }); const _log = console.log; console.log = (...a) => { _log(...a); fs.appendFileSync(`logs/${OUT}.log`, a.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' ') + '\n'); }; const r = await boot(BR, route, key); const page = r.page; page.setDefaultTimeout(12000);
  let k = 0;
  const dump = async (name, whole) => { await page.waitForTimeout(1500); const n = String(++k).padStart(2, '0') + '-' + name;
    const dlg = page.locator('.q-dialog:visible, .q-menu:visible');
    const t = (!whole && await dlg.count()) ? (await dlg.allInnerTexts()).join('\n----\n') : (await page.locator('body').innerText().catch(() => ''));
    fs.writeFileSync(`${OUT}/${n}.txt`, page.url() + '\n' + t); await page.screenshot({ path: `${OUT}/${n}.png` }); console.log(n, page.url(), t.length); return t; };
  const step = async (n, f) => { try { await f(); } catch (e) { console.log('FAIL', n, e.message.split('\n')[0].slice(0, 160)); await dump('FAIL-' + n).catch(() => {}); await page.keyboard.press('Escape').catch(() => {}); } };
  const go = async p => { await page.goto(A + p, { waitUntil: 'domcontentloaded' }); await page.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => {}); await page.waitForTimeout(1500); };
  const dlg = () => page.locator('.q-dialog:visible').last();
  return { r, page, dump, step, go, dlg };
}
