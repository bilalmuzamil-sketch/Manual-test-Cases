// p90_portal_probe.mjs — 10 Dec 2026: what a customer contact sees in the sv12289 portal (Solo: its invoices, one invoice, the Pay button). Pictures → p90/ (git-ignored). Read-only.
import { portal } from './portallib.mjs';
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); const mask = (t) => t.replace(/[\w.+-]+@shopview\.com/g, '<email>');
const P = await portal(process.env.WHO || 'BT-S16-6 Solo Contact'); const p = P.page; const o = { url: p.url() };
o.list = mask(norm(await p.locator('body').innerText()).slice(0, 1500)); await p.screenshot({ path: 'p90/1-list.png' });
const row = p.locator('tr, a').filter({ hasText: process.env.NUM || 'S12289-20288' }).first(); o.row = await row.count(); if (o.row) { await row.click(); await p.waitForTimeout(5000); o.invUrl = p.url(); o.inv = mask(norm(await p.locator('body').innerText()).slice(0, 2000)); await p.screenshot({ path: 'p90/2-invoice.png', fullPage: true });
  o.buttons = (await p.locator('button:visible, a:visible').allInnerTexts()).map(norm).filter(Boolean); }
console.log(JSON.stringify(o, null, 1)); await P.close(); process.exit(0);
