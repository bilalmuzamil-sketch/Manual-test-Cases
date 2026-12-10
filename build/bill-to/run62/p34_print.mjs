// p34_print.mjs — 10 Dec 2026, Bill To 296710 step 4: print work order BT-S7-22's invoice (created on screen by s07h) on the LEGACY design into ev/296710/
// Print-4 — s07h's print click failed right after Create Invoice. Design: legacy by the app's call for the print, back to modern at once, read back.
import { session } from './btapi.mjs'; import { ui } from './btui.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seed07.json')); const k = S['S7-22']; const D = (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
const u = await ui(); const pdf = PDF(u); try { await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: 'legacy' }); await pdf.finance(k.id); await u.p.screenshot({ path: 'ev/296710/Finance-4.png' });
  const r = await pdf.print(new URL('./ev/296710/Print-4', import.meta.url).pathname); console.log(JSON.stringify({ err: r.err, text: (r.text || '').replace(/\s+/g, ' ').slice(0, 700) }));
} finally { await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: 'modern' }); console.log('design', D, '->', (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign); }
await u.close?.(); process.exit(0);
