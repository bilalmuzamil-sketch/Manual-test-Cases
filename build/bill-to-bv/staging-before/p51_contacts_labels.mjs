// 10 Dec 2026 — staging, read-only: the Contacts tab labels on OUR OWN customer "Test-SV-12289 Portal Payer" (as displayed + textContent + CSS text-transform).
import { start } from './lib.mjs'; import fs from 'fs';
const K = await start('p51'); const { page, T, go, r } = K; await K.ensureLoc();
await go('/customers/6076b926-41d4-4301-9eea-5de6a0d33ab8/contacts'); await page.waitForTimeout(3000);
const read = async loc => loc.evaluateAll(es => es.map(e => ({ shown: e.innerText.trim(), text: e.textContent.trim(), tt: getComputedStyle(e).textTransform })));
console.log('TABS', JSON.stringify(await read(page.locator('main .q-tab'))));
console.log('BUTTONS', JSON.stringify((await read(page.locator('main button:visible'))).filter(x => /contact/i.test(x.text))));
console.log('HEADERS', JSON.stringify((await read(page.locator('main thead th'))).map(x => x.shown)));
await page.locator('main button:visible').filter({ hasText: /new contact/i }).first().click(); await page.waitForTimeout(2000);
console.log('DIALOG LABELS', JSON.stringify(await read(page.locator('.q-dialog:visible .q-field__label, .q-dialog:visible .q-checkbox__label, .q-dialog:visible button'))));
await page.keyboard.press('Escape'); await page.waitForTimeout(800); console.log('LOCATION END', await K.location()); await r.browser?.close?.(); process.exit(0);
