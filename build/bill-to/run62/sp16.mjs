// sp16.mjs — 10 Dec 2026, Bill To run 62 section 15/16 Customer Portal tests on sv12289's portal (shopview-portal-feature-branch-xn74b9.laravel.cloud), signed in AS
// the customer contact (portallib.mjs; contacts from seedportal.mjs, registered by p89_accept.mjs). Pictures at 2x → ev/<item>/Screenshot-N-*.png + marks.json
// (annotate.py format). The pictures show contact NAMES only (the header), never the plus-address. Read-only except "Pay Now" (opens the form, never pays).
// facts → ev/<item>/factsP.json. Usage: ONLY=296800,296798,296801,296802 node sp16.mjs
import { portal } from './portallib.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '296800,296798,296801,296802').split(','); const S = JSON.parse(fs.readFileSync('seedP.json'));
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); const mask = (t) => String(t).replace(/[\w.+-]+@shopview\.com/g, '<email>');
let P, p, dir, n, marks, facts, item;
const F = (k, v) => { facts[k] = typeof v === 'string' ? mask(v) : JSON.parse(mask(JSON.stringify(v))); fs.writeFileSync(dir + 'factsP.json', JSON.stringify(facts, null, 1)); console.log(item, k, mask(JSON.stringify(v)).slice(0, 300)); };
const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 3000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
const snap = async (tag, m, title) => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(500); const mk = []; for (const x of m) { const b = x.loc ? await box(x.loc) : null; mk.push(b ? { b, kind: x.kind || 'good', text: x.text } : { b: null, kind: x.kind || 'good', text: x.text, missing: true }); }
  await p.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); return n; };
