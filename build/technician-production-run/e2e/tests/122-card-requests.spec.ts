// 122-card-requests — read only: which requests My Timesheets sends (the card's two parts).
import { test } from '../../../bill-to/e2e/fixtures/test.js';
test('req', async ({ s, page }) => { void s; const p = page; const L: string[] = []; p.on('request', (r) => { if (/api/.test(r.url())) L.push(r.method() + ' ' + r.url().replace(/^https:\/\/[^/]+/, '').slice(0, 170)); }); await p.goto(process.env.BT_APP + '/my-timesheets', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); console.log('REQ\n' + [...new Set(L)].join('\n')); });
