import { login, api } from './lib.mjs';
const { sessCookie } = await login('admin');
const r = await api(sessCookie,'GET','/api/staff/d5bc2773-f4de-4f2c-9d99-a83547f17bf5/view');
console.log(r.status, JSON.stringify(r.body).slice(0,2500));
