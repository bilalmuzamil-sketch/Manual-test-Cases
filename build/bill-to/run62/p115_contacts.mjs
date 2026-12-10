// p115_contacts.mjs — 10 Dec 2026, Bill To run 62: the Change Customer window lists only customers that have a contact; give each reverse-first
// target customer that has none an asset (the app's own asset call also makes the contact). Usage: node p115_contacts.mjs
import { session, asset } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const S = { ...JSON.parse(fs.readFileSync('seed10.json')), ...JSON.parse(fs.readFileSync('seed13.json')) };
for (const k of ['BT-S10-10 New', 'BT-S10-11 Branch Two', 'BT-S13-9 Branch Two']) { const id = S[k]?.id; if (!id) { console.log(k, 'not in seed'); continue; }
  const c = await a.call(`/api/contacts?company_id=${id}`); const n = (c.j?.data?.collection || c.j?.data || []).length; let made = null;
  if (!n) made = await asset(a, id, k.replace('BT-', '') + ' Unit'); console.log(k, 'contacts', n, made ? JSON.stringify(made).slice(0, 150) : ''); }
process.exit(0);
