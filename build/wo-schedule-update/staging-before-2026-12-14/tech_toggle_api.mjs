// Replays the exact body the Staff edit dialog sent (captured for WSR-S10-1, 14 Dec 2026) to turn on "Technician".
import { login, api } from './lib.mjs';
const { sessCookie } = await login('admin');
const L = 'f8a8b802-7780-4b16-bf10-343caeb616b2', D = '39522bc6-abca-4f67-bd12-2840043c2d68';
for (const [n, sid, wp] of [['2','2b8f042b-b77d-4282-bb7e-9bcd95b68963',L],['3','1039e4d7-0794-4dc7-8e7b-af3b31b25532',L],['4','017a6e01-9078-4a90-87ac-6c5d2faa5393',D],['6','b1adde20-c0dc-410f-9944-8481b206c0cf',L]]) {
  const r = await api(sessCookie, 'POST', `/api/staff/${sid}/change`, { first_name: `WSR-S10-${n}`, last_name: 'Tech A', email: `zz.wsr.s10-${n}.techa@staging.shopview.local`,
    role_id: 'af8d02b5-ecd1-4205-a82f-32a4d5bb1015', workplace_id: wp, job_title: null, salary_type: null, salary: 0, billable: 0, clockable: true, is_sales_rep: false, is_technician: true });
  console.log(n, r.status, JSON.stringify(r.body).slice(0, 150));
}
