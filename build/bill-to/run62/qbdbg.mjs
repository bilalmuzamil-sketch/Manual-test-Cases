// qbdbg.mjs — 10 Dec 2026: debug one QuickBooks customer rename step by step. Pictures → ev/qbprobe (git-ignored). Usage: ID=100000901 NAME="..." node qbdbg.mjs
import { qb } from '../qbread.mjs';
const Q = await qb('ev/qbprobe'); await Q.start(); const p = Q.p; const sh = (t) => p.screenshot({ path: `ev/qbprobe/dbg-${t}.png` }); const N = process.env.NAME;
const head = async () => (await p.locator('h1, [class*="title" i]').first().innerText().catch(() => '')).trim();
await p.goto(`https://sandbox.qbo.intuit.com/app/customerdetail?nameId=${process.env.ID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
const ot = p.locator('#onetrust-consent-sdk button').filter({ hasText: /I Understand/i }); console.log('onetrust', await ot.count()); if (await ot.count()) { await ot.first().click(); await p.waitForTimeout(1000); }
console.log('tour', await p.getByText('View transaction details').count(), JSON.stringify(await p.locator('button:visible').evaluateAll((es) => es.map((e) => (e.getAttribute('aria-label') || e.innerText || '').trim()).filter((t) => /close|next|skip|done|dismiss|got it/i.test(t))))); console.log('onetrust after', await p.locator('#onetrust-consent-sdk button:visible').count()); console.log('head', await head());
await p.getByRole('button', { name: /^Edit$/ }).first().click({ timeout: 10000 }); await p.waitForTimeout(6000);
const dn = p.getByLabel('Customer display name (required)').first(); const cn = p.getByLabel('Company name').first(); console.log('start', await cn.inputValue(), '|', await dn.inputValue());
await cn.fill('x'); await p.waitForTimeout(800); console.log('x', await dn.inputValue()); await cn.fill(N); await p.waitForTimeout(1200); console.log('name', await dn.inputValue()); await sh('a');
await Q.tour(); await p.getByRole('button', { name: /^Save$/ }).last().click({ timeout: 8000 }); console.log('clicked'); await p.waitForTimeout(8000); await sh('b');
console.log('drawer still', await cn.count(), 'alerts', JSON.stringify(await p.locator('[role=alert]:visible, [role=alertdialog]:visible, [class*="error" i]:visible').allInnerTexts()).slice(0, 500));
await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(14000); console.log('head after', await head()); await sh('c');
await Q.close?.(); process.exit(0);
