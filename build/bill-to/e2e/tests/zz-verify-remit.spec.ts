// zz-verify-remit.spec.ts — 16 Dec 2026, Staging v26.50.2-f74af8d: is "no Remit Payment To on a modern invoice at a location whose Remit To is
// 'To this address'" (case 10000926 step 2, first seen 19:56 on INV-S3-44394) real? Rule 104 proofs: two attempts at the "To this address" location
// (BT_WORKPLACE=Staging Lethbridge, remit_to = its own id), both a payer-billed and a self-billed invoice, every invoice made with the Create Invoice BUTTON
// (L0796: one made behind the screen saves no remit), the Finance tab preview AND the printed PDF read, and a positive control run with
// BT_WORKPLACE="Staging Heavy Duty" (remits to Lethbridge — another location). Asserts nothing; facts + pictures → /tmp/claude-0/verify-remit/<location>/.
import { test, expect } from '../fixtures/test.js';
import { call, customer, setCustomer, assetYmm, workOrderOn, billTo, approve, makeComplete, view, design, nm } from '../fixtures/api.js';
import { settleAfterCreateInvoice, norm } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import fs from 'fs';

const LOC = (process.env.BT_WORKPLACE || 'home').replace(/[^A-Za-z0-9]+/g, '-'); const OUT = `/tmp/claude-0/verify-remit/${LOC}/`; fs.mkdirSync(OUT, { recursive: true });
const facts: Record<string, any> = {}; const F = (k: string, v: unknown) => { facts[k] = v; fs.writeFileSync(OUT + 'facts.json', JSON.stringify(facts, null, 1)); };
const ADDR = (n: string) => ({ address_1: `${n} Road`, city: 'Calgary', state_or_province: 'Alberta', postal_code: 'T2P 1J9', country_code: 'CA' });
async function cust(s: any, name: string) { const id = await customer(s, name, null, ADDR(name)); await setCustomer(s, id, name, ADDR(name)); return id; }

for (const k of ['1', '2']) {
  test(`remit block on button-made invoices, attempt ${k} @verifyRemit`, async ({ s, page }) => {
    const wp = (await call(s, '/api/workplaces?per_page=100')).j?.data; const L: any[] = wp?.collection ?? wp ?? []; const home = L.find((w: any) => String(w.id) === process.env.BT_WORKPLACE_ID);
    F(`a${k}-setup`, { location: home?.name, remit_to_is_self: String(home?.remit_to) === String(home?.id), remit_to: home?.remit_to, remit_to_type: home?.remit_to_type, design: await design(s), build: await page.evaluate(() => document.querySelector('meta[name=app-version]')?.getAttribute('content')).catch(() => null) });
    const C = nm(`BT-VR${k} Customer`), P = nm(`BT-VR${k} Payer`), S1 = nm(`BT-VR${k} Solo`); const c = await cust(s, C), p = await cust(s, P), so = await cust(s, S1);
    for (const [tag, cid, payer] of [['payer', c, p], ['self', so, null]] as const) {
      const a = await assetYmm(s, cid, `BT-VR${k} ${tag} Unit`); const id = (await workOrderOn(s, cid, a)).id; if (payer) await billTo(s, id, payer); await approve(s, id); await makeComplete(s, id);
      await openFinance(page, id); await page.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await page.waitForTimeout(6000); await settleAfterCreateInvoice(page);
      const v = await view(s, id); await openFinance(page, id); await page.waitForTimeout(2000);
      const prev = norm(await page.locator('main').innerText()); await page.screenshot({ path: `${OUT}a${k}-${tag}-finance.png` });
      const pdf = await printPdf(page); const heads = pdf.items.filter((i: any) => /^(customer|bill to|remit payment to)$/i.test(i.str.trim())).map((i: any) => i.str.trim());
      fs.writeFileSync(`${OUT}a${k}-${tag}-pdf.txt`, pdf.text);
      F(`a${k}-${tag}`, { number: v.display_number, status: v.status, invoiced_via: 'Create Invoice button', previewHasRemit: /REMIT PAYMENT TO/i.test(prev), previewAddresses: (prev.match(/ADDRESSES.{0,400}/i) || [''])[0], pdfHeads: heads, pdfHasRemit: heads.some((h: string) => /remit/i.test(h)) });
    }
    expect(true).toBe(true);
  });
}
