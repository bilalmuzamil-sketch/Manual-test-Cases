// Copied 2026-12-09 from branch claude/test-execution-defects-cdrjsq (another session). Tool only: its comments are facts, not rules; this session follows only its own CLAUDE.md.
// qb_link_map.mjs — 9 Dec 2026: for Staging and the QuickBooks QA sites (qb, qb1, qb2), list every location with its COUNTRY,
// whether it is linked to QuickBooks, its newest invoice numbers, and the QuickBooks company the QA lead's rule points to
// (qb → QA US/CA, qb1 → QA 1 US/CA, qb2 → QA 2 US/CA by the location's country; Staging Heavy Duty - 9919 → STAGING Canada, others: confirm).
// Usage: node build/testing-tools/qb_link_map.mjs [/tmp/qa-cookies/<x>-sso.txt] [sites e.g. staging,qb,qb1,qb2]. Read-only (quick-login session only).
// Then PROVE the company: an invoice number from here must appear with the same amount in that company's Invoices list
// (build/bill-to/b14_qb_host_invoices.mjs). Never disconnect/reconnect/export just to identify (QA lead 9 Dec 2026).
import fs from 'fs';
const sso = fs.readFileSync(process.argv[2] || '/tmp/qa-cookies/staging-sso.txt', 'utf8').trim().match(/sv_sso_session=([^;\s]+)/)?.[1];
const want = (process.argv[3] || 'staging,qb,qb1,qb2').split(','); const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36';
const QB = { qb: 'QA', qb1: 'QA 1', qb2: 'QA 2' };
async function apiHostOf(app) { try { const html = await (await fetch(app + '/', { headers: { 'User-Agent': UA } })).text(); const d = html.match(/(sv\d+api\.qa\.shopview\.com)/)?.[1]; if (d) return d;
  for (const js of [...html.matchAll(/src="([^"]+\.js)"/g)].map((m) => new URL(m[1], app).href).slice(0, 6)) { const h = (await (await fetch(js, { headers: { 'User-Agent': UA } })).text()).match(/(sv\d+api\.qa\.shopview\.com)/)?.[1]; if (h) return h; } } catch {} return null; }
const rows = [];
for (const s of want) { const app = s === 'staging' ? 'https://app.staging.shopview.com' : `https://${s}.qa.shopview.com`; const api = s === 'staging' ? 'api.staging.shopview.com' : await apiHostOf(app);
  const H = (ph, loc) => ({ Cookie: `sv_sso_session=${sso}; PHPSESSID=${ph}`, 'User-Agent': UA, Accept: 'application/json', Origin: app, ...(loc ? { 'x-location-id': loc } : {}) });
  const ql = await fetch(`https://${api}/api/quick-login`, { method: 'POST', redirect: 'manual', headers: { Cookie: 'sv_sso_session=' + sso, 'User-Agent': UA, Accept: 'application/json', 'Content-Type': 'application/json', Origin: app }, body: JSON.stringify({ key: 'admin' }) });
  const ph = (ql.headers.get('set-cookie') || '').match(/PHPSESSID=([^;]+)/)?.[1]; if (ql.status !== 200 || !ph) { rows.push({ site: s, location: `sign-in failed ${ql.status}` }); continue; }
  const ver = (await (await fetch(`https://${api}/api/auth/me/fe-permissions`, { headers: H(ph) })).json().catch(() => ({})))?.data?.template_slug;
  const ws = (await (await fetch(`https://${api}/api/staff/my-workplaces`, { headers: H(ph) })).json().catch(() => ({})))?.data; const list = ws?.collection || ws || [];
  for (const w of list) { const integ = await (await fetch(`https://${api}/api/bookkeeping/integration`, { headers: H(ph, w.id) })).json().catch(() => null);
    const d = integ?.data || {}; const linked = d.authUrl ? 'no' : (Array.isArray(d.customers) ? `yes (${d.customers.length} QB customers)` : '?');
    await fetch(`https://${api}/api/iam/change-location`, { method: 'POST', headers: { ...H(ph), 'Content-Type': 'application/json' }, body: JSON.stringify({ workplace_id: w.id, workplace_timezone: w.timezone || 'America/Edmonton' }) });
    const inv = ((await (await fetch(`https://${api}/api/invoices/list?pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=20`, { headers: H(ph) })).json().catch(() => ({})))?.data?.collection || []).filter((i) => i.work_place_id === w.id).slice(0, 2).map((i) => `${i.invoice_display_number} ${i.sub_total_with_tax}`);
    const cc = w.country_code || JSON.stringify(w).match(/"country_code":"([A-Z]+)"/)?.[1];
    const rule = s === 'staging' ? (/Heavy Duty - 9919/.test(w.name) ? 'STAGING Canada (proved)' : 'confirm STAGING Canada / STAGING US') : `${QB[s] || '?'} ${cc === 'US' ? 'US' : cc === 'CA' ? 'CA' : '?'}`;
    rows.push({ site: s, api, location: w.name.slice(0, 34), id: w.id.slice(0, 8), country: cc, linked, newestInvoices: inv.join(', '), company: linked.startsWith('yes') ? rule : '—' }); } }
console.table(rows); process.exit(0);
