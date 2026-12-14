import { login, api } from './lib.mjs';
const { sessCookie } = await login('admin');
const r = await api(sessCookie,'GET','/api/staff?search=WSR-S10&pagination[rowsPerPage]=50');
console.log(r.status, JSON.stringify((r.body?.data?.collection||[]).map(s=>({id:s.id,staff_id:s.staff_id,n:s.first_name+' '+s.last_name,email:s.email,active:s.is_active,clock:s.clockable,tech:s.is_technician,role:s.role_label,wp:s.workplace_id,dep:s.departments})),null,1));
