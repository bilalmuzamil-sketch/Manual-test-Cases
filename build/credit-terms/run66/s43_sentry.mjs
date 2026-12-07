// s43_sentry.mjs — capture the error the AccountingHub Invoices section swallows: read the error-report request the page sends (sentry envelope), aborted so nothing is reported.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s43/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const got = [];
await p.context().route(/sentry|ingest/i, (r) => { got.push((r.request().postData() || '').slice(0, 3000)); r.abort(); });
await p.goto(`https://${s.HOST}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000);
fs.writeFileSync(OUT + 'out.json', JSON.stringify(got, null, 1)); for (const g of got) { const m = g.match(/"(type|value)":"[^"]{0,300}"/g); console.log((m || []).slice(0, 8).join(' | ') || g.slice(0, 600)); } await s.close(); process.exit(0);
