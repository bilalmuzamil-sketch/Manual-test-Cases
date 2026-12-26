// Remove OUR clock record from the leftover Location D job, then the job. Looks first.
import { open } from './common.mjs'; import { m, S } from './fin.mjs'; const k = await open('p166', '/workorders'), { step, log, done, api } = k, w = S.un.D.nc.w;
await step('task', async () => { const r = await api('GET', `technician-tasks/list?work_order_id=${w}&limit=50`), c = (r.d?.collection || []).filter(x => JSON.stringify(x).includes(w)); log('LIST', String(r.s), String((r.d?.collection || []).length), 'on this job', String(c.length)); for (const x of c) log('delete record', m(await api('DELETE', `technician-tasks/${x.id || x.technician_task_id}`))); if (c.length) log('delete job', m(await api('POST', 'work-orders/delete', { id: w, work_order_id: w }))); });
await done();
