// Creates "WSR-S10-<n> Tech A" with the exact body the New Staff Member dialog sent for WSR-S10-1
// (captured 14 Dec 2026). Usage: node create_staff_api.mjs <n> [workplace_id] [department_id]
import { login, api } from './lib.mjs';
const [n, wp = 'f8a8b802-7780-4b16-bf10-343caeb616b2', dep = 'df9116f6-496b-43e3-a140-8d3af7a8b5f4'] = process.argv.slice(2);
const { sessCookie } = await login('admin');
const body = { first_name: `WSR-S10-${n}`, last_name: 'Tech A', email: `zz.wsr.s10-${n}.techa@staging.shopview.local`,
  role_id: 'af8d02b5-ecd1-4205-a82f-32a4d5bb1015', workplace_id: wp, billable: 0, clockable: true, is_sales_rep: false,
  is_technician: false, departments: [dep] };
const r = await api(sessCookie, 'POST', '/api/iam/create', body);
console.log(n, r.status, JSON.stringify(r.body).slice(0, 300));
