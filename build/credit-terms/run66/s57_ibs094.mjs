// s57_ibs094.mjs — 7 Dec 2026, run 66 334094 step 2 on STAGING (QA lead: "check through API which customers have IBS and then try them").
// IBS on Staging works by BATCHES (Reports > Batch Transactions: "Ready to Send" / "Sent" / "Payments"); sending a batch creates it and downloads batch_export.csv —
// the file IBS receives. Customer "ZZ CT094 IBS <n>" with an IBS account number on one of the shop's own terms (term A), work order invoiced Oct 5 2026 (Charge Account),
// then: the transaction as listed (API read), the Ready to Send row on screen, the batch sent through the screen, the CSV read: due date present, term A's name absent.
import { stgStart } from './stglib.mjs'; import { SINV } from './stginv.mjs'; import fs from 'fs';
const OUT = new URL('./s57/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const I = SINV(s); const o = {}; const n = String(Date.now() % 1e4);
try {
  const tl = await s.call('/api/organizations/finance/credit-terms', null, 'GET'); const terms = tl.j?.data?.credit_terms || []; const own = terms.filter((t) => !t.is_standard && t.is_active && /^(net|day)/.test(t.rule_type || 'net') ); o.ownTerms = own.map((t) => [t.name, t.rule_type, t.days, t.day]).slice(0, 8);
  const A = (own.find((t) => /Net14 2174/.test(t.name)) || own[0]); o.termA = A?.name;
  const c = await I.m.createCustomer('ZZ CT094 IBS ' + n, A.name, 0, { ibs: 'ZZ094' + n }); o.customer = { status: c.status, id: c.id };
  const v = (await s.call('/api/customers/view/' + c.id, null, 'GET')).j?.data || {}; const cc = v.company || v; o.customerRead = { term: cc.credit_term, ibs: cc.ibs };
  const wo = await I.readyWO('ZZ CT094 IBS ' + n, A.name, 0, { existing: c.id }); o.wo = wo;
  o.inv = await I.invoice(wo.woId, '10/05/2026', s.shot, '094'); o.inv.finText = undefined;
  const tx = await s.call('/api/customers/ibs/list-transactions?pagination[page]=1&pagination[rowsPerPage]=50', null, 'GET'); const col = tx.j?.data?.response?.collection || tx.j?.data?.collection || [];
  const mine = col.find((x) => x.work_order_id === wo.woId); o.tx = mine || ('not listed; first: ' + JSON.stringify(col[0] || tx.j).slice(0, 300)); o.txHasTerm = mine ? JSON.stringify(mine).includes(A.name) : null;
  await p.goto(`https://${s.HOST}/reports/batch-transactions`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.pageUrl = p.url(); o.tabs = (await p.locator('[role=tab]').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim());
  const row = p.locator('tbody tr').filter({ hasText: wo.number || 'zz-none' }).first(); o.rowFound = await row.count(); o.rowText = o.rowFound ? (await row.innerText()).replace(/\s+/g, ' ') : null; o.heads = await p.evaluate(() => [...document.querySelectorAll('thead th')].map((t) => t.innerText.trim()));
  o.pic1 = await s.shot('094-ready-to-send');
  if (o.rowFound) { const cb = row.locator('.q-checkbox, [role=checkbox]').first(); await cb.click(); await p.waitForTimeout(1200); o.btns = (await p.locator('button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter((x) => /send|batch|export/i.test(x)); o.pic2 = await s.shot('094-selected');
    const send = p.locator('button:visible').filter({ hasText: /send|create batch/i }).first(); if (await send.count()) { const dlP = p.waitForEvent('download', { timeout: 45000 }).catch(() => null); await send.click(); await p.waitForTimeout(2500); const dlg = p.locator('.q-dialog:visible').last(); if (await dlg.count()) { o.dialog = (await dlg.innerText()).replace(/\s+/g, ' ').slice(0, 300); o.pic3 = await s.shot('094-send-dialog'); const ok = dlg.locator('button').filter({ hasText: /send|confirm|yes|ok|create/i }).last(); if (await ok.count()) await ok.click(); }
      const dls = []; for (let k = 0; k < 2; k++) { const d = k === 0 ? await dlP : await p.waitForEvent('download', { timeout: 15000 }).catch(() => null); if (!d) break; const f = OUT + (d.suggestedFilename() || ('dl' + k)); await d.saveAs(f); dls.push(f); } o.downloads = dls;
      for (const f of dls) if (/\.csv$/i.test(f)) { const t = fs.readFileSync(f, 'utf8'); o.csv = t.slice(0, 1500); const line = t.split(/\r?\n/).find((l) => l.includes(wo.number || 'zz-none') || l.includes(String(wo.number || '').replace(/^S2?-/, ''))); o.csvHeader = t.split(/\r?\n/)[0]; o.csvLine = line; o.csvHasTermA = t.includes(A.name); }
      await p.waitForTimeout(3000); o.pic4 = await s.shot('094-after-send'); } }
} catch (e) { o.ERR = String(e).slice(0, 400); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4500)); await s.close(); process.exit(0);
