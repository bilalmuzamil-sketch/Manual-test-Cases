// Which locations the shared Admin sign-in has now, and since when (looks only; names of our and test locations only).
import { open, T } from './common.mjs'; const k = await open('p232', '/workorders'), { step, log, done, api } = k;
await step('me', async () => { for (const p of ['workplaces/my', 'iam/my-workplaces', 'my-workplaces', 'workplaces?my=1']) { const r = await api('GET', p); log(p, r.s, JSON.stringify((r.d?.collection || []).map?.(x => x.name) || '').slice(0, 300)); }
  const L = (await api('GET', 'staff?search=admin%40&pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=20')).d.collection || []; for (const x of L.filter(x => /^Admin$/.test(x.first_name))) log('ADMIN', Object.keys(x), 'workplaces', JSON.stringify(x.workplaces || x.departments || '').slice(0, 500), 'main', x.workplace_name || x.workplace_id, x.updated_at || ''); });
await done();
