// s33p3.mjs — 14 Dec 2026, Bill To 587675 (case 10006520, PRD v33 S16-E2: a card-reader deposit is charged first and refunded as in S16-E1 if the Bill To
// changed) on today's portal: sv12289 work order V3 (seedV33.json, "BT-S16-12 Fleet" billed to "BT-S16-12 Payer", Approved, no deposit) → Finance →
// "Add Deposit" 25.00 → "Collect In Portal" → portal "Charge on terminal" on the simulated reader "ZZ BT simulated reader" (Stripe test mode, registered
// 14 Dec by p302_pos.mjs, simulated-wpe) → shop tab: Bill To → "BT-S16-12 New Payer" → portal "Simulate Card Tap" → what happens; Finance tab + portal
// Deposits/Payments after. STOP=1 stops before the tap (prints the portal's controls). Evidence ev/587675/ (btui marks + qsnap for the portal tab).
import { ui } from './btui.mjs'; import fs from 'fs';
const S0 = JSON.parse(fs.readFileSync('seedV33.json')); const S = { ...S0, V3: S0[process.env.WOKEY || 'V3'] }; const u = await ui(); const { p, snap, norm } = u; u.test(process.env.ITEM || '587675'); const F = {};
const qbox = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 4000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
const qsnap = async (q, tag, m, title, full = false) => { await q.waitForTimeout(600); const n = u.next(); const f = `${u.dirOf()}Screenshot-${n}-${tag}.png`; const mk = []; for (const x of m) { const b = await qbox(x.loc); mk.push({ b, kind: x.kind || 'good', text: x.text, missing: !b }); } await q.screenshot({ path: f, fullPage: full }); u.push({ n, file: f, tag, title, marks: mk }); return n; };
const BT = () => p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); const fin = async () => { await u.openJob('/workorders/' + S.V3.id); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500); };
await fin(); F.s1 = norm(await p.locator('main').innerText()).match(/DEP-\d+/g) || []; await snap('finance', [{ loc: p.locator('button:visible').filter({ hasText: /Add Deposit/ }).first(), text: 'No deposit yet' }, { loc: BT(), text: `Bill To: ${S.V3payer.name}` }], `Step 1: work order ${S.V3.number} Finance tab - no deposit`);
await p.locator('button:visible').filter({ hasText: /Add Deposit/ }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last(); await d.locator('input[aria-label="Deposit Amount"]').first().fill('25.00'); await p.waitForTimeout(800);
const pop = p.context().waitForEvent('page', { timeout: 30000 }).catch(() => null); await p.getByRole('button', { name: 'Collect In Portal' }).first().click(); const np = await pop; await np.waitForLoadState().catch(() => {}); await np.waitForTimeout(9000); await np.setViewportSize({ width: 1440, height: 900 });
await np.getByRole('button', { name: 'Charge on terminal' }).click(); await np.waitForTimeout(4000); F.afterCharge = norm(await np.locator('body').innerText()).slice(-900); F.btnsA = (await np.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean);
await qsnap(np, 'terminal', [{ loc: np.getByText(/ZZ BT simulated reader/).first(), text: 'Simulated reader' }], 'Step 2: "Charge on terminal" in the portal');
// pick the reader / start the charge if the window asks for it
await np.locator('button:visible').filter({ hasText: /^\s*Continue\s*$/ }).last().click(); await np.waitForTimeout(5000);
const cardBtn = np.locator('button:visible').filter({ hasText: /4242 4242 4242 4242/ }).first(); await cardBtn.click(); await np.waitForTimeout(1500); F.cards = await np.evaluate(() => [...document.querySelectorAll('body *')].filter(e => !e.children.length && /^\s*\d{4} \d{4} \d{4} \d{4}/.test(e.textContent || '')).map(e => (e.parentElement?.innerText || e.textContent).replace(/\s+/g, ' ').trim()));
await qsnap(np, 'cards', [{ loc: np.locator('[role=option]:visible').first(), text: 'Test cards the simulated reader can present' }], 'The simulated reader card list');
const CARD = process.env.CARD || '4242 4242 4242 4242'; const opt = np.getByText(new RegExp('^\\s*' + CARD)).last(); if (await opt.count()) await opt.click(); else await cardBtn.click(); await np.waitForTimeout(1200);
F.cardPicked = norm(await np.locator('button:visible').filter({ hasText: /\d{4} \d{4}|Interac|Visa/ }).first().innerText().catch(() => ''));
if (process.env.STOP) { await qsnap(np, 'ready', [{ loc: np.getByRole('button', { name: 'Send to Terminal' }), text: 'Send to Terminal' }], 'Step 2: ready to send to the reader'); console.log(JSON.stringify(F, null, 1)); process.exit(0); }
await qsnap(np, 'ready', [{ loc: np.getByRole('button', { name: 'Send to Terminal' }), text: 'Ready: Send to Terminal (the card is presented when sent)' }, { loc: np.getByText(/ZZ BT simulated reader/).first(), text: 'Simulated reader' }], 'Step 2: the $25.00 terminal payment, ready for the reader');
// Step 3 — change the Bill To in the shop tab before the card is presented
await p.bringToFront(); await u.openJob('/workorders/' + S.V3.id); await p.waitForTimeout(3000); await BT().locator('input').fill(S.V3new.name); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: S.V3new.name }).first().click(); await p.waitForTimeout(3500);
F.s3 = norm(await BT().innerText()); await snap('billto', [{ loc: BT(), text: `Bill To now ${S.V3new.name}` }], 'Step 3: Bill To changed before the card is presented');
// Step 4 — send to the reader: the simulated reader presents the card at once
await np.bringToFront(); await np.waitForTimeout(3000); const stt = np.getByRole('button', { name: 'Send to Terminal' }); F.s4before = { enabled: await stt.isEnabled().catch(() => null), dlg: norm(await np.locator('body').innerText()).slice(-700) }; await qsnap(np, 'back-in-portal', [{ loc: stt, text: 'Send to Terminal' }], 'Step 4: back in the portal after the Bill To change');
  if (!F.s4before.enabled) { // 14 Dec: on returning to the tab the portal clears the picked card and reader ("Select test card" / "Select reader") - pick both again
    await np.locator('button:visible').filter({ hasText: /Select test card/ }).first().click().catch(() => {}); await np.waitForTimeout(1500); await np.getByText(/^\s*4242 4242 4242 4242/).last().click().catch(() => {}); await np.waitForTimeout(1500);
    await np.locator('button:visible, [role=combobox]:visible').filter({ hasText: /Select reader/ }).first().click().catch(() => {}); await np.waitForTimeout(1500); await np.getByText(/ZZ BT simulated reader/).last().click().catch(() => {}); await np.waitForTimeout(2000);
    F.s4retry = { enabled: await stt.isEnabled().catch(() => null), dlg: norm(await np.locator('body').innerText()).slice(-500) }; await qsnap(np, 'repicked', [{ loc: stt, text: 'Card and reader picked again: Send to Terminal' }], 'Step 4: test card and reader picked again'); }
  F.tapAt = new Date().toISOString(); await stt.click({ timeout: 15000 }).catch((e) => { F.sendErr = String(e).slice(0, 150); }); await np.waitForTimeout(20000);
