// p125_cutoff.mjs — 4 Dec 2026, run 66 333894 step 2 again on a SETTLED page (the 08:xx picture was taken while Edit Customer was still loading):
// customer "ZZAUTOTEST CT Cust 894 93891" on the deactivated 31-character term "ZZ Toast Name Thirty One Chars!" — is the closed Credit Terms field cut off?
// Reads the field's shown text, whether its text overflows (scrollWidth > clientWidth / ellipsis), at 1440 and 1536 px; positive control: the card shows the full name.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p125/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {};
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); });
try { const cs = await m.call('/api/customers?search=' + encodeURIComponent('ZZAUTOTEST CT Cust 894 93891'), null, 'GET'); const c0 = (cs.j?.data?.collection || [])[0] || {}; const id = c0.company_id || c0.id; o.id = id; o.term = c0.credit_term;
  for (const w of [1440, 1536]) { await p.setViewportSize({ width: w, height: w === 1440 ? 900 : 864 }); await p.goto(`https://${s.HOST}/customers/${id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
    o['card' + w] = ((await p.locator('main').innerText()).replace(/\s+/g, ' ').match(/Credit term (.{0,60}?) Credit limit/) || [])[1];
    await p.locator('main').getByText('edit_note', { exact: true }).first().click(); await p.waitForTimeout(9000); const f = p.locator('.q-dialog:visible').last().locator('.q-field', { hasText: 'Credit Terms' }).first();
    o['field' + w] = await f.evaluate((el) => { const c = el.querySelector('.q-field__native, .q-field__control-container'); const span = el.querySelector('.q-field__native span, .q-field__native, .ellipsis') || c; const cs = getComputedStyle(span); return { text: (span.innerText || '').trim(), title: span.getAttribute('title'), overflow: span.scrollWidth > span.clientWidth + 1, sw: span.scrollWidth, cw: span.clientWidth, textOverflow: cs.textOverflow, loading: !!document.querySelector('.q-dialog .q-spinner, .q-dialog .q-inner-loading') }; });
    o['pic' + w] = await s.shot('894-edit-' + w); await p.keyboard.press('Escape'); await p.waitForTimeout(1000); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2000)); await s.close(); process.exit(0);
