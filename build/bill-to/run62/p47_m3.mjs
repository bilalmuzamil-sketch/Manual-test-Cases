// p47_m3.mjs — 10 Dec 2026, Bill To run 62, 296754 genuineness check (Rule 140): is the server rule S10-R5 / M3 ("payment applied to another
// customer's invoice") reachable at all? Open BT-S10-5 New Payer's Invoices tab, tick S12289-19998, New Payment, Cash, Make Payment — the POST is
// CAUGHT and aborted, then re-sent with the paying customer swapped to BT-S10-5 Payer (a payment by Payer applied to New Payer's invoice).
// Prints the request shape (ids only) and the server's answer. Writes p47.json.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, snap, norm } = u; const S = JSON.parse(fs.readFileSync('seed10.json')); const k = S['S10-5'];
const out = { payer: S['BT-S10-5 Payer'].id, newPayer: S['BT-S10-5 New Payer'].id };
u.test('296754-m3');
let caught = null;
await p.route('**/api/**', async (route) => { const r = route.request(); if (r.method() === 'POST' && /pay/i.test(r.url()) && !caught) { caught = { url: r.url(), body: r.postData(), headers: r.headers() }; return route.abort(); } return route.continue(); });
await u.custPage(out.newPayer); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(4000);
const r = p.locator('main tbody tr:visible').filter({ hasText: k.number }).first(); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(1000);
await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
out.window = norm(await d.innerText()).slice(0, 300);
await d.locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(() => {}); await p.waitForTimeout(800);
await d.locator('button').filter({ hasText: /^\s*Make Payment\s*$/i }).last().click(); await p.waitForTimeout(3000);
out.caughtUrl = caught?.url; let body = null; try { body = JSON.parse(caught?.body || 'null'); } catch {}
out.bodyKeys = body ? Object.keys(body) : caught?.body?.slice(0, 300);
const txt = JSON.stringify(body || {}); out.bodyHasNewPayer = txt.includes(out.newPayer); out.bodyHasPayer = txt.includes(out.payer);
out.bodyShape = txt.replace(/"[0-9a-f-]{36}"/g, '"<id>"').slice(0, 1200);
await p.keyboard.press('Escape').catch(() => {}); await p.waitForTimeout(500);
if (body && out.bodyHasNewPayer) {
  const swapped = JSON.parse(txt.split(out.newPayer).join(out.payer));
  const h = { 'content-type': 'application/json' }; for (const x of ['x-xsrf-token', 'x-csrf-token', 'authorization', 'x-requested-with']) if (caught.headers[x]) h[x] = caught.headers[x];
  const res = await p.request.post(caught.url, { data: swapped, headers: h }); out.swapStatus = res.status(); out.swapAnswer = (await res.text()).slice(0, 800);
}
await u.custPage(out.payer); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Payments/ }).first().click(); await p.waitForTimeout(4000);
out.payerPayments = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
fs.writeFileSync('p47.json', JSON.stringify(out, null, 1)); console.log(JSON.stringify(out, null, 1));
await u.close?.(); process.exit(0);
