// C10006378 data, look only: rows per location this year, our technicians, and how staff are listed.
import { open, T } from './common.mjs'; const k = await open('p140', '/workorders'), { step, log, done, api } = k;
await step('rows', async () => { const w = await api('GET', 'workplaces?limit=100'); const W = (w.d.collection || w.d || []); const base = `&hoursBasis=estimated&dateBasis=completed&lines=all&sortBy=technician&descending=false`;
  const q = async (n, l) => { const t = Date.now(), r = await api('GET', `reporting/technician-pay-grouped/this_year?range=this_year&locations=${l}${base}`); const c = r.d?.collection || []; log(n, String(r.s), 'rows', String(c.length + c.reduce((a, x) => a + (x.lines || []).length, 0)), 'technicians', String(c.length), 'ms', String(Date.now() - t)); };
  for (const x of W.filter(x => x.id)) await q('LOC ' + x.id + ' ' + (x.name || ''), x.id); await q('ALL', W.map(x => x.id).filter(Boolean).join(',')); });
await done();
