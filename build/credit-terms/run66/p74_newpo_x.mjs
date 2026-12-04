// p74_newpo_x.mjs — 4 Dec 2026, run 66: learn the "New PO" window on Parts → Purchase Orders (fields, buttons) — opens it, records, closes without saving.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p74/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/parts/orders`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); }); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
await p.getByRole('button', { name: /New PO/ }).first().click(); await p.waitForTimeout(3500);
const d = p.locator('.q-dialog:visible').last(); o.text = (await d.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 900); o.url = p.url();
o.fields = await p.locator('.q-dialog:visible input, .q-dialog:visible textarea, main input').evaluateAll((es) => es.map((e) => [e.getAttribute('aria-label'), e.getAttribute('placeholder'), e.getAttribute('data-test-id'), e.type, e.disabled]));
o.btns = await p.locator('.q-dialog:visible button, main button').evaluateAll((es) => es.map((e) => [e.innerText.replace(/\s+/g, ' ').trim(), e.getAttribute('data-test-id'), e.disabled]).filter((x) => x[0] || x[1]).slice(0, 40));
await s.shot('new-po');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await s.close(); process.exit(0);
