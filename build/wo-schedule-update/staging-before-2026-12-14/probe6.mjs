import { login, api, changeLocation } from './lib.mjs';
const { sessCookie } = await login('admin');
for (const [id,tz] of [['39522bc6-abca-4f67-bd12-2840043c2d68','Pacific/Fiji'],['f8a8b802-7780-4b16-bf10-343caeb616b2','America/Edmonton']]) {
  await changeLocation(sessCookie, id, tz);
  const b = await api(sessCookie,'GET',`/api/schedule/board?from=2027-01-01T00:00:00Z&to=2027-01-31T00:00:00Z`);
  const deps = b.body.data.board.resources.departments;
  console.log(id.slice(0,8), deps.map(d=>`${d.name}=${d.id} (${d.technicians.length})${d.technicians.filter(t=>/WSR/.test(t.firstName)).map(t=>' '+t.firstName+' '+t.lastName+' '+t.id).join(',')}`).join('\n  '));
  console.log(Object.keys(b.body.data.board));
}
