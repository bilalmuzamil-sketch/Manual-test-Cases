// stg_session.mjs — 10 Dec 2026: build /tmp/qa-cookies/staging-full.json (used by credit-terms/run66/stglib.mjs) from a LIVE sv_sso_session file
// (default /tmp/qa-cookies/qb1-sso.txt) + a fresh Staging dev quick-login (admin) PHPSESSID — so the Staging screen library works without asking for a
// Staging-specific export. Writes /tmp only (chmod 600); the old file is kept as staging-full.json.bak. Usage: node stg_session.mjs [sso-file]
import fs from 'fs';
const f = process.argv[2] || '/tmp/qa-cookies/qb1-sso.txt'; const sso = fs.readFileSync(f, 'utf8').trim().replace(/^sv_sso_session=/, '');
const app = 'https://app.staging.shopview.com', api = 'api.staging.shopview.com'; const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';
const r = await fetch(`https://${api}/api/quick-login`, { method: 'POST', redirect: 'manual', headers: { Cookie: 'sv_sso_session=' + sso, 'User-Agent': UA, Accept: 'application/json', 'Content-Type': 'application/json', Origin: app, Referer: app + '/' }, body: JSON.stringify({ key: 'admin' }) });
const ph = (r.headers.get('set-cookie') || '').match(/PHPSESSID=([^;]+)/)?.[1]; if (r.status !== 200 || !ph) { console.log('quick-login failed', r.status); process.exit(1); }
const out = '/tmp/qa-cookies/staging-full.json'; if (fs.existsSync(out)) fs.copyFileSync(out, out + '.bak'); fs.writeFileSync(out, JSON.stringify({ sv_sso_session: sso, PHPSESSID: ph })); fs.chmodSync(out, 0o600);
console.log('staging-full.json written (quick-login admin 200)'); process.exit(0);
