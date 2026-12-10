// p68b.mjs — 10 Dec 2026: remit block of a NON-IBS invoice made today at Fort Worth (S19-5a), to compare with the IBS payer's (p68), + Fort Worth's Remit To setting.
import { ui } from './btui.mjs'; import { session } from './btapi.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs'; const S = JSON.parse(fs.readFileSync('seed19.json'));
const a = await session(); const w = ((await a.call('/api/workplaces')).j?.data?.collection || []).find((x) => /Fort Worth/.test(x.name)); console.log('FW remit', w.remit_to_type, JSON.stringify(w.remitToAddress || w.remit_to).slice(0, 300));
const u = await ui(); const pdf = PDF(u); await pdf.finance(S['S19-5a'].id); const r = await pdf.print('p68/S19-5a'); console.log((r.text || '').split('\n').slice(8, 18).join('\n')); process.exit(0);
