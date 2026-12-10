import { qb } from '../qbread.mjs'; const q = await qb(new URL('./ev/qbprobe/', import.meta.url).pathname);
try { console.log(JSON.stringify(await q.start())); const r = await q.invoice('S12289-20266'); console.log(JSON.stringify({ ...r, detailText: (r.detailText || '').slice(0, 600) })); } catch (e) { console.log('ERR', String(e).slice(0, 300)); } await q.close(); process.exit(0);
