// stg_qbref.mjs — 10 Dec 2026: does Staging's invoice list show a QuickBooks reference/export field for the stg_qbfirst invoices (sent vs not sent)? Read only.
import { stgStart } from '/home/user/Manual-test-Cases/build/bill-to/../credit-terms/run66/stglib.mjs'; import fs from 'fs';
const S = await stgStart('/tmp/claude-0/stgref'); const out = {};
for (const k of ['stgqb1', 'stgqb4']) { const f = JSON.parse(fs.readFileSync(`/home/user/Manual-test-Cases/build/bill-to/run62/ev/${k}/facts.json`)); const num = f.invoice.num;
  const L = await S.call('/api/invoices/list?per_page=50&search=' + encodeURIComponent(num), undefined, 'GET'); const inv = (L.j?.data?.collection || []).find((x) => (x.invoice_number || x.number || '').includes(num.split('-').pop()));
  out[k] = { num, keys: inv ? Object.entries(inv).filter(([a]) => /quick|qb|export|sync|external/i.test(a)) : 'not found', status: L.status }; }
console.log(JSON.stringify(out, null, 1)); await S.close(); process.exit(0);
