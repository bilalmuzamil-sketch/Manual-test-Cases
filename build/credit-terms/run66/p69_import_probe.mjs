// p69_import_probe.mjs — 4 Dec 2026, run 66: prove the Contacts import flow end to end with one row (333948's "Prepaid" customer) using implib.mjs.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import { IMP, csvOf, CONTACT_COLS } from './implib.mjs'; import fs from 'fs';
const OUT = new URL('./p69/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {}; const T = String(Date.now() % 10000).padStart(4, '0');
await p.goto(`https://${s.HOST}/administration/settings`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); });
const name = `ZZ CT Imp Prepaid ${T}`; o.name = name;
o.imp = await IMP(s, OUT).run('contacts', csvOf(CONTACT_COLS, [{ company_name: name, address_1: '1 Test Road', city: 'Edmonton', state_or_province: 'Alberta', postal_code: 'T5J 0N3', telephone: '7805550101', first_name: 'ZZ', last_name: 'Import', credit_terms: 'Prepaid' }]), 'probe');
await p.waitForTimeout(3000);
const r = (await MV(s).call('/api/customers?pagination[rowsPerPage]=10&search=' + encodeURIComponent(name), null, 'GET')).j;
o.found = (r?.data?.collection || []).map((c) => ({ id: c.company_id, keys: Object.keys(c).filter((k) => /credit|term|name/i.test(k)), name: c.name || c.company_name, term: c.credit_term ?? c.credit_terms, limit: c.credit_limit }));
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
