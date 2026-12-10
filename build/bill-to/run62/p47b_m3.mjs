// p47b_m3.mjs — 10 Dec 2026, 296754 genuineness check part 2 (see p47_m3.mjs): the payment API names the paying ACCOUNT (account_id), not the
// customer. Read BT-S10-5 Payer's account id from the API calls its own customer page makes, then pay New Payer's invoice S12289-19998 from
// Payer's account (caught POST, account_id swapped). Expected by PRD S10-R5: refused with M3. Writes p47b.json.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm } = u; const S = JSON.parse(fs.readFileSync('seed10.json')); const k = S['S10-5'];
const out = { payer: S['BT-S10-5 Payer'].id, newPayer: S['BT-S10-5 New Payer'].id, seen: [] };
const acc = new Set(); const grab = async (res) => { const url = res.url(); if (!/sv12289api/.test(url) || !/account/i.test(url)) return; out.seen.push(url.replace(/[0-9a-f-]{36}/g, '<id>').slice(0, 160));
  try { const j = await res.json(); const t = JSON.stringify(j); for (const m of t.matchAll(/"(?:customer_account_id|account_id)":"([0-9a-f-]{36})"/g)) acc.add(m[1]); const m2 = url.match(/account[^?]*?([0-9a-f-]{36})/); if (m2) acc.add(m2[1]); } catch {} };
p.on('response', grab);
await u.custPage(out.payer); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(5000);
out.payerAccounts = [...acc]; acc.clear(); p.off('response', grab); p.on('response', grab);
let caught = null;
await p.route('**/create-customer-payment', async (route) => { if (!caught) { caught = { url: route.request().url(), body: route.request().postData(), headers: route.request().headers() }; return route.abort(); } return route.continue(); });
await u.custPage(out.newPayer); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(5000);
out.newPayerAccounts = [...acc];
const r = p.locator('main tbody tr:visible').filter({ hasText: k.number }).first(); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(1000);
await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
await d.locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(() => {}); await p.waitForTimeout(800);
await d.locator('button').filter({ hasText: /^\s*Make Payment\s*$/i }).last().click(); await p.waitForTimeout(3000); await p.keyboard.press('Escape').catch(() => {});
const body = JSON.parse(caught.body); out.newPayerAccountInBody = body.account_id; out.txAccount = body.transactions[0].customer_account_id;
const payerAcc = out.payerAccounts.find((x) => x !== body.account_id && x !== out.payer);
out.payerAccountUsed = payerAcc || null;
if (payerAcc) { body.account_id = payerAcc; const h = { 'content-type': 'application/json' }; for (const x of ['x-xsrf-token', 'authorization', 'x-requested-with', 'x-workplace-id', 'x-shop-id']) if (caught.headers[x]) h[x] = caught.headers[x];
  out.headersCopied = Object.keys(h); const res = await p.request.post(caught.url, { data: body, headers: h }); out.swapStatus = res.status(); out.swapAnswer = (await res.text()).slice(0, 800); }
fs.writeFileSync('p47b.json', JSON.stringify(out, null, 1)); console.log(JSON.stringify(out, null, 1));
await u.close?.(); process.exit(0);
