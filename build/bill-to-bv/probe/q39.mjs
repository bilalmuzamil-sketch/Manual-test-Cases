// 10 Dec 2026 — sv12289 AccountingHub: find the onboarding / "Go Live" entry by WALKING the UI (avatar menu, module switch, any
// settings icon). Read-only: lists what each opens; presses nothing that saves.
import { start, A } from './lib.mjs'; import fs from 'fs';
const K = await start('q39', '/accounting'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
await page.goto(A + '/accounting'); await page.waitForTimeout(6000);
const menus = async () => T((await page.evaluate(() => [...document.querySelectorAll('.q-menu, [role=menu], .q-dialog')].map(e => e.innerText).join(' || '))));
const clickText = async re => { const l = page.locator('header *:visible').filter({ hasText: re }).last(); const bb = await l.boundingBox().catch(() => null); if (!bb) return 'no target'; await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.waitForTimeout(2500); const m = await menus(); await page.keyboard.press('Escape'); await page.waitForTimeout(800); return m; };
console.log('AVATAR MENU', (await clickText(/^\s*AS\s*$/)).slice(0, 700));
console.log('MODULE SWITCH', (await clickText(/^\s*AccountingHub\s*New\s*expand_more\s*$/)).slice(0, 500));
const icons = await page.evaluate(() => [...document.querySelectorAll('header i, header .q-icon, aside i, nav i')].filter(e => e.offsetParent).map(e => (e.innerText || '').trim()).filter(Boolean)); console.log('HEADER/NAV ICONS', JSON.stringify([...new Set(icons)]));
const words = T(await page.locator('body').innerText()); console.log('SETTINGS-LIKE WORDS', JSON.stringify((words.match(/.{0,40}(setting|setup|set up|go live|onboard|company|preferences).{0,40}/gi) || []).slice(0, 8)));
// left-menu items not under /accounting links (buttons, expanders)
const navAll = await page.evaluate(() => [...document.querySelectorAll('aside *, nav *')].filter(e => e.offsetParent && e.children.length === 0).map(e => (e.innerText || '').trim()).filter(Boolean)); console.log('NAV LEAVES', JSON.stringify([...new Set(navAll)].slice(0, 80)));
await K.r.browser.close(); process.exit(0);
