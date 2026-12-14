import { login, apiLoc, changeLocation } from './lib.mjs';
const L='f8a8b802-7780-4b16-bf10-343caeb616b2';
const { sessCookie: c } = await login('admin');
await changeLocation(c, L, 'America/Edmonton');
let r = await apiLoc(c, L, 'DELETE', '/api/schedule/shifts/f581fc5c-33d2-482b-ae20-bc27de436bd5?scope=shift'); console.log('del', r.status, JSON.stringify(r.body).slice(0,200));
r = await apiLoc(c, L, 'POST', '/api/schedule/shifts', { workOrderId: '0cc5d8de-ffdf-465b-b483-d1502d7f7643', lineIds: ['37031755-109b-4007-bd10-87cceee4f5af'], staffId: 'd5bc2773-f4de-4f2c-9d99-a83547f17bf5', departmentId: null, startDate: '2027-01-11', startTime: '12:00', spreadMode: 'single', totalMinutes: 60, perDayMinutes: null, color: null, note: null, isAllDay: false, acknowledgeLongSeries: false, coverage: 'chosen_lines' });
console.log(r.status, JSON.stringify(r.body).slice(0,300));
