// q17_dev_accept.mjs — 7 Dec 2026: QA lead (in chat, 7 Dec): "I allow you to do that for me" = accept Intuit's updated Developer Terms of Service in his name.
// Accept (tick the agreement box if any, Submit), then read Dashboard > Sandboxes (company names, ids, "Go to company" links) and open "STAGING Canada".
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q17/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {}; const CO = process.env.COMPANY || 'STAGING Canada';
try { await p.goto('https://developer.intuit.com/app/developer/sandbox', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(16000); const ck = p.getByRole('button', { name: 'I Understand' }); if (await ck.count()) await ck.click().catch(() => {});
  const sub = p.getByRole('button', { name: /^\s*Submit\s*$/ }).first(); o.tos = await sub.count();
  if (o.tos) { const boxes = p.locator('input[type=checkbox]:visible, [role=checkbox]:visible'); o.boxes = await boxes.count(); for (let i = 0; i < o.boxes; i++) await boxes.nth(i).check({ force: true }).catch(async () => { await boxes.nth(i).click({ force: true }).catch(() => {}); });
    if (!o.boxes) { const lab = p.getByText(/I agree|I accept/i).first(); if (await lab.count()) await lab.click().catch(() => {}); }
    o.pic0 = await q.shot('tos-ticked'); await sub.click().catch((e) => { o.subErr = String(e).slice(0, 150); }); await p.waitForTimeout(12000); }
  await p.goto('https://developer.intuit.com/app/developer/sandbox', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(16000);
  o.text = (await q.text()).slice(0, 2500); o.pic1 = await q.shot('sandboxes');
  o.links = await p.evaluate(() => [...document.querySelectorAll('a, button')].map((a) => [a.innerText.replace(/\s+/g, ' ').trim().slice(0, 60), a.href || '', (a.closest('tr, [class*=row], [class*=card]')?.innerText || '').replace(/\s+/g, ' ').slice(0, 120)]).filter((x) => /go to company|qbo|sandbox\.qbo|company/i.test(x.join(' '))).slice(0, 40));
  const row = p.locator('tr, [class*="row" i], [class*="card" i]').filter({ hasText: CO }).first(); const go = row.locator('a, button').filter({ hasText: /go to company/i }).first();
  if (await go.count()) { const [pop] = await Promise.all([p.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), go.click()]); const tp = pop || p; await tp.waitForLoadState('domcontentloaded').catch(() => {}); await tp.waitForTimeout(20000);
    o.opened = { url: tp.url().slice(0, 140), text: (await tp.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 500) }; await tp.screenshot({ path: OUT + 'opened.png' }).catch(() => {});
    o.cookies = (await p.context().cookies()).filter((c) => /intuit\.com$/.test(c.domain)).map((c) => c.name); fs.writeFileSync('/tmp/intuit/qb-stgcanada-raw.json', JSON.stringify(await p.context().cookies())); fs.chmodSync('/tmp/intuit/qb-stgcanada-raw.json', 0o600); }
  else o.noGo = true;
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await q.close(); process.exit(0);
