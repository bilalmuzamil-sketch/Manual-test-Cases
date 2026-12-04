// p16.mjs — 4 Dec 2026, run 66 S5 333885: open Edit Customer on customer 885 (pencil = "edit_note" icon on the card) and read Credit Terms / Credit Limit; also read the API record the page loads.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p16/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = { api: [] };
p.on('response', async (r) => { if (/customers\/dfd4af5e/.test(r.url()) && r.request().method() === 'GET') { try { const j = await r.json(); const x = j.data || j; o.api.push({ url: r.url().replace(/^https:\/\/[^/]+/, ''), keys: Object.keys(x).filter((k) => /credit|term|limit/i.test(k)).map((k) => [k, JSON.stringify(x[k]).slice(0, 120)]) }); } catch {} } });
await p.goto(`https://${s.HOST}/customers/dfd4af5e-6d92-4805-a0da-b691af13bbbf`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
await p.getByText('edit_note', { exact: true }).first().click(); await p.waitForTimeout(4000);
const d = p.locator('.q-dialog:visible').last(); o.dialog = (await d.innerText()).replace(/\s+/g, ' ').slice(0, 600);
const field = (label) => d.locator(`.q-field:has(.q-field__label:text-is("${label}"))`).first();
o.ct = (await field('Credit Terms').innerText().catch(() => '')).replace(/\s+/g, ' '); o.cl = await field('Credit Limit').locator('input').inputValue().catch(() => null); o.pic = await s.shot('885-edit-customer');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
