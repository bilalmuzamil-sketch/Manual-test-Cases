// qbfix.mjs — 10 Dec 2026, Bill To section 16 TWIN FIX part 2 (see seed16.mjs "TWIN FIX"): (a) the Unexported rows of the two reversed invoices are cleared with
// the report's own "Mark As Exported" call and the old S17-11 invoice is exported again (Export) so its old payment follows it; (b) IN QUICKBOOKS the Owners'
// QuickBooks customers are renamed to the twin names, and the QuickBooks customer "BT-S17-2 Payer" (296807, linked to nothing) is created.
// Pictures → ev/qbfix/ (git-ignored). Records seed16.json "qbfix". Usage: node qbfix.mjs  |  IDS=100000901,… node qbfix.mjs (renames only, those ids)
import { session } from './btapi.mjs'; import { qb } from '../qbread.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seed16.json')); const o = {};
const L = process.env.IDS ? [] : (await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || [];
for (const x of L) { if (['S12289-20260', 'S12289-20275'].includes(x.number) && /BT-S17/.test(x.customer)) o['done ' + x.number] = (await a.call(`/api/bookkeeping/unexported-items/${x.id}/mark-done`, {})).status;
  if (x.number === 'S12289-20277') o['retry ' + x.number] = (await a.call(`/api/bookkeeping/unexported-items/${x.id}/retry`, {})).status; }
console.log(JSON.stringify(o));
fs.rmSync('ev/qbfix', { recursive: true, force: true }); fs.mkdirSync('ev/qbfix', { recursive: true }); const Q = await qb('ev/qbfix'); await Q.start();
const R = [['100000901', 'BT-S17-3 Twin Fleet'], ['100000454', 'BT-S17-10 Twin Fleet'], ['100000792', 'BT-S17-11 Twin Fleet'], ['100000663', 'BT-S17-9 Twin Fleet'], ['100000921', 'BT-S17-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest'], ['100000632', 'BT-S17-8 Twin Fleet']].filter(([id]) => !process.env.IDS || process.env.IDS.split(',').includes(id));
for (const [id, name] of R) { try { const r = await Q.renameCustomer(id, name); o['qb ' + id] = { name, shown: r.shown }; } catch (e) { o['qb ' + id] = 'ERR ' + String(e).slice(0, 200); } console.log(id, JSON.stringify(o['qb ' + id])); }
if (!process.env.IDS) try { o.newPayer2 = await Q.newCustomer('BT-S17-2 Payer'); } catch (e) { o.newPayer2 = 'ERR ' + String(e).slice(0, 200); } console.log('new', JSON.stringify(o.newPayer2));
const F = JSON.parse(fs.readFileSync('seed16.json')); F.qbfix = { ...(F.qbfix || {}), ...o }; fs.writeFileSync('seed16.json', JSON.stringify(F, null, 1)); await Q.close?.(); process.exit(0);
