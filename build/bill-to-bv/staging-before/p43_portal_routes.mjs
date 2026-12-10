// 10 Dec 2026 — READ ONLY: routes the portal tests need. (1) the portal as staff (avatar → "Customer Portal New"): its Contacts
// and Settings pages, text only; (2) a work order's Finance tab: the deposit action's menu/options, closed WITHOUT saving.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p43'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const OUTR = {}; const save = () => fs.writeFileSync('records-p43.json', JSON.stringify(OUTR, null, 1));
const mask = s => s.replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}/g, '<email>');
console.log('LOCATION', await K.ensureLoc());
await step('portal', async () => { await page.goto('https://app.staging.shopview.com/dashboard'); await page.waitForTimeout(5000);
  await page.locator('header .q-avatar, header img').last().click(); await page.waitForTimeout(2000);
  const [pop] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), page.locator('.q-menu:visible').last().getByText(/Customer Portal New/).first().click()]);
  const p2 = pop || page; await p2.waitForTimeout(9000); const base = new URL(p2.url()).origin;
  for (const path of ['/contacts', '/settings', '/deposits']) { await p2.goto(base + path).catch(() => {}); await p2.waitForTimeout(6000);
    const t = mask(T(await p2.locator('body').innerText().catch(() => ''))); OUTR['portal' + path] = { url: p2.url(), text: t.slice(0, 3000) }; console.log('PORTAL', path, p2.url(), t.slice(0, 900));
    const btns = (await p2.locator('button:visible, a:visible').allInnerTexts()).map(T).filter(Boolean); OUTR['portalButtons' + path] = [...new Set(btns)].slice(0, 60); console.log('BUTTONS', path, JSON.stringify(OUTR['portalButtons' + path]));
    await p2.screenshot({ path: OUT + '/portal' + path.replace('/', '-') + '.png' }).catch(() => {}); save(); }
  if (pop) await pop.close(); });
await step('deposit', async () => { await page.goto('https://app.staging.shopview.com/workorders/41539f2b-4e2a-4e7c-b113-cec14cf2e5d3/finance'); await page.waitForTimeout(6000);
  const btns = (await page.locator('main button:visible').allInnerTexts()).map(T).filter(Boolean); OUTR.financeButtons = btns; console.log('FIN BUTTONS', JSON.stringify(btns));
  const dep = page.locator('main button:visible', { hasText: /Deposit/i }).first();
  if (await dep.count()) { await dep.click(); await page.waitForTimeout(3000); const m = page.locator('.q-menu:visible, .q-dialog:visible').last(); OUTR.depositUi = T(await m.innerText().catch(() => '')).slice(0, 2500); console.log('DEPOSIT UI', OUTR.depositUi.slice(0, 1200)); await dump('deposit-ui', true);
    await page.keyboard.press('Escape'); await page.waitForTimeout(1500); const c = page.locator('.q-dialog:visible').getByText(/^\s*(Cancel|Close)\s*$/).first(); if (await c.count()) await c.click(); }
  save(); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