const begin = async (i, who) => { item = i; dir = new URL(`./ev/${i}/`, import.meta.url).pathname; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); n = 0; marks = []; facts = {}; P = await portal(who); p = P.page; };
const rows = () => p.locator('tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
const row = (num) => p.locator('tbody tr').filter({ hasText: num }).first();
const openInv = async (num) => { await row(num).click(); await p.waitForTimeout(5000); return norm(await p.locator('main').first().innerText()).slice(0, 1500); };
const head = () => p.locator('main').getByText(/Invoice Amount|Pay Now|Billed to/).first();
const T = {
  async tkp2() { const num = S['BT-S16-3c'].number; await begin('tkp2', 'BT-S16-3 Payer Contact'); F('s1', { url: p.url(), rows: await rows() });
    await snap('portal', [{ loc: p.getByText('BT-S16-3 Payer Contact').first(), text: 'Signed in as BT-S16-3 Payer Contact' }, { loc: (await row(num).count()) ? row(num) : p.locator('tbody').first(), kind: (await row(num).count()) ? 'good' : 'bad', text: (await row(num).count()) ? `${num} listed` : `${num} (billed to BT-S16-3 Payer) is not listed` }], 'The portal opens for "BT-S16-3 Payer Contact": its Invoices list'); },
  async tkp3() { const num = S['BT-S16-3c'].number; await begin('tkp3', 'BT-S16-3 Fleet Contact'); F('s1', { url: p.url(), rows: await rows() });
    await snap('portal', [{ loc: p.getByText('BT-S16-3 Fleet Contact').first(), text: 'Signed in as BT-S16-3 Fleet Contact' }, { loc: row(num), text: `${num} listed` }], 'The portal opens for "BT-S16-3 Fleet Contact": its Invoices list');
    const t = await openInv(num); const pay = p.getByRole('button', { name: /Pay Now/i }).first(); F('s2', { num, pay: await pay.count(), billedTo: (t.match(/Billed to[^$]{0,120}/) || [null])[0] });
    await snap('inv-' + num, [{ loc: pay, kind: 'bad', text: '"Pay Now" shows; no "Billed to BT-S16-3 Payer" line' }, { loc: p.getByText('BT-S16-3 Payer', { exact: false }).first(), text: 'Bill To block: BT-S16-3 Payer' }], `Invoice ${num} as the Fleet's contact`); },
  async 296800() { const num = S['BT-S16-6'].number; await begin(296800, 'BT-S16-6 Solo Contact');
    F('s1', { url: p.url(), rows: await rows() }); await snap('portal', [{ loc: p.getByText('BT-S16-6 Solo Contact').first(), text: 'Signed in as BT-S16-6 Solo Contact' }, { loc: row(num), text: `${num} - $90.00, Unpaid` }], 'The portal opens for "BT-S16-6 Solo Contact" (Invoices)');
    const t = await openInv(num); const pay = p.getByRole('button', { name: /Pay Now/i }).first(); F('s2', { text: t, pay: await pay.count(), billedTo: /Billed to/i.test(t), amount: (t.match(/Invoice Amount:\s*\$[\d,.]+/) || [])[0] });
    await snap('invoice', [{ loc: p.getByText(/Invoice Amount/).first(), text: 'Invoice Amount: $90.00' }, { loc: pay, text: '"Pay Now" button; no "Billed to" line' }], `Invoice ${num}: $90.00 with "Pay Now", no "Billed to" line`);
    await pay.click(); await p.waitForTimeout(6000); const f = norm(await p.locator('body').innerText()).slice(0, 1500); F('s3', { url: p.url().replace(/[?#].*/, ''), text: f }); await snap('pay-form', [{ loc: p.getByText(/\$90\.00/).first(), text: 'Payment form for $90.00' }], 'After "Pay Now": the payment form for $90.00 (not paid)'); },
  async 296798() { const n1 = S['BT-S16-1-1'].number, n2 = S['BT-S16-1-2'].number; await begin(296798, 'BT-S16-1 Payer Contact');
    F('s1', { url: p.url(), rows: await rows() }); await snap('portal', [{ loc: p.getByText('BT-S16-1 Payer Contact').first(), text: 'Signed in as BT-S16-1 Payer Contact' }, { loc: p.locator('tbody').first(), kind: 'bad', text: `"No results." - ${n1} (billed to BT-S16-1 Payer) is not listed` }], 'The portal opens for "BT-S16-1 Payer Contact": its Invoices list');
    await p.getByRole('link', { name: /^Assets$/ }).first().click().catch(() => {}); await p.waitForTimeout(5000); const at = norm(await p.locator('main').first().innerText()).slice(0, 800); F('s2assets', { text: at, otherUnit: /BT-S16-1 Other Unit/.test(at) }); await snap('assets', [{ loc: p.locator('main').first(), text: '"BT-S16-1 Other Unit" not shown' }], 'Assets: "BT-S16-1 Other Unit" is not shown');
    F('note', `the same invoice ${n1} is listed for the Fleet's contact in the shop's portal list (p92); ${n2} is the Fleet's own`); },
  async 296801() { const [a1, a2, a3] = ['BT-S16-7-1', 'BT-S16-7-2', 'BT-S16-7-3'].map((k) => S[k].number); await begin(296801, 'BT-S16-7 Payer Contact');
    F('s1', { url: p.url(), rows: await rows() }); await snap('portal', [{ loc: p.getByText('BT-S16-7 Payer Contact').first(), text: 'Signed in as BT-S16-7 Payer Contact' }, { loc: row(a2), text: `${a2} - $40.00 (its own)` }, { loc: p.locator('tbody').first(), kind: 'bad', text: `${a1} ($150.00, billed to BT-S16-7 Payer) is not listed` }], 'The portal opens for "BT-S16-7 Payer Contact": its Invoices list');
    const cb = p.locator('tbody [role=checkbox], tbody input[type=checkbox]'); F('boxes', await cb.count()); for (let i = 0; i < await cb.count(); i++) { await cb.nth(i).click(); await p.waitForTimeout(800); }
    const bar = p.getByText(/invoices? selected/i).first(); F('s2', { bar: norm(await bar.innerText().catch(() => '')), rows: await rows() }); await snap('several', [{ loc: bar, kind: 'bad', text: 'Only $40.00 can be chosen: the $150.00 invoice is missing' }], 'Paying several at once: every listed invoice ticked'); },
  async 296802() { const [b1, b2, b3] = ['BT-S16-2-1', 'BT-S16-2-2', 'BT-S16-2-3'].map((k) => S[k].number); await begin(296802, 'BT-S16-2 Fleet Contact');
    F('s1', { url: p.url(), rows: await rows() }); await snap('portal', [{ loc: p.getByText('BT-S16-2 Fleet Contact').first(), text: 'Signed in as BT-S16-2 Fleet Contact' }, { loc: row(b1), text: `${b1} $150.00` }, { loc: row(b2), text: `${b2} $90.00` }, { loc: row(b3), text: `${b3} $60.00` }], 'The portal opens for "BT-S16-2 Fleet Contact": its Invoices list');
    for (const [k, num, who] of [['s2', b1, 'BT-S16-2NorthernPlainsHeavyTruckandTrailerRepairServicesWest'], ['s3', b2, "BT-S16-2 A&B O'Neil <Parts> & Sons"]]) { await p.goto(new URL(p.url()).origin + '/invoices'); await p.waitForTimeout(5000);
      const t = await openInv(num); const pay = p.getByRole('button', { name: /Pay Now/i }).first(); F(k, { num, pay: await pay.count(), billedTo: (t.match(/Billed to[^$]{0,120}/) || [null])[0], billTo: (t.match(/BILL TO\s+(.{0,90}?)\s+1 Test Street/) || [])[1] });
      await snap('inv-' + num, [{ loc: pay, kind: 'bad', text: '"Pay Now" shows; no "Billed to ..." line' }, { loc: p.getByText(who, { exact: false }).first(), text: `Bill To block: ${who}` }], `Invoice ${num} as the Fleet's contact`); }
    await p.goto(new URL(p.url()).origin + '/invoices'); await p.waitForTimeout(5000); const cb = p.locator('tbody [role=checkbox], tbody input[type=checkbox]'); for (let i = 0; i < await cb.count(); i++) { await cb.nth(i).click(); await p.waitForTimeout(800); }
    const bar = p.getByText(/invoices? selected/i).first(); F('s4', norm(await bar.innerText().catch(() => ''))); await snap('several', [{ loc: bar, kind: 'bad', text: 'All three can be chosen, including the two billed to others' }], 'Paying several at once: every listed invoice ticked'); },
};
for (const i of ONLY) { try { await T[i](); } catch (e) { if (dir) F('error', String(e).slice(0, 500)); } finally { await P?.close().catch(() => {}); P = null; } }
process.exit(0);
