// p133_portal3.mjs — 4 Dec 2026, run 66 Staging re-check: the QA site's "Customer Portal" click posts /api/token, then sso-login on
// shopview-portal-feature-branch-xn74b9.laravel.cloud (p132), but no answer was seen. Do the two calls through the browser context (playbook 040) and record the
// portal's answer; if it signs in, open the redirect and read the invoices list (script[data-page] → props.invoices.data). The token is never written out.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p133/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const o = {}; const API = s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'); const PH = 'https://shopview-portal-feature-branch-xn74b9.laravel.cloud';
try {
  await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
  const rq = p.context().request; const tk = await rq.post(`https://${API}/api/token`, { headers: { accept: 'application/json', 'x-location-id': 'b3c8c820-f815-4cf1-8938-10956c5ee71a' } }); o.token = tk.status(); const at = (await tk.json().catch(() => ({})))?.data?.accessToken;
  const head = await rq.get(PH + '/login', { timeout: 30000 }).catch((e) => ({ status: () => 'ERR ' + String(e).slice(0, 160), text: async () => '' })); o.portalLogin = head.status(); o.loginHas = (await head.text()).slice(0, 0) || undefined;
  if (at) { const r = await rq.post(PH + '/sso-login', { headers: { Authorization: 'Bearer ' + at, accept: 'application/json', 'content-type': 'application/json' }, data: { returnJson: true, portalType: 'customer' }, timeout: 30000 }).catch((e) => ({ status: () => 'ERR ' + String(e).slice(0, 200), text: async () => '' }));
    o.sso = { s: r.status(), t: (await r.text()).slice(0, 300) }; let red = null; try { red = JSON.parse(o.sso.t).redirect; } catch {}
    if (red) { await p.goto(red.includes('/invoices') ? red : red.replace(/\/$/, '') + '/invoices', { waitUntil: 'domcontentloaded', timeout: 45000 }); await p.waitForTimeout(6000); o.url = p.url(); o.text = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 400); o.pic = await s.shot('portal-invoices');
      o.invoices = await p.evaluate(() => { const el = document.querySelector('script[data-page]'); if (!el) return 'no data-page'; const d = JSON.parse(el.textContent); const l = d.props?.invoices?.data || []; return { n: l.length, first: l.slice(0, 3).map((x) => [x.number || x.invoice_number, x.status, x.due_date || x.dueDate]) }; }).catch((e) => String(e).slice(0, 100)); } }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
