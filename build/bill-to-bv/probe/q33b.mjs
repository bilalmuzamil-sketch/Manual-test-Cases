// 10 Dec 2026 — sv12289: debug the "Missing Details" completion window on our own work order S12289-20282 (read its buttons, fill
// Mileage, press "Complete All Lines").
import { start } from './lib.mjs'; import fs from 'fs';
const REC = JSON.parse(fs.readFileSync('records-q33.json', 'utf8'));
const K0 = await start('q33b', '/dashboard'); const { page, dump } = K0; const T = s => (s || '').replace(/\s+/g, ' ').trim();
await page.goto(REC.wo); await page.waitForTimeout(5000);
await page.locator('main button:visible', { hasText: /^Complete$/ }).first().click(); await page.waitForTimeout(3500);
const info = await page.evaluate(() => [...document.querySelectorAll('*')].filter(e => /^\s*Complete All Lines\s*$/.test(e.textContent) && e.children.length < 3).map(e => ({ tag: e.tagName, cls: String(e.className).slice(0, 60), role: e.getAttribute('role'), dis: e.disabled || e.getAttribute('aria-disabled') })));
console.log('ELEMS', JSON.stringify(info));
const mi = page.locator('input:visible').filter({ hasNot: page.locator('xpath=ancestor::header') }); console.log('INPUTS', await mi.count());
const box = page.getByLabel('Mileage').last(); console.log('MILEAGE BY LABEL', await box.count()); if (await box.count()) { await box.fill('1000'); await page.keyboard.press('Tab'); await page.waitForTimeout(1000); }
const b = page.getByRole('button', { name: /complete all lines/i }).last(); console.log('ROLE BTN', await b.count(), await b.isEnabled().catch(() => null)); await b.click({ timeout: 8000 }).catch(e => console.log('ERR', e.message.slice(0, 150)));
await page.waitForTimeout(5000); console.log('NOTES', T((await page.locator('.q-notification').allInnerTexts()).join(' | '))); console.log('DIALOG LEFT', T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 300));
await dump('after', true); await K0.r.browser.close(); process.exit(0);
