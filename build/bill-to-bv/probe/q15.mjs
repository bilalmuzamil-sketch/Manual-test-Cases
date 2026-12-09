// Read only: tooltips of the Finance tab icons (download / email / print / settings) on an invoiced and an un-invoiced work order; what print opens.
import { start } from './lib.mjs';
const OUT = 'q15'; const { page, dump, step, go, r } = await start(OUT, '/workorders');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
for (const [tag, id] of [['invoiced', '1c29140b-3bff-4dc3-a30f-41e83d6815ec'], ['estimate', '071381d6-e63b-49a1-818e-3b9c3d2942aa']]) {
  await step(tag, async () => { await go(`/workorders/${id}/finance`); await page.waitForTimeout(2500); await dump(tag + '-finance', true);
    for (const ic of ['get_app', 'email', 'print', 'settings']) { const b = page.locator('main button:visible').filter({ hasText: new RegExp('^' + ic + '$') }).first(); if (!(await b.count())) { console.log(tag, ic, 'absent'); continue; } await b.hover({ force: true }); await page.waitForTimeout(1000); console.log(tag, ic, 'TIP', JSON.stringify(await page.locator('.q-tooltip:visible').allInnerTexts())); await page.mouse.move(5, 5); await page.waitForTimeout(400); }
    const p = page.locator('main button:visible').filter({ hasText: /^print$/ }).first(); const [np] = await Promise.all([page.context().waitForEvent('page', { timeout: 12000 }).catch(() => null), p.click({ force: true })]); await page.waitForTimeout(2500);
    if (np) { await np.waitForTimeout(4000); console.log(tag, 'PRINT NEW TAB', np.url().slice(0, 120)); await np.close(); } else { console.log(tag, 'PRINT SAME PAGE', page.url(), T((await page.locator('.q-dialog:visible').allInnerTexts()).join('|')).slice(0, 200)); await dump(tag + '-print'); await page.keyboard.press('Escape'); } });
}
await r.browser.close();
