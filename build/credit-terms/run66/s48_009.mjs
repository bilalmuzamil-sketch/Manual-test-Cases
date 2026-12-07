// s48_009.mjs — 7 Dec 2026, run 66 334009 on STAGING: a location with NO time zone counts due dates on UTC.
// Location: throwaway "ZZAUTOTEST Location Empty" (in the QA lead's locations); its Timezone is cleared through the app's own save call (POST /api/workplaces/change,
// timezone "" — null is refused with a 500, s47) and read back. Browser on America/Edmonton so a local-calendar count would show (Nov 1 clock change inside the span).
// Customer ZZ CT009 Net30 <n> on Net 30, work order made ready (labour-only), Finance tab: Invoice Date Oct 20, 2026 typed, Due date read. No invoice is created.
import { stgStart } from './stglib.mjs'; import { SINV } from './stginv.mjs'; import fs from 'fs';
const OUT = new URL('./s48/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { where: s.where.name }; const I = SINV(s); const ID = s.where.id;
try {
  const read = async () => (await s.call('/api/workplaces', null, 'GET')).j?.data?.collection?.find((w) => w.id === ID) || (await s.call('/api/workplaces', null, 'GET')).j?.data?.find?.((w) => w.id === ID);
  const w = await read(); o.tzBefore = w?.timezone; const r = await s.call('/api/workplaces/change', { ...w, workplace_id: ID, tax_id: w.tax?.id, timezone: '' }, 'POST'); o.tzSave = r.status; o.tzAfter = JSON.stringify((await read())?.timezone);
  const terms = await s.call('/api/organizations/finance/credit-terms', null, 'GET'); o.net30 = JSON.stringify((terms.j?.data?.collection || terms.j?.data || []).filter?.((t) => /^net 30$/i.test(t.name)) || '').slice(0, 300);
  const n = Date.now() % 1e4; const wo = await I.readyWO('ZZ CT009 Net30 ' + n, 'Net 30'); o.wo = wo;
  await p.goto(`https://${s.HOST}/administration/locations`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o.locRow = await p.evaluate((nm) => [...document.querySelectorAll('tr')].map((r) => r.innerText.replace(/\s+/g, ' ')).filter((t) => t.includes(nm)), s.where.name); o.picLoc = await s.shot('009-locations');
  await p.goto(`https://${s.HOST}/workorders/${wo.woId}/finance`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); for (let i = 0; i < 2; i++) await p.keyboard.press('Escape').catch(() => {});
  const mrv = p.locator('button:visible', { hasText: /^\s*Mark Reviewed\s*$/ }).first(); if (await mrv.count()) { await mrv.click(); await p.waitForTimeout(3500); const dd = p.locator('.q-dialog:visible').last(); if (await dd.count()) { const yes = dd.locator('button', { hasText: /mark reviewed|confirm|yes|continue|ok/i }).last(); if (await yes.count()) await yes.click(); await p.waitForTimeout(4000); } await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); for (let i = 0; i < 2; i++) await p.keyboard.press('Escape').catch(() => {}); }
  const t1 = (await p.locator('main').innerText()).replace(/\s+/g, ' '); o.step1 = (t1.match(/Invoice date:?\s*[A-Z][a-z]{2} \d{1,2}, \d{4}\s*Due date:?\s*[A-Z][a-z]{2} \d{1,2}, \d{4}/i) || [t1.slice(0, 400)])[0]; o.pic1 = await s.shot('009-step1');
  const b = p.locator('input[aria-label="Invoice Date"]').first(); o.dateBox = await b.count(); await b.click(); await b.fill('10/20/2026'); await b.press('Enter').catch(() => {}); await p.waitForTimeout(3000); await p.keyboard.press('Escape'); await p.waitForTimeout(3000);
  const t2 = (await p.locator('main').innerText()).replace(/\s+/g, ' '); o.step2 = (t2.match(/Invoice date:?\s*[A-Z][a-z]{2} \d{1,2}, \d{4}\s*Due date:?\s*[A-Z][a-z]{2} \d{1,2}, \d{4}/i) || [t2.slice(0, 400)])[0]; o.boxValue = await b.inputValue(); o.pic2 = await s.shot('009-step2');
  o.ok = /Due date:?\s*Nov 19, 2026/i.test(o.step2);
  /* a second read after a reload-free wait (Rule 104: two looks) */ await p.waitForTimeout(4000); o.step2b = ((await p.locator('main').innerText()).replace(/\s+/g, ' ').match(/Due date:?\s*[A-Z][a-z]{2} \d{1,2}, \d{4}/i) || [''])[0];
} catch (e) { o.ERR = String(e).slice(0, 400); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await s.close(); process.exit(0);
