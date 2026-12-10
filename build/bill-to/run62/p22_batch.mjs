// p22_batch.mjs — 10 Dec 2026, Bill To 296724: where does a BATCH invoice print from? On the payer's Customers page > Invoices tab with two invoices
// ticked, the print icon gives a Statement (/customers/<id>/statement-pdf). Try the download icon (get_app) and record every PDF/response it fetches.
import { ui } from './btui.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed08.json')); const u = await ui(); const { p } = u; const pdf = PDF(u); fs.mkdirSync('p22', { recursive: true }); const o = { calls: [] };
p.on('request', (r) => { if (/\/api\/(invoices|customers)\//.test(r.url()) && r.method() !== 'OPTIONS') o.calls.push(r.method() + ' ' + r.url().replace(/https:\/\/[^/]+/, '').slice(0, 140)); });
await u.custPage(S['BT-S8-8 Payer'].id); await p.locator('.q-tab, [role=tab], a').filter({ hasText: /^\s*Invoices\s*(\(\d+\))?\s*$/ }).first().click(); await p.waitForTimeout(4000);
const rows = p.locator('main tbody tr:visible'); for (const k of ['S8-8-1', 'S8-8-2']) { await rows.filter({ hasText: S[k].number }).first().locator('.q-checkbox, [role=checkbox]').first().click(); await p.waitForTimeout(1000); }
await p.screenshot({ path: 'p22/1-ticked.png' }); o.before = o.calls.length;
const dl = p.waitForEvent('download', { timeout: 20000 }).catch(() => null); const g = await pdf.grabNext(() => p.locator('main i, main button').filter({ hasText: /^get_app$/ }).first().click()); const d = await dl;
o.getapp = { pdfUrl: g.url, download: d ? d.suggestedFilename() : null }; if (d) { const f = 'p22/' + d.suggestedFilename(); await d.saveAs(f); o.getapp.saved = f; } if (g.buf) { const r = pdf.render(g.buf, 'p22/getapp', 2); o.getapp.text = r.text.replace(/\s+/g, ' ').slice(0, 800); }
await p.screenshot({ path: 'p22/2-after.png' }); fs.writeFileSync('p22/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await u.close?.(); process.exit(0);
