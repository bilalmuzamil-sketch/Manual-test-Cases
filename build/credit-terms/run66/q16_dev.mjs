// q16_dev.mjs — 7 Dec 2026: Intuit developer portal with the QA lead's session. Lists the Terms-of-Service banner's buttons; if a non-accepting way past exists
// (close / later / skip — NEVER "I Agree"), uses it and reads the Sandbox list (company names, ids, "Go to company" links). Read-only otherwise.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q16/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {};
try { await p.goto('https://developer.intuit.com/app/developer/sandbox', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(16000); const ck = p.getByRole('button', { name: 'I Understand' }); if (await ck.count()) await ck.click().catch(() => {});
  o.btns = (await p.locator('button:visible, a:visible, [role=button]:visible').allInnerTexts()).map((t) => t.replace(/\s+/g, ' ').trim()).filter((t) => t && t.length < 60); o.pic1 = await q.shot('tos');
  const skip = p.locator('button:visible, a:visible, [role=button]:visible').filter({ hasText: /^(close|later|remind me later|skip|not now|dismiss|cancel|x)$/i }).first(); const xbtn = p.locator('[aria-label*="close" i]:visible').first();
  const way = (await skip.count()) ? skip : ((await xbtn.count()) ? xbtn : null); o.way = way ? 'found' : 'none';
  if (way) { await way.click(); await p.waitForTimeout(8000); o.after = (await q.text()).slice(0, 2000); o.links = await p.evaluate(() => [...document.querySelectorAll('a, button')].map((a) => [a.innerText.trim().slice(0, 50), a.href || ''])
    .filter((x) => /go to company|qbo|sandbox|company/i.test(x.join(' '))).slice(0, 40)); o.pic2 = await q.shot('sandbox-list'); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await q.close(); process.exit(0);
