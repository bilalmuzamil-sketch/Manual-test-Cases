// sp16r.mjs — 15 Dec 2026, RETEST of SV-14101 (Dipesh: fixes deployed to portal-1 = shopview-portal-feature-branch-xn74b9.laravel.cloud, paired with sv12289,
// portal branch SV-12318-bill-to-customer-portal 6b96c21). Run 62 items 296798, 296801, 296802, every step of each test's Expected, signed in AS the customer
// contact (portallib.mjs). Unlike sp16.mjs (10 Dec, written while the fault showed), every picture's mark is chosen from what is MEASURED: green when the step's
// expected result holds, red when it does not — so the same script can neither paint a pass red nor a fault green.
// Read-only except "Pay Now" (opens the payment form, never pays). Pictures show contact NAMES only, never the plus-address.
// Evidence → ev/<item>-r1215/ (Screenshot-N-*.png + marks.json + facts.json). Usage: ONLY=296798,296801,296802 node sp16r.mjs
import { portal } from './portallib.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '296798,296801,296802').split(','); const S = JSON.parse(fs.readFileSync('seedP.json'));
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); const mask = (t) => String(t).replace(/[\w.+-]+@shopview\.com/g, '<email>');
let P, p, dir, n, marks, facts, item;
const F = (k, v) => { facts[k] = JSON.parse(mask(JSON.stringify(v))); fs.writeFileSync(dir + 'facts.json', JSON.stringify(facts, null, 1)); console.log(item, k, mask(JSON.stringify(v)).slice(0, 400)); };
const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 3000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
const snap = async (tag, m, title) => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(600); const mk = []; for (const x of m) { const b = x.loc ? await box(x.loc) : null; mk.push({ b, kind: x.ok === false ? 'bad' : 'good', text: x.text, missing: !b }); }
  await p.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); return n; };
