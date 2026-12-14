// Creates single 60-minute noon shifts for a WSR-S10 technician on its work order line, with the body shape the
// Schedule page sends (captured from the Schedule chunk) and the app's X-Location-ID header.
// Usage: node create_shifts.mjs <workplace_id> <tz> <woId> <lineId> <staffId> <date> [<date> ...]
import { login, apiLoc, changeLocation } from './lib.mjs';
const [wp, tz, wo, line, staff, ...dates] = process.argv.slice(2);
const { sessCookie: c } = await login('admin');
await changeLocation(c, wp, tz);
for (const d of dates) {
  const r = await apiLoc(c, wp, 'POST', '/api/schedule/shifts', { workOrderId: wo, lineIds: [line], staffId: staff, departmentId: null,
    startDate: d, startTime: '12:00', spreadMode: 'single', totalMinutes: 60, perDayMinutes: null, color: null, note: null,
    isAllDay: false, acknowledgeLongSeries: false, coverage: 'chosen_lines' });
  const s = r.body?.data?.shifts?.[0];
  console.log('SHIFT', d, r.status, s ? `${s.id} ${s.startsAt} ${s.color} conflict=${s.isConflict}` : JSON.stringify(r.body).slice(0, 300));
}
