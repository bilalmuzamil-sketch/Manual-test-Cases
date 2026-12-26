// C10006269: a technician deleted although time was clocked. Our own throw-away technician: the clock record and the delete are sent at the same moment, with a growing head start for the clock record.
// args: make (job, Ana 2.00 h) | race <technician name> <first ms> <step ms> <tries>
import { open } from './common.mjs'; import { m, wo, line, doneLine, doneWo, clock, keep, rate, tech, S } from './fin.mjs'; const [a, n, f = '0', st = '40', tries = '8'] = process.argv.slice(2), k = await open('p145-' + a, '/workorders'), { step, log, done, api } = k; const ana = S.staff.Ana.staff_id || S.staff.Ana.id;
if (a === 'make') await step('make', async () => { const w = await wo(api), l = await line(api, w, { name: 'Test-SV-13755 Shared Line', h: '3', tech: [ana], rate: await rate(api, 'Rate 100', 100) }); log('Ana', m(await clock(api, w, l, ana, '22/12/2026 08:00:00', '22/12/2026 10:00:00'))); keep('gone', { w, l }); });
if (a === 'race') await step('race', async () => { const u = S.un.gone, t = await tech(api, n); const sid = t.staff_id || t.id; log('TECH', JSON.stringify(t));
  for (let i = 0; i < +tries; i++) { const ms = +f + i * +st; const wait = new Promise(r => setTimeout(r, ms)), [c, d] = await Promise.all([clock(api, u.w, u.l, sid, '22/12/2026 10:00:00', '22/12/2026 11:00:00'), wait.then(() => api('DELETE', 'staff/' + sid))]); for (const x of [c, d]) x.t = JSON.stringify(x.d || '').slice(0, 160);
    log('TRY', ms + ' ms', 'clock', c.s, c.t, '| delete', d.s, d.t); if (d.s < 300) { log(c.s < 300 ? 'BOTH WENT THROUGH' : 'technician gone, no clock record: use another name'); if (c.s < 300) keep('gone', { ...u, n }); break; }
    if (c.s < 300) { const id = c.t.match(/[0-9a-f]{8}-[0-9a-f-]{27}/)?.[0]; log('clear', m(await api('DELETE', 'technician-tasks/' + id))); } } });
if (a === 'finish') await step('finish', async () => { const u = S.un.gone; await doneLine(api, u.w, u.l); await doneWo(api, u.w); });
await done();
