// Copied 2026-12-09 from branch claude/test-execution-defects-cdrjsq (another session). Tool only: its comments are facts, not rules; this session follows only its own CLAUDE.md.
// signin_check.mjs — 9 Dec 2026 (QA lead: "be fully equipped about staging sign in and QA sign in"). ONE command answers
// "which ShopView sign-ins work right now?" for Staging and the QuickBooks QA sites, using ONE sv_sso_session cookie.
// Usage: node build/testing-tools/signin_check.mjs [/tmp/qa-cookies/<file>-sso.txt]   (file holds "sv_sso_session=…"; /tmp only, chmod 600, never committed)
// Proven 9 Dec 2026: any live sv_sso_session (from a QA site OR Staging export) signs in to Staging AND every *.qa.shopview.com
// via the dev quick-login (admin 62 perms on Staging, 43 on qb/qb1/qb2; tech works too). A cookie ~2.5 days old was dead (401).
// Read-only except creating a quick-login session. Prints a table; exit 0 when Staging answers 200.
import fs from 'fs';
const f = process.argv[2] || '/tmp/qa-cookies/staging-sso.txt'; const sso = fs.readFileSync(f, 'utf8').trim().match(/sv_sso_session=([^;\s]+)/)?.[1];
if (!sso) { console.log('no sv_sso_session in', f); process.exit(2); }
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const SITES = [['Staging', 'https://app.staging.shopview.com', 'api.staging.shopview.com'], ['qb', 'https://qb.qa.shopview.com', null], ['qb1', 'https://qb1.qa.shopview.com', null], ['qb2', 'https://qb2.qa.shopview.com', null], ...(process.env.EXTRA ? process.env.EXTRA.split(',').map((h) => [h, `https://${h}.qa.shopview.com`, `${h}api.qa.shopview.com`]) : [])];
async function apiHostOf(app) { // a QA hostname (qb1) serves whatever branch is deployed; its API host is sv<branch>api — read it from the app's own bundle config
  try { const html = await (await fetch(app + '/', { headers: { 'User-Agent': UA } })).text(); const direct = html.match(/(sv\d+api\.qa\.shopview\.com)/)?.[1]; if (direct) return direct;
    for (const js of [...html.matchAll(/src="([^"]+\.js)"/g)].map((m) => new URL(m[1], app).href).slice(0, 6)) { const t = await (await fetch(js, { headers: { 'User-Agent': UA } })).text(); const h = t.match(/(sv\d+api\.qa\.shopview\.com)/)?.[1]; if (h) return h; } } catch {} return null; }
const rows = []; let stagingOk = false;
for (const [name, app, apiGiven] of SITES) { const api = apiGiven || (await apiHostOf(app)); const row = { site: name, app, api: api || '?' };
  if (!api) { row.result = 'API host not found (open the site once in a browser and read the requests)'; rows.push(row); continue; }
  for (const key of ['admin', 'tech']) { try { const r = await fetch(`https://${api}/api/quick-login`, { method: 'POST', redirect: 'manual', signal: AbortSignal.timeout(150000), headers: { Cookie: 'sv_sso_session=' + sso, 'User-Agent': UA, Accept: 'application/json', 'Content-Type': 'application/json', Origin: app, Referer: app + '/' }, body: JSON.stringify({ key }) });
      const ph = (r.headers.get('set-cookie') || '').match(/PHPSESSID=([^;]+)/)?.[1]; let me = '';
      if (r.status === 200 && ph) { const m = await fetch(`https://${api}/api/auth/me/fe-permissions`, { headers: { Cookie: `sv_sso_session=${sso}; PHPSESSID=${ph}`, 'User-Agent': UA, Accept: 'application/json', Origin: app } }); const j = await m.json().catch(() => null); me = `${j?.data?.template_slug || '?'}/${(j?.data?.fe_permissions || j?.data?.permissions || []).length}`; }
      row[key] = r.status + (me ? ' ' + me : ''); if (name === 'Staging' && key === 'admin' && r.status === 200) stagingOk = true; } catch (e) { row[key] = 'ERR ' + String(e.cause?.code || e).slice(0, 50); } }
  rows.push(row); }
console.table(rows); console.log(stagingOk ? 'Staging sign-in OK' : 'Staging sign-in FAILED — ask the QA lead for a fresh sv_sso_session (give him the address: https://app.staging.shopview.com/login)'); process.exit(stagingOk ? 0 : 1);
