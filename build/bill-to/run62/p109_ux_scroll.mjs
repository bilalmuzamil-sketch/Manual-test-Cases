// p109_ux_scroll.mjs — 10 Dec 2026, 296814 (QA lead ruling Q4): QB Unexported report on qb1 at 1440 px with the long-name row S12289-20270 —
// picture before and after scrolling the table sideways to its right edge (the overflow:auto box around the table). Adds pictures to ev/296814 (resume).
import { ui } from './btui.mjs';
const u = await ui(); const { p, snap, norm } = u; u.resume('296814'); await p.setViewportSize({ width: 1440, height: 900 });
await u.s.go('/reports/unexported-items'); await p.waitForTimeout(8000);
const row = p.locator('main tr').filter({ hasText: 'S12289-20270' }).first(); const o = { row: await row.count() };
const box = await p.evaluate(() => { let t = document.querySelector('main table'); let e = t; while (e && e !== document.body) { const s = getComputedStyle(e); if ((s.overflowX === 'auto' || s.overflowX === 'scroll') && e.scrollWidth > e.clientWidth) { e.setAttribute('data-zz-scroll', '1'); return { sw: e.scrollWidth, cw: e.clientWidth }; } e = e.parentElement; } return null; });
o.box = box; o.heads = (await p.locator('main th, main [role=columnheader]').allInnerTexts()).map(norm); o.rowText = norm(await row.innerText().catch(() => '')).slice(0, 200); console.log(JSON.stringify(o)); await row.scrollIntoViewIfNeeded(); await p.waitForTimeout(800); const mk = p.locator('main th:visible, main [role=columnheader]:visible').filter({ hasText: /Mark As Exported/ }).last();
await snap('before-scroll', [{ loc: row, text: 'S12289-20270 with the long name - the last column starts off screen' }], 'Step 3: QB Unexported at 1440 px, row S12289-20270, before scrolling the table sideways');
await p.evaluate(() => { const e = document.querySelector('[data-zz-scroll]'); if (e) e.scrollLeft = e.scrollWidth; }); await p.waitForTimeout(1500);
o.after = await mk.boundingBox({ timeout: 5000 }).catch(() => null); await snap('after-scroll', [{ loc: mk, text: '"Mark As Exported" column now in view' }, { loc: row, text: 'S12289-20270: Export and Mark As Exported in full' }], 'Step 4: the same report after scrolling the table to its right edge');
console.log(JSON.stringify(o)); process.exit(0);
