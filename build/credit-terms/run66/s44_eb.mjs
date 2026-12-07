// s44_eb.mjs — make the AccountingHub error boundary print what it caught (the boundary's chunk is served with one console.error added; local to this headless browser only).
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s44/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const con = [];
p.on('console', (m) => con.push(m.type() + ' ' + m.text().slice(0, 1200)));
await p.context().route(/ErrorBoundary\.vue_vue_type_script_setup_true_lang\.[^/]*\.js/, async (r) => { const res = await r.fetch(); let b = await res.text(); b = b.replace('B((e,h,s)=>(n.value=!0,', 'B((e,h,s)=>(console.error("EB-CAUGHT "+(e&&e.stack||e)+" INFO "+s),n.value=!0,'); await r.fulfill({ response: res, body: b }); });
await p.goto(`https://${s.HOST}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000);
const c = con.filter((x) => /EB-CAUGHT|error/i.test(x)); fs.writeFileSync(OUT + 'out.json', JSON.stringify(c, null, 1)); console.log(c.join('\n').slice(0, 3000)); await s.close(); process.exit(0);