const begin = async (i, who) => { item = i; dir = new URL(`./ev/${i}-r1215/`, import.meta.url).pathname; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); n = 0; marks = []; facts = {}; P = await portal(who); p = P.page; F('portal', { url: p.url().replace(/[?#].*/, '') }); };
const rows = () => p.locator('tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
const row = (num) => p.locator('tbody tr').filter({ hasText: num }).first();
const list = async () => { await p.goto(new URL(p.url()).origin + '/invoices'); await p.waitForTimeout(5000); };
const openInv = async (num) => { await row(num).click(); await p.waitForTimeout(5000); return norm(await p.locator('main').first().innerText()).slice(0, 2500); };
const payBtn = () => p.getByRole('button', { name: /^\s*Pay( Now)?\s*$/i }).first();
// "stays inside the invoice": the Billed-to element and every leaf inside it end within the main panel and the window, and overlap no other leaf text.
const inside = (loc) => loc.first().evaluate((el) => { const vw = innerWidth; const main = document.querySelector('main') || document.body; const mr = main.getBoundingClientRect(); const r = el.getBoundingClientRect();
  const leaves = [...main.querySelectorAll('*')].filter((e) => !e.children.length && e.textContent.trim() && !el.contains(e) && !e.contains(el)).map((e) => e.getBoundingClientRect()).filter((b) => b.width && b.height);
  const hit = leaves.filter((b) => b.left < r.right - 1 && b.right > r.left + 1 && b.top < r.bottom - 1 && b.bottom > r.top + 1).length;
  return { right: Math.round(r.right), vw, mainRight: Math.round(mr.right), scrollW: document.documentElement.scrollWidth, overlaps: hit, ok: r.right <= Math.min(vw, mr.right) + 1 && document.documentElement.scrollWidth <= vw + 1 && hit === 0 }; });
const T = {
  async 296798() { const n1 = S['BT-S16-1-1'].number, n2 = S['BT-S16-1-2'].number; await begin(296798, 'BT-S16-1 Payer Contact');
    const who = p.getByText('BT-S16-1 Payer Contact').first(); const r = await rows(); const has1 = r.some((x) => x.includes(n1)), has2 = r.some((x) => x.includes(n2)); F('s1', { signedIn: await who.count() > 0 }); F('s2', { rows: r, has1, has2 });
    await snap('list', [{ loc: who, ok: await who.count() > 0, text: 'Step 1: the portal opens for BT-S16-1 Payer Contact' }, { loc: has1 ? row(n1) : p.locator('tbody').first(), ok: has1, text: has1 ? `Step 2: ${n1} (work order BT-S16-1-1, billed to BT-S16-1 Payer) is listed` : `Step 2: ${n1} is NOT listed` }, { loc: has2 ? row(n2) : null, ok: !has2, text: has2 ? `${n2} (BT-S16-1-2) is listed - it should not be` : `${n2} (work order BT-S16-1-2) is not listed` }], 'Step 1-2: BT-S16-1 Payer Contact - Invoices list');
    await p.getByRole('link', { name: /^Assets$/ }).first().click().catch(() => {}); await p.waitForTimeout(5000); const at = norm(await p.locator('main').first().innerText()).slice(0, 800); const other = /BT-S16-1 Other Unit/.test(at); F('s2assets', { text: at, otherUnit: other });
    await snap('assets', [{ loc: p.locator('main').first(), ok: !other, text: other ? '"BT-S16-1 Other Unit" is shown' : 'Step 2: "BT-S16-1 Other Unit" is not shown' }], 'Step 2: Assets - "BT-S16-1 Other Unit" is not shown');
    await list(); const t = await openInv(n1); const pay = payBtn(); const amt = /\$150\.00/.test(t); const billedTo = /Billed to/i.test(t); F('s3', { num: n1, amount150: amt, pay: await pay.count(), billedTo, text: t.slice(0, 600) });
    await snap('invoice', [{ loc: p.getByText(/\$150\.00/).first(), ok: amt, text: amt ? 'Step 3: invoice amount $150.00' : '$150.00 not shown' }, { loc: (await pay.count()) ? pay : null, ok: (await pay.count()) > 0 && !billedTo, text: (await pay.count()) ? 'Step 3: "Pay Now" button (no "Billed to" line)' : 'No Pay button' }], `Step 3: invoice ${n1} as BT-S16-1 Payer Contact`);
    if (await pay.count()) { await pay.click(); await p.waitForTimeout(7000); const f = norm(await p.locator('body').innerText()).slice(0, 1500); const ok = /\$150\.00/.test(f); F('s4', { url: p.url().replace(/[?#].*/, ''), amount150: ok, text: f.slice(0, 500) });
      const dlg = p.locator('[role=dialog]:visible, .modal:visible').last(); await snap('pay-form', [{ loc: (await dlg.count()) ? dlg.getByText(/\$150\.00|Total charge/).last() : p.getByText(/\$150\.00/).last(), ok, text: ok ? 'Step 4: the payment form for $150.00 opens (not paid)' : 'Payment form without $150.00' }], 'Step 4: after "Pay Now" - the payment form (not paid)'); } },
  async 296801() { const [a1, a2, a3] = ['BT-S16-7-1', 'BT-S16-7-2', 'BT-S16-7-3'].map((k) => S[k].number); await begin(296801, 'BT-S16-7 Payer Contact');
    const who = p.getByText('BT-S16-7 Payer Contact').first(); const r = await rows(); F('s1', { signedIn: await who.count() > 0, rows: r });
    await snap('list', [{ loc: who, ok: await who.count() > 0, text: 'Step 1: the portal opens for BT-S16-7 Payer Contact' }, { loc: row(a1), ok: r.some((x) => x.includes(a1)), text: `${a1} $150.00 (BT-S16-7-1, billed to BT-S16-7 Payer)` }, { loc: row(a2), ok: r.some((x) => x.includes(a2)), text: `${a2} $40.00 (BT-S16-7-2, its own)` }], 'Step 1: BT-S16-7 Payer Contact - Invoices list');
    const cb = p.locator('tbody [role=checkbox], tbody input[type=checkbox]'); const nb = await cb.count(); for (let i = 0; i < nb; i++) { await cb.nth(i).click(); await p.waitForTimeout(800); }
    const bar = p.getByText(/invoices? selected/i).first(); const bt = norm(await bar.innerText().catch(() => '')); const r2 = await rows(); const ok = /2 invoices selected/.test(bt) && /\$190\.00/.test(bt) && !r2.some((x) => x.includes(a3)); F('s2', { boxes: nb, bar: bt, rows: r2, a3listed: r2.some((x) => x.includes(a3)), ok });
    await snap('several', [{ loc: bar, ok, text: ok ? `Step 2: 2 invoices selected - $150.00 + $40.00 = $190.00; ${a3} ($70.00) is not offered` : `Step 2: ${bt}` }], 'Step 2: paying several invoices at once - every offered invoice ticked'); },
  async 296802() { const [b1, b2, b3] = ['BT-S16-2-1', 'BT-S16-2-2', 'BT-S16-2-3'].map((k) => S[k].number); await begin(296802, 'BT-S16-2 Fleet Contact');
    const who = p.getByText('BT-S16-2 Fleet Contact').first(); F('s1', { signedIn: await who.count() > 0, rows: await rows() });
    await snap('list', [{ loc: who, ok: await who.count() > 0, text: 'Step 1: the portal opens for BT-S16-2 Fleet Contact' }], 'Step 1: BT-S16-2 Fleet Contact - Invoices list');
    for (const [k, num, payer, step] of [['s2', b1, 'BT-S16-2NorthernPlainsHeavyTruckandTrailerRepairServicesWest', 2], ['s3', b2, "BT-S16-2 A&B O'Neil <Parts> & Sons", 3]]) { await list(); await openInv(num);
      const pay = payBtn(); const line = p.locator('main').getByText(/^\s*Billed to/).first(); const lt = norm(await line.innerText().catch(() => '')); const asTyped = lt.includes(payer); const fit = (await line.count()) ? await inside(line) : null;
      F(k, { num, pay: await pay.count(), billedLine: lt, asTyped, fit }); const ok = !(await pay.count()) && asTyped && (step === 3 || fit?.ok);
      await snap('inv-' + num, [{ loc: line, ok: asTyped && (step === 3 || fit?.ok), text: `Step ${step}: "Billed to ${step === 2 ? 'BT-S16-2NorthernPlains...West' : payer}"` + (step === 2 ? (fit?.ok ? ' - stays inside the invoice' : ' - runs outside / overlaps') : (asTyped ? ' - characters as typed' : ' - characters changed')) }, { loc: (await pay.count()) ? pay : null, ok: !(await pay.count()), text: (await pay.count()) ? 'A Pay button shows' : `Step ${step}: no "Pay" button - read-only` }], `Step ${step}: invoice ${num} as BT-S16-2 Fleet Contact`); F(k + 'ok', ok); }
    await list(); const cb = p.locator('tbody [role=checkbox], tbody input[type=checkbox]'); const nb = await cb.count(); for (let i = 0; i < nb; i++) { await cb.nth(i).click(); await p.waitForTimeout(800); }
    const bar = p.getByText(/invoices? selected/i).first(); const bt = norm(await bar.innerText().catch(() => '')); const ok = /^1 invoice selected/.test(bt) && /\$60\.00/.test(bt); F('s4', { boxes: nb, bar: bt, ok });
    await snap('several', [{ loc: bar, ok, text: ok ? `Step 4: only ${b3}'s $60.00 is included (the $150.00 and $90.00 billed to others are not)` : `Step 4: ${bt}` }], 'Step 4: paying several invoices at once - every offered invoice ticked'); },
};
for (const i of ONLY) { try { await T[i](); } catch (e) { if (dir) F('error', String(e).slice(0, 500)); } finally { await P?.close().catch(() => {}); P = null; } }
process.exit(0);
