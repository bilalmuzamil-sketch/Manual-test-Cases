// Sets a shift's colour with the exact PATCH the shift card's colour list sent (captured 14 Dec 2026 on WSR-S10-1).
// Usage: node set_color.mjs <workplace_id> <shiftId>=<colour> ...
import { login, apiLoc } from './lib.mjs';
const HEX = { blue: '#e2effe', teal: '#e6f4d7', violet: '#eaddff', pink: '#fee4e2', cyan: '#ecfdff', amber: '#fef0c7', grey: '#f0f0f1' }; // from the app's own bundle
const [wp, ...pairs] = process.argv.slice(2);
const { sessCookie: c } = await login('admin');
for (const p of pairs) {
  const [id, col] = p.split('=');
  const r = await apiLoc(c, wp, 'PATCH', `/api/schedule/shifts/${id}`, { reassign: false, changeNote: false, scope: 'shift', color: HEX[col.toLowerCase()] });
  console.log(id, col, r.status, JSON.stringify(r.body?.data?.shifts?.[0]?.color ?? r.body).slice(0, 200));
}
