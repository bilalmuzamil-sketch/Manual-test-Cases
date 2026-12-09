// Read back every work order's Finance tab (screenshot + text) and parse the before values. Read only.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p16'; const K = await start(OUT); const { page, T, dump, step, location, r, okNotes } = K;
const rd = f => fs.existsSync(f) ? JSON.parse(fs.readFileSync(f)) : {}; const REC = { ...rd('records.json'), ...rd('records-p11.json'), ...rd('records-p12.json'), ...rd('records-p14.json') };
console.log('LOCATION', await K.ensureLoc()); const OUTR = rd('records-p16.json');
const keys = (process.env.KEYS || Object.keys(REC).filter(k => /WO|^s19x\d|^s19WO/.test(k) && REC[k]?.url && /workorders/.test(REC[k].url)).join(',')).split(',');
for (const k of keys) await step(k, async () => { await page.goto(REC[k].url.replace(/\/(lines|parts).*$/, '/finance')); for (let i = 0; i < 10; i++) { await page.waitForTimeout(2000); if (/Total\s*\$/.test(T(await page.locator('main').last().innerText()))) break; } await okNotes(); await page.waitForTimeout(1500);
  const t = T(await page.locator('main').last().innerText()); const side = T(await page.locator('body').innerText()); const g = re => (t.match(re) || [])[1] || null;
  OUTR[k] = { url: REC[k].url, workOrder: g(/Work Order (S\d-\d+)/), status: (side.match(/S\d-\d+ (Estimate|Approved|In Progress|Complete|Invoiced|Paid|Partially Paid|[A-Z][a-z]+(?: [A-Z][a-z]+)?) /) || [])[1] || null,
    invoiced: /New Payment/.test(t) && !/Create Invoice/.test(t), invoice: /Create Invoice/.test(t) ? null : g(/Invoice: (INV-\S+)/), estimate: g(/Estimate: (EST-\S+)/), invoiceDate: g(/Invoice date: (\w+ \d+, \d{4})/i), dueDate: g(/Due date: (\w+ \d+, \d{4})/i),
    billTo: g(/BILL TO (.+?) (?:\(\d{3}\)|REMIT)/), billToPhone: g(/BILL TO .+? (\(\d{3}\) \d{3} - \d{4})/), terms: g(/Terms (\S+(?: \d+)?)/), subtotal: g(/Subtotal \$([\d,.]+)/), tax: g(/GST \(5%\) \$([\d,.]+)/), total: g(/Total \$([\d,.]+)/), paid: g(/(?:Paid|Payments?) -?\$([\d,.]+)/), balance: g(/Balance(?: Due)? \$([\d,.]+)/), credit: g(/Credit[^$]{0,30}\$([\d,.]+)/), ibs: g(/\(IBS#: ([^)]+)\)/) };
  console.log('RB', k, JSON.stringify(OUTR[k])); fs.writeFileSync('records-p16.json', JSON.stringify(OUTR, null, 1)); await dump(k + '-finance', true); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
