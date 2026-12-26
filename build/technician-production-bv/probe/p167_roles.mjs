// C10006303 set-up: a user who can open only Location D. arg: list | make <role id>
import { open } from './common.mjs'; import { m } from './fin.mjs'; const [a, role] = process.argv.slice(2), k = await open('p167', '/workorders'), { step, log, done, api } = k;
await step(a, async () => { if (a === 'list') { const r = await api('GET', 'iam/list-roles'), c = r.d?.collection || r.d?.roles || []; log('names', JSON.stringify(c.map(x => [x.id || x.role_id, x.label]))); }
  if (a === 'list') for (const x of (await api('GET', 'iam/list-roles')).d.collection) { const v = await api('GET', 'roles/' + x.id); log(x.label, String(v.s), String((JSON.stringify(v.d).match(/[^"]*report[^"]*/gi) || []).slice(0, 6))); }
  if (a === 'make') log('made', m(await api('POST', 'iam/create', { first_name: 'Test-SV-13755', last_name: 'D Only', email: process.env.ALIAS.replace('%s', 'tpdonly'), role_id: role, job_title: '', departments: ['70d5d069-83cf-4c94-9b13-41b967c4afe9'], workplace_id: 'a76aae0d-1726-45dd-a97b-5e462e5a0e23', salary_type: null, salary: 0, billable: false, clockable: false, is_sales_rep: false, is_technician: false }))); });
await done();
