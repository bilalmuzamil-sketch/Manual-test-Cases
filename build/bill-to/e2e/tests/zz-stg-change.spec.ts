// zz-stg-change.spec.ts — 17 Dec 2026, Staging: is "Change" beside the Bill Invoices To name, or on its own line, and does the NAME LENGTH decide it?
// Why: run 62 items 296886 / 296887 (phone) Failed on Staging with "Change" on the line under the name, while the QA site (10 Dec) showed it beside.
// The QA site's test names were short ("BT-D-15 Payer"); Staging's carry a 5-digit suffix ("BT-D-15 Payer 40282"). Before any ticket (Rules 140/165)
// this measures, on the same build, a SHORT and a LONG payer name, at 390 (phone) and 1440 (desktop) wide: top of the name vs top of "Change".
// Evidence: /tmp/claude-0/ev-change/<short|long>-<width>.png + facts.json.
import { test, expect } from '../fixtures/test.js';
import { customer, nm } from '../fixtures/api.js';
import { openCustomer } from '../fixtures/ui.js';
import { viewport } from '../fixtures/design.js';
import fs from 'node:fs';
const D = '/tmp/claude-0/ev-change/'; fs.mkdirSync(D, { recursive: true });
test('Change beside the name: short vs long payer name, phone and desktop @chg', async ({ s, page }) => {
  test.setTimeout(10 * 60_000); const F: any = {};
  const sfx = String(Date.now()).slice(-3);
  for (const [k, payerName] of [['short', `ZP${sfx}`], ['long', nm('BT-D-15 Payer')]] as const) {
    const p = await customer(s, payerName); const b = await customer(s, `ZB${sfx}${k[0]}`, p);
    for (const w of [390, 1440]) {
      await viewport(page, w, 900); await openCustomer(page, b); await page.waitForTimeout(1500);
      const lab = page.getByText('Bill Invoices To', { exact: true }).first(); await lab.scrollIntoViewIfNeeded();
      const name = page.getByText(payerName, { exact: true }).first(); const chg = page.getByText('Change', { exact: true }).first();
      const nb = await name.boundingBox(), cb = await chg.boundingBox(), card = await name.evaluate((e) => { let x: HTMLElement | null = e as HTMLElement; while (x && !/q-card/.test(x.className)) x = x.parentElement; return x ? x.getBoundingClientRect().width : -1; });
      F[`${k}-${w}`] = { payerName, name: nb, change: cb, cardWidth: card, sameLine: !!(nb && cb && Math.abs(nb.y - cb.y) < 6), html: await name.evaluate((e) => (e.parentElement?.outerHTML || '').slice(0, 600)) };
      await page.screenshot({ path: `${D}${k}-${w}.png`, fullPage: false });
    }
  }
  fs.writeFileSync(D + 'facts.json', JSON.stringify(F, null, 1)); console.log(JSON.stringify(F));
  expect(Object.keys(F).length).toBe(4);
});