F.s4 = norm(await np.locator('body').innerText()).slice(-1200); await qsnap(np, 'tapped', [{ loc: np.getByText(/success|paid|approved|refund|declin|fail|error|recorded|complete/i).last(), text: 'What the portal shows after the card is presented' }], 'Step 4: after the card is presented');

// Step 5 — the shop's Finance tab and the portal's Deposits/Payments
await p.bringToFront(); await fin(); F.s5 = norm(await p.locator('main').innerText()).slice(0, 900); F.s5deps = F.s5.match(/DEP-\d+[^D]{0,80}/g) || [];
await snap('finance-after', [{ loc: p.getByText(/DEP-\d+/).first(), kind: 'bad', text: 'Deposit recorded' }], 'Step 5: Finance tab after the card tap');
await np.goto(new URL('/deposits', np.url()).href); await np.waitForTimeout(6000); const drow = np.locator('tr').filter({ hasText: S.V3.number }).first(); F.s5portal = norm(await drow.innerText().catch(() => ''));
await qsnap(np, 'portal-deposits', [{ loc: drow, text: `Deposit for ${S.V3.number}` }], "Step 5: the portal's Deposits list");
await np.goto(new URL('/payments', np.url()).href); await np.waitForTimeout(6000); const prow = np.locator('tr').filter({ hasText: /25\.00/ }).first(); F.s5pay = norm(await prow.innerText().catch(() => ''));
await qsnap(np, 'portal-payments', [{ loc: prow, text: 'The $25.00 card payment' }], "Step 5: the portal's Payments list");
F.version = await p.locator('meta[name=app-version]').getAttribute('content').catch(() => null); fs.writeFileSync(u.dirOf() + 'facts.json', JSON.stringify(F, null, 1)); console.log(JSON.stringify(F, null, 1)); process.exit(0);
